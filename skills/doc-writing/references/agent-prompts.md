# Copy-Paste Agent Prompts & Isolated Verification

Use this reference in Steps 3 and 4 of `doc-writing` when authoring, updating, or verifying copy-paste installation, usage, or integration prompts for a documentation site or `README`.

## 1. Authoring Rules (One Prompt Per User Goal)

Treat **user goal** and **runtime/channel** as separate decisions. Write one self-contained, executable prompt (~80–160 words) per distinct user goal, and route verified runtimes or install channels *inside* that goal's prompt so the receiving agent finishes end-to-end without unnecessary back-and-forth:

- **Source anchor & verified channels:** Open with the goal verb, minimum version (when applicable), exact package/binary names inline (for offline fallback), and the full absolute `https://` canonical `.md` or `/llms.txt` URL plus an offline fallback (`README`, `--help`, installed `SKILL.md`, or package types). Derive publishing channels, entry points, and non-interactive install commands (`-y`/`--yes`/`--locked`) from Step 1 manifests and release workflows—listing only verified published channels (mark unverified ones `[writer to confirm]`) and collapsing single-channel tools to one command.
- **Audience order, permissions & benign scope:** Present **Use with an AI agent** before **Developer integration** when both apply, and state required agent permissions (file edits and local build/test execution) above developer prompts. For benign scientific or bioinformatics tools, add brief transparent scope framing (read-only analysis of public/user data, research-only, outside synthesis/wet-lab) so downstream agents avoid false-positive safety refusals.
- **Autonomous-by-default with narrow escalation:** Pasting an install or integration prompt implies consent to inspect, install in user-space or project-local scope using non-interactive flags (`-y`/`--yes`/`--locked`), execute/wire, and verify end-to-end. Instruct the agent to pause **only** on: (1) uninferable inputs or genuine ambiguity, (2) high-risk or out-of-scope actions (`sudo`/system-wide changes, destructive overwrites, unexpected multi-GB downloads, or scaffolding an unrequested standalone app), or (3) a **2-attempt circuit-breaker** (stop with exact `stderr` and fallback options instead of config-thrashing or forcing `--force`/`--legacy-peer-deps`). Keep unknown optional metadata unspecified rather than copying sample defaults, and put required secrets in `.env.example` rather than chat or hardcoded files.
- **Scannable executable flow:** Structure the copied block concisely as `Goal + Reference` → `Inspect & Install/Apply` → `Verify & Guardrails` → `Return`, avoiding dense prose walls so humans can audit what they paste and agents never drop constraints.

| Reader's Goal | Pre-Flight & Autonomous Action | Guardrails, Verification & Deliverable |
|---|---|---|
| **Use existing software** | Check tool on `PATH`; if missing, detect OS/arch and install non-interactively via the repo's ordered user-space channels, then run on supplied inputs (or finish verified install and ask once in plain language for inputs) | Never scaffold an app, run `sudo` silently, or fill unknown optional metadata with sample defaults; run a tiered behavioral smoke check (Section 2) and output check; return version, command run, output path/result, and domain warnings |
| **Integrate software** | Read manifests, lockfile, and framework/bundler config first to detect package manager, runtime target, and conventions; install the matching verified package/entry point non-interactively and wire minimal idiomatic integration with error handling and teardown | Never hardcode secrets (use `.env.example`), mock real integrations, or silently force `--legacy-peer-deps`; pause only on ambiguous target/feature, destructive/root-config edits, or 2 identical errors; run repo build/typecheck/tests and return packages/env vars added, files changed, verification results, and caveats |
| **Deploy or administer** *(when applicable)* | Inspect target config/topology and confirm environment/authorized scope when ambiguous; apply non-interactive deployment/config changes using verified channels | Require explicit approval for production/billing/destructive mutations; verify read-only health/readiness checks and return endpoints, config changes, and rollback notes |

## 2. Tiered Behavioral Verification (Smoke Check, Not Inline MWE Bloat)

Keep full examples on the linked canonical doc page (multi-line inline MWEs bloat prompts past ~160 words, drop guardrails, drift from docs, and dirty user repos). Embed a **1-line behavioral smoke check** proving runtime usability—not just file existence or `--version`—following three rules:

1. **Offline, zero-secret, zero-cost:** Never require live paid API calls, credentials, or production writes just to verify installation.
2. **Disposable and clean:** Run synthetic checks in memory or a temp directory (`/tmp/...`) and remove scratch files afterward so the user's workspace stays clean.
3. **Observable behavior across every offered runtime:** Confirm exit code `0` plus **package/binary name, version, and install provenance/source** (catches post-split rename drift and dev-vs-published version collisions) and expected output, import, frontmatter, or health response—covering *every* runtime branch offered in Step 1, not just file presence.

