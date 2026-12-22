# Lens 3: Human Voice & De-AI Prose Audit

Use this reference to review or rewrite AI-sounding documentation, READMEs, and release notes so they read like clear, direct technical writing. The objective is precision and reader trust—never sacrificing facts or house style.

## 1. Target Voice

Unless the repo's house style says otherwise:

- Open with the direct answer, action, or outcome; put context after it.
- Use active voice, second person (*"you"*), and imperative mood for steps (*"Select **Save**"*).
- Choose plain, concrete words (*"use"*, *"lets you"*, *"runs in under 50 ms"*) over promotional adjectives.
- State claims once at the confidence evidence supports; state conditions directly instead of hedging.
- Vary sentence length naturally: short sentences for actions and facts, medium sentences for relationships and conditions.
- Keep helpful technical structure (numbered steps, parameter tables, admonitions, navigation headings) intact; convert bullet lists back to connected prose only when bullets fragment continuous reasoning.

## 2. AI-Writing Tells Catalogue

Tells are signals, not automatic errors—a single instance rarely matters, and house style always wins. Prioritize tells that obscure facts or waste reader time.

| Tell | Examples / Pattern | Direct Fix |
|---|---|---|
| **Promotional vocabulary** | *seamless, robust, powerful, cutting-edge, state-of-the-art, blazing-fast, effortless, game-changer, comprehensive, holistic, leverage, utilize, delve, empower, unlock, elevate, streamline, harness, tapestry, testament* | Replace with a plain verb (*use, help, let you*), a concrete metric, or delete. |
| **Significance inflation** | *"plays a crucial role in"*, *"is a pivotal step"*, *"serves as a cornerstone"*, *"stands as a testament to"* | State what the component actually does (*"The token authenticates each request."*). |
| **Filler adverbs** | *truly, really, incredibly, simply, easily, just, basically, essentially* (*simply/easily* also alienate stuck readers) | Delete. |
| **Ceremonial intros** | *"In this guide, we will explore..."*, *"Welcome to..."*, *"Let's dive in"*, *"In today's fast-paced world..."* | Open with what the page lets the reader do or understand. |
| **Recap conclusions** | *"In conclusion..."*, *"In summary..."*, *"By following these steps, you have successfully..."* | Delete, or replace with a concrete next step and link. |
| **Negative parallelism** | *"It's not just X, it's Y"*, *"Not only does it X, but it also Y"* | State Y directly. |
| **Rule-of-three padding** | *"fast, reliable, and scalable"*; triplets padded for rhythm where 1–2 items hold substance | Keep only substantive items (2 or 4 items are fine when true). |
| **Hedging stacks** | *"may potentially"*, *"could possibly"*, *"can generally help to"*, *"it's important to note that"* | Commit to the supported claim, or state the exact trigger condition. |
| **Vague attribution** | *"Many developers find..."*, *"Experts recommend..."*, *"It is widely considered..."* | Cite the specific source or drop the claim. |
| **False ranges** | *"from small startups to large enterprises"*, *"from simple scripts to complex pipelines"* | Name who or what is actually supported. |
| **Chatty / AI residue** | *"Great question!"*, *"Happy coding!"*, *"You've got this"*, *"Certainly! Here is..."*, *"I hope this helps"* | Delete. |
| **Uniform rhythm** | Every sentence 15–20 words in identical S-V-O shape; every paragraph exactly three sentences | Combine or split sentences by meaning. |
| **Decoration overuse** | Multiple em dashes per paragraph; bold on every phrase or bullet lead-in; emoji in headings/bullets; thin 2-sentence headings | Use commas/colons/periods; bold UI labels and genuine warnings only; drop decorative emoji; merge thin sections. |
| **Over-bulleted prose** | Continuous explanation or trade-offs chopped into fragment bullets with bold lead-ins repeating the heading | Write connected sentences; keep lists for parallel items, options, and steps. |
| **Numeric & table formatting spam** | Decorative bold on every metric/winning table cell (`**0.156**`, `**12.78×**`, `**100%**`) or inline backticks around plain prose counts (`` `202` blocks ``, `` `1,101,780` rows ``) | Use plain aligned numbers; reserve backticks strictly for commands, flags, file paths, symbols, identifiers, and commit SHAs. |
| **Methodology-first & cold tables** | Opening benchmark/evaluation sections with hardware specs or commit hashes before the headline result, or dropping a table directly under a heading with zero framing | Lead with the plain-English takeaway and causal explanation (*why* it is faster or differs), then place hardware pins and tables below. |
| **Stiff bureaucratic headings** | Noun-stack labels (*"Validated genome-scale datasets"*, *"Documented expected non-bug differences"*) | Use direct plain-English headings (*"Datasets tested"*, *"Where outputs intentionally differ"*). |

### Doc-Adjacent Patterns

- **Release notes / changelogs:** Cut *"We're excited to announce..."* and *"Various bug fixes and improvements"*; state concrete user-visible changes directly (*"You can now..."*).
- **READMEs:** Lead with the one-line description of what the project does before badge walls; replace adjective-only feature lists with concrete capabilities; link to `CONTRIBUTING.md` instead of empty *"Contributions welcome!"* sign-offs.

## 3. Mode Outputs & Mandatory Self-Check

- **Audit mode:** Return ranked findings (facts hidden first, time-wasters second, cosmetic last) with exact quoted passage + location, tell name, 1-sentence reader cost, and fact-preserving rewrite. Group repeated instances of the same tell with a count and 2–3 examples.
- **Fix mode:** Return or apply the clean rewrite without inline commentary, followed by 3–6 bullets summarizing major edits and any vague claims needing a source.

### 8-Point Pre-Return Self-Check

Verify all 8 items before returning any rewrite:

1. Every original fact, number, limit, condition, warning, and exception remains present; zero new claims invented.
2. Code blocks, technical inline code (commands, flags, versions, paths, symbols, commit SHAs), URLs, UI labels, field names, and frontmatter are verbatim unchanged (only accidental backticks on plain prose counts may be stripped).
3. Product and glossary terminology matches the original and repo conventions.
4. House style takes precedence wherever it conflicts with this lens.
5. Helpful steps, reference tables, admonitions, and navigation headings remain intact.
6. Each section opens with the direct answer or action.
7. No new punctuation or phrasing habit replaced the old one.
8. Reading the passage aloud sounds like an experienced technical writer.

## Attribution

Adapted from [`GitbookIO/docs-skills`](https://github.com/GitbookIO/docs-skills) (`humanizer`, MIT) and Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (CC BY-SA 4.0).
