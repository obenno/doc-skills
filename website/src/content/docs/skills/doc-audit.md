---
title: Audit docs with doc-audit and check_doc.py
description: Run standalone documentation audits and surgical fixes across AI chunking, cold-reader prerequisites, and de-AI prose, plus use the check_doc.py CLI.
---

The `doc-audit` skill reviews or surgically fixes Markdown and MDX documentation while freezing every fact, code block, flag, path, URL, UI label, and house term. Use this guide to run `doc-audit` standalone or invoke its zero-dependency static pre-checker CLI `check_doc.py` locally and in CI.

## Prerequisites

Confirm these requirements before running `doc-audit`:

- `skills/doc-audit/` installed in `.agents/skills/` or `~/.agents/skills/` (works standalone with zero dependency on `doc-writing` or `release-notes`).
- Python 3.10 or later installed if you run `scripts/check_doc.py` locally or in CI (uses Python standard library only).

## Choose an audit mode and lenses

Ask for **Audit mode** (read-only ranked report, the default) or **Fix mode** (targeted edits + verification), and select any combination of three disclosed lenses:

| Lens | Disclosed Reference | Primary Focus | Exit Gate / Output |
|---|---|---|---|
| AI Chunking and SEO/AEO | `references/ai-seo-aeo.md` | RAG retrieval, search intent, standalone EPPO passages, heading grammar, condition-before-instruction | `A-1`–`A-10` pass/fail table + 10-test SEO/AEO gate |
| Cold-Reader Prerequisite Gaps | `references/prereq-cold-audit.md` | Missing accounts, OS permissions, containers, reference DBs, `.bai`/`.tbi` indexes, or setup steps on task pages | End-state sentence + `Late`/`Missing` table (`Blocks` first) + `[writer to confirm]` |
| Human Voice and De-AI Prose | `references/de-ai-prose.md` | Stripping promotional vocab, filler intros/outros, hedging stacks, and AI residue from docs, READMEs, and changelogs | Ranked tells or clean rewrite + 8-point fact-preservation self-check |

When you request a full audit without naming lenses, `doc-audit` runs **AI Chunking and SEO/AEO** plus **Human Voice** on every page and adds **Cold-Reader Prerequisite Gaps** on task pages.

### Context-isolated cold-reader auditing

Authoring agents fill missing steps from repository memory. When subagent dispatch is supported, `doc-audit` launches a read-only subagent given **only** the target page text and `references/prereq-cold-audit.md`, requiring explicit on-page evidence for every flagged prerequisite gap.

## Static pre-checker CLI reference (`check_doc.py`)

`skills/doc-audit/scripts/check_doc.py` scans `.md`, `.mdx`, and `.qmd` files deterministically while ignoring fenced code blocks and inline code spans.

### Command synopsis and options

```bash
python3 skills/doc-audit/scripts/check_doc.py <path...> [--json] [--strict]
```

| Argument or Flag | Type | Default | Behavior |
|---|---|---|---|
| `paths` | Positional (1+) | Required | Files or directories to scan recursively (skips hidden directories and `node_modules`) |
| `--json` | Boolean flag | `false` | Emits JSON (`files_checked`, `fails`, `warnings`, `findings`) instead of a Markdown table |
| `--strict` | Boolean flag | `false` | Exits with status `1` when one or more `FAIL` findings exist |

### Exit codes

| Exit Code | Meaning |
|---|---|
| `0` | Scan completed with zero `FAIL` findings (or `--strict` omitted) |
| `1` | `--strict` enabled and at least one `FAIL` finding detected |
| `2` | No `.md`, `.mdx`, or `.qmd` files found at the provided paths |

### Checks enforced by `check_doc.py`

| Check ID | Severity | Mechanical Condition Detected |
|---|---|---|
| `A-1` | `FAIL` | YAML frontmatter present with missing `description` or length outside 50–160 characters |
| `A-3` | `FAIL` | Generic bare headings (`Overview`, `Details`, `Introduction`, `General`) or skipped heading levels (`H1` to `H3`) |
| `A-4` | `FAIL` | Consecutive headings with no intervening body text |
| `A-5` | `WARN` | Section word count outside the advisory 40–300 word window |
| `A-6` | `FAIL` | Markdown table row with an empty cell (use `None` or `N/A`) |
| `A-8` | `FAIL` | Paragraph opening with an ambiguous pronoun (`It`, `This`, `They`, `These`, `Those`) |
| `A-9` | `FAIL` | Non-descriptive link text (`here`, `click here`, `see below`, `above`, `link`, `read more`) |
| `LNK` | `FAIL` | Broken relative file link target |
| `EPPO` | `WARN` | Linear-book phrase (`as mentioned above`, `in the previous chapter`, `in the next section`) |
| `AI-TELL:*` | `WARN` | High-precision promotional vocabulary, ceremonial intros, recap outros, hedging stacks, or chat residue |

### Example strict CI command and output

```bash
python3 skills/doc-audit/scripts/check_doc.py docs/ --json --strict
```

```json
{
  "files_checked": 3,
  "fails": 0,
  "warnings": 0,
  "findings": []
}
```
