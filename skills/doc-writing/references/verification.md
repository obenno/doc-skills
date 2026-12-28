# Technical Verification & Freshness Checklist

Use this reference in Step 4 of `doc-writing` to verify every claim, code sample, link, and (when in scope) site-level agent endpoint against reality.

## 1. Codebase & Schema Drift Verification

Confirm every documented symbol and behavior directly against the repository:

- **API / SDK signatures:** Match function names, parameter names, types, optionality, return shapes, and thrown error codes to exported definitions or type declarations.
- **CLI commands & flags:** Compare documented commands, subcommands, flags, short aliases, env vars, and defaults against the parser definition or live `--help` output.
- **Configuration & schemas:** Verify config keys, nesting, accepted enum values, default values, and units (e.g., seconds vs milliseconds) against schema files or source constants.
- **OpenAPI / JSON Schema (if present):** Diff documented endpoints, HTTP methods, status codes, auth headers, and request/response bodies against the spec file.
- **Error messages, outputs & troubleshooting:** Capture runtime error JSON envelopes, default dimensions, exit codes, and troubleshooting payloads from live execution rather than hand-writing them; verify quoted error strings and diagnostic codes match actual output verbatim.

Flag any discrepancy between existing docs and code; update stale claims within scope and report out-of-scope contradictions.

## 2. Code Sample Execution

Verify every new or modified code sample and shell command:

- **Run when possible:** Execute CLI commands, scripts, or test snippets against the target release build in an isolated temp directory or test harness (testing prebuilt-binary end-user quickstarts in a toolchain-free `PATH`). Confirm exit code `0` and that documented output matches real output.
- **Cold-start end-user execution subagent (before major releases):** Static audits and unit tests can still miss compile typos, runtime fixture-key mismatches, buried DOM controls, or live JSON error drift. Launch an isolated, read-only user-persona subagent in a clean `/tmp` workspace (substituting local tarballs/binaries when unreleased) to execute *every* copy-paste example across built pages (CLI, strict TypeScript/JS, Rust, R/Python, and browser Playwright checking `elementFromPoint` on interactive controls plus 0 console errors), diff live JSON/error outputs against docs, and leave repo `git status` untouched.
- **Check language tooling:** When execution requires external services or credentials unavailable locally, run available static checks (`tsc --noEmit`, `python -m py_compile`, `jq`, `yaml`/`json` parse, `cargo check`, `go vet`, etc.).
- **Check completeness, stale removals & notices:** Confirm examples follow the standalone snippet rules in `authoring-standards.md` and contain zero real secrets or private names. After removing flags or changing packaging capabilities, verify against code/decision history first and grep sibling docs (`PRODUCT.md`, `docs/README.md`, package `README.md`s), agent prompts, comments, fixtures, and scripts for stale references. Re-run legal, disclaimer, and package-inventory tests after editing `README`, `NOTICE`, `LICENSES`, packed docs, or ADRs (verifying every file named in `NOTICE`/`LICENSES` ships in the packaged artifact).
- **Report untestable samples:** Explicitly list any snippet that could not be executed (and why) in the final delivery summary.

## 3. Structural, Link & Terminology Checks

