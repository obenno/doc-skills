---
title: Using doc-skills with AI agents
description: Connect coding agents to doc-skills via SKILL.md installation, llms.txt endpoints, per-page Markdown mirrors, and goal-scoped copy-paste prompts.
---

`doc-skills` ships both installable `SKILL.md` packages and machine-readable documentation endpoints so AI coding agents can read, audit, and author documentation accurately with minimal token waste.

## Machine-readable documentation endpoints

Every page on this site exposes clean Markdown without navigation chrome or anchor noise:

| Endpoint | Purpose |
|---|---|
| [`/doc-skills/llms.txt`](/doc-skills/llms.txt) | Compact site directory listing canonical pages and descriptions |
| [`/doc-skills/llms-full.txt`](/doc-skills/llms-full.txt) | Complete compiled Markdown documentation set |
| [`/doc-skills/llms-small.txt`](/doc-skills/llms-small.txt) | Condensed Markdown set for tighter context windows |
| `<page-url>.md` | Per-page raw Markdown mirror advertised via `<link rel="alternate" type="text/markdown">` (e.g., [`/doc-skills/skills/doc-audit.md`](/doc-skills/skills/doc-audit.md)) |

## Goal-scoped agent prompts

Choose the copy-paste prompt that matches your intended outcome in Antigravity, Claude Code, Codex, Gemini CLI, or Cursor. Each prompt checks local installation first, asks before installing or editing outside your requested scope, and states what the agent should return.

### Author or update documentation (`doc-writing`)

Use this prompt when creating new pages, restructuring navigation, or syncing documentation with codebase changes:

```text
Author or update documentation in this repository using obenno/doc-skills (doc-writing).
Check whether doc-writing is installed in .agents/skills/ or ~/.agents/skills/ (or available locally at skills/doc-writing/SKILL.md). If installation is needed, ask before running `npx skills add obenno/doc-skills`.
Confirm the target documentation files and scope if I have not named them yet. Follow the 5-step doc-writing workflow: ground every claim in source truth, profile the 4 facets, plan IA and goal-scoped agent prompts, draft grounded prose, verify commands/links/builds, and run doc-audit (or its fallback checklist).
Mark missing facts [writer to confirm] rather than guessing, and ask before modifying files outside the documentation scope. Return a concise summary of the active facet profile, files updated, verification checks run, and any open gaps.
```

### Audit or polish existing documentation (`doc-audit`)

Use this prompt to review existing docs without edits (Audit mode) or apply verified fixes while freezing all facts and literals (Fix mode):

```text
Audit or polish existing documentation in this repository using obenno/doc-skills (doc-audit).
Check whether doc-audit is installed in .agents/skills/ or ~/.agents/skills/ (or available locally at skills/doc-audit/SKILL.md). If installation is needed, ask before running `npx skills add obenno/doc-skills --skill doc-audit`.
Confirm the target files, mode (read-only Audit mode by default, or Fix mode), and lenses (AI Chunking & SEO/AEO, Cold-Reader Prerequisites, Human Voice) if I have not specified them. Load only the requested lens references and preserve all facts, code blocks, flags, paths, URLs, and UI labels verbatim.
In Audit mode, leave files untouched and return ranked findings with concrete fixes. In Fix mode, edit only the requested files and return a short summary of verified changes and any [writer to confirm] items.
```

### Draft release notes or changelog entries (`release-notes`)

Use this prompt to compile user-facing release notes or update `CHANGELOG.md` from git history, PRs, or diffs:

```text
Draft release notes or CHANGELOG.md entries for this repository using obenno/doc-skills (release-notes).
Check whether release-notes is installed in .agents/skills/ or ~/.agents/skills/ (or available locally at skills/release-notes/SKILL.md). If installation is needed, ask before running `npx skills add obenno/doc-skills --skill release-notes`.
Confirm the commit/tag range, release version, and whether to return a draft or update CHANGELOG.md before modifying any files. Inspect underlying diffs for vague commits or PRs, match existing changelog conventions, include 4-part breaking-change migrations where needed, and append the triage footer.
Return the compiled release notes (or summary of CHANGELOG.md edits) and any [writer to confirm] items.
```
