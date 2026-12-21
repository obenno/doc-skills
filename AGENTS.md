# AGENTS.md

Read `DEVELOPMENT.md` (`## STATE` + recent `## LOG`) before making changes.

## Repository Invariants

- **Pure-Markdown skills (`skills/`):** Keep every skill folder 100% pure Markdown with zero Python/Node runtime dependencies and standalone-installable. Keep the 1-line `## Attribution` footer in each reference file and root `NOTICE` in sync.
- **Docs and site sync:** Reflect changes to skill workflows or rules across `skills/`, `docs/`, and `website/src/content/docs/`.
- **Website isolation & build check:** Keep `website/` isolated (`website/package.json`), keep `mermaid` pinned to v11 (v13 stretches SVG viewBox), and run `(cd website && npm run build)` after website edits.

## Branch & Release Policy

Both `skills.sh` (`npx skills update`) and GitHub Pages (`.github/workflows/docs.yml`) track `main` live—pushing to `main` publishes immediately.

- Do all development on `dev` (or feature branches targeting `dev`); keep `main` strictly for verified releases (never commit or push directly to `main`).
- Promote `dev` to `main` only when a release is verified and approved:
  1. Run `(cd website && npm run build)` (0 errors) and confirm `skills/` stays 100% pure Markdown with zero runtime dependencies.
  2. Merge `dev` into `main` (`--no-ff` or squash so each release is one clean tip commit) and tag the release tip `vX.Y.Z` (enables pinned installs via `.../tree/vX.Y.Z`).
  3. Push `main` and the tag (`git push origin main vX.Y.Z`).
  4. Verify the GitHub Pages deploy workflow succeeded for the release commit and confirm the live docs site (and `/llms.txt` / `.md` mirrors) matches the released version.
