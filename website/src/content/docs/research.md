---
title: Research and design foundations
description: Primary-source research notes comparing GitBook's Docs AI Toolkit, afdocs, Diataxis, Red Hat Modular Docs, EPPO, Google Style Guide, and faceted IA.
---

The architecture of `doc-skills` is backed by two primary-source research notes versioned in the repository under `research/`. Use this page to trace every major design decision back to its primary sources.

## GitBook Docs AI Toolkit and `afdocs` audit

Inspecting [GitBook's Docs AI Toolkit](https://www.gitbook.com/blog/docs-ai-toolkit), [`GitbookIO/docs-skills`](https://github.com/GitbookIO/docs-skills), its open issues (`#3`–`#11`), and [`agent-ecosystem/afdocs`](https://github.com/agent-ecosystem/afdocs) surfaced four patterns to adopt and six gaps to close:

- **Adopted into `doc-skills`:** Binary pass/fail checks (`A-1`–`A-10`), the context-isolated cold-reader prerequisite subagent, `[writer to confirm]` anti-hallucination markers with literal-content freeze, and progressive disclosure of long reference catalogues.
- **Gaps closed by `doc-skills`:** Full greenfield authoring from codebase ground truth, deduplicated AI/SEO/AEO rubrics across fewer always-loaded skill descriptions, positive steering instead of long prohibition blocks, code/schema drift verification, and site-level `/llms.txt` + `.md` mirrors—all in pure Markdown with zero runtime dependencies.

Read the complete primary-source breakdown in [research/gitbook-docs-ai-toolkit.md](https://github.com/obenno/doc-skills/blob/main/research/gitbook-docs-ai-toolkit.md).

## Documentation IA, writing craft, and faceted classification

Synthesizing Diátaxis, Red Hat Modular Documentation, Mark Baker's *Every Page is Page One (EPPO)*, the Google Developer Documentation Style Guide, Write the Docs / Docs-as-Code, GitBook's docs rebuild, and Rosenfeld/Morville/DITA Faceted Classification produced four core rules baked into `doc-writing` and `doc-audit`:

- **4-facet composition over fixed buckets:** Independent `Surface`, `Output & Rigor`, `Delivery & Runtime`, and `Audience` facets cover desktop apps, Rust/WASM CLIs, JS visualization packages, APIs, and bioinformatics workflows without custom product buckets.
- **Primary type + ARID + Hub/Assembly:** Keep one primary intent per page while allowing minimal inline context (ARID), Hub/Assembly routers, and compact small-repo layouts.
- **EPPO + Google prose mechanics:** Every page stands alone without linear-book dependencies, places conditions before instructions, and uses sentence-case doc-type heading grammar.
- **Scale-adaptive topology + Bonsai lifecycle:** Cap sidebar depth at 3 levels, treat URLs as contracts with 301 redirects on moves, and deprecate gracefully with top banners before sunsetting.

Read the complete synthesis in [research/docs-ia-and-writing-best-practices.md](https://github.com/obenno/doc-skills/blob/main/research/docs-ia-and-writing-best-practices.md).

## Attribution and third-party notices

All skill references credit their upstream primary sources directly so attributions travel cleanly even when sub-skills are installed standalone. Review the complete attribution list and upstream licenses (`GitbookIO/docs-skills` MIT, Wikipedia *Signs of AI writing* CC BY-SA 4.0, `agent-ecosystem/afdocs` MIT, and public IA/style guides) in [NOTICE](https://github.com/obenno/doc-skills/blob/main/NOTICE).
