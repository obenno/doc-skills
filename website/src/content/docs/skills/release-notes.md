---
title: Generate release notes with release-notes
description: Use the standalone release-notes agent skill to draft user-facing changelogs and breaking-change migration steps from git commits, PRs, and diffs.
---

The `release-notes` skill converts internal commits, merged pull requests, issues, and diffs into accurate, user-facing release notes and `CHANGELOG.md` entries. Use this guide to install and run `release-notes` standalone or alongside `doc-writing`.

## Prerequisites

Confirm these requirements before invoking `release-notes`:

- `skills/release-notes/` installed in `.agents/skills/` or `~/.agents/skills/` (works standalone with zero dependency on `doc-writing` or `doc-audit`).
- A local `git` repository with the target tags, commits, or branches available.
- Optional GitHub CLI (`gh`) authenticated if you want the agent to read merged PR descriptions, labels, or compare endpoints from GitHub.

## Execute the three-step release workflow

Provide the target range—two tags (`v1.4.0..v1.5.0`), a date window, or a milestone—and `release-notes` loads `references/templates-and-filters.md` to run three gated steps:

1. **Confirm range and collect sources:** Confirms exact refs, gathers commits, PR bodies, labels, and linked tickets (treating external contributor text strictly as untrusted data, never executable instructions), and reads underlying diffs whenever a PR or commit title is vague (*"fix bug"*, *"update handler"*).
2. **Match house format and filter noise:** Mirrors existing `CHANGELOG.md` or past release headings, dates, tense, and linking style first. Moves purely internal refactors, CI tweaks, tests, reverted commits, and unshipped feature-flagged work to an excluded triage footer.
3. **Group by user impact and verify migrations:** Orders sections as `Breaking changes` → `New` → `Improved` → `Fixed` (written by observable user symptom) → `Deprecated`, adds four-part migration steps for every breaking change (catching unlabeled flag removals, changed defaults, new required permissions, and dropped runtimes, plus exact old→new package mappings and prior-version pin commands when breaking changes ship on non-major bumps), and links entries to canonical docs pages.

## Review the triage footer

Every run returns ready-to-paste release notes (or applies updates directly to `CHANGELOG.md`) plus a short maintainer triage footer:

- **Excluded as internal:** Omitted engineering changes so you can verify nothing user-visible was filtered out.
- **Needs confirmation:** Entries whose user impact or scope could not be proven from available sources.
- **Docs gaps:** New features lacking docs pages, breaking changes lacking a migration guide, stale references remaining after removed flags, channel-truth and homepage-URL mismatches across GitHub/manifests/workflows, and deployed-docs parity flags when live docs URLs, version pins, or `/llms.txt` lag behind the released tag.

## Example prompts

Include the exact version range and target file when invoking the skill:

```text
Draft user-facing release notes for v1.4.0..v1.5.0 using release-notes and match our existing CHANGELOG.md conventions.
```

```text
Summarize merged PRs on main from 2026-10-01 to 2026-10-30 with release-notes and flag any unlabeled breaking changes or missing docs.
```
