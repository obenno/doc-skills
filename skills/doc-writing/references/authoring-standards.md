# Documentation Authoring Standards

Use this reference in Step 3 of `doc-writing` to draft clear, accurate, chunk-safe documentation. House style guides and glossaries override defaults here whenever they conflict.

## 1. Voice, Directness & Instruction Order

- **Lead with the answer or outcome:** State what the feature does, what the reader achieves, or the direct answer in the opening 1–2 sentences of the page and each section. Place history, methodology, and rationale after the answer (on benchmark or evaluation pages, open with the plain-English takeaway and *why* it behaves that way before hardware specs or tables).
- **Condition before instruction:** Place the qualifying condition at the start of the sentence (*"To skip validation, pass `--no-verify`"* or *"On macOS, run..."*) so readers can skip irrelevant steps immediately before reading the action.
- **Active voice, second person, imperative steps:** Write *"Run `cli init` to create a config file"* and *"Select **Save**"* rather than passive narration.
- **Plain, specific vocabulary:** Use concrete verbs (*use*, *lets you*, *reduces build time by 40%*) over vague adjectives (*robust*, *seamless*, *powerful*, *streamline*, *leverage*).
- **Confidence matched to evidence:** State verified behavior directly. When behavior is conditional, state the exact condition (*"Requests fail with `401` after the token expires"*) instead of hedging (*"may potentially fail"*).
- **Natural sentence rhythm:** Pair short sentences for actions and facts with medium sentences for relationships and conditions. Keep prose connected in paragraphs; reserve bullet lists for parallel items, options, and ordered steps.

## 2. Headings, Passage Clarity & ARID Balance

AI assistants and skimming readers both consume individual sections out of order. Make each section self-sufficient without turning prose into repetitive fragments:

- **Frontmatter description:** Write 50–160 characters summarizing the page's exact scope and intent, derived strictly from the page body.
- **Heading grammar by doc type:** Use sentence case. Start task/procedure headings with a **bare imperative verb** (*"Configure webhook retries"*, not *"Configuring webhook retries"*). Use **noun phrases** for concept and reference headings (*"Webhook retry policy"*). Every heading must make sense out of context (avoid bare *"Overview"* or *"Details"*), and every heading must have body text before any child subheading.
- **Explicit subjects:** Start paragraphs with the concrete noun (*"The sync worker retries failed jobs..."*) rather than ambiguous pronouns (*"It..."*, *"This..."*, *"They..."*) or linear references (*"as mentioned above"*, *"in the previous chapter"*).
- **Attached scope and exceptions:** Place plan tiers, version bounds, OS/platform limits, required roles, and data-loss/security warnings immediately beside the claim or step they qualify.
- **ARID balance (Accept some Repetition In Documentation):** Keep one canonical page for authoritative detail, while repeating the minimum local context a reader needs to complete the current step safely before linking out.
- **Consistent terminology:** Define product-specific terms near first use. When users commonly search by a colloquial alias, introduce it once alongside the official term (*"single sign-on (SSO)"*) and use the official term everywhere else.
- **Descriptive link text:** Name the target page or section in the anchor text (*"See [Webhook retry policy](...)"*), never positional text (*"click here"*, *"see below"*).

## 3. Code Examples, Tables & Visuals

- **Code blocks:** Always tag the fence language (`bash`, `ts`, `python`, `json`, `yaml`). Use realistic, copyable examples that include imports, error handling, or teardown when real usage requires them. Label placeholders clearly (`<API_KEY>`) and explain expected outputs and constraints nearby.
- **Commands & outputs:** Separate commands from command output so readers can copy-paste commands directly without stripping prompts or stdout.
- **Tables:** Introduce every table's purpose with a framing sentence or takeaway, use descriptive column headers, make rows understandable without relying on prior prose, and fill empty cells explicitly (`None` or `N/A`) so parsers and readers never misalign columns. Keep numeric and metric cells plain—avoid bolding every data cell or wrapping ordinary counts in backticks (reserve backticks for commands, flags, file paths, identifiers, and commit SHAs).
- **Images, videos & diagrams:** Repeat every technical value, UI label, menu path, shortcut, limit, or instruction shown in a visual as literal text or a table. Supply meaningful alt text describing the information conveyed, not just *"screenshot"*.
- **Mermaid diagrams:** Use diagrams when visualizing 3+ interacting components, pipeline DAGs, state transitions, or decision trees. Quote node labels containing parentheses or brackets (`id["Label (Detail)"]`) and prefer vertical (`flowchart TD`) layouts with short wrapped labels (`<br/>`) over wide horizontal chains so rendered SVGs stay readable without shrinking inside ~600–750 px doc columns.

