# Information Architecture & Document Types

Use this reference in Step 2 of `doc-writing` whenever creating pages, reorganizing a docs tree, deprecating content, or deciding whether to split or consolidate pages.

## 1. Pick One Primary Document Type Per Page

Give every page **one primary intent and doc type** so readers and retrieval chunks never wade through mixed theory, tutorials, and exhaustive tables.

| Doc Type | Reader's Goal | Required Structure |
|---|---|---|
| **Tutorial / Quickstart** | Reach a working end state from zero | 1. Outcome + time/scope (≤2 sentences)<br>2. Explicit **Prerequisites** (tools, accounts, versions, credentials, sample data)<br>3. Ordered numbered steps with copyable commands and expected output after key steps<br>4. Verification check proving success<br>5. Concrete **Next steps** links |
| **How-To / Task Guide** | Accomplish one concrete goal | 1. Outcome + applicability/scope<br>2. Prerequisites (stated or linked before Step 1)<br>3. Goal-oriented steps with conditions placed before instructions and caveats attached inline<br>4. Verification step + common failure link |
| **Concept / Explanation** | Understand how or why something works | 1. Concise definition in opening paragraph<br>2. Mental model / architecture (diagram when relationships span 3+ components)<br>3. How it interacts with adjacent concepts<br>4. Boundaries, trade-offs, and limits |
| **Reference** (API, CLI, Config, Output Format) | Look up exact behavior reliably | 1. Purpose + scope/version<br>2. Exact signature/syntax/schema<br>3. Parameter/field table (name, type, required, default, accepted values, constraints; fill empty cells with `None` or `N/A`)<br>4. Realistic valid + edge/error examples<br>5. Side effects, exit codes, error codes |
| **Troubleshooting** | Diagnose and fix a concrete failure | 1. Exact observable symptom (verbatim error message or behavior)<br>2. Scope (affected versions/environments)<br>3. Ranked likely causes with diagnostic check for each<br>4. Corrective action per cause<br>5. Verification confirming recovery |
| **Hub / Assembly** | Orient within a domain, feature, or multi-step workflow | 1. Scope summary (what this area covers and who it is for)<br>2. Audience or task routing table/cards linking to dedicated Tutorial, How-To, Concept, and Reference pages<br>3. Optional short shared overview before handing off |
| **README** | Evaluate, install, and run a repository | 1. One-sentence product summary + scope/safety disclaimer if applicable<br>2. Entry-point / audience routing and supported targets<br>3. Minimal working install + quickstart example<br>4. Links to deeper docs, configuration, contributing, and license |

### Pragmatic Exceptions to Pure Single-Type Pages

- **Inline ARID support:** A primary page may include brief local context (e.g., a 2-sentence concept reminder or a top-failure callout inside a How-To) so readers avoid pogo-sticking across links, while linking to the canonical page for full depth.
- **Small repositories (≤6 docs):** A compact library, CLI, or skill repo may combine Quickstart + compact Reference + Troubleshooting under clearly separated `H2` sections inside `README.md` or a single doc rather than fragmenting into thin stub files. Give standalone-usable modules or sub-skills their own dedicated pages when users invoke them independently.

## 2. Every Page is Page One (EPPO)

Assume both human readers and AI agents land directly on any interior page from search, error logs, or retrieval chunks:

- Establish the product, scope, and problem in the first two sentences.
- Write self-contained sections free of linear-book dependencies (replace *"as we saw in the previous chapter"* or *"see above"* with the concrete subject and a descriptive link).
- Link out to prerequisites and logical next steps so each page acts as a local hub without bloating into a full manual.

## 3. Scale-Adaptive Organization Topologies

Follow the repository's existing docs layout whenever one exists. When organizing a docs tree from scratch or restructuring an overgrown one, match topology to scale and avoid mirroring internal org charts:

| Docs Scale | Recommended Layout | Sub-Tree Organization |
|---|---|---|
| **Small** (≤6 pages) | `README.md` Hub + flat `docs/` (`getting-started.md`, `<tool-or-subskill>.md`, `reference.md`, `troubleshooting.md`) | No nested subdirectories; use clear `H2`/`H3` sections inside pages. |
| **Medium** (7–50 pages) | Hybrid Journey / Diátaxis top level: `getting-started/`, `guides/`, `concepts/`, `reference/`, `troubleshooting/`, `changelog.md` | Match each quadrant to its natural axis: **Reference** mirrors public API/CLI/module architecture; **Guides** group by user tasks; **Getting Started** stays linear; **Concepts** group by architectural theme. |
| **Large / Multi-Product** (50+ pages) | Domain or persona hubs: `docs/<product-or-domain>/` (or persona tabs) | Each domain hub segments locally into Getting Started, Guides, Concepts, and Reference so users stay inside their domain. |

### Navigation Depth & Structure Rules

