# Faceted Software Documentation Profiles

Use this reference in Step 1 of `doc-writing` to adapt required sections, examples, and verification checks to any software project without relying on rigid product buckets.

Select **all applicable values** across the four orthogonal facets, then compose only the matching rules below.

---

## Facet 1: Interaction Surface (How Users Operate the Software)

### `gui` (Desktop Apps, Web UIs, Extensions, Dashboards)
- **Must-have docs:** Task-oriented workflows, UI navigation paths (`File` > `Export` > `CSV`), keyboard shortcut reference (`Cmd+S` / `Ctrl+S`), settings/preferences reference, and state/reset troubleshooting.
- **Examples & visuals:** Prefer cropped, annotated screenshots or short clips over full-screen captures (reduces maintenance churn); repeat every UI label, menu path, shortcut, and limit as literal text.
- **Verify:** Match exact UI labels, menu paths, shortcuts, and dialog wording against the current build.

### `cli` (Command-Line & Terminal Tools)
- **Must-have docs:** Command synopsis, subcommand/flag reference (long/short flags, types, defaults, env vars), decision guidance ("why" and when to use vs. avoid high-impact modes/flags), config precedence, stdin/stdout/stderr piping behavior, exit codes, shell completion setup, and troubleshooting for common exit codes and input/environment failures (dedicated page on 7+ page sites).
- **Examples:** Provide copyable pipelines (e.g., with `jq`/redirects), separate commands from stdout, and show valid vs. invalid invocations.
- **Verify:** Compare flags, aliases, and defaults against live `--help` output or argument parser code; execute smoke commands and check exit codes.

### `code-api` (Libraries, SDKs, UI Components, Packages)
- **Must-have docs:** Minimal working import/usage quickstart, exported symbol/prop/event/method reference (types, optionality, defaults, return shapes), error types/codes, and resource lifecycle (`dispose()` / `destroy()` / unmount cleanup).
- **Examples:** Include imports, realistic inputs, typed error handling, and teardown hooks.
- **Verify:** Diff signatures and defaults against exported types/code; typecheck or run code snippets.

### `network-api` (REST, GraphQL, gRPC, WebSockets, Webhooks)
- **Must-have docs:** First-call quickstart (<5 min), authentication/scopes, core resource model, endpoint/operation reference, pagination, rate limits, idempotency/retries, webhook signature verification, and status/error code catalog.
- **Examples:** Copyable `curl` and SDK requests paired with realistic success and error response payloads.
- **Verify:** Diff paths, methods, headers, schemas, and status codes against OpenAPI/protobuf/GraphQL specs or handlers.

### `config-schema` (Config Files, Schemas, DSLs, Plugins, Agent Skills)
- **Must-have docs:** File location and discovery precedence, complete key/frontmatter schema table (type, required, default, allowed values), trigger/invocation rules, host-tool compatibility matrix, and minimal vs. full commented examples.
- **Examples:** Validated YAML/JSON/TOML/DSL files and clear error cases.
- **Verify:** Parse examples against schema/validator; verify discovery paths and frontmatter keys against host specs.

### `workflow-pipeline` (DAG Pipelines: Nextflow, Snakemake, WDL, CWL, ETL)
- **Must-have docs:** Stage-level DAG diagram, input samplesheet/manifest schema (exact columns, IDs, paired/grouped rows), reference database/index setup and pinned versions, resume/checkpoint behavior, intermediate vs. final output directory map, and a fast toy test profile (`-profile test`).
- **Examples:** Minimal runnable test command + sample manifest + expected output tree/QC summary.
- **Verify:** Validate manifest columns, parameter names, and test-profile execution against pipeline config.

---

## Facet 2: Output & Rigor (What the Software Produces or Claims)

### `visual-output` (Charts, Canvas/SVG/WebGL, UI Components, Reports)
- **Must-have docs:** Visual-first gallery pairing rendered previews directly with minimal producing code, container sizing and responsiveness requirements (`width`/`height`, resize observers), theming/dark mode, and accessibility (keyboard navigation, ARIA, alt text).
- **Optional (interactive playground):** When the library runs directly in the browser (JS/WASM/Canvas/WebGL), consider adding a lazy-loaded docs playground. Inspect existing repo examples, demos, and test fixtures first and reuse them whenever suitable (creating new minimal labeled sample data only if none exist or repo fixtures are too large for browser loading), paired with copyable producing code, optional client-side file input, and literal text/code fallbacks so `.md` mirrors and `/llms.txt` stay complete without JS.
- **Verify:** Confirm visual previews match current code, check sizing/SSR caveats, and verify alt text describes the visual data.

