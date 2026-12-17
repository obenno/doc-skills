# Release Notes Templates, Collection & Filtering Reference

Use this reference alongside `release-notes/SKILL.md` when gathering engineering records, filtering user-visible impact, and formatting entries.

## 1. Source Collection Commands

Adjust tags, branch names, and dates to match the repository:

```bash
# Commits between two tags (excluding merge commits)
git log v1.4.0..v1.5.0 --no-merges --pretty=format:'%h %s'

# Compare two refs via GitHub API
gh api repos/{owner}/{repo}/compare/v1.4.0...v1.5.0 --jq '.commits[] | "\(.sha[0:7]) \(.commit.message | split("\n")[0])"'

# Merged PRs in a date window (with bodies and labels)
gh pr list --state merged --base main \
  --search "merged:2026-10-01..2026-10-30" \
  --json number,title,body,labels,url --limit 200

# Inspect a vague commit or PR diff directly
git show <sha> --stat
gh pr diff <number>
```

Check labels such as `breaking`, `feature`, `bug`, `security`, `internal`, `chore`, or `skip-changelog`, then verify against diffs when labels and code disagree.

## 2. User-Visibility Filter

| Keep | Leave Out (Report in Excluded Footer) |
|---|---|
| New user-facing features, flags, endpoints, options | Internal refactors with identical external behavior |
| Breaking changes (including unlabeled default/flag/runtime changes) | Unit/integration test additions, CI/CD workflow tweaks |
| Fixes for bugs that shipped in an earlier release | Fixes for bugs introduced and caught before release |
| Security fixes (match team disclosure policy) | Dependency bumps with no runtime, security, or behavior change |
| Measurable performance improvements users notice | Feature-flagged or internal admin work not yet enabled for users |
| Dependency/runtime bumps that change minimum supported versions | Reverted PRs (omit both original and revert) |

### Unlabeled Breaking-Change Checklist

Scan diffs for these changes even when the PR lacks a `breaking` label:

- Removed or renamed CLI flags, API endpoints, JSON fields, config keys, or env vars.
- Changed default values or units (e.g., milliseconds → seconds).
- Tightened validation rules or new required permissions/scopes.
- Dropped OS, browser, Node, Python, Rust, or database version support.

## 3. Engineering-to-User Rewrites

| Engineering Record | User-Facing Entry |
|---|---|
| `Added CSV serializer to ReportService (#412)` | You can now export reports as CSV from **Reports** > **Export**. See [Export reports](link). |
| `Fixed Unicode NFC normalization bug in QueryParser` | Fixed search returning no results for queries containing accented characters. |
| `Bump min Node engine to 22` | **Node.js 22 or later is now required.** Upgrade your runtime from Node.js 20 before updating to v2.0.0. |
| `Various bug fixes and improvements` | *(Inspect commits/diffs and list concrete user-visible fixes, or omit if purely internal.)* |

## 4. Default Templates (Use Only When No Existing Changelog Format Exists)

### Standard Product Release Notes

```markdown
## v1.5.0 — 2026-10-30

### Breaking changes

- **`timeout` is now in seconds instead of milliseconds.** Update custom values in `config.yml` (for example, change `timeout: 30000` to `timeout: 30`). Applies starting in v1.5.0. See [Configuration reference](link).

### New

- Export reports as CSV from **Reports** > **Export**. See [Export reports](link).

### Improved

- Workspace search returns results up to 2x faster on projects with more than 10,000 files.

### Fixed

- Fixed search returning no results for queries with accented characters.

### Deprecated

- `/v1/users` is deprecated and will be removed in v2.0.0. Migrate calls to [`/v2/users`](link).
```

### Keep a Changelog Variant (For Libraries / SemVer Repos)

Use `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security` headings when the repository already follows `keepachangelog.com`, keeping breaking changes called out prominently with a `**Breaking:**` prefix or dedicated top callout.

## Attribution

Adapted from [`GitbookIO/docs-skills`](https://github.com/GitbookIO/docs-skills) (`release-notes-writer`, MIT) and [Keep a Changelog](https://keepachangelog.com/).
