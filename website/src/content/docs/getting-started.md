---
title: Introduction and installation
description: Install the doc-skills Agent Skills suite or individual standalone sub-skills across Antigravity, Claude Code, Codex, Gemini CLI, and Cursor.
---

`doc-skills` provides three framework-agnostic, portable Agent Skills (`SKILL.md`) for developers and technical writers covering documentation authoring, multi-lens auditing, and release notes compilation. Each skill bundles its own disclosed references and scripts so you can install the complete suite or any single sub-skill independently.

## Choose a skill or install the full suite

Select the full lifecycle workflow or install an individual sub-skill depending on what your repository needs.

| Skill | Standalone? | Primary Job | Dedicated Guide |
|---|---|---|---|
| `doc-writing` | Yes (built-in fallback without siblings) | Run the 5-step documentation lifecycle from source truth and 4-facet profiling to verification and audit handoff | [Run the doc-writing workflow](/doc-skills/skills/doc-writing/) |
| `doc-audit` | Yes | Audit or surgically fix docs across AI/SEO/AEO chunking, cold-reader prerequisites, and de-AI prose, plus run `check_doc.py` | [Audit docs with doc-audit](/doc-skills/skills/doc-audit/) |
| `release-notes` | Yes | Draft user-facing release notes and `CHANGELOG.md` entries from git commits, PRs, tickets, and diffs | [Generate release notes](/doc-skills/skills/release-notes/) |

## Install across AI coding agents

All three skills follow the standard `SKILL.md` + `references/` + `scripts/` layout supported by Antigravity, Claude Code, Codex, Gemini CLI, and Cursor.

### Install directly with the `skills` CLI

Run one command to install the full suite or add a single standalone sub-skill from GitHub:

```bash
npx skills add obenno/doc-skills
npx skills add obenno/doc-skills --skill doc-audit -y
```

### Install manually into a workspace or global directory

To keep skills version-controlled inside a project repository, clone the repository and copy the desired folders into `.agents/skills/`:

```bash
git clone https://github.com/obenno/doc-skills.git /tmp/doc-skills
mkdir -p .agents/skills
cp -r /tmp/doc-skills/skills/doc-writing /tmp/doc-skills/skills/doc-audit /tmp/doc-skills/skills/release-notes .agents/skills/
```

To install a single standalone sub-skill globally across projects, copy only that folder into `~/.agents/skills/`:

```bash
cp -r /tmp/doc-skills/skills/doc-audit ~/.agents/skills/
```

## Full documentation lifecycle

The `doc-writing` skill enforces five sequential gates, loads disclosed reference files only when a branch or facet fires, and hands off auditing and release notes to sibling skills.

```mermaid
flowchart TD
    S1["1. Ground truth &<br/>4-facet profile"] --> S2["2. Plan IA &<br/>primary doc type"]
    S2 --> S3["3. Draft grounded<br/>EPPO content"]
    S3 --> S4["4. Verify code,<br/>links & build"]
    S4 --> S5["5. Hand off to<br/>doc-audit"]
    S5 -.-> RN["Optional:<br/>release-notes"]
```

## Verify installation

Confirm the skills are discoverable by asking your agent to list available skills or run a read-only audit on a single existing page. For local static linting without invoking an agent, run `check_doc.py` directly as shown in [Audit docs with doc-audit](/doc-skills/skills/doc-audit/).
