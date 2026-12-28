# Lens 1: AI Chunking, SEO & AEO Audit

Use this reference when auditing or optimizing pages so both human searchers and AI retrieval systems (RAG pipelines, Ask AI, answer engines) can find, chunk, retrieve, and quote them accurately.

Content-level SEO and AEO share the same foundations: clear primary intent, descriptive titles and headings, direct answers with attached scope, explicit subjects, and canonical single-source facts. Focus on genuine clarity rather than algorithm folklore; exclude site-level technical SEO (sitemaps, redirects, robots, JSON-LD, analytics, `/llms.txt`) unless explicitly requested.

## Part A: Chunk & Page Checks (`A-1` to `A-10`)

Evaluate every target page against all 10 binary checks. Report `PASS`, `FAIL` (with line/passage), or `N/A`.

| ID | Check | Target Standard |
|---|---|---|
| `A-1` | Frontmatter description | 50–160 characters stating the page's exact topic and scope, derived strictly from the page body. |
| `A-2` | Opening summary | First paragraph after `H1` answers "what is this and who is it for" in ≤2 sentences. |
| `A-3` | Context-free headings | Every heading names its specific concept, object, or task (e.g., *"Configure webhook retries"* passes; bare *"Overview"* or *"Details"* fails). Use sentence case (bare imperative for tasks, noun phrases for concepts/reference) and logical `H1` → `H2` → `H3` hierarchy with no skipped levels. |
| `A-4` | Non-empty sections | Every heading has introductory or body prose before any child subheading (`##` never stacked directly onto `###`) or Markdown table (no cold tables dropped directly under a heading), preventing empty retrieval chunks. |
| `A-5` | Chunkable section length | Sections stay roughly 40–300 words where natural (advisory target: merge thin 1-sentence fragments; split sprawling multi-topic sections). |
| `A-6` | Self-contained tables | Every table has descriptive column headers, row values understandable without prior prose, and explicit values (`None` or `N/A`) instead of blank cells. |
| `A-7` | Literal technical values | Field names, defaults, limits, paths, UI menu paths, keyboard shortcuts, and data schemas appear in prose or tables as literal text alongside any screenshots, charts, or videos (visual previews remain encouraged when paired with literal text and meaningful alt text). |
| `A-8` | Explicit subjects (EPPO) | Paragraphs start with the concrete noun they describe rather than ambiguous leading pronouns (`It`, `This`, `They`, `These`) or linear-book dependencies (*"as mentioned above"*, *"in the previous chapter"*) that break standalone retrieval. |
| `A-9` | Descriptive link text | Every link names its destination page or section (e.g., `[Webhook retry limits](...)` passes; *"here"*, *"click here"*, *"see below"* fail). |
| `A-10` | Navigation discoverability | Page is registered in the repo's navigation manifest (`SUMMARY.md`, sidebar config, or docs index) unless deliberately hidden. Mark `N/A` if the repo uses file-system auto-routing with no manifest. |

## Part B: Content-Level SEO & AEO Gate (10 Tests)

Test every material answer on the page before signing off:

1. **Intent:** The page satisfies one clear primary user question, topic, or task.
2. **Answer-first:** Each section leads with the direct answer or outcome before extended background.
3. **Title & heading distinction:** Page title and headings identify the exact content, align with sidebar navigation labels (no legacy QA/milestone test titles), and distinguish the page from sibling pages.
4. **Standalone passage:** Any retrieved section—or copy-paste agent prompt pasted into a fresh session—stands on its own without adjacent headings. For copy-paste prompts, verify: concise flow (~80–160w, no bloated multi-line inline MWE), absolute `https://` doc URL + inline package names, verified channels, autonomous setup with narrow escalation + 2-try stop, tiered behavioral verification (package name + version + provenance across every offered runtime + cleanup), and single audience goal.
5. **Attached qualification:** Conditions, limits, warnings, and exceptions sit immediately beside the claim or step they qualify so chunks never strip critical caveats.
6. **Explicit scope:** State applicable plan, version, role, platform, environment, region, or configuration clearly in present-tense release-day copy. Flag staging/preview or split-timeline wording in GA docs/site config, floating `blob/dev`/`main` links on versioned release sites, stale prior-version outputs, and stale single-mode claims after incremental feature additions.
7. **Consistent terminology:** Official product terms are defined near first use and applied consistently; common reader aliases appear once alongside the official term when helpful (*"single sign-on (SSO)"*).
8. **Clear structure & instruction order:** Steps use numbered lists with **conditions placed before instructions**, parallel items use bullets, comparisons use tables, and code blocks identify their language, inputs, outputs, and placeholders. Keep natural prose connected instead of forcing lists, tables, or FAQs where paragraphs read better.
9. **Canonical authority:** The page avoids contradicting or duplicating canonical answers elsewhere, links to canonical prerequisite/reference pages at the point of need, and supplies enough local context that links supplement rather than replace the answer.
10. **Human utility:** The page is clearer and faster for a human reader, free of keyword stuffing, artificial question headings, or repetitive phrasing; non-obvious modes or flags explain *when to use vs. avoid* ("why", not just syntax), and capabilities declared out of scope point to concrete downstream handoffs.

## Prioritizing Fixes

When reporting or applying fixes, order by retrieval and accuracy impact:

1. `A-1`, `A-2`, and failed **Intent / Answer / Qualification / Scope** tests (highest impact on top chunk and factual safety).
2. `A-3`, `A-8`, and **Canonical authority** contradictions.
3. Remaining structural checks (`A-4`, `A-5`, `A-6`, `A-7`, `A-9`, `A-10`).

In Fix mode, patch only failing checks; preserve passing prose and house voice.

## Attribution

Adapted from [`GitbookIO/docs-skills`](https://github.com/GitbookIO/docs-skills) (`ai-readiness` and `seo-aeo-documentation`, MIT), Mark Baker's *Every Page is Page One*, and the [Google Developer Documentation Style Guide](https://developers.google.com/style).
