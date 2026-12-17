# DEVELOPMENT.md

## META
- Status: `A`=active, `X`=superseded
- Area: `SKL`=skills, `CLI`=check_doc.py, `WEB`=Starlight website, `CI`=GitHub Actions/Pages
- Kind: `F`=feat, `B`=bugfix, `R`=refactor, `D`=docs
- Fields: `D:` decision+why | `C:` invariants/contracts | `F:` files | `V:` validation | `L:` limits/next

## STATE
- Repo: `https://github.com/obenno/doc-skills` | Docs URL: `https://obenno.github.io/doc-skills`
- Branches: `dev` (shared integration), `main` (release + GitHub Pages deploy)
- Skills (`skills/`): `doc-writing` (84L + 4 refs), `doc-audit` (68L + 3 refs + `check_doc.py`), `release-notes` (61L + 1 ref)
- Website (`website/`): Astro 7 + Starlight + `starlight-llms-txt` + client-side Sätteri-safe Mermaid + raw `.md` mirrors (`src/integrations/markdown-mirrors.mjs`)
- Active invariants: isolated `website/package.json`; zero cross-skill broken links; `check_doc.py README.md docs/ website/src/content/docs/ --strict` passes with 0 FAIL; `/llms.txt`, `/llms-full.txt`, `/llms-small.txt`, and `<slug>.md` emitted clean

## LOG
- 2026-12-17T06:47Z D002[A][WEB][F]: D:Added isolated Astro 7 Starlight site (`website/`) with `starlight-llms-txt`, raw `.md` mirrors, Sätteri-safe Mermaid v11.17.2 client renderer, and GitHub Pages workflow; pinned Mermaid v11 after v13.0.0 stretched SVG viewBox to 2232px | C:`website/` isolated from root; clean `.md` & `llms-full.txt` fences; `check_doc.py --strict` in CI | F:website/**,.github/workflows/docs.yml,DEVELOPMENT.md | V:astro check 0 err + build 9 pages + real Chrome SVG viewBox 635x416 & 198x674 + check_doc.py 0 FAIL | L:Verify live GitHub Pages HTTP 200 after workflow completes
- 2026-12-17T06:40Z D001[A][SKL][F]: D:Shipped 3 portable skills (`doc-writing`, `doc-audit`, `release-notes`) with 4-facet profiling (Surface/Rigor/Delivery/Audience) and `check_doc.py` static linter | C:Standalone-capable folders, positive steering, literal freeze, inline-code/fence immunity in linter | F:skills/**,docs/**,research/**,README.md | V:check_doc.py --strict 0 FAIL + unit tests pass @f46e83d | L:Add Starlight site + GitHub Pages deploy
