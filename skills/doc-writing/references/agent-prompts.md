# Copy-Paste Agent Prompts & Isolated Verification

Use this reference in Steps 3 and 4 of `doc-writing` when authoring, updating, or verifying copy-paste installation, usage, or integration prompts for a documentation site or `README`.

## 1. Authoring Rules (One Prompt Per User Goal)

Treat **user goal** and **runtime/channel** as separate decisions. Write one self-contained, executable prompt (~80–160 words) per distinct user goal, and route verified runtimes or install channels *inside* that goal's prompt so the receiving agent finishes end-to-end without unnecessary back-and-forth:

- **Ground in verified channels & source anchor:** Open with the goal verb, minimum version (when applicable), and the canonical `.md` or `/llms.txt` doc URL plus an offline fallback (local `README`, `--help`, installed `SKILL.md`, or package types). Derive actual publishing channels, package/binary names, subpath entry points, and non-interactive install/verify commands directly from Step 1 manifests and release workflows (`package.json`, `Cargo.toml`, `pyproject.toml`, Homebrew/Bioconda recipes, release CI, `skills/`). List only verified published channels (mark unverified ones `[writer to confirm]`), and collapse branching into one exact command when only one channel exists. Present **Use with an AI agent** before **Developer integration** when both audiences apply.
- **Autonomous-by-default with narrow escalation:** Pasting an install or integration prompt implies consent to inspect, install in user-space or project-local scope using non-interactive flags (`-y`/`--yes`/`--locked`), execute/wire, and verify end-to-end. Instruct the agent to pause **only** on: (1) uninferable inputs or genuine ambiguity, (2) high-risk or out-of-scope actions (`sudo`/system-wide changes, destructive overwrites, unexpected multi-GB downloads, or scaffolding an unrequested standalone app), or (3) a **2-attempt circuit-breaker** (stop with exact `stderr` and fallback options instead of config-thrashing or forcing `--force`/`--legacy-peer-deps`). Keep unknown optional metadata unspecified rather than copying sample defaults, and put required secrets in `.env.example` rather than chat or hardcoded files.
- **Scannable executable flow:** Structure the copied block concisely as `Goal + Reference` → `Inspect & Install/Apply` → `Verify & Guardrails` → `Return`, avoiding dense prose walls so humans can audit what they paste and agents never drop constraints.

| Reader's Goal | Pre-Flight & Autonomous Action | Guardrails, Verification & Deliverable |
|---|---|---|
| **Use existing software** | Check tool on `PATH`; if missing, detect OS/arch and install non-interactively via the repo's ordered user-space channels, then run on supplied inputs (or finish verified install and ask once in plain language for inputs) | Never scaffold an app, run `sudo` silently, or fill unknown optional metadata with sample defaults; run a tiered behavioral smoke check (Section 2) and output check; return version, command run, output path/result, and domain warnings |
| **Integrate software** | Read manifests, lockfile, and framework/bundler config first to detect package manager, runtime target, and conventions; install the matching verified package/entry point non-interactively and wire minimal idiomatic integration with error handling and teardown | Never hardcode secrets (use `.env.example`), mock real integrations, or silently force `--legacy-peer-deps`; pause only on ambiguous target/feature, destructive/root-config edits, or 2 identical errors; run repo build/typecheck/tests and return packages/env vars added, files changed, verification results, and caveats |
| **Deploy or administer** *(when applicable)* | Inspect target config/topology and confirm environment/authorized scope when ambiguous; apply non-interactive deployment/config changes using verified channels | Require explicit approval for production/billing/destructive mutations; verify read-only health/readiness checks and return endpoints, config changes, and rollback notes |

## 2. Tiered Behavioral Verification (Smoke Check, Not Inline MWE Bloat)

Checking only file existence or `--version` proves artifact presence, not runtime usability (it misses broken `PATH`/shared libraries, ESM/CJS mismatches, missing peer dependencies, invalid `SKILL.md` frontmatter, or skills installed to the wrong directory). Conversely, pasting a multi-line Minimal Working Example (MWE) directly into the copy-paste prompt bloats it past ~160 words, causes guardrail drop, drifts from canonical docs, and leaves scratch files in user repos.

Keep full code examples on the canonical linked doc page, and embed a **1-line behavioral smoke check** (or a directive to run the shortest smoke check from the reference doc) following three rules:

1. **Offline, zero-secret, zero-cost:** Never require live paid API calls, credentials, or production writes just to verify installation.
2. **Disposable and clean:** Run synthetic checks in memory or a temp directory (`/tmp/...`) and remove scratch files afterward so the user's workspace stays clean.
3. **Observable behavior:** Confirm exit code `0` plus expected output, import, frontmatter, or health response—not just file presence.