## 4. Dual-Audience Hygiene (Humans + Agents)

- Keep user-facing guides free of internal implementation jargon (private helper names, internal ticket IDs, unreleased codenames). Place contributor internals in dedicated architecture or contributing docs.
- Mark unverified values explicitly as `[writer to confirm]` so reviewers catch gaps before publication.

### Copy-Paste Agent Prompts (One Prompt Per User Goal)

Treat **user goal** and **runtime/channel** as separate decisions. Write one self-contained, executable prompt (~80–160 words) per distinct user goal, and route verified runtimes or install channels *inside* that goal's prompt so the receiving agent handles the task end-to-end without unnecessary back-and-forth:

- **Ground in verified repo channels & source anchor:** Open with the goal verb, minimum version (when applicable), and the canonical `.md` or `/llms.txt` doc URL plus an offline fallback (local `README`, `--help`, or installed types). Derive actual publishing channels, package/binary names, subpath entry points, and non-interactive install/verify commands directly from Step 1 manifests and release workflows (`package.json`, `Cargo.toml`, `pyproject.toml`, Homebrew/Bioconda recipes, release CI, `skills/`). List only verified published channels (mark unverified ones `[writer to confirm]`), and collapse branching into one exact command when only one channel exists. Present **Use with an AI agent** before **Developer integration** when both audiences apply.
- **Autonomous-by-default with narrow escalation:** Pasting an install or integration prompt implies consent to inspect, install in user-space or project-local scope using non-interactive flags (`-y`/`--yes`), execute/wire, and verify end-to-end. Instruct the agent to pause **only** on: (1) uninferable inputs or genuine ambiguity, (2) high-risk or out-of-scope actions (`sudo`/system-wide changes, destructive overwrites, unexpected multi-GB downloads, or scaffolding an unrequested standalone app), or (3) a **2-attempt circuit-breaker** (stop with exact `stderr` and fallback options instead of config-thrashing or forcing `--force`/`--legacy-peer-deps`). Keep unknown optional metadata unspecified rather than copying sample defaults, and put required secrets in `.env.example` rather than chat or hardcoded files.
- **Scannable executable flow:** Structure the copied block concisely as `Goal + Reference` → `Inspect & Install/Apply` → `Verify & Guardrails` → `Return`, avoiding dense prose walls so humans can audit what they paste and agents never drop constraints.

| Reader's Goal | Pre-Flight & Autonomous Action | Guardrails, Verification & Deliverable |
|---|---|---|
| **Use existing software** | Check tool on `PATH`; if missing, detect OS/arch and install non-interactively via the repo's ordered user-space channels, then run on supplied inputs (or finish verified install and ask once in plain language for inputs) | Never scaffold an app, run `sudo` silently, or fill unknown optional metadata with sample defaults; verify with exact `--version`/smoke test and output check; return version, command run, output path/result, and domain warnings |
| **Integrate software** | Read manifests, lockfile, and framework/bundler config first to detect package manager, runtime target, and conventions; install the matching verified package/entry point non-interactively and wire minimal idiomatic integration with error handling and teardown | Never hardcode secrets (use `.env.example`), mock real integrations, or silently force `--legacy-peer-deps`; pause only on ambiguous target/feature, destructive/root-config edits, or 2 identical errors; run repo build/typecheck/tests and return packages/env vars added, files changed, verification results, and caveats |
| **Deploy or administer** *(when applicable)* | Inspect target config/topology and confirm environment/authorized scope when ambiguous; apply non-interactive deployment/config changes using verified channels | Require explicit approval for production/billing/destructive mutations; verify health/readiness checks and return endpoints, config changes, and rollback notes |

## Attribution

Draws on the [Google Developer Documentation Style Guide](https://developers.google.com/style), Mark Baker's *Every Page is Page One*, [Write the Docs](https://www.writethedocs.org/) (ARID), and [`GitbookIO/docs-skills`](https://github.com/GitbookIO/docs-skills) (MIT).
