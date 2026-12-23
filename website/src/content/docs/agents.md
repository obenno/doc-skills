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

Choose the copy-paste prompt that matches your intended outcome in Antigravity, Claude Code, Codex, Gemini CLI, or Cursor. Each prompt checks local installation first, installs autonomously via the verified non-interactive `skills` CLI if missing, executes end-to-end when scope is clear, pauses only on missing targets or out-of-scope edits, and verifies its output.

### Author or update documentation (`doc-writing`)

Use this prompt when creating new pages, restructuring navigation, or syncing documentation with codebase changes:

```text
Author or update documentation in this repository using obenno/doc-skills (`doc-writing`).
Reference: https://obenno.github.io/doc-skills/skills/doc-writing.md (fallback: installed `SKILL.md` or local `skills/doc-writing/SKILL.md`).

Check `.agents/skills/doc-writing/SKILL.md`, `~/.agents/skills/doc-writing/SKILL.md`, or local `skills/doc-writing/SKILL.md`. If missing, install autonomously with `npx skills add obenno/doc-skills -y` and verify the installed `SKILL.md` (with valid `name`/`description` frontmatter) and `references/` directory exist (if installation fails twice, stop with exact stderr).

Inspect the repo's docs tree, manifests, and recent changes first. If target files or scope are clear, run the 5-step `doc-writing` workflow end-to-end (ground in source truth & 4-facet profile, plan IA, draft grounded prose, verify commands/links/builds, and run `doc-audit` or its fallback checklist); otherwise ask once for the target scope. Mark missing facts `[writer to confirm]`, and pause before editing non-doc source files or deleting pages.

Return active facet profile, files changed, verification results, and open `[writer to confirm]` gaps.
```

### Audit or polish existing documentation (`doc-audit`)

Use this prompt to review existing docs without edits (Audit mode) or apply verified fixes while freezing all facts and literals (Fix mode):

```text
Audit or polish documentation in this repository using obenno/doc-skills (`doc-audit`).
Reference: https://obenno.github.io/doc-skills/skills/doc-audit.md (fallback: installed `SKILL.md` or local `skills/doc-audit/SKILL.md`).

Check `.agents/skills/doc-audit/SKILL.md`, `~/.agents/skills/doc-audit/SKILL.md`, or local `skills/doc-audit/SKILL.md`. If missing, install autonomously with `npx skills add obenno/doc-skills --skill doc-audit -y` and verify `SKILL.md` (with valid `name`/`description` frontmatter) and `references/` exist (if installation fails twice, stop with exact stderr).

Inspect the target docs first; if I have not named target files, ask once before proceeding. Default to read-only Audit mode unless I explicitly request Fix mode, and load only the requested lenses (AI Chunking & SEO/AEO, Cold-Reader Prerequisites, Human Voice). Preserve all facts, code blocks, flags, paths, URLs, and UI labels verbatim.

In Audit mode, leave files untouched and return ranked findings with concrete fixes. In Fix mode, edit only requested files, verify links/builds if available, and return verified changes plus any `[writer to confirm]` items.
```

### Draft release notes or changelog entries (`release-notes`)

Use this prompt to compile user-facing release notes or update `CHANGELOG.md` from git history, PRs, or diffs:

```text
Draft release notes or update `CHANGELOG.md` for this repository using obenno/doc-skills (`release-notes`).
Reference: https://obenno.github.io/doc-skills/skills/release-notes.md (fallback: installed `SKILL.md` or local `skills/release-notes/SKILL.md`).

Check `.agents/skills/release-notes/SKILL.md`, `~/.agents/skills/release-notes/SKILL.md`, or local `skills/release-notes/SKILL.md`. If missing, install autonomously with `npx skills add obenno/doc-skills --skill release-notes -y` and verify `SKILL.md` (with valid `name`/`description` frontmatter) and `references/` exist (if installation fails twice, stop with exact stderr).

Inspect `git tag`, recent commits, and existing `CHANGELOG.md` conventions first. If the commit/tag range is obvious (e.g., latest tag to `HEAD`), draft user-facing notes directly—inspecting underlying diffs for vague commits, adding 4-part breaking-change migrations where needed, and appending the triage footer; otherwise ask once for the range/version. Return a draft by default and pause before editing `CHANGELOG.md` unless I explicitly requested a file update.

Return the compiled release notes (or `CHANGELOG.md` diff summary) and any `[writer to confirm]` items.
```
