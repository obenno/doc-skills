# Documentation Agent Skill Suite

Framework-agnostic, portable Agent Skills (`SKILL.md`) for developers and technical writers covering the full documentation lifecycle: 4-facet software profiling, information architecture, code-grounded drafting, reality verification, multi-lens auditing, and release notes compilation.

Browse the rendered documentation site at [obenno.github.io/doc-skills](https://obenno.github.io/doc-skills) (includes `/llms.txt`, `/llms-full.txt`, and per-page `.md` mirrors for AI agents).

## Choose a skill or install the full suite

Each skill lives inside its own self-contained folder under `skills/` with bundled disclosed references, so you can install the entire lifecycle suite or pick any standalone sub-skill.

| Skill | Standalone? | Primary Job | Dedicated Guide |
|---|---|---|---|
| [`doc-writing`](./skills/doc-writing/SKILL.md) | Yes (degrades gracefully without siblings) | Run the full 5-step documentation lifecycle from source truth and 4-facet profiling to verification and audit handoff | [Run the doc-writing workflow](./docs/doc-writing.md) |
| [`doc-audit`](./skills/doc-audit/SKILL.md) | Yes | Audit or surgically fix existing docs across AI/SEO/AEO chunking, cold-reader prerequisites, and de-AI prose with zero runtime dependencies | [Audit docs with doc-audit](./docs/doc-audit.md) |
| [`release-notes`](./skills/release-notes/SKILL.md) | Yes | Compile user-facing release notes and `CHANGELOG.md` entries from git history, PRs, tickets, and diffs | [Generate release notes with release-notes](./docs/release-notes.md) |

## Install across AI coding agents

All three skills follow the standard pure-Markdown `SKILL.md` + `references/` layout (zero Python or Node runtime dependencies) supported by Antigravity, Claude Code, Codex, Gemini CLI, and Cursor.

To install all three skills into a project workspace, copy the skill folders into `.agents/skills/`:

```bash
mkdir -p .agents/skills
cp -r skills/doc-writing skills/doc-audit skills/release-notes .agents/skills/
```

To install a single standalone sub-skill globally across repositories, copy only that skill folder into your global agent skills directory:

```bash
cp -r skills/doc-audit ~/.agents/skills/
```

Install the full suite or a single standalone skill directly from GitHub with the `skills` CLI:

```bash
npx skills add obenno/doc-skills
npx skills add obenno/doc-skills --skill doc-audit -y
```

## Full documentation lifecycle

The `doc-writing` skill coordinates five gated steps, loading disclosed references only when a step or software facet requires them, and hands off final auditing and changelog generation to sibling sub-skills.

```mermaid
flowchart LR
    S1["1. Ground truth &<br/>4-facet profile"] --> S2["2. Plan IA &<br/>doc type"]
    S2 --> S3["3. Draft grounded<br/>content"]
    S3 --> S4["4. Verify code,<br/>links & build"]
    S4 --> S5["5. Hand off to<br/>doc-audit"]
    S5 -.-> RN["Optional:<br/>release-notes"]
```

## Repository structure and research notes

Each directory below has a single responsibility so contributors and agents can navigate the suite without scanning unrelated files.

| Path | Contents |
|---|---|
| `skills/doc-writing/` | Main lifecycle `SKILL.md` plus `facet-profiles.md`, `ia-and-types.md`, `authoring-standards.md`, `agent-prompts.md`, and `verification.md` |
| `skills/doc-audit/` | Standalone audit `SKILL.md`, `ai-seo-aeo.md`, `prereq-cold-audit.md`, and `de-ai-prose.md` |
| `skills/release-notes/` | Standalone changelog `SKILL.md` and `templates-and-filters.md` |
| `docs/` | Dedicated guides for [doc-writing](./docs/doc-writing.md), [doc-audit](./docs/doc-audit.md), and [release-notes](./docs/release-notes.md) |
| `research/` | Primary-source audits: [GitBook Docs AI Toolkit analysis](./research/gitbook-docs-ai-toolkit.md) and [Documentation IA and writing best practices](./research/docs-ia-and-writing-best-practices.md) |
| [`CHANGELOG.md`](./CHANGELOG.md) | User-facing release notes and version history starting at `v0.1.0` |
| `NOTICE` | Third-party attributions and source credits (`GitbookIO/docs-skills`, Wikipedia *Signs of AI writing*, `afdocs`, Diátaxis, Red Hat Modular Docs, EPPO, Google Style Guide, Write the Docs, Rosenfeld & Morville) |

## License and attribution

Licensed under the [MIT License](./LICENSE). See [NOTICE](./NOTICE) for full third-party attributions and referenced documentation standards.