### `data-artifact` (Structured Files, Formats, Scientific/Analytical Outputs)
- **Must-have docs:** Dedicated **Output Format & Field Reference** with complete realistic normal and edge-case examples, field-by-field definitions, coordinate conventions (e.g., 0-based half-open vs. 1-based inclusive), `null`/`NA`/empty-string semantics, in-band cell annotations or suffix/placeholder markers (e.g., trailing sigils or `.` placeholders verified against fixtures), and mapping or export helpers to standard community formats.
- **Verify:** Diff example outputs and field names directly against serializer/test fixtures.

### `scientific-method` (Bioinformatics, Statistics, ML, Numerical Software)
- **Must-have docs:** Scope & qualification boundaries (validated organisms/assays/regimes vs. out-of-scope; research-only/non-clinical disclaimer where applicable; plus downstream handoffs for out-of-scope steps such as visualization), algorithm/statistical assumptions, decision rationale for major algorithmic modes/flags (domain problem solved, precision/recall or speed/accuracy trade-offs, when to use vs. avoid, linked to upstream papers or source docstrings), random-seed and version reproducibility, toy test dataset with expected QC/metrics, troubleshooting common input/runtime failures, and **Citations / How to Cite** (DOI, BibTeX, pinned upstream tool/database versions).
- **Verify:** Check disclaimers, coordinate/unit conventions, version pins, and toy-dataset expected outputs against test fixtures or published benchmarks.

---

## Facet 3: Delivery & Runtime (How It Installs and Executes)

### `os-installed` (Native Desktop Apps, Installers, System Binaries)
- **Must-have docs:** Supported OS/architecture matrix, per-OS install/update/uninstall instructions, OS security/permission prompts (macOS Gatekeeper/notarization, Windows SmartScreen, Linux AppImage/deb/Flatpak), local data/config/log paths, and backup/reset procedures.

### `multi-target` (Multi-Runtime, WASM/Workers, Cross-Language, Cross-Agent)
- **Must-have docs:** Upfront **Target & Entry-Point Selection Matrix** explaining *what* each target/adapter is, *why* the split exists, and *when to choose* it; target feature-parity table; runtime-specific integration notes (Node/Bun vs. browser/Vite bundlers, Web Worker batching, SSR/hydration `window` guards, `.wasm`/`.gz` MIME/`Content-Encoding`/COOP-COEP/CSP hosting headers).
- **Optional (browser playground):** When a browser/WASM target exists, consider an isolated, lazy-loaded live playground for genuinely browser-runnable features—reusing existing repo demos/fixtures first before authoring new toy data (keeping Node-only or native APIs as static runnable snippets or external sandbox links, paired with literal docs for agents).

### `container-hpc` (Conda/Bioconda, Docker, Singularity/Apptainer, HPC/Cloud Batch)
- **Must-have docs:** Environment/container profiles, pinned image/package tags, HPC/cloud executor configs (`SLURM`, `PBS`, `AWS Batch`), offline/air-gapped container & reference-database caching, and CPU/RAM/disk/GPU sizing guidance.

### `hosted-service` (Cloud SaaS, Self-Hosted Servers)
- **Must-have docs:** Account/org onboarding, authentication/SSO and RBAC roles, plan-tier feature gates, quotas/limits, regions/data residency, and (if self-hosted) deployment env vars, persistence, upgrades, and backups.

---

## Facet 4: Audience (Who Reads the Docs)

- **`end-user`:** Lead with task outcomes in plain domain language; keep internal code symbols, build flags, and architecture internals out of user guides.
- **`developer`:** Lead with install, runnable code, exact types/schemas, error handling, and integration boundaries.
- **`operator`:** Lead with deployment topology, permissions/security, config, upgrades, monitoring, backup/recovery, and incident troubleshooting.

### Multi-Audience Routing Rule

When a project serves **2+ audiences** (e.g., a Rust bioinformatics CLI + npm/WASM tool serving both `end-user` analysts and `developer` integrators):

- Route audiences explicitly at the top of the Hub/`README` (e.g., *"Run the CLI (Analysts)"* vs. *"Embed via npm/WASM or Rust API (Developers)"*).
- Keep each track clean: end-user quickstarts show Bioconda/binary install + sample dataset + output meaning without bundler/FFI internals; developer guides jump straight to entry points, schemas, and lifecycle contracts.
- Extend audience routing to readers operating or integrating the software through an AI agent: provide separate, clearly labeled copy-paste prompts for each audience goal (leading with end-user operation when both apply) rather than funneling all readers into one developer integration prompt.

## Attribution

Faceted classification model informed by Rosenfeld, Morville & Arango's *Information Architecture: For the Web and Beyond* and OASIS DITA conditional profiling.
