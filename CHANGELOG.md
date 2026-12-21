# Changelog

All user-facing changes to `obenno/doc-skills` are documented in this file.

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
