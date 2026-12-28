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
- **Must-have docs:** Command synopsis, subcommand/flag reference (long/short flags, types, defaults, env vars), mode/flag decision rationale ("why" and when to use vs. avoid), config precedence, stdin/stdout/stderr piping, exit codes, shell completion, and failure troubleshooting (dedicated page on 7+ page sites). Put prebuilt binary/package installs first with modern idiomatic ecosystem tooling (`pak`, `uv`, `npm`/`pnpm`, `cargo`) and source builds second; relegate deprecated or compatibility flags to migration notes.
- **Examples:** Follow standalone bare-`PATH` and inline-snippet rules in `authoring-standards.md`; explain any `example copy` command with `#` comments and prose, provide copyable pipelines (`jq`/redirects), separate commands from stdout, and show valid vs. invalid invocations.
- **Verify:** Diff flags, aliases, and defaults (including default output dimensions) against live `--help` or execution; run prebuilt-binary quickstart smoke commands in a toolchain-free `PATH`.

### `code-api` (Libraries, SDKs, UI Components, Packages)
- **Must-have docs:** Minimal working import/usage quickstart, type-homogeneous symbol/prop/event/method reference tables (exact types, optionality, divergent per-view defaults, return shapes, exact diagnostic codes; verify parity per language and browser vs. headless API before claiming it), error types/codes, and resource lifecycle (`dispose()` / `destroy()` / unmount).
- **Examples:** Follow standalone snippet rules in `authoring-standards.md`, including required `tsconfig.json` options (`resolveJsonModule`, `moduleResolution`) whenever TypeScript snippets import JSON or use bundler resolution.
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
- **Optional (interactive playground / live gallery):** For browser-runnable libraries (JS/WASM/Canvas/WebGL), consider a lazy-loaded showcase following four rules:
  - *Real component & layout:* Mount the library's actual renderer directly (no open/close toggle chrome), matching linked-view panel heights to standalone heights; document adaptive visual thresholds and interaction caveats (e.g., pixel-width LOD switching, asymmetric zoom vs. brush) right beside the demo.
  - *Reproduce & fixtures:* Place a concise idiomatic user snippet (driven from the same config as the live chart, not internal site harness code) inside a collapsed **Reproduce this plot** disclosure; bundle small (<50 KB) fixtures with descriptive domain filenames inside packages where supported, keep large (>50 KB) datasets as download links, and label any synthetic dataset clearly.
  - *Clean chrome & agent fallback:* Suppress verbose runtime/debug readouts globally across all embed containers via `sr-only` CSS (preserving a11y/test hooks), pair with literal code/text fallbacks (omit spatial deictics like *"the chart below"* that break in `.md` mirrors), and verify interactive state resets plus zero external network calls.
- **Verify:** Confirm visual previews match current code, check sizing/SSR caveats, and verify alt text describes the visual data.

### `data-artifact` (Structured Files, Formats, Scientific/Analytical Outputs)
- **Must-have docs:** Dedicated **Output Format & Field Reference** with complete realistic normal and edge-case examples, field-by-field definitions, coordinate conventions (e.g., 0-based half-open vs. 1-based inclusive), `null`/`NA`/empty-string semantics, in-band cell annotations or suffix/placeholder markers (e.g., trailing sigils or `.` placeholders verified against fixtures), and mapping or export helpers to standard community formats.
- **Verify:** Diff example outputs and field names directly against serializer/test fixtures.

### `scientific-method` (Bioinformatics, Statistics, ML, Numerical Software)
- **Scope & framing:** State validated organisms/assays/regimes, out-of-scope boundaries with downstream handoffs, research-only/non-clinical disclaimers, and brief benign-scope framing (read-only analysis of public/user data, outside synthesis/wet-lab) so AI agents avoid false-positive safety refusals.
- **Methodology & reproducibility:** Document release-level plain-language validation/parity methodology, algorithmic assumptions and mode/flag rationale (domain problem, speed/accuracy trade-offs, linked upstream papers), committed reproducibility scripts + pinned env files (exact tag/commit checkouts for historical-release replay guides; no ephemeral `/tmp` paths), toy dataset + expected QC, and input/runtime troubleshooting.
- **Attribution & notices:** Separate upstream software licenses from bundled third-party dataset provenance in `NOTICE`/`LICENSES.md` with primary license URLs, and include **Citations / How to Cite** (DOI, BibTeX, pinned tool/database versions).
- **Verify:** Check disclaimers, coordinate/unit conventions, version pins, and toy-dataset expected outputs against test fixtures or published benchmarks.

---

## Facet 3: Delivery & Runtime (How It Installs and Executes)

### `os-installed` (Native Desktop Apps, Installers, System Binaries)
- **Must-have docs:** Pre-download **Compatibility & Prerequisites** block placed *before* download/install commands covering OS/ABI floor (e.g., `glibc >= 2.27`), explicit supported vs. unsupported/planned architecture matrix, unsigned-binary trust notice, checksum verification command, and writable target directory (`mkdir -p ~/.local/bin`); per-OS install/update/uninstall instructions, OS security/permission prompts (macOS Gatekeeper/notarization, Windows SmartScreen, Linux AppImage/deb/Flatpak), local data/config/log paths, and backup/reset procedures.

### `multi-target` (Multi-Runtime, WASM/Workers, Cross-Language, Cross-Agent)
- **Must-have docs:** Upfront **Target & Entry-Point Selection Matrix** (*what* each target is, *why* the split exists, *when to choose* it); a Setup **Scenario Chooser Table** mapping each user workflow (grouped by user mental model, omitting internal bridge packages) to one minimal install command, automatically pulled dependencies, and an immediate verify command; target feature-parity table; runtime integration notes (Node/Bun vs. browser/Vite bundlers, Web Worker batching, SSR/hydration `window` guards, `.wasm`/`.gz` MIME/`Content-Encoding`/COOP-COEP/CSP headers).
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
