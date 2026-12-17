# Research: Documentation Writing, IA & Faceted Classification Best Practices

Primary-source synthesis conducted on 2026-12-17 to ground the information architecture, authoring standards, and multi-domain profiling rules in `doc-writing` and `doc-audit`.

## Primary Sources

1. **Diátaxis** (Daniele Procida): <https://diataxis.fr/> — four user-need modes, compass-not-straitjacket philosophy, complex hierarchies.
2. **Red Hat Modular Documentation Reference Guide**: Concept / Procedure / Reference modules + Assembly composites, title grammar, eliminating generic headings.
3. **Every Page is Page One (EPPO)** (Mark Baker): bottom-up topic-based IA, standalone context, eliminating linear-book dependencies, local hub linking.
4. **Google Developer Documentation Style Guide**: <https://developers.google.com/style> — sentence-case heading grammar (bare imperative for tasks, noun phrases for concepts/reference), condition before instruction, active voice.
5. **Write the Docs & Docs-as-Code**: ARID (*Accept some Repetition In Documentation*), URLs as permanent contracts (301 redirects), deprecation banners, Bonsai pruning, docs-with-code PR workflow.
6. **GitBook Docs Rebuild** (Sarah Dugan): single source-of-truth repo, migrating from org-chart/feature silos to user-journey IA for humans and agents.
7. **Information Architecture: For the Web and Beyond** (Rosenfeld, Morville & Arango) + **DITA Profiling** + **NN/g**: orthogonal **Faceted Classification** over rigid product monohierarchies.
8. **Agent-Friendly Documentation Spec (`afdocs`)**: <https://agentdocsspec.com/spec/web/> — single-fetch completeness, `llms.txt` directory structure, per-page `.md` availability.

## 1. Document Types & Page Granularity

- **One primary intent per page** prevents kitchen-sink documents that degrade both human scanning and RAG chunking.
- **Assembly / Hub pages** (Red Hat Modular Docs + Diátaxis module landing pages) legitimately orient a section or multi-part workflow and route readers into dedicated Tutorial, How-To, Concept, Reference, and Troubleshooting pages.
- **ARID over strict DRY** (Write the Docs): maintain one canonical home for authoritative truth (zero contradictions), while allowing minimal inline reminders or local context so readers do not bounce across five links to complete one step.
- **Small-repo exception:** A small library or CLI (≤6 docs) should combine clearly separated `H2` sections on a `README.md` or flat `docs/` rather than fragmenting into thin stub pages.

## 2. Scale-Adaptive Information Architecture

- **Avoid mirroring internal org charts or code directories** for top-level navigation (except inside Reference, where mirroring public API/CLI/module structure aids lookup).
- **Adapt topology to repository size:**
  - *Small (≤6 pages):* `README.md` Hub + flat `docs/` directory.
  - *Medium (7–50 pages):* Hybrid Journey/Diátaxis top level (`getting-started/`, `guides/`, `concepts/`, `reference/`, `troubleshooting/`), with sub-hierarchies matched to each quadrant (*Reference* by product architecture, *How-To* by user task, *Tutorials* linear, *Concepts* by theme).
  - *Large / Multi-product (50+ pages):* Domain or persona hubs (`docs/<domain>/`) that partition locally by doc type.
- **Cap navigation depth at 3 levels:** Level 1 (pillar/domain) → Level 2 (feature/group) → Level 3 (page). Deeper structure belongs inside the page as `H2`/`H3` headings.

## 3. Every Page is Page One (EPPO) & Prose Mechanics

- **Standalone entry:** Readers and AI agents land mid-site via search or retrieval. Open with product, scope, and task immediately; replace linear book references (*"as we saw in the previous chapter"*, *"see above"*) with explicit nouns and descriptive links.
- **Condition before instruction** (Google Style Guide): state the condition first (*"To skip verification, pass `--no-verify`"*), allowing readers to skip irrelevant steps before reading the action.
- **Heading grammar by doc type** (Google + Red Hat): use sentence case; start task headings with bare imperative verbs (*"Configure retries"*, not *"Configuring retries"*); use noun phrases for concepts and reference (*"Retry policy"*).

## 4. URL Permanence, Deprecation & Bonsai Maintenance

- **Treat URLs as contracts:** Use lowercase `kebab-case` slugs free of dates or temporary codenames; add HTTP 301 redirects whenever moving published pages.
- **Graceful deprecation:** Place a top admonition stating deprecation status, version/date, and migration target; retain through the sunset window, then archive or redirect rather than leaving silent dead pages.
- **Docs-as-Code freshness:** Ship doc updates in the same PR as code changes and prune obsolete pages regularly.

## 5. Faceted Classification for Heterogeneous Software

Rigid product buckets (e.g., `desktop-app`, `cli-wasm`, `viz-pkg`) break on hybrid software (such as a Rust bioinformatics CLI shipping as an npm/WASM library for both analysts and developers, or a desktop GUI with an embedded CLI).

Applying Rosenfeld/Morville **Faceted Classification** and DITA profiling replaces fixed buckets with **4 orthogonal, multi-select facets** using a controlled vocabulary:

1. **Interaction Surface:** `gui`, `cli`, `code-api`, `network-api`, `config-schema` *(configs, schemas, plugins, skills)*, `workflow-pipeline` *(DAGs, Nextflow/Snakemake/WDL/ETL)*.
2. **Output & Rigor:** `visual-output`, `data-artifact`, `scientific-method` *(bioinformatics, statistics, ML, numerical methods)*.
3. **Delivery & Runtime:** `os-installed`, `multi-target` *(WASM, Workers, multi-runtime, cross-agent)*, `container-hpc` *(Conda/Docker/Singularity, HPC/cloud batch)*, `hosted-service`.
4. **Audience:** `end-user`, `developer`, `operator` *(multi-audience tools split tracks early on the Hub/README)*.