- **Local links & anchors:** Verify every relative file link resolves to an existing path and every `#anchor` matches an actual heading slug.
- **Navigation registration:** Confirm every new page is referenced in the site navigation (`SUMMARY.md`, sidebar config, or index page) unless deliberately unlisted.
- **Terminology & glossary:** Check product names, feature names, and capitalization against the repo glossary or existing canonical pages.
- **Public-repo hygiene (for public docs):** When publishing public docs from a broader workspace, scan the entire repository (`README`, `NOTICE`, `LICENSES`, docs, site, ADRs, fixtures, `llms.txt`) for unintended private or originating sister product names, internal hostnames, or local paths (preserving only literal exported API symbols that cannot be renamed without breaking contracts).
- **Publishing-channel truth:** Cross-check every install command across `README`, docs, legal/notice files, and package or error hints against actual publishing workflows and live registries. Never document unpublished registry installs (for example, `cargo install <pkg>` when crates.io is excluded, or `brew install` before a tap exists); use verified source-build commands (`--git ... --locked`) or `[writer to confirm]`.
- **Docs build & manifest-derived versions:** Run the repo's docs build/lint script (`npm run build`, `mkdocs build --strict`, `quarto render`) and confirm zero build errors, unknown-language warnings, or uninterpolated template tokens (`{version}`, `${...}`). Derive site config, header, and Markdown-export version strings dynamically from the root package manifest; keep doc tests reading the real release pins rather than overriding them with checkout version.
- **Rendered visual & real-browser check:** When site styling, landing pages, diagrams, embedded widgets, or wide tables are in scope, confirm a dedicated landing page, brand light/dark palette, custom SVG logo + favicon (legible at 16/32 px in light & dark modes; cache-bust filename on updates), and subtle version badge. Inspect rendered pages in a real cache-disabled browser across desktop, tablet, and mobile viewports (skip synthetic DOMs whose `getBBox()` metrics misreport SVG size)—asserting **zero empty `<svg>` icons**, rendered syntax-highlighting CSS, legible diagram `viewBox`, balanced table cell padding + horizontal scroll, and unclipped stacked widgets (`elementFromPoint` hits interactive controls cleanly).
- **Polyglot multi-site deploys:** When co-deploying ecosystem sub-sites atomically (e.g., main docs site at `_site/` plus R `pkgdown` at `_site/r/`), configure monorepo source-link prefixes (`repo.url.source`), neutralize dark-mode CSS `filter: invert(1)` on embedded canvas/WebGL widgets, and exclude site build artifacts in `.Rbuildignore`.
- **Release & deployed-docs parity (when syncing a release or live site):** Match version pins, install commands, and prompts across **all** install/agent pages on exact token boundaries (preventing `1.2.30` from matching `1.2.3`), and pin release-site GitHub links to `blob/vX.Y.Z/` instead of floating `blob/dev` or `blob/main`. Confirm zero staging/preview or split-timeline copy leaks into GA HTML, site config, `.md` mirrors, `/llms.txt`, or search indexes (allowlisting legitimate asset names like `*-preview.svg` and checking search-index `_` tokenization). Sync homepage URLs across GitHub and manifests, confirm Pages branch/tag deployment policies (when default branch is `dev` or deploys trigger on tags), verify the deploy workflow passed for the release commit/tag, and check live pages, sub-sites, favicon, `/llms.txt`, and `.md` mirrors.

## 4. Copy-Paste Agent Prompt Verification (When Agent Prompts Are Present)

Load [agent-prompts.md](agent-prompts.md) (Sections 2–4) to run the static standalone prompt checks, confirm tiered behavioral smoke-check coverage (without bloated multi-line inline MWEs), check embedded doc URLs for preview-vs-production version drift, and—when live agent testing is feasible—execute the clean isolated subagent eval-and-iterate loop (disposable `/tmp` workspace, isolated `HOME`/`PATH`, observable-state rubric, root-cause triage, 2–3 round cap).

## 5. Site-Level Agent Readiness (Only When Site Config Is in Scope)

Apply these `afdocs`-aligned checks to repository site config and static build output only (skip for single-page prose edits, and never mutate live hosting infrastructure directly):

- **Machine-readable index (learning-graph order):** Generate `/llms.txt` (plus `/llms-full.txt` or nested `llms.txt` above ~50K chars) in the static build ordered explicitly by sidebar learning-graph sections (not alphabetical filename sort). Verify `#fragment` anchor targets inside split/compact `llms*.txt` bundles as well as HTML pages.
- **Markdown availability, `404` & origin hygiene:** Emit per-page `.md` mirrors in the static build (or configure `Accept: text/markdown` in repo site config), advertise `<link rel="alternate" type="text/markdown">` on real pages only (suppress on `404`), and keep site origin env-configurable so preview builds emit self-consistent preview URLs.
- **Built `.md` mirror fidelity (audit output directly):** Strip nav chrome, anchor permalink noise, and MDX `import` lines using line-by-line fenced-code state so code-block `import`s survive. Audit generated `dist/**/*.md` files for: aligned GFM table columns with escaped cell `|` characters, preserved inline `` `<code>` `` backticks inside cells (zero raw `<placeholder>` HTML leaks), zero spurious backslash escapes (`\--`, `\_`), decoded `#anchor` underscores (no `%5F`), preserved literal `\t` tabs in TSV examples, readable stripped card layouts, and untouched fenced code blocks when query-string cache keys are added to machine links.
- **Truncation, migration & dual-base-path hygiene:** Split oversized reference pages before agent fetch limits, ensure critical content renders without client-side JavaScript, and—after migrations or IA reorgs—verify 100% of the pre-migration URL/fragment/download inventory under both default and nested base paths.

## Attribution

Site-level agent readiness checks informed by [`agent-ecosystem/afdocs`](https://github.com/agent-ecosystem/afdocs) (MIT) and the [Agent-Friendly Documentation Spec](https://agentdocsspec.com/spec/web/).
