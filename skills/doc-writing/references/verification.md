# Technical Verification & Freshness Checklist

Use this reference in Step 4 of `doc-writing` to verify every claim, code sample, link, and (when in scope) site-level agent endpoint against reality.

## 1. Codebase & Schema Drift Verification

Confirm every documented symbol and behavior directly against the repository:

- **API / SDK signatures:** Match function names, parameter names, types, optionality, return shapes, and thrown error codes to exported definitions or type declarations.
- **CLI commands & flags:** Compare documented commands, subcommands, flags, short aliases, env vars, and defaults against the parser definition or live `--help` output.
- **Configuration & schemas:** Verify config keys, nesting, accepted enum values, default values, and units (e.g., seconds vs milliseconds) against schema files or source constants.
- **OpenAPI / JSON Schema (if present):** Diff documented endpoints, HTTP methods, status codes, auth headers, and request/response bodies against the spec file.
- **Error messages & troubleshooting:** Verify quoted error strings and exit codes match actual code output verbatim.

Flag any discrepancy between existing docs and code; update stale claims within scope and report out-of-scope contradictions.

## 2. Code Sample Execution

Verify every new or modified code sample and shell command:

- **Run when possible:** Execute CLI commands, scripts, or test snippets in an isolated temp directory or test harness. Confirm exit code `0` and that documented output matches real output.
- **Check language tooling:** When execution requires external services or credentials unavailable locally, run available static checks (`tsc --noEmit`, `python -m py_compile`, `jq`, `yaml`/`json` parse, `cargo check`, `go vet`, etc.).
- **Check completeness:** Ensure examples show realistic inputs, error handling, and resource cleanup where production usage requires it, and contain zero real secrets or private internal names.
- **Report untestable samples:** Explicitly list any snippet that could not be executed (and why) in the final delivery summary.

## 3. Structural, Link & Terminology Checks

- **Local links & anchors:** Verify every relative file link resolves to an existing path and every `#anchor` matches an actual heading slug.
- **Navigation registration:** Confirm every new page is referenced in the site navigation (`SUMMARY.md`, sidebar config, or index page) unless deliberately unlisted.
- **Terminology & glossary:** Check product names, feature names, and capitalization against the repo glossary or existing canonical pages.
- **Public-repo hygiene (for public docs):** When publishing public docs from a broader workspace, scan touched docs for unintended private repo names, internal hostnames, or local paths.
- **Publishing-channel truth:** Cross-check every install command across `README`, docs, legal/notice files, and package or error hints against actual publishing workflows and live registries. Never document unpublished registry installs (for example, `cargo install <pkg>` when crates.io is excluded, or `brew install` before a tap exists); use verified source-build commands (`--git ... --locked`) or `[writer to confirm]`.
- **Docs build & rendered visual check:** If the repo defines a docs build or lint script (e.g., `npm run build`, `mkdocs build --strict`, `quarto render`), run it and confirm zero build errors or unknown-language warnings. When site styling, diagrams, or wide data tables are in scope, inspect rendered pages in a real browser (avoid synthetic DOMs whose font/`getBBox()` metrics misreport SVG size) across light and dark modes—checking diagram `viewBox` legibility and wide-table horizontal scroll, cell padding, and border margins.
- **Release & deployed-docs parity (when syncing a release or live site):** Compare the latest released tag and manifest version (`package.json`, `Cargo.toml`, `pyproject.toml`) against version pins, install commands, and copy-paste prompts in `README` and docs. When a published docs site exists, confirm the docs deploy workflow succeeded for the release commit/tag and check that live pages (and `/llms.txt` or `.md` mirrors, if served) match the released version—flagging stale deploys or workflows that miss tag-only releases.

## 4. Copy-Paste Agent Prompt Verification (When Agent Prompts Are Present)

Evaluate each copy-paste prompt independently—as pasted into a fresh agent session without page headings or prior conversation—before publishing:

- **Opening verb, source anchor & channel truth:** Confirm the first sentence states the intended user goal matching the copy-block label, embeds the canonical doc URL (with an offline/local fallback), and names only publishing channels, package/binary names, entry points, and non-interactive commands verified against the repo (collapsing single-channel tools without fake branching).
- **Autonomous flow & read-only pre-flight:** Confirm end-user prompts inspect `PATH`/OS and install/verify autonomously via user-space channels (asking once in plain language only for missing inputs while preserving unknown optional metadata), and developer prompts inspect manifests/lockfiles/configs before asking and install/wire using the repo's package manager without redundant install-permission prompts.
- **Narrow escalation, verification & circuit-breaker:** Confirm the prompt restricts pauses to missing inputs, genuine ambiguity, high-risk/out-of-scope mutations (`sudo`, destructive overwrites, scaffolding unrequested apps, hardcoded secrets, silent mocking, or `--force`/`--legacy-peer-deps`), specifies an exact verification command (`--version`/smoke test or build/typecheck/tests), stops after 2 identical failures with exact `stderr`, and states the final handoff summary.
- **Linked documentation version & preview drift:** Check every doc URL embedded in copied prompts. When verifying unpublished or preview docs that reference absolute production URLs, record which live vs. local doc version a receiving agent will fetch and flag mismatches before relying on version-specific guidance.
- **Fresh-session smoke checks (when live agent testing is feasible):** Test copied prompts in a disposable workspace with synthetic inputs—covering tool available vs. missing (autonomous install), unknown metadata, no inputs vs. supplied inputs, existing repo vs. ambiguous target feature, repeated-failure stop behavior, and preview-vs-published links—and confirm actions, file changes, and final outputs match the labeled goal.

## 5. Site-Level Agent Readiness (Only When Site Config Is in Scope)

Apply these `afdocs`-aligned checks to repository site config and static build output only (skip for single-page prose edits, and never mutate live hosting infrastructure directly):

- **Machine-readable index:** Generate `/llms.txt` (and optionally `/llms-full.txt` or nested `llms.txt` if the index grows past ~50K chars) in the static build listing canonical pages with concise descriptions.
- **Markdown availability:** Emit clean per-page `.md` mirrors in the static build output (or document `Accept: text/markdown` negotiation in repo site config) and advertise them via `<link rel="alternate" type="text/markdown">` or a subtle page directive so agents can discover them.
- **Clean Markdown output:** Strip navigation chrome, anchor permalink noise, and MDX `import` statements without deleting `import` lines inside fenced code blocks.
- **Truncation hygiene:** Split oversized reference pages that risk exceeding agent context/fetch truncation limits, and ensure critical content renders without requiring client-side JavaScript.

## Attribution

Site-level agent readiness checks informed by [`agent-ecosystem/afdocs`](https://github.com/agent-ecosystem/afdocs) (MIT) and the [Agent-Friendly Documentation Spec](https://agentdocsspec.com/spec/web/).
