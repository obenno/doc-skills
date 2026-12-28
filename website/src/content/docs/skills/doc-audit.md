---
title: Audit docs with doc-audit
description: Run standalone documentation audits and surgical fixes across AI chunking, cold-reader prerequisites, and de-AI prose with zero runtime dependencies.
---

The `doc-audit` skill reviews or surgically fixes Markdown and MDX documentation while freezing every fact, code block, flag, path, URL, UI label, and house term. Use this guide to install and run `doc-audit` standalone across any agent or repository with zero external runtime dependencies.

## Prerequisites

Confirm these requirements before running `doc-audit`:

- An AI coding agent supporting `SKILL.md` directories (Antigravity, Claude Code, Codex, Gemini CLI, or Cursor).
- `skills/doc-audit/` installed in `.agents/skills/` or `~/.agents/skills/` (works standalone with zero dependency on `doc-writing` or `release-notes`).

## Choose an audit mode and lenses

Ask for **Audit mode** (read-only ranked report, the default) or **Fix mode** (targeted edits + verification), and select any combination of three disclosed lenses:

| Lens | Disclosed Reference | Primary Focus | Exit Gate / Output |
|---|---|---|---|
| AI Chunking and SEO/AEO | `references/ai-seo-aeo.md` | RAG retrieval, search intent, standalone EPPO passages, agent-prompt completeness, release-day scope (no preview leakage or stale single-mode claims), heading grammar, non-empty sections, decision rationale, and out-of-scope handoffs | `A-1`–`A-10` pass/fail table + 10-test SEO/AEO gate |
| Cold-Reader Prerequisite Gaps | `references/prereq-cold-audit.md` | Missing accounts, OS permissions, containers, reference DBs, `.bai`/`.tbi` indexes, input-data hygiene invariants, or setup steps on task pages | End-state sentence + `Late`/`Missing` table (`Blocks` first) + `[writer to confirm]` |
| Human Voice and De-AI Prose | `references/de-ai-prose.md` | Stripping promotional vocab, numeric bold/backtick spam in tables, methodology-first openings, stiff headings, filler intros/outros, and hedging stacks from docs, READMEs, and changelogs | Ranked tells or clean rewrite + 8-point fact-preservation self-check |

When you request a full audit without naming lenses, `doc-audit` runs **AI Chunking and SEO/AEO** plus **Human Voice** on every page and adds **Cold-Reader Prerequisite Gaps** on task pages.

### Context-isolated cold-reader auditing

Authoring agents fill missing steps from repository memory. When subagent dispatch is supported, `doc-audit` launches a read-only subagent given **only** the target page text and `references/prereq-cold-audit.md`, requiring explicit on-page evidence for every flagged prerequisite gap.

## Example prompts

State the target files, mode (audit vs. fix), and any lenses you want applied:

```text
Run doc-audit in Audit mode on docs/quickstart.md using all three lenses and rank blocking findings first.
```

```text
Humanize README.md using doc-audit in Fix mode without altering commands, flags, links, or version numbers.
```
