# DEVELOPMENT.md

## META
- Status: `A`=active, `X`=superseded
- Area: `SKL`=skills, `WEB`=Starlight website, `CI`=GitHub Actions/Pages, `DOC`=docs/notices
- Kind: `F`=feat, `B`=bugfix, `R`=refactor, `D`=docs
- Fields: `D:` decision+why | `C:` invariants/contracts | `F:` files | `V:` validation | `L:` limits/next

## STATE
- Repo: `https://github.com/obenno/doc-skills` | Docs URL: `https://obenno.github.io/doc-skills`
- Branches: `dev` (shared integration), `main` (live `skills.sh` + GitHub Pages release branch; merge verified `dev` only + tag every release tip `vX.Y.Z`)
- Skills (`skills/`): 100% pure Markdown, zero runtime deps — `doc-writing` (84L + 4 refs), `doc-audit` (55L + 3 refs), `release-notes` (61L + 1 ref); each ref carries standalone `## Attribution`
- Website (`website/`): Astro 7 + Starlight + `starlight-llms-txt` + client-side Sätteri-safe Mermaid v11.17.2 + raw `.md` mirrors (`src/integrations/markdown-mirrors.mjs`)
- Active invariants: isolated `website/package.json`; zero Python/runtime deps in `skills/` or CI; zero broken local links; root `NOTICE` + standalone ref attributions; `/llms.txt`, `/llms-full.txt`, `/llms-small.txt`, and `<slug>.md` emitted clean; copy-paste agent prompts scoped one-per-user-goal, autonomous-by-default, grounded in repo-verified channels/docs with narrow escalation & 2-try stop; release rules enforced in `AGENTS.md`

## LOG
- 2026-12-18T02:22Z D007[A][SKL][D]: D:Added brief optional attribution recommendation for re-implementations/ports on overview/README pages in `ia-and-types.md` (recommendation, not requirement) | C:Full license notices/citations stay in NOTICE/LICENSE or attribution section | F:skills/doc-writing/references/ia-and-types.md,DEVELOPMENT.md | V:file review + pure-md check | L:-
- 2026-12-17T23:59Z D006[A][SKL][F]: D:Upgraded agent prompts to autonomous repo-grounded protocols (verified channels, doc anchor, non-interactive install, verify, 2-try stop, narrow escalation); rewrote agents.md | C:80-160w, verified channels only, pause on ambiguity/risk/2-try stop | F:skills/doc-writing/**,skills/doc-audit/references/ai-seo-aeo.md,docs/doc-writing.md,website/src/content/docs/** | V:astro build 0 err/9p/8 .md + pure-md | L:-
- 2026-12-17T23:28Z D005[A][DOC][D]: D:Added root `AGENTS.md` with repo invariants (pure-Markdown skills, docs/site sync, website isolation/Mermaid v11 pin) and branch/release policy (`skills.sh` + Pages live-track `main`) | C:Work on `dev` only; release via verified `dev`->`main` merge + `vX.Y.Z` tag | F:AGENTS.md,DEVELOPMENT.md | V:file review | L:-
- 2026-12-17T13:19Z D004[A][SKL][F]: D:Switched agent prompts from single unified prompt to one-per-user-goal (use/integrate/deploy, runtimes routed inside) in `doc-writing`, added standalone prompt check in `doc-audit`, and synced docs/`agents.md` | C:Prompts stand alone with goal, approval boundary, deliverable, preview-URL check | F:skills/doc-writing/**,skills/doc-audit/references/ai-seo-aeo.md,docs/doc-writing.md,website/src/content/docs/**,DEVELOPMENT.md | V:astro check 0 err + 9 pages + 8 .md mirrors | L:Acceptance tests + `public-tool-docs` open
- 2026-12-17T07:12Z D003[A][SKL][R]: D:Removed `check_doc.py` to eliminate Python runtime dependency across skills & CI (pure-Markdown portability); added root `NOTICE` + 1-line `## Attribution` footers in all 8 disclosed refs + README/site credits | C:Zero runtime deps in `skills/`; standalone attribution travels with every sub-skill | F:NOTICE,skills/**,docs/doc-audit.md,README.md,website/src/**,.github/workflows/docs.yml,DEVELOPMENT.md | V:astro check 0 err + build 9 pages + 0 stale check_doc refs + Pages deploy HTTP 200 | L:-
- 2026-12-17T06:47Z D002[A][WEB][F]: D:Added isolated Astro 7 Starlight site (`website/`) with `starlight-llms-txt`, raw `.md` mirrors, Sätteri-safe Mermaid v11.17.2 client renderer, and GitHub Pages workflow; pinned Mermaid v11 after v13.0.0 stretched SVG viewBox to 2232px | C:`website/` isolated from root; clean `.md` & `llms-full.txt` fences | F:website/**,.github/workflows/docs.yml,DEVELOPMENT.md | V:astro check 0 err + build 9 pages + real Chrome SVG viewBox 635x416 & 198x674 + live HTTP 200 @ea49ff3 | L:-
- 2026-12-17T06:40Z D001[X][SKL][F]: D:Shipped 3 portable skills (`doc-writing`, `doc-audit`, `release-notes`) with 4-facet profiling and `check_doc.py` (superseded by D003 removing Python script) | C:Standalone-capable folders, positive steering, literal freeze | F:skills/**,docs/**,research/**,README.md | V:unit tests + frontmatter/links pass @f46e83d | L:Superseded by D003