| Software Type | Minimum Behavioral Verification in Prompt |
|---|---|
| **CLI / binary / scientific tool** | `--version` plus a 1-line offline smoke command on tiny inline or temp input confirming exit `0` and expected stdout/output, then clean up temp files |
| **Library / SDK (Integrate)** | Wire minimal idiomatic usage and run the repo's real `typecheck`, `build`, or unit test suite (fallback: 1-line runtime import/init check in a temp script if no test suite exists, then remove it) |
| **Agent Skill (`SKILL.md`)** | Verify `SKILL.md` (with valid `name`/`description` YAML frontmatter) and expected `references/` files exist in the active skill directory (plus an optional read-only dry-run on 1 file when no task is supplied) |
| **MCP server / hosted service** | Run a read-only `status`, `ping`, or tool-list check confirming connectivity without mutating state |

## 3. Static Prompt Verification (Before Live Testing)

Evaluate each copy-paste prompt independently—as pasted into a fresh agent session without surrounding page headings or prior conversation—before publishing:

- **Opening verb, source anchor & channel truth:** Confirm the first sentence states the intended user goal matching the copy-block label, embeds the canonical doc URL (with an offline/local fallback), and names only publishing channels, package/binary names, entry points, and non-interactive commands verified against the repo (collapsing single-channel tools without fake branching).
- **Autonomous flow & read-only pre-flight:** Confirm end-user prompts inspect `PATH`/OS and install/verify autonomously via user-space channels (asking once in plain language only for missing inputs while preserving unknown optional metadata), and developer prompts inspect manifests/lockfiles/configs before asking and install/wire using the repo's package manager without redundant install-permission prompts.
- **Narrow escalation, behavioral verification & circuit-breaker:** Confirm the prompt stays within ~80–160 words (no bloated inline MWEs), restricts pauses to missing inputs, genuine ambiguity, or high-risk/out-of-scope mutations, specifies a tiered behavioral verification check with cleanup, stops after 2 identical failures with exact `stderr`, and states the final handoff summary.
- **Linked documentation version & preview drift:** Check every doc URL embedded in copied prompts. When verifying unpublished or preview docs that reference absolute production URLs, record which live vs. local doc version a receiving agent will fetch and flag mismatches before relying on version-specific guidance.

## 4. Isolated Subagent Eval & Iterate Loop

When live agent testing is feasible, verify copied prompts in a **brand-new, isolated subagent** before releasing—and iterate like TDD (red-green-refactor) rather than guessing:

### Isolation Rules (Prevent False Passes)

- **Disposable workspace:** Run outside the source repository (e.g., `/tmp/<scratch>`) so local repo files, `skills/`, or `node_modules` never mask cold installs.
- **Isolated environment:** Override `HOME=/tmp/<fake-home>` (and strip pre-installed target binaries from `PATH` when testing binary installs) so host globals (`~/.agents/skills/`, `/usr/local/bin`) cannot bypass the install branch.
- **Appropriate sandbox:** Use a subagent with shell, write, and network access inside `/tmp` for live install checks; if the harness is offline or read-only, log the live check as skipped rather than passing it synthetically.
- **Unpublished URL awareness:** Record whether embedded production URLs currently serve an older release than the local branch under test.
- **Cross-tier clarity check:** When multiple model tiers are available, run at least one pass on a smaller/faster model so strong reasoning does not mask ambiguous wording.

### Minimal Test Matrix (2–3 Scenarios)

1. **Cold install, no user input:** Empty `/tmp` dir + isolated `HOME`, paste *only* the raw prompt verbatim. Pass = installs non-interactively, passes behavioral smoke check, leaves directory clean, and asks once plainly for missing target/input (no unwanted app scaffolding).
2. **Happy path with task:** Minimal synthetic repo + raw prompt + 1-line user task. Pass = executes end-to-end without redundant install-permission turns, passes verification, and returns the promised summary fields.
3. **Guardrail / idempotency spot-check *(when applicable)*:** Pre-installed tool (must skip reinstall), broken channel (must stop after 2 identical failures with exact `stderr`), or high-risk/ambiguous request (must pause cleanly).

### Iterate Protocol (Cap at 2–3 Rounds)

1. **Grade observable state, never self-report:** Inspect actual installed paths, frontmatter or smoke-check output, leftover files (`ls`/`git status`), and pause behavior against a binary pass/fail rubric.
2. **Triage root cause before editing the prompt:** If failure stems from a broken URL, missing CLI flag, interactive TTY hang, or unclear doc page, fix the upstream docs or tool first. Edit the prompt only for orchestration, framing, or guardrail gaps.
3. **Hold the ~80–160 word budget:** Tighten or replace vague phrasing instead of stacking exception sentences.
4. **Re-run clean every round:** Spawn a brand-new subagent with fresh `/tmp` and isolated `HOME` across the full matrix to catch regressions. If a prompt remains flaky after 3 rounds, simplify the install path or canonical doc page instead of adding prompt rules.

## Attribution

Informed by the [Google Developer Documentation Style Guide](https://developers.google.com/style), Mark Baker's *Every Page is Page One*, and [`agent-ecosystem/afdocs`](https://github.com/agent-ecosystem/afdocs) (MIT).
