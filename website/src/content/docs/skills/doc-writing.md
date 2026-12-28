---
title: Run the doc-writing workflow
description: Use the doc-writing skill to plan information architecture, draft source-grounded documentation, verify examples, and hand off audits.
---

The `doc-writing` skill orchestrates the full technical documentation lifecycle across any Markdown or MDX stack. Use this guide when authoring new documentation, restructuring a docs tree, or syncing existing pages with codebase changes.

## Prerequisites

Confirm these requirements before invoking `doc-writing`:

- An AI coding agent supporting `SKILL.md` directories (Antigravity, Claude Code, Codex, Gemini CLI, or Cursor).
- `skills/doc-writing/` installed in `.agents/skills/` or `~/.agents/skills/` (see [Introduction and installation](/doc-skills/getting-started/)).
- Optional sibling skills `doc-audit` and `release-notes` installed for Step 5 handoffs (if absent, `doc-writing` executes its concise built-in fallback checklist).

## Execute the five gated steps

Each step ends on a checkable exit criterion and loads its disclosed reference file only when that branch activates.

1. **Ground in source truth, house style, and facets:** The agent reads existing docs, style guides, glossaries, public code entry points, CLI `--help`, schemas, pipelines, publishing manifests/release workflows, and tests (plus upstream tutorial/wiki docs when reimplementing, porting, or wrapping an existing tool), then profiles the software via the [4-Facet model](/doc-skills/concepts/facet-profiles/). Every claim traces to a verified source or is marked `[writer to confirm]`.
2. **Plan information architecture and doc type:** When creating pages, reorganizing navigation, or deprecating docs, the agent loads `references/ia-and-types.md`. Each page gets one primary intent and doc type (`Tutorial`, `How-To`, `Concept`, `Reference`, `Troubleshooting`, `Hub/Assembly`, or `README`), fits a scale-adaptive layout capped at 3 navigation levels with plain noun sidebar labels aligned to user-workflow `H1` titles, uses stable `kebab-case` slugs (pre-inventorying URLs/fragments before migrations and recording `301` redirects in static repo config only), adds explicit non-goals plus 4-layer attribution and handoffs for reimplementations or ports, and defines separate goal-scoped deliverables for any copy-paste agent prompts.
3. **Draft grounded content:** The agent loads `references/authoring-standards.md` to write release-day, standalone Every Page is Page One prose, placing conditions before instructions, using self-bootstrapping installs, bare `PATH` commands, and inline interactive snippets (zero `...` placeholders, sibling checkout paths, or downloadable wrapper scripts), flagging docs-exposed UX smells, keeping consumer agent docs separate from `AGENTS.md`, preserving unwrapped legal clauses, leading benchmarks with plain-English takeaways, keeping numeric table cells clean, preferring vertical Mermaid flowcharts, keeping ARID balance with canonical links, and mirroring visual values in literal text. When authoring copy-paste agent prompts, it also loads `references/agent-prompts.md` for goal-scoped autonomous prompts with absolute `https://` anchors and tiered behavioral smoke checks.
4. **Verify against reality:** The agent loads `references/verification.md` to diff flags, signatures, defaults, UI labels, schemas, and live-captured error payloads against the repo, execute standalone examples against the target release build (including toolchain-free `PATH` quickstarts, stale-term sweeps, and a pre-release read-only cold-start user subagent running every copy-paste snippet), audit publishing-channel truth, check manifest-derived versions, boundary-aware pins, tagged GitHub URLs, and zero preview copy leakage, check relative links, docs builds, real-browser visuals (empty `<svg>` icons, syntax highlighting, favicon/branding, diagrams, wide tables, unclipped stacked widgets, polyglot sub-sites, viewports), validate copy-paste agent prompts (via `references/agent-prompts.md`, including static checks and an isolated-subagent eval loop), and audit built `.md` mirrors and learning-graph `/llms.txt` fidelity (table escaping, `#fragments`, `404` suppression, dual base paths).
5. **Audit, polish, and hand off release notes:** The agent runs [doc-audit](/doc-skills/skills/doc-audit/) as a required exit gate—including after incremental feature updates to catch stale single-mode claims—loading and executing the applicable `doc-audit/references/*.md` lens files (AI/SEO/AEO, Human Voice, and an isolated Cold-Reader Prerequisite subagent on task pages), reporting executed lenses in the deliverable, and invoking [release-notes](/doc-skills/skills/release-notes/) when changelog updates are requested.

## Scale-adaptive organization defaults

When a repository already defines a docs layout, `doc-writing` follows it. When organizing a new docs tree from scratch, `doc-writing` matches topology to repository scale:

| Docs Scale | Default Topology | Sub-Tree Rule |
|---|---|---|
| Small (≤6 pages) | `README.md` Hub + flat `docs/` directory | Separate `H2`/`H3` sections inside pages; dedicated page per standalone sub-skill or tool |
| Medium (7–50 pages) | `getting-started/`, `guides/`, `concepts/`, `reference/`, `troubleshooting/` | Reference mirrors public API/CLI structure; Guides group by user task; Getting Started stays linear |
| Large / Multi-product (50+ pages) | Domain or persona hubs (`docs/<domain>/`) | Each domain hub segments locally by doc type; sidebar depth stays ≤3 levels |

## Customize without bloating context

Keep permanent context cost low by customizing disclosed files rather than stuffing rules into `SKILL.md`:

- **Repository conventions:** Add a `STYLE_GUIDE.md` or `GLOSSARY.md` to your repo; Step 1 prioritizes house conventions over skill defaults automatically.
- **Additional traits:** Add concise blocks to `skills/doc-writing/references/facet-profiles.md` under the appropriate orthogonal facet.
- **Targeted runs:** Invoke [doc-audit](/doc-skills/skills/doc-audit/) or [release-notes](/doc-skills/skills/release-notes/) directly when you do not need full authoring.