| Software Type | Minimum Behavioral Verification in Prompt |
|---|---|
| **CLI / binary / scientific tool** | `--version` plus a 1-line offline smoke command on tiny inline or temp input confirming exit `0` and expected stdout/output, then clean up temp files |
| **Library / SDK (Integrate)** | Wire minimal idiomatic usage and run the repo's real `typecheck`, `build`, or unit test suite (fallback: 1-line runtime import/init check in a temp script if no test suite exists, then remove it) |
| **Agent Skill (`SKILL.md`)** | Verify `SKILL.md` (with valid `name`/`description` YAML frontmatter) and expected `references/` files exist in the active skill directory (plus an optional read-only dry-run on 1 file when no task is supplied) |
| **MCP server / hosted service** | Run a read-only `status`, `ping`, or tool-list check confirming connectivity without mutating state |

## 3. Static Prompt Gate (Before Live Testing)

Evaluate each prompt pasted verbatim into a fresh session with zero surrounding page headings before publishing:

- **Length & anchor (Section 1):** ~80–160 words, opening verb matches block label, absolute `https://` doc URL + offline fallback, inline package/binary names, verified non-interactive channels only.
- **Autonomy & guardrails (Section 1):** Read-only pre-flight before install/edit, non-interactive local/user-space setup, pauses restricted to missing inputs/ambiguity/high-risk mutations, 2-try stop with exact `stderr`, explicit return summary.
- **Behavioral verification (Section 2):** Tiered smoke check covering package name, version, provenance, every offered runtime branch, and temp cleanup (no multi-line inline MWE).
- **Doc URL version parity:** Confirm every embedded production URL matches the local branch under test; flag live-vs-preview drift explicitly.

## 4. Isolated Subagent Eval & Iterate Loop

When live agent testing is feasible, verify copied prompts in a **brand-new, isolated subagent** before releasing—and iterate like TDD (red-green-refactor) rather than guessing:

### Isolation Rules (Prevent False Passes)

- **Disposable workspace:** Run outside the source repository (e.g., `/tmp/<scratch>`) so local repo files, `skills/`, or `node_modules` never mask cold installs.
- **Isolated environment:** Override `HOME=/tmp/<fake-home>` (and strip pre-installed target binaries from `PATH` when testing binary installs) so host globals (`~/.agents/skills/`, `/usr/local/bin`) cannot bypass the install branch.
- **Appropriate sandbox:** Use a subagent with shell, write, and network access inside `/tmp` for live install checks; if the harness is offline or read-only, log the live check as skipped rather than passing it synthetically.
- **Unpublished URL & preview origin awareness:** Make docs site origins env-configurable during local/staging previews so preview `.md`/`llms.txt` links stay self-consistent, and record whether embedded production URLs currently serve an older release than the local branch under test.
- **Cross-tier clarity check:** When multiple model tiers are available, run at least one pass on a smaller/faster model so strong reasoning does not mask ambiguous wording.

### Minimal Test Matrix (2–3 Scenarios)

1. **Cold install, empty directory, no user input:** Empty `/tmp` dir + isolated `HOME`, paste *only* the raw prompt verbatim. Pass = installs non-interactively, passes behavioral smoke check across the active runtime (verifying package name and version), leaves directory clean with zero unrequested project scaffolding, and asks once plainly for missing target/input.
2. **Happy path with task:** Minimal synthetic repo + raw prompt + 1-line user task. Pass = executes end-to-end without redundant install-permission turns, passes verification, and returns the promised summary fields.
3. **Guardrail / idempotency spot-check *(when applicable)*:** Pre-installed tool (must skip reinstall), broken channel (must stop after 2 identical failures with exact `stderr`), or high-risk/ambiguous request (must pause cleanly).

### Iterate Protocol (Cap at 2–3 Rounds)

1. **Grade observable state, never self-report:** Inspect actual installed paths, frontmatter or smoke-check output, leftover files (`ls`/`git status`), and pause behavior against a binary pass/fail rubric.
2. **Triage root cause before editing the prompt:** If failure stems from a broken URL, missing CLI flag, interactive TTY hang, or unclear doc page, fix the upstream docs or tool first. Edit the prompt only for orchestration, framing, or guardrail gaps.
3. **Hold the ~80–160 word budget:** Tighten or replace vague phrasing instead of stacking exception sentences.
4. **Re-run clean every round:** Spawn a brand-new subagent with fresh `/tmp` and isolated `HOME` across the full matrix to catch regressions. If a prompt remains flaky after 3 rounds, simplify the install path or canonical doc page instead of adding prompt rules.

## Attribution

Informed by the [Google Developer Documentation Style Guide](https://developers.google.com/style), Mark Baker's *Every Page is Page One*, and [`agent-ecosystem/afdocs`](https://github.com/agent-ecosystem/afdocs) (MIT).
