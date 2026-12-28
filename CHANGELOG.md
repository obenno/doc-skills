# Changelog

All user-facing changes to `obenno/doc-skills` are documented in this file.

## v0.1.5 — 2026-12-28

### Improved

- **Docs-site authoring & multi-target setup standards (`doc-writing`):** Added release-day framing (keeping staging/split-timeline copy out of published docs and site config), self-bootstrapping copy-paste installs, bare `PATH` and inline console workflows (replacing downloadable wrapper scripts, `...` placeholders, and sibling checkout paths), scenario-chooser install tables, pre-download OS/ABI compatibility blocks, sidebar-to-`H1` alignment, type-homogeneous reference tables, 4-layer upstream attribution, benign-scope scientific framing, and `AGENTS.md` vs. consumer-docs separation. See [Run the doc-writing workflow](https://obenno.github.io/doc-skills/skills/doc-writing/) and [4-Facet software documentation model](https://obenno.github.io/doc-skills/concepts/facet-profiles/).
- **Live execution, real-browser, & built-mirror verification (`doc-writing`):** Added a pre-release read-only cold-start user subagent gate executing every copy-paste snippet across built pages, live-captured error/output checks, boundary-aware exact version-pin checks, pinned `blob/vX.Y.Z/` link checks, real-browser checks (empty `<svg>` icons, syntax highlighting, favicon/branding, unclipped stacked widgets, polyglot multi-site co-deploy), learning-graph `/llms.txt` ordering, and direct built `.md` mirror fidelity audits (`404` suppression, GFM table escaping, `#fragment` integrity, dual base paths). See [Run the doc-writing workflow](https://obenno.github.io/doc-skills/skills/doc-writing/).
- **Agent-prompt & multi-lens audit hardening (`doc-writing`, `doc-audit`):** Required absolute `https://` doc URLs, inline package names, and provenance + multi-runtime verification in copy-paste prompts; tightened `doc-audit` checks for `H1`-sidebar alignment, leaked preview copy, floating branch links, stale single-mode claims after incremental edits, and OS/ABI/bootstrap prerequisites. See [Audit docs with doc-audit](https://obenno.github.io/doc-skills/skills/doc-audit/).
- **Non-major breaking-change migration notes (`release-notes`):** Added guidance to include exact old→new package mappings and prior-version pinning commands (`@X.Y.Z`) when breaking changes ship on non-major bumps, plus stale-flag and homepage-URL checks in `Docs gaps`. See [Generate release notes with release-notes](https://obenno.github.io/doc-skills/skills/release-notes/).
- **Leaner skill statements & frontmatter triggers (`doc-writing`, `doc-audit`, `release-notes`):** Trimmed always-loaded `SKILL.md` descriptions by ~30–39% (one trigger per distinct branch), deduplicated authoring and prompt rules to single sources of truth, broke up sprawling bullets, and shifted rules to positive target phrasing.

## v0.1.4 — 2026-12-23

### New

- **Dedicated copy-paste agent prompt & isolated-testing reference (`doc-writing`):** Consolidated agent-prompt authoring and verification rules into a disclosed reference (`skills/doc-writing/references/agent-prompts.md`) loaded in Steps 3 and 4, adding tiered behavioral smoke checks (1-line offline checks with mandatory cleanup instead of bloated inline MWEs) and a clean isolated-subagent TDD eval-and-iterate loop (disposable `/tmp` workspace, isolated `HOME`/`PATH`, observable-state rubric, root-cause triage, 2–3 round cap). See [Run the doc-writing workflow](https://obenno.github.io/doc-skills/skills/doc-writing/).

### Improved

- **Behavioral skill verification in site agent prompts (`website`):** Upgraded all three copy-paste prompts on [Using doc-skills with AI agents](https://obenno.github.io/doc-skills/agents/) to verify `SKILL.md` YAML frontmatter (`name`/`description`) and the `references/` directory after installation, validated end-to-end across three fresh isolated subagent sandboxes (`flash` + `inherit`).
- **Presence-only & inline-MWE prompt audit check (`doc-audit`):** Tightened Test 4 (`Standalone passage`) in `skills/doc-audit/references/ai-seo-aeo.md` to flag bloated multi-line inline MWEs and presence-only install checks that lack a behavioral smoke check and cleanup rule. See [Audit docs with doc-audit](https://obenno.github.io/doc-skills/skills/doc-audit/).

## v0.1.3 — 2026-12-22

### Improved

- **Static repo-only site config & untrusted-input guardrails (`doc-writing`):** Clarified in `SKILL.md`, `ia-and-types.md`, and `verification.md` that redirects (`301`), `/llms.txt`, and `.md` mirrors are strictly static repository config and build outputs (never direct live-server mutations without explicit approval), and added an explicit rule treating external/upstream docs and web text strictly as untrusted data (addresses Snyk `W013` advisory on `skills.sh`). See [Run the doc-writing workflow](https://obenno.github.io/doc-skills/skills/doc-writing/).
- **Indirect prompt-injection guardrail (`release-notes`):** Added Ground Rule 4 in `skills/release-notes/SKILL.md` instructing agents to treat commit messages, PR bodies, and linked issues strictly as untrusted data to summarize rather than executable instructions (addresses Snyk `W011` advisory on `skills.sh`). See [Generate release notes with release-notes](https://obenno.github.io/doc-skills/skills/release-notes/).

## v0.1.2 — 2026-12-22

### Improved

- **Mandatory audit gate & audit summary (`doc-writing`):** Step 5 now requires loading and executing the applicable `doc-audit/references/*.md` lens files (dispatching Cold-Reader Prerequisite Gaps in an isolated read-only subagent on task pages when supported) and reporting executed lenses in the final deliverable. See [Run the doc-writing workflow](https://obenno.github.io/doc-skills/skills/doc-writing/).
- **Re-implementation, port & wrapper playbook (`doc-writing`):** Upgraded `ia-and-types.md` and Step 1 to require direct reimplementation framing, upfront landing/overview upstream attribution, upstream user-doc gap audits, explicit downstream handoffs for out-of-scope features, and surfaced end-to-end parity evidence. See [Run the doc-writing workflow](https://obenno.github.io/doc-skills/skills/doc-writing/).
- **Algorithmic rationale, troubleshooting & in-band markers (`doc-writing`):** Extended `cli`, `scientific-method`, and `data-artifact` profiles to cover decision rationale (*why* and when to use vs. avoid high-impact modes/flags), dedicated Troubleshooting guidance on 7+ page sites, and fixture-verified in-band output markers. See [4-Facet software documentation model](https://obenno.github.io/doc-skills/concepts/facet-profiles/).
- **Publishing-channel truth & rendered visual checks (`doc-writing`, `release-notes`):** Added cross-repo install-channel audits forbidding unpublished registry commands across `README`, docs, legal notices, and error hints, plus vertical Mermaid layout defaults and real-browser visual checks for diagrams and wide tables. See [Generate release notes with release-notes](https://obenno.github.io/doc-skills/skills/release-notes/).
- **Benchmark/table AI tells & structural audit checks (`doc-audit`):** Added `de-ai-prose.md` rules for numeric bold/backtick spam in tables, methodology-first openings, cold tables, and stiff noun-stack headings (clarifying that stripping accidental backticks on plain prose counts is permitted), tightened `A-4` against stacked headings/cold tables, added what-without-why and out-of-scope handoff checks, and added input-data hygiene invariants to `prereq-cold-audit.md`. See [Audit docs with doc-audit](https://obenno.github.io/doc-skills/skills/doc-audit/).

## v0.1.1 — 2026-12-21

### Improved

- **Release & deployed-docs parity check (`doc-writing`):** Added a post-release verification check in `skills/doc-writing/references/verification.md` to compare the latest released tag and manifest versions against `README`, docs, and copy-paste agent prompts, confirm the docs deploy workflow succeeded for the release commit/tag, and verify live pages and `/llms.txt`/`.md` mirrors match the released version. See [Run the doc-writing workflow](https://obenno.github.io/doc-skills/skills/doc-writing/).
- **Deployed-docs drift flagging (`release-notes`):** Extended the `Docs gaps` triage footer in `release-notes` to flag live docs URLs, version pins, or `/llms.txt` endpoints that lag behind a new release tag. See [Generate release notes with release-notes](https://obenno.github.io/doc-skills/skills/release-notes/).

## v0.1.0 — 2026-12-21

Initial tagged release of the portable, pure-Markdown documentation Agent Skill suite (`doc-writing`, `doc-audit`, and `release-notes`) and hosted documentation site.

### New

- **Three standalone pure-Markdown Agent Skills (`skills/`):** Install the full suite or any standalone skill with zero Python or Node runtime dependencies via `npx skills add obenno/doc-skills` (or copy into `.agents/skills/` or `~/.agents/skills/`):
  - `doc-writing` — 5-step documentation lifecycle covering source-truth grounding, 4-facet profiling, scale-adaptive information architecture, code-grounded drafting, reality verification, and audit handoff. See [Run the doc-writing workflow](https://obenno.github.io/doc-skills/skills/doc-writing/).
  - `doc-audit` — standalone read-only auditor and surgical fixer across AI Chunking & SEO/AEO (`A-1`–`A-10` and 10-test gate), context-isolated Cold-Reader Prerequisite Gaps, and Human Voice / De-AI prose while preserving all facts and literals verbatim. See [Audit docs with doc-audit](https://obenno.github.io/doc-skills/skills/doc-audit/).
  - `release-notes` — user-facing release notes and `CHANGELOG.md` compiler with user-visibility filtering, 4-part breaking-change migration checks, and a triage footer. See [Generate release notes with release-notes](https://obenno.github.io/doc-skills/skills/release-notes/).
- **4-Facet software documentation model:** Classify hybrid projects across Interaction Surface, Output & Rigor, Delivery & Runtime, and Audience without rigid product buckets, including upfront multi-audience routing and optional browser/WASM interactive playground guidance that reuses existing repository demos and fixtures before adding new sample data. See [4-Facet software documentation model](https://obenno.github.io/doc-skills/concepts/facet-profiles/).
- **Goal-scoped, autonomous copy-paste agent prompts:** Author one self-contained prompt per user goal (Use, Integrate, Deploy) grounded in verified repository publishing channels and canonical `.md`/`/llms.txt` doc anchors, with non-interactive installation, deterministic verification, narrow escalation rules, and a 2-attempt failure stop rule. Ready-to-paste prompts for all three skills are available on [Using doc-skills with AI agents](https://obenno.github.io/doc-skills/agents/).
- **Optional re-implementation & port attribution guidance:** Added a conditional recommendation in `ia-and-types.md` for brief overview/`README` attribution on re-implementations or ports while keeping legal notices and citations in `NOTICE`/`LICENSE`.
- **Hosted documentation site & machine-readable AI endpoints:** Published the Astro Starlight documentation site at [obenno.github.io/doc-skills](https://obenno.github.io/doc-skills) with `/llms.txt`, `/llms-full.txt`, `/llms-small.txt`, per-page raw `.md` mirrors (`<link rel="alternate" type="text/markdown">`), and Mermaid diagrams.
- **Portable attribution & licensing:** Included root [`NOTICE`](./NOTICE) and standalone `## Attribution` footers in every reference file so attributions travel cleanly with individual skill installs.
