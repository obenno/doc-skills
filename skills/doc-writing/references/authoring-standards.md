# Documentation Authoring Standards

Use this reference in Step 3 of `doc-writing` to draft clear, accurate, chunk-safe documentation. House style guides and glossaries override defaults here whenever they conflict.

## 1. Voice, Directness & Instruction Order

- **Lead with the answer or outcome:** State what the feature does, what the reader achieves, or the direct answer in the opening 1–2 sentences of the page and each section. Place history and rationale after the answer.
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
- **Tables:** Introduce every table's purpose, use descriptive column headers, make rows understandable without relying on prior prose, and fill empty cells explicitly (`None` or `N/A`) so parsers and readers never misalign columns.
- **Images, videos & diagrams:** Repeat every technical value, UI label, menu path, shortcut, limit, or instruction shown in a visual as literal text or a table. Supply meaningful alt text describing the information conveyed, not just *"screenshot"*.
- **Mermaid diagrams:** Use diagrams when visualizing 3+ interacting components, pipeline DAGs, state transitions, or decision trees. Quote node labels containing parentheses or brackets (`id["Label (Detail)"]`) and keep labels short so rendered SVGs remain legible across narrow doc columns.

## 4. Dual-Audience Hygiene (Humans + Agents)

- Keep user-facing guides free of internal implementation jargon (private helper names, internal ticket IDs, unreleased codenames). Place contributor internals in dedicated architecture or contributing docs.
- Mark unverified values explicitly as `[writer to confirm]` so reviewers catch gaps before publication.

### Copy-Paste Agent Prompts (One Prompt Per User Goal)

Treat **user goal** and **runtime/platform** as separate decisions. Write one self-contained agent prompt per distinct user goal, and route runtime/platform branches *inside* that goal's prompt so the receiving agent selects only the runtime needed for the task:

- **Lead with the goal and deliverable:** Label the expected outcome beside each copy block and open the copied text with a verb stating that exact goal so the prompt stands alone when pasted without page headings. When both audiences apply, present **Use with an AI agent** before **Developer integration**.
- **State permission boundaries and input rules:** Tell the agent which actions require user approval (installing software, scaffolding a project, writing files beyond requested outputs) and instruct it to request missing inputs while keeping unknown metadata unspecified rather than inheriting demo defaults.

| Reader's Goal | First Useful Action | Expected Deliverable |
|---|---|---|
| **Use existing software** | Check local availability and ask for missing inputs (preserving unknown metadata) | Result, explanation of warnings/limits, and only requested output files; ask before installing or scaffolding |
| **Integrate software** | Confirm target project, feature, and runtime | Scoped changes in the target project with success/error verification; ask before creating a standalone app |
| **Deploy or administer** *(when applicable)* | Confirm target environment and authorized changes | Configured service or environment with operational checks |

## Attribution

Draws on the [Google Developer Documentation Style Guide](https://developers.google.com/style), Mark Baker's *Every Page is Page One*, [Write the Docs](https://www.writethedocs.org/) (ARID), and [`GitbookIO/docs-skills`](https://github.com/GitbookIO/docs-skills) (MIT).
