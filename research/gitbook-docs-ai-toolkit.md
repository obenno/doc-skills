# Research: GitBook Docs AI Toolkit & Agent Documentation Skills

Primary-source investigation conducted on 2026-12-15 to inform the design of a framework-agnostic, full-lifecycle documentation skill suite.

## Primary Sources

1. GitBook announcement blog (2026-11-16): <https://www.gitbook.com/blog/docs-ai-toolkit>
2. GitBook AI Toolkit landing page: <https://www.gitbook.com/ai-toolkit>
3. GitBook open-source skill repository (MIT): <https://github.com/GitbookIO/docs-skills>
4. Open roadmap issues (`GitbookIO/docs-skills` `#3`–`#11`): <https://github.com/GitbookIO/docs-skills/issues>
5. Agent-Friendly Documentation Spec evaluator (`agent-ecosystem/afdocs`, MIT): <https://github.com/agent-ecosystem/afdocs>

## 1. Toolkit Architecture

GitBook's Docs AI Toolkit is free, vendor-agnostic, and split into three pieces:

1. **Documentation Skills (`GitbookIO/docs-skills`)** — five `SKILL.md` skills installed via `npx skills add GitbookIO/docs-skills` for agents supporting the Agent Skills standard (Claude Code, Codex, Cursor, Gemini CLI, Antigravity, etc.).
2. **Skill Generator (`gitbook.com/skill-generator`)** — web tool converting a published docs URL into a product-knowledge `SKILL.md` so coding agents can *consume* product docs (not an authoring skill).
3. **Agent Score (`gitbook.com/agent-score`)** — web evaluator scoring site-level agent reachability and parseability across structural and content dimensions, built on `agent-ecosystem/afdocs` (which implements the Agent-Friendly Documentation Spec v0.6.0 across 28 checks including `/llms.txt`, `.md` URL mirrors, HTML directives, and page-size truncation risk).

## 2. Inventory of `GitbookIO/docs-skills`

Total size: ~39 KB across 7 content files (`README.md`, 5 `SKILL.md` files, and 1 sibling reference `TELLS.md`).

| Skill | Files & Size | Purpose & Core Mechanism |
|---|---|---|
| `ai-readiness` | `SKILL.md` (3.3 KB) | RAG/chunking linter running 10 binary checks (`A-1`–`A-10`): frontmatter `description` (50–160 chars), ≤2-sentence "what + who" opener, context-free headings, no consecutive empty headings, ~40–300 word sections, no empty table cells (`"None"`), literal technical text (not image-only), no paragraph-leading pronouns (`It`/`This`/`They`), descriptive link text, and `SUMMARY.md` listing (N/A if absent). Reports pass/fail table + offending line; fixes prioritized `A-1/A-2` → `A-3/A-8` → rest. |
| `humanizer` | `SKILL.md` (8.9 KB), `TELLS.md` (5.2 KB) | De-AI prose reviewer/rewriter adapted from Wikipedia's *Signs of AI writing*. Enforces strict ground rules: preserve all facts/numbers/conditions, never alter code/flags/paths/URLs/UI labels/frontmatter, defer to house style. Catalogues 14 AI tells (promotional vocab, ceremonial intros, recap outros, rule-of-three padding, negative parallelism, em-dash/bold/emoji spam, hedging stacks, vague attribution, chat residue, uniform rhythm, over-bulleted prose, significance inflation). Modes: `Review` (ranked findings) or `Rewrite` (clean text + 3–6 bullet change summary) + 8-point self-check. |
| `prerequisite-gap-checker` | `SKILL.md` (4.4 KB) | Audits task pages (tutorials, how-tos, quickstarts) **cold**: instructs spawning an isolated subagent given *only* the page text and rubric so repo knowledge does not mask gaps. Requires on-page evidence (no guessing from similar tools). Checks 7 assumption categories per step (accounts, credentials, permissions/plan, installed tools, env, existing resources, prior steps), classifies `Stated \| Linked \| Late \| Missing`, rates `Blocks \| Slows`, and inserts `[writer to confirm]` where specifics are missing. |
| `release-notes-writer` | `SKILL.md` (6.7 KB) | Drafts user-facing release notes/changelogs from `git log`, `gh pr list`, `gh api compare`, tickets, and diffs across a confirmed tag/version/date range. Matches existing `CHANGELOG.md` conventions first; drops internal/CI/refactor/unshipped noise; groups by impact (`Breaking changes` → `New` → `Improved` → `Fixed` by symptom → `Deprecated`); mandates a 4-part migration block on breaking changes (including unlabeled breaking changes like changed defaults or removed flags); flags missing docs/migration pages instead of linking PRs. |
| `seo-aeo-documentation` | `SKILL.md` (10.4 KB) | Content-level SEO and Answer Engine Optimization. Enforces 1 primary intent/page, answer-first sections with attached qualifications/scope, minimal-context passage clarity, canonical single-source answers, doc-type patterns (concept / procedure / reference / troubleshooting), and a 10-test verification gate (`Intent`, `Answer`, `Title/heading`, `Passage`, `Qualification`, `Scope`, `Terminology`, `Structure`, `Canonical`, `Human`). Explicitly rejects SEO folklore (keyword stuffing, forced FAQs/question headings) and excludes technical/site SEO (`llms.txt`, schema, robots). |

