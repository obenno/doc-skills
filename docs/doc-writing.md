---
title: Run the doc-writing lifecycle workflow
description: Use the doc-writing agent skill to plan, draft, verify, and audit technical documentation for any software project using 4-facet profiling.
---

# Run the doc-writing lifecycle workflow

The `doc-writing` skill guides AI coding agents through authoring, restructuring, or updating technical documentation from source code, schemas, and specs. Use this guide when installing `doc-writing` for full-lifecycle documentation work across Markdown/MDX repositories or docs sites.

## Prerequisites

Confirm these requirements before invoking `doc-writing`:

- An AI coding agent that reads `SKILL.md` directories (Antigravity, Claude Code, Codex, Gemini CLI, or Cursor).
- `skills/doc-writing/` copied into your workspace `.agents/skills/` or global `~/.agents/skills/` directory.
- Optional sibling skills `skills/doc-audit/` and `skills/release-notes/` installed alongside `doc-writing` for Step 5 handoffs (if absent, `doc-writing` runs its built-in fallback checklist).

## Execute the five lifecycle steps

Invoke `doc-writing` by asking your agent to write, reorganize, or sync documentation for a repository or feature. The skill enforces five sequential gates and loads each reference file only when its branch triggers.

1. **Ground in source truth, house style, and facets:** The agent reads existing docs, style guides, glossaries, code entry points, CLI `--help`, schemas, publishing manifests/release workflows, and tests (plus upstream tutorial/wiki docs when reimplementing, porting, or wrapping an existing tool), then profiles the software using [facet-profiles.md](../skills/doc-writing/references/facet-profiles.md). Every planned claim must map to a verified source or carry `[writer to confirm]`.
2. **Plan information architecture and doc type:** When creating pages, restructuring navigation, or deprecating docs, the agent loads [ia-and-types.md](../skills/doc-writing/references/ia-and-types.md). Each page receives one primary intent and type (`Tutorial`, `How-To`, `Concept`, `Reference`, `Troubleshooting`, `Hub/Assembly`, or `README`), a scale-adaptive folder slot capped at 3 navigation levels with plain noun sidebar labels aligned to user-workflow `H1` titles, stable `kebab-case` URLs (pre-inventorying existing URLs/fragments before migrations and recording `301` redirects in static repo config only), explicit non-goals plus 4-layer attribution and handoffs for reimplementations or ports, and goal-scoped deliverables for any copy-paste agent prompts.
3. **Draft grounded content:** The agent loads [authoring-standards.md](../skills/doc-writing/references/authoring-standards.md) to write release-day, standalone prose (Every Page is Page One), placing conditions before instructions, using self-bootstrapping installs, bare `PATH` commands, and inline interactive snippets (zero `...` placeholders, sibling checkout paths, or downloadable wrapper scripts), flagging docs-exposed UX smells, keeping consumer agent docs separate from `AGENTS.md`, preserving unwrapped legal clauses, leading benchmarks with plain-English takeaways, keeping numeric table cells clean, preferring vertical Mermaid flowcharts, and keeping technical values in literal text alongside visuals. When authoring copy-paste agent prompts, it also loads [agent-prompts.md](../skills/doc-writing/references/agent-prompts.md) for goal-scoped autonomous prompts with absolute `https://` anchors and tiered behavioral smoke checks.
4. **Verify against reality:** The agent loads [verification.md](../skills/doc-writing/references/verification.md) to diff documented flags, types, defaults, and live-captured error payloads against code, execute standalone code samples against the target release build (including toolchain-free `PATH` quickstarts, stale-term sweeps, and a pre-release read-only cold-start user subagent running every copy-paste snippet), audit publishing-channel truth, check manifest-derived versions, boundary-aware pins, tagged GitHub URLs, and zero preview copy leakage, verify local links, builds, real-browser visuals (empty `<svg>` icons, syntax highlighting, favicon/branding, diagrams, wide tables, unclipped stacked widgets, polyglot sub-sites, viewports), built `.md` mirror and learning-graph `/llms.txt` fidelity (table escaping, `#fragments`, `404` suppression, dual base paths), and—via [agent-prompts.md](../skills/doc-writing/references/agent-prompts.md)—validate copy-paste agent prompts with static checks and an isolated-subagent TDD eval loop.
5. **Audit, polish, and hand off release notes:** The agent runs [doc-audit](./doc-audit.md) as a required exit gate—including after incremental feature updates to catch stale single-mode claims—loading and executing the applicable `doc-audit/references/*.md` lens files (AI/SEO/AEO, Human Voice, and an isolated Cold-Reader Prerequisite subagent on task pages), reporting executed lenses in the deliverable, and invoking [release-notes](./release-notes.md) when changelog updates are also requested.

## Compose software profiles with four orthogonal facets

Rather than forcing hybrid projects into fixed product buckets, `doc-writing` classifies any repository by selecting all applicable values across four independent facets defined in [facet-profiles.md](../skills/doc-writing/references/facet-profiles.md).

| Facet | Controlled Values | Role in Documentation |
|---|---|---|
| Interaction Surface | `gui`, `cli`, `code-api`, `network-api`, `config-schema`, `workflow-pipeline` | Selects required sections, examples, and source-truth verification checks |
| Output and Rigor | `visual-output`, `data-artifact`, `scientific-method` | Adds visual galleries, output schema specs, disclaimers, coordinate rules, and citations |
| Delivery and Runtime | `os-installed`, `multi-target`, `container-hpc`, `hosted-service` | Adds install matrices, entry-point selectors, bundler/WASM/SSR notes, or HPC/container profiles |
| Audience | `end-user`, `developer`, `operator` | Controls technical depth and triggers upfront multi-audience track routing when 2+ values apply |

### Example facet compositions

Hybrid projects compose multiple facet values cleanly without adding custom category files:

- **Rust bioinformatics CLI + npm WASM package:** `surface:[cli, code-api]` + `rigor:[data-artifact, scientific-method]` + `delivery:[multi-target]` + `audience:[end-user, developer]` (splits analyst CLI install/quickstart from developer WASM integration early on the Hub).
- **Nextflow or Snakemake bioinformatics workflow:** `surface:[cli, config-schema, workflow-pipeline]` + `rigor:[data-artifact, visual-output, scientific-method]` + `delivery:[container-hpc]` + `audience:[end-user, operator]`.
- **Desktop GUI application:** `surface:[gui]` + `delivery:[os-installed]` + `audience:[end-user]`.
- **JavaScript visualization npm package:** `surface:[code-api]` + `rigor:[visual-output]` + `delivery:[multi-target]` + `audience:[developer]`.

## Customize and extend the skill

To tailor `doc-writing` to an organization or stack without inflating permanent context load, keep changes inside disclosed references:

- **House rules:** Add a repository `STYLE_GUIDE.md` or `GLOSSARY.md`; `doc-writing` defers to repository house conventions automatically in Step 1.
- **New software traits:** Append a compact block under the relevant facet in [facet-profiles.md](../skills/doc-writing/references/facet-profiles.md) rather than adding inline rules to [skills/doc-writing/SKILL.md](../skills/doc-writing/SKILL.md).
- **Standalone audits or changelogs:** Install only [doc-audit](./doc-audit.md) or [release-notes](./release-notes.md) when you need targeted review or changelog automation without full-lifecycle authoring.
