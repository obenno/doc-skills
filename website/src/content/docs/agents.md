---
title: Using doc-skills with AI agents
description: Connect coding agents to doc-skills via SKILL.md installation, llms.txt endpoints, per-page Markdown mirrors, and a single copy-paste prompt.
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

## Unified agent setup prompt

Paste this prompt into Antigravity, Claude Code, Codex, Gemini CLI, or Cursor to install and apply `doc-skills` in any repository:

```text
Install and use obenno/doc-skills for documentation tasks in this repository:

1. If the skills are not yet installed in `.agents/skills/` or `~/.agents/skills/`, install them via:
   `npx skills add obenno/doc-skills`
   (Offline fallback: read the local `skills/doc-writing/SKILL.md`, `skills/doc-audit/SKILL.md`, and `skills/release-notes/SKILL.md` files directly.)
2. Choose the matching workflow:
   - Authoring, restructuring, or syncing docs with code: follow `doc-writing` (ground in source truth, profile the 4 facets in `references/facet-profiles.md`, plan IA, draft, verify code/links, then invoke `doc-audit`).
   - Reviewing or polishing existing pages: follow `doc-audit` (run `python3 <skill-dir>/scripts/check_doc.py <paths> --strict` first, then run the requested lenses; freeze all facts, code, flags, paths, URLs, and UI labels).
   - Drafting changelogs or release notes: follow `release-notes` (confirm range, read diffs for vague PRs, match existing CHANGELOG.md, include 4-part breaking-change migrations and triage footer).
3. Never invent defaults, limits, roles, versions, or benchmarks; mark missing facts `[writer to confirm]`.
```
