---
title: Audit docs with doc-audit
description: Run standalone documentation audits and surgical fixes across AI chunking, cold-reader prerequisites, and de-AI prose with zero runtime dependencies.
---

# Audit docs with doc-audit

The `doc-audit` skill reviews or surgically fixes Markdown and MDX documentation without altering facts, code, flags, paths, UI labels, or house terminology. Use this guide to install and run `doc-audit` standalone on any docs repository with zero Python, Node, or external runtime dependencies.

## Prerequisites

Confirm these requirements before running `doc-audit`:

- An AI coding agent that supports `SKILL.md` directories (Antigravity, Claude Code, Codex, Gemini CLI, or Cursor).
- `skills/doc-audit/` installed in your workspace `.agents/skills/` or global `~/.agents/skills/` directory (works standalone with zero dependency on `doc-writing` or `release-notes`).

## Choose an audit mode and lenses

Specify whether you want a read-only report (**Audit mode**, the default) or targeted edits (**Fix mode**), then select one, two, or all three lenses. Each lens loads its disclosed reference file only when requested.

| Lens | Reference File | Best Used For | Key Gate or Output |
|---|---|---|---|
| AI Chunking and SEO/AEO | [ai-seo-aeo.md](../skills/doc-audit/references/ai-seo-aeo.md) | Checking RAG retrieval, search intent, standalone EPPO passages, agent-prompt completeness, release-day scope (no preview leakage or stale single-mode claims), heading grammar, non-empty sections, decision rationale, and out-of-scope handoffs | `A-1`–`A-10` pass/fail table + 10-test SEO/AEO gate |
| Cold-Reader Prerequisite Gaps | [prereq-cold-audit.md](../skills/doc-audit/references/prereq-cold-audit.md) | Reviewing tutorials, quickstarts, setup guides, and how-to pages (including input-data hygiene invariants) | End-state sentence + `Late`/`Missing` table (`Blocks` first) + `[writer to confirm]` |
| Human Voice and De-AI Prose | [de-ai-prose.md](../skills/doc-audit/references/de-ai-prose.md) | Polishing AI-drafted docs, benchmarks/tables (removing numeric bold/backtick spam, methodology-first openings, stiff headings), READMEs, and release notes | Ranked tells report or clean rewrite + 8-point fact-preservation self-check |

When you request a general audit without naming specific lenses, `doc-audit` runs **AI Chunking and SEO/AEO** plus **Human Voice** on all pages, and adds **Cold-Reader Prerequisite Gaps** on task pages.

### Run cold-reader prerequisite checks in isolation

Authoring agents often overlook missing setup steps because repository context sits in their memory. When subagent delegation is available, `doc-audit` launches a read-only subagent given **only** the target page text and [prereq-cold-audit.md](../skills/doc-audit/references/prereq-cold-audit.md), surfacing missing accounts, OS permissions, container runtimes, reference databases, or pre-indexed input files (such as `.bai` or `.tbi`) based strictly on on-page evidence. If subagent dispatch is unavailable, the agent executes the same on-page evidence rubric directly.

## Example prompts

State the target files, mode (audit vs. fix), and any specific lenses you want applied:

```text
Run doc-audit in Audit mode on docs/quickstart.md using all three lenses and report blocking findings first.
```

```text
Humanize README.md using doc-audit in Fix mode without altering commands, flags, links, or version numbers.
```
