---
name: doc-audit
description: >-
  Audit or surgically polish technical documentation pages across three
  composable lenses: AI chunking and content-level SEO/AEO, cold-reader
  prerequisite gap checking, and de-AI human prose editing. Use when asked to
  review, audit, check AI readability, optimize docs for search or answer
  engines, find missing prerequisites in a tutorial or quickstart, or humanize
  AI-drafted docs, READMEs, or release notes.
---

# Documentation Audit & Polish

Evaluate and tighten documentation pages without losing technical accuracy or house voice. Runs standalone on any Markdown/MDX docs repo or as the final gate of `doc-writing`.

## Ground Rules

These invariants override every stylistic or optimization suggestion:

1. **Preserve every fact:** Keep all claims, numbers, defaults, limits, versions, plans, roles, warnings, and exceptions intact. Mark missing facts `[writer to confirm]` rather than inventing them.
2. **Freeze literal content:** Keep code blocks, inline code, CLI flags, API symbols, config keys, file paths, URLs, UI labels, error strings, and frontmatter values verbatim. Only change link text when it fails to name its destination.
3. **House style wins:** Check nearby pages, style guides, and glossaries first; follow house conventions whenever they allow a pattern this audit flags.
4. **Respect requested scope:** Edit only the files or passages requested. In Audit mode, report findings without modifying files.

## Mode & Lens Selection

1. **Pick mode:**
   - **Audit mode** (default when asked to review, check, audit, score, or explain): return prioritized findings without editing files.
   - **Fix mode** (when asked to fix, rewrite, humanize, optimize, or polish): apply only verified failing items, leave passing text untouched, and summarize changes.
2. **Select lenses** (load only the referenced file(s) needed for the request):
   - **AI Chunking & SEO/AEO** → read [references/ai-seo-aeo.md](references/ai-seo-aeo.md). Use for AI readability, RAG chunking, search intent, discoverability, and answer-engine checks.
   - **Cold-Reader Prerequisite Gaps** → read [references/prereq-cold-audit.md](references/prereq-cold-audit.md). Use for tutorials, quickstarts, setup guides, and how-to pages.
   - **Human Voice & De-AI Polish** → read [references/de-ai-prose.md](references/de-ai-prose.md). Use for de-AI rewrites, tightening prose, READMEs, and release notes.
   - When the user asks for a full doc audit with no specific lens named, run **AI Chunking & SEO/AEO** + **Human Voice** on all pages, plus **Cold-Reader Prerequisite Gaps** on task pages.

## Workflow

### 1. Run Deterministic Pre-Check

When running in a workspace with Python 3 available, execute the bundled static linter first to catch mechanical defects reliably across all target files:

```bash
python3 scripts/check_doc.py <path-or-glob...>
```

Treat script output as objective baseline evidence (frontmatter length, bare headings, empty sections, section word counts, blank table cells, leading pronouns, weak link text, broken local links, high-confidence AI-tell hits).

**Done when:** Baseline static findings are collected (or noted unavailable if no shell tool exists).

### 2. Run Selected Lens Rubrics

Execute each selected lens using its disclosed reference file:

- Combine mechanical script hits with semantic judgment from the lens rubric.
- For **Cold-Reader Prerequisite Gaps**, dispatch an isolated subagent given *only* the target page text and [references/prereq-cold-audit.md](references/prereq-cold-audit.md) whenever subagent delegation is supported.
- Rank findings by reader impact: factual/blocking gaps first, retrieval/discoverability defects second, prose polish third.

**Done when:** Every selected lens's checklist or gate has an explicit pass/fail or finding result.

### 3. Deliver Report or Verified Fix

- **Audit mode:** Return one concise report per page ordered by impact:
  - Summary verdict + static check table (`ID | Status | Line / Passage`).
  - Ranked findings (`Location | Rule/Tell | Reader impact | Concrete fix`).
  - For prerequisite audits: end-state sentence, `Late`/`Missing` table (`Blocks` first), then one-line list of `Stated`/`Linked` items.
- **Fix mode:** Apply targeted edits, re-run `scripts/check_doc.py` to confirm zero regressions on fixed mechanical checks, verify every fact and literal token survived unchanged, and return a 3–6 bullet change summary plus any `[writer to confirm]` items.

**Done when:** Every blocking finding is either reported with an actionable fix (Audit mode) or cleanly resolved and re-checked (Fix mode).
