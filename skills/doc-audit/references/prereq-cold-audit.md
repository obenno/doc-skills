# Lens 2: Cold-Reader Prerequisite Gap Audit

Use this reference on task pages (tutorials, quickstarts, setup guides, how-to pages) to catch steps, accounts, credentials, tools, permissions, and setup that the page assumes without stating.

Writers and authoring agents miss prerequisite gaps because they already hold codebase and product context in memory. Exposing gaps requires reading the page cold and listing assumptions explicitly before judging them.

## 1. Isolate Context (Cold-Reader Subagent)

- **When subagent dispatch is available:** Launch a read-only subagent and pass it **only** (a) the exact text of the target page and (b) this file's instructions. Exclude other repository docs, codebases, and prior conversation history.
- **If you are that subagent, or subagents are unavailable:** Run the procedure below directly without spawning another subagent.

### On-Page Evidence Rule

Every flagged gap must trace to explicit evidence on the page: a command a step runs, a variable/token/file it references, a resource it acts on, or a requirement mentioned anywhere on the page.

- Flag any assumption the page visibly depends on without supplying or linking beforehand—even if you could guess how to satisfy it.
- Skip assumptions drawn only from general familiarity with similar products (such as an unmentioned billing tier, firewall rule, or token scope the page never hints at).

## 2. Step-by-Step Audit Procedure

1. **State the task end state:** Write one sentence describing what the reader has when they finish.
2. **Inventory assumed state per step:** Walk through every step in order and list everything that must already be true for that step to succeed across these facet-aware categories:
   - **Accounts & access:** Sign-up, workspace/organization, invite, active login.
   - **Credentials:** API keys, tokens, SSH keys, passwords, and where to obtain them.
   - **Permissions, OS, ABI & plan:** Role, admin right, writable install directory (`~/.local/bin`, global package dir), OS/ABI compatibility floor (e.g., `glibc >= 2.27`, supported CPU architecture), OS permissions or unsigned-binary notices (macOS Gatekeeper/notarization, Windows SmartScreen), checksum tools, paid tier, or feature flag (only when evidenced on the page).
   - **Installed tools & runtimes:** CLI, language runtime, package manager (including bootstrap steps like `install.packages("pak")` or `optionalDependencies` support), SDK, container runtime (`Docker`/`Singularity`/`Conda`), and minimum version when relevant.
   - **Environment, hosting & compute:** Environment variables, working directory, config files, running local services, bundler/WASM/SSR setup (MIME/COOP-COEP/`"use client"`), DOM container sizing, or RAM/disk/GPU/HPC queue requirements.
   - **Existing resources & reference data:** Project, repository, database, app workspace state, sample input files, reference genomes/databases & pinned versions, samplesheets, pre-indexed/sorted/compressed inputs (e.g., `.bai`, `.tbi`, bgzipped files), or input-data hygiene invariants (deduplicated/primary records, matching IDs across paired files, header/suffix conventions).
   - **Prior steps:** Setup done on another page or values produced by an earlier step.
3. **Classify every assumption:**
   - **Stated:** Explicitly listed before the step that needs it (including in an opening sentence like *"connect your existing GitHub repository"*).
   - **Linked:** Linked to a page that sets it up, before the step that needs it.
   - **Late:** Mentioned on the page, but only *after* the step that needs it.
   - **Missing:** Never mentioned on the page despite being required by a step.
4. **Rate each `Late` or `Missing` item:**
   - **Blocks:** The step fails or cannot start without it.
   - **Slows:** The reader can likely figure it out, but must stop and search elsewhere.
5. **Filter noise:**
   - Omit baseline computer literacy (using a terminal, browser, or text editor).
   - Omit knowledge explicitly excluded by the page's audience statement (e.g., *"Assumes familiarity with Docker"*).
   - Deduplicate: record one item per distinct assumption even when multiple steps rely on it.
   - Keep wording/clarity critiques out of this lens (those belong in Lens 1 or Lens 3).

## 3. Report & Fix Format

Start with the one-sentence end state, then present `Late` and `Missing` items ordered `Blocks` first:

| Step | Assumes | Status | Impact | Suggested fix |
|---|---|---|---|---|

Below the table, list `Stated` and `Linked` items (one concise bullet each) so the writer sees what was already verified.

**In Fix mode:** Add or update a `## Prerequisites` section before Step 1 and move `Late` items there. Insert `[writer to confirm]` anywhere the page lacks a concrete version, role name, plan tier, or URL rather than guessing.

## Attribution

Adapted from [`GitbookIO/docs-skills`](https://github.com/GitbookIO/docs-skills) (`prerequisite-gap-checker`, MIT), extended with facet-aware OS, container/HPC, and reference-data cues.
