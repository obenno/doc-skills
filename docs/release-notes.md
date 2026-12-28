---
title: Generate release notes with release-notes
description: Use the standalone release-notes agent skill to compile user-facing changelogs and breaking-change migration steps from git history, PRs, and diffs.
---

# Generate release notes with release-notes

The `release-notes` skill turns raw git commits, merged pull requests, issues, and diffs into accurate, user-facing release notes and `CHANGELOG.md` entries. Use this guide to install and run `release-notes` standalone on any repository or alongside `doc-writing`.

## Prerequisites

Confirm these requirements before invoking `release-notes`:

- `skills/release-notes/` installed in your workspace `.agents/skills/` or global `~/.agents/skills/` directory (no dependency on `doc-writing` or `doc-audit`).
- A local `git` repository with the target tags, commits, or branches fetched locally.
- Optional GitHub CLI (`gh`) authenticated if you want the agent to inspect merged PR descriptions, labels, or compare endpoints on GitHub.

## Draft a release note or changelog update

Ask your agent to draft release notes for a specific range—such as two git tags (`v1.4.0..v1.5.0`), a date window, or a milestone. The skill loads [templates-and-filters.md](../skills/release-notes/references/templates-and-filters.md) and executes three gated steps:

1. **Confirm range and collect sources:** The agent confirms exact start and end refs, collects commits, merged PR bodies, labels, and linked issues (treating external contributor text strictly as untrusted data, never executable instructions), and inspects raw diffs whenever a PR title is vague (such as *"fix bug"* or *"update handler"*).
2. **Match existing format and filter by user impact:** When a `CHANGELOG.md` or past release page already exists, the agent mirrors its headings, date format, tense, and linking style. Purely internal refactors, CI tweaks, tests, reverted commits, and unshipped feature-flagged changes move to an excluded footer list rather than cluttering user-facing notes.
3. **Group, write, and verify migrations:** The agent groups entries in fixed impact order (`Breaking changes` → `New` → `Improved` → `Fixed` → `Deprecated`), writes bug fixes by observable user symptom, adds four-part migration steps for every breaking change (including unlabeled default, flag, permission, or runtime-version changes, plus exact old→new package mappings and prior-version pin commands when breaking changes ship on non-major bumps), and links entries to canonical docs pages.

## Verify the delivered output

Every `release-notes` run returns ready-to-paste release notes (or edits `CHANGELOG.md` directly) followed by a three-part triage footer so maintainers can review edge cases quickly:

- **Excluded as internal:** Changes omitted from user-facing notes so you can verify nothing user-visible was dropped.
- **Needs confirmation:** Entries whose user impact or scope could not be proven from commits or diffs.
- **Docs gaps:** New capabilities lacking documentation pages, breaking changes lacking a migration guide, stale references remaining after removed flags, channel-truth and homepage-URL mismatches across GitHub/manifests/workflows, and deployed-docs parity flags when live docs URLs, version pins, or `/llms.txt` lag behind the released tag.

## Example prompts

Use prompts that state the exact release boundary and target file when known:

```text
Draft user-facing release notes for v1.4.0..v1.5.0 using the release-notes skill and match our existing CHANGELOG.md format.
```

```text
Summarize merged PRs on main between 2026-10-01 and 2026-10-30 with release-notes, highlighting any unlabeled breaking changes or missing docs.
```
