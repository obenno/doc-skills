---
title: Audit docs with doc-audit and check_doc.py
description: Run standalone documentation audits and surgical fixes across AI chunking, cold-reader prerequisites, and de-AI prose, plus use the check_doc.py CLI.
---

# Audit docs with doc-audit and check_doc.py

The `doc-audit` skill reviews or surgically fixes Markdown and MDX documentation without altering facts, code, flags, paths, UI labels, or house terminology. Use this guide to run `doc-audit` standalone on any docs repository or invoke its zero-dependency static pre-checker CLI `check_doc.py` directly in local workflows and CI.

## Prerequisites

Confirm these requirements before running `doc-audit`:

- `skills/doc-audit/` installed in your workspace `.agents/skills/` or global `~/.agents/skills/` directory (no dependency on `doc-writing` or `release-notes`).
- Python 3.10 or later installed if you want to run `scripts/check_doc.py` locally or in CI (zero third-party Python packages required).

## Choose an audit mode and lenses

Specify whether you want a read-only report (**Audit mode**, the default) or targeted edits (**Fix mode**), then choose one, two, or all three lenses. Each lens loads its disclosed reference file only when selected.

| Lens | Reference File | Best Used For | Key Gate or Output |
|---|---|---|---|
| AI Chunking and SEO/AEO | [ai-seo-aeo.md](../skills/doc-audit/references/ai-seo-aeo.md) | Checking RAG retrieval, search intent, standalone passages, and answer quality | `A-1`–`A-10` pass/fail table + 10-test SEO/AEO gate |
| Cold-Reader Prerequisite Gaps | [prereq-cold-audit.md](../skills/doc-audit/references/prereq-cold-audit.md) | Reviewing tutorials, quickstarts, setup guides, and how-to pages | End-state sentence + `Late`/`Missing` table (`Blocks` first) + `[writer to confirm]` |
| Human Voice and De-AI Prose | [de-ai-prose.md](../skills/doc-audit/references/de-ai-prose.md) | Polishing AI-drafted docs, READMEs, and release notes | Ranked tells report or clean rewrite + 8-point fact-preservation self-check |

When you request a general audit without naming specific lenses, `doc-audit` runs **AI Chunking and SEO/AEO** plus **Human Voice** on all pages, and adds **Cold-Reader Prerequisite Gaps** on task pages.

### Run cold-reader prerequisite checks in isolation

Authoring agents often overlook missing setup steps because repository context sits in their memory. When subagent delegation is available, `doc-audit` launches a read-only subagent given **only** the target page text and [prereq-cold-audit.md](../skills/doc-audit/references/prereq-cold-audit.md), surfacing missing accounts, OS permissions, container runtimes, reference databases, or pre-indexed input files (such as `.bai` or `.tbi`) based strictly on on-page evidence. If subagent dispatch is unavailable, the agent executes the same on-page evidence rubric directly.

## Static pre-checker CLI reference (`check_doc.py`)

`skills/doc-audit/scripts/check_doc.py` runs fast, deterministic mechanical checks across `.md`, `.mdx`, and `.qmd` files while ignoring content inside fenced code blocks (`` ``` `` and `~~~`).

### Command synopsis and options

```bash
python3 skills/doc-audit/scripts/check_doc.py <path...> [--json] [--strict]
```

| Argument or Flag | Type | Default | Behavior |
|---|---|---|---|
| `paths` | Positional (1 or more) | Required | One or more Markdown/MDX files or directories to scan recursively (skips hidden directories and `node_modules`) |
| `--json` | Boolean flag | `false` | Emits structured JSON (`files_checked`, `fails`, `warnings`, `findings`) instead of a Markdown table |
| `--strict` | Boolean flag | `false` | Exits with code `1` whenever at least one `FAIL` finding is reported (suitable for CI gates) |

### Exit codes

| Exit Code | Meaning |
|---|---|
| `0` | Scan completed with zero `FAIL` findings (or `--strict` was not set) |
| `1` | `--strict` was enabled and one or more `FAIL` findings were detected |
| `2` | No matching `.md`, `.mdx`, or `.qmd` files were found at the supplied paths |

### Deterministic checks enforced

| Check ID | Severity | What `check_doc.py` Detects |
|---|---|---|
| `A-1` | `FAIL` | YAML frontmatter present with a missing `description` or a length outside 50–160 characters |
| `A-3` | `FAIL` | Bare generic headings (`Overview`, `Details`, `Introduction`, `General`) or skipped heading levels (`H1` to `H3`) |
| `A-4` | `FAIL` | Consecutive headings with no intervening body text |
| `A-5` | `WARN` | Section word count outside the advisory 40–300 word chunking window |
| `A-6` | `FAIL` | Markdown table rows containing blank cells (use `None` or `N/A`) |
| `A-8` | `FAIL` | Paragraphs opening with ambiguous pronouns (`It`, `This`, `They`, `These`, `Those`) without a following noun |
| `A-9` | `FAIL` | Non-descriptive link text (`here`, `click here`, `see below`, `above`, `link`, `read more`) |
| `LNK` | `FAIL` | Relative file links whose target path does not exist on disk |
| `EPPO` | `WARN` | Linear-book dependency phrases (`as mentioned above`, `in the previous chapter`, `in the next section`) |
| `AI-TELL:*` | `WARN` | High-precision promotional vocabulary, ceremonial intros, recap outros, hedging stacks, and chat residue |

### Example CLI run and JSON output

Run the checker in strict JSON mode in CI or before committing documentation changes:

```bash
python3 skills/doc-audit/scripts/check_doc.py docs/ --json --strict
```

Example JSON output when every check passes:

```json
{
  "files_checked": 3,
  "fails": 0,
  "warnings": 0,
  "findings": []
}
```