## 3. High-Leverage Patterns to Adopt

1. **Checkable completion gates:** Binary rule IDs (`A-1`–`A-10`), `Stated/Linked/Late/Missing × Blocks/Slows` matrix, 10-test AEO gate, and 8-point fact-preservation check eliminate vague "looks good" sign-offs.
2. **Context-isolated cold-reader subagent (`prerequisite-gap-checker`):** Authoring agents fill missing steps from repository memory; running the prerequisite pass in a subagent that sees *only* the drafted page exposes real onboarding blockers.
3. **Anti-hallucination & literal-freeze contracts:** `[writer to confirm]` markers prevent invented roles/plans/versions, and freezing literal tokens (code, CLI flags, paths, URLs, UI labels, frontmatter) keeps prose edits safe.
4. **Progressive disclosure (`humanizer` → `TELLS.md`):** Keeping a concise summary table in `SKILL.md` and pushing long examples into a sibling reference protects attention on core workflow steps.

## 4. Weaknesses & Unfilled Gaps

1. **Post-hoc editing bias (no authoring lifecycle):** Four of five skills lint or rewrite existing pages; one compiles changelogs. None guides greenfield authoring from codebases, CLI help, schemas, or tests.
2. **~60% rule overlap + permanent context load:** `ai-readiness` and `seo-aeo-documentation` duplicate answer-first framing, standalone passages, specific headings, descriptive links, pronoun elimination, and text-for-images across five separate always-loaded skill descriptions.
3. **Heavy negation:** Long `"Do not..."` lists (`seo-aeo-documentation`, `ai-readiness`) steer by prohibition instead of positive target framing.
4. **Open gaps acknowledged in `GitbookIO/docs-skills` issues `#3`–`#11`:**
   - `#11` Information architecture review (Diátaxis / page taxonomy, splitting vs consolidating)
   - `#8` Code sample checker (compiling/running examples against real code)
   - `#3` OpenAPI drift checker & `#9` Docs freshness audit (verifying docs against source of truth)
   - `#4` Broken link checker, `#5` Terminology checker, `#6`–`#7` Style guide extraction
   - `#10` Accessibility checker (alt text, diagram legibility, heading order)
5. **No deterministic static checks:** All rules rely purely on LLM inspection, even for mechanical checks (frontmatter length, empty table cells, consecutive headings, relative link targets, bare generic headings).
6. **Site-level agent readiness omitted:** `seo-aeo-documentation` explicitly excludes `/llms.txt`, raw `.md` mirrors, and HTML discovery directives (`afdocs` checks).

## 5. Design Decisions for Our Suite

To capture GitBook's strengths while closing every gap above under a minimal context-load budget:

- **Three portable, standalone-capable skills** under `skills/`:
  1. `skills/doc-writing/` — Full-lifecycle authoring workflow (discover house style & code truth → IA/doc-type plan → grounded draft → code/link/freshness verification → invoke `doc-audit`), with disclosed `references/` (`ia-and-types.md`, `authoring-standards.md`, `verification.md`).
  2. `skills/doc-audit/` — Standalone invokable audit & surgical polish sub-skill with three composable lenses in disclosed `references/` (`ai-seo-aeo.md`, `prereq-cold-audit.md`, `de-ai-prose.md`) plus a zero-dependency deterministic static linter (`scripts/check_doc.py`).
  3. `skills/release-notes/` — Standalone portable release-notes and changelog compiler with disclosed `references/templates-and-filters.md`.
- **Framework-agnostic by default:** Works across Markdown/MDX, Starlight, VitePress, Docusaurus, Mintlify, GitBook, Quarto, MkDocs, and repository READMEs; framework specifics defer to detected repo configs.
- **Zero broken cross-skill links:** Every skill bundles its own `references/` and `scripts/` so any sub-skill can be copied or installed individually; `doc-writing` invokes `doc-audit` and `release-notes` by skill name with concise inline fallbacks if installed alone.
