#!/usr/bin/env python3
"""Deterministic static pre-checker for Markdown/MDX documentation files.

Zero external dependencies (Python 3 stdlib only). Checks mechanical rules from
doc-audit so the agent starts with objective line-level evidence:
  - A-1: YAML frontmatter description present and 50..160 chars (when frontmatter exists)
  - A-3: Bare generic headings (Overview, Details, Introduction, General, Summary)
  - A-4: Consecutive headings with no intervening body content
  - A-5: Section word count outside advisory 40..300 word window (WARN)
  - A-6: Empty Markdown table cells
  - A-8: Paragraph starting with ambiguous leading pronoun (It/This/They/These/Those)
  - A-9: Non-descriptive link text (here, click here, see below, above, link, read more)
  - LNK: Broken local relative file links
  - EPPO: Linear-book dependency phrases ("as mentioned above", "previous chapter") (WARN)
  - AI-TELL: High-precision promotional/chat-residue phrase hits (WARN)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable
from urllib.parse import unquote

DOC_EXTENSIONS = {".md", ".mdx", ".qmd"}

GENERIC_HEADINGS = {
    "overview",
    "details",
    "introduction",
    "intro",
    "general",
    "more info",
    "more information",
    "about",
    "background",
    "misc",
    "miscellaneous",
}

WEAK_LINK_TEXT = {
    "here",
    "click here",
    "see below",
    "below",
    "above",
    "see above",
    "this link",
    "link",
    "read more",
    "learn more",
    "this page",
    "this doc",
}

LEADING_PRONOUN_RE = re.compile(r"^(It|This|They|These|Those)\b(?!\s+(?:guide|page|document|section|tutorial|reference|script|command|tool|file|table|endpoint|option|flag|method|function|API|SDK|CLI)\b)")

EPPO_LINEAR_RE = re.compile(
    r"\b(as mentioned above|as noted above|as we saw (?:earlier|previously)|in the previous chapter|in the next chapter|in the previous section|in the next section)\b",
    re.IGNORECASE,
)

AI_TELL_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("promotional-vocab", re.compile(r"\b(seamless|seamlessly|blazing-fast|game-changer|cutting-edge|state-of-the-art|delve|supercharge|unleash)\b", re.IGNORECASE)),
    ("ceremonial-intro", re.compile(r"\b(in this guide,?\s+we will explore|let's dive in|in today's fast-paced)\b", re.IGNORECASE)),
    ("recap-outro", re.compile(r"\b(in conclusion,|to wrap up,|by following these steps,?\s+you have successfully)\b", re.IGNORECASE)),
    ("hedging-stack", re.compile(r"\b(may potentially|could possibly|can generally help to|it's important to note that|it is important to note that)\b", re.IGNORECASE)),
    ("chat-residue", re.compile(r"\b(happy coding!|happy documenting!|i hope this helps|great question!|you've got this)\b", re.IGNORECASE)),
]

LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$")


@dataclass
class Finding:
    file: str
    line: int
    check: str
    severity: str  # FAIL or WARN
    message: str
    snippet: str = ""


def strip_frontmatter(lines: list[str], filepath: str) -> tuple[int, list[Finding]]:
    """Parse leading YAML frontmatter if present; return body start index (0-based) and findings."""
    findings: list[Finding] = []
    if not lines or lines[0].strip() != "---":
        return 0, findings

    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() in ("---", "..."):
            end_idx = i
            break
    if end_idx is None:
        return 0, findings

    fm_lines = lines[1:end_idx]
    desc_value: str | None = None
    desc_line = 2

    i = 0
    while i < len(fm_lines):
        raw = fm_lines[i]
        m = re.match(r"^description\s*:\s*(.*)$", raw)
        if m:
            desc_line = i + 2
            val = m.group(1).strip()
            if val in (">", ">-", "|", "|-"):
                parts: list[str] = []
                i += 1
                while i < len(fm_lines) and (fm_lines[i].startswith(" ") or fm_lines[i].startswith("\t") or fm_lines[i].strip() == ""):
                    if fm_lines[i].strip():
                        parts.append(fm_lines[i].strip())
                    i += 1
                desc_value = " ".join(parts).strip()
                continue
            desc_value = val.strip("\"'")
        i += 1

    if desc_value is None or desc_value == "":
        findings.append(Finding(filepath, 1, "A-1", "FAIL", "Frontmatter missing non-empty `description` (target 50-160 chars)."))
    elif len(desc_value) < 50 or len(desc_value) > 160:
        findings.append(
            Finding(
                filepath,
                desc_line,
                "A-1",
                "FAIL",
                f"Frontmatter `description` length is {len(desc_value)} chars (target 50-160).",
                desc_value[:100],
            )
        )
    return end_idx + 1, findings


def is_external_or_anchor(target: str) -> bool:
    return (
        target.startswith("#")
        or target.startswith("http://")
        or target.startswith("https://")
        or target.startswith("mailto:")
        or target.startswith("tel:")
        or target.startswith("data:")
    )


def count_words(text: str) -> int:
    cleaned = re.sub(r"`[^`]*`", " code ", text)
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
    return len(re.findall(r"\b[\w'-]+\b", cleaned))


def check_file(path: Path, root: Path | None = None) -> list[Finding]:
    rel_name = str(path.relative_to(root)) if root and path.is_relative_to(root) else str(path)
    raw_text = path.read_text(encoding="utf-8", errors="replace")
    lines = raw_text.splitlines()
    findings: list[Finding] = []

    start_idx, fm_findings = strip_frontmatter(lines, rel_name)
    findings.extend(fm_findings)

    in_fence = False
    fence_char = ""
    fence_len = 0

    prev_heading: tuple[int, int, str] | None = None  # (line_no, level, text)
    saw_body_since_heading = False
    section_heading: tuple[int, int, str] | None = None
    section_words = 0

    prev_blank = True
    in_table = False

    def flush_section() -> None:
        nonlocal section_heading, section_words
        if section_heading is None:
            return
        h_line, h_level, h_text = section_heading
        if h_level >= 2 and section_words > 0:
            if section_words < 40:
                findings.append(
                    Finding(
                        rel_name,
                        h_line,
                        "A-5",
                        "WARN",
                        f"Section '{h_text}' is short ({section_words} words; advisory range 40-300).",
                    )
                )
            elif section_words > 300:
                findings.append(
                    Finding(
                        rel_name,
                        h_line,
                        "A-5",
                        "WARN",
                        f"Section '{h_text}' is long ({section_words} words; advisory range 40-300).",
                    )
                )

    for idx in range(start_idx, len(lines)):
        line_no = idx + 1
        line = lines[idx]
        stripped = line.strip()

        # Track fenced code blocks accurately
        fm = FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len and stripped == marker:
                in_fence = False
                fence_char = ""
                fence_len = 0
            saw_body_since_heading = True
            prev_blank = False
            in_table = False
            continue

        if in_fence:
            continue

        if not stripped:
            prev_blank = True
            in_table = False
            continue

        # MDX imports / HTML comments
        if stripped.startswith("import ") or stripped.startswith("<!--"):
            continue

        # Headings
        hm = HEADING_RE.match(stripped)
        if hm:
            level = len(hm.group(1))
            heading_text = hm.group(2).strip()
            norm_heading = re.sub(r"[^a-z0-9\s]", "", heading_text.lower()).strip()

            if prev_heading is not None and not saw_body_since_heading:
                findings.append(
                    Finding(
                        rel_name,
                        prev_heading[0],
                        "A-4",
                        "FAIL",
                        f"Heading '{prev_heading[2]}' is immediately followed by another heading with no body text.",
                        stripped,
                    )
                )

            if prev_heading is not None and level > prev_heading[1] + 1:
                findings.append(
                    Finding(
                        rel_name,
                        line_no,
                        "A-3",
                        "FAIL",
                        f"Heading level skipped from H{prev_heading[1]} to H{level}.",
                        stripped,
                    )
                )

            if norm_heading in GENERIC_HEADINGS:
                findings.append(
                    Finding(
                        rel_name,
                        line_no,
                        "A-3",
                        "FAIL",
                        f"Generic heading '{heading_text}' lacks out-of-context meaning.",
                        stripped,
                    )
                )

            flush_section()
            section_heading = (line_no, level, heading_text)
            section_words = 0
            prev_heading = (line_no, level, heading_text)
            saw_body_since_heading = False
            prev_blank = True
            in_table = False
            continue

        saw_body_since_heading = True
        section_words += count_words(stripped)

        # Tables (A-6)
        if "|" in stripped and (stripped.startswith("|") or TABLE_SEP_RE.match(stripped) or in_table):
            if TABLE_SEP_RE.match(stripped):
                in_table = True
            else:
                in_table = True
                row = stripped
                if row.startswith("|"):
                    row = row[1:]
                if row.endswith("|"):
                    row = row[:-1]
                # Split unescaped pipes
                cells = re.split(r"(?<!\\)\|", row)
                if len(cells) >= 2 and any(c.strip() == "" for c in cells):
                    findings.append(
                        Finding(
                            rel_name,
                            line_no,
                            "A-6",
                            "FAIL",
                            "Table row contains an empty cell (use 'None' or 'N/A').",
                            stripped[:120],
                        )
                    )
        else:
            in_table = False

        # Paragraph-leading ambiguous pronouns (A-8)
        is_block_start = prev_blank and not re.match(r"^([-*+]\s|\d+\.\s|>\s|\||!\[|<)", stripped)
        if is_block_start and LEADING_PRONOUN_RE.match(stripped):
            findings.append(
                Finding(
                    rel_name,
                    line_no,
                    "A-8",
                    "FAIL",
                    "Paragraph opens with an ambiguous pronoun; name the concrete subject instead.",
                    stripped[:120],
                )
            )

        # Links (A-9 + broken local links)
        for lm in LINK_RE.finditer(stripped):
            link_text = re.sub(r"[`*_]", "", lm.group(1)).strip().lower()
            target = lm.group(2).strip()
            if link_text in WEAK_LINK_TEXT:
                findings.append(
                    Finding(
                        rel_name,
                        line_no,
                        "A-9",
                        "FAIL",
                        f"Link text '{lm.group(1)}' does not name its destination.",
                        lm.group(0),
                    )
                )
            if not is_external_or_anchor(target):
                rel_target = unquote(target.split("#", 1)[0].split("?", 1)[0])
                if rel_target and not rel_target.startswith("/"):
                    resolved = (path.parent / rel_target).resolve()
                    if not resolved.exists():
                        findings.append(
                            Finding(
                                rel_name,
                                line_no,
                                "LNK",
                                "FAIL",
                                f"Broken relative link target '{target}'.",
                                lm.group(0),
                            )
                        )

        prose_only = re.sub(r"`[^`]*`", " ", stripped)

        # EPPO linear-book dependency hints (WARN)
        em = EPPO_LINEAR_RE.search(prose_only)
        if em:
            findings.append(
                Finding(
                    rel_name,
                    line_no,
                    "EPPO",
                    "WARN",
                    f"Linear-book phrase '{em.group(0)}' weakens standalone retrieval; name the subject or link directly.",
                    stripped[:120],
                )
            )

        # High-precision AI-tell phrase hints (WARN)
        for tell_name, pattern in AI_TELL_PATTERNS:
            tm = pattern.search(prose_only)
            if tm:
                findings.append(
                    Finding(
                        rel_name,
                        line_no,
                        f"AI-TELL:{tell_name}",
                        "WARN",
                        f"Possible AI-writing tell '{tm.group(0)}'.",
                        stripped[:120],
                    )
                )

        prev_blank = False

    flush_section()
    return findings


def iter_doc_files(paths: Iterable[str]) -> list[Path]:
    files: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if p.is_file():
            files.append(p)
        elif p.is_dir():
            for child in sorted(p.rglob("*")):
                if child.is_file() and child.suffix.lower() in DOC_EXTENSIONS:
                    if not any(part.startswith(".") or part == "node_modules" for part in child.parts):
                        files.append(child)
    return files


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Static pre-checker for Markdown/MDX documentation.")
    parser.add_argument("paths", nargs="+", help="Markdown/MDX files or directories to check.")
    parser.add_argument("--json", action="store_true", help="Emit findings as JSON.")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any FAIL findings are reported.")
    args = parser.parse_args(argv)

    files = iter_doc_files(args.paths)
    if not files:
        print("No documentation files found.", file=sys.stderr)
        return 2

    cwd = Path.cwd()
    all_findings: list[Finding] = []
    for f in files:
        all_findings.extend(check_file(f.resolve(), cwd))

    fail_count = sum(1 for item in all_findings if item.severity == "FAIL")
    warn_count = sum(1 for item in all_findings if item.severity == "WARN")

    if args.json:
        print(
            json.dumps(
                {
                    "files_checked": len(files),
                    "fails": fail_count,
                    "warnings": warn_count,
                    "findings": [asdict(f) for f in all_findings],
                },
                indent=2,
            )
        )
    else:
        print(f"Checked {len(files)} file(s): {fail_count} FAIL, {warn_count} WARN")
        if all_findings:
            print("")
            print("| File | Line | Check | Severity | Message |")
            print("|---|---:|---|---|---|")
            for f in all_findings:
                msg = f.message.replace("|", "\\|")
                print(f"| `{f.file}` | {f.line} | `{f.check}` | {f.severity} | {msg} |")

    if args.strict and fail_count > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