- **Cap depth at 3 levels:** Level 1 (pillar or domain) → Level 2 (feature or task group) → Level 3 (page). Represent Level 4+ inside the page via `H2`/`H3` table-of-contents anchors.
- **One index/hub per folder:** Give each top-level directory an `index.md` (or `README.md`) summarizing its contents and routing readers to the right child page.
- **Plain top-level nav labels & H1 alignment:** Use conventional, scannable nouns for top-level sidebar and hub labels (*"Overview"*, *"Input Files"*, *"Installation"*, *"Reference"*), reserving bare imperative verbs for procedural headings and how-to titles. Audit every page's `H1` against its sidebar label so titles reflect user workflows rather than legacy QA or milestone test names; keep specialized demos in **Guides** (not Quick Starts) and give cross-cutting tasks (such as styling/theming) a dedicated How-To guide.
- **Strict heading hierarchy:** One `H1` (page title), `H2` for major sections, `H3` for subsections. Never skip heading levels for visual styling.

## 4. Front-Load Decision-Critical Information

Order overview pages, Hub pages, and `README.md` by user decision value:

1. **What it is, what it does not do, and boundaries** (explicit non-goals, qualification, compatibility, or safety disclaimers—never conflating downstream visualization with upstream computation, or test-suite coverage with per-result scientific or clinical correctness).
2. **Audience / entry-point routing** — when serving multiple audiences or exposing multiple adapters/targets, provide an upfront comparison table explaining *what* each is, *why* the split exists, and *when to choose* it. When offering copy-paste AI agent prompts on a `README`, Hub, or agent guide, place separate clearly labeled entries for **Use with an AI agent** (first when end users are served), **Developer integration**, and **Deploy / administer** (when applicable) so readers choose their intended deliverable before copying.
3. **Supported targets & distribution channels** (OS, runtimes, package registries, containers).
4. **High-level architecture** — show user-facing data flow and boundaries; keep internal file paths and private helper symbols in a dedicated contributor doc.

- **Re-implementations, ports & wrappers:** When the software re-implements, ports, or wraps an existing tool or published method:
  - State the relationship directly (*"A [language] reimplementation/port/wrapper of [upstream]"*) in the `README`, landing/overview opening, and site/`/llms.txt` description rather than hedging.
  - Distribute upstream credit cleanly across four layers rather than burying it in legal files or cramming it into one page: (1) **Homepage** 1-line upstream acknowledgment + headline parity/metric, (2) **Overview** primary acknowledgment with original authors, paper citation, upstream link, and non-affiliation note if unofficial, (3) **Benchmarks / Comparison** methodology, datasets, and scope limits, and (4) **`NOTICE` / Licensing** formal copyright and license terms.
  - Inspect the upstream tool's primary tutorial/wiki/README alongside your codebase to cover expected surrounding workflows (input preparation, common parameter recipes, migration differences, troubleshooting) and add explicit **downstream handoffs** for any common upstream capability declared out of scope.
  - Surface end-to-end parity evidence and intentional behavioral differences prominently from the overview or benchmarks page.

## 5. Splitting vs. Consolidating Pages

- **Split a page when:**
  - It answers two independent user intents (e.g., *"Configure SSO"* and *"SAML attribute reference"*).
  - It exceeds ~1,500–2,000 words, forces readers to scroll past unrelated platforms/audiences, or risks single-fetch truncation in coding agents.
  - Retrieval chunks would routinely pull unrelated constraints together.
- **Consolidate or keep together when:**
  - Two pages answer the same question with slightly different titles (splits search authority and causes contradiction drift).
  - Splitting separates a rule from the exception, scope, or prerequisite that makes it safe.
  - A proposed page would contain only 1–2 thin paragraphs better kept as a subsection of its parent.

## 6. Navigation, URL Permanence & Deprecation Lifecycle

- **Register every page:** Add new pages to the repo's navigation manifest (`SUMMARY.md`, sidebar config, frontmatter order, or README index) unless deliberately unlisted.
- **Treat URLs as contracts:** Use lowercase `kebab-case` slugs describing stable concepts or tasks (avoid dates, temporary codenames, or deep fragile paths). Before any framework migration or major IA reorganization, inventory all existing URLs, `#fragment` anchors, and downloadable assets so none break. Whenever moving or renaming a published page, record permanent `301` redirects in the repository's static redirect or site config rather than mutating live servers directly.
- **Deprecate gracefully (Bonsai maintenance):** Place a top admonition on deprecated pages stating (1) deprecated status, (2) version/date of deprecation and planned removal, and (3) link to the replacement or migration guide. Retain through the sunset window, then redirect or prune obsolete pages instead of leaving unmaintained content to mislead users and AI retrieval.

## Attribution

Draws on [Diátaxis](https://diataxis.fr/), Red Hat Modular Documentation, Mark Baker's *Every Page is Page One*, and [Write the Docs](https://www.writethedocs.org/) (ARID, URL permanence, and Docs-as-Code maintenance).
