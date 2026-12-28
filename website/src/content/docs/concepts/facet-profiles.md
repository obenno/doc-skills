---
title: 4-Facet software documentation model
description: Classify any software project across four orthogonal facets—Surface, Output and Rigor, Delivery, and Audience—to compose tailored documentation rules.
---

The 4-facet model adapts `doc-writing` and `doc-audit` to heterogeneous software without rigid product buckets. Use this concept guide to understand how orthogonal facets compose for desktop apps, multi-target Rust/WASM CLIs, JavaScript visualization libraries, APIs, and bioinformatics workflows.

## Why orthogonal facets replace product buckets

Fixed product categories (such as "desktop app" or "API tool") break whenever software spans multiple worlds—for example, a Rust bioinformatics CLI that also ships as an npm WASM library for both wet-lab analysts and web developers. Applying faceted classification (from Rosenfeld, Morville, and Arango's *Information Architecture* and DITA conditional profiling) separates independent dimensions so any project composes only the rules it needs.

```mermaid
flowchart LR
    Repo["Inspect target<br/>repository"] --> F1["1. Interaction<br/>Surface"]
    Repo --> F2["2. Output &<br/>Rigor"]
    Repo --> F3["3. Delivery &<br/>Runtime"]
    Repo --> F4["4. Target<br/>Audience"]
    F1 --> Out["Composed doc sections,<br/>examples & checks"]
    F2 --> Out
    F3 --> Out
    F4 --> Out
```

## The four controlled facets

In Step 1 of `doc-writing`, the agent selects all matching values across four independent facets from `skills/doc-writing/references/facet-profiles.md`.

| Facet | Controlled Values (Multi-Select) | Documentation Rules Triggered |
|---|---|---|
| Interaction Surface | `gui`, `cli`, `code-api`, `network-api`, `config-schema`, `workflow-pipeline` | Required sections, self-bootstrapping prebuilt-first installs, bare `PATH` & inline snippets, type-homogeneous references, standalone library examples, mode/flag decision rationale, troubleshooting, DAG/samplesheet specs, and live source-truth verification |
| Output and Rigor | `visual-output`, `data-artifact`, `scientific-method` | Real-component visual galleries (collapsed reproduce snippets, adaptive threshold caveats, `sr-only` debug suppression & reset checks), output field & in-band marker schemas, coordinate/null conventions, benign-scope & release-level disclaimers, separate software vs. dataset notices, algorithmic rationale, committed reproducibility, and citations |
| Delivery and Runtime | `os-installed`, `multi-target`, `container-hpc`, `hosted-service` | Pre-download OS/ABI compatibility & permission blocks, scenario-chooser install tables & entry-point selectors, WASM/Worker/SSR/MIME notes, or Conda/Docker/Singularity/HPC profiles |
| Audience | `end-user`, `developer`, `operator` | Plain domain vs. code-first tone, assumed knowledge boundaries, and upfront multi-audience track routing |

## Multi-audience routing

When a project serves two or more audiences—such as a Rust bioinformatics CLI + npm WASM tool serving both `end-user` analysts and `developer` integrators—`doc-writing` splits tracks early on the Hub or `README`:

- **End-user track:** Leads with one-command installation (Bioconda, Homebrew, or prebuilt binary), a quickstart on a toy sample dataset, and biological or domain interpretation of outputs without exposing bundler or FFI internals.
- **Developer track:** Jumps straight to package entry points, types, output schemas, error codes, Web Worker batching, and teardown lifecycles.
- **Agent prompt track:** Keeps copy-paste AI agent prompts separated by user goal—leading with **Use with an AI agent** before **Developer integration**—so end users get results instead of scaffolded applications.

## Real-world facet compositions

Each project below composes multiple facet values cleanly with zero custom category files:

| Software Project | Composed Facet Profile |
|---|---|
| Desktop GUI application | `surface:[gui]` + `delivery:[os-installed]` + `audience:[end-user]` |
| Rust bioinformatics CLI + npm WASM | `surface:[cli, code-api]` + `rigor:[data-artifact, scientific-method]` + `delivery:[multi-target]` + `audience:[end-user, developer]` |
| Nextflow or Snakemake pipeline | `surface:[cli, config-schema, workflow-pipeline]` + `rigor:[data-artifact, visual-output, scientific-method]` + `delivery:[container-hpc]` + `audience:[end-user, operator]` |
| JS visualization npm package | `surface:[code-api]` + `rigor:[visual-output]` + `delivery:[multi-target]` + `audience:[developer]` |
| Hosted REST API service | `surface:[network-api]` + `delivery:[hosted-service]` + `audience:[developer]` |
| Agent Skills repo (`doc-skills`) | `surface:[config-schema]` + `delivery:[multi-target]` + `audience:[developer]` |
