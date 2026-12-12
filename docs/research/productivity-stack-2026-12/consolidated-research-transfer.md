---
title: "Consolidated research transfer: Charter, Open-Packs and Doc Kitty"
description: "The dispatching session's consolidated research transfer of 2026-12-12 on Charter, Open-Packs and Doc Kitty, for the Architect's delegate. Kept as written."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, productivity-stack, charter, open-packs, doc-kitty, historical-record]
related:
  - research
  - research/productivity-stack-2026-12
  - research/productivity-stack-2026-12/supplementary-commission
  - context/architect-direction-2026-12-12-sense-making-and-charter-boundary
---

# Consolidated research transfer: Charter, Open-Packs and Doc Kitty

> [!WARNING]
> **Historical research record, kept as written. Not current direction,
> not guidance and not a decision.** The consolidated research transfer
> assembled by the dispatching session on 12 December 2026, at the
> Architect's request in part 3 of the [direction of 12 December
> 2026](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md),
> for transfer to [the Architect's delegate]. Its own labels say what each
> statement is; only text quoted from the Architect and labelled as such
> is a decision, and that direction is recorded in the source record.
> Recommendations, routes, undertakings and readings in it are advice.
> Statements about repositories are evidence at the revisions named.
> Copied from the dispatching session's working branch (wayfinder
> `claude/confident-sagan-5q30br` at `632ecb1`,
> `dispatch/2026-12-12-consolidated-research-transfer-[designation].md`).
> Designations of agents, sessions and roles are replaced by neutral
> phrases in square brackets, and model names and session identifiers are
> withheld the same way, as for earlier records ([pull request
> #8](https://github.com/spec-kitty/wayfinder/pull/8#issuecomment-7492597079)).
> Where an attribution carries authority, the role is kept: the
> Architect's attributions "via" the adviser read "Architect, via [the
> Architect's delegate]". The replacements: the adviser's designation, 49
> times, as [the Architect's delegate]; the dispatching session's
> designation as [the dispatching session]; the design specialist's name
> as [the design session]; model names as [a model]; session identifiers
> as [a session identifier]; one reviewer agent's name as [a reviewer
> agent]. File names and local paths in cited paths are treated the same
> way: the designation becomes [designation] and the user's name in a
> home path becomes [user]. Role labels such as TRIAGE::Charter, DISPATCHER and [A]/[D]/[S]
> are kept. The appendices repeat the commission, the direction of 12
> December 2026 and the two debriefs, which are also kept on their own pages. The text
> is otherwise unchanged.

**For:** [the Architect's delegate], via the Architect
**From:** the dispatcher of the Wayfinder productivity stack (session "[the dispatching session]")
**Date:** 2026-12-12 (status updated about 11:15 UTC)
**Status:** research record. Nothing in this report is a decision unless it is quoted as the Architect's own words and labelled as such.

## How to read this report

This report is self-contained. Every finding, comparison and decision option is reproduced here, not referenced. Links to repositories are given only as provenance; you do not need to open them.

Statements are labelled by their kind wherever the authors could:

| Label | Meaning |
|---|---|
| **[documented]** | Stated in a repository document at the recorded revision |
| **[inspected]** | Read in source code or data at the recorded revision |
| **[verified]** | Reproduced by running something |
| **[interpreted]** | The author's reading of the evidence; a hypothesis or recommendation, not a fact |
| **[A] / [D] / [S]** | In the chronology: the Architect, the dispatcher, a specialist |

Only text quoted from the Architect is a decision. Specialists' recommendations, the dispatcher's recommendations and [the Architect's delegate]'s earlier recommendations are not decisions.

**Layout.**

| Part | Content | Author |
|---|---|---|
| A | Executive synthesis | Dispatcher |
| B | Source and investigation register | Dispatcher |
| C, D, G (Charter) | Charter intent and lineage; current implementation; what the representation preserves; engineering and assurance | Charter triage specialist |
| E + CA | Open-Packs intellectual and structural integrity; contextual applicability | Open-Packs review specialist |
| F | Architectural alternatives and decision support, including the page-5 collaboration contracts in full | [the design session] (architecture specialist) |
| G (Doc Kitty) | Doc Kitty state, backlog and alignment | Doc Kitty triage specialist |
| H | Outstanding questions and proposed investigations | Dispatcher, collecting the specialists' lists |
| I | Chronology of interactions, decisions and authorisations | Dispatcher |
| J | Runner assignments and status | Dispatcher |
| Appendices | The commission, batch 2 and the two earlier debriefs, verbatim | — |

The specialist sections were written independently. They overlap in places and occasionally count differently; where they disagree, the disagreement is stated in Part H rather than silently reconciled.

---

## A. Executive synthesis

### A.1 Direction established today (the Architect's words)

- **Deterministic boundary.** "Charter shall remain a purely deterministic service. It shall not contain an AI or reasoning component responsible for interpreting environmental forces, determining practical suitability or exercising judgement."
- **Deployment (settles D-J).** "Independent Charter deployment is endorsed. The deployer should determine the service lifecycle. Core-managed startup may remain a supported deployment arrangement, but must not be an architectural prerequisite."
- **Core is a prospective consumer, not the specification** (supplementary commission §2.2): "Do not assess Charter's architectural suitability by measuring its compatibility with existing Core CLI behaviour".
- **Doc Kitty** "is a general-purpose documentation toolkit". The Wayfinder doc-site needs are part of the 0.8.0 release set, "so release waits for them".
- **The 4.0/5.0 release separation** stays the planning assumption. "No change to the 4.0/5.0 release planning is authorised."
- **Representative scenario:** the COBOL-to-Java migration book. Do not assume the tool that consumes an artefact owns or publishes it.
- **Vocabulary:** use "environmental forces", not bare "context", and keep apart environment, environmental forces (enabling and resisting), applicability, suitability, values and preferences, normative force and enforcement. Suitability is not obligation; unfavourable circumstances are not prohibition; recommendations do not confer authority.

### A.2 Principal findings

**Charter (Part C, D, G).**
1. [inspected] Charter's resolution core is already pure and deterministic: static resolution over an activation document and a pack session, with no reasoning component. The deterministic boundary therefore constrains future additions more than it requires present change.
2. [inspected] It is not yet independently usable: there is no library or CLI entry point, the input is the document after the cascade, and the fingerprint is not content-addressed. Core-derived residue remains (worktree identity on the wire, `.kittify` config in the fingerprint, the core-started daemon of ADR-0011, the divergence register). Charter #127 removes part of it.
3. [inspected] Of the aspects the Sense-making model names, Charter's representation has places for most of them (edge `when`/`reason`, tension, failure modes, examples, intent/purpose/principles), but they are mostly prose and are not served at resolution. The only structured applicability filter is language/framework. `impacts` is designed but not built; creeds exist in 0 of 729 artefacts.
4. [inspected] The effective envelope carries `required`, `locked`, `policy` and `level`; `enforcement` appears only in Directive bodies. `suggests` cascades into `selected`; an unmet `requires` is silent.
5. [verified] Of 46 user-journey scenarios, 29 are `@WIP`, including several whose behaviour is built. Delivery is stalled at gates O1 and O4; the O2 (rc.4) fallback date of 12-08 has passed.

**Open-Packs (Part E, CA).**
1. [documented/inspected] "Lenient adherence" began upstream as a requester-set, per-task strictness dial (0–4) and became an author-set enum at core `623057f97`. The requester's control was lost; the author's statement replaced it.
2. [inspected] `required` was inflated at adoption (about 89%, now about 75%: 47 of 63 by this count; [the design session] counts 50 — unreconciled). U-1, now authorised, clarifies this without mechanically downgrading.
3. [inspected] Anti-pattern remedies survive only in edge `reason` text; 131 anti-patterns carry no remedy field.
4. [inspected] Structural load: two relation representations, four integrity layers, lock-step version pin (`==3.10.0`), ten breaking restructurings between 11-05 and 11-11, and format features that serve only core's workflow.
5. [inspected] Intellectual loss at adoption: Penguin import deterrents dropped; DIRECTIVE_007 (Trade-off Assessment) vanished in core `db451b8fe`. Whether retirements were deliberate is open.

**Architecture (Part F).** [the design session] prepared the R1–R8 responsibilities, K-1–K-7 collaborations, W-1–W-7 exchanges, WG-1–WG-10 guarantees, six adoption alternatives (recommending AA-1 + AA-2 now, then AA-6, excluding AA-3) and thirteen decisions D-A to D-M. Seven places in its own earlier pages conflict with today's direction (F.2.4); the most material is that collaboration K-2, and Wayfinder exchanges X-37/X-38/X-42 on `main`, have Charter judging suitability, which the deterministic boundary now excludes.

**Doc Kitty (Part G, Doc Kitty).** Usable today as a general-purpose toolkit; the backlog is inflated; four Wayfinder needs are now tracked as #464–#467 for 0.8.0, with implementations in progress and an independent-of-author review (same model family; see J) under way.

### A.3 Decisions still open

D-A, D-C, D-M (now split into meaning, authorship-and-publication, and portability), the initial integration responsibility and transitional activation arrangement, and the first non-software consumer. Part F.1 gives the status of all thirteen, and F.6 the options and evidence for each.

### A.4 Immediate engineering opportunities (authorised today, in progress)

U-1 (honest Open-Packs content, clarification only); Charter #701; Charter #127 subject to a compatibility assessment that returns to the Architect before any contract change; reproducing the pack-identifier collision; correcting demonstrably outdated Charter documentation; assessing and qualifying the 29 `@WIP` scenarios ("Changing documentation status alone does not constitute qualification"); Doc Kitty 0.8.0.

---

## B. Source and investigation register

### B.1 Baselines

| Repository | Revision assessed |
|---|---|
| spec-kitty/wayfinder | `5722e8f` (`main`, includes Operation First Assembly) |
| spec-kitty/spec-kitty-charter | `914d0e6`; service jar `v0.1.0-rc.3` run |
| spec-kitty/spec-kitty-open-packs | `f3349a7` |
| spec-kitty/doc-kitty | `1acc49f` |
| sddevelopment-be/penguin-pragmatic-patterns | `fbffe04` (PPP source, read for Open-Packs §CA.3) |
| spec-kitty/spec-kitty (core) | `c38b45f` (read for CLAUDE.md boundary evidence only; core source not assessed) |

### B.2 Investigations and their records

| Investigation | Session | Branch @ commit | Records |
|---|---|---|---|
| [the design session]: Charter + Open-Packs architecture ([a model], medium effort) | [the design session] | wayfinder `claude/wayfarer-charter-openpacks` @ `ed70d79` | Pages 1–9 (@`e16f726`); transfer section F (`docs/research/wayfarer-charter-open-packs/10-transfer-section-F.md`) |
| Charter service triage (two passes) | TRIAGE::Charter | charter `claude/charter-service-triage` @ `a20d425` | `charter-service-triage-2026-12-12.md`, `-extended-` (@`a23553d`), transfer section C/D/G |
| Open-Packs content review (two passes) | REVIEW::Open-Packs | open-packs `claude/open-packs-content-review` @ `691e1fb` | review (@`39827ef`), transfer section E/CA |
| Doc Kitty triage | TRIAGE::Doc Kitty | doc-kitty `claude/doc-kitty-triage` @ `74ef579` | triage (@`0656d2c`/`b196c2f`), transfer section |
| Operator records | DISPATCHER | wayfinder `claude/confident-sagan-5q30br` @ `bfcd55e` | `dispatch/`: commission, batch 2 with both images, the two earlier debriefs |

### B.3 Independence of the work

All specialist sessions are Claude sessions briefed by the dispatcher; they share model family and briefing source, so cross-checks between them are not independent review. [the Architect's delegate]'s review is the first review outside this stack.

---

# Part C, D and G (Charter) — by the Charter triage specialist

<!-- cspell:ignore wayfinder [the design session] OCDD AMMERSE [the Architect's delegate] favourable unfavourable Favourable -->

## Charter transfer section, 2026-12-12

### About this section

**What it is.** It is the Charter part of the consolidated research transfer that the Architect asked for on
2026-12-12 (operator instructions, batch 2, Part 3, §4: sections C, D and the Charter part of G). It also gives
Charter's answer to Part 1's question about the representation of circumstances and forces. It is written for
[the Architect's delegate], who cannot read this branch, the dispatcher's session or the Charter specialist's conversation, so it
carries the substance rather than pointers. It is drawn from findings already made; the Part 1 question needed
no new research.

**Author.** The Charter service triage specialist session, commissioned by the dispatcher
(`[the dispatching session]`) on the Architect's authority.

**Revisions.**

| Source | Revision |
| --- | --- |
| spec-kitty-charter | `main` at `914d0e6` (2026-12-11) |
| Wayfinder | `main` at `5722e8f`; dispatch branch `claude/confident-sagan-5q30br` at `a312dd0` (supplementary commission) and `bfcd55e` (batch 2) |
| Core (spec-kitty) | `main` at `c38b45f` (2026-12-12), read only |
| Released service | `service-v0.1.0-rc.3` (2026-11-20) |

**Evidence labels.**

| Label | Meaning |
| --- | --- |
| **[documented]** | Stated in an accepted record, contract or doc of the repository. Not checked against code |
| **[inspected]** | Read in source code or the contract at `914d0e6` |
| **[verified]** | Executed and observed: by this session, or by an earlier recorded run that is named |
| **[interpreted]** | This session's reading or recommendation; not a decision |

**Terminology.** Batch 2, Part 1, asks for "environmental forces" rather than the unqualified "context" in
emerging design. This section *describes the current implementation*, so it keeps the existing technical
identifiers (`ActionContext`, "action context", `when`). Where it interprets, it uses the new terms.

**Standing rulings that frame this section** (batch 2, Parts 2 and 3, quoted):

- "Charter shall remain a purely deterministic service. It shall not contain an AI or reasoning component
  responsible for interpreting environmental forces, determining practical suitability or exercising judgement."
- "Independent Charter deployment is endorsed. The deployer should determine the service lifecycle. Core-managed
  startup may remain a supported deployment arrangement, but must not be an architectural prerequisite."
- "Applicability and suitability are distinct concepts. Suitability does not imply obligation."

**Determinism, checked.** Charter's build pulls in no AI or LLM client library, and no main source file references
one [inspected: build files and `src/main` searched for `openai`, `anthropic` and `langchain`]. The functions that
could look like judgement are deterministic rules [documented]:

- profile selection follows an ordered rule (ADR-0032 d3, ADR-0078 d2);
- the model recommendation is an advisory deterministic ranking over a routing catalog (ADR-0080 d2 and d4);
- the values arithmetic is designed (ADR-0014 d3) but not built.

---

### C. Charter's original intent and design lineage

#### C.1 The founding problem was extraction from core

Charter's own founding pages state an extraction problem, not an independent capability [documented].

**`docs/context/problem.md`.** Its four headings are "The charter is tangled into the CLI", "Every read starts from
nothing", "Governance fails quietly" and "Why Java, and why a contract". Key passages:

- "In the core CLI repository, the charter lives at `src/charter/` … about 130 files in `specify_cli`, `runtime` and
  `glossary` import charter internals directly."
- "As long as that holds: the charter cannot be released or versioned on its own; open-core consumers cannot depend
  on governance without depending on the whole CLI; no other implementation can replace the Python one."
- "The charter-resolution program in core found that authored org and project governance loads, validates and
  reports healthy, then reaches no agent … The rewrite therefore has to be **contract-first** and
  **conformance-gated**: one published contract, one conformance corpus, two implementations that must give the
  same answer until the old one retires."
- "The core ingests [the contract] and generates the DTOs its runtime (the CLI and the `next` state machine) uses."

**`docs/context/product.md`.**

- Purpose: "At every step the agent doing the work needs to know which rules apply … The **charter** answers that
  question … The charter exists so that there is one answer, derived from one source, and a failure to produce it
  is reported."
- Users: "The Spec Kitty runtime (the CLI commands and the `next` state machine) asks the charter for action-scoped
  context"; agent harnesses through a planned MCP adapter; pack authors.
- What it is not: "Not an event producer"; "Not the pack content"; "Not hosted. The service is local and scoped to
  one worktree."

[interpreted] The **purpose** statement is independent of core and still holds: one answer, from one source, and a
reported failure. The **framing** around it (consumers, deployment, conformance) is core's.

#### C.2 The acceptance material

| Material | What it holds | Lineage and state |
| --- | --- | --- |
| `tests/scenarios/charter/PROMISES.md` | Nine promises from **core's** charter-offering acceptance suite, each with what accounts for it now | Inherited from core [documented]. Last updated 2026-11-15; still reads the activation reads as a "501 pin" and the active charter as local (ADR-0033), both outdated [inspected] |
| User journeys 01 to 12 (`docs/context/user-journeys/`), each with a scenario file under `contracts/charter/scenarios/journeys/` | One persona, one goal, steps, needed operations, and how core does it today | Charter's own acceptance criteria. **29 of 46 journey scenarios are `@WIP`** (not executed) [inspected] |
| Operation-level contract scenarios (`contracts/charter/scenarios/`, 94 `.feature` files) | 98 `@contract` tags (executed by `CharterContractSuite` in `verifyAll`), 46 `@WIP` tags | Charter's own; executed [documented] |

The nine promises are:

- **Governance in force is what I chose:**
  - `PR-CHARTER-GOVERNANCE-001`: a skill is in force only when the charter requires or selects it;
  - `-002`: an organization's required rule is in force on top of the project's choices.
- **The system refuses unsound governance with a clear reason:**
  - `PR-CHARTER-REFUSAL-001`: an `enhances` merge that would drop part of a profile is refused (**wired**);
  - `-002`: a reference to a missing name is refused and named (**mapped**; a bare reference no pack holds is
    accepted as external, ADR-0026);
  - `-003`: a broken charter fails closed.
- **I can share governance safely:**
  - `PR-CHARTER-SHARING-001`: an unsound team profile is not reported healthy (**wired**);
  - `-002`: the project's governance wins over the team pack (**mapped in part**);
  - `-003`: reserved skill names are refused (**retired**: the schema it hung on is gone);
  - `-004`: an asset that escapes its pack is refused (**wired**).

The twelve journeys:

1. Getting started (individual developer);
2. Adopt a pack;
3. Plain-language request (non-engineer);
4. Org house rules (governance lead);
5. Remove Python;
6. Publish a pack (pack author);
7. Add a mission type;
8. Resolve a step (contract consumer);
9. Upgrade packs;
10. Host centrally;
11. Human reviews;
12. A mission walk under one activation.

Several `@WIP` journey scenarios describe surfaces that are now built [inspected]:

- "Deactivating a required directive is refused" (built: DIV-204, `409`);
- "A specialist profile is chosen for the role it performs" (built: ADR-0078);
- journey 12's "Every step comes with the context and prompt to act on", whose comment says the tag is dropped when
  #572 closes. #572 is closed, and PR #567 merged on 2026-11-15.

The Architect has since authorized "Assessment and qualification of the 29 outstanding user-journey scenarios",
with the condition that "Changing documentation status alone does not constitute qualification" (batch 2, Part 3,
§1).

#### C.3 Decision records that matter, one line each

All are accepted unless marked, and all are [documented].

| Record | Date | Decision in one line | Lineage |
| --- | --- | --- | --- |
| ADR-0001 | 2026-10-13 | Charter is a Java service built against an OpenAPI contract | Follows core ADR 2026-10-03-1 (a per-worktree Java read service) |
| ADR-0002 | 2026-10 | This repository is the source of record for the charter contract | Charter-owned |
| ADR-0004 | 2026-10-14 | The public API returns DTOs generated from the OpenAPI contract, on every surface, the in-process Python package included | Written for core's seam |
| ADR-0008 | 2026-10-18 | "Rewrite and replace": the Java service is written fresh; "The Python charter stays in core, behind `charter.offering.api`, and is replaced one stage at a time" | Strangler |
| ADR-0010 | 2026-10-27 | Cutover scope and seam boundary: nothing Python moves here; core keeps it behind the seam until its reads retire | Strangler |
| ADR-0011 | 2026-10-27 | Seam runtime: "Fail closed, always"; one daemon per worktree, started by core; freshness from fingerprints | Core lifecycle |
| ADR-0012, ADR-0063 | 2026-10, 2026-11 | Pack mutability: three levels (open, extendable, locked) in a pack-root policy file; "Tighten, never loosen" | Charter-owned |
| ADR-0014 | 2026-10-27 | Foundational values and creed rulings (see C.6); the rulings were first made in core on 2026-07-26 | Core 3.x origin |
| ADR-0016 | 2026-10-27 | A conformance corpus harness over the core CLI: a case is a pack set, a project configuration, a charter state and a load history | Conformance against core |
| ADR-0018 | 2026-10 | Action-context read and seam access; D8 and D9 make freshness cover the project's `config.yaml` and `charter.yaml` | Core files |
| ADR-0020 | 2026-10-27 | Offering and activations as separate resources; activation against an identifier, stored by the service (the ruling of 2026-10-20 below) | Turn to independence |
| ADR-0021 | 2026-10-27 | Contract-first seam: the published contract is the seam; a generated client and a routing proxy in core | Strangler |
| ADR-0022 | 2026-10 | Contract versions start at 0.x; a 0.x minor may break, with a `### Breaking` entry | Charter-owned |
| ADR-0028 | 2026-10-26 | `impacts` is an artifact's per-value list; `tension` is a relationship between two rules | Values |
| ADR-0032, ADR-0078 | 2026-10, 2026-11-14 | Steps name roles, never profiles; a deterministic profile selection order; `performer: agent \| human` | Charter-owned |
| ADR-0033 | 2026-10-26 | "The local `activation.yaml` is the source of truth", a write-through cache; upgrades opt-in (d7). **Superseded in part** by ADR-0084 and ADR-0085 | Core persistence |
| ADR-0048 | 2026-11 | Pack composition: versions at the pack level, `depends_on`, fail-closed resolution, diamonds allowed, specialist packs only add | Charter-owned |
| ADR-0054 | 2026-11-02 | Guards are enforced checks implemented by executable assets | Enforcement, Charter-designed |
| ADR-0064 | 2026-11-05 | "An edge is authored only in a pack's graph documents" | Charter-owned |
| ADR-0065, ADR-0081 | 2026-11 | Registration replaces the whole pack; uninstall; a version order (a replacement moves forward) | Charter-owned |
| ADR-0070 | 2026-11-11 | Charter tests its own example packs, not open-packs content; open-packs proves its content against a pinned Charter release | Independence from content |
| ADR-0080 | 2026-11 | The routing catalog is an artifact kind; the model recommendation is advisory only | Charter-owned |
| ADR-0082 | 2026-11 | The domain owns every graph walk; ports transform and interface (migration in progress) | Charter-owned |
| ADR-0084 | 2026-12-05 | "The service's stored activation document is the authoritative active charter"; a local copy is optional and never competes; two responsibilities stay unallocated (Wayfinder D-13) | Supersedes ADR-0033 in part |
| ADR-0085 | 2026-12-05 | Governance is live: a pack update applies at once, unless the active charter pins a version; "the service as built does not yet honor" the pin | Supersedes ADR-0033 d7 in part |

#### C.4 The operator rulings that turned Charter independent

**2026-10-20**, quoted in ADR-0020, Context [documented]:

> We will never read a project's config directly. This service is intended to be stand-alone, and hosted-first. Any
> activation of charter elements must therefore happen against an identifier, and stored on the service's
> repository.
>
> Core owns the interview, and the config is written there. It either registers the existing activation config in
> the web service, or it uses the web service to create an empty one, which it then configures through API calls.
> When in the second mode, core finalizes by fetching the full activation config file, so it can store it locally.

**2026-10-28** (epic #186), as recorded in the repository's charter, "Designing during the rewrite"
[documented]. No verbatim operator text is in the repository; the records paraphrase it:

- "While the charter service is rewritten, work is designed against this repository's own model, contract and
  packs, as if core did not exist (operator, 2026-10-28; epic #186)."
- "No compatibility with core's current formats or behavior, and no 'core first' ordering."
- "Until the service is incorporated into core, core is not a consumer of the service or its contract, so both are
  judged against the charter's own model, contract and packs, not core's current behavior (operator ruling, epic
  #186, 2026-10-28)."

**Later rulings in the same line** [documented]:

- **2026-11-10:** "The charter's model is the canonical data model … A change defines the rationalized shape and
  replaces the old one outright: no deprecation window, no reading of the old shape beside the new one."
- **2026-12-01:** "Legacy rc9 compatibility is not a concern for charter or spec-kitty-open-packs; core adjusts to
  them."

**Interpretation** [interpreted]. Charter began as a strangler of core's Python charter. It became independent
through these rulings, made between 6 and 12 days after ADR-0001. The rulings changed the model, which has no
legacy readers. They did not clean up every edge: see D.10 and D.11.

```mermaid
timeline
    title Charter lineage (dates from the records)
    2026-07-26 : Values and creed rulings, in core (3.x)
    2026-10-13 : ADR-0001 Java service + OpenAPI (core's per-worktree read service direction)
    2026-10-18 : ADR-0008 rewrite and replace (strangler of core's Python charter)
    2026-10-19/27 : ADR-0010, 0011, 0016, 0018, 0021 seam, daemon per worktree, conformance against core
    2026-10-20 : Ruling - never read project config; stand-alone, hosted-first; activation by identifier
    2026-10-26 : ADR-0028 tension and impacts; ADR-0033 local activation.yaml is the source of truth
    2026-10-28 : Ruling - design as if core did not exist (epic 186)
    2026-11-10 : Ruling - Charter's model is canonical; no legacy shapes
    2026-11-20 : Releases service-v0.1.0-rc.3, contract-charter-v0.2.0-rc.3
    2026-12-01 : First Light; Architect's direction (live governance; service authoritative)
    2026-12-05 : ADR-0084 and ADR-0085 accepted
    2026-12-12 : Architect - deterministic service; independent deployment endorsed
```

#### C.5 The delivery plan of 2026-12-01: slices M1 to M6 and gates O1 to O7

Source: `docs/plans/charter-delivery-2026-12-01.md`, a draft plan last updated 2026-12-11 [documented].

The plan serves five goals:

- (a) compatible Charter and Open-Packs distributions;
- (b) a stable, independently usable Charter service release candidate;
- (c) guidance that people and agents can consume easily;
- (d) practical use of Charter in a meaningful undertaking;
- (e) a first automated integration.

| Slice | Capability | Done when (abridged) | State at `914d0e6` |
| --- | --- | --- | --- |
| **M1** Personal start on a paired distribution | A person starts their own service from a known pair of builds; tools find it without being told a port. A `~/.charter` interface (`pid`, `port`, `jar`), a baseline sha256 check | The interface is documented; every acceptance item of the S1 plan's section 4 is run, macOS included (O4); a reader reaches `/info` 200 and an activation over `built-in` | Not started: no branch, no issue [inspected] |
| **M2** Guidance reads for agents and people | One read-only script with five reads (governance in force; context for a task; an artifact with its text; a role's profile; why an artifact applies), a change signal, and a readable mode | JSON validates against documented output schemas; the readable mode is shown | Not started [inspected] |
| **M3** Paired release candidate | A released service with `pack-doctor`, paired with a released open-packs that is proven against it. Run as a release Op | The three rc.4 tags are published; open-packs' `charter.lock.yaml` names rc.4; an open-packs tag validates at 0 violations; O6 is ruled | Gated on open-packs #343 or O2 |
| **M4** A composed charter for the undertaking | One small undertaking pack over `foundation`, `architecture` and `writing`; registered; one activation | The pack validates at 0 violations; three reads answer; a repeatable appendix | Waits on the Architect's content (A2) |
| **M5** Usage review | A disposition for every candidate the usage found | Recorded as a plan page | Two weeks after M2 |
| **M6** First automated integration | One consumer gets guidance automatically; it adapts to the read API and does not reproduce resolution; failures are passed on, not hidden | Runs against a named build by sha256; no duplicated resolution logic; no authoritative activation copy | Waits on the experiment's evidence and A1 (D-14) |

| Gate | Decision | Plan's recommendation | State |
| --- | --- | --- | --- |
| O1 | Approve the I1 and I2 plans (S1 sections 4 and 5) as M1 and M2 | Approve | Not recorded as ruled |
| O2 | Keep the rc.4 gate (open-packs #343 green against `main`) or replace it with a `pack-doctor` run at the release head | Keep it if green by 2026-12-08, else replace | Not recorded as ruled; the date has passed |
| O3 | File a tracking epic for the slices | File it in "Infra & Enablers" | Not recorded |
| O4 | How M1's macOS acceptance item is run | A named person on macOS runs it, or the operator waives it | Not recorded |
| O5 | The open-packs release that pairs with rc.4 | Open-packs' governance decides | Not recorded |
| O6 | Per-person standalone operation as a supported local mode, amending ADR-0011 | Write the amending ADR beside M1 | **Overtaken:** the Architect endorsed independent deployment on 2026-12-12, with the deployer choosing the lifecycle. The ADR amendment itself is not written |
| O7 | Rule on PR #693 (ADR-0084 and ADR-0085) | — | **Ruled 2026-12-05:** both accepted |
| A1 | Which consumer integrates first (Wayfinder D-14) | — | Open; batch 2 keeps "Selection of the initial integration responsibility" open |
| A2 | The undertaking pack's content and home | A personal pack until a second undertaking reuses it | Open |

#### C.6 Existing designs for values, creeds and value-informed selection

**Designed** [documented]. ADR-0014 (2026-10-27; the rulings were first made in core on 2026-07-26) and ADR-0028
(2026-10-26), with epic #16 and issues #17 to #23:

- **A value set**, AMMERSE by default, held in a repository.
- **Value-bearing kinds** (ADR-0014 D-1): `agent_profile` and `paradigm` carry a bias, as does the charter creed.
  `toolguide` carries none ("it is consulted, not adopted").
- **`impacts`**: an artifact's per-value list, each entry naming a value, a strength and a **required rationale**
  (ADR-0028 d1, ADR-0014 D-5).
- **`tension`**: a relationship between two rules, which may coexist with one structural relation on the pair, and
  `reconciles_tension` targets a pair joined by `tension` (ADR-0028 d2 to d4).
- **A weighted creed** on each charter. The interview is "a plain budget form": N values, 100 points, a rationale
  per value, and the provenance of each weight (`operator`, `model-suggested-operator-confirmed` or `default`)
  (ADR-0014 D-4).
- **Arithmetic is research-grade.** A perturbation-stability probe (#21) and a ranking (#23) run on the corpus
  only; production reads the creed as prose (ADR-0014 D-3).
- **Creed data reaches the API after the cutover**, as an additional contract set (ADR-0014 decision 7).

**Built** [verified by First Light A3, 2026-12-07, on `80f820fa`; inspected here]:

- **Tension is built and works.** On real open-packs content, 6 tension edges came into force, and two reconciling
  artifacts reconciled 4 of them.
- **Values, creed and `impacts` are not built.** The artifact schemas are closed, so a directive carrying `impacts`
  is refused, and 0 of 729 artifacts carry value data.

**First Light's reading** [interpreted, A3]:

- By design, values explain trade-offs and never select guidance.
- The numeric layer (matrix, ranking) goes beyond any demonstrated need.
- Tension is the wrong tool for "one rule instead of another": the faithful options are a decline with a reason, a
  variant chosen by applicability, or a local override.
- The recommendation AR-4: creed and value elicitation as a separate, optional layer outside charter composition.

**Organizational principles.** No separate design was found beyond:

- `paradigm.principles` and `styleguide.principles`, which are named principles (ADR-0067);
- pack levels (built-in, org, project);
- required presets and locks.

[interpreted] Under the 2026-12-12 boundary, the designed arithmetic (weights, a ranking) is a "deterministic
calculation" Charter may provide. Eliciting and weighing values is the actors' judgement.

---

### D. The current Charter implementation

Code paths are relative to `service/<module>/src/main/java/ai/speckitty/charter/`. The main code is about 132,000
lines, of which `packs` is about 83,000 (63%) [inspected: line counts].

```mermaid
flowchart LR
  subgraph Contract["contracts/charter (OpenAPI 3.1, 71 paths, 79 operations)"]
  end
  subgraph Service["Java 25 / Spring Boot 4 service (hexagonal slices, ArchUnit-gated)"]
    WT[web-transport: problems, refusals, body guard]
    PK[packs: registration, store, composition, closure, in-force resolution]
    AC[activations: register, effective reads, action context, tensions]
    PR[profiles + profiles-edge: selection, effective profile]
    MI[missions + missions-edge: mission types, steps, prompts]
    RO[routing + routing-edge: catalog, model recommendation]
    AE[artifacts-edge: assets, skills, references]
    KE[kernel: artifact kinds, URNs, refusal codes, fingerprints]
    PV[pack-validation: kernel rule vocabulary]
  end
  PD[pack-doctor CLI]
  FS[(config root: packs/, activations/)]
  Contract --> WT
  WT --> PK & AC & PR & MI & RO & AE
  AC --> PK
  PK --> PV
  PD --> PV
  PK --> FS
  AC --> FS
```

#### D.1 Offering registration and catalogue construction

- **Pack sources** [documented: README, ADR-0065, ADR-0073]:
  - an uploaded archive;
  - a filesystem source;
  - a git source, which runs the host `git` binary (2.50.1 or later), without JGit or a work tree.

  Registration is off by default (`charter.registration.enabled`), and so is each source.
- **A registration replaces the whole pack** (ADR-0065). It has a dry run, a version order in which a replacement
  must move forward, and removal (ADR-0081) [documented].
- **Real packs register as they are** (ADR-0073). Pack content is never rewritten by the service [documented].
- **Flow** [inspected]. Asynchronous jobs live in `packs/application/RegistrationJobs.java` (1,208 lines). The
  commit, in `packs/infra/storage/PackCommitStore.java`, copies the live pack directory, writes into the copy and
  swaps it in. A per-JVM write lock (`PackWriteLocks`) serializes writers inside one process only [documented:
  `service-lifecycle.md`, "One writer per pack"]. The filesystem store is
  `packs/infra/storage/FilesystemPackStore.java` (1,739 lines).
- **The catalogue** is `GET /offering`, with every configured pack, and `GET /offering/kinds` [verified: rc.3 run;
  on an empty configuration root, `packs` is `[]`].
- **Validation at registration** runs the closure and schema rules, refusing with `422` and stable codes
  [documented]. The same rules run offline in `pack-doctor` (ADR-0075) [verified by First Light: 0 violations over
  19 open-packs packs at `1c8959f2`, 2026-12-01].

#### D.2 Pack composition and dependencies

All of the following is [documented] in ADR-0048:

- Versions live at the pack level. A pack declares what it builds on (`depends_on`). Artifact links stay
  unversioned, and their consistency is checked by a closure check.
- Resolution fails closed on a dependency cycle, an unknown pack or a version that does not match.
- Packs may form diamonds.
- "Specialist packs only add."
- `built-in` is a distribution pack. The three levels are `built-in`, `org` and `project`.
- `parent_pack` is lineage only.

**Layering** [inspected: `packs/domain/LayerMerge.java`, `PackCompositionResolver.java` (1,359 lines)]. When two
packs define one artifact at different levels, the merge keeps the higher level's copy (the "winner"). The
`required` floor is derived from the must-have items of every governing preset in the closure, at read time
(DIV-205). Locks follow the mutability levels, under "Tighten, never loosen" (ADR-0012 d3).

**An activation that names no packs** closes over every configured pack [documented: open question 36].

**Defect** [verified by First Light A2, OBS 07; not reproduced here]. Two unrelated org packs with colliding ids
both registered. After that, their reads answered `500` with an empty body and no code. The Architect has
authorized its reproduction.

#### D.3 The Charter Reference Graph: representation and relationship semantics

**Representation** [documented: ADR-0064, ADR-0027]. Edges are authored only in a pack's graph documents: the root
`*.graph.yaml` shards, `registered.graph.yaml` and `drg/fragment.yaml`. No artifact field authors an edge. A pair
has one structural edge, apart from `tension`, which may coexist with one (ADR-0028 d3).

An edge may carry `when` and `reason` words (`GovernanceEdgeWords`) [inspected].

**Semantics by operation** [verified by First Light A2 on `80f820fa`, with executed evidence per cell]:

| Relation | Activation cascade (a write) | In force at read | Context and governance reads | Effective graph |
| --- | --- | --- | --- | --- |
| `requires` | Activates the target as `selected` | No pull; an unmet target is **silent** | In-force targets only | Kept if both ends are in force; words dropped |
| `suggests` | Activates the target as `selected` (**soft becomes binding**) | — | A candidate, with its words | Words dropped |
| `refines` | Activates (hard) | **No narrowing**, no merge | Not walked | Kept; words dropped |
| `scope` | Activates | — | The root of `appliesThrough` | Kept |
| `instantiates` | Walked; a template is never selected | — | Not walked | Dropped (a template is not a node) |
| `enhances` | Activates the target | The enhancer is in force only while a target is | Annotated | Kept |
| `overrides` | Not followed | Hides an open target (`inactive`, reason `overridden`) | The target is out of force | **Never shown once applied** |
| `specializes_from` | Passes through to the parent's `requires` and `scope`; the parent is not selected | — | Governance filters out a parent that is out of force | Kept if the parent is in force |
| `vocabulary` | Ignored | — | One hop | Kept |
| `rejects` | Ignored | An anti-pattern in force **reads like guidance** | Not walked | Kept; words dropped |
| `tension` | Ignored | — | A `tensions` member | Kept **with** words and `reconciledBy` |
| `reconciles_tension` | Ignored | — | Through `reconciledBy` | Kept |
| `applies` | Ignored | — | Ignored | Kept; interpreted by no operation |
| `implemented_by` | — | — | — | Derived only; refused when authored |

**Structure** [verified by A2; inspected]. There are two walk engines:

- a generic `GraphWalk` driver, used only by the cascade;
- the action-context engine.

Read-time resolution is a separate fixed-point solver, every operation hard-codes its own relation set, and the
"hard relations" set is defined twice (for example `activations/domain/EffectiveSet.java`, `HARD_RELATIONS`). The
ADR-0082 migration (#636, #614) is converging them.

#### D.4 Activation registry: identity, persistence and updates

- **Identity** [documented: ADR-0020; inspected: `activations/domain/ActivationId`]. A service-assigned activation
  id. Each activation has a `revision` (sha256) that works as an `ETag`, and writes take `If-Match`.
- **Persistence** [documented: delivery plan §1; inspected: `activations/domain/ActivationRepository`]. Each
  activation is stored as `<config-root>/activations/<id>/activation.json`. No service code reads a project's
  `activation.yaml`.
- **Authority** [documented]. ADR-0084: "The service's stored activation document is the authoritative active
  charter." Operationally, core's `.kittify/charter/activation.yaml` ledger is still the only owner in core, which
  does not call the service [inspected, core `c38b45f`: `src/kernel/activation_ledger_store.py:64`].
- **Updates** [documented: the contract]:
  - create (`POST /activations`) and replace (`PUT /activations/{id}`);
  - select and exclude per artifact (`PUT …/selections/{kind}/{id}`, `PUT …/exclusions/{kind}/{id}`);
  - apply a preset (`PUT …/presets/{presetId}`);
  - delete.

  A write cascades along the relations in D.3, and the stored document holds the cascaded targets in `selected`.
  It keeps no provenance of which entry was chosen and which was cascaded; that was ruled on 2026-10-31 (A1 G4).
- **No list of activations** [verified: rc.3, `GET /activations` answers `405`].
- **No actor or reason on a write; no history read** [verified by A1, G11].

**Example** [documented: `contracts/charter/examples/Activation.minimal.yaml`, abridged]:

```yaml
activationId: a-1
revision: sha256:3f1b2c4d5e6f708192a3b4c5d6e7f8091a2b3c4d5e6f708192a3b4c5d6e7f809
config:
  schemaVersion: 2
_links:
  self:              { href: /api/v1/activations/a-1 }
  artifacts:         { href: "/api/v1/activations/a-1/artifacts{?kind,state}", templated: true }
  edit:              { href: /api/v1/activations/a-1, method: PUT }
  select:            { href: "/api/v1/activations/a-1/selections/{kind}/{artifactId}", templated: true, method: PUT }
  exclude:           { href: "/api/v1/activations/a-1/exclusions/{kind}/{artifactId}", templated: true, method: PUT }
  apply-preset:      { href: "/api/v1/activations/a-1/presets/{presetId}", templated: true, method: PUT }
  graph:             { href: /api/v1/activations/a-1/graph }
  skipped:           { href: /api/v1/activations/a-1/skipped }
  tensions:          { href: /api/v1/activations/a-1/tensions }
  effective-context: { href: "/api/v1/activations/a-1/mission-types/{missionType}/actions/{action}/context{?depth}", templated: true }
```

**A refusal** [verified: rc.3, `POST /activations` with `{}`]:

```http
HTTP/1.1 422
Charter-Contract-Version: 0.2.0-SNAPSHOT
Content-Type: application/problem+json

{"title":"Activation invalid","status":422,"code":"activation_invalid",
 "detail":"The activation request body breaks its schema in 1 place(s).",
 "violations":[{"pointer":"/schemaVersion","code":"invalid_value",
   "detail":"The value at '/schemaVersion' must not be null."}]}
```

#### D.5 In-force resolution

**The functions** [inspected]:

- `packs/domain/InForceResolution.resolve(MergedClosure, Edges, InForceRequest)` is static. Its Javadoc says it
  "reads only its arguments and changes nothing but the counts of a `WorkMeter`".
- `packs/domain/LayerMerge.attempt(…)` and `floorOf(…)` compute the merge and the required floor.
- `activations/domain/EffectiveSet.queryOf(ActivationDocument)` builds the question from the document alone:
  `selected`, `deactivated`, `languages` and the pins.
- `EffectiveSet.of(document, closure, merged, answered)` builds the effective set.

Neither `packs.domain` nor `activations.domain` imports Spring, `java.nio.file` or a clock.

**The ports** [inspected: `activations/application/EffectiveReadService.java`, 1,435 lines]. The service is wired
with two ports:

- `ActivationRepository`, the register, read through `find(id)`;
- `AvailablePacks`, which opens one consistent read of the closure through `ClosureQueries` and `ClosureView` over
  the filesystem store.

**Is resolution a pure function of the packs, the document and the question?** [interpreted, from the inspection]
At its core, yes. It could run as a library or a command-line tool, without the service; no such entry point exists
today. Four qualifications:

1. The input is the **stored, post-cascade** document, not the adopter's intent.
2. "Packs" means the **version the store holds**. A pin is part of the question, but only one version is held.
3. The session can **refuse**, for example `pack_unreadable` when a named pack is no longer configured, or when the
   work meter's budget runs out.
4. The cited reference, `governanceFingerprint`, is the **digest of the closure's files as held**. It is not a
   content-addressed name of the inputs.

**What an effective item carries** [documented: `EffectiveArtifact.yaml`; example `EffectiveArtifactRead.directive.yaml`]:

```yaml
activationId: a-1
revision: sha256:3f1b…f809
governanceFingerprint: sha256:9e8d…9e8d
kind: directive
artifactId: DIRECTIVE_010
packId: main
level: org          # built-in | org | project: the level of the winning copy
state: active       # in force or not
required: false     # part of the required floor (must-have items of governing presets)
policy: open        # mutability of its pack: open | extendable | locked
reason: selected    # why it has its state
_links:
  artifact: { href: /api/v1/packs/main/artifacts/directive/DIRECTIVE_010 }
```

```mermaid
sequenceDiagram
  participant C as Client
  participant E as EffectiveReadService
  participant R as ActivationRepository
  participant P as AvailablePacks / ClosureView
  participant D as Domain (LayerMerge, InForceResolution, EffectiveSet)
  C->>E: GET /activations/{id}/artifacts
  E->>R: find(id)
  R-->>E: StoredActivation (post-cascade document)
  E->>P: session(packIds) - one consistent read of the closure
  P-->>E: ClosureSnapshot, MergedSnapshot (or refusal pack_unreadable)
  E->>D: queryOf(document) -> InForceQuery
  E->>P: inForce(query)
  P->>D: InForceResolution.resolve(merged, edges, request)
  D-->>E: InForceAnswer
  E->>D: EffectiveSet.of(document, closure, merged, answer)
  D-->>E: items with level, state, required, policy, reason
  E-->>C: 200, ETag, governanceFingerprint (or problem+json)
```

#### D.6 Contextual and action-specific traversal

- **Read** [documented]: `GET /activations/{id}/mission-types/{missionType}/actions/{action}/context{?depth}`. It
  answers the artifacts that apply to one action, with `appliesThrough`, `relation`, `via` and `hops` (DIV-105), and
  the `tensions` in force. The prompt read is `…/prompt`.
- **"Context" is the mission type and action.** The other inputs are the activation's selections and its language
  filter. No other environmental force is an input [inspected: `EffectiveSet.queryOf`].
- **Applicability** [verified by First Light A1, G9; documented]:
  - the only structured filter is `applies_to_languages` (with `framework` on profile selection, ADR-0078 d1);
  - an edge's `when` is prose, accepted, and evaluated by no read;
  - a node with no action in the graph answers `404 action_not_found` (DIV-101).
- **Cost** [verified by A1, G12]. An action context of 71 artifacts took 71 more reads, about 20 s, to fetch their
  text. There is no batch read and no embed.

#### D.7 Profile resolution

Selection is deterministic and documented in ADR-0032 d3 and ADR-0078 d2:

1. every filter first, `language` and `framework` included;
2. role fit: a primary role beats an alt-role;
3. specialization: the most specialized profile that fits, by its `specializes_from` lineage and then its
   `routing-priority`;
4. the pack's declared fallback, marked as a fallback;
5. otherwise, not found.

Role pins in `policy.yaml` `role_pins` are tighten-only. `performer: agent | human` marks a human-only role.

The reads are [documented]:

- `GET …/roles/{role}/profile-selection`;
- `GET …/mission-types/{mt}/actions/{action}/profile-selection`;
- the effective profile, which is merged first and then inherited (ADR-0078 d6).

An enhancement that would drop fields is refused (`500 profile_enhancement_drops_field` at read, `422` at
registration). That is promise `PR-CHARTER-REFUSAL-001`, wired.

#### D.8 Revision handling and provenance

All [documented: ADR-0085; verified by A1, G5 and G6]:

- **Live by default.** A new version of a pack changes every activation that names it without a version, from the
  next answer.
- **The pin is not held.** The service holds one version of each pack. Create through `POST` with an unheld pin
  refuses `422 activation_invalid` (`version_not_held`). Every other write drops the pin into `droppedPins`. Reads
  report it in `pinNotHeld`.
- **The outdated notice is not built** (ADR-0085 d3, ADR-0033 d8).
- **The signals** are `ETag`, `governanceFingerprint`, `notices.activationsAffected` on a registration, and
  `pinNotHeld`. They say *that* something changed, not *what*. `activationsAffected` is empty for a content-only
  change (A1 G5).
- **Provenance.** The version history keeps a version-to-revision map "for label reuse only" (ADR-0081 d9), so a
  replaced version's content cannot be retrieved. A cited fingerprint cannot be resolved back to its guidance
  (ADR-0085 d5: "a gap against the stated goal"). Activations with different in-force sets can share one
  fingerprint, because it digests the closure's packs (A2).

#### D.9 Normative force and enforcement

**What exists** [documented and inspected]:

- `directive.enforcement`: `required`, `lenient-adherence` or `advisory` (`Directive.yaml`). It is a **field of the
  directive body only**. It is not on the effective envelope and does not take part in resolution.
- `required` on effective items, the preset floor: in force even under an allow list that omits it (DIV-201).
  Denying it is refused `409` (DIV-204).
- `policy` (mutability), set at the pack level: `open`, `extendable` or `locked`. A lock cannot be relaxed by a
  lower level, under "tighten, never loosen".
- `anti-pattern.severity`: `smell`, `severe` (should block review) or `breaking` (must block), in
  `contracts/packs/schemas/anti-pattern.schema.json`. Anti-patterns are not served as reads (A1 G16), and one in
  force reads like guidance (A2 D9).
- Guards (ADR-0054): enforced checks implemented by executable assets. The runner is core's (#340), so none is
  built in Charter.
- The routing recommendation is advisory only (ADR-0080 d4).

**What does not exist** [interpreted]:

- a uniform statement of force per item ("binds" or "advises");
- a "not established" answer state;
- a separation between suitability and obligation.

Batch 2 keeps "D-C: normative force, contextual preferences and requester discretion" open for design.

#### D.10 Independent deployment

**Verified on 2026-12-12 by this session** with the released `service-v0.1.0-rc.3` jar, whose sha256 was checked
against the release asset. The run used Temurin 25.0.5, an empty configuration root, `env -i`, loopback, port 0,
and a token from a mode-600 file:

- It started in about 6 s.
- `/api/v1/info` answered `200`:
  `{"contractVersion":"0.2.0-SNAPSHOT","serviceVersion":"0.1.0-rc.3","worktree":"af604f58d39fbee6","sourceFingerprint":"sha256:8091…","_links":{…}}`.
- `/offering` and `/offering/kinds` answered `200` with the token. Without it, every path answered `401`.
- `/offering` held no packs: the service ships no content.
- `POST /activations` with `{}` answered `422` as problem+json (D.4).

**Released binaries** for rc.3 [inspected]: the jar, native Linux x64 and arm64, macOS arm64, Windows x64, and
`pack-check` (the predecessor of `pack-doctor`). The `service-native` nightly is green.

**The supported arrangements today** [documented]:

- one daemon per worktree, started by core (ADR-0011). Core has not built it: `launchable=False` at `c38b45f`;
- one service per person, as a First Light exception (open question 34).

The Architect endorsed independent deployment on 2026-12-12, so ADR-0011's "started by core" is to be amended. No
start script exists yet (M1). The First Light launch needs about eleven flags:

```text
--configRootLocation=<root>  --server.address=127.0.0.1  --server.port=0
--spring.config.location=classpath:/application.yaml
--charter.registration.enabled=true  --charter.registration.staging-dir=<staging>
--charter.pack-sources.filesystem.enabled=true  --charter.pack-sources.filesystem.root=<packs-src>
env: CHARTER_WORKTREE_TOKEN=<token>   (launched under env -i with HOME, PATH, LANG=C.UTF-8, TZ=UTC)
```

**The released contract version** is a `-SNAPSHOT`. ADR-0046 allows that for a pre-release, but a consumer cannot
pin a contract from `/info`.

#### D.11 Core dependencies and integration mechanisms

**In core, at `c38b45f`** [inspected]:

- **There is no HTTP path to the service.** No generated client, no vendored charter contract, no routing proxy, no
  toggle and no shadow mode. `charter.offering.api` exports 12 hand-written Python symbols, and its census
  calls them "transitional".
- `CHARTER_SERVICE` is recorded with `launchable=False`. The launcher serves only the write service.
- Core's activation ledger, `.kittify/charter/activation.yaml`, is the operational owner.
- Core's roadmap (2026-12-10) says "Nothing that requires integrating the Charter service … gates 4.0.0". The
  Charter-service issues moved to "5.0 successor architecture" on 2026-12-11.
- Core is at strangler stage 1, "Callers move onto the seam".

**In Charter, mechanisms that came from core** [inspected]:

| Mechanism | Where | Disposition |
| --- | --- | --- |
| Worktree identity on the wire: the `Charter-Worktree` header, `ServiceInfo.worktree`, `CHARTER_WORKTREE_TOKEN`, `charter.worktree-id` | 22 main source files (`WorktreeToken`, `WorktreeGuard`) | #127 renames them to `Charter-Instance` and `instance`, with a scoped bearer. Authorized 2026-12-12 "subject to compatibility assessment" |
| The source fingerprint digests `.kittify/config.yaml` and `charter.yaml` when `charter.project-config-dir` is set | `packs/infra/storage/ProjectConfigSources.java` (`FILES = List.of("config.yaml", "charter.yaml")`) | #127: the fingerprint covers pack files only |
| One daemon per worktree, started by core | ADR-0011, `service-lifecycle.md`, #70 | Overtaken by the 2026-12-12 endorsement; the amendment is to be written |
| Strangler and conformance framing | ADR-0008, ADR-0010, ADR-0016, ADR-0021; a divergence register phrased as "core does X, Charter does Y"; #14, #69, #74, #76 | Becomes consumer-side adoption alternatives |
| Founding pages and README status ("bootstrap, first code") | `context/problem.md`, `context/product.md`, `README.md` | Authorized as "Correction of demonstrably outdated Charter documentation" |
| Charter's own repository governance runs through the core CLI | `.kittify/charter/`; #702 | The core CLI 4.0.0rc9 rejects Charter's canonical pack schema (`depends_on`, `edges.*.when`) |

**Counterweight** [inspected]:

- no `@contract` scenario assumes core CLI behavior that this session found;
- the pack model has no legacy readers;
- the service reads no core file *as governance*.

The residue is at the edges (identity, freshness, lifecycle, documentation), not in the model.

---

### Part 1 question: what Charter's representation preserves

The question is what in Charter's representation preserves favourable and unfavourable circumstances, enabling and
resisting forces, benefits and disadvantages, rationale and trade-offs, and relationships. The answer is drawn
from existing findings and a reading of the contract's schemas [documented and inspected]; no Open-Packs content
was reviewed for this table.

| Aspect | Carried by the representation | Served, and used in resolution? |
| --- | --- | --- |
| **Favourable and unfavourable circumstances** | `when` on a graph edge, as prose. `applies_to_languages` on tactics and styleguides (structured). `framework` and `language` filters on profile selection. A profile's context descriptor | `applies_to_languages` and the profile filters are evaluated. Edge `when` is **accepted and never served** on references or the graph, and never evaluated (A1 G3, G9). It is served only on governance reads (`GovernanceEdgeWords`) and on tensions |
| **Enabling and resisting forces** | No dedicated field. Closest: `tactic.failureModes`, anti-patterns (`description`, `bad_example`, `good_example`, `severity`), `rejects` edges | Failure modes are served as artifact text. Anti-patterns are **not served** as a read kind, and `rejects` targets are dead links (A1 G16) |
| **Intended benefits and disadvantages** | `directive.intent`, `tactic.purpose`, `paradigm.summary` and `principles`, `styleguide.principles` and `patterns` (with `goodExample` and `badExample`). The designed `impacts` per-value list (strength plus required rationale) is **not built**: schemas refuse it, and 0 of 729 artifacts carry it | Served as text. Not used in resolution |
| **Rationale and trade-offs** | Edge `reason` (prose). `tension` between two rules with `when`, `reason` and `reconciledBy`. `reconciles_tension`. `directive.validationCriteria` and `explicitAllowances`. Required rationale is designed for values (ADR-0014 D-5) | `tension` is **built and served**, with its words, on the graph, the action context and the tensions read. Edge `reason` follows the same pattern as `when` |
| **Relationships with other artifacts** | 14 relation types (D.3), authored only in graph documents | Served on references, the graph and contexts; interpreted per operation, with the losses in D.3 (words dropped, `refines` not narrowing, `suggests` becoming binding, `applies` uninterpreted) |
| **Normative force** | `directive.enforcement`; preset `required`; `policy` (open, extendable, locked); anti-pattern `severity` | `required` and locks are enforced in resolution. `enforcement` is not. There is no per-item "binds or advises" (D.9) |

[interpreted] The representation has **places** for circumstances, rationale and trade-offs, mostly as prose on
edges and artifacts. Most of them are not *exposed* where an actor resolves guidance, and none of them is a
structured applicability condition apart from language and framework. This fits the Architect's hypothesis in batch
2, §5, as a matter of representation and exposure. Whether the **content** carries the material is an Open-Packs
question. The relayed content review found 47 of 63 directives `required`, mostly without `explicit_allowances`,
which suggests that authors may express force where circumstances would serve. That is an untested hypothesis.

Under the deterministic boundary, Charter could:

- serve the words it already holds;
- evaluate *explicit* applicability conditions;
- report force and unmet requirements.

It must not judge suitability. That stays with the actors.

---

### G. Engineering and assurance findings (Charter)

#### G.1 Defects

| Defect | Severity (repository scale) | Evidence | Tracked |
| --- | --- | --- | --- |
| Two org packs with colliding ids both register, then their reads answer `500` with an empty body and no code | HIGH if it reproduces (a contract and error-shape risk) | First Light A2, OBS 07 [verified there, not reproduced here]. A further `500 pack_sibling_conflict` on an unrelated pack's `references` read is a hypothesis | Not filed. Reproduction authorized 2026-12-12 |
| Dependency verification does not cover the Gradle wrapper (no `distributionSha256Sum`), signatures (`verify-signatures=false`) or `npx` tools | HIGH (PROJECT_002, "no unverified dependency") | #701 [documented]. The settings are as described in the issue; this session did not re-check them | #701; authorized 2026-12-12 |
| An unmet `requires` is silent on every read | MEDIUM (it contradicts Charter's own "a failure to produce it is reported") | A2 D4 [verified there] | Not filed (First Light OP-2) |
| A `suggests` reached by a cascade is written as `selected`; a selection keeps no provenance | MEDIUM (semantic) | A2 D1 [verified there] | Not filed (OP-3) |
| `getPack` and `getPackDocument` answer `404 pack_not_found` for a configured built-in pack | LOW to MEDIUM | A1 G13 [verified there] | Not filed (OP-7) |
| An unheld pin is dropped silently on the next non-create write | MEDIUM (against ADR-0085 d2) | A1 G6 [verified there] | Named in ADR-0085 as a gap |
| Documentation contradicts accepted ADR-0084 and ADR-0085: the glossary "Active charter" (`site/.contextive/definitions.yaml`: "The project's local `activation.yaml` is the source of truth"), journeys 01 and 09, open question 35 still "Open" | MEDIUM | [inspected] | Authorized 2026-12-12 |
| Smaller open bugs: #601 (the closure judge sees a pack read before the lock), #675 (hash-ordered pack named in a refusal), #676 (a reference dropped in `referencesAfter`), #679 (`takeSlot` can refuse `503` while a slot is free), #477 (the round trip refuses an `impacts` edge strength) | LOW to MEDIUM | [documented: issues] | Open |
| SonarCloud security D and reliability E | MEDIUM | #463 [documented] | Open |
| A change outside every CI concern group passes the gate with no check | MEDIUM | #696 [documented] | Open |

#### G.2 The rc.3 run and the test results

- **rc.3 standalone run**: see D.10 [verified, 2026-12-12].
- **Targeted tests**: `./gradlew :kernel:test :activations:test :pack-validation:test` at `914d0e6`, Temurin
  25.0.5+8, cold cache. BUILD SUCCESSFUL in 8 min 54 s:

  | Module | Tests | Failures | Errors | Skipped |
  | --- | --- | --- | --- | --- |
  | `kernel` | 3,133 | 0 | 0 | 0 |
  | `activations` | 1,103 | 0 | 0 | 0 |
  | `pack-validation` | 517 | 0 | 0 | 1 |

  This establishes that these three modules are green in a fresh environment [verified]. It does not cover `packs`
  (the largest module), the edge modules, the contract scenarios, the whole-pack round trip or the style gates, so
  it is not `verifyAll`.
- **CI on `main`** [inspected: GitHub Actions run list]. The nightly runs at `914d0e6` and `174a072` were all green:
  CPU-time budgets, Sonar (report-only), `service-native` and docs. The weekly mutation run was green on
  2026-12-07. "Docs site" failed on two pushes (12-05, 12-08) and passed on 12-11. No service code has changed
  since `acb4b14` (2026-11-28); the 31 commits after it are documentation and records.

#### G.3 Supported arrangements

All [documented]:

- **Deployment:** per worktree under core, not built in core; per person for First Light. Independent deployment
  is now endorsed.
- **Pack sources:** archive, filesystem and git, each off by default.
- **Auth:** one bearer token per instance, unscoped. A read-only consumer holds write power (A1 G17); #127 adds
  scopes.
- **Platforms:** jar on Java 25; native Linux, macOS arm64 and Windows binaries in rc.3. macOS was not exercised
  by First Light or this session.
- **Content:** Charter tests only its own example packs (ADR-0070). Open-packs proves its content with
  `pack-doctor`, against a pinned Charter **commit**, because no release carries `pack-doctor` yet.

#### G.4 Guarantees and their conditions

| Guarantee | Holds when | Assurance |
| --- | --- | --- |
| The service honors its OpenAPI contract | `verifyAll` is green (the required `CI gate / gate` check) | Contract lint, the breaking-change check, `@contract` scenarios [documented] |
| Pack YAML round-trips without loss of meaning (ADR-0036) | Over Charter's example packs (ADR-0070) | The whole-pack round trip in `verifyAll`. Open-packs content is proven by open-packs, not here [documented] |
| No unverified dependency (PROJECT_002) | Maven artifacts: strict sha256 | **Not** the wrapper, signatures or `npx` tools (#701) |
| Refusal is explicit, as problem+json with a stable code | For invalid content and documents | Scenarios [documented]; rc.3 run [verified]. **Counterexample:** the empty-body `500` of G.1 |
| A failure to produce the answer is reported (Charter's purpose) | For unreadable packs and missing activations | **Not** for an unmet `requires` (G.1) |
| Fail closed | A bad file refuses the whole offering, which is limitation 2 (open question 36) | [documented]; First Light smoke control [verified there] |
| The architectural boundaries hold | ArchUnit gate | [documented] |
| The semantic guarantees (relation meaning across operations) | — | **No oracle exists** (A2) |

#### G.5 The 110 open issues, classified

Issues were read on 2026-12-12: 110 open, 0 open pull requests. The classes are the supplementary commission's
(§4.3), and each issue's class is this session's judgement [interpreted]. Most were judged from their titles,
about fifteen from their bodies. Each issue is counted once. The 2026-12-12 authorizations are marked †.

| Class | Count | Issues |
| --- | --- | --- |
| **A. Necessary, and can be done in Charter alone** | 47 | Integrity and correctness: #701†, #51, #463, #601, #675, #676, #679, #477, #696. Decalcification and access: #127†. Usability: #207, #211, #212, #214, #230, #416. Release: #45, #468, #549, #632, #196. Semantics and structure: #614, #636, #397, #519, #518, #426, #404. Model hygiene: #178, #130, #133, #433, #417. Assurance: #68, #15, #645. Maintenance: #49, #50, #52, #197, #205, #596, #530, #531, #657, #543, #61 |
| **B. Requires architectural clarification** | 24 | Force and policy: #516, #55. Values and creeds: #16, #17, #18, #19, #20, #22, #82, #152. Applicability, tools, trust: #163, #40, #157. Mission-type depth: #164, #434, #513, #528. #685 (awaiting the Architect). #73 (notice semantics). #349 (depends on the deployment mode). Hosting: #226, #234. Provenance: #143, #158 |
| **C. Depends on another capability** | 24 | Core as consumer: #13, #332, #333, #334, #335, #336, #337, #338, #339, #340, #341, #342, #343, #361, #452, #306, #702. A first consumer chosen: #217, #219, #220, #221, #222, #223, #225 |
| **D. Obsolete or disproportionate today** | 11 | #6, #142 (delivered epics); #14 (read shadow against Python); #36 (stale review follow-ups); #494 (the nightly runs are already green); #128 (contract 1.0, excluded from Wayfinder's roadmap); #396 (multi-replica); #159 (accreditation server); #151 (benchmark pipeline); #21, #23 (perturbation probe; matrix and ranking) |
| **E. Would introduce historical constraints** | 4 | #69 (a per-operation switch in core as *the* integration); #70 (core starts the service per worktree); #74, #76 (strangler stages 3 and 4) |

Four issues counted in class C carry the same risk as class E:

- #452's alternative of "a translation at the seam", which would carry core's legacy pack layout into Charter. The
  recommendation is that core writes the canonical pack.
- #335, #336 and #337, which are core-internal migrations.

Work not tracked by any issue:

- M1 and M2;
- the collision defect (†);
- the journey qualification (†);
- the documentation corrections (†).

#### G.6 What was reproduced, inspected or interpreted

| Finding | Basis |
| --- | --- |
| The standalone start; auth `401`; problem+json; empty offering; no list of activations | **Reproduced** by this session (rc.3, 2026-12-12) |
| Three modules green at `914d0e6` | **Reproduced** by this session |
| The relation semantics matrix; the silent unmet `requires`; `suggests` becoming binding; the colliding-id `500`; pins dropped; 71 reads for one context; built-in `404` | **Verified by First Light** (2026-12-07, at `80f820fa`), recorded with evidence files. **Not re-run** here |
| Pure resolution core; ports; worktree residue; `ProjectConfigSources`; `enforcement` only on the directive; no AI dependency | **Inspected** by this session |
| Core has no HTTP path; core's ledger is the operational owner; 4.0 deferral | **Inspected** by a subagent of this session in core `c38b45f`, not spot-checked line by line |
| Wayfinder alignment (selection versus activation, revision uptake, combination rules, three-state answers) | **Inspected** by a subagent; two claims spot-checked by this session (Wayfinder's statement on revision uptake, Decided 8 December, and its "nothing selected" options) |
| Issue classification; priorities; residue dispositions; the Part 1 answer | **Interpreted** |

#### G.7 Counterexamples to the hypotheses

1. **"Charter was designed independently of core"** (supplementary commission §2.1). Partly contradicted. Its
   founding pages, its first ADRs (0001, 0008, 0010, 0011, 0016, 0021) and its acceptance promises are a
   core-extraction design. Independence came from the rulings of 2026-10-20 and 2026-10-28.
2. **"Independent development may explain Charter's manageable structure"** (§2.1). Mixed:
   - the slices and the ArchUnit gate hold;
   - `packs` is 63% of the main code;
   - seven classes exceed 1,000 lines;
   - `packs.infra.storage` held 51% of the hotspot score on 2026-11-25;
   - there are 85 decision records and a heavy process charter.

   The debt is concentrated, not spread.
3. **"Integration would import core's constraints into Charter."** Partly. The *model* shows no core residue, but
   the *edges* already carry some (D.11). The risk is live mainly in #69, #70, #74, #76 and #452's seam-translation
   option.
4. **"Pattern-library material is absent"** (batch 2, §5). Partly contradicted for representation:
   - `tension` with `when`, `reason` and `reconciledBy` is built and served;
   - tactics carry `failureModes`;
   - styleguides and anti-patterns carry good and bad examples.

   The hypothesis is supported for exposure and structure: edge `when` and `reason` are not served, applicability
   is prose, and anti-patterns are not served.
5. **First Light's rc.3-against-`main` question** (applied overrides missing from the graph). It resolved as
   identical on both builds, an intended rule with an undocumented consequence (A2 D6). It is not a regression.
6. **This session's own first triage** framed #702, #332 to #343, #452 and ADR-0011 against core. The extended
   triage re-read them with core as a consumer (classes C and E above).

#### G.8 Limits of this section

- Most First Light findings are quoted from its recorded runs at `80f820fa` and were not re-run at `914d0e6`. No
  service code changed between those two commits, but that does not prove the behavior is identical.
- The issue classification is a judgement made largely from titles.
- No Open-Packs repository content was read by this session.
- Core and Wayfinder were read by in-session subagents. They are independent of this session's context, not of its
  framing.
- macOS was not exercised. `verifyAll` was not run.

---

# Part E and CA — by the Open-Packs review specialist
## Open-Packs integrity — transfer section (2026-12-12)

> **Purpose.** This section is written for transfer to [the Architect's delegate], who cannot read this
> branch, the dispatcher session or the runner conversations. The substance is included here
> rather than pointed to. It answers Part 3 §4.E and §5 of the Architect's instruction of
> 2026-12-12 (batch 2), and draws on Part 1.
>
> **Status.** These are research observations and interpretations. They are not decisions, and
> they are not current architectural direction. The **Recommendation** lines are the specialist's
> recommendations only.
>
> **Terminology.** The section uses the Architect's distinctions:
> - environmental forces (enabling and resisting);
> - applicability ≠ suitability;
> - suitability ≠ obligation;
> - unfavourable circumstances ≠ prohibition;
> - recommendations confer no authority.
>
> Existing technical identifiers (`enforcement`, `required`, `lenient-adherence`, `when`,
> `scope`) are quoted as they are and are not renamed.

### 0. Provenance and limits

#### 0.1 Sources

| Ref | Source | Baseline | Used for |
| --- | --- | --- | --- |
| **UP** | `sddevelopment-be/quickstart_agent-augmented-development`, `doctrine/` (the Architect's original agent doctrine) | `141d273` (2026-02-14) | Upstream originals |
| **LED** | `spec-kitty/spec-kitty`, `src/doctrine/_reference/` import ledgers | `623057f97` (2026-03-30) | Recorded adaptation intent per import |
| **S0** | `spec-kitty/spec-kitty`, `src/doctrine` (first schema-based doctrine) | `623057f97` (2026-03-30) | First shipped versions |
| **S1** | `spec-kitty/spec-kitty`, `src/doctrine` (before the move to `packs/built-in`) | `cb5ebd98d` (2026-08-01) | Snapshot |
| **S2** | `spec-kitty/spec-kitty`, `packs/built-in` (before sourcing from open-packs) | `35c092e28` (2026-10-19) | Snapshot |
| **NOW** | `spec-kitty/spec-kitty-open-packs`, `packs/` | `f3349a7` (2026-12-10) | Current content |
| **H** | `spec-kitty/spec-kitty-open-packs` full history (827 commits from 2026-07-12) | to `f3349a7` | Deletions, renames, restructurings |
| **WF** | `spec-kitty/wayfinder` `docs/plans/charter-composition/terms-and-boundaries.md` | `5722e8f` | Candidate "kinds of statement" |

The full specialist record is `docs/research/open-packs-content-review-2026-12.md` on
`spec-kitty-open-packs` branch `claude/open-packs-content-review`, commits `901c5c3`, `39827ef`
and `213ce9d`. Everything [the Architect's delegate] needs from it is reproduced below.

#### 0.2 Evidence markers and independence

- **✔** marks a quotation the specialist session re-read in the file at the stated commit.
- **(S)** marks a finding from one of three delegated reviewers. They were subagents of the same
  model, briefed by the specialist, so they shared its training and briefing but not its working
  context. Their findings were spot-checked, not each re-verified.
- No finding was reproduced by running Spec Kitty or Charter. All findings come from inspecting
  source and history.

#### 0.3 Not reachable

- **The Pragmatic Penguin Patterns library (PPP).** This was unreachable in the first pass. It has
  since been reached: the environment now allows `patterns.sddevelopment.be`, and the source
  repository `sddevelopment-be/penguin-pragmatic-patterns@fbffe04` (2026-02-08) was read. See §CA.3.
- **example-zombies.** Not reached.
- **Discussions held outside git.**
- **Core's upgrade migration** that retires ids in consumer projects. It is named in core
  `3e09226fb` but was not read.
- **Upstream file paths** in LED point to a local disk (`/home/[user]/…`), not to a repository.

#### 0.4 Method

1. Diff the inventory by id across S1, S2 and NOW.
2. Trace every id that disappeared to its removal commit.
3. For a representative set of about 15 artefacts, compare meaning rather than text across UP,
   LED, S0/S1 and NOW.

This was not a census.

### E.1 Lenient adherence and requester-controlled strictness

**Before (UP `doctrine/directives/020_lenient_adherence.md` ✔).** The directive defined a dial
of five levels:

> "Define five leniency levels so agents and humans can calibrate how strictly they must follow templates, checklists, or procedures when responding to a task. Leniency governs structural adherence, not overall integrity—Operational and Strategic rules always apply."

| Level | Label | Expectation (excerpt) |
| --- | --- | --- |
| 0 | Freeform | "Treat templates as inspiration only." |
| 2 | Balanced Fidelity | "Small deviations must be justified in-line." |
| 4 | Ultra Rigid | "Copy the template verbatim … Any divergence requires explicit approval." |

Its usage rules:
- "**Requester Duty:** State the leniency level (0–4) when assigning template-sensitive work. Defaults to 2 if unspecified."
- "**Conflicts:** When leniency contradicts safety/ethical rules, safety wins."

**After (S0 `623057f97` onward; NOW).** `lenient-adherence` is one value of a fixed three-value
`enforcement` enum that the **author** sets on each directive. The current glossary
(`docs/glossary/index.md` ✔) defines it:

> "ranked `required` > `lenient-adherence` > `advisory`: under `required`, a deviation outside the directive's own `explicit_allowances` is a defect; a `lenient-adherence` directive must also list at least one such allowance".

ADR `2026-11-18-1` makes the field a "pack-supplied default" that the adopting charter can
override.

**Interpretation: semantic distortion.** The name survived and the meaning changed in four ways:

| Aspect | UP 020 | NOW |
| --- | --- | --- |
| Who chooses | The requester | The author |
| Granularity | Per task | Per directive |
| Scale | Five levels | One of three enum values |
| Domain | Structural or template fidelity only | Force of an integrity rule |

Two things the original had are now absent:
- **A requester-side preference carrier.** It was close to what Part 1 calls an "authorised
  contextual preference", and to the Preference kind for which WF records "None. Presets carry no
  settings".
- **The qualification "structural adherence, not overall integrity".**

No decision record for the repurposing was found. Whether it was deliberate is **uncertain**.

**Related, and also lost at that transition.** UP graded force in prose and headers, not with a
field:

- UP `023_clarification_before_execution.md` ✔ uses three tiers: "MUST Request Clarification
  When", "MAY Request Clarification When … (judgment call)" and "Should NOT Request
  Clarification When: … Implementation details are left to agent's judgment". It also offers a
  fallback: "Proposed Assumptions (if you must proceed)".
- UP `036_boy_scout_rule.md` ✔: "**Priority:** HIGH - Mandatory pre-task check".
- UP `017_test_driven_development.md` ✔ opens with "<!-- The following information is to be
  interpreted literally -->".

### E.2 Introduction and use of `required`

`required` was dominant from the moment the field was introduced, and it has not grown since.
Directive counts by `enforcement` value:

| Snapshot | Required | Lenient | Advisory |
| --- | --- | --- | --- |
| S0 `623057f97` (2026-03-30, the first schema with the field) | **17 of 19 (89%)** | 1 | 1 |
| S1 `cb5ebd98d` (2026-08-01) | 22 of 29 (76%) | 6 | 1 |
| S2 `35c092e28` (2026-10-19) | 28 of 38 (74%) | 7 | 3 |
| NOW `f3349a7`, all packs | 47 of 63 (75%) | — | — |

At NOW, 24 of the 25 `required` foundation directives carry no `explicit_allowances`.

**Counterexample to the "inflation" hypothesis.** The share fell after S0. Several later changes
deliberately softened force:

- **Boy Scout.**
  - UP 036: "Priority: HIGH - Mandatory".
  - NOW `foundation/directives/025-boy-scout-rule.directive.yaml` ✔: `enforcement: lenient-adherence`, with three allowances, for example "Deferring an adjacent fix is allowed when it is genuinely large, risky, or out of scope".
- **Test-first.**
  - UP 017: "Applies to all executable code … Exception: trivial shell utilities or disposable scripts".
  - NOW DIRECTIVE_034 ✔: "Test-first where it provides useful feedback, design discovery or defect reproduction (DIRECTIVE_056)", with a recorded-run evidence route for configuration and glue work.

**Interpretation.** The schema had no place for graded or requester-set force, so authors set
nearly everything to `required` and pushed qualification into prose. Examples of that prose:

- `foundation/directives/039-lynn-cole-engineering-culture.directive.yaml` ✔ is `required`, yet its intent says "Select this directive when the user names Lynn Cole's rules".
- DIRECTIVE_028 ✔ is `required`, yet every rule says "should"/"prefer". ADR 2026-11-18-1 kept it `required` deliberately.
- DIRECTIVE_052 ✔ is `advisory`, yet two integrity rules say "is non-compliant".
- QA_005 and QA_006 ✔ are `lenient-adherence`, yet they say "FAIL when no written charter exists, regardless of findings" and "out of policy outright".

**Recommendation.** No mechanical downgrade, consistent with Part 3 §1. State the importance and
rationale in the content, so an adopter can set the consequence of deviation.

### E.3 Anti-pattern remedies before and after extraction

**What happened (H `a645ee6`, 2026-11-28, "WP08: apply the curation to packs/").** The commit:

> "Move every inline anti_patterns entry to anti_patterns/<id>.anti-pattern.yaml in its home pack, with rejects edges from former owners"

It touched 348 files and produced 265 anti-pattern files.

**Before the extraction (`a645ee6^`).** The remedy sat in the reason of the owner's edge
(`packs/architecture/drg/fragment.yaml`):

```yaml
- source: paradigm:c4-incremental-detail-modeling
  target: anti_pattern:big-upfront-design
  relation: rejects
  reason: Big Upfront Design attempts to specify every architectural detail before implementation
    begins. C4 incremental detail modeling favours progressive discovery -- start with a context
    diagram and add lower levels only when they earn their keep.
```

**After (NOW `packs/architecture/anti_patterns/big-upfront-design.anti-pattern.yaml` ✔).** The
file holds the description and the bad example, but no remedy:

```yaml
description: Big Upfront Design attempts to specify every architectural detail before implementation begins.
severity: smell
bad_example: Before the first sprint, the team signs off a 120-page design that fixes every container, component and class of the system.
```

The remedy survives only in the graph edge reason, now at
`packs/architecture/drg/fragment.yaml:346` ✔.

**Interpretation.** The substance is preserved, but it now depends on the relation
representation, and a reader of the artefact cannot see it.
- 131 of 265 anti-patterns have no `good_example` (S). Some of those may carry a remedy in an edge
  reason, as this one does. That has not been counted.
- The anti-pattern format has no remedy field.
- `severity` is `breaking`/`severe`/`smell`, and 142 of 265 are `severe` (S). The scale is not
  defined in the packs.

**Counterexample: a stack anti-pattern that does carry its remedy.** All 49 stack-pack
anti-patterns carry a `good_example` (S).

### E.4 Content dispositions, with examples

**Inventory by id.** Comparing ids from S1 and S2 to NOW:

- 0 directives are missing.
- 1 procedure was re-kinded.
- 6 tactics and 1 styleguide were folded.
- 4 paradigms were reclassified or folded.

Every disappearance traces to a commit that states the action.

| Disposition | Example | Evidence |
| --- | --- | --- |
| **Faithfully preserved** | DIRECTIVE_032 Conceptual Alignment | UP `038_ensure_conceptual_alignment.md` ✔: "Wait for confirmation of correct understanding … Don't proceed with assumptions", "All Agents (Mandatory Before Task Execution)". LED: "Retain the core principle: never assume understanding." NOW ✔: "An agent may not proceed to implementation while unresolved ambiguities exist"; "must restate the interpretation … and wait for explicit confirmation." The force is faithful. **The disproportion criticised in E.11 is inherited from UP, not introduced by reorganisation.** |
| **Deliberately revised** | Test-first; Boy Scout | See E.2. Both revisions are recorded and both improve proportionality. |
| **Consolidated without meaningful loss** | `bug-fixing-checklist` tactic → `testing/procedures/test-first-bug-fixing` | Core `3e09226fb` "give every squad, testing, docs, scope and supply-chain rule one owner". NOW notes ✔: "Folds in the retired bug-fixing-checklist tactic … a post-fix test is a confirmation test, not a regression test." |
| | `shared-branch-ci` paradigm → `trunk-based` | H `9f9bf06`. Before: "integrate through a shared branch protected by continuous integration, staging hygiene, and explicit commit attribution". NOW ✔ keeps "Teams may integrate through a shared branch protected by continuous integration" and adds the principle "Shared state is earned". |
| | `boring-code-review` tactic → styleguide; `iterative-deepening-review` → `internal/tactics/tracker-backlog-iterative-deepening` | Ring calibration and examples kept ("widening", "older-than-month"). |
| | Paradigm reclassifications | H `a6e11d9` git-flow → procedure; `7174cc9` execution-lanes → toolguide; `b73432c` extract-then-publish folded into the minutes pipeline; `865f39c` red-main-release-discipline procedure → directive. |
| **Deliberately retired / not adopted** | UP directives never imported (for example 014 work-log creation, 015 store prompts, 024 self-observation protocol) | LED lists only import waves 1–2. Not importing them looks deliberate, but no rationale was recorded. Most would now conflict with DIRECTIVE_056 (no compliance artefacts). |
| **Accidentally lost or distorted** | (A) Lenient adherence | E.1. |
| | (B) Directive procedures extracted into procedure files | H `6aa70d9` (2026-11-06): "Turns the directives' inline `procedures` prose into standalone procedure artifacts … Thin procedures thickened with a method and a checkable exit". Procedures went from 23 to 89. The sampled extraction is faithful and even narrows the obligation: `term-interpretation-alignment` ✔ exit is "real ambiguity was settled by the requester". But "checkable exit" added recorded-artefact outcomes. `procedures/agent-self-declaration` (S) applies to any agent and demands a closing "constraint by constraint" confirmation, while its source DIRECTIVE_049 ✔ is `advisory` and scoped to specialist profiles. |
| | (C) Anti-pattern remedies moved into edge reasons | E.3. |
| | (D) Penguin-pattern "deterrents" never carried | LED `penguin-pragmatic-patterns/candidates/avoid-gold-plating.import.yaml` ✔ adaptation note: "Include the deterrents (long-term projects, safety-critical contexts) as step guards." `safe-to-fail-experiment.import.yaml` ✔: "Safety-critical and regulatory domains require simulation/sandbox adaptations — note in tactic guards." The shipped tactics at S0, S1 and NOW contain **none** of "safety-critical", "regulat", "sandbox", "long-term" or "deterr" ✔ (0 matches in each). These unfavourable circumstances were lost at adoption, not in later reorganisation. The PPP source text has since been read and confirms them (§CA.3). |
| | (E) Quantitative gate added beyond the import intent | NOW `foundation/tactics/avoid-gold-plating.tactic.yaml` ✔: "Proceed with the added complexity only if 5+ of these 7 apply: (1) Can you point to 3+ real instances …" and "Apply this gate to small additions too". LED's intent was "self-assessment questions". A count threshold turns judgement questions into a score. |
| **Continuity uncertain** | UP 023's "Should NOT ask" tier | Not in LED waves, with no current equivalent. This is relevant to DIRECTIVE_032's disproportion. |
| | DIRECTIVE_007 Trade-off Assessment Protocol | S0 `src/doctrine/directives/_proposed/007-trade-off-assessment-protocol.directive.yaml` ✔: "attributes and trade-offs are enumerated to the degree the decision warrants … over-elaborating it wastes capacity on gold-plating the analysis itself." LED named it the governing directive for avoid-gold-plating and safe-to-fail. It was removed with the curation pipeline (core `db451b8fe`, 2026-04-14, "Phase 1 excision …"). It is not in NOW. Whether the content was retired on purpose or dropped with the pipeline is **uncertain**. |
| | Provenance | LED stayed in core and was not carried to open-packs. Only 6 NOW files cite `sddevelopment`. The procedure `test-first-bug-fixing` replaced the attribution "Adapted from patterns.sddevelopment.be" with a LinkedIn article reference. |

### E.5 Contradictions and duplication

**Contradictions with current doctrine.**

- **The tasks step against DIRECTIVE_034.**
  - `foundation/missions/software-dev/steps/tasks.prompt.md:342` ✔: "**Tests remain optional**. Only include testing tasks/steps if the mission spec or user explicitly demands them."
  - `.../templates/tasks-template.md:10` ✔: "Only include explicit testing work when stakeholders request it."
  - DIRECTIVE_034 is `required` and is applied at implement and review. The plan omits the work
    that review then requires.
- **Rejection lane.**
  - `.../steps/review.guidelines.md:30` ✔: "move WP back to `planned`".
  - The review prompt and lifecycle (S) say `in_progress`.
- **Coverage as a target, against DIRECTIVE_056** ("Do not introduce tests solely to increase coverage, mutation scores …" ✔):
  - `foundation/procedures/test-and-typecheck-gate-run` ✔: "meet the repository coverage expectation for new code";
  - `testing/tactics/testing/test-minimisation` ✔: "Any removal that drops coverage below the baseline must be reconsidered";
  - `java/agent_profiles/java-jenny.agent.yaml:138` ✔: "typically ≥80%";
  - `javascript/agent_profiles/node-norris.agent.yaml` ✔: "full test coverage before handoff";
  - `internal/anti_patterns/uniform-standards-across-all-packages` ✔: ">=85%".
- **Mutation score as a target.** `testing/styleguides/mutation-aware-test-design.styleguide.yaml:79` ✔: "Any surviving mutant that is not annotated as equivalent must be killed by a new or strengthened test."
- **TDD stated as dogma.**
  - `foundation/tactics/testing/tdd-red-green-refactor` ✔: "so every line exists because a test asked for it".
  - `testing/procedures/test-first-bug-fixing` ✔: "no exceptions, even under time pressure".
  - Language profiles (S): "TDD red-green-refactor is the default implementation rhythm".
- **Mock spies.** `foundation/anti_patterns/assert-on-mock-interactions` ✔ is `severity: breaking` with the bad example `verify(repository, times(2)).save(any())`, a database seam. DIRECTIVE_054 ✔ allows a spy on an allow-listed seam to "assert what crossed the boundary".
- **Formatting preference against a styleguide.** The writing directive `ACTION_ITEM_ATTRIBUTION` ✔ (`required`) says "The em-dash separator (—) is canonical". That contradicts the `ai-writing-tells` styleguide (S) on em-dashes.

**Overlap and duplication.**

- **DIRECTIVE_040, 043 and 052.** Three framings of "a recurring defect class needs a structural response":
  - 052 ✔ (advisory) covers depth of diagnosis.
  - 043 ✔ fixes the mechanism: "for each identified recurrent defect class there exists a CI gate".
  - 040 ✔ prescribes the ceremony: "a parent issue with: a structural fix plan, a falsified-hypothesis catalog, a divergence matrix including dormant masks, and a bisection timeline".
- **DIRECTIVE_001 and 031.** Both forbid shared mutable state across boundaries ✔.
- **Change scope.** DIRECTIVE_024 and 025, `RECONCILE_CHANGE_SCOPE_TENSIONS` ✔ ("by design they are not fully compatible"), plus five tactics and procedures (S). Seven artefacts, one of which exists only to arbitrate between the others.
- **DIRECTIVE_051 paraphrases.** The supply-chain wording is paraphrased about 40 times across 9 profiles and 7 mission files (S). For example "an unexamined default is a gap, not a pass" recurs.
- **One-to-one directive/procedure pairs.** 024 ↔ `keep-change-local`, 033 ↔ targeted staging, 029 ↔ agent commit signing, 049 ↔ `agent-self-declaration` (drifted, see E.4 B).
- **Repeated mission-prompt blocks** (S). "Issue-Matrix Approval Heads-Up" appears in specify, plan, tasks and analyze. The "Governance Payload Contract" appears in both implement and review.
- **Anti-pattern clusters** (S):
  - implementation leakage, three times across foundation, writing and planning-analysis;
  - mocking, four (should hang off 054);
  - global mutable state, three;
  - triage-as-verdict, four.
- **"split-brain" with two meanings** (S). In `tactics/analysis/split-brain-authority-detection` it means distributed authority. In `canonical-source-unification` it means duplicated surfaces.

### E.6 Relation representations

There are two representations of relations:

- `foundation` and `writing` keep per-kind shards at the pack root (`foundation/directive.graph.yaml`, `tactic.graph.yaml`, …).
- The other 17 packs keep one `drg/fragment.yaml`, declared by `pack_drg:` in `pack.yaml` ✔.

They hold 2,657 and 5,681 lines respectively.

The relation vocabulary at NOW ✔, by edge count:

| Relation | Edges |
| --- | --- |
| `suggests` | 646 |
| `requires` | 506 |
| `scope` | 331 |
| `rejects` | 299 |
| `refines` | 26 |
| `instantiates` | 11 |
| `specializes_from` | 7 |
| `tension` | 6 |
| `reconciles_tension` | 6 |
| `enhances` | 5 |

Edges also carry 716 `reason` and 477 `when` fields. Much of the content's rationale and
conditional applicability lives in these edge fields (see §CA), so the intellectual content depends
on the graph representation.

At S1 some artefacts still carried inline `references:` lists with a `when:` per reference, for
example the `boring-code-review` tactic ✔, although core's README at S1 already described
relations as graph edges (core ADR 2026-07-26-1). The inline form has since gone.

### E.7 Integrity layers

There are four layers, each added for a stated reason:

1. Per-constituent `content_hash` plus `manifest_hash` in `pack-manifest.yaml` ✔.
2. A tree digest in `packs/<pack>.source.yaml` ✔. Its header says it is "not interchangeable with core's pin digests".
3. Release archives with `.sha256` (README ✔).
4. `charter.lock.yaml`, which pins the charter service.

Whether all four are still needed has not been shown. **Open question for maintainers.**

### E.8 Version coupling

- The six built-in member packs depend on each other at `==3.10.0` (15 ranges ✔).
- `built-in` runs its own 5.x line (`5.10.0` ✔).
- Every change restamps the set. 22 commits are titled "restamp", for example the baseline
  `f3349a7` "chore(landing): restamp to 3.10.0 / 5.10.0 after #364".
- Pack independence inside the built-in bundle is therefore nominal.
- Opt-in packs use open ranges, for example `'>=3.8,<4'`.

### E.9 Breaking restructurings

These are the commits with `!:` in open-packs H, all between 2026-11-05 and 2026-11-11:

| Date | Commit | Subject |
| --- | --- | --- |
| 11-05 | `dad323f` | feat(packs)!: strict pack composition, ending as-is CLI compatibility (#121) |
| 11-08 | `a6e11d9` | refactor(built-in)!: reclassify git-flow as a procedure |
| 11-08 | `9f9bf06` | refactor(built-in)!: fold shared-branch-ci into trunk-based |
| 11-08 | `7174cc9` | refactor(built-in)!: reclassify execution-lanes as a toolguide |
| 11-08 | `b73432c` | refactor(built-in)!: fold publish separation into minutes pipeline |
| 11-08 | `170dbc3` | refactor(spdd)!: move REASONS guidance into prompt fragments |
| 11-10 | `2459088` | feat(styleguides)!: adopt named principles |
| 11-11 | `91b603f` | feat(packs)!: split built-in into foundation, writing and nine opt-in bundles (#73) |
| 11-11 | `2d79563` | feat(packs)!: aggregate testing, refactoring, architecture and planning-analysis in built-in |
| 11-11 | `a0419d9` | feat(packs)!: bump dependants, align core bundle descriptors and add their manifests |

That is ten `!:` commits. The specialist record's "seven" counted only 11-05 to 11-08 plus the
split, so **ten is the correct count**.

Non-breaking reshapes add to the churn:
- the directive-procedure extraction (`6aa70d9`);
- the anti-pattern extraction (`a645ee6`);
- the mission tier reshaped at least three times, the latest being `86d9284` "one mission-type file per type".

In all, 69 commit subjects describe a split, fold, move, reclassification, extraction or rename.

### E.10 Foundation content against tool-specific material

**Coupling to Core in general packs.**
- In foundation, 71 of 279 files name `spec-kitty` commands, `kitty-specs` or `.kittify` ✔.
- Most frequent strings across all packs ✔:

| String | Occurrences |
| --- | --- |
| "spec-kitty charter context" | 98 |
| "kitty-specs/" | 72 |
| "spec-kitty agent tasks" | 57 |
| "spec-kitty agent mission" | 52 |
| "spec-kitty agent action" | 37 |
| `.kittify/charter/charter.md` | 15 |
| "spec-kitty consolidate" | 14 |

**Format features that serve Core's workflow rather than carry the content's meaning**
(foundation, NOW ✔):

- **Whole artefact kinds:**
  - `guards/*.guard.yaml` (`implemented_by: builtin:review-approved`, citing charter ADR-0054);
  - `lifecycles/work-package.lifecycle.yaml` (the lane state machine);
  - `missions/*/…mission-type.yaml`, with steps, `requires_substantive_spec`, `path_conventions` (`src/`, `tests/`) and `expected_output_artifacts` (including `runtime.charter-lint.decay` → `lint-report.json`);
  - `action.graph.yaml` (`action:plan/specify`, `generated_by: drg-migration-v1`);
  - step prompts and guidelines, and the spec/plan/tasks templates.
- **Fields:**
  - in `pack.yaml`: `fallback_profile`, `mutability_policy`, and `policy.yaml` locks;
  - in presets: `activated_mission_types`, `activated_routing_catalogs`;
  - in the routing catalog: model ids;
  - in agent profiles: `routing-priority`, `max-concurrent-tasks`, `mode-defaults`, `initialization-declaration`, and file patterns with `kitty-specs/**`;
  - DIRECTIVE_035's scope `change_mode: bulk_edit` with `occurrence_map.yaml`;
  - DIRECTIVE_028's validation file `.kittify/memory/available_tooling.md`.
- **Spec Kitty process content in foundation, a pack offered as general** (S):
  - directives 044 ✔ ("No agent may copy a spec, plan, or tasks artifact from kitty-specs/"), 045 and 053;
  - tactics and procedures `lane-recovery`, `op-or-mission-*`, `post-merge-arch-gate-adjudication` and `wp-prompt-readiness-review`;
  - toolguides `execution-lanes` and `powershell-syntax`;
  - issue numbers inside prompts ("issue #765", "#3469").
- **One-team content in the general writing pack** (S). The meeting-minutes pipeline
  (`MINUTES_STAND_ALONE` ✔, `ACTION_ITEM_ATTRIBUTION` ✔, `minutes-mahad`) is scoped to a single
  agent persona.

**Carries meaning and should stay portable:**
- directive intent, scope, integrity rules, validation criteria and allowances;
- tactic steps and `failure_modes`;
- paradigm principles;
- anti-pattern examples;
- glossary terms;
- edge `reason` and `when` prose.

**Also a consumer constraint carried into the provider.** `scripts/ci/check_vocabulary.py` ✔
enforces core's retired-name rules ("Keep the rules in step with core's guards"). It is cheap and
may protect adopters, but it is the kind of transfer commission §2.3 asks to scrutinise.

### E.11 Findings from the first content review (2026-12-12, NOW)

- **Force calibration.**
  - 47 of 63 directives are `required`.
  - Directives whose content is a preference, a persona or a heuristic:
    - DIRECTIVE_039 ✔: "Strong typing is a requirement on all projects"; "Treat all generated code as a living thing … you can also cause it pain"; "Your code will be reviewed by the meanest, most inconsiderate QA agent".
    - DIRECTIVE_032 (see E.4).
    - `CAVE_001`, a voice.
    - DIRECTIVE_046's linear-history and rebase requirement.
    - DIRECTIVE_033, which bans `git add -A` as a mechanism rather than stating the guarantee that only deliverables are staged.
  - In WF terms, these are preferences (and values) written as obligations. WF records "Preference … None. Presets carry no settings".
- **Activation is not applicability.**
  - `packs/built-in/presets/default.yaml` ✔: "Every built-in artifact is effective". DIRECTIVE_039 (situational by its own text) and DIRECTIVE_055 (a product-family build-identity API contract, 28 lines) are therefore in force for every default adopter.
  - `minimal.yaml` ✔ activates DIRECTIVE_001, 010, 024, 028 and 030 and the tactic `acceptance-test-first`. It leaves out DIRECTIVE_056 (which claims to prevail), 050 (credentials) and 051 (supply chain).
- **DIRECTIVE_056 residue.** See the coverage, mutation and TDD items in E.5. DIRECTIVE_056's own precedence clause, "Where other doctrine contradicts it, this directive prevails" ✔, resolves conflicts at runtime but leaves the contradicting text in place.
- **Proxy ceremony.**
  - `review.prompt.md` §4a (S): a pass/fail table of about 15 items per work package, and "A FAIL on any item blocks approval" ✔.
  - `tasks.prompt.md` ✔: "If any WP >700 lines: **STOP and split it**" and "happy agents".
  - `frozen-baseline-shrink-only-ratchet` ✔: "MUST shrink by >= 2 entries per major release".
  - DIRECTIVE_035 ✔: "The occurrence map covers at least 3 distinct categories".
  - DIRECTIVE_040 (see E.5).
  - QA_001 ✔ cites "after Step 3 only", but no Step 3 exists.
- **Keep.**
  - Directives: DIRECTIVE_056, 054 (an exhaustive allow-list: "The allow-list permits a substitute; it never requires one" ✔), 034, 050, 051 (a threat-class model, not a denylist), the 018/048 write/read boundary, 041, `DISCIPLINED_REFACTORING`, and 053 (real allowances).
  - Other packs: the event-driven `EVD_001…006`, QA_003 and QA_008.
  - Tactics and procedures: `acceptance-criteria-non-vacuity`, `failing-test-triage` and `adversarial-squad-deployment` ("Optional … it does not gate" (S)).
  - Mission steps: the scope-proportionality tiers in `specify.prompt.md` (S).
  - The routing catalog ✔: "Task-fit scores are editorial judgment, not benchmarked."

### E.12 Counterexamples that challenged the hypotheses

1. **Content loss is largely not borne out.** No directive was lost. Every removal traces to a
   stated fold or reclassification, and the sampled folds kept their substance (E.4).
2. **The strongest normative problems are upstream, not reorganisation damage.** DIRECTIVE_032's
   force is faithful to UP 038. UP 017 TDD was stricter than DIRECTIVE_034 is today.
3. **Some changes moved force downward and improved proportionality:** 025 and 034 (E.2), and the
   056 fold.
4. **`required` did not inflate over time.** Its share dropped from 89% to 75% (E.2).
5. **One extraction narrowed an obligation instead of widening it:** the `term-interpretation-alignment` exit "real ambiguity" (E.4 B).
6. **Distortions concentrate at three mechanical transitions**, not in editorial revision:
   - the schema introduction (S0, E.1 and E.2);
   - bulk extractions (`6aa70d9`, `a645ee6`);
   - adoption from external sources (E.4 D and E).

### CA. Contextual applicability: existing findings (Part 1 and Part 3 §5)

This section is drawn from existing findings, plus one targeted comparison against the Pragmatic
Penguin Patterns source (§CA.3), made once the site became reachable.

#### CA.1 Examples in current and historical artefacts

**Favourable and unfavourable circumstances, written as allowances or scope exclusions:**
- DIRECTIVE_024 ✔ allowance: "Preparatory cleanup may extend beyond the immediate target diff when it removes failing-test noise or existing local breakage … applies only when the extra cleanup is proportional, directly connected to the target behavior, and documented."
- `DISCIPLINED_REFACTORING` ✔: "On a throwaway spike or exploratory branch whose output will be discarded, the small-step discipline may be relaxed".
- DIRECTIVE_043 ✔ scope: "Does not apply to one-off mistakes that have a clear root cause unrelated to a missing structural constraint."
- DIRECTIVE_052 ✔ scope: "It does not apply to greenfield feature work with no defect under repair".
- DIRECTIVE_053 ✔: "A trivial edit made when nobody has asked for Spec Kitty involvement may skip both units."

**Applicability written into purpose prose:**
- `testing/tactics/testing/bdd-scenario-formulation` ✔: "Apply when: a feature or business rule is being defined and stakeholders are available … Not applicable: implementation-only tasks with no behavioral ambiguity, purely technical refactoring, or when behavior is already unambiguously specified."
- Only 13 files in all packs use phrasing like "Apply when", "Not applicable" or "Do not use when" ✔.

**Selection conditions written as prose:**
- DIRECTIVE_039 ✔: "Select this directive when the user names Lynn Cole's rules or expresses concern that coding agents produce excessive, bloated … code."
- UP 036 ✔: "**Applies To:** All agents (especially coding and documentation agents)".
- UP 023 ✔: the MUST / MAY / Should-NOT tiers (E.1).

**Conditional relations on graph edges** (`when`, 477 edges ✔):
- `tactic:acceptance-test-first` `suggests` `tdd-red-green-refactor` "when: After the acceptance test fails for the right reason, drive implementation detail with red-green cycles".
- `tactic:adr-drafting-workflow` `suggests` `premortem-risk-identification` "when: Decision has high impact or limited reversibility."

**Rationale and trade-offs:**
- Paradigm principles with a reason, for example `trunk-based` ✔: "Small changes — A small change is easier to review, verify and undo."
- `rejects` edge reasons (E.3).
- `tension` edges ✔ (6), for example: "Change locality keeps opportunistic cleanup out of functional work, while point-cut triage folds debt matching the mission's domain into its scope."
- The avoid-gold-plating reversibility step ✔: "For changes that calcify quickly (public API, database schema, wire format), a small upfront investment may be justified despite current absence of need." This is an enabling force for doing more up front, and it was kept.

**Disadvantages and misapplication.** Tactic `failure_modes` (present on 101 of 148 tactics ✔).
For example, S1 `bug-fixing-checklist`: "Writing the test after the fix — tests written after a
passing fix are confirmation tests, not regression tests".

**Calibration and uncertainty stated honestly:**
- S1 `iterative-deepening-review` ✔: "a starting calibration, not a fixed law".
- The routing catalog ✔: "editorial judgment, not benchmarked".

**Lost or never carried:**
- The PPP deterrents (safety-critical, long-term, regulatory) for avoid-gold-plating and safe-to-fail (E.4 D).
- UP 020's requester-set strictness (E.1).
- UP 023's "Should NOT ask" tier (E.4).
- DIRECTIVE_007's proportionality clause for trade-off analysis (E.4).

#### CA.2 Where the current format can and cannot carry these

| Aspect (Architect's distinction) | Carrier today (NOW ✔) | Gap observed |
| --- | --- | --- |
| **Relevance to the current activity** | Edge `scope` (331); action and mission-step bindings; `applies_to_languages` on 9 styleguides | Tied to Core's action and step vocabulary (E.10). There is no structured description of the environment beyond language. |
| **Suitability under circumstances** (favourable and unfavourable, enabling and resisting forces) | Directive `scope` prose, `explicit_allowances`, edge `when`, purpose prose | No dedicated field. Mostly prose that activation ignores (039 is in force through `default` despite its "select when"). The only structured form is the edge `when`, which conditions the relation, not the artefact. |
| **Intended benefits and disadvantages** | Directive `intent`; paradigm principles; tactic `failure_modes`; anti-pattern `bad_example` / `good_example` | Procedures have no failure-mode field. Anti-patterns have no remedy field (E.3). Benefits are rarely stated as such. |
| **Rationale and trade-offs** | Edge `reason` (716); `tension` / `reconciles_tension` edges; prose | Rationale sits in the graph rather than the artefact (E.3, E.6). The trade-off directive was never shipped (DIRECTIVE_007). |
| **Normative force** | Directive `enforcement` only (a three-value default; the charter overrides it per ADR 2026-11-18-1) | No force field on tactics, procedures, styleguides, profiles or prompts, so force lives in prose ("MUST", "blocks approval"). Importance and consequence of deviation are merged (DIRECTIVE_056: "Distinguish the importance of an expectation from the appropriate consequence of deviation" ✔). |
| **Authorised contextual preferences** | None (WF: "Presets carry no settings") | UP 020 had requester-set strictness. The current format has no equivalent. Authors compensate with `required` plus prose (E.2). |
| **Mechanical enforcement** | Guards (`implemented_by: builtin:*`); `policy.yaml` locks; preset `must_have` (none used in built-in presets ✔); CI gates prescribed in content (043) | Guards are Core workflow semantics (E.10). Content sometimes prescribes enforcement mechanisms itself (043 "there exists a CI gate"), which DIRECTIVE_056 cautions against ("Do not introduce additional enforcement merely because an expectation exists" ✔). |

**Interpretation, for [the Architect's delegate]'s scoping and not a proposal.** The hypothesis that contextual
applicability is "absent, insufficiently represented or insufficiently exposed" is **partly
supported**:

- **Represented, not exposed.** Material exists in prose, allowances, edge `when`/`reason` and
  `failure_modes`, but in no form that deterministic resolution can use beyond the edge `when`.
- **Not represented at all.** Some was never carried: the PPP deterrents and the UP 023 and 020
  calibration.
- **Exposed but conflated.** Normative force is merged with importance, and an authorised
  preference has no carrier.

Under the Architect's ruling that Charter is purely deterministic, the prose-carried suitability
material can only inform actors' judgement. It cannot be resolved by Charter unless it is made
explicit as applicability conditions. Doing that is a design question (D-C), and nothing here
recommends a schema.

#### CA.3 Pragmatic Penguin Patterns compared with the derived open-packs artefacts

**Source.** `sddevelopment-be/penguin-pragmatic-patterns@fbffe04`, published at
`https://patterns.sddevelopment.be/` (HTTP 200 once allowed). Of its 132 content pages, 37 are
under `content/practices/`.

**The PPP form.** The practice archetype (`archetypes/practice.md` ✔) prescribes these sections:

- Context
- Problem statement
- Intent
- **Contextual forces**, split into **Enablers** ("Contextual factors that increase the viability of implementing the pattern") and **Deterrents** ("Contextual factors that decrease the viability …")
- Solution
- **Rationale**
- **Consequences** ("highlight potential unintended effects")
- Examples

Most practices also carry **Mitigation strategies** and **Criticism & Clarifications**. Of the 36
practices other than the index and the template:
- all 36 have both Enablers and Deterrents;
- 32 have Rationale;
- 34 have Consequences (✔, by section heading).

This is close to the Architect's Part 1 list: favourable and unfavourable circumstances,
enabling and resisting forces, benefits and disadvantages, rationale and trade-offs.

**Comparison method.** Each PPP practice with an identifiable open-packs counterpart was paired
with it. Pairs come from LED `resulting_artifacts`/`adaptation`, or are matched by name and marked
"name". For each pair the counterpart's fields were listed, and it was searched for the PPP
deterrent and consequence vocabulary and for any citation of PPP.

| PPP practice (Enablers / Deterrents / Consequences, as bullet counts) | Open-packs artefact (NOW `f3349a7`) | Mapping | Fields | Forces carried? |
| --- | --- | --- | --- | --- |
| `avoid_gold_plating` (4/4/4) | `foundation/tactics/avoid-gold-plating.tactic.yaml` | LED | purpose, steps, failure_modes (1) | **Partly, one deterrent only.** The step "Assess reversibility … For changes that calcify quickly (public API, database schema, wire format), a small upfront investment may be justified" echoes "Future-Proofing Needed". Absent: "Long-Term Projects", "High-Complexity Systems", "Unclear Requirements"; all 4 enablers; all 4 consequences (technical debt, team demotivation …); "Criticism & Clarifications" ("Teams in safety-critical or highly regulated domains may need more upfront investment"). |
| `safe_to_fail` (5/4/5) | `foundation/tactics/analysis/safe-to-fail-experiment.tactic.yaml` | LED | purpose, steps | **No.** The guardrails are kept ("'Safe to fail' does not mean no accountability"). Absent: the deterrents (for example "Environment prioritizes optics over results, punishing failure"; "Presence of an expert …"), the consequences ("Psychological Impact of Repeated Failures" …) and the safety-critical/regulatory clarification. |
| `easy_to_change` (4/4/4) | `foundation/tactics/easy-to-change.tactic.yaml` | LED | purpose, steps | **No.** Absent: the deterrents ("Legacy monoliths with deep coupling …", "Teams measured purely on feature output …", "High regulatory friction …") and the enablers ("A culture that budgets for refactoring …"). |
| `AMMERSE_impact_analysis` (4/4/3) | `architecture/tactics/analysis/ammerse-impact-analysis.tactic.yaml` | LED | purpose, steps | No circumstance or consequence vocabulary found. |
| `how_do_we_make_this_fail` (4/2/3) | `foundation/tactics/analysis/premortem-risk-identification.tactic.yaml` | LED | purpose, steps | No circumstance or consequence vocabulary found. |
| `do_the_important_things` (4/4/5) | `foundation/tactics/eisenhower-prioritisation.tactic.yaml` | LED | purpose, steps | **One guard kept** ("Do not adopt someone else's importance framing as your own", as LED asked). The circumstances are absent. |
| `quad_A_test_structure` (3/3/3) | `testing/styleguides/quadruple-a-test-format.styleguide.yaml` | name | principles, patterns | **No.** Absent: the deterrents ("Legacy tests rely on complex shared state …", "The runtime heavily penalises repeated setup or teardown …"). |
| `define_test_boundaries` (6/7/6) | `foundation/tactics/testing/test-boundaries-by-responsibility.tactic.yaml` | name (LED shows it came via the quickstart import) | purpose, steps, failure_modes (5) | **No** circumstances. Absent: the deterrents ("Unstructured or monolithic system architecture", "High reliance on external services … with limited internal functionality"). Its failure_modes describe misapplication, not PPP's consequences (not compared item by item). |
| `fail_fast` (5/5/6) | `foundation/tactics/input-validation-fail-fast.tactic.yaml` | name | purpose, steps, failure_modes (5) | No circumstance vocabulary found. |
| `traceable_decisions` (6/6/–) | `foundation/tactics/communication/traceable-decisions.tactic.yaml` | name | purpose, steps, failure_modes (3) | No circumstance vocabulary found. |

**Observations, all ✔ at NOW `f3349a7`:**

1. **Enablers and deterrents.** In all ten pairs, no counterpart carries PPP's Enablers or
   Deterrents as such. One deterrent survives as a step (avoid-gold-plating, reversibility). One
   guard survives (eisenhower).
2. **Consequences and mitigations.** These, the PPP's statement of disadvantages and unintended
   effects, were not carried as such. `failure_modes` exist on three counterparts, but they
   describe *misapplying the tactic*, not the *consequences of applying it well*. The tactic schema
   has no field for consequences, and none for favourable or unfavourable circumstances (§CA.2).
3. **Citations.** None of the ten counterparts cites PPP or `sddevelopment`. The six NOW files that
   do cite `sddevelopment` are different artefacts.
4. **Where the loss happened.** The PPP deterrents were already absent in S0 and S1 (E.4 D), so
   they were lost **at adoption**, not by later reorganisation. LED shows the adopters meant to
   keep some of them ("Include the deterrents … as step guards").
5. **Counter-evidence.** PPP's *Solution* content is generally well represented as tactic
   `steps`, sometimes with better worked examples (for example the safe-to-fail hypothesis
   examples). The loss is specific to environmental forces, consequences and clarifications,
   not to the method.
6. **Unmatched practices.** PPP practices with no counterpart found by name or LED include
   `target_audience_personas` (writing has persona-oriented directives and styleguides; not
   compared) and `keep_a_changelog`.

**Interpretation, under the Architect's distinctions.** PPP expresses the **suitability** of a
practice under circumstances, as enabling and resisting forces, plus its **benefits and
disadvantages** (rationale, consequences). It deliberately says nothing about obligation: a
deterrent "decrease[s] the viability", which is not a prohibition. The derived artefacts keep the
**method** and drop the **suitability** material. Meanwhile some acquired **normative force** or
quantitative gates that PPP does not have (avoid-gold-plating's "5+ of these 7 … Apply this gate
to small additions too"). That reverses the Architect's ordering: suitability was lost, and
obligation was added.

Because Charter is deterministic, PPP-style suitability material would serve actors' judgement
(an offering to discover and assess), not Charter resolution, unless parts of it are made explicit
as applicability conditions. **The hypothesis in Part 3 §5 is supported for the matched set:**
this material is absent from the current offering. Whether to carry it, and in what form, is left
to [the Architect's delegate]'s scoping (D-C). No schema is proposed here.

### Outstanding questions

Questions answerable from existing evidence, which maintainers can check:
- **(a)** Were UP 014, 015 and 024 and DIRECTIVE_007 retired deliberately?
- **(b)** Do all four integrity layers still have a consumer?
- **(c)** How many of the 131 remedy-less anti-patterns carry their remedy in an edge reason?

Questions that need new access or research:
- **(d)** ~~What the PPP articles say about forces and circumstances.~~ Answered for the matched set in §CA.3. Not yet checked: the PPP *concepts* and *pillars*, and whether anything in open-packs maps to the PPP practices that have no counterpart.
- **(e)** Whether core's id-retirement migration preserved meaning for adopters. This needs that migration read.
- **(f)** Who owns retirement and rename history as a guarantee to adopters: the content
  publisher, Charter or the consumer. This connects to D-M.

---

# Part F — by [the design session]

## Section F — Architectural alternatives and decision support ([the design session])

> [!WARNING]
> **Candidate design and advice by one agent session. Nothing in this
> section is ratified architecture, an authorised decision or a plan.**
> Recommended routes, adoption alternatives and undertakings are
> recommendations only. The single exception is stated in
> [F.1](#f1-direction-received-on-12-december-2026-and-the-status-of-each-decision):
> what the Architect directed on 12 December 2026, which is quoted and not
> interpreted. Statements about existing software are evidence at pinned
> revisions, never intended architecture. Nothing was executed.

### F.0 How to read this section

**What it is.** A self-contained copy of the decision support prepared by
the session "[the design session]" on Wayfinder branch
`claude/wayfarer-charter-openpacks` (pages 1 to 9 under
`docs/research/wayfarer-charter-open-packs/`), assembled for a reader who
cannot open that branch. It is section F of the consolidated research
transfer asked for in the operator instructions of 12 December 2026,
batch 2, Part 3, section 4. No new research was done for it.

**How it was assembled.** F.1 and F.2 are new. F.3 to F.11 reproduce the
earlier pages in full, with headings renumbered and links to sibling
pages turned into plain text. Links to Wayfinder's reference pages point
at `main` at `5722e8f`. Where a later page amended an earlier one, both
are kept and the amendment is in F.9; F.1 and F.2 say which reading is
current.

**Standing of statements.** As in the source pages: **Observation** (read
from a source that is named), **Interpretation** (this session's
reading), **Hypothesis** (untested), **Recommendation** (advice).
**Decided** marks the Architect's direction as the Wayfinder reference
records it; **Candidate** marks a proposal. Everything not marked Decided
is Candidate.

**Revisions.** Wayfinder `main` at `5722e8f`; `spec-kitty-charter` `main`
at `914d0e6`; `spec-kitty-open-packs` `main` at `f3349a7`. Core was not
read; rows about it rest on Hidden Treasure (Core `b7b31eceeb`) and on
relays (Core `c38b45f`).

**Limits of independence.** One agent session with three briefed
sub-surveys. The two specialist sessions that challenged it were started
by the same dispatcher. No human and no independent reviewer has read
these pages. Findings marked *relayed* reached this session as dispatcher
messages and were not read at their source.

**Where the reproduced text says "page n".** The pages are those of the
[the design session] branch. Their content is here as follows.

| The text says | Find it in |
|---|---|
| page 1 | F.10 |
| page 2 | F.8 |
| page 3 | F.6.1 and F.6.2 |
| page 4 | F.6.3, and F.10 for its peer findings |
| page 5 | F.3 |
| page 6 | F.4 |
| page 7 | F.5 |
| page 8 | F.6.4 and F.7 |
| page 9 | F.9, F.6.5 and the end of F.7 |

**Identifiers used throughout.**

| Prefix | Means | Defined in |
|---|---|---|
| B- | A statement of the Wayfinder baseline | F.10 |
| C-, P- | An observation of Charter, of Open Packs, at the pinned revisions | F.10 |
| N- | A finding relayed from a peer session (first round) | F.10 |
| S- | A challenge from a specialist (second round) | F.9 |
| R1 to R8 | The eight responsibilities | F.3 |
| K-1 to K-7 | The seven collaborations | F.3 |
| W-1 to W-7 | Candidate exchanges added by this design | F.3 |
| WG-1 to WG-10 | Candidate guarantees | F.3 |
| X-nn | An exchange of the Wayfinder collaboration catalogue | The reference |
| A-, B-nn (assessment), X-n (Core rows) | Assessment rows for Charter, Open Packs, Core | F.4 |
| AA-1 to AA-6 | Adoption alternatives | F.5, F.9 |
| D-A to D-M | Decisions referred to the Architect | F.6 |
| U-1 to U-8 | Recommended undertakings | F.7 |
| Q-1 to Q-10; routes A, B, C | First-pass design questions and routes | F.8 |

Two prefixes are used twice in the source pages and are kept as written:
`B-` is a baseline statement in F.10 and an Open Packs assessment row in
F.4; `X-` followed by two digits is a catalogue exchange, and `X-1` to
`X-10` are the Core rows of F.4.

### F.1 Direction received on 12 December 2026, and the status of each decision

**Source.** Operator instructions of 12 December 2026 (batch 2), given by
the Architect via [the Architect's delegate] in the dispatcher session; read by this session in
full on Wayfinder branch `claude/confident-sagan-5q30br` at `bfcd55e`,
`dispatch/2026-12-12-operator-instructions-batch-2.md`. Quotations below
are from that file. It is not yet a source record on `main`.

**What was directed that bears on this section** (quoted):

- "The Architect confirms that Charter shall remain a purely deterministic
  service. It shall not contain an AI or reasoning component responsible
  for interpreting environmental forces, determining practical suitability
  or exercising judgement."
- Charter "may provide: Intellectual offerings and their relationships.
  Deterministic graph traversal and resolution. Explicit applicability
  conditions. Established selections and obligations. Structured
  information supporting assessment. Deterministic calculations and
  constraint evaluation."
- "Actors, whether human or agent, remain responsible for interpreting the
  circumstances, assessing applicability and suitability where judgement
  is required, and deciding which approaches to use within their delegated
  authority."
- "Applicability and suitability are distinct concepts. Suitability does
  not imply obligation." Also: "Unfavourable circumstances do not
  automatically imply prohibition. Recommendations do not independently
  confer authority."
- "Independent Charter deployment is endorsed. The deployer should
  determine the service lifecycle. Core-managed startup may remain a
  supported deployment arrangement, but must not be an architectural
  prerequisite."
- "The following remain open for further design: D-A: semantic
  collaboration contracts. D-C: normative force, contextual preferences
  and requester discretion. D-M: ownership and portability of intellectual
  workflow artefacts. Selection of the initial integration responsibility
  and transitional activation arrangement. Selection of the first
  dedicated non-software consumer."
- "The COBOL-to-Java migration book discussed with [the Architect's delegate] will serve as a
  representative mixed-domain collaboration scenario."
- "Do not assume that the tool consuming an intellectual artefact must own
  or publish that artefact."
- "Use environmental forces rather than the overloaded, unqualified term
  'context' in emerging domain designs."
- "Proceed with: U-1: Open-Packs intellectual content improvements" and
  "Charter #127: removal of incidental Core-specific request assumptions,
  subject to compatibility assessment". "For U-1, clarify purpose,
  intended importance, applicability and rationale. Do not introduce a new
  normative schema, mechanically downgrade existing requirements or
  silently change established obligations."
- "No change to the 4.0/5.0 release planning is authorised."

**Status of the thirteen decisions after that direction.** The second
column is this session's reading of the status and is not itself a
ruling.

| | Decision | Status on 12 December 2026 | Note |
|---|---|---|---|
| D-A | What the intended Charter contract is | **Open**, named as open ("semantic collaboration contracts") | |
| D-B | Whether a recipe may be the required address of "what applies" | **Open**; not addressed by name | Part of the contracts D-A concerns |
| D-C | Where force comes from (as amended: three statements) | **Open**, named as open ("normative force, contextual preferences and requester discretion") | The amended form in F.9 is the current one |
| D-D | Whether an item may declare its own precedence | **Open**; not addressed | |
| D-E | Which environmental forces Charter combines, for now | **Open**; not addressed | |
| D-F | Selected, in force, and whose decision | **Open**; not addressed by name | Bears on "transitional activation arrangement" |
| D-G | The first Charter outside software, and the first consumer | **Open in part.** The representative scenario is named (the COBOL-to-Java migration book, mixed-domain). "Selection of the first dedicated non-software consumer" remains open | This session's D-G spoke of a case "outside software"; the named scenario is mixed-domain, which is a different and legitimate choice |
| D-H | Which is the centre: service, answer or catalogue | **Open**; not addressed | |
| D-I | Revision uptake | **Open**; not addressed | |
| D-J | Standalone use as an intended arrangement | **Decided by the Architect**, in the words quoted above | Matches this session's recommendation and assessment row A-16. The deployer decides the lifecycle; core-managed startup is supported and is not a prerequisite |
| D-K | Consumer mechanisms named in the provider's contract | **Open** as a decision. Bounded engineering on one part is authorised (Charter #127, "subject to compatibility assessment") | |
| D-L | The shape of adoption for existing work | **Open**, named as open ("initial integration responsibility and transitional activation arrangement") | AA-6 in F.9 is the alternative closest to that wording |
| D-M | Workflow definitions and practices | **Open**, named as open ("ownership and portability of intellectual workflow artefacts") | This session's recommendation needs correcting: see F.2, conflict 3 |

Of the undertakings, **U-1 is authorised** in a narrower form than this
session wrote it (see F.2, conflict 4). No other undertaking in F.7 is
authorised by that instruction. The instruction also says: "Do not
initiate the proposed additional architectural research strands until
[the Architect's delegate] has reviewed the consolidated report and selected the next
commissions."

### F.2 Mapping to the sense-making model and to the deterministic boundary

This subsection is new. It compares the design in F.3 to F.9 with three
things received on 12 December: the Architect's Sense-making meta model
(image `dispatch/assets/sense-making-meta-model-original.webp` on the
same branch), [the Architect's delegate]'s derived Charter assessment model (a screenshot,
captioned "candidate design, informed by the Architect's sense-making
meta model" and described by [the Architect's delegate] as "a subordinate model explaining how
Charter can assist judgement"), and the direction quoted in F.1. The
descriptions of the two diagrams are this session's reading of the
images; the images are the source.

#### F.2.1 The Architect's sense-making meta model, and where this design sits in it

As drawn: three primary drivers, **Current Context** (personal situation,
internal, external), **Values** (societal, organisational, personal;
mutable, learned, contextual) and **Axioms & Fundamental Laws**
(principles, forces; immutable, discovered, universal). Values and Axioms
are *reflected in* **Creeds** (concepts, tenets). Creeds *drive*
**Behaviours** (guidelines, practices, procedures); Values *drive* them,
Current Context *influences* them and Axioms *constrain* them. Behaviours
*influence* **Effects**; Current Context *drives* Effects and Axioms
*determine* them.

| Element of the model | In this design | Fit |
|---|---|---|
| Behaviours: guidelines, practices, procedures | The material (R1): what authors write and maintain | Direct. This is what an offering holds |
| Current Context | The statement W-1 that an asker makes about the work; the "context" in which something is in force (R5) | Present, under the wrong word. See terminology below |
| Values | Not modelled. Page 5 left values and creeds out because "no collaboration above needed them" | **A gap.** In the model Values are a primary driver of Behaviours. A design of establishment (K-2) that omits them omits one of three drivers |
| Creeds | Not modelled; Charter has them decided and unbuilt (C-16, A-20 "no verdict") | **A gap**, same cause |
| Axioms & Fundamental Laws (principles, forces) | Not distinguished. Paradigms and principles are treated as content like any other | **A gap.** The model separates what is immutable and discovered from what is learned and contextual; this design gives both the same standing and the same force model |
| Effects | A performer's report and evidence (R8); "intended benefit" as something an author states (K-1) | Partial. The design carries intended benefit; it has no place for observed effects feeding back, except "observed conduct as evidence for reassessment" |
| "influence", "constrain", "drive", "determine" as different relations | One relation: an item "applies", with a force | **A simplification to revisit.** The model distinguishes constraint from influence at its root; this design distinguishes them only by a force value |

#### F.2.2 [the Architect's delegate]'s derived assessment model, and where this design sits in it

As drawn: **Environmental forces** (circumstances, enabling forces,
resisting forces), **Values** (desired qualities, preferences,
trade-offs) and **Artefact relationships** (dependencies,
complementarity, tensions) feed an **Informed assessment**
(applicability, suitability, benefits, costs). That feeds
**Establishment** ("What should we adopt?") and **Operational
resolution** ("How should we proceed?"), which together yield
**Established authority and obligations**.

| Element | In this design | Fit |
|---|---|---|
| Environmental forces | W-1, the statement of circumstances; authored applicability (B-4) | Present as *circumstances* only. **Enabling and resisting forces are absent** from W-1 and from what K-1 asks material to say |
| Values: desired qualities, preferences, trade-offs | The requester's strictness and the missing carrier for a preference (F.9, section 3); otherwise absent | Partial |
| Artefact relationships: dependencies, complementarity, tensions | Requires, suggests and tension relations; WG-5 | Present |
| Informed assessment: applicability, suitability, benefits, costs | Not a step in this design. Applicability is evaluated by resolution; suitability, benefits and costs appear only as things material should say (K-1) | **The main structural difference.** In the model, assessment is an actor's act that sits between the inputs and both establishment and resolution. This design has no such act and lets "resolution" stand in for part of it. See conflict 1 |
| Establishment: "What should we adopt?" | K-2; R4 and R5 | Direct |
| Operational resolution: "How should we proceed?" | K-3; R6; the reference's "operational selection" | Direct, with the qualification of conflict 1 |
| Established authority and obligations | The record of activations with W-2 (force, basis); WG-3 | Direct |

#### F.2.3 Against the deterministic boundary: what conforms

**Interpretation.** Most of the design already keeps judgement with
actors.

- R6 "answers; it never decides" and "decides nothing about the work".
- R3 and R4 are actors' acts. R5 is an authority holder's decision.
- W-1: the asker states the circumstances. Nothing in the design has
  Charter observe or infer them.
- *Not established* (K-4) is a deterministic outcome of two binding items
  that cannot both be met; who resolves it is a person.
- The three statements about force (F.9, section 3) are all statements by
  people: author, adopter, requester.
- The Charter specialist's finding that resolution is a pure function of
  its inputs (F.9, section 2) is evidence that the existing realisation is
  deterministic in the sense directed.
- D-J and assessment row A-16 match the direction on deployment.

#### F.2.4 Conflicts and corrections

Each is a place where the pages reproduced below say something the
direction of 12 December does not permit, or blur a distinction it asks
to be kept. The pages are left as written; these corrections are this
session's current view.

**Conflict 1. Charter appears to judge suitability in K-2, and in three
exchanges this design reused.** K-2's diagram has whoever selects ask
resolution "which ways of working suit this context?" and receive "a
candidate, alternatives, tensions" as advice. That uses the Wayfinder
reference's own Candidate exchanges X-42 ("Which ways of working suit
this context?"), X-37 (a candidate Charter "with rationale, alternatives,
conflicts") and X-38 ("Which applicable approaches suit the situation,
and why, with trade-offs"). As worded, each has the Charter domain
determining suitability.
*Correction.* Under the direction, Charter may return structured
information supporting assessment: the offering's artefacts, their
authored favourable and unfavourable circumstances, enabling and
resisting forces, benefits, costs and relationships; the deterministic
consequences of a proposed selection (W-3: what it would bring into
force, what it requires, which authored tensions it contains); and the
evaluation of explicit applicability conditions against circumstances
the actor states. The actor assesses suitability and proposes the
candidate. "Advice" in K-2 and R6's "decision support" should be read in
that sense only. The same reading is needed for X-37, X-38 and X-42 on
the reference's Charter domain page, which is a matter for Wayfinder's
curator and the Architect, not for this section.

**Conflict 2. Applicability and suitability are not kept apart.** The
pages use "applies", "applicability", "the circumstances it is written
for" and "when it fits" for two things. K-1 asks material to state "the
circumstances it is written for and those it is not"; B-4, Q-1 b, Q-7 and
W-1 then treat that as an input to narrowing the answer.
*Correction.* Two things, with different treatment.
*Applicability*: whether an artefact is relevant to this activity, by
explicit conditions that can be evaluated deterministically against
stated circumstances. It may narrow the answer.
*Suitability*: whether using it here is a good idea, given favourable and
unfavourable circumstances, enabling and resisting forces, benefits and
costs. It is authored as information, travels with the item, and is
judged by the actor. It never removes an item from an answer and never
adds force: "Suitability does not imply obligation", "Unfavourable
circumstances do not automatically imply prohibition". WG-4 should then
read: each item carries its source, its force here, why it is applicable,
and the authored suitability information, undecided.

**Conflict 3. D-M's recommendation assumes the consuming tool owns its
workflow artefacts.** F.9, section 4 says the definition by which one
tool follows a recipe "is authored by whoever maintains that capability",
and D-M's recommended alternative makes it "the coordinating
capability's". The direction says: "Do not assume that the tool consuming
an intellectual artefact must own or publish that artefact", and names
D-M as "ownership and portability of intellectual workflow artefacts".
*Correction.* D-M separates into three questions that the recommendation
ran together: (i) whose *meanings* the states, guards and steps are (the
recommendation that the Charter domain does not define one interpreter's
lifecycle can stand); (ii) who *authors and publishes* such an artefact
(open: it may be anyone, including a third party, and need not be the
consuming tool); (iii) whether it is *portable* between interpreters
(open, and not considered by this session at all). The recommendation
should be read as bearing on (i) only.

**Conflict 4. U-1 as written goes beyond what was authorised.** F.7's U-1
includes "reviewing declared adherence against what each author means",
and F.8's Q-7 a says "preferences become `advisory`". The authorisation
says: "clarify purpose, intended importance, applicability and rationale.
Do not introduce a new normative schema, mechanically downgrade existing
requirements or silently change established obligations."
*Correction.* U-1 is clarification of what each artefact says about
itself. Changing a declared value is a change to an established
obligation and is outside it unless separately decided. U-8 (provenance)
and the amendments to U-1 in F.9, section 7 remain within it as long as
they add no schema.

**Conflict 5. Terminology.** The pages use "context" unqualified
throughout (R5 "in force in a context", Q-3 "which contexts does Charter
combine", D-E, W-1 "the context", the three "levels").
*Correction.* In emerging design, read as follows. Existing technical
identifiers and the reference's own wording are left as they are.

| In the pages | Read as |
|---|---|
| "context" of work; "circumstances" (W-1) | The environmental forces bearing on the work, as an actor states them: circumstances, enabling forces, resisting forces |
| "a context" in which a Charter is in force (R5, K-2) | The environment for which something was established: an organisation, a project, an Undertaking |
| "contexts" that Charter combines (Q-3, D-E) | Sources of established selections and obligations, at different scopes |
| "applies", "applicability" | Applicability only; suitability separately (conflict 2) |
| "force" | Normative force. Distinct from enforcement, which this design already leaves with consumers and external controls |
| "preference", "strictness" | Values and preferences; an authorised contextual preference where an adopter left discretion |

**Conflict 6. Values and creeds were set aside.** F.3, section 7 leaves
them out as not needed. In both models they are a primary input to
establishment. This is a gap in the design, not a contradiction of the
direction, and it limits K-2 as a contract for establishment. The
existing prospective designs for values and creeds in Charter and in
Wayfinder's composition plans were not examined by this session beyond
noting that they are decided and unbuilt.

**Conflict 7. One relation where the model has several.** See F.2.1, last
row. Not a contradiction of the direction; a simplification that the
sense-making model suggests is too coarse.

**No conflict found** with: the 4.0/5.0 planning assumption; the
exclusion of cutover; the instruction not to assume Core as the
specification; D-J.

#### F.2.5 What this suggests for the open decisions

**Interpretation**, offered as input to [the Architect's delegate]'s selection of commissions
and not as new recommendations.

- **D-A** now has a sharper boundary to be written against: each exchange
  in the semantic contract should say whether Charter's part is retrieval,
  deterministic evaluation of explicit conditions, or deterministic
  calculation, and which act of judgement is left to which actor. X-37,
  X-38 and X-42 are the first to restate.
- **D-C** fits the models as three inputs of different kinds: an author's
  account of importance, benefits and costs (information for assessment);
  an adopter's established obligation (normative force); a requester's
  preference (values and preferences). Only the second is "established
  authority and obligations".
- **The hypothesis in Part 3, section 5 of the instructions** (that
  favourable and unfavourable circumstances, enabling and resisting forces,
  benefits and trade-offs are absent or under-exposed in offerings) is
  supported by findings already here: applicability in prose that nothing
  reads (P-6, N-4, N-7), purpose and remedies kept in relation reasons
  (S-3, B-16), a directive's `scope` as free prose (P-6). It is challenged
  by one finding: authored tension, suggestion and requirement relations
  with reasons do exist in number (P-6). No pack artefact was examined
  here for forces as such.
- **D-L / AA-6** is the alternative in which Charter's part during
  transition is purely the deterministic function, applied to a document
  the consumer supplies. It is the adoption alternative that leans most
  directly on the deterministic boundary.

### F.3 Intended collaborations (page 5, in full)

Written before the direction of 12 December and before the specialists replied. Read with F.2 (conflicts 1, 2, 5 and 6) and F.9 (amendments S-1, S-3, S-4). The seven Mermaid sources are complete and editable.

#### 1. What the problem is

People who work together hold knowledge about how to do it well. For any
piece of work someone needs to know which of it applies here, and how
strongly ([Charter domain](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#purpose-and-scope)).
Four things are involved, and the commission asks that they be kept
apart:

- **the material**: practices, rules, procedures, recipes, vocabulary,
  written by people who know the subject;
- **its representation and offering**: the form the material is written
  in, and the means by which it is made available;
- **the capability that selects, establishes, activates and resolves**:
  the Charter domain's part;
- **the consumers**: people and tools that use what applies while they
  pursue an objective.

Each has value without the others. Material can be read. A form can carry
anyone's material. A person can establish what applies with no tool. The
design below keeps each of those true.

#### 2. Responsibilities

Eight concerns, from section 7 of the commission. They are logical
responsibilities. None is assumed to be a service, a repository or a
component, and one party may carry several. Under each: what it decides,
what it is the authority for, and what it does not own. The last column
shows that each can be done with no software.

| | Concern | Decides | Authority for | Does not own | With no software |
|---|---|---|---|---|---|
| R1 | **Authoring and maintaining** ways of working | What a practice says; its rationale; the adherence it is *designed for*; the circumstances it is *written for*; when it is revised or retired | The content and its revisions | Whether anyone adopts it. Its force in any context | A handbook and its editor |
| R2 | **Representing and offering** | Nothing about content. The form, and what a publisher must state for material to be offered | That a given revision of given material was offered, and by whom | The meaning of the kinds and relations (the Charter domain's). The material | A shelf of handbooks with a catalogue card each |
| R3 | **Discovering and assessing** | Nothing. It is a reader's act | Nothing | Selection | Browsing the shelf |
| R4 | **Selecting and composing** | Which ways of working make up a Charter for a context, and why | The selection, as a proposal: a candidate | Putting anything in force | A draft staff handbook, circulated for comment |
| R5 | **Establishing and activating** | That a selection is in force in a context; the force of each item there; what may relax it; which revision is taken up and when | *What is in force where*, with the decision and its basis | Who holds the authority to decide: the [organisational domain](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/organisational-domain.md) locates that | The director signs the handbook into effect from Monday |
| R6 | **Resolving what applies** | Nothing about the work. How items combine, within the stated rules | The answer for this work, here, now, and its reference | Content (R1). Force (R5). Compliance. Enforcement | Someone who knows the handbook answers "does this apply to me?" |
| R7 | **Keeping history intelligible** | Nothing | Three different things, with three keepers: see section 3 | Judging past work | The archive keeps old editions; the minute book says when each took effect; the job file notes which edition was used |
| R8 | **Consuming during work** | How to do the work; whether to report a deviation; when to ask again | Its own account of what it asked, what it was told and what it did | The answer. Any copy that competes with it | A worker who asks, is told, and says honestly what they did |

Three observations about the table.

- **R1 and R5 both say something about strength, and they say different
  things.** The author says what a practice is designed for. The adopter
  says what it is here. Only the second is force
  ([rules of combination](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#rules-of-combination):
  "Force is a property of the item and of the authority behind it").
- **R4 and R5 are different acts and may be different people.**
  **Decided:** selecting puts nothing in force.
- **R6 answers; it never decides.** It is the only one of the eight that a
  machine could carry alone, and it is also the one a well-informed person
  carries most often.

#### 3. Who is the authority for what

The reference tells four parties to a fact apart: its author, its holder,
its keeper and its witness
([information ownership](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/information-ownership.md#author-holder-keeper-witness)).
Applied here:

| Fact | Author | Keeper | Witness | A copy elsewhere is |
|---|---|---|---|---|
| What a practice says, at a revision | Its author (R1) | Wherever the publisher keeps it | The revision's identity: a version and a digest of the content | A derived representation |
| That material was offered | The publisher (R2) | The offering | The published revision | — |
| A candidate Charter | Whoever selects (R4) | Whoever holds the draft | None needed; it binds no one | A draft |
| What is in force in a context, with each item's force | Whoever holds authority to activate (R5) | The record of activations | The revision of that record | Derived. It names the revision it was copied from and claims no currency (**Decided** as to authority: a local copy never competes) |
| The basis of an activation | The same authority holder, as their statement | With the activation | The organisational domain, if anyone asks | — |
| The answer on what applies | Resolution (R6); derived from the two facts above and the question | No one need keep it | It can be derived again from what its reference names | — |
| The reference to an answer | Resolution | **The record of the work**: with the attempt, and with any acceptance | The reference itself, if it still resolves | — |
| What was done, and any deviation | The performer (R8) | The record of the work | The work's results | — |

Two consequences carry most of the later design.

1. **The answer is derived, and only its reference is kept.** Whoever
   keeps the work's record keeps the reference. Whoever keeps the content
   and the activations keeps what the reference names. Neither keeps the
   other's.
2. **A consumer never becomes the keeper of what is in force.** A consumer
   may hold a copy for offline use, comparison or recovery. The copy says
   which revision it is.

#### 4. The exchanges

The collaborations use the reference's exchanges
([asking what applies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/collaboration-catalogue.md#2-asking-what-applies),
[changing what applies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/collaboration-catalogue.md#3-changing-what-applies-while-work-is-under-way),
[composition exchanges](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#charter-composition-exchanges)),
and seven that this design adds or sharpens. The seven are **Candidate**
and carry a `W-` id so that they are not mistaken for catalogue entries.

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| W-1 | Statement of circumstances | The asker → resolution | Part of the query X-29 | What the asker knows about the work: its context, the kind of work, the role of the performer, and a recipe and step *if one is being followed*. Unknown stays unknown. |
| W-2 | Adoption statement | Whoever may activate → the record of activations | Part of the command X-30 (an authorised decision) | For an item or a set: its force here (binds or advises), what may relax it, and the basis on which the decider holds authority, as they state it. |
| W-3 | Candidate preview | Resolution → whoever selects | Query: the answer, as advice (realises X-37) | What a selection would bring into force, and what would change against what is in force now. Puts nothing in force. |
| W-4 | Reference resolution | Anyone holding a reference → the keepers of content and activations | Query | "What did this reference name?" The answer is the content, or *no longer retrievable*, with the reason and what is still known. |
| W-5 | Change description | The record of activations → whoever asks; those affected | Fact (X-18), with content | Between two references: what entered, what left, what changed in force, and whose decision it was. |
| W-6 | Uptake decision | Whoever may activate → the record of activations | Command: authorised decision | For a published revision: taken up at once, at a stated boundary, or held. A held revision is held because someone decided. |
| W-7 | Uptake could not be honoured | The record of activations → whoever made the uptake decision | Notification; a request for a decision | A hold cannot be kept (the held revision is no longer available). Nothing is taken up in its place until someone decides. |

The reference's exchange for a performer's honest account of a deviation
goes to whoever coordinates and to the record of the work, not to
resolution. Resolution receives observed conduct only as evidence for
reassessment.

#### 5. Seven collaborations

Each states its purpose, who takes part, what holds before and after, how
it fails or is interrupted, and what a technical contract may vary. The
participants in the diagrams are responsibilities and people. No arrow is
a call, a transport or a process boundary.

##### K-1. Reading what is on offer, with nothing but the material

*Purpose.* A person or an agent decides whether a collection of ways of
working is worth adopting, and learns from it, before anything is
installed, registered or selected.

*Takes part.* A reader (R3). An author and publisher (R1, R2), through
what they wrote.

*What the material must say for itself.* For each practice: what it asks;
why, and the benefit intended; the circumstances it is written for and
those it is not; the adherence it is designed for, in plain terms; how it
goes wrong; what it relates to. For each collection: what it is for, who
it is for, and what it presumes.

*Before and after.* Before: nothing. After: the reader can say which
practices are relevant, what adopting each would ask of them, and which
are meant as rules and which as advice.

*Fails when.* The reader cannot tell advice from obligation, or cannot
tell what a practice presumes, without a tool that interprets it. That is
a failure of R1 and R2. It is not repaired by R6.

*Guarantee asked.* The material is intelligible on its own. No exchange
with any service is needed to read it.

*May vary.* File form, site, index, search.

No diagram: there is one participant.

##### K-2. Establishing a Charter for a context

*Purpose.* Ways of working are chosen for a context, looked at, and put
in force by someone entitled to.

*Takes part.* Whoever selects (R4). Resolution, as decision support (R6).
Whoever may activate (R5), located by the organisational domain. Those
affected.

```mermaid
sequenceDiagram
    autonumber
    actor S as Whoever selects
    participant O as The offering
    participant R as Resolving what applies
    actor A as Whoever may activate
    participant K as Record of activations
    actor P as Those affected

    S->>O: query: what is on offer (K-1)
    S->>R: query X-42: which ways of working suit this context?
    R-->>S: advice X-37, X-39: a candidate, alternatives, tensions
    Note over S,R: A candidate is inspectable and binds no one
    S->>R: query W-3: what would this selection bring into force?
    R-->>S: preview, or "cannot be composed" with the reason
    S->>A: command: request for a decision, with the candidate and its trade-offs
    alt the holder decides to adopt
        A->>K: command X-30 with W-2: in force here, each item's force, my basis
        K-->>A: recorded, with its reference
        K-)P: fact X-18 with W-5: what is now in force and what changed
    else the holder declines or asks for changes
        A-->>S: decision: not adopted, with the reason
    else nobody can be identified who may decide
        S-->>S: "who may activate" is not established: nothing is in force
    end
```

*Before and after.* Before: an offering can be read. After: either a
Charter is in force in the context, with its decider and basis recorded
and those affected told, or nothing changed.

*Authority.* The selection carries none. The activation carries the
decider's. The record states the basis as the decider gave it; it does
not verify it.

*Fails or is interrupted when.*

- *The selection cannot be composed* (a required item is missing, two
  items exclude one another): the preview says so. Nothing is recorded.
- *The decider is not established*: nothing is in force. A pending request
  is not an approval.
- *The activation is interrupted while being recorded*: afterwards either
  the earlier state is in force or the new one is, with its reference.
  There is no third state, and the decider can find out which by asking.
- *Those affected were not told*: the activation stands; the failure is of
  telling, and whoever next asks what applies learns of the change from
  the answer's reference.

*Guarantees asked.* Selecting puts nothing in force (**Decided**). An
activation is attributable to a decider and a stated basis. A change in
what is in force says what changed.

*May vary.* Whether an interview is used; whether the candidate is a
document, a preview or a conversation; how those affected are told.

##### K-3. Asking what applies to a piece of work

*Purpose.* Anyone establishes which expectations bear on a piece of work,
and how strongly, without having to follow a recipe or invoke anything.

*Takes part.* An asker (R8): a coordinator when work is stated, a
performer when an attempt starts, or a person at any time. Resolution
(R6).

```mermaid
sequenceDiagram
    autonumber
    actor Q as The asker
    participant R as Resolving what applies
    participant K as Record of activations
    participant O as The offering

    Q->>R: query X-29 with W-1: what applies to this work, here, now?
    R->>K: what is in force in this context, with each item's force
    R->>O: the content at the revisions in force
    alt resolved, and something applies
        R-->>Q: X-16: these apply. Each item: source, force, why it applies. A reference.
    else resolved, and nothing applies
        R-->>Q: X-16: nothing applies. A reference.
    else binding items cannot both be met, or the context has no activation
        R-->>Q: X-16: not established, and why. X-19: what would settle it, and who may.
    else a source could not be read
        R-->>Q: could not answer, and why. Not "nothing applies".
    end
    Note over Q: The asker keeps the reference with the work or the attempt, not the text
```

*What the asker states (W-1).* The context. What kind of work it is. The
performer's role, if known. A recipe and a step, if one is being followed.
Each is optional except the context. A fuller statement gets a narrower
answer; an emptier one gets a wider answer, and never a wrong one.

*What each item of the answer carries.* Where it comes from (the material
and its revision). Its force here, and who made it so. Why it is in the
answer: through the context, the kind of work, the role, the recipe step,
or because something in the answer requires it or merely suggests it. The
adherence its author designed it for, beside the force and not in place of
it.

*Three answers and one failure.* *These apply*, *nothing applies* and
*not established* are answers. *Could not answer* is a failure and is
never reported as any of them (Candidate in the reference; kept here).

*Before and after.* Before: the context is identifiable. After: the asker
knows what applies, or knows why it is not established and who may settle
it, or knows that it could not ask.

*Fails or is interrupted when.*

- *Could not answer.* What the asker then does is not resolution's to
  say. For work on which binding expectations may bear, the cautious
  reading is to treat it as *not established* and refer it; for light work
  an asker may proceed on the last answer it holds, saying which revision
  that was. Which reading applies is governance, stated in the context.
- *The asker is interrupted after asking.* Nothing is owed. Asking changed
  nothing.
- *An attempt is taken over by another performer.* The successor asks
  again; that is a new attempt and a new answer. The earlier attempt keeps
  the reference it had.
- *The answer is a copy.* It names the revision it was copied from and
  claims no currency.

*Guarantee asked.* The reference's
[applicable expectations](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/guarantees.md#applicable-expectations),
unchanged. This design adds one clause: an item that is in the answer only
because another item suggests it says so, and is never presented as
selected.

*May vary.* Depth; whether text travels with the answer or is fetched;
caching; how the reference is computed; whether the asker is a person
reading a page.

##### K-4. Competing expectations

*Purpose.* Where two expectations that bind cannot both be met, the
conflict reaches someone who may judge it. It is not settled by the
performer, by a tool or by reading order (**Decided**).

*Takes part.* The asker. Resolution. Whoever coordinates. The
organisational domain. Whoever made each item binding.

```mermaid
sequenceDiagram
    autonumber
    actor P as Performer
    participant R as Resolving what applies
    actor C as Whoever coordinates
    participant G as Establishing who may decide
    actor H as Whoever made an item binding
    participant K as Record of activations

    P->>R: query X-29: what applies?
    R-->>P: not established: items A and B bind and cannot both be met
    P->>C: fact: I cannot establish what applies to this work, and here is why
    C->>G: query: who may relax A, and who may relax B?
    alt a holder is established
        G-->>C: a holder, with scope
        C->>H: command: request for a decision, with both items and what waits
        alt the holder decides
            H->>K: command X-30 with W-2: an exception for this case, or a change
            K-)C: fact X-18 with W-5
            C->>P: what may continue
            P->>R: query X-29, again
        else no answer
            Note over C,H: Silence establishes nothing. The work stays as it was.
        end
    else no one is established
        G-->>C: not established
        Note over C: The accountable party for the Undertaking holds the open question
    end
```

*Meaning.* An exception is a decision by someone with authority over the
expectation, for a stated case, with a reason. It is recorded where
activations are, because it changes what applies to that case. A
preference never produces this collaboration: a binding item holds over a
preference, and a deliberately selected preference holds over a default.

*What may continue meanwhile* is coordination's decision, not
resolution's. Work that neither A nor B touches is not held.

*Fails or is interrupted when.* The referral is not answered: authority
stays where it was (Candidate in the reference, by analogy with the
Decided rule that silence in an attempt establishes nothing). The
coordinator goes away: the open question is an outstanding obligation and
passes with the role
([information ownership](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/information-ownership.md#who-is-the-authority-for-what)).

*Guarantee asked.* No performer is left bound by two expectations it
cannot both meet without the conflict having been stated to someone who
may judge it.

*Limit.* This rests on the reference's one scenario. Whether an
Undertaking's own terms bind, and whether law, a contract or a client are
contexts of the same kind, are open there and are not answered here.

##### K-5. What applies changes while work is under way

*Purpose.* Work continues under what applies now, and what applied
earlier can still be told apart from it.

*Takes part.* An author and publisher. Whoever may activate. The record
of activations. Whoever coordinates. Performers.

```mermaid
sequenceDiagram
    autonumber
    actor Au as Author and publisher
    participant O as The offering
    participant K as Record of activations
    actor A as Whoever may activate
    actor C as Whoever coordinates
    actor P as Performer

    Au->>O: fact X-31: a new revision is offered, with what changed
    O-)A: notification X-40: a revision exists that your Charter draws on
    alt uptake was decided in advance as "at once" (the default)
        K-)C: fact X-18 with W-5: in force now, what changed, under whose standing decision
    else the holder decides for this revision
        A->>K: command W-6: at once, at a stated boundary, or held
        K-)C: fact X-18 with W-5, when it takes effect
    else a hold cannot be kept
        K-)A: notification W-7: the held revision is no longer available
        Note over K,A: Nothing is taken up in its place until someone decides
    end
    C->>C: decide what this means for work in flight
    C->>P: what continues, what is reassessed
    P->>K: (through resolution) query X-29 at the next attempt
```

*Meaning.* **Decided:** governance is live, and neither universal pinning
nor universal immediate adoption is assumed. Read here as: taking a
revision up at once is a standing decision that an authority holder may
make in advance, and it is the default. Holding is also a decision.
Neither happens by nobody deciding.

*A change has a scope.* The change description says what entered, left or
changed in force. Work the change does not touch is not reassessed.
Evidence gathered earlier remains evidence of what it showed.

*Recipes.* Whether work in flight keeps the recipe revision it began with
is open in the reference. This design needs only that the question has a
place to be answered: "at a stated boundary" in W-6 is that place.

*Fails or is interrupted when.*

- *Nobody was told.* The next answer on what applies carries a new
  reference. A consumer that compares references notices. That is the
  floor, not the design.
- *The change arrives mid-attempt.* The attempt keeps the reference it
  started with. What it does about the change is the coordinator's
  decision with the performer; the change does not decide for them.
- *An activation change is interrupted.* As in K-2: one state or the
  other.

*Guarantee asked.* Nothing is silently switched and nothing is silently
held (Candidate in the reference; kept).

##### K-6. Reading an old decision

*Purpose.* Someone looking at earlier work, a decision or a piece of
assurance evidence can tell what applied when it was done.

*Takes part.* A reader. The record of the work. The keepers of content
and of activations.

```mermaid
sequenceDiagram
    autonumber
    actor Rd as A later reader
    participant W as Record of the work
    participant K as Record of activations
    participant O as The offering, at earlier revisions

    Rd->>W: query: what was done, and under what?
    W-->>Rd: the attempt, its outcome, and the reference it kept
    Rd->>K: query W-4: what did this reference name?
    alt still retrievable
        K->>O: the content at those revisions
        K-->>Rd: what was in force then, each item with its force then
    else partly retrievable
        K-->>Rd: what is still known, and what is no longer retrievable, with the reason
    else not retrievable
        K-->>Rd: no longer retrievable. The reference is still a proof that something was named.
    end
    Note over Rd: Whether the old evidence assures anything now is a separate judgement
```

*Meaning.* Four things stay distinct (**Decided**): what applies now, what
applied then, the evidence of what was done, and the recipe the work
followed. This collaboration concerns the second.

*Proportion.* The reference asks that what applied "stays knowable in
proportion". A correction of six misprints needs a reference and nothing
more. A regulated release may need the content kept. How long, and by
whom, is governance for the context. **No mechanism is chosen here**, as
the Architect has directed. The collaboration requires one thing of any
mechanism: an honest answer to W-4, including "no longer retrievable".

*Fails when.* A reference is presented as reproducibility while what it
names is gone. The breach is the silence, not the loss.

##### K-7. An operational coordinator consuming what applies

*Purpose.* A capability that coordinates work, under any arrangement, uses
applicable governance without reproducing it.

*Takes part.* Whoever coordinates. Performers. Resolution. The record of
the work.

```mermaid
sequenceDiagram
    autonumber
    actor C as Whoever coordinates
    participant R as Resolving what applies
    participant D as Delivering guidance to the performer
    actor P as Performer
    participant W as Record of the work

    C->>R: query X-29 with W-1, when the work is stated
    R-->>C: the answer and its reference
    C->>W: the Work Package, with the reference
    C->>P: command: request to perform
    P->>R: query X-29 with W-1, when the attempt starts
    R-->>D: the answer
    D-->>P: the answer in this performer's form, complete, or saying what was left out
    P->>W: the attempt, with its reference
    P->>P: perform, using discretion where the answer leaves it
    P->>C: report, with any deviation stated honestly
    C->>W: what follows, and any acceptance names the reference it was judged under
```

*What a coordinator supplies.* The circumstances of the work (W-1). Its
own record of the reference. Its decisions on what a change means for
work in flight.

*What a coordinator relies on.* The answer, with source and force. The
change facts. Recipes, with the force governance gave them. That a
recipe's states say which shared fact each establishes
([work progression](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/logical-architecture.md#authority-over-meanings-and-contracts)).

*What a coordinator does not do.*

- It does not resolve. It may hold a copy; the copy names its revision.
- It does not turn applicability into compliance. Whether work met an
  expectation is judged by whoever is entitled, on evidence.
- It does not supply its own lifecycle, state names, storage layout or
  start-up arrangement as things the answer must be shaped around.
- It does not treat "could not ask" as "nothing applies".

*What resolution does not do.* It does not know the coordinator's
arrangement. It does not progress work, block it or record it. It does
not need the coordinator to exist.

*Guarantees asked.* Those of K-3 and K-5. One more, on the consumer: for
each kind of governance information the coordinator keeps, it can be told
which representation is authoritative
([INV-03](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/invariants.md)), and it is never the
coordinator's copy.

*May vary.* Whether delivery is carried with resolution or apart from it;
whether the coordinator and the performer are one actor, in which case
one question serves; every technical matter.

#### 6. Guarantees, gathered

**Candidate**, each traceable to a collaboration above.

| | Guarantee | From | Provided by |
|---|---|---|---|
| WG-1 | The material is intelligible on its own. | K-1 | Authors and publishers |
| WG-2 | Selecting puts nothing in force. (**Decided**) | K-2 | Whoever keeps activations |
| WG-3 | What is in force in a context has one authority, an attributable decider and a stated basis. | K-2 | Whoever keeps activations; the decider for the basis |
| WG-4 | An answer says, for each item, its source, its force here and why it applies; and is one of three answers, never a disguised failure. | K-3 | Resolution |
| WG-5 | A suggestion is never presented as a selection, and an unmet requirement is never silent. | K-3 | Resolution |
| WG-6 | A binding conflict reaches someone who may judge it. (**Decided** as to surfacing) | K-4 | Resolution surfaces; coordination refers |
| WG-7 | Nothing is silently switched and nothing is silently held. | K-5 | Whoever keeps activations |
| WG-8 | A change says what changed and whose decision it was. | K-2, K-5 | Whoever keeps activations |
| WG-9 | A reference either resolves or says honestly that it no longer does. | K-6 | The keepers of content and activations |
| WG-10 | A consumer's copy never competes. (**Decided**) | K-7 | Each consumer |

#### 7. What this design deliberately leaves out

- **Any allocation.** Which software, if any, carries R1 to R8.
- **Values and creeds.** The reference gives direction; no collaboration
  above needed them to be understood. They belong with K-2 when taken up.
- **Combining expectations that come from outside the offering.** K-4
  handles a conflict once found. How expectations from an Undertaking's
  terms, a place of work or a contract enter the answer is the open matter
  it already was.
- **Verification of who decided.** The basis is asserted, as everywhere
  else in the reference today.
- **A scenario outside software, run.** The examples in section 2 are
  illustrations.

### F.4 Assessment of existing realisations (page 6, in full)

Read with F.9, section 5, which adds rows A-23, A-24, B-16 and B-17, changes B-1 from retain to adapt, and adds evidence to section 5. Row A-16 is now settled by the direction quoted in F.1.

#### How the assessment was made

- **Against the intended design only.** Each row asks: which collaboration
  (K-1 to K-7) or guarantee (WG-1 to WG-10) of page 5 does this serve, and
  how well? Charter is not measured by how well it fits Core, and Core is
  not measured by how well it fits Charter.
- **Verdicts** are the seven of the
  [evolutionary assessment](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/handbook/evolutionary-assessment.md):
  retain, adapt, compose, extract, replace, introduce, retire. *Retire*
  always names the guarantee that must survive and where it would then
  live.
- **Evidence** is cited by the identifiers of page 1
  (C-, P-) and page 4 (N-), with
  the same limits: Charter at `914d0e6`, Open Packs at `f3349a7`; most
  rows about Charter rest on its contract and decision records, not its
  sources. Rows about Core rest on
  [Hidden Treasure](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/hidden-treasure/existing-capabilities-governance-and-events.md)
  at Core `b7b31eceeb` and on the relayed Charter triage at Core
  `c38b45f`; Core was not read here. They are *dated* and second-hand.
- **Both directions were looked for.** The commission asks for evidence
  against the Architect's concerns as well as for them. Section 5 gathers
  it.

#### 1. Charter

| | Existing thing | Serves | Verdict | Reason |
|---|---|---|---|---|
| A-1 | The published contract and its discipline: closed schemas, stated compatibility rules, two contracts versioned apart, a revision and a fingerprint on every effective read, conditional reads | K-3, K-6; WG-4, WG-9 | **Retain** | The nearest existing material for a referable answer. Its standing as *the* intended contract is the Architect's to settle (D-A) |
| A-2 | Two resource trees: what a pack says, and what holds under an activation | K-1, K-3 | **Retain** | It is the distinction between offered and in force, kept in the interface |
| A-3 | Resolution with each item's pack, level, state and reason, a skipped report and tensions that never refuse | K-3; WG-4 | **Retain**; adapt below | The diagnostic side of the answer is already the strongest part (page 1, section 4) |
| A-4 | The question keyed by Mission Type and action (C-4) | K-3 | **Adapt** | The question is addressed by the work's circumstances; a recipe step becomes one of them. The existing read is the special case and need not be withdrawn |
| A-5 | The item of the answer without force (C-6, C-7) | K-3; WG-4 | **Adapt** | Carry the force adopted here and who made it so; keep `required` and `policy` as the separate facts they are |
| A-6 | The cascade that records a suggestion's target as selected; an unmet requirement that is silent (N-1) | K-3; WG-5 | **Adapt** | An item says why it is in the answer. The existing reason and relation vocabulary can carry it |
| A-7 | The three ordered levels and the merge (C-9) | K-3, K-4 | **Retain** as one realisation | Valid where contexts are layered. The answer should name the contexts it considered. Not a universal rule (the reference; First Assembly) |
| A-8 | The activation write: one act, no decider (C-10, C-11) | K-2; WG-2, WG-3 | **Adapt** | Record a stated decider and basis. Do not model the organisation |
| A-9 | The dry run of a write (C-11) | K-2 | **Compose** | With the tension read it is most of a candidate preview (W-3) |
| A-10 | One Active Charter per project, no narrower activation (C-9, C-13) | K-3, K-4 | **Retain for now** | The reference leaves activation per context to solution design. Revisit when an Undertaking's own terms need a home |
| A-11 | Live update with a pin that is not honoured and is dropped (C-12, N-3) | K-5; WG-7 | **Adapt** | Charter's own ADR-0085 names the gap. A hold that cannot be kept is told to whoever set it (W-7) |
| A-12 | Change signals: fingerprint, ETag, affected activations on a registration (C-15) | K-5; WG-8 | **Retain**; **introduce** a change description | A change can be noticed. *What* changed, and whose decision, is not said (W-5) |
| A-13 | Whether an earlier reference can be resolved (C-12) | K-6; WG-9 | **Introduce**, minimally | Only the honest answer to W-4. No reconstruction mechanism is chosen, by direction |
| A-14 | The standalone pack checker (C-17) | K-1 | **Retain** | Independent utility for authors, already separate from the service |
| A-15 | Prompt rendering kept apart from the neutral answer; profile selection; model recommendation (C-14) | K-7 | **Retain**; **extract** at the level of the contract only | The separation the reference asks for is present. A client that wants only the answer should be able to take only that (page 2, Q-9 b) |
| A-16 | The daemon per worktree started by Core, as the recorded design (N-5) | K-3, K-7 | **Retire as a requirement**; retain as one arrangement | A consumer's start-up arrangement inside the provider's design. The guarantee that must survive: an answer is available where the work is, including offline. Any arrangement that gives it serves |
| A-17 | Fixed names from one tool in the packs contract: six `builtin:` guards, skills that expand to that tool's command line (C-18) | K-1, K-7 | **Extract** | These are a consumer's mechanisms named in the provider's contract. What must survive: a recipe can name a check and a consumer can bind it. Which checks exist is the consumer's or the content's to say |
| A-18 | `languages` as the one structured applicability filter (C-10, N-4) | K-3 | **Adapt** | A special case of stated circumstances (W-1), specific to software |
| A-19 | One unreadable pack makes the whole offering unreadable (C-19) | K-3 | **Adapt** | "Could not answer" should be as narrow as the fault. A question that does not touch the bad pack can still be answered, and the answer can say what it did not consider |
| A-20 | Values, creeds and impact annotations: decided, unbuilt (C-16) | K-2 | **No verdict** | No collaboration on page 5 needed them. Not a reason to build or to withdraw |
| A-21 | A conformance corpus that used Core's CLI as its oracle | — | **Retire** (Charter has already superseded it) | Measuring the provider by a consumer's behaviour is the thing the commission warns against. Charter's own records moved first (survey: ADR-0055, ADR-0059) |
| A-22 | Charter's status text and glossary that contradict its accepted records (C-2, C-13) | K-1 | **Adapt** | Documentation drift, recorded by the triage |

**Interpretation.** Of twenty-two rows, eight are retained as they are and
nothing is replaced. The adaptations cluster in two places: what the
question may state (A-4, A-18) and what the answer says of each item (A-5,
A-6). Three rows (A-16, A-17, A-21) are places where a consumer's
mechanism reached into the provider. Charter has already dealt with one
of them itself.

#### 2. Open Packs

This section concerns Open Packs as a realisation of R1 and R2. Whether
its content has been preserved through its reorganisations is the Open
Packs specialist's question and is not assessed here.

| | Existing thing | Serves | Verdict | Reason |
|---|---|---|---|---|
| B-1 | The body of practices as plain, licensed, readable files with generated pages (P-9) | K-1; WG-1 | **Retain** | Independent utility as material exists today |
| B-2 | Content digests and source references per pack (P-2, P-11) | K-6; WG-9 | **Retain** | A witness for a revision that does not depend on any service (First Assembly: retain) |
| B-3 | `enforcement` as declared: `required` on 50 of 63 directives (P-3, P-4) | K-1, K-3 | **Adapt** | It is the author's statement of designed adherence (R1). It should say what the author means, and should not be read as force (R5) |
| B-4 | Applicability as prose `scope` and as edges from recipes and actions only (P-6, N-4, N-7) | K-1, K-3 | **Adapt** | A practice states the circumstances it is written for in a form both a reader and a resolver can use |
| B-5 | No carrier for a preference, or for the kind of statement (N-7) | K-1 | **Introduce** | Both reviews found the absence. The reference distinguishes practice, rule, guideline and preference; the form does not |
| B-6 | A practice that declares its own precedence (P-5) | K-4 | **Adapt** | Precedence is stated at adoption (W-2). The sentence stays as advice to adopters |
| B-7 | Presets, with must-have items (P-3; page 1, section 5.2) | K-2 | **Retain**; adapt their meaning | The existing place where adoption states force. A `default` that means "everything" (P-4) is the case to adapt |
| B-8 | Recipes, guards and lifecycles inside the `foundation` pack beside its rules (P-7) | K-2 | **Extract**, in content | So that a Charter can adopt rules without recipes. No change to the model (page 2, Q-6 d) |
| B-9 | Material specific to one tool's workflow inside `foundation`: 71 of 279 files, as relayed (N-8) | K-1 | **Extract**, subject to the specialist's review | "Foundation" then means what it says. The count was not checked here |
| B-10 | Mission Types that presume a software repository | K-2 | **Retain** as recipes for software | A recipe is specific by nature. What is missing is any recipe for other work (P-8) |
| B-11 | A project's own contributor governance kept as a pack beside the public ones (P-10) | K-2 | **Retain** | It is a worked example of an organisation's own layer. Worth describing as one |
| B-12 | A local schema check that repeats the checker's rules | — | **Retire** when the checker can be called | Open Packs' own roadmap says so (survey). The guarantee that survives: content is checked against the form before it is offered |
| B-13 | The two repositories pinned to each other's unreleased commits (P-11) | — | **Adapt** | A paired, named release. Already planned in Charter (its M3) |
| B-14 | Nothing for work outside software (P-8, N-9) | K-1, K-2 | **Introduce** one real case | Evidence of generality in place of argument |
| B-15 | A page per pack, none per selected Charter | K-1 | **Compose** | The same rendering applied to a selection (page 2, Q-10 c) |

**Interpretation.** Six of these fifteen (B-3, B-4, B-6, B-8, B-9, B-11)
are improvements to content that need no change to the form or to
Charter. That matches the commission's request to "identify opportunities
for improving content quality without waiting for changes to the offering
mechanism".

#### 3. Core, as a prospective consumer

Core is assessed as one consumer in the sense of K-7: what it would
legitimately need, what it would supply, and which of its present
mechanisms carry a guarantee that must survive. **All rows are dated and
second-hand.** Core keeps full operational authority for everything it
does today; nothing here proposes a change to the Legacy line.

| | Existing thing in Core | In the intended collaboration it is | Verdict | What must survive |
|---|---|---|---|---|
| X-1 | Its own in-tree resolution of guidance, the live engine today | A consumer-side reproduction of R6 | **Retire, after an authorised transfer**; until then it is the operational authority | An answer where the work is, offline; refusal when governance cannot be read; an answer narrowed to the step |
| X-2 | Its activation ledger in project files | The operational record of what is in force (R5), today | **Retire as authority, after an authorised transfer**; a local copy may remain | Recovery, comparison and offline use, which the reference already gives a copy (**Decided**) |
| X-3 | A pin and digest on the built-in content it ships | A witness for a revision | **Retain** | The moment of an answer can be witnessed without a service |
| X-4 | The record of a directly invoked operation, which carries a governance reference (First Assembly, `CC-02a`) | The consumer-side keeper of the reference (K-3, K-6) | **Retain** | It is already the right shape: the work's record keeps a reference, not the text |
| X-5 | No governance identity on a Mission's records (ROS) | A missing reference | **Introduce**, on the consumer | K-6 cannot be answered for Mission work without it |
| X-6 | "Everything applies" when nothing was selected (N-2; HT-G) | A default for a context with no activation | **No verdict** | An open policy point in the reference. Not a behaviour to copy into the provider by default |
| X-7 | Lane and state names; behaviour keyed on the literal `software-dev` or `implement` (ROS) | One recipe's lifecycle, held in code | **Adapt, on the consumer** | "A recipe says, for each state, which shared fact it establishes." Not a vocabulary for the provider to adopt |
| X-8 | Its interview, with questions about software | Decision support for K-2, specific to one field | **Adapt, on the consumer**, or supply as content | That a Charter can be established with help. The questions are content |
| X-9 | Its launcher, which starts a service per worktree | A deployment arrangement | **Retain as the consumer's own** | See A-16 |
| X-10 | Its override with a named actor and a reason, which cannot dispense with a required review | A worked example of an exception (K-4) | **Retain** | The reference already cites it as such |

**What must not be carried into Charter**, gathered. Each is a consumer's
mechanism, and in each case a legitimate need lies behind it that can be
met another way.

| A consumer's mechanism | The legitimate need behind it | Met in the intended design by |
|---|---|---|
| The local file as the authority for what is in force | Offline work; recovery | A copy that names its revision (WG-10) |
| A service lifecycle owned by the consumer's launcher | An answer where the work is | Any arrangement that provides it (A-16) |
| The consumer's state names and step names as fixed vocabulary | A recipe the consumer can follow | The recipe states them as content (X-7) |
| Fixed guard names | A recipe can require a check | The recipe names a check; the consumer binds it (A-17) |
| "Activate everything" as the default | A useful start with no decisions | A named, deliberately small starting selection (B-7) |
| The consumer's file layout | Interchange | Content alignment, not file shape; Charter's own record already says this (survey) |
| A second copy of kind and relation vocabularies | Validation near the author | The checker, called by whoever needs it (A-14, B-12) |

#### 4. What is introduced

Counted across the three: nothing is replaced. Seven things are
introduced, all small.

1. A statement of circumstances on the question (W-1).
2. Adopted force, with its source, on each item of the answer (W-2).
3. A decider and stated basis on an activation (W-2).
4. A description of what changed (W-5).
5. An honest answer to "what did this reference name?" (W-4).
6. A carrier for the kind of statement a practice is (B-5).
7. A governance reference on the records of coordinated work, on the
   consumer's side (X-5).

And one case, not a mechanism: a Charter for work outside software (B-14).

#### 5. Evidence against the working concerns

The commission asks that the Architect's concerns be challenged as well
as supported.

- **That Charter avoided structural complexity.** *Against:* Hidden
  Treasure counted 85 decision records, about 56 of them amended, 118
  recorded divergences from Core's implementation, and one decision
  reversed twice (dated; HT-G). Crime Scene found its doctrine precise at
  the top and imprecise below it. Three rows above (A-16, A-17, A-21) show
  a consumer's assumptions inside the provider's design. *For:* nothing
  here needed replacing, the diagnostic design is coherent, and Charter
  corrected A-21 and its authority records itself. *Not assessed:* the
  sources.
- **That Charter's independence explains its manageability.** Not
  testable from this evidence. It remains the plausible explanation the
  Architect called it.
- **That integration would calcify Core's history into Charter.** *For:*
  A-16 and A-17 already exist, and the worklist's alternative "take the
  published contract as the intended one" would fix them. *Against:*
  Charter's own rule is that its model is canonical and Core aligns later
  through a generated client (page 3, R-3), and Open Packs' rule is to
  align to Charter and not to Core. The stated direction in both
  repositories already runs the right way.
- **That Open Packs has become structurally complex.** *For, in the
  form:* content, digests, manifests, source files, presets, graph shards
  and two layouts for graph data in one collection (survey). *Not
  assessed here:* whether that complexity is unnecessary, and anything
  about intellectual loss. Both are the Open Packs specialist's.

### F.5 Evolutionary adoption alternatives (page 7, in full)

Five alternatives, AA-1 to AA-5. The sixth, AA-6, is in F.9, section 5, and this session proposes that it replace AA-4 in the comparison. None is ratified; the choice for existing work is the open matter the Architect names as "initial integration responsibility and transitional activation arrangement".

#### 1. Six things that need not coincide

The commission asks that these be kept apart. For this subject they are:

| | What it is, here | Whose | Tied to a release? |
|---|---|---|---|
| **Architectural evolution** | Settling the meanings: what an answer carries, what an activation records, who is the authority for what (page 5; the decisions on page 8) | The Architect, in Wayfinder | No |
| **Engineering dependencies** | What must exist before something else can be built or shown: content that loads, a paired release, a standalone start | Each component | To that component's own releases only |
| **Incremental capability adoption** | A consumer starting to use one collaboration (say K-3) for some of its work | Each consumer | Not necessarily |
| **Transfer of operational responsibility** | The moment at which, for given work, what is in force and what applies are no longer answered by the consumer's own ledger and resolution | The Architect authorises; the reference reserves it to "an authorised transition" | Plausibly, for existing work |
| **Retirement of superseded mechanisms** | Removing a consumer-side copy once nothing relies on it | The consumer's maintainers | After transfer; later is acceptable |
| **Release sequencing** | Which numbered release carries what | The Architect | By definition |

**Interpretation.** Only the fourth is the thing the 4.0/5.0 separation
most naturally protects: existing users' existing work should not change
its governing authority inside a stabilisation release. The first three
can proceed without touching it. The fifth cannot precede it.

#### 2. Two thresholds

The commission asks that the prerequisites for an initial useful
collaboration be told apart from those of a complete transfer.

##### What a first useful collaboration needs

"Useful" in the reference's sense: someone reaches a goal of their own.
One consumer, one kind of work, K-3 only.

| Needed | State, as far as known |
|---|---|
| Content that the resolver can read | Reported fixed in December; a paired release is planned (page 1, P-11; Charter's M3) |
| A way to start and reach the capability without another component | Charter's M1 and M2; waits on an operator ruling (page 4, N-5, D-J) |
| A consumer that can state its circumstances, or work that follows a recipe | Any recipe-following work today. Other work needs A-4 or accepts a wide answer |
| The consumer keeps the reference with its record of the work | A matter for the consumer. A direct-operation record in Core already has the place (X-4) |
| Force either honest or visibly absent | Absent today (A-5), which is acceptable if the consumer treats every item as advice. It becomes unacceptable when anything depends on "binds" |

Nothing in this list needs an architectural decision. It needs D-J and
the engineering already planned.

##### What a complete transfer of operational responsibility needs

For given work, the consumer's ledger and resolution stop being the
authority.

| Needed | Why | Rests on |
|---|---|---|
| The intended contract is identified | Otherwise "adapt" has two readings | D-A |
| An answer carries adopted force, and a suggestion is not a selection | A consumer that gates work on "binds" must be able to trust it | D-C; A-5, A-6 |
| An activation records a decider and a basis | Otherwise authority moves to a store that cannot say who decided | D-F; A-8 |
| Nothing is silently switched or held | Work in flight under a consumer's users | D-I; A-11 |
| A change says what changed | Coordinators must decide what it means for work in flight | A-12 |
| "Could not answer" is as narrow as the fault, and its consequence is stated | A shared failure must not stop unrelated work, or pass as "nothing applies" | A-19; governance for the context |
| Offline and recovery behaviour of a copy is defined | The guarantee the local ledger gives today must survive | WG-10; X-1, X-2 |
| The reference is kept by the consumer's records, for all its arrangements | Otherwise earlier work becomes unintelligible at the moment of transfer | X-5 |
| Existing activations are carried over, or deliberately re-established | A transfer is itself a change in what is in force unless shown otherwise | Not designed |
| The Architect authorises it | **Decided**: "The current authority remains in effect until an authorised transition establishes its successor and preserves the applicable guarantees" | — |

**Interpretation.** The distance between the two thresholds is large, and
almost all of it is meaning and guarantees, not integration code. That is
an argument for doing the first early and the second deliberately.

#### 3. Adoption alternatives

Five ways a consumer could come to use the intended collaborations. They
are described for any consumer; Core is the example where one is needed.
They are not exclusive.

##### AA-1. Content first, with no resolution

People and agents use the material directly: a page per pack, and a page
per selected Charter (B-15). No capability is asked what applies.

| | |
|---|---|
| **Gives** | Immediate utility to anyone, with no service. Exercises K-1 and the reading half of K-2. Forces the material to be intelligible on its own (WG-1), which every other alternative also needs |
| **Costs** | No narrowing, no force, no change notice. A page can go stale |
| **Touches** | Open Packs content and rendering. Nothing in Core. Nothing that a release strategy governs |
| **Transitional mechanism** | None |
| **Exit** | None needed. It remains useful afterwards as the human-readable form |

##### AA-2. New work first

The capability is used only by work that has no existing governance
mechanism to displace: an Undertaking coordinated by hand, the manual
composition experiment, Wayfinder's own ways of working, a directly
invoked operation, work outside software.

| | |
|---|---|
| **Gives** | Real use of K-2, K-3 and K-5 with no coexistence: for any piece of work there is exactly one authority. Tests the question that a Mission-shaped consumer would not (D-B). Evidence of generality |
| **Costs** | Says little about the hard case, existing Mission work. Needs a consumer that is not Core, or a part of Core that today has no governance resolution of its own |
| **Touches** | Charter's standalone use; a first Charter outside software. Whether any Core surface is involved is a separate, later choice |
| **Transitional mechanism** | None |
| **Exit** | Not applicable: nothing is superseded |

##### AA-3. Read beside

A consumer asks what applies and records the reference beside its
existing resolution. Its behaviour still follows its own engine.

| | |
|---|---|
| **Gives** | The reference appears in the consumer's records early (X-5), which K-6 needs anyway. Differences between the two answers become visible as evidence |
| **Costs** | Two answers for the same work, one of them ignored. The differences are evidence about two implementations, which the commission says is not the measure of either. It invites reconciling the provider to the consumer. A transitional mechanism with no natural end |
| **Touches** | The consumer's main line |
| **Transitional mechanism** | The comparison itself |
| **Exit** | Must be stated in advance: a date or a question answered, after which it is removed. Without that it is the kind of mechanism "whose continued necessity cannot be established" |

##### AA-4. By kind of content

A consumer takes some kinds of content from the capability and keeps
others on its own ledger: for instance vocabulary and style guidance
first, binding rules and recipes later.

| | |
|---|---|
| **Gives** | Early real dependence with low stakes. Each fact still has one authority, because the split is by kind |
| **Costs** | "What applies" is then assembled from two sources by the consumer, which is combination done outside the Charter problem space. The boundary between kinds becomes a compatibility surface to maintain. Advisory kinds are also where an un-narrowed answer costs most |
| **Touches** | The consumer's resolution, in its main line |
| **Transitional mechanism** | The split and its assembler |
| **Exit** | Transfer of the remaining kinds. Retirement of the assembler |

##### AA-5. One transfer

For a consumer's existing work, authority moves once, for everything,
after the capability and its content have been proven independently and
the second threshold is met.

| | |
|---|---|
| **Gives** | No coexistence and no transitional machinery. One moment at which guarantees are checked. Fits the release planning assumption without strain |
| **Costs** | Late feedback about the consumer's own adaptation. Risk concentrated in one change. Everything in the second threshold must be true at once |
| **Touches** | The consumer, at one release boundary |
| **Transitional mechanism** | A carried-over or re-established set of activations; a local copy for recovery |
| **Exit** | Retirement of the consumer-side engine and ledger as authority (section 5) |

#### 4. How the alternatives combine

| | AA-1 content first | AA-2 new work first | AA-3 read beside | AA-4 by kind | AA-5 one transfer |
|---|---|---|---|---|---|
| Needs an architectural decision first | No | D-J; D-B to be tested by it | No | D-A, D-C | All of the second threshold |
| Changes Core's main line | No | Not necessarily | Yes | Yes | Yes, once |
| Coexistence of two authorities for the same work | No | No | In appearance | No, by kind | No |
| Transitional machinery | None | None | Yes | Yes | Little |
| Informs the meanings still open | A little | Most | Misleadingly | Some | Too late to |
| Fits the 4.0/5.0 assumption | Independent of it | Independent of it | Needs a view | Needs a view | Yes |

**Interpretation.** AA-1 and AA-2 are independent of the release
strategy, need no transitional mechanism and produce the evidence the
open decisions lack. They are compatible with either AA-4 or AA-5 later.
AA-5 is the natural reading of the present planning assumption for
existing Mission work. AA-3 is the one alternative that works against the
commission's own direction of reasoning, and would need a strong and
bounded reason.

**Recommendation (advice).** AA-1 and AA-2 now. Hold the choice between
AA-4 and AA-5 for existing work until the second threshold is nearer and
the Legacy and Decalcification work has shown what Core's consuming side
then looks like. Do not adopt AA-3 as a standing arrangement.

**On Legacy and Decalcification.** This session has no evidence of how
far that work has changed Core's consuming side since the revisions
Hidden Treasure read. If it separates Core's resolution of guidance from
the rest behind one boundary, AA-5 becomes cheaper and AA-4 loses most of
its appeal. If it does not, AA-4 may be the only incremental route. That
is a question for the Legacy environment, through the dispatcher.

#### 5. Retirement

What would be superseded after a transfer, the guarantee each carries
today, and where that guarantee would then live. Dated evidence; see
page 6, section 3. None of this is proposed for any release.

| Superseded, as authority | Guarantee it carries today | Where the guarantee would live | Can be retired when |
|---|---|---|---|
| The consumer's own resolution of guidance (X-1) | An answer where the work is, offline; refusal when governance cannot be read | The capability's answer, with a copy that names its revision | No work of that consumer asks it |
| The consumer's activation ledger (X-2) | What is in force survives the loss of any service; recovery | The record of activations; the local copy for recovery and comparison | Existing activations are carried over or re-established, and a recovery has been shown |
| Duplicate kind and relation vocabularies, and a second pack format | Content is checked near its author | The checker, called where needed (A-14) | No reader of the old form remains |
| A consumer-side default of "everything applies" (X-6) | A useful start with no decisions | A named starting selection (B-7), once the policy point is decided | The reference's open point is settled |

Retirement can lag transfer without harm, as long as the retired-to-be
copy is plainly a copy. What must not lag is the removal of any
comparison or assembly mechanism introduced by AA-3 or AA-4.

#### 6. What this page does not settle

- **Which consumer integrates first.** The Architect's (D-G; the
  worklist's D-14).
- **When.** Nothing here has a date.
- **How existing activations would be carried over.** Not designed.
- **Anything about Events.** No collaboration on page 5 needed general
  distribution of events; a change fact has a named addressee.

### F.6 The thirteen decisions referred to the Architect

All thirteen, each with question, why it matters, evidence, alternatives, recommendation and what is blocked. They were written in four places and are reproduced in the order written: D-A to D-H (page 3), D-I and D-J (page 4), D-K and D-L with the restatement of the others (page 8), then D-C as amended, D-K as widened and D-M (page 9). **Current status of each is in F.1.** Where a decision cites Q-n, the alternatives are in F.8.

#### F.6.1 D-A to D-H, as first written (page 3)

"Blocked" below means: work that cannot responsibly proceed until the
decision is taken. Where nothing is blocked the entry says what proceeds
meanwhile, and what the decision would otherwise be settled by.

##### Summary

| | Decision | Recommendation in one line | Blocks |
|---|---|---|---|
| D-A | What the "intended Charter contract" is | Charter's published contract is its technical contract; the semantic contract is stated in Wayfinder; the differences are named and examined, not assumed to be Core's | The first automated integration. Not standalone use |
| D-B | Whether a recipe may be the required address of "what applies" | No: a recipe is one way to state the work's circumstances | A first consumer that is not a Mission. Not Mission consumers |
| D-C | Where force comes from | The author states design intent; adoption states force; the answer carries adopted force with its source | Honest answers; the direction of Open Packs' recalibration |
| D-D | Whether an item may declare its own precedence | No: precedence is stated by whoever adopts | Nothing |
| D-E | Which contexts Charter combines, for now | The pack layers only, said openly; revisit with a second scenario | Nothing |
| D-F | Selected, in force, and whose decision | A recorded, asserted basis on each activation now; a selected Charter as its own thing left open | Nothing |
| D-G | The first Charter outside software, and the first consumer | Give the undertaking pack its content, as a deliberate generality case; choose the consumer with D-B in view | Charter's M4 and M6 slices, by Charter's own plan |
| D-H | Which is the centre: service, answer or catalogue | The answer; cheap steps of the others first | Nothing; it orders everything else |

##### D-A. What the "intended Charter contract" is

**Question.** The worklist asks whether the Charter service's design is
the intended contract that Core adapts to, and where that contract is
described
([entry](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#the-contracts-core-adapts-to)). In
the terms of ADR-0006: is Charter's published OpenAPI contract the
*technical* contract only, with the *semantic* contract stated in
Wayfinder, and are the differences between them Charter's to examine?

**Why it matters.** ADR-0004 obliges the consumer to adapt. If the
published contract is taken whole as the intended one, the consumer must
adapt to a question addressed to a recipe, an answer without force and
three fixed levels (C-4, C-6, C-9), each of which differs from the
reference. "Adapt to the contract" would then pull against "a Mission Type
is not a prerequisite".

**Evidence.** Page 1, section 4: a first reading of the technical
contract against the semantic one. Charter has already moved its records
to the Architect's direction twice, by explicit supersession (C-12).
Limits: the semantic contract is mostly Candidate; the Java sources and
most decision records were not read.

**Alternatives.**

1. *The published contract is the intended contract.* Nothing to decide.
   Every difference is the consumer's.
2. *Technical and semantic contracts are told apart, and the differences
   are named.* Wayfinder's collaboration contracts 2 and 3 are the
   semantic contract. Charter's OpenAPI is the technical one. Differences
   are examined case by case, as ADR-0004 Part B already provides.
3. *The service is recorded design knowledge*, and the intended contract
   is written fresh.

**Recommendation.** The second. It is what ADR-0006 already says, applied.
It asks Charter to examine four named differences and does not ask Core to
adapt to them.

**Blocked.** The first automated integration relies on it. Standalone use,
the manual experiment and everything in Open Packs do not.

##### D-B. May a recipe be the required address of "what applies"?

**Question.** Is it acceptable, as intended architecture, that asking
what governs a piece of work requires naming a Mission Type and one of
its actions?

**Why it matters.** It decides whether directly invoked work and a
Governed Operation can ask Charter anything narrower than "everything in
force", and whether "work is governed, whatever coordinates it" has a
realisation. It also shapes how every pack author states applicability.

**Evidence.** C-4, read directly from the contract. Decided statements
B-3 and B-7. *Dated:* Core delivered 35 of 38 directives where the graph
scopes 12 (HT-G headline 6), which shows what an un-narrowed answer costs.

**Alternatives.** Q-1 a, b and c on
page 2.

**Recommendation.** No. The meaning to fix is: the question is addressed
by the work's stated circumstances, and a recipe with an action is one
such circumstance. How Charter realises that (Q-1 b or another way) is
Charter's design.

**Blocked.** A first consumer that is a direct operation or anything
without a recipe. A Mission-shaped consumer is not blocked. If left
undecided, the question is settled by whichever consumer integrates
first.

##### D-C. Where does force come from?

**Question.** When the answer says that a practice binds or advises,
whose statement is that: the practice's author, or whoever adopted it for
the context? And is "may not be deselected" the same as "binds the work"?

**Why it matters.** The reference makes force part of the answer and
places it with the adopter (B-13). Today an author's default is declared
on 50 of 63 directives as `required` and reaches no answer (P-3, C-6).
The two components will each repair their half; without a ruling the
halves may not meet. Open Packs' recalibration, now under review, needs
to know what the field it is recalibrating means.

**Evidence.** C-6 and C-7, read directly. P-3, counted directly. P-4,
relayed and unverified. FA5: "Force per item is not carried by anything
that exists." Open Packs' own decision title, "directive enforcement is a
pack-supplied default" (body not read).

**Alternatives.** Q-2 a, b and c on
page 2.

**Recommendation.** Q-2 b as the meaning: the author states the adherence
a practice is designed for; adoption states its force here; the answer
carries the adopted force and where it came from. "May not be deselected"
stays a separate fact. Until adoption can state force, an answer should
not present an author's default as binding.

**Blocked.** Not the recalibration itself, which is worth doing under any
alternative. Blocked: carrying force in the answer, and so the
"guarantees are understood" condition for a first integration.

##### D-D. May an item declare its own precedence?

**Question.** Does a practice's own text ("where other doctrine
contradicts it, this directive prevails") have standing when expectations
are combined?

**Why it matters.** `DIRECTIVE_056` is the Architect's engineering
directive and is applied in Wayfinder, Charter and Open Packs. In
Wayfinder it prevails by the Architect's direction. In the pack it
prevails by its own sentence, and a shipped preset omits it (P-5). If
self-declared precedence stands, any pack can ship an item that overrides
an adopter's choices. If it does not, 056's precedence needs a real
carrier.

**Evidence.** P-5, read directly. Candidate rule 6 of the
[rules of combination](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#rules-of-combination).
The relayed review note that contradictions in the packs "are arbitrated
… rather than removed" (unverified).

**Alternatives.**

1. *It stands*: precedence is content like any other.
2. *It does not*: precedence is stated only by whoever adopts, and an
   item's own claim is advice to the adopter.
3. *It stands only within the pack that makes it.*

**Recommendation.** The second. It follows from force belonging to the
adopter. For 056 it would mean that each context adopts it as binding,
which the three repositories already do in their own governance.

**Blocked.** Nothing. It bears on how Open Packs writes scope text.

##### D-E. Which contexts does Charter combine, for now?

**Question.** The disposition places the combination of expectations
within the Charter problem space. For the next step, is it acceptable
that Charter combines only what its pack layers hold and says so, leaving
the terms of an Undertaking and anything outside packs to the asker?

**Why it matters.** The alternative is to build a combiner on six
Candidate rules that rest on one scenario. Deciding "not yet" explicitly
keeps a known limit from being read as the design.

**Evidence.** C-9. The reference's own caution on the rules
([what the design does not yet answer](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#what-the-design-does-not-yet-answer)).
First Assembly's "retain … not a universal rule".

**Alternatives.** Q-3 a, b and c on
page 2.

**Recommendation.** Q-3 a now, with the answer naming the contexts it
considered. Revisit when a second scenario exercises the rules. The two
policy points already on the worklist (whether an Undertaking's terms
bind; what applies where nothing was selected) are unaffected.

**Blocked.** Nothing.

##### D-F. Selected, in force, and whose decision

**Question.** Must "a Charter that is selected and not in force" exist as
something two people can inspect through Charter? And should a change to
what is in force record whose decision it was and on what basis, as
asserted by whoever makes it?

**Why it matters.** The reference calls activation an authorised decision
and keeps selection apart "because a different party may have to act".
Today the record cannot say who activated anything (C-10). In a shared
service that is the difference between governance and configuration.

**Evidence.** C-10 and C-11. HT-G: "technical permission standing in for
organisational authority". The reference's position that identity is
asserted, not verified.

**Alternatives.** Q-4 a, b and c on
page 2.

**Recommendation.** Q-4 a now: a recorded, asserted basis on each change,
and the dry run as the candidate. Leave Q-4 b to the composition design,
where it is already weighed.

**Blocked.** Nothing for a single user. It should be settled before a
service is shared by people who do not all hold the same authority.

##### D-G. The first Charter outside software, and the first consumer

**Question.** Charter's delivery plan waits on the Architect twice: for
the content of the undertaking pack (its A2) and for the first consumer
(its A1, the worklist's D-14). Should the undertaking pack be given its
content as a deliberate first case outside software, and should the first
consumer be chosen with D-B in view?

**Why it matters.** Both are already the Architect's by Charter's plan,
and both shape evidence that is otherwise missing: no Charter outside
software exists (P-8), and the first consumer will settle D-B by default.

**Evidence.** C-20, read from the plan's headings and decision table; the
bodies of the slices were not read. P-8. The
[roadmap](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/roadmap.md#next-a-manual-composition-experiment)
prefers an undertaking that is "not software".

**Alternatives.**

1. *Give A2 now; choose A1 when the experiment has a usable crossing*
   (Charter's plan as it stands).
2. *Give A2 with a stated second purpose*: record where the model strains
   outside software (Q-8 a), in addition to serving the experiment.
3. *Decide A1 first*, so that the pack is shaped for the consumer.

**Recommendation.** The second. It costs a paragraph in the brief. For A1,
no recommendation on which consumer; only that the choice is made knowing
that a Mission-shaped first consumer leaves D-B untested.

**Blocked.** By Charter's own plan, M4 waits on A2 and M6 on A1. Nothing
else waits.

##### D-H. Which is the centre?

**Question.** As the two components evolve, which is treated as the
stable thing the rest serves: the service and its resource model, the
neutral answer on what applies, or the catalogue as something people
read?

**Why it matters.** It orders the other choices and says what "Charter
usable on its own" is measured against. It is a statement of direction,
not a design.

**Evidence.** The three routes
and their trade-offs. All of it is this session's analysis.

**Alternatives.** Routes A, B and C; or no stated centre, letting each
repository proceed.

**Recommendation.** B, the answer, as direction. The steps of A and C that
B does not undo can go first; they are listed at the end of page 2.

**Blocked.** Nothing.

#### F.6.2 Matters not for decision now, and referrals to others (page 3)

##### Not for decision now

- **How an earlier answer is reconstructed** (Q-5). The Architect's
  direction is not to choose a mechanism prematurely, and Charter's
  ADR-0085 records it. The manual experiment could record which of three
  things it in fact relied on: asking Charter again, the sources, or a
  kept copy.
- **Where establishing stops and delivering starts** (Q-9 c). Left to the
  experiment by the Architect's answer. Q-9 b draws no such line and
  could be proposed by Charter at any time.
- **Recipes and binding governance** stays as the worklist has it; Q-6 d
  is an addition to its alternatives, for whoever takes that entry up.

##### Referrals that are not the Architect's

Reported to the dispatcher. None was acted on here.

| | Matter | For |
|---|---|---|
| R-1 | **Wayfinder's plan pages are behind Charter's records.** [Strategic direction](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/strategic-direction.md#what-the-direction-says-about-charter) and [dependencies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/charter-integration-dependencies.md#live-governance) still say Charter's ADR-0033 calls the local file "the source of truth" and that the Charter team "has been asked to examine" it. Charter accepted ADR-0084 and ADR-0085 on 5 December 2026, superseding those parts. The pages are plans with dated labels, so this is drift, not error. | Wayfinder's curator |
| R-2 | **Charter's glossary contradicts its own ADR-0084** on the Active Charter (C-13). The [cartography correlation](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/cartography/capabilities-and-realisations.md) already noted it at an earlier revision. | Charter triage |
| R-3 | **A rule that could be misread, noted and not judged a conflict.** Charter's `AGENTS.md` (line 22 on, read directly) says: "The charter's model is canonical. When a shape changes, define the rationalized shape and replace the old one outright: no deprecation window, no legacy reader beside the new one, no 'core first' ordering. `spec-kitty-open-packs` follows the model; core aligns later through the generated client." This session reads it as a rule about data shapes inside Charter's own model, which agrees with ADR-0004. It says nothing about moving operational authority from Core's ledger, which Wayfinder's Decided position reserves to an authorised transition. No material conflict between repository guidance and Wayfinder guidance was found. | The dispatcher, for information |
| R-4 | **Two counts of `required` directives differ**: 50 of 63 counted here over `packs/**/*.directive.yaml`; 47 of 63 in the relayed review note. Probably a difference of scope. | Open Packs content review |
| R-5 | **A hypothesis worth a quick check by someone who knows the sources**: that resolution is a function of packs, activation document and question, and could run without the register (page 1, section 5.1). Q-5 b and Q-10 b rest on it. | Charter triage |
| R-6 | **The two repositories pin each other at commits behind both heads, with no release tag** (P-11). Charter's plan already tracks a paired release candidate (M3). | Charter triage; Open Packs |
| R-7 | **Recalibrating declared force is worth doing under every alternative**, but passing today's values into answers before it is done would mislead (page 1, section 5.2). | Open Packs content review; Charter triage |

#### F.6.3 Where this session read a "possible conflict" more narrowly; D-I and D-J; the consolidated list of ten (page 4)

##### Where this session reads a "possible conflict" differently

The triage reports each row as "a report, not a choice". Two of its
possible conflicts look narrower on this session's reading.
**Interpretation**, offered for the Architect to confirm or correct.

- **Revision uptake (triage 5.2).** Charter's ADR-0085 makes live
  adoption the *default* and keeps a pin as an operator's choice. The
  reference's Candidate reading is: "Live adoption is the default. Which
  revision is in force, and whether it is taken up at once, at a boundary
  or only on adoption, is a governance decision by whoever holds the
  authority" ([evolution and applicability](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#evolution-and-applicability)).
  A default with an explicit pin does not assume universal adoption or
  universal pinning. The records agree. What differs is the service as
  built: a pin is not honoured and is dropped without a decision (N-3),
  which is "silently switched". That is a gap Charter has already named,
  not a disagreement about meaning. What neither side has is uptake "at a
  boundary".
- **Rules of combination (triage 5.3).** Layer order with locks and
  required floors is, in the reference's own words, "one realisation …
  where contexts are in fact layered". No conflict there. The real
  difference is N-2: with nothing selected, everything applies. The
  reference holds that as a Candidate with two stated alternatives, and
  records the existing behaviour as "evidence of current behaviour, which
  stays in force operationally". So it is an open policy point, already
  on the worklist, and not a conflict.

##### Two further decisions

##### D-I. Revision uptake

**Question.** Is "live by default, or an explicit pin" (Charter ADR-0085)
an acceptable realisation of the direction that neither universal pinning
nor universal immediate adoption is assumed? And is a pin that cannot be
honoured to be refused or surfaced, never dropped?

**Why it matters.** A pin is a governance decision by whoever holds
authority. Dropping it replaces that decision with a default, without
anyone deciding. It also decides whether Charter needs a third mode,
uptake at a boundary, before 1.0.

**Evidence.** Charter ADR-0085, status and context, read directly: "The
service as built does not yet honor this"; a pin not held is "dropped into
`droppedPins` by any write other than a create". Triage row 5.2. The
Decided direction of 8 December and its Candidate reading, linked above.

**Alternatives.**

1. *The records agree; the gap is engineering.* Confirm the reading above.
   Charter closes the gap its own record names.
2. *The binary is too narrow.* Uptake at a boundary (of an Undertaking, of
   a piece of work) is part of the meaning, and the contract should be
   able to say it.
3. *Leave it to the first consumer.*

**Recommendation.** The first, with one sentence of direction added: a pin
that cannot be honoured is told to whoever set it, and nothing is taken
up in its place without a decision. The second is worth holding for the
entry on
[recipes and binding governance](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#recipes-and-binding-governance-in-charter),
where "work in flight keeps the recipe revision it started with" already
needs it.

**Blocked.** Nothing. If left, a shared service will switch governance
under people who believe they pinned it.

##### D-J. Standalone use as an intended arrangement

**Question.** "Charter stays useful on its own, to any client" is
Decided. Charter's accepted ADR-0011 has its service started by Core, one
per worktree. Is a Charter that needs no other Spec Kitty component to
start it part of the intended contract, so that no reading of the
contract may presuppose Core as the launcher?

**Why it matters.** Deployment is Charter's to decide
([ADR-0006](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/adr/0006-component-contracts-and-semantic-authority.md)).
Independent utility is not. Until the two are told apart, the first
slices of Charter's delivery plan wait on an operator decision (O6) that
is really the application of a direction already given.

**Evidence.** N-5 and N-6, relayed. Page 1, C-3 and section 5.1. The
[dependencies page](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/charter-integration-dependencies.md#1-a-stable-independently-usable-charter):
"Its defaults assume Core's launcher". Charter ADR-0011 was not read here.

**Alternatives.**

1. *Standalone is a supported arrangement of equal standing.* How it is
   packaged (per person, per worktree, hosted, or with no daemon at all,
   Q-10 b) is Charter's choice.
2. *Standalone is for experiments;* the intended arrangement is the
   daemon Core starts.
3. *No ruling;* O6 is decided inside Charter.

**Recommendation.** The first. It restates B-1 for deployment and takes
nothing from Charter's authority over how.

**Blocked.** By the triage's account, Charter's M1 and M2 slices, through
O6. Nothing in Open Packs.

##### One consolidated list

The triage asks for five matters to go to the Architect. Page 3 prepared
eight. Together, without duplicates, ordered by what they block:

| | Decision | Charter triage row | Prepared on | Blocks |
|---|---|---|---|---|
| 1 | What the "intended Charter contract" is, and who settles Charter's meanings | 5.7 | D-A | First automated integration; what a 1.0 contract mints |
| 2 | Standalone use as an intended arrangement | 5.5 | D-J above | Charter's first delivery slices |
| 3 | The first Charter outside software, and the first consumer | (its A1, A2) | D-G | Charter's M4 and M6 |
| 4 | Where force comes from; a suggestion is not a selection | 5.4 | D-C, with N-1 | Force in answers; Open Packs' recalibration |
| 5 | Whether a recipe may be the required address of "what applies" | (not raised) | D-B | A first consumer that is not a Mission |
| 6 | Selected, in force, and whose decision | 5.9 | D-F | A shared service |
| 7 | Revision uptake | 5.2 | D-I above | Nothing |
| 8 | Which contexts Charter combines for now; what applies where nothing was selected | 5.3 | D-E, with N-2; the [worklist entry](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#how-expectations-from-several-contexts-combine) | Nothing |
| 9 | Whether an item may declare its own precedence | (not raised) | D-D | Nothing |
| 10 | Which is the centre: service, answer or catalogue | (not raised) | D-H | Nothing; it orders the rest |

The first three are the ones on which other people's work waits. Number 1
comes first for a second reason, which the triage also gives: until it is
settled, it is not clear whether the remaining questions are the
Architect's to answer or Charter's.

Two of the triage's rows need no decision. Authority over the Active
Charter (5.1) is aligned, with documentation drift in Charter that the
triage and page 3 (R-2) both record. Change notices (5.6) are compatible
as long as carriage stays generic; that a notice does not say *what*
changed is a gap page 1 also found (section 4, X-17 and X-18).

#### F.6.4 The decisions restated against the intended collaborations; D-K and D-L (page 8)

The ten on page 4
stand. The second pass changes how four of them are best put, and adds
two. Each entry on pages 3 and 4 keeps its evidence, alternatives and
recommendation; only the differences are given here.

| | Decision | What the second pass changes | Blocks |
|---|---|---|---|
| D-A | What the intended Charter contract is | It can now be put concretely: are the contracts of page 5, once corrected by the Architect, the semantic contract, with Charter's published contract as the technical one? Page 6, section 1 is then the list of differences to examine | Transfer. Not first use |
| D-B | A recipe as the required address | Restated as W-1: the question states circumstances, and a recipe step is one of them | A consumer that follows no recipe |
| D-C | Where force comes from | Restated as R1 against R5: the author states designed adherence, adoption states force. Adds WG-5: a suggestion is never presented as a selection | Force in answers; the meaning of the field Open Packs is recalibrating |
| D-F | Selected, in force, whose decision | Restated as W-2 and W-3 | A shared service; transfer |
| D-I | Uptake | Restated as W-6 and W-7, with "at a stated boundary" as the place where the open question on recipes in flight can later be answered | Transfer |
| D-J | Standalone use as intended | Sharpened by page 6, A-16: a consumer's start-up arrangement is not part of the provider's contract | Charter's first slices |
| **D-K** (new) | **Consumer mechanisms named in the provider's contract** | See below | Nothing now; a 1.0 contract |
| **D-L** (new) | **The shape of adoption for existing work** | See below | Nothing now |

D-D, D-E, D-G and D-H are unchanged.

##### D-K. Consumer mechanisms named in the provider's contract

**Question.** Charter's packs contract fixes names that belong to one
consumer: six built-in guards, and skills that expand to that consumer's
command line. Should the intended contract be free of any one consumer's
mechanisms, so that a recipe names a check and each consumer binds it?

**Why it matters.** This is the commission's concern about calcification
in a place where it has already happened, in a small way. A 1.0 contract
would make it permanent. It also decides whether a second consumer can
use a recipe at all.

**Evidence.** Page 1, C-18, read directly from the schemas. Page 6, A-17
and the table of what must not be carried into Charter. *Limit:* the
decision records that introduced these names were not read; there may be
a reason this session has not seen.

**Alternatives.**

1. *Free of them.* The contract says that a recipe may require a named
   check; names are content, and binding is the consumer's.
2. *Keep them as a declared, closed list for one consumer*, in a contract
   set of its own.
3. *Leave them.* They work for the only consumer there is.

**Recommendation.** The first as the meaning; the second is an acceptable
way to get there. It is Charter's to say how.

**Blocked.** Nothing now. It should be settled before a contract is
called 1.0.

##### D-L. The shape of adoption for existing work

**Question.** For work that a consumer already governs with its own
ledger and resolution, is authority to move once, at a release boundary
(AA-5), or by kind of content (AA-4)? And is running two answers side by
side (AA-3) excluded as a standing arrangement?

**Why it matters.** It decides whether transitional machinery is built at
all, and where. It is the place where "release sequencing" and "transfer
of operational responsibility" meet.

**Evidence.** Page 7, sections 3 and 4.
All of it is analysis; none of the alternatives has been tried. This
session has no current evidence about Core's consuming side.

**Alternatives.** AA-4; AA-5; decide later, with AA-3 excluded now.

**Recommendation.** Decide later. Exclude AA-3 as a standing arrangement
now, because it invites reconciling the provider to the consumer. Ask the
Legacy environment what its work does to the cost of AA-5.

**Blocked.** Nothing. The release planning assumption stands either way.

#### F.6.5 D-C as amended, D-K as widened, D-M (page 9)

##### D-C, as amended. Where force comes from

**Question, with its added clause.** When an answer says that a practice
binds or advises, whose statement is that? Three parties speak today
through one field: the author (how much it matters), whoever adopts it
(its force here) and whoever asks for the work (how strictly, for this
work). Are these three statements, each with its own carrier?

**Added evidence.** Section 3 above, relayed. The Charter specialist's
caution (S-2): for a public author's default this is a change of model.

**Alternatives.** Those of page 2, Q-2, and one more: *restore the
requester's setting only* as a preference stated with the work, and leave
the author's value as it is.

**Recommendation.** Three statements. The author's value is importance
and is never force by itself. Adoption states force. A requester's
strictness is a preference within the discretion adoption leaves. This is
a model change and should be decided as one, before anything is built on
the present value.

**Blocked.** As before: force in answers. Not Open Packs' review of what
each author means, which serves any outcome.

##### D-K, as widened

Page 8 asked whether the intended contract should be free of one
consumer's mechanisms, citing two. The specialists add: worktree identity
and consumer configuration on the wire (A-24), a vocabulary guard in Open
Packs that mirrors Core's tests, and the fields listed in section 4. The
question and the recommendation stand. The scope is wider than page 8
said, and part of it becomes D-M.

##### D-M (new). Workflow definitions and practices

**Question.** Is the configuration by which one coordinating tool follows
a recipe (states, guards, paths, prompts, templates) part of the
offering's form and of the Charter domain's meanings, or is it that
tool's own, which an offering may distribute without defining?

**Why it matters.** It decides what "a pack" is for a second consumer and
for a reader with no tool. It decides how much of the present form a 1.0
contract must freeze. It is the largest instance of the commission's
concern that a consumer's history enters the provider. It also bears on
the worklist's entry on recipes and binding governance, which asks how
Mission Type, Mission definition and Charter revisions relate.

**Evidence.** Section 4 above, relayed from the Open Packs specialist.
The reference's own distinction between a recipe and a Mission definition.
Page 1, P-7 and C-18, read directly. *Limit:* nobody has tried to write a
recipe in the reference's sense and derive a tool's definition from it.

**Alternatives.**

1. *All of it is offering.* As now. One form, one place. The form carries
   one tool's lifecycle.
2. *The recipe is offering; the interpreter's definition is the
   coordinating capability's.* The definition names the recipe it follows
   and the interpreter it is for. It may travel in a pack. The Charter
   domain defines neither its states nor its guards.
3. *All of it is the coordinating capability's.* Charter holds no
   recipes. Against the reference's Candidate that Charter holds and
   offers Mission Types.

**Recommendation.** The second. It is the reference's own distinction,
applied. It asks for no move of files now; it asks that the meaning be
settled before the form is frozen or `foundation` is reorganised.

**Blocked.** Page 8's U-7. Nothing else.

##### The consolidated list

Thirteen: the ten of page 4, D-K and D-L of page 8, and D-M. D-C is
amended and D-K widened. Order by what is blocked is unchanged at the
top: D-A, D-J, D-G.

### F.7 Dependencies and recommended initial undertakings (page 8)

U-1 to U-7 as written, with the dependency diagram. U-8 and the adjustments to U-1, U-6 and U-7 follow from page 9. Only U-1 is authorised, in the narrower form quoted in F.1; see F.2, conflict 4. In the diagram, D-J is now decided.

#### Dependencies

What needs what. An arrow reads "is needed by". Boxes with a double
border are the Architect's decisions; the letters are those of
page 3 and
page 4.

```mermaid
flowchart LR
    DJ[["D-J standalone use is intended"]]
    DA[["D-A what the intended contract is"]]
    DC[["D-C where force comes from"]]
    DB[["D-B a recipe as the address"]]
    DG[["D-G first Charter outside software; first consumer"]]
    DF[["D-F decider and basis"]]
    DI[["D-I uptake"]]

    U1["U-1 Honest material"]
    U2["U-2 A standing start"]
    U3["U-3 A Charter you can read"]
    U4["U-4 A first Charter outside software"]
    U5["U-5 The answer, stated"]
    U6["U-6 What the answer says of each item"]
    U7["U-7 Foundation means foundation"]

    T1("First useful collaboration")
    T2("Transfer of operational responsibility")

    DJ --> U2
    DG --> U4
    U1 --> U3
    U1 --> U6
    U2 --> U4
    U3 --> U4
    U2 --> T1
    U4 --> T1
    DA --> U5
    DB --> U5
    DC --> U5
    DC --> U6
    U5 --> T2
    U6 --> T2
    DF --> T2
    DI --> T2
    T1 --> T2
    U1 -.-> U7
```

*Dependencies of meaning and of evidence. Not a schedule, and not a
sequence of phases. A dotted arrow is "informs".*

Three things the diagram shows.

- **Two undertakings need nothing from anyone**: honest material (U-1) and,
  once one ruling is given, a standing start (U-2).
- **The first useful collaboration needs no decision about meaning.** It
  needs D-J and D-G, which are rulings about arrangement and content.
- **Every decision about meaning lies on the way to transfer**, and none
  lies on the way to first use. There is time to decide them well, and
  first use is the evidence to decide them with.

#### 3. Recommended initial constructive engineering undertakings

Seven, each stated as an objective with its boundary, what it needs, and
what it would show. They are sized to be commissioned separately. None
requires a change to the release strategy, a cutover, a wholesale
restructuring of Open Packs or any change to the Legacy line. Names are
working labels.

##### U-1. Honest material

**Objective.** A reader of the public collection can tell, for each
practice, what it asks, why, the circumstances it is written for and
whether its author means it as a rule or as advice, from the material
alone (K-1, WG-1).

**In.** Reviewing declared adherence against what each author means;
stating applicability; turning a practice's claim to prevail into advice
to adopters. Starting with `foundation`.
**Out.** Any change to the form or to Charter. Restoring historical
content, which is the specialist's separate question.

**Needs.** Nothing. The Open Packs specialist's review is its input.
**Shows.** Whether content improvement alone closes most of the gap
between declared and meant force (page 6, B-3, B-4, B-6).
**Caution.** It should not wait for D-C, and its result should not be
passed into answers as force before D-C (page 1, section 5.2).

##### U-2. A standing start

**Objective.** A person or an agent with no other Spec Kitty component can
start the capability, load a named, paired release of content, and ask
what applies (the first threshold of page 7).

**In.** Charter's planned M1, M2 and M3. A named pair of releases.
**Out.** Anything in Core.

**Needs.** D-J, or the operator ruling it stands in for.
**Shows.** Whether independent utility is real for a first-time user, by
scenario.

##### U-3. A Charter you can read

**Objective.** A selected Charter can be produced as one document a person
reads, with each item's source, and with its force where force is stated
(AA-1; page 2, Q-10 c).

**In.** Rendering from a selection. Stating the revision and date on the
page. Wayfinder's own ways of working as a first subject, as a comparison
and not a replacement.
**Out.** Activating anything. Replacing Wayfinder's ratified page, which
needs the Architect's explicit approval of a transition.

**Needs.** U-1 for the result to be worth reading.
**Shows.** Whether the material and a selection of it are intelligible
with no tool, and what the reference's "a page that people read realises
resolving what applies" asks of the material.

##### U-4. A first Charter outside software

**Objective.** One real Undertaking outside software is carried out under
a Charter established for it, by hand, with every exchange of K-2, K-3 and
K-5 that occurred written down (AA-2; Charter's M4; the manual composition
experiment).

**In.** Establishing the Charter with a decider and a stated basis.
Asking what applies when work is stated and when it starts. Recording
which reference was kept, and what was in fact relied on later to know
what applied (the observation page 3 asks for on reconstruction). Noting
each place the form or the answer strained.
**Out.** Automation. Qualification evidence.

**Needs.** D-G (the content and the choice of case). U-2. U-3 helps.
**Shows.** Generality as a result and not a requirement. Evidence for
D-B, D-C, D-E and D-F from use.

##### U-5. The answer, stated

**Objective.** The semantic contract for asking what applies and for
changing what applies is written to a state the Architect can decide, with
Charter's reading of how its technical contract stands against it.

**In.** Taking page 5, K-2 to K-6, the reference's contracts 2 and 3 and
the Charter specialist's assessment, and producing one statement with its
open points marked. A conformance reading by Charter of its own contract.
**Out.** Changing Charter's contract. Designing schemas.

**Needs.** D-A, D-B and D-C, at least as direction. The Charter
specialist.
**Shows.** Whether the differences found (page 6, section 1) are few and
additive, as this session reads them, or deeper.

##### U-6. What the answer says of each item

**Objective.** An answer says why each item is in it, never presents a
suggestion as a selection, never leaves an unmet requirement silent, and
tells whoever set a hold when it cannot be kept (WG-5, WG-7).

**In.** The gaps Charter's own records and reviews already name (page 4,
N-1, N-3). Additive changes to a 0.x contract.
**Out.** Force, until D-C. Reconstruction.

**Needs.** Nothing for provenance of suggestions, unmet requirements and
the hold notice. D-C for force.
**Shows.** Whether the diagnostic side, already the strongest, can carry
these without a new concept.

##### U-7. Foundation means foundation

**Objective.** Someone adopting the base collection gets what holds for
collaborative work in general, and can add recipes and one tool's
workflow separately.

**In.** Separating, in content, recipes and their checks from rules, and
material specific to one tool's workflow from the rest (page 6, B-8, B-9).
**Out.** Any change to the form. Anything the specialist's continuity
review says would lose meaning.

**Needs.** The Open Packs specialist's findings on continuity and on
which features exist only for one consumer. U-1 informs it.
**Shows.** Whether separation in content gives most of what a separate
library of recipes would, with no change to the model.
**Caution.** This is the one undertaking here that moves content between
packs. The commission does not authorise wholesale restructuring; this
should be commissioned only as a bounded move with its preservation
checked, or not at all.

##### Not recommended as first undertakings

- **Any work in Core's main line**, including recording a governance
  reference on Mission records (page 6, X-5). It is needed for transfer
  and can wait for the Legacy work and for D-L.
- **A side-by-side comparison of Core's and Charter's answers** (AA-3).
- **A resolver for expectations from outside the offering** (page 2,
  Q-3 c). One scenario is not enough to build on.
- **A mechanism for reconstructing earlier governance.** By direction.
- **Values and creeds.**

#### 4. Order, if one is wanted

U-1 and U-6 (its first part) can begin on a specialist's word. U-2 waits
on one ruling. U-3 and U-4 follow them and produce the evidence. U-5 runs
beside them and needs the Architect's time more than anyone's
engineering. U-7 waits on the specialist. Nothing here waits on Core.

#### Undertakings, adjusted after the specialists replied (page 9)

- **U-1 Honest material** gains two aims from S-1 and S-3: a practice
  states how much it matters and why, apart from what follows from not
  meeting it; and its purpose, applicability and remedies are in the
  practice, not only in relations. It still needs nothing from anyone.
- **U-6 What the answer says of each item** gains a first step that the
  Charter specialist's answer makes possible: a way to resolve without
  the register, since the property exists and only the entry point is
  missing. It also serves AA-6.
- **U-7 Foundation means foundation** waits on D-M as well as on the
  specialist. The specialist recommends folding at the level of content
  and no wholesale restructuring; U-7 should be read within that.
- **A new candidate, U-8: provenance with the practice.** Each practice
  carries where it came from and what it replaced (S-4), starting with
  what the specialist's continuity review has already traced. Content
  only; needs nothing.
- **U-5 The answer, stated** now has a second author available: the
  Charter specialist's decision-ownership table (its section 4.2), which
  this session has not read.

### F.8 First-pass design questions and the three routes (page 2, in full)

The first pass, written from the reference before the supplementary commission. Ten design questions Q-1 to Q-10 and routes A, B and C. They are inputs to the second pass (F.3 to F.7), not its frame. Route B was this session's recommendation as direction; it is not ratified. Read Q-1, Q-7 and Q-10 with F.2, conflicts 2 and 4.

#### The questions

##### Q-1. How is "what applies" asked for work that follows no recipe?

The reference: a Mission Type is not a prerequisite (B-7); work is
governed whatever coordinates it (B-3); a realisation can be asked "what
applies without invoking work". As built the question names a Mission
Type and an action (C-4).

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Keep the key; add a recipe for direct work.** Open Packs ships a small Mission Type whose one action stands for "work invoked directly". | No contract change. Usable at once. | A recipe becomes the address of every question, which is the thing B-7 says it is not. Authors must scope practices to a recipe that describes no real way of working. |
| b | **A read keyed by the work's stated circumstances.** The asker states facets it knows (kind of work, role, place, optionally recipe and action); the answer says through which facet each item applies. Recipe and action become one facet among others. | Meets B-3 and B-7. Additive: the present read stays as the case where recipe and action are the facets. `appliesThrough` already has the right shape. | Practices need structured applicability; today a directive's `scope` is prose and scope edges start only from an action or a Mission Type (P-6). Which facets exist is a vocabulary that someone must own. |
| c | **Charter answers for the context only; the asker narrows.** The activation-wide answer is the answer; choosing what suits the work in hand is operational selection (B-2), done by the performer. | Simplest. How a person works with a page. No new vocabulary. | Returns everything in force. Open Packs names this as the problem it exists to solve ("floods every LLM session's context"). Fails where a narrow, binding answer is needed. |

*Depends on:* Q-7 (authors must state applicability for b to help).
*Reversibility:* a and c need nothing undone later; b is a commitment to a
facet vocabulary.

##### Q-2. Where does force come from, and how does it reach the answer?

The reference: an item carries its source and its force; force belongs to
whoever adopted the item (B-13). As built: an author's `enforcement` that
resolution does not use, and `required` meaning "may not be dropped"
(C-6, C-7); 50 of 63 directives declare `required` (P-3).

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Pass the authored value through.** Each item of the answer carries the directive's `enforcement`. | Small and additive. The asker sees something. | Presents an author's default as the force in this context. With today's content nearly everything reads as binding. Only directives have the field. |
| b | **Two statements, kept apart.** The pack states the adherence a practice is *designed for*. Adoption states its *force here*, per item or per preset, with the layer and the basis that made it so. The answer carries the adopted force and its source, and the author's intent beside it. | What B-13 asks. Makes rule 6 (only whoever made it binding relaxes it) checkable. An honest answer to "what binds and what advises". | A change to the activation document and to presets. Needs the basis of an adoption to be recordable (Q-4). Every existing activation needs a reading of "nothing stated". |
| c | **Force is what adoption already says.** `required` (a preset's must-have or a lock) is the binding force; everything else advises. `enforcement` leaves the semantic role and becomes descriptive text. | No new concept. Uses what resolution already computes. | Fuses "cannot be deselected" with "binds the work"; a practice may be mandatory to *have in view* and advisory to *follow*. Locks are a pack author's, not an adopter's. |

*Depends on:* Q-7 for content. Alternative a before recalibration misleads
(page 1, section 5.2).

##### Q-3. Which contexts does Charter combine?

The reference: governance is contextual; combination belongs within the
Charter problem space; layers "presume an order of layers, which the
direction does not" (B-3, B-4). As built: three ordered levels (C-9).

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Keep the three levels; say what was considered.** The answer names the contexts it combined. Anything else (the terms of an Undertaking, a repository's rules, a contract) is combined by the asker. | Nothing new to build. Honest about its limit. Matches First Assembly's "retain". | Combination across the contexts that Charter does not hold is done ad hoc, by each asker, which B-4 places in the Charter problem space. |
| b | **Named contexts in place of fixed levels.** An activation lists the contexts it draws on, in the order that applies to it; a narrower activation (for an Undertaking, say) may build on a wider one. | Removes the fixed class. Lets "the Undertaking is itself a context" be tried. | Still an order. Activation per context is open in the reference. "One Active Charter per project" (C-13) is given up. More to explain to a first adopter. |
| c | **Charter combines what it is handed.** The asker may supply expectations from elsewhere, each with source and force. Charter returns one combined answer and says *not established* where binding items cannot both be met. | Realises B-4 and B-12 fully, including the third answer. Charter stays ignorant of where the extra items came from. | The largest step. The rules it would implement rest on one scenario, one of them never exercised. Trust in supplied force is a new question. |

*Reversibility:* a forecloses nothing. b and c are best decided after a
second scenario exists.

##### Q-4. How are "selected" and "in force" told apart, and whose decision is recorded?

The reference: three things, and activation is an authorised decision
(B-2, X-30, X-44). As built: one write, no actor (C-10, C-11).

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **A dry run is the candidate; a basis is recorded on the write.** Selection is a document a client holds and validates by dry run. Each write that puts something in force may carry who decided and how that authority is established, as the asker states it. | Small. Uses what exists. Keeps Charter out of modelling the organisation: it records a statement, as the reference says the record does. | The candidate lives with the client; two people cannot inspect the same candidate through Charter. The basis is asserted, not verified, which is the reference's present position on identity in general. |
| b | **A selected Charter as a resource of its own.** It can be read, discussed and compared; an activation refers to it. | B-2 as written. Shared inspection. A natural place for a tension explanation and a candidate rationale (X-37, X-39). | New resource, new lifecycle, new questions (can two activations share one?). The composition design ([approach A](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/charter-composition/questions-and-approaches.md)) already weighs this. |
| c | **Leave it to the place of work.** A proposed change to a file, reviewed and merged, is the selection; applying it is the activation. | Zero work in Charter. Familiar where the place is a repository. | Only where the place of work reviews changes. Says nothing for a hosted or shared service. |

##### Q-5. What makes an earlier answer knowable later?

The reference: a reference is kept, not the text; a fingerprint is not
enough unless what it names stays retrievable; no mechanism is to be
chosen prematurely (B-9, B-14). As built: a reference that cannot be
resolved after an update (C-12). **This question is for observation, not
decision**; the alternatives are stated so that an experiment knows what
to watch.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Charter retains.** Earlier pack versions and activation revisions stay readable by their reference. | One place to ask. | Storage and retention policy in the service; conflicts with "one version of each pack" (ADR-0081). |
| b | **The sources retain; the answer names them.** The answer lists each pack's source reference and digest and the activation revision. An earlier answer is re-derived from the sources. | Uses the witness that already exists (P-11; First Assembly "retain"). No history in the service. Gives the local copy a stated purpose: "recovery, comparison". | Needs the resolution to be repeatable outside the live service (the hypothesis on page 1, section 5.1). Someone must keep the activation document's history. Breaks if a source is rewritten. |
| c | **The asker keeps the answer.** The attempt keeps the text it was given. | Robust and trivially simple. Proportionate for light work. | Against the Candidate "the reference, not the text". Copies of governance multiply. |

##### Q-6. Recipes and binding governance

Already on the
[worklist](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#recipes-and-binding-governance-in-charter)
with three alternatives and a recommendation ("one responsibility, a rule
per kind"). **Observation** that adds to it: in Open Packs the recipes
`software-dev`, `plan` and `research` sit in the `foundation` pack with 35
directives (P-7), so adopting foundation's rules brings its recipes and
their guards.

| | Addition | Gives | Costs |
|---|---|---|---|
| d | **Separate in content, not in the model.** Recipes move to packs of their own; the kind model and the contract stay as they are. | Much of the benefit of the worklist's "separate library" with no contract change. A Charter can adopt rules without recipes. Makes "a rule per kind" easier to see. | A reorganisation of `foundation` and of every preset that names it. Does not by itself give recipes a different update rule. |

##### Q-7. How does content come to state its force and applicability honestly?

Follows from Q-1 and Q-2. As built: P-3 to P-6.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Recalibrate in place.** Each directive's `enforcement` is reviewed against what its author means; preferences become `advisory`; applicability is stated as scope edges. | No schema change. Open Packs can start now. | The three-value vocabulary stays ("one enforcement vocabulary is defined once" is an open exit criterion in Open Packs' roadmap). Review of 63 directives by people who know their intent. |
| b | **A carrier for the kind of statement.** A practice says whether it is a rule, a guideline or a preference, apart from how strongly it is adopted. | Matches the reference's "practice, rule, guideline, procedure, paradigm, recipe" and the composition design's kinds of statement. | A schema change in Charter's packs contract. A second classification beside kind. |
| c | **Packs advise; presets bind.** Shipped practices state design intent only. Presets ("strict", "default", "minimal") are where a set of practices is made binding, and an adopter's own preset is where an organisation does it. | Force sits with adoption, as B-13 asks. Makes the difference between presets meaningful. Uses `must_have`, which exists. | Depends on Q-2 b or c. Shipped presets become an authority of a kind: whose? The `default` preset would need to stop meaning "everything". |

##### Q-8. How is generality beyond software shown?

The reference: domain-agnostic by vision; generality "is still a
requirement, not a result". As built: P-8, C-18.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **One real Charter outside software.** The undertaking pack of Charter's M4 slice and the manual composition experiment (an article) are composed as the first. Its strains are recorded. | Evidence in place of argument. Already planned; waits on content from the Architect (C-20). | One case. It tests the model more than the catalogue. |
| b | **Divide `foundation`.** What holds for any collaborative work is separated from what holds for software development. | A catalogue a non-software adopter can start from. Smaller default context for everyone. | Judgement calls on 279 files; churn for every consumer of `foundation`. Premature without a. |
| c | **Nothing until asked.** | No cost. | The software fixtures in the packs contract (C-18) harden as 1.0 approaches. |

##### Q-9. What does a client that only wants the answer have to take?

The reference: establishing and delivering may be carried together; the
neutral answer exists without its native form (B-15); where one stops and
the other starts is to be shown by experiment. As built: C-14.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **As now: one contract.** | Nothing to do. One version to track. | A client that wants "what applies" adopts a 71-path contract with prompts, profiles and model routing in it. |
| b | **Contract sets by purpose.** A governance set (offering, activation, what applies, diagnostics) that stands alone, and an execution-assistance set (prompts, profile selection, model recommendation) that builds on it. | A small stable core for independent use and for a first integration. Draws no boundary between responsibilities, only between things a client may ignore. Charter already has additive contract sets. | A second thing to version. Decisions about which reads belong where. |
| c | **Move execution assistance out** to whatever delivers guidance to a performer. | A clean Charter. | Decides a boundary the Architect has left to experiment. Work with no demonstrated need. |

##### Q-10. In what forms can Charter be used on its own?

The reference: usable by a person with no tooling; a hosted service is one
arrangement, not a prerequisite. As built: page 1, section 5.1.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **The service only**, made easy to start (Charter's M1 and M2). | Already planned. | A daemon, a token and a registration for one question. |
| b | **Also a resolver that needs no service.** Given packs and an activation document, answer what applies. | The same answer for a script, a CI job or an offline reader. Enables Q-5 b. The checker shows the packaging is routine. | Rests on an unverified hypothesis. Two ways to get an answer must be kept the same; Charter's "one answer on every surface" (ADR-0083) is the rule that would govern it. |
| c | **Also a Charter as a page.** A selected Charter is rendered as a document a person reads, with each item's source and force. | The reference's own example (Wayfinder's ways of working) becomes producible. Serves the transition the ways-of-working page anticipates. Cheap beside the per-pack pages. | A projection that can go stale; it must say its revision and age. Not narrowed to a piece of work (Q-1 c). |

#### Three routes

The questions are not independent. Three coherent combinations follow.
They differ in what is treated as the centre. They are not exclusive, and
none replaces anything.

| | A. Sharpen in place | B. Answer-first | C. Catalogue-first |
|---|---|---|---|
| **Centre** | The service and its resource model, as built | The neutral answer on what applies, as the semantic contract both components serve | The offering as something people read and choose from |
| Q-1 | a (a recipe for direct work) | b (facets; recipe as one) | c (context-wide; asker narrows) |
| Q-2 | a (pass through) | b (author's intent and adopted force apart) | c (presets bind) |
| Q-3 | a | a, then c when a second scenario exists | a |
| Q-4 | a | a, with b open | c |
| Q-5 | watch c | watch b | watch c |
| Q-6 | worklist recommendation | worklist recommendation, with d | d |
| Q-7 | a | a now, c with Q-2 b | c |
| Q-8 | a | a | a, then b |
| Q-9 | a | b | a |
| Q-10 | a | a and b | a and c |
| **Charter changes** | Few, additive | Moderate, additive: a keyed read, force and basis on the activation, contract sets, a resolver | Few |
| **Open Packs changes** | A recipe for direct work; recalibration | Recalibration; structured applicability; recipes apart; presets that mean something | Large: reorganised catalogue, presets, rendering |
| **Serves best** | A first automated integration soon, with a consumer that already thinks in Missions | Any consumer, including directly invoked work and a person with a script; the reference's Candidate model | People and teams adopting ways of working with no tooling |
| **Main risk** | Hardens the recipe-shaped question and an inflated force into a 1.0 contract | Builds toward Candidate semantics that rest on one scenario; more design before use | Weak for automated consumers; narrowing and binding answers stay unsolved |
| **Relation to the reference** | Leaves four gaps of page 1 open or papered over | Closes them, in steps | Closes the "no tooling" gap; leaves the others |

**Interpretation.** A and C are each cheap and each leave the other's
reader unserved. B is the only one in which the answer means the same for
a Mission, a directly invoked operation and a person, which is what the
reference's shared work semantics ask of everything else. B's cost is
mostly in deciding meanings, and those decisions are owed anyway (page 3).

**A sequence that keeps options open** (advice): the steps of A and C that
B does not undo can go first. They are recalibrating declared force
(Q-7 a), separating recipes in content (Q-6 d), a first Charter outside
software (Q-8 a), a Charter as a page (Q-10 c) and a recorded basis on
activation (Q-4 a). The one step of A that B would have to undo is the
recipe for direct work (Q-1 a), and passing today's `enforcement` through
(Q-2 a) is the one that misleads if taken before recalibration.

#### What this page does not do

- It allocates nothing. Which repository carries a change is each
  component's to propose.
- It designs no schema, path or file. Those are technical contracts.
- It does not say which consumer integrates first, or when.
- It tests nothing. Each alternative's cost is a reading.

### F.9 Amendments after the specialists replied (page 9)

Sections 1 to 5 and 8 of page 9. Its section 6 (decisions) is in F.6.5 and its section 7 (undertakings) in F.7. Everything here is from dispatcher relays and was not read at source. Read section 4 with F.2, conflict 3.

#### Sources

All **relayed** by the dispatcher on 12 December 2026 and **not read
directly** by this session, except where stated.

| Source | Where |
|---|---|
| Charter specialist, extended pass and answers | `spec-kitty/spec-kitty-charter`, branch `claude/charter-service-triage` at `5a118c6` and `a23553d`, `docs/plans/engineering-notes/charter-service-triage-extended-2026-12-12.md`, sections 4.2, 7 and 8 |
| Open Packs specialist, continuity, structure and answers | `spec-kitty/spec-kitty-open-packs`, branch `claude/open-packs-content-review` at `39827ef`, `docs/research/open-packs-content-review-2026-12.md`, section 6 |
| Core's stated intent for its consuming side | The dispatcher's reading of Core `main` at `c38b45f`, `CLAUDE.md`. The dispatcher has no channel to the Legacy environment and has put the question to the Architect |

These are agent sessions started by one dispatcher. They challenged this
session's proposals, which is worth more than agreement; it is still not
independent review.

#### 1. The allocation, as challenged

Page 5, section 2 proposed eight responsibilities. The Charter specialist
reports that it "largely survives". Both specialists raised differences.
Each is taken in turn.

| | Challenge | From | Effect |
|---|---|---|---|
| S-1 | The author should state **importance and rationale**, not only designed adherence. Today's single value conflates how much a practice matters with what follows from not meeting it. | Open Packs | **Accepted.** R1 is amended: the author states what a practice asks, why, how much it matters and for what; the adherence it is designed for is one part of that. See section 3 |
| S-2 | Moving force to the adopter turns `required` into a recommendation: **a change of model**, not an addition. | Charter | **Accepted as a fact about cost; the meaning is kept.** Page 2 called this "moderate, additive". It is a model change where an author's value is today applied as force. One qualification, an **interpretation**: where an organisation's own pack requires something through a preset, the publisher of that pack *is* the adopter for that organisation, so that path already is adoption stating force. The change bears on the public author's default |
| S-3 | Discovery on the content alone **fails today**: purpose, applicability and remedies sit in graph edge reasons and in prose that nothing reads. | Open Packs | **Accepted.** Page 6, B-1 ("independent utility as material exists today") is too generous. The files can be read; a practice cannot yet be understood from its own file. B-1 becomes *adapt* |
| S-4 | History with the publisher's source is not enough: **provenance must travel with the artefact**. Meaning was lost when content crossed repositories, and the import ledgers stayed behind. | Open Packs | **Accepted.** The fact table of page 5, section 3 gains a row: where a practice came from, and what it replaced or was folded from, is authored with the practice and kept with it |
| S-5 | Open Packs also publishes one tool's **workflow definitions** (recipes with steps, guards, a lifecycle, templates). That is a different category from practices. Do they belong with the coordination capability's own source? | Open Packs | **A new allocation point and a decision**: section 4 and D-M |
| S-6 | "Records the decision and its basis" is **not built**; "authoritative for what was in force when" is **not built and is the largest gap**: no activation history, version history by label only, a fingerprint that cannot be resolved. | Charter | **Accepted as assessment.** Page 6 gains A-23 below. The allocation stands: the gap is the provider's |
| S-7 | "The format's meaning is the Charter domain's": the **domain**, stated in Wayfinder, or the **component**? | Charter | **Clarified.** The domain. By ADR-0006 the meaning of kinds, relations, force and "in force" is the Charter domain's and is stated in Wayfinder; the component owns the technical contract that expresses it. The same question is D-A |
| S-8 | "Decision support" conflicts with the cascade that writes a suggestion as a selection. | Charter | Already page 6, A-6 and WG-5. No change |
| S-9 | Core's ledger is a competing copy today. | Charter | Already page 6, X-2. No change |

**The note on page 8, section 5, item 4 is superseded**: the allocation
has now been challenged, and stands with amendments S-1, S-3 and S-4.

#### 2. Resolution as a function

Page 1 held as a **hypothesis** that resolution is a function of the
packs, the activation document and the question. The Charter specialist
answers from the sources at `914d0e6` (relayed): **yes at the core**. The
resolving and merging code reads only its arguments, and the register and
the pack store enter through two ports. There is no library or
command-line entry for resolution today. Four qualifications came with
the answer:

1. The input is the stored document *after* the cascade. A suggestion has
   by then been written in as a selection, so the function is pure over
   the document and not over what the adopter intended.
2. The store holds one version of each pack. A pin is in the question,
   and the answer still depends on what the register holds.
3. There are explicit refusals: an unreadable pack, and a work budget.
4. The fingerprint digests the closure's files as held, optionally with a
   consumer's configuration file. It is not a content-addressed name of
   the inputs.

**Effect.**

- Page 2, Q-10 b (a resolver that needs no service) and Q-5 b (the sources
  retain, the answer names them) rest on firmer ground: the packaging is
  missing, not the property.
- Qualification 4 weakens Q-5 b as it stands: today's reference cannot
  name its inputs so that they can be fetched again. A reference that
  could would be a change to how the reference is computed, which the
  reference's own contract lists under "may vary".
- Qualification 1 is a second reason for WG-5.

#### 3. Force: three statements, not two

Page 5 told two statements apart: the author's and the adopter's. The
Open Packs specialist's history adds a third, and dates the present
state (relayed; not checked here).

**Observation (relayed).**

- The collection's upstream had **no force field**. Strength was graded in
  prose (must, may, should not) and in priority headings.
- It had a **requester-set dial**: for a given task, whoever asked for the
  work set a strictness from 0 to 4 for structural adherence (upstream
  directive 020).
- In one commit in Core (`623057f97`, 30 March 2026, the first
  `enforcement` schema) all three were collapsed into one value set by the
  author. "Lenient adherence" changed from a requester's setting to an
  author's level. No decision record was found for the change.
- `required` was **inflated at birth**: 17 of 19 at that commit. The share
  has since drifted slightly down through deliberate softenings.

**Interpretation.** Three parties each have something legitimate to say
about one practice, and one field cannot carry all three.

| Who | Says | In the intended design |
|---|---|---|
| The author | How much the practice matters and why; the adherence it is designed for | R1, as amended by S-1 |
| Whoever adopts it for a context | Its force here; what may relax it | R5; W-2 |
| Whoever asks for a piece of work | How strictly they want it followed for this work, within the discretion the adopter left | Part of the terms of the work, stated with it; it reaches resolution as part of the circumstances (W-1) |

The third is the reference's "the Undertaking is itself a context"
(Candidate) seen at the scale of one request. It can narrow or relax only
what is not binding: "a request cannot waive a binding constraint merely
by asking for something else"
([contexts that govern work](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#contexts-that-govern-work)).
It is also what a carrier for *preference* would hold, which both
specialists found missing.

**Effect on D-C.** The question gains a clause, and the evidence a
history. See section 6.

**Effect on the working concern about loss.** The specialist reports no
directive lost by identifier and every vanished artefact traced to a
stated fold. What was lost was this *mechanism*: a requester's preference
had a carrier, and has none now. That is evidence for the commission's
distinction between structural migration and intellectual preservation,
and against a general finding of loss.

#### 4. Workflow definitions and practices

**Observation (relayed, Open Packs specialist).** The pack form carries
whole kinds and many fields that serve one tool's workflow and do not
carry a practice's meaning: guards with built-in names, a work-package
lifecycle with lane states, Mission Types with steps, path conventions and
expected artefacts, step prompts and document templates, routing by model
identifier, profile settings for concurrency and initialisation, and prose
that names the tool's commands and folders. A vocabulary guard in Open
Packs mirrors Core's tests. The meaning-bearing parts it lists are few:
intent, scope, integrity rules, validation criteria, allowances, a
tactic's steps and failure modes, a paradigm's principles, examples, the
glossary and the prose reasons on relations.

**What the reference already says.** A Mission Type is a reusable recipe,
and "A useful recipe captures four things, and not the trace of one past
run": collaboration logic, conditions, rationale and discretion
([Mission Types](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/undertakings-and-coordination.md#mission-types)).
It also says: "A 'Mission definition' handed to an interpreter is
configuration that a recipe supplies"
([logical architecture](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/logical-architecture.md#authority-over-meanings-and-contracts)).
Holding and offering recipes is the Charter domain's, as Candidate.

**Interpretation.** The reference distinguishes two things that the
existing form publishes as one:

- **a recipe**: how a kind of work may be conducted, readable and useful
  to someone coordinating by hand or with any tool;
- **a definition for one interpreter**: the states, guards, paths, prompts
  and templates by which one coordinating tool follows that recipe.

The first is a way of working and belongs in an offering (R1, R2). The
second is the configuration of a coordination capability. Under the
intended design it is authored by whoever maintains that capability. It
may be *distributed* through the same offering, as content that says
which interpreter it is for, without the form's meaning depending on it.

**Effect.** Page 6, A-17 and B-8 and page 8, D-K and U-7 were each a part
of this. It is put as one decision, D-M, below. Page 8's U-7 should not
be commissioned before it.

#### 5. Changes to the assessment and to the adoption alternatives

##### Page 6, added or changed rows

| | Existing thing | Verdict | Reason |
|---|---|---|---|
| A-23 | No history of an activation: its earlier states, who changed it, when (S-6) | **Introduce** | The intended design makes the record of activations the authority for "what was in force when". This is the keeping of the record's own history. It is not the choice of a mechanism for reconstructing governance, which the Architect has deferred; it is the least that any such mechanism would need. The Charter specialist calls it the largest gap |
| A-24 | A consumer's identity and configuration on the provider's wire: worktree identity in the interface, a fingerprint taken over the consumer's configuration files (Charter specialist) | **Extract** | A third and fourth place, beside A-16 and A-17, where a consumer's arrangement is inside the provider. Charter has already ruled their removal (its issue 127, as relayed) |
| B-1 | The material as readable files | **Adapt** (was *retain*) | S-3 |
| B-16 | Remedies for anti-patterns kept only in the reasons on graph relations; 131 of 265 anti-patterns with no good example (Open Packs specialist) | **Adapt** | Content should not depend on its representation to be complete (the commission, section 6.4) |
| B-17 | Two representations of relations, four integrity layers, versions restamped in lock-step, mixed identifier schemes (Open Packs specialist) | **No verdict here** | The specialist recommends folding at the level of content and no wholesale restructuring. This session did not assess it |

##### Page 6, section 5, evidence against the working concerns

- **That Charter was designed independently.** The Charter specialist
  finds this holds only in part: the founding material is a plan to
  extract from Core, and independence came by operator rulings of October
  2026. The residue is bounded and at the edges (A-16, A-17, A-24).
- **That Open Packs lost content.** Against: no directive lost by
  identifier; folds keep substance in the samples read; several upstream
  softenings were deliberate improvements. For: one mechanism lost
  (section 3), one calibration never
  imported, and remedies that now depend on representation (B-16).

##### Page 7, a sixth adoption alternative

**Observation (relayed, dated).** In Core at `c38b45f` the reading of the
offering is reported to sit behind one internal boundary, and the
activation ledger is not: its switch is described there as work for the
successor architecture and not for the 4.0 line. This is evidence of
Core's current intent. It is not a constraint on this design.

**AA-6. By responsibility.** Resolution (R6) transfers before the record
of what is in force (R5). The consumer keeps its ledger as the
operational authority for what is in force, and asks the capability to
resolve against a document the consumer supplies.

| | |
|---|---|
| **Gives** | One authority per fact throughout: the ledger for what is in force, the capability for the answer. No second answer to compare. Uses a property the Charter specialist confirms (section 2). Matches a boundary reported to exist already on the consumer's side |
| **Costs** | The capability resolves against a document it does not keep, so WG-3 (a decider and basis) and WG-7 (nothing silently switched) stay with the consumer's ledger for the duration. The cascade qualification of section 2 applies: the document must be the adopter's, not a rewritten one. Needs a resolver that runs without the register, which does not exist |
| **Touches** | The consumer's offering boundary, in its main line |
| **Transitional mechanism** | The mapping of the consumer's ledger to the document. Charter's own description of that document already says: "Core keeps its own files and maps them to and from this document" (Charter `contracts/charter/schemas/ActivationConfig.yaml`, read directly) |
| **Exit** | Transfer of R5. The mapping is then retired or becomes the local copy's form |

**Interpretation.** AA-6 is a better-founded form of what page 7 called
AA-4 (by kind): it splits along a responsibility the design already
distinguishes, and not along kinds of content. It should replace AA-4 in
the comparison. The recommendation of page 7 is otherwise unchanged:
content first and new work first now; for existing work the choice is
later, and is now between AA-6 followed by a transfer of R5, and AA-5.

#### 8. Still open

1. This session has not read either specialist's second report directly.
   Everything in this page is from relays.
2. The count of `required` directives is still given two ways (50 and 47
   of 63). The specialist's figure is its own to explain.
3. Whether Core's offering boundary is as reported is with the Architect,
   for the Legacy environment to confirm.

### F.10 Evidence the decisions cite (pages 1 and 4)

The baseline statements B-1 to B-17, the observations C-1 to C-20 (Charter) and P-1 to P-12 (Open Packs) with their sources, the first reading of the contract against the reference, what follows for each component, and the first-round peer findings N-1 to N-9. Sections D and E of the consolidated report hold the specialists' fuller evidence; this is only what [the design session]'s decision support rests on.

Short names for sources: *Charter* is `spec-kitty/spec-kitty-charter` at
`914d0e6`; *Open Packs* is `spec-kitty/spec-kitty-open-packs` at `f3349a7`;
paths under those names are in those repositories. *ROS* is
[Rosetta's synthesis](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/operation-rosetta/00-synthesis.md) (Charter at
`acb4b140b`, Open Packs at `f608be11b`). *HT-G* is
[Hidden Treasure's governance evidence](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/hidden-treasure/existing-capabilities-governance-and-events.md)
(Charter at `3c2d7f6a6e`, Open Packs at `f3349a75a4`). *FA5* is the
[First Assembly synthesis](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/first-assembly/5-synthesis.md). *CS-A* is
[Crime Scene's Charter addendum](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/crime-scene/charter-addendum.md)
(Charter at `174a07290`).

#### 1. The baseline

What the reference at `5722e8f` asks, sorted by standing. This is a
reading aid; the pages linked are the reference.

##### Decided

| | Statement | Where |
|---|---|---|
| B-1 | Charter stays useful on its own, to "any client, agent or human", with the test a scenario and not a feature list. | [Charter domain](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#purpose-and-scope) |
| B-2 | Offering, Charter and Activation are three things. Selecting puts nothing in force. Selection is decision support. | [Offering, selection and activation](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#offering-selection-and-activation) |
| B-3 | Governance is contextual and not solely a property of a profile. Work is governed whatever coordinates it. | [Contexts that govern work](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#contexts-that-govern-work) |
| B-4 | Combining expectations from several contexts belongs within the Charter problem space. Five things are distinguished: applicability, normative strength, compatibility and conflict, authority to establish or relax, and resolution or referral. Neither "most restrictive wins" nor "most specific wins" is universal. An unresolved conflict is surfaced. | [Establishing what applies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#establishing-what-applies) |
| B-5 | Applicability is not compliance. Charter expresses expected adherence; others observe and respond. Desirability, obligation and enforcement are kept apart. | [Proportionate enforcement](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#proportionate-enforcement) |
| B-6 | Charter says the *kind* of authority a rule requires; the organisational domain says who holds it. | [Three responsibilities](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#three-responsibilities) |
| B-7 | A Mission Type is a reusable recipe, never a prerequisite for work; advisory unless governance requires it. | [Mission Types](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/undertakings-and-coordination.md#mission-types) |
| B-8 | The Charter service is the intended authority for what is in force; a local copy never competes. Intended authority transfers no operational authority until an authorised transition. | [Authority and local copies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#authority-and-local-copies) |
| B-9 | Governance is live. Being able to say what applied earlier is a second capability beside it; a fingerprint is not enough unless what it names stays retrievable. Revision selection is a governance concern. No reconstruction mechanism is to be chosen prematurely. | [Live governance and historical provenance](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#live-governance-and-historical-provenance) |
| B-10 | A component owns its technical contract; a domain responsibility owns the meaning the contract expresses. A consumer adapts to an intended, governed contract, and may show that the contract has a real defect. | [ADR-0006](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/adr/0006-component-contracts-and-semantic-authority.md), [ADR-0004](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md) |
| B-11 | Verification and enforcement may be provided by external actors and systems; a practice met elsewhere needs to be able to say so. | [External controls](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#external-controls) |

##### Candidate

| | Statement | Where |
|---|---|---|
| B-12 | "What applies here?" has three answers: *these apply*, *nothing applies*, *not established*. "Could not ask" is none of them. | [Rules of combination](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#rules-of-combination) |
| B-13 | To be combined at all, an item carries its source and its force. Force belongs to the item and the authority behind it, not to its position among contexts. Six rules of combination, from one scenario. | Same |
| B-14 | The answer is obtained when work is stated and when each attempt starts. The attempt and any acceptance keep a reference that names the revision of the governing content, not the text. | Same; [asking what applies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/collaboration-catalogue.md#2-asking-what-applies) |
| B-15 | *Establishing what applies* and *delivering guidance to the performer* are two responsibilities that may be carried together; the neutral answer must exist without its native form. | [Logical architecture](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/logical-architecture.md#carried-together-and-not-fused) |
| B-16 | Charter holds and offers recipes; recipes and binding governance behave as one responsibility with a rule per kind. | [Charter domain](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#purpose-and-scope) |
| B-17 | The composition exchanges X-36 to X-46: interview definition, candidate Charter, recommendations, tension explanation, reassessment notice, selection decision, value declaration. | [Charter composition exchanges](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#charter-composition-exchanges) |

##### Open on the worklist

- Whether the Charter service's design is the intended Charter contract,
  and where that contract is described
  ([the contracts Core adapts to](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#the-contracts-core-adapts-to)).
- Whether recipes and binding governance are one responsibility
  ([recipes and binding governance](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#recipes-and-binding-governance-in-charter)).
- Whether the rules of combination stand; whether the terms of an
  Undertaking bind; what applies where nothing was selected
  ([how expectations combine](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#how-expectations-from-several-contexts-combine)).
- Left to solution design: which repository carries which responsibility,
  which consumer integrates first, who maintains local copies, activation
  per context, how a practice says it is met elsewhere, how expectations
  reach an actor invoked directly.

##### What First Assembly added that bears here

**Observation.** First Assembly allocated nothing to a repository. Of the
existing governance capabilities it read: pack pin and digests *retain*;
layered composition *retain*, "not a universal rule"; resolution, delivery,
change and reconstruction *adapt* ("the answer carries a reference and
force per item; delivery per attempt; three answers kept apart; the
reference travels with the work"); the service's revision and fingerprint
*compose*, "as intended authority only"; recipe definitions and gates
*adapt* ("per state the shared fact it establishes; per guard its force").
It says of itself that "force per item is not carried by anything that
exists" and that the packs "get two requirements"
(FA5, [section 2h](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/first-assembly/5-synthesis.md#2h-realisation-and-alternatives)
and section 4). These verdicts are Candidate advice.

#### 2. Charter at `914d0e6`

**Observation**, each with its source.

| | What is there | Source |
|---|---|---|
| C-1 | A Java service on an OpenAPI 3.1 contract, `0.2.0-SNAPSHOT`, 71 paths in two trees (`/packs/…` and `/activations/…`). Two contracts versioned apart (charter and packs). Only release candidates exist. | Charter `contracts/charter/openapi.yaml`, `contracts/charter/paths/`; `docs/api/compatibility.md` (survey) |
| C-2 | The repository's own status text is stale ("No code lives here yet"); its decision records and the delivery plan of 1 December are the as-built record. | Charter `docs/README.md` (survey); relayed by the Charter triage session |
| C-3 | Core is not a consumer: "Until the service is incorporated into core, core is not a consumer of the service or its contract". | Charter `.kittify/charter/charter.md` (survey); HT-G headline 1 |
| C-4 | **The read that says what governs work is keyed by Mission Type and action**: `GET /activations/{activationId}/missionTypes/{missionType}/actions/{action}/context`. Each item says through which part it applies: `action`, `mission_type` or `project`. An activation-wide artefact listing and a role-keyed profile selection also exist. No read takes a description of work that follows no recipe. | Charter `contracts/charter/paths/activations_activationId_missionTypes_missionType_actions_action_context.yaml`, `schemas/EffectiveActionContext.yaml` (read directly) |
| C-5 | **An item of the answer carries** kind, id, pack, level, state, `required`, `policy`, reason and `appliesThrough`. The answer carries the activation's `revision`, a `governanceFingerprint` over the packs of its closure, the tensions in force and a report of what was skipped. | Charter `contracts/charter/schemas/EffectiveContextArtifact.yaml`, `EffectiveActionContext.yaml` (read directly) |
| C-6 | **`enforcement` is not on the item.** It is on the directive's own schema, one further read away, and for directives only. In the service's main sources the word occurs only under `service/packs` (domain, storage, API), not in the activation or resolution modules. | Charter `contracts/charter/schemas/Directive.yaml`; search of `service/**/main` (done directly). Consistent with CS-A at `174a07290`: "stored, never read by resolution" |
| C-7 | `required` is true "when a governing preset requires it or a pack locks it": it says a selection may not be dropped. `policy` is the pack's mutability level (`open`, `extendable`, `locked`). Neither states how strongly the item bears on the work. | Charter `contracts/charter/schemas/EffectiveContextArtifact.yaml`, `ArtifactPolicy.yaml` (read directly) |
| C-8 | Failure and absence are told apart to a degree: unknown Mission Type or action is a 404; a Mission Type not in force answers an empty context and says so; an offering that cannot be read or a closure that cannot merge is a 500; a tension "never refuses a read or a write". | The same path file; `schemas/ActivationTensions.yaml` (read directly) |
| C-9 | Contexts are three fixed levels, `built-in`, `org`, `project`, merged in that order; the winning level's version is the one in force. One Active Charter per project. | Charter `contracts/charter/schemas/PackLevel.yaml`; `docs/glossary/charter/README.md` line 60 (read directly) |
| C-10 | The activation document holds `packs`, `selected`, `deactivated` and `languages` (programming languages). The activation schemas carry no actor, approver or basis of authority. Access is one bearer token per worktree. | Charter `contracts/charter/schemas/ActivationConfig.yaml`, `Activation*.yaml` (read directly); HT-G headline 7 |
| C-11 | There is no selected-but-not-in-force state. Writes have a dry run. | [Composition reconciliation](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/charter-composition/reconciliation.md); Charter ADR-0081 (title and description read directly) |
| C-12 | ADR-0084 (accepted 5 December 2026): "The service's stored activation document is the authoritative active charter"; a local copy is optional. ADR-0085 (same day): governance is live; a deliberate version pin is an operator's choice; "The service as built does not yet honor this"; "what applied to earlier work can be cited but not reconstructed". Both cite the Architect's direction of 1 December. | Charter `docs/adr/0084-…md`, `0085-…md` (read directly) |
| C-13 | Charter's own glossary still defines the Active Charter as "The project's local `activation.yaml` is the source of truth". | Charter `docs/glossary/charter/README.md` line 60 (read directly) |
| C-14 | A separate read renders a step's prompt; others select a profile for a role or a step and recommend a model for a task type. | Charter `contracts/charter/paths/…_prompt.yaml`, `…_profile-selection.yaml`, `…_model-recommendation.yaml` (listed directly); ADR-0078, ADR-0080 (survey) |
| C-15 | The contract is not an event producer; a change is noticed by a changed fingerprint or ETag, and a pack registration reports the activations it affects. | Charter `README.md`, ADR-0085 context (read directly); survey |
| C-16 | Values, creeds and impact annotations are decided and not built; tension is built. | Charter first-light reconnaissance synthesis (survey); ROS section 1 item 10 |
| C-17 | A whole-pack checker runs as one jar "with no service to build or start". | Charter `docs/guides/check-packs.md` (survey) |
| C-18 | Software-specific fixtures in the packs contract: six `builtin:` guard names (among them `spec-kitty-pre-review`), skills that expand to a `spec-kitty` command line, `languages` as programming languages. | Charter `contracts/packs/schemas/guard.schema.json`, `skill.schema.json`, `contracts/charter/schemas/LanguageToken.yaml` (read directly) |
| C-19 | One malformed pack makes the whole offering unreadable; recorded as an open question in Charter. | [Dependencies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/charter-integration-dependencies.md#a-known-limitation); Charter `docs/plans/open-questions.md` row 36 (survey) |
| C-20 | Charter's delivery plan has six slices. M4 "A composed charter for the undertaking" waits on the Architect for its content (decision A2); M6 "First automated integration" waits on the Architect for the first consumer (A1, Wayfinder's D-14). | Charter `docs/plans/charter-delivery-2026-12-01.md` sections 2, 3 and 6 (headings and decision table read directly) |

#### 3. Open Packs at `f3349a7`

**Observation**, each with its source.

| | What is there | Source |
|---|---|---|
| P-1 | A stated division: content, presets and guides here; schemas, structure, validation, resolution, the relationship graph and activation in Charter. "This repository aligns to the charter (spec-kitty-charter), not to spec-kitty core." | Open Packs `docs/architecture/vision.md`, `AGENTS.md` (survey) |
| P-2 | Nineteen packs: seven at level `built-in` (a content-free distribution pack and six members), twelve at level `org`, none at `project`. No released version; "Nothing here is versioned for production use yet." | Open Packs `packs/*/pack.yaml`, `README.md` (survey) |
| P-3 | **Declared force**: 63 directive files; `enforcement: required` in 50, `lenient-adherence` in 10, `advisory` in 3; 19 carry `explicit_allowances`. | Counted directly over `packs/**/*.directive.yaml` |
| P-4 | A relayed interim finding of the content review: several `required` directives are preferences or personas; the `default` preset makes every built-in artefact effective. Its count (47 of 63) differs from P-3; the difference is not reconciled here. | Relayed by the dispatcher, 12 December 2026; not verified here |
| P-5 | The `minimal` preset activates directives 001, 010, 024, 028 and 030. It does not activate `DIRECTIVE_056`, whose own scope says "Where other doctrine contradicts it, this directive prevails." | Open Packs `packs/built-in/presets/minimal.yaml`, `packs/foundation/directives/056-purpose-before-proxy.directive.yaml` line 11 (read directly) |
| P-6 | Applicability is authored as graph edges: 331 `scope` edges, 646 `suggests`, 506 `requires`, 6 `tension`. A directive's own `scope` field is prose. | Counted by the survey over the graph files |
| P-7 | Mission Types are pack artefacts (`software-dev`, `plan`, `research`, `documentation`, `qa`, `cave-dev`); `foundation` also ships guards, lifecycles and routing catalogues. Other packs contribute steps to another pack's Mission Type. | Open Packs `packs/foundation/`, `packs/spdd/missions/software-dev` (survey) |
| P-8 | Content is software engineering throughout. `writing` and `planning-analysis` are the least specific and still sit in a software-project frame. No pack for work outside software exists or is proposed. | Survey, section 7; Open Packs `docs/packs/catalog-proposal.md` |
| P-9 | Packs are plain YAML and Markdown under a permissive licence. Generated pages per pack and a documentation site exist. Composition, activation and step-scoped context exist only through Charter or the CLI. | Open Packs `README.md`, `docs/packs/`, `docs/architecture/overview.md` (survey) |
| P-10 | `packs/internal` is the project's own governance for its contributors, "never shipped to consumers", kept beside the public packs and registered for this repository's own use. | Open Packs `packs/internal/README.md` (survey) |
| P-11 | The two repositories pin each other by commit, each behind the other's head: Open Packs proves its packs against Charter `acb4b140`, with no release tag; Charter fetches packs at Open Packs `1692a3b1`. | Open Packs `charter.lock.yaml` (read directly); Charter `packs/open-packs.lock.yaml` (survey) |
| P-12 | *Dated.* Core pins an older, monolithic `built-in` and cannot load the head content. | HT-G headline 3, at the same Open Packs revision; not re-checked |

#### 4. Where the two meet the baseline

**Interpretation.** One row per collaboration the reference describes,
against what was observed.

| Exchange in the reference | Nearest thing as built | Fit |
|---|---|---|
| X-29 "What applies to this work, here, now?" | The action-context read (C-4) | The question can be asked without invoking work. It cannot be asked without naming a recipe and one of its actions. For work that follows no recipe the asker either borrows a Mission Type as an address or takes the activation-wide list, which is not narrowed to the work. |
| X-16 the answer, "with its source and its force" | Items with pack, level, reason and `appliesThrough` (C-5) | Source: carried. Force: not carried (C-6, C-7). An asker cannot tell from the answer what binds and what advises. |
| The three answers (B-12) | 200 with items; 200 empty with a named reason; 404; 500 (C-8) | *These apply* and *nothing applies* can be told apart, and "could not ask" is a failure, not an empty answer. *Not established* has no counterpart: an authored tension is reported and nothing is ever withheld on its account. |
| A reference naming the revision (B-14) | `revision` and `governanceFingerprint` (C-5) | The reference exists and ties the answer to the document and the packs. What it names is not retrievable after an update (C-12). |
| X-19 resolution diagnostics | `reason`, the skipped report, `appliesThrough`, tensions with their reconcilers | Strong. This is the most complete part. |
| X-30 change to governance in force, "an authorised decision" | A write of the activation document (C-10) | The change is recorded; whose decision it was, and on what basis, is not. |
| X-44 selection, apart from activation (B-2) | None; a dry run of a write (C-11) | No carrier for a Charter that is selected and inspectable but not in force. |
| X-31 offering revision | Pack registration, reporting affected activations (C-15) | Fits. |
| X-17, X-18 a definition or the governance in force changed | A changed fingerprint or ETag, seen by whoever asks again (C-15) | A change can be noticed. *What* changed is not said, and nobody is told. |
| X-36 to X-43, X-45, X-46 composing with values | Tension built; values, creeds, interview and candidate not (C-16) | Mostly absent, by Charter's own record. |
| Delivering guidance, apart from the neutral answer (B-15) | The context read and the prompt read are two reads (C-14) | Fits the separation. Whether profile selection and model recommendation belong with Charter is not settled by the reference. |
| Contexts and combination (B-3, B-4) | Three ordered levels and a winner (C-9) | One realisation of rules 2 and 6 where contexts are layered, as the reference already says. The Undertaking, the place of work and anything outside packs are not contexts here. |
| Recipes (B-7, B-16) | `mission_type` is one activatable kind among thirteen | Fits "one responsibility". The update rule is the same for a style hint and a running recipe (HT-G; [worklist](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#recipes-and-binding-governance-in-charter)). |

#### 5. What follows

##### 5.1 Independent utility

**Interpretation.** The reference's test is a scenario: can a person or an
agent, with nothing else, reach a goal of their own or learn how to (B-1)?
Three separate utilities are present, and they are not equally reachable.

- *Checking a pack* is reachable today with one jar and no service (C-17).
- *Reading ways of working* is reachable today in Open Packs as files and
  generated pages (P-9), for a reader who can cope with nineteen packs of
  software doctrine and a declared force that is mostly `required` (P-3).
- *Asking what applies* needs a running service, a token, registered packs,
  an activation and a Mission Type to address (C-4, C-10;
  [dependencies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/charter-integration-dependencies.md#1-a-stable-independently-usable-charter)).

**Interpretation.** The reference also says that "establishing what applies
is not a component" and that a person who has read the rules has
established it. Read with the Wayfinder example on the Charter domain page,
a Charter that is *a page a person can read* is a legitimate realisation.
Neither component produces one: there is a page per pack and none per
selected Charter.

**Hypothesis.** The resolution that the service performs is a function of
three inputs: the packs, the activation document and the question. If that
is so, it could be offered without the register and without a daemon, in
the way the checker already is. This was not verified in the sources.

##### 5.2 Collaborative responsibilities

**Interpretation.** The reference puts force with "whoever adopted the
item" (B-13,
[logical architecture](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/logical-architecture.md#the-responsibilities)).
Three parties then have three different things to say about one practice:

| Party | Can say | Says it today through |
|---|---|---|
| The author of the practice (Open Packs) | What adherence the practice is designed for, when it applies, how it goes wrong | `enforcement`, `scope` prose, `scope` edges, `explicit_allowances` |
| Whoever adopts it for a context (an authority the organisation locates) | That it binds here, or advises here, and what may relax it | A preset's `must_have`, a pack lock, a selection; with no name attached |
| The domain that resolves (Charter) | What applies to this work, with each item's source and adopted force | The context read, without force |

Open Packs' own decision record is titled "directive enforcement is a
pack-supplied default" (Open Packs ADR `2026-11-18-1`, title only; the
body was not read). **Interpretation:** that title and the reference agree.
The author proposes; adoption decides. What is missing is the place where
adoption states force, and its arrival in the answer.

**Interpretation.** Until then two faults compound. The author's default is
inflated (P-3, P-4), and it is inert (C-6). Fixing either alone makes
things worse for a while: carrying today's values into the answer would
tell every asker that nearly everything binds.

**Observation.** `DIRECTIVE_056` claims in its own text to prevail over
other doctrine, and a shipped preset does not activate it (P-5).
**Interpretation:** precedence stated by an item about itself has no
standing under rule 6 of the Candidate rules, where only whoever made
something binding may relax it, and no carrier in the model. In Wayfinder
the same directive prevails because the Architect directed it
([source record](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/context/architect-direction-2026-12-08-purpose-before-proxy.md)),
which is adoption by an authority. The pack has only the sentence.

##### 5.3 Capability boundaries

**Interpretation**, against the exclusions on the Charter domain page.

- *Who holds authority.* Charter rightly models no organisation. But the
  reference asks it to name the *kind* of authority a rule requires (B-6),
  and to treat activation as an authorised decision. No carrier exists for
  either (C-10). The gap is small: a kind on a rule, and an attributable
  basis on a change.
- *Enforcement.* Guards and lifecycles ship as pack content and six guard
  names are fixed in the packs contract (C-18, P-7). As recipe
  configuration that a coordinating tool interprets, this sits within "a
  recipe supplies configuration". The fixed names tie the contract to one
  tool's mechanisms.
- *Delivery and execution.* Prompt assembly, profile selection and model
  recommendation (C-14) go beyond saying what applies. The reference
  allows establishing and delivering to be carried together and has not
  drawn the line ("let the experiment show"). No fault is claimed. It
  matters for independent utility: a client that only wants the answer
  should not need the rest.
- *Contexts.* "One active charter per project; there is no separate
  per-mission charter" (C-9, C-13) is a decision inside Charter that the
  reference leaves to solution design (activation per context) and that
  the Candidate "the Undertaking is itself a context" would press on.

##### 5.4 Semantic contracts

**Interpretation.** By ADR-0006 the OpenAPI contract is Charter's to own,
and the meaning of *what applies*, *force*, *in force* and *selected* is
the Charter domain's, stated in Wayfinder. The table in section 4 is in
effect a first conformance reading of the technical contract against the
semantic one. Two things about it:

- The semantic contract it was read against is itself mostly Candidate
  (B-12 to B-17). Charter cannot be said to fall short of something not
  yet decided.
- The worklist's alternative "take the Charter service's published
  contract as the intended one" would, read literally, make the recipe-keyed
  question, the absent force and the three fixed levels part of the
  intended contract, and every difference Core's to close.

##### 5.5 Evolutionary opportunities

**Interpretation.** Things that exist and could carry more than they do:

1. The contract is at 0.x with a stated rule for breaking changes, and
   Charter has "additive contract sets" (ADR-0009, title only). Additions
   to the answer are cheap now and dearer after 1.0.
2. `appliesThrough` already names the part of the rule that made an item
   apply. It is the natural place for further ways of applying.
3. The dry run of a write is most of a candidate Charter (C-11).
4. Packs are addressed by Git reference and tree digest (P-2, P-11;
   FA5 "retain"). That is a witness that survives the service.
5. Presets with `must_have` are an existing place where adoption states
   force (P-3, section 5.2).
6. The generated page per pack shows that rendering from source is
   routine in Open Packs; a page per selected Charter is the same
   technique on a different input.
7. Charter's M4 slice and the manual composition experiment are a ready
   occasion for a first Charter outside software (C-20, P-8).

#### First-round peer findings (page 4)

##### Sources

| Source | Where | How it was used here |
|---|---|---|
| Charter service triage | `spec-kitty/spec-kitty-charter`, branch `claude/charter-service-triage` at `afec6f7`, `docs/plans/engineering-notes/charter-service-triage-2026-12-12.md` | Section 5 (nine alignment rows) read directly. The rest as relayed. Its findings T4 to T9 and its citations of First Light (A1, A2) were not re-checked |
| Open Packs content review | `spec-kitty/spec-kitty-open-packs`, branch `claude/open-packs-content-review` at `901c5c3`, `docs/research/open-packs-content-review-2026-12.md` | As relayed only. Not read |
| Doc Kitty triage | `spec-kitty/doc-kitty`, branch `claude/doc-kitty-triage` at `e9e10fa` | As relayed only. Not read |

All three are agent sessions started by the same dispatcher. Agreement
between them and this session is not independent corroboration.

##### What the peer findings add

**Observation (relayed).** Facts this session did not have:

| | Finding | From | Bears on |
|---|---|---|---|
| N-1 | The cascade writes the target of a `suggests` edge as `selected`, so a suggestion arrives looking like a choice. An unmet `requires` is silent. An anti-pattern reads like guidance. | Charter triage, citing First Light A2 D1, D4, D9; consistent with [Crime Scene](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/crime-scene/charter-addendum.md) at an earlier revision | D-C; Q-2 |
| N-2 | An activation that names no packs closes over every configured pack. | Charter triage, row 5.3 | D-E; the worklist's "what applies where nothing was selected" |
| N-3 | A pin to a version no longer held is dropped into `droppedPins` on the next write. The notice that a Charter is outdated is not built. | Charter triage; Charter ADR-0085 context (read directly on page 1) | D-I below |
| N-4 | The only structured applicability filter is `applies_to_languages`. An edge's `when` and `reason` are accepted and never served or evaluated. | Charter triage, citing First Light A1 G3, G9 | D-B; Q-1 b |
| N-5 | Charter's accepted ADR-0011 has one daemon per worktree, started by Core. Standalone, per-person running exists for First Light only; the operator decision that would make it a supported mode (O6) is unruled. | Charter triage, row 5.5 | D-J below |
| N-6 | Core does not consume the service, and Core's roadmap of 10 December moves integration to its 5.0 line. Charter's delivery slices M1 and M2 are not started and wait on unruled operator decisions. | Charter triage | D-G; the order of everything |
| N-7 | The pack format has no force field outside directives, no carrier for a preference and no applicability field. `required` needs no allowances. Anti-patterns have no remedy field. | Open Packs content review | D-C; Q-7 |
| N-8 | 71 of 279 files in `foundation` are specific to the Spec Kitty workflow. | Open Packs content review | Q-8 b |
| N-9 | No pack encodes the Doc Kitty documentation convention. Doc Kitty's own `_meta/charter.yaml`, a "documentation charter", uses the word in a fifth sense. | Doc Kitty triage | Q-8; a terminology referral |

**Interpretation.**

- N-1 strengthens D-C and widens it. Force is not only absent from the
  answer; the answer also turns a suggestion into a selection. The meaning
  to settle is the same (who states force), and the recommendation on
  page 3 stands. It adds one thing: an item that is in the answer only
  because something suggested it should say so.
- N-4 and N-7 support Q-1 b and Q-7 b over their cheaper neighbours. Both
  reviews found, separately, that applicability and the kind of statement
  have no carrier. Page 2 listed Q-7 b (a carrier for the kind of
  statement) as costing a schema change; that cost now looks owed.
- N-8 makes Q-8 b (dividing `foundation`) less premature than page 2
  judged. A quarter of the pack is about one tool's workflow.
- N-9: a documentation-convention pack is a concrete, small, non-Core
  content candidate, and a second case beside the undertaking pack of
  D-G. The word "charter" in Doc Kitty is terminology drift to raise, not
  to fix here.

### F.11 What remains unresolved, and what could not be included

1. **Nothing was run.** Every reading of behaviour is from contracts,
   decision records, plans and earlier reports.
2. **The semantic contract that F.4 assesses against is this session's
   own** (F.3), built on Candidate statements of the reference, and it now
   needs the corrections of F.2.
3. **Core was not read.** Its rows are dated and second-hand. Whether
   Core's reading of the offering sits behind one boundary while its
   activation ledger does not is a relayed reading awaiting confirmation
   from the Legacy undertaking.
4. **The specialists' second reports were not read at source** by this
   session; F.9 is from relays.
5. **Two counts of `required` directives** remain unreconciled (50 of 63
   counted here over all packs; 47 of 63 from the Open Packs specialist).
6. **Values, creeds, and enabling and resisting forces were not designed
   for** (F.2, conflict 6 and F.2.2).
7. **No scenario outside software, or mixed-domain, has been carried
   out.** The COBOL-to-Java migration book has not been examined by this
   session.
8. **Not included here:** the README of the [the design session] pages (commission,
   method, limits; summarised in F.0), page 3's summary table and page
   4's list of sources (both superseded by F.1 and F.9), and the
   first-pass "finding in brief". Nothing substantive was omitted on
   purpose.
9. **Not reviewed.** No one other than this session has checked this
   section against the pages it reproduces, beyond the mechanical checks
   recorded in the commit.

---

# Part G (Doc Kitty) — by the Doc Kitty triage specialist
## Doc Kitty: state, backlog and alignment (transfer section, 2026-12-12)

**Scope.** This is a read-only assessment of `spec-kitty/doc-kitty` against the
Wayfinder direction. It covers `main` at `1acc49f` (committed 2026-11-24), the
four open PRs, the open issues as of 2026-12-12, and Wayfinder at `5722e8f`. The
full record is `research/2026-12-12-doc-kitty-triage/README.md` on branch
`claude/doc-kitty-triage`. This section does not depend on it.

*Observed* means seen in code, CI or the tracker. *Claimed* means only in issue
or PR text.

### State at `1acc49f`

Doc Kitty is an Astro and Starlight toolkit, `@spec-kitty/doc-toolkit`, version
0.7.1. It turns a `docs/` tree that follows a convention into a site. The site
has a sitemap, RSS, `llms.txt`, a JSON agent API, an OKF export and an MCP
server over the published artifacts. Its content features include a glossary,
build-time Mermaid and PlantUML, Markua, reveal.js decks, Gherkin pages,
OpenAPI, and a packs reader pinned to a vendored Charter contract snapshot.

*Observed:* the toolkit has about 57k lines of source and 246 test files. The
nightly smoke run is green up to 2026-12-12.

**Stalled.** Nothing has merged since 2026-11-24. Three feature PRs are still
drafts, together about 27k changed lines:

| PR | What | State |
|---|---|---|
| #462 | Opt-in print layer, section and whole-site PDFs | CI green. Covers about 13 issues. Supersedes #405. Recommended to land first. |
| #455 | TOM evidence index (closes #401) | Blocked by SonarCloud. The operator has ruled the findings "reviewed" (*claimed*). |
| #459 | Paged hub listing (#342, #429) | Blocked on spec-kitty core #7854 (`consolidate`). |

The sub-processor work for #403 is *claimed* to sit on a branch, blocked on
spec-kitty core #7881. Two of the four streams of work are therefore blocked by
**development-tooling defects in core**, not by Doc Kitty.

**Release state.** The last release is 0.7.1, on 2026-11-11. *Observed:* `main`
holds 13 unreleased changelog fragments, including the sidebar child cap, the
packs reader, operating-model templates and `tom_classification`. Every consumer,
Wayfinder included, is pinned to 0.7.1. The 0.8.0 milestone holds the original 7
issues (#150, #262, #263, #265, #266, #278, #280), none started, plus #464–#467
(below).

### Backlog inflation

There are 144 open issues. Most were filed between 2026-11-16 and 2026-11-25 by
planning and review sessions. Two sub-agents checked every issue against the
code. Approximate breakdown:

| Class | Count | Issues |
|---|---:|---|
| Covered by an open PR | ~19 | print #378–#397 (in #462); #401 (#455); #342, #429, #452 (#459) |
| Done or duplicate | 4 | #421 (done on `main`, `e4ceb55`); #448 (probably fixed by #410, needs one test run); #460 duplicates #296; the determinism half of #449 has the same cause |
| Needs a decision first | ~14 | #281, #309, #311, #325, #350, #373, #404, #409, #428, #442–#444, #463 |
| Parked by their own terms | 3 | #104, #148, #384 |
| Work belongs in other repositories | 4 | #365–#368 (open-packs, events, charter and core upgrades) |
| Epics | 14 | #286, #318, #328, #340, #345, #351–#355, #377, #400 |
| Ready to build | ~86 | of which ~35 are S-sized review follow-ups |

**Other clean-ups.** Items 1 and 4 of #450 are done. #383 contradicts a ruling
that decks never go in a PDF. #442–#444 are questions for counsel. Five pairs
overlap and should be designed once:

- #264 and #343;
- #281, #344 and #310;
- #265 and #372;
- #356 and #364;
- #150 and #323–#325.

### Defects that affect authors (confirmed in code)

- **#295:** a consumer's `starlight.head` replaces the toolkit's head entries.
  Font preloads and the TOC pre-paint script are silently lost
  (`src/lib/config.ts:848`).
- **#299:** `AGENTS.md` lists six docs sections that do not exist, so agents are
  sent to missing folders.
- **#369 and #370:** Mermaid is unreadable in dark mode, and labels are clipped.
  A fix is *claimed* to exist on a mission branch, but there is no PR.
- **#407:** the roadmap is dated 2026-10-14 and says "0.1.0".
- **#296, #460 and #449:** flaky tests caused by an unfrozen clock
  (`generator-stamp.mjs:187`).

### Wayfinder needs, now tracked for 0.8.0

Each was filed from this triage by the dispatcher on 2026-12-12, on the
Architect's instruction. Evidence is cited at Wayfinder `5722e8f`.

| Need | Evidence | Issue |
|---|---|---|
| An ADR-index bin (Wayfinder calls an internal script by its path) | `CONTRIBUTING.md` L114–130; `docs-validate.yml` L67–68 | #464 (complements #356) |
| A charter rule "status X requires field Y", so `active` requires `verified` | ADR-0001 L105–112 and L211 | #465 |
| Decide, record and verify package visibility (October record says private; nothing since) | `docs/operations/repository-governance.md` L216–226 | #466 (Architect, needs org-owner access) |
| State the Kitty Variation as pack-ready doctrine (charter-trial gap G-3) | `docs/research/wayfinder-charter-proposal-trial.md` L172–173 | #467 (Doc Kitty side; the pack itself belongs in open-packs) |

**Caution.** Only #466 needs to gate 0.8.0. #464 is small. #465 needs a short
design. Publishing #467 in open-packs is outside this repository.

### Tensions and the Architect's ruling

There is no material conflict between Doc Kitty's guidance and Wayfinder's.
Three tensions were raised:

1. **The word "charter".** Doc Kitty's `_meta/charter.yaml` (ADR-0042) is a
   local governance file for the documentation convention. Wayfinder's
   **Charter** is the capability that decides which governance applies. Wayfinder
   ADR-0006 gives meaning to a domain responsibility, not to the component that
   uses the word. **Open.**
2. **Missions and Ops** (#345, ADR-0082). These would render legacy Core's
   mission-status model as pages. Wayfinder's decided vocabulary is
   Undertaking, with Mission as one candidate coordination arrangement.
   Recommendation: hold build slices #347–#349 (all P3). **Open.**
3. **Doc Kitty's role.** **Ruled (Architect, 2026-12-12): Doc Kitty is a
   general-purpose documentation toolkit**, not an ecosystem component in
   Wayfinder's logical architecture.

   *My scoping reading, not part of the ruling:*
   - Portal-style work that projects Spec Kitty-specific state stays only as
     generic, opt-in capability over a published contract. Otherwise it is
     re-scoped or moved to the repository that owns the state. This covers
     #345, #347–#349, #332, #350 and the design-only mission, QA and ticketing
     portals.
   - Generic work stays in scope: generated reference pages (#353), pack pages
     (#328) and ordinary docsite parity (#351).
   - Consumer upgrades (#354, #365–#368) are the consumers' work.

### Decisions still open (D4–D9)

| # | Decision | Options | Owner |
|---|---|---|---|
| D4 | Land #459 and the #403 work without spec-kitty `consolidate`? | (a) wait for core #7854 and #7881; (b) land from a reviewed, green branch with a recorded exception; (c) rebuild without the mission tooling | Operator |
| D5 | Release 0.8.0 | (a) cut now, or right after #462, and move the 7 unstarted milestone issues to 0.9.0; (b) hold for the milestone, now including #464–#467. Recommended: (a), gated only by #466. | Maintainers and Architect |
| D6 | #463 logical navigation groups | (A) a frontmatter `sidebar.group` key; (B) groups declared per section in `sections.yaml`, with a coverage gate; (C) a hybrid: groups declared in the registry, membership by selector or by frontmatter. The analysis on the issue favours C, or B first. | Doc Kitty maintainers |
| D7 | The convention pack | Doc Kitty states the convention (#467). Open-packs packages it and needs a companion issue there. Alternatively, keep it as Doc Kitty skills only. | Architect with open-packs |
| D8 | ADR-level gates on clusters | #325 feedback contract; #281 agent-surface sharding (with #310 and #344); #373 audience areas; #311 relative links plus `canonical` | Maintainers |
| D9 | #442–#444 | Legal wording of the TOM catalog and evidence index. They block nothing while #455 stays opt-in. | Counsel |

The "charter" term (D2) and the Missions and Ops hold (D3) stay with the
Architect, as above.

### Dependencies

- **spec-kitty core:**
  - #7854 and #7881, `consolidate` defects that block #459 and #403;
  - the mission-status contract asks #7627–#7629;
  - the CLI dump for #361.
- **Charter:** the packs contract (rc.2 is vendored), the publication of
  conformance cases (charter#559) and contract releases (charter#45). All
  *claimed*.
- **Open-packs:** fixtures for pack pages (#338 is unblocked), and the home for
  #467.
- **spec-kitty-design:** tokens for #104, stalled since 2026-09.

### Limits of the evidence

- There was no `node_modules`, so `pnpm test` and `tsc` were not run. Test
  health comes from CI only. The 55-error claim in #416 is unverified.
- The clone was shallow (50 commits).
- I could not read core, charter, open-packs or events. Every claim about them,
  including the state of #7854 and #7881, comes from doc-kitty issue and PR
  text.
- Issue verification was done by two sub-agents with file and line evidence. I
  spot-checked #295, #299, #421 and #463 only. The counts above are
  approximate.
- PR states are as of the triage, before any implementer work on #464–#467.

---

## H. Outstanding questions and proposed investigations

The specialists' own lists appear at the end of their sections (F.11; Open-Packs "Outstanding questions"; Charter G "limits"; Doc Kitty "Decisions still open" and "Limits"). This part collects the material uncertainties across them. Per batch 2, **none of the proposed investigations is started**; [the Architect's delegate] selects the next commissions.

### H.1 Decisions for the Architect

| Question | Why it matters | Where the options are |
|---|---|---|
| D-A, D-C, D-M (meaning / authorship-and-publication / portability) | Define what Charter owns and who publishes content | F.6 |
| Initial integration responsibility and transitional activation arrangement | `charter.activation` stays in core today (core `c38b45f` CLAUDE.md); who drives the switch is unassigned | F.6, F.7 |
| First non-software consumer | The COBOL-to-Java book is the representative scenario, not yet the chosen consumer | F.1 (D-G) |
| Charter #127 contract change | Authorised only subject to compatibility assessment; the assessment returns to the Architect before any contract change | G (Charter) |
| Release of Doc Kitty 0.8.0 | Not authorised; four PRs plus #462 must land first | J |

### H.2 Unreconciled evidence

- **`required` count:** Open-Packs review counts 47 of 63; [the design session] counts 50. Not reconciled.
- **ADR count in Charter:** the Charter specialist corrected 86 to 85 in its own pages; other sections may carry the older number.
- **Wayfinder X-37/X-38/X-42** have Charter judging suitability. They are on `main`; the curator will list them as affected by the deterministic boundary rather than rewrite them.

### H.3 Answerable from existing evidence (maintainer checks)

1. Were UP 014, 015, 024 and DIRECTIVE_007 retired deliberately?
2. Do all four Open-Packs integrity layers still have a consumer?
3. How many of the 131 remedy-less anti-patterns carry a remedy in an edge reason?
4. Is the 2026-10-28 Charter ruling recorded verbatim anywhere? (Only a paraphrase exists in the Charter repository.)

### H.4 Needs new access or research (proposed, not started)

1. ~~What the Penguin Pragmatic Patterns say about forces~~ — answered in §CA.3 after access was granted: Enablers/Deterrents and Consequences were lost at adoption for all ten matched practices, while normative gates were added. Remaining: the other 26 PPP practices are unmatched.
2. Whether core's id-retirement migration preserved meaning for adopters (core source not read).
3. Who guarantees retirement and rename history to adopters: publisher, Charter or consumer (linked to D-M).
4. How a deterministic Charter would serve structured environmental forces beyond language/framework applicability, without judging suitability (the gap in Charter's Part 1 answer).
5. Examination of the COBOL-to-Java book as a consumer scenario.

### H.5 Pending confirmation

- **Legacy guidance-resolution boundary.** Batch 2 asked for confirmation from the Legacy undertaking. The only Legacy dispatcher found is archived; the question is with the Architect. Dated evidence (core `c38b45f` CLAUDE.md): offering reads go through `charter.offering.api` (#6188); `charter.activation` stays in core.

---

## I. Interactions, decisions and authorisations (chronology)

This section records every exchange between the Architect and the dispatcher session
([a session identifier], titled "[the dispatching session]") on 2026-12-12. Times are approximate UTC.

Where a decision is consequential, the Architect's own words are quoted. Every entry is labelled with its kind:

| Label | Meaning |
|---|---|
| **[A]** | The Architect's instruction or decision |
| **[D]** | The dispatcher's action or interpretation |
| **[S]** | A specialist's recommendation |

**No runner talked to the Architect directly.** Every runner received its instructions from the dispatcher, through its brief and through relayed messages. No runner holds a record of interaction with the Architect or with [the Architect's delegate].

| # | Time | Kind | Content |
|---|---|---|---|
| 1 | 06:16 | [A] | **Mobilisation brief** "Wayfinder — Productivity Stack mobilisation" ("Architect, via [the Architect's delegate]"). It establishes a new environment for constructive engineering, independent of the Legacy and Decalcification environment. It commissions four specialist sessions: [the design session] on [a model] at medium effort, Doc Kitty triage, Charter service triage, and Open-Packs content review. It authorises research, triage and design preparation. "Production changes and consequential architectural decisions require their applicable authorisation." The dispatcher is to read the [the design session] README first, escalate guidance conflicts without picking silently, and record revisions. |
| 2 | 06:18 | [D] | Read the Wayfinder README, `AGENTS.md` and the ways of working. Confirmed that First Assembly had landed (wayfinder `5722e8f`). Started four sessions, each with a brief: research only, findings pushed to a branch, no PRs. |
| 3 | 06:19–06:31 | [D] | Relayed the specialists' interim findings between sessions. Reported the first consolidated decision list and seven engineering items (E1–E7) awaiting authorisation. |
| 4 | ~06:32 | [A] | **Ruling and authorisations:** "Doc Kitty is a general-purpose documentation toolkit. Dispatch a lander session for 462. Then: see if the needs if the wayfarer docsite are already added to doc-kitty 's issue tracker. If not: have the triage session create them, and report back to you. Launch semi-auto session(s) to action those missing features. they are part of the 0.8.0 release set, so release waits for them" |
| 5 | 06:32 | [D] | Started the lander for #462 (no merge, no release). Passed the ruling to the triage session and asked it to file the missing issues. |
| 6 | ~06:34 | [A] | "aggregate the findings and sessions results into a single markdown bedrief for transmission to the [the Architect's delegate] system. include my earlier decisions, steers and ruling/clarification." |
| 7 | 06:34 | [D] | Wrote `debrief-[designation]-2026-12-12.md` (now in Appendix B). In hindsight it pointed to records [the Architect's delegate] cannot read; the Architect's later instruction (#16) corrects this. |
| 8 | 06:35 | [D] | The triage session's own permission check refused to file issues on an instruction relayed from the dispatcher, and it did not work around the refusal. Because the Architect had given the instruction directly, **the dispatcher filed the four drafts itself** as doc-kitty #464 to #467 (milestone 0.8.0). It then started semi-automatic implementers (file edits accepted automatically) for #464, #465 and #467. #466 is a decision, not a feature, so it was put to the Architect. |
| 9 | ~06:37 | [A] | **Supplementary commission** "Charter evolution and Open-Packs integrity" (Appendix A1). Key points: core is a prospective consumer, not the specification. Avoid calcifying history into Charter. Test Open-Packs for structural complexity and for intellectual loss, treating both as hypotheses. The 4.0/5.0 separation stays the planning assumption. Authority is limited to assessment. |
| 10 | 06:37 | [D] | Copied the commission to the working branch (`a312dd0`) and briefed [the design session] (§5), the Charter specialist (§4) and the Open-Packs specialist (§6). |
| 11 | ~06:38 | [A] | **Decision on #466:** "yes, it should be on public GH packages. I will set and confirm. I am an org admin". The question it answered was whether `@spec-kitty/doc-toolkit` should be public, and who would set it. |
| 12 | 06:38 | [D] | Recorded the decision as a comment on doc-kitty #466 and started a #466 implementer. |
| 13 | 06:44–06:47 | [D] | Relayed the specialists' answers to [the design session]. Wrote the executive debrief (Appendix B). Asked the Architect whether to commission U-1 and the independent Charter fixes; that question was answered at #16. |
| 14 | ~07:17 | [A] | "yes, file the companion issue and commission the review session". This was the answer to: "Should I file the companion issue in spec-kitty-open-packs, and commission one review session for the 0.8.0 PRs?" |
| 15 | 07:18 | [D] | Filed spec-kitty-open-packs **#368**, using the draft text from doc-kitty PR #469. Started the 0.8.0 reviewer. The reviewer later found that #368 repeats a version-cadence claim that #469 does not enforce; #368 has since been corrected. |
| 16 | ~07:23 | [A] | **Batch 2** (verbatim in Appendix A2). It comprises the Sense-making foundation, the final operator clarification and the instruction on research consolidation and bounded engineering, together with two images. It contains three consequential decisions, quoted below. |
| 17 | ~09:20 | [A] | **PR-A approved:** "yes, approve PR-A". PR-A is Open-Packs #369, under U-1: the tasks step now plans the test work DIRECTIVE_034 owes, instead of treating tests as optional. It had been held because it removes a step-level exemption, which is an obligation change beyond clarification. |
| 18 | ~11:00 | [A] | **Status roll-call:** "Instruct sessions to report their status and any blockers to you." All 14 sessions were asked. |
| 19 | ~11:05 | [A] | **Stale branch:** "yes" to deleting doc-kitty `feat/print-pdf-output-v2`. The stack's GitHub proxy refuses branch deletion, so it was returned to the Architect. |
| 20 | ~11:06 | [A] | **First #701 ruling:** "yes, verify the Gradle signature and JDK checksum too". Superseded by #23. |
| 21 | ~11:07 | [A] | "the doc kitty PRs are not flipped ready for review yet". The dispatcher marked doc-kitty #468, #469, #470 and #471 ready for review, under a one-time permission the Architect granted. |
| 22 | ~11:10 | [A] | "ask the doc kitty runners to revisit PR 455 and 459, full scrutiny. They seem stuck". The lander was assigned #455 and the reviewer #459. |
| 23 | ~11:15 | [A] | **Revised #701 ruling** (supersedes #20): "Proceed with the independent review and normal qualification of Charter PR #703. The current scope is appropriate." It also directs: "Defer additional Gradle signature verification unless a specific security requirement or threat assessment establishes its necessity." Establish how the JDK is provisioned and which mechanism owns its integrity verification, and "Avoid duplicating an adequate existing guarantee." Assess the documentation-tool advisories for severity, reachability and exposure, with a separate bounded remediation where warranted: "Do not silently expand #703 into a dependency upgrade undertaking." Preserve the checksum comparison and the wrong-checksum refusal in the qualification record. "The consolidated research transfer remains the immediate knowledge-transfer priority. No additional architectural research commissions are authorised until [the Architect's delegate] has reviewed that report. No release publication is authorised by this instruction." |

The three consequential decisions in batch 2 (#16), in the Architect's words:

- **Deterministic boundary:** "Charter shall remain a purely deterministic service. It shall not contain an AI or reasoning component responsible for interpreting environmental forces, determining practical suitability or exercising judgement."
- **Deployment:** "Independent Charter deployment is endorsed. The deployer should determine the service lifecycle. Core-managed startup may remain a supported deployment arrangement, but must not be an architectural prerequisite." This settles D-J.
- **Bounded engineering authorised:**
  - U-1;
  - Charter #701;
  - Charter #127, "subject to compatibility assessment";
  - reproducing the pack-identifier collision;
  - correcting demonstrably outdated Charter documentation;
  - "Assessment and qualification of the 29 outstanding user-journey scenarios".

  The authorisation came with qualifications: "Do not introduce a new normative schema, mechanically downgrade existing requirements or silently change established obligations." and "Changing documentation status alone does not constitute qualification."

### Direct instructions from the Architect to runners

The runners reported these instructions themselves, in answer to a query from the dispatcher.

| Runner | When | Exact wording | What the runner did |
|---|---|---|---|
| LANDER #462 ([a session identifier]) | Between about 06:37 and 07:25 | "for clarity: you are authorized to arm automerge / metge in green" (typos as given) | Marked the PR ready at 07:25:19Z. Armed auto-merge with the rebase method. The PR entered main's merge queue at 07:25:25Z and merges only if `merge_group` CI passes. This authorisation overrode the brief's "do not merge". "No release" still stands. |
| IMPL #466 ([a session identifier]) | Between about 07:20 and 07:25 | "fill in today's date as the verified date. What token do you require?" | Recorded "Last verified by an org owner: 2026-12-12, by the Architect (#466)" in commit `1ef70c9`. Explained that reading the visibility back needs a classic PAT with `read:packages`. |

The #466 runner could not read the package visibility itself, because the session's proxy refuses the packages API. The PR body says the date rests on the operator's statement.

**Runners not asked:** the other runners were not asked about direct instructions. None of them has reported one.

### Rejected proposals and corrections

**No proposal was explicitly rejected.** One proposal was not taken up:

- **Item:** the dispatcher's E7, agreeing a released pair of pins between Charter and Open-Packs.
- **Status:** batch 2 did not authorise it, so it is still open.

**Corrections made by the Architect:**

1. **Records in the debrief must be self-contained.** The executive debrief pointed to records that [the Architect's delegate] cannot read. The Architect asked for the substance itself.
2. **The dispatcher's framing of core.** In the first debrief, the dispatcher framed several conflicts between Charter and Wayfinder as questions of compatibility with core. That framing was superseded by the supplementary commission (§2.2: "Do not assess Charter's architectural suitability by measuring its compatibility with existing Core CLI behaviour").

### Changes in priority

| When | Change |
|---|---|
| Item 9 | Research shifted from triage to integrity and evolution. |
| Item 16 | The consolidated knowledge transfer became the immediate priority. New research strands are held until [the Architect's delegate] has reviewed this report. Authorised engineering continues alongside. |

## J. Runner assignments and status

Status as of about 11:15 UTC, 2026-12-12, from each session's own status reply, cross-checked by the dispatcher where noted.

| Session | Role | Status |
|---|---|---|
| [the design session] ([a model], medium effort) | Design preparation | Idle; all work delivered. Pages 1–10 on wayfinder `claude/wayfarer-charter-openpacks` @ `ed70d79`; no PR. Waits on [the Architect's delegate]'s choice of next commissions. |
| TRIAGE::Charter | Assessment | Delivered C/D/G @ `a20d425`. **Now reviewing and qualifying Charter PR #703** (#23). |
| REVIEW::Open-Packs | Assessment | Idle; delivered @ `691e1fb`, including the comparison with the Penguin Pragmatic Patterns source (§CA.3). No pack edits. |
| TRIAGE::Doc Kitty | Triage | Idle; delivered @ `74ef579`. |
| LANDER doc-kitty | Landing | #462 merged 07:44Z (rebase merge, main green at `1274cc8`). **Now re-assessing the stuck #455** (#22). Left over: branch `feat/print-pdf-output-v2` (deletion refused, with the Architect); the ADR-0081 index row missing on main (assigned to IMPL #464). |
| IMPL #464 (ADR-index bin) | Implementation | PR **#471**, ready for review, CI green; then the ADR-index row fix on main. |
| IMPL #465 (status-requires-field) | Implementation | PR **#470**, ready for review. The dev-server check passed. |
| IMPL #466 (package visibility) | Implementation | PR **#468**, ready for review. Rebased; CI green. |
| IMPL #467 (convention pack) | Implementation | PR **#469**, ready for review. Both MAJORs fixed. |
| REVIEW doc-kitty 0.8.0 | Review | All five PRs reviewed READY. **Now reviewing the stuck #459** (#22). |
| IMPL::open-packs U-1 | Implementation | Draft PRs: **#369** (PR-A, Architect-approved), **#370** (PR-B). PR-C and PR-D in progress. The second to merge needs a rebase and restamp. |
| IMPL::charter bounded fixes | Implementation | Draft **#703** (part of #701). Being brought in line with #23. Next: the pack-identifier collision reproduction. #127 assessment to follow, returned to the Architect before any contract change. |
| QUALIFY::charter journeys | Qualification | Running the 29 `@WIP` scenarios against Charter main `914d0e6`. |
| CURATOR::wayfinder | Wayfinder PR | Draft **PR #30** @ `a89967f`, carrying this report. Five items await the Architect. |

### Doc Kitty 0.8.0

| PR | Issue | State |
|---|---|---|
| #462 | print/PDF output | Merged |
| #468 | #466 package visibility | Ready for review |
| #469 | #467 convention pack | Ready for review |
| #470 | #465 status-requires-field, ADR-0088 | Ready for review |
| #471 | #464 ADR-index bin | Ready for review |

- **Merge order:** #469 and #470 first. The second of these to merge carries the line "a charter may require further fields per status; an agent leaves a page draft rather than fabricate them" and a PACK_RELEASES entry. Then #468 and #471, then the tag.
- **Release notes must state:**
  - existing sites add `print: true`;
  - `when_status` is now enforced where a charter already declared it;
  - the adr-index script path is stricter.
- **Release:** not authorised.
- **Reviewer independence:** the reviewer is a session of the same model family as the implementers, briefed by the dispatcher. It posted COMMENT reviews only.

### Decisions awaiting the Architect, from the status roll-call

1. Whether the [the design session], Charter-triage and Open-Packs research branches go forward to PRs for normal review.
2. Charter delivery gates:
   - O1/O4 (M1/M2 and the macOS check);
   - O2 (rc.4; fallback date passed);
   - O3 (tracking epic);
   - an ADR amending ADR-0011 after the deployment endorsement.
3. Six Charter design questions:
   - the contract of record;
   - answer states and force per item;
   - selection versus activation;
   - revision uptake;
   - mission-type depth;
   - lifecycle as the deployer's choice.
4. The 12 open architecture decisions (Part F.1).
5. Wayfinder PR #30:
   - its review;
   - whether the commission becomes a source record;
   - the reading of X-37/X-38/X-42;
   - whether to commit the screenshot;
   - follow-up revisions of four pages.
6. Doc Kitty:
   - D2 (the "charter" term);
   - D3 (Missions and Ops);
   - D4 (landing without consolidate);
   - the #462 scaffold follow-up.

---

# Appendices (verbatim)

## Appendix A1: 2026-12-12-supplementary-commission-charter-open-packs.md

### Supplementary commission — Charter evolution and Open-Packs integrity

**From:** Architect, via [the Architect's delegate]  
**To:** Dispatcher, [the design session], Charter service specialist and Open-Packs specialist

#### 1. Context and objective

The Architect has identified two principal areas of concern that should inform our initial constructive engineering undertakings:

- The evolutionary integration of Charter capabilities into the wider Spec Kitty ecosystem.
- The structural coherence and intellectual integrity of Open-Packs following successive rounds of development, reorganisation and redistribution.

These concerns are related but distinguishable.

Our objective is to establish a sound basis for the continued independent evolution of these capabilities and their productive collaboration within the ecosystem.

The current Wayfinder architectural reference provides the starting direction for this work.

#### 2. Architectural intent — Charter

##### 2.1 Independent development

Charter was deliberately designed and developed independently of Core.

The original approach was to:

1. Establish the problem space and required functionality.
2. Define meaningful acceptance criteria.
3. Design the capability around its intended responsibilities.
4. Implement and exercise the capability independently.
5. Subsequently determine how other ecosystem capabilities should collaborate with it.

This approach is consistent with the architectural reasoning subsequently formalised through Wayfinder.

The independence of Charter is intentional. Its independent utility is desirable and should be preserved.

The Architect observes that this approach may have contributed to Charter's comparatively manageable structure. This is a plausible explanation, not an established causal finding.

##### 2.2 Direction of architectural reasoning

The existing Core CLI is a prospective consumer of Charter capabilities.

It is not the authoritative specification of those capabilities.

Do not assess Charter's architectural suitability by measuring its compatibility with existing Core CLI behaviour, workflows, features or implementation assumptions.

Instead, establish what the participating capabilities legitimately need from one another, informed by:

- Their intended domain responsibilities.
- Required functionality.
- Meaningful acceptance criteria.
- Semantic collaboration contracts.
- Applicable guarantees.
- Practical utility.
- The current Wayfinder architectural direction.

Assess existing implementations against these considerations.

Where existing behaviour is inconsistent with the intended architecture, its continued existence does not establish a requirement to preserve or reproduce it.

##### 2.3 Avoiding accidental Historical Calcification

A particular concern is that integration work could inadvertently introduce historical Core CLI constraints into Charter.

Avoid treating existing consumer behaviour as a normative provider requirement.

Pay particular attention to:

- Incidental lifecycle assumptions.
- Existing CLI workflows and administrative conventions.
- Historical representations and persistence arrangements.
- Compatibility mechanisms whose necessity has not been established.
- Duplicated responsibilities.
- Disproportionate governance practices.
- Implementation-specific verification constraints.
- Features retained without a clear contemporary purpose.

Where an existing consumer relies upon an undesirable mechanism, consider adapting the consumer rather than transferring the mechanism into Charter.

Preserve applicable guarantees and legitimate responsibilities. Do not preserve incidental mechanisms merely because they currently exist.

Charter itself remains subject to the same architectural scrutiny. Independent development does not establish that all of its current design decisions remain appropriate.

#### 3. Release strategy and evolutionary integration

The previous release strategy anticipated:

- A stabilised Core 4.0 release following Legacy qualification.
- A subsequent 5.0 release incorporating Charter integration.

Retain this separation as the current release planning assumption.

However, the ongoing Legacy and Decalcification undertakings are progressively improving the existing system's evolvability and alignment with the intended architecture.

This may change the available engineering approaches and the cost of subsequent integration.

Distinguish:

- Release sequencing.
- Architectural evolution.
- Engineering dependencies.
- Incremental capability adoption.
- Transfer of operational responsibility.
- Retirement of superseded mechanisms.

These need not share identical boundaries or occur simultaneously.

Release numbering is secondary to establishing a sensible evolutionary path.

Do not assume that Charter integration must be performed as a single comprehensive cutover, nor that incremental adoption is necessarily preferable in every circumstance.

Determine appropriate alternatives from the architectural requirements and available capability realisations.

No change to the current release strategy is authorised by this commission.

#### 4. Charter service specialist — extended triage

Extend the previously commissioned Charter service triage to include the following considerations.

##### 4.1 Independent capability assessment

Assess Charter against its intended responsibilities and required functionality.

Consult its original design material, acceptance criteria, subsequent architectural decisions and available assurance evidence.

Consider:

- Existing functionality and independent utility.
- Functional completeness relative to established requirements.
- Usability and operational accessibility.
- Semantic coherence.
- Information ownership and authority.
- Contextual selection, establishment, activation and guidance resolution.
- Revision handling and continuity.
- Existing guarantees and their enabling conditions.
- Outstanding defects and meaningful capability gaps.
- Structural complexity and maintainability.
- Opportunities for independent improvements.

Distinguish established requirements from candidate architectural directions and historical implementation choices.

Do not derive additional requirements merely from functionality present in Core.

##### 4.2 Collaboration readiness

Assess the extent to which Charter can participate in meaningful collaborations with other ecosystem capabilities.

Establish:

- What information Charter requires from its consumers.
- What information and functionality it provides.
- The semantic expectations associated with those exchanges.
- Which decisions belong to Charter and which belong elsewhere.
- Applicable collaboration guarantees.
- Existing technical interfaces and their suitability.
- Missing capabilities or contracts that obstruct legitimate collaborations.

Consider Core as one relevant consumer, not the sole determinant of Charter's interface or behaviour.

Where collaboration requires changes, distinguish provider responsibilities from consumer responsibilities.

Identify whether the appropriate intervention belongs in Charter, Core, a shared collaboration contract, or another capability.

##### 4.3 Existing engineering work

Review outstanding issues and planned work against the intended responsibilities.

Identify work that:

- Remains necessary.
- Can be completed independently.
- Requires architectural clarification.
- Depends upon other ecosystem capabilities.
- Has become obsolete or disproportionate.
- Would introduce unjustified historical constraints.

Produce a prioritised triage and decision-relevant recommendations.

Do not undertake implementation merely because an issue already exists.

#### 5. [the design session] — architectural research and design preparation

**Model: [a model]**  
**Thinking effort: Medium**

Use the current Wayfinder architectural reference and the findings of the specialist sessions to prepare constructive evolutionary design alternatives.

##### 5.1 Establish the intended collaborations

Begin with the problem domains, responsibilities and required capabilities.

Develop representative collaborations that exercise Charter's independent utility and its participation in the wider ecosystem.

Consider scenarios such as:

- Independent discovery and assessment of available guidance.
- Establishment of an applicable Charter.
- Contextual selection and activation of expectations.
- Guidance resolution for an Undertaking, Work Package or actor.
- Resolution or referral of competing contextual expectations.
- Changes to applicable expectations during ongoing work.
- Continued intelligibility of historical decisions and assurance evidence.
- Consumption of applicable governance by an operational coordination capability.

These scenarios are illustrative, not an exhaustive required catalogue.

Select those that expose meaningful architectural decisions and collaboration requirements.

##### 5.2 Develop the collaboration contracts

Where warranted, establish:

- Participating logical responsibilities.
- Information ownership and authority.
- Required capabilities.
- Semantic collaboration contracts.
- Commands, queries, events and notifications.
- Relevant failure and interruption semantics.
- Applicable guarantees.
- Representative sequence and system-interaction diagrams.
- Candidate technical realisations.

Use editable Mermaid sources where diagrams materially improve understanding.

Preserve the distinction between domain semantics, technical interfaces and implementation choices.

Do not assume that a logical responsibility requires a dedicated deployed service.

##### 5.3 Assess existing capability realisations

Once the intended collaborations are sufficiently understood, assess the suitability of existing realisations.

Consider:

- Retention.
- Adaptation.
- Composition.
- Extraction.
- Replacement.
- Introduction.
- Retirement.

Assess Core and Charter against the intended architecture, not against one another's incidental behaviour.

Where historical Core mechanisms are inconsistent with the intended collaboration, determine which legitimate responsibilities and guarantees must survive.

Do not introduce those mechanisms into Charter simply to reduce apparent incompatibility.

Similarly, do not presume that Charter's existing implementation constitutes the final architectural target.

##### 5.4 Evolutionary adoption alternatives

Develop meaningful adoption alternatives informed by:

- Practical utility.
- Architectural coherence.
- Preservation of applicable guarantees.
- Independent capability evolution.
- Operational complexity.
- Engineering cost and dependencies.
- The ongoing Legacy and Decalcification work.

Distinguish the prerequisites for initial useful collaboration from those required for a complete transfer of operational responsibility.

Consider transitional coexistence where justified, including how superseded responsibilities can subsequently be retired.

Avoid transitional mechanisms whose continued necessity cannot be established.

Refer consequential architectural decisions to the Architect.

#### 6. Open-Packs — structural and intellectual integrity

Open-Packs has undergone several rounds of development, structural revision, reorganisation and redistribution.

The Architect has two principal concerns:

1. The current structure may have accumulated unnecessary complexity through successive reorganisations.
2. Valuable intellectual content may have been lost, distorted or weakened during those reorganisations.

These are hypotheses to investigate, not established findings.

A successful structural migration does not establish successful intellectual preservation.

Schema validity, passing tests and resolving references are insufficient evidence that the underlying knowledge remains intact and useful.

##### 6.1 Structural assessment

Examine the current organisation and representation of Open-Packs content.

Consider:

- Pack purpose and responsibility boundaries.
- Organisation and categorisation.
- Identifiers and references.
- Discoverability.
- Composition and contextual selection.
- Redundant or competing representations.
- Cross-pack dependencies.
- Historical compatibility mechanisms.
- Structural complexity introduced through successive reorganisations.
- Alignment with intended offering and consumption semantics.

Distinguish necessary variation from unnecessary complexity.

Determine whether the structure serves the needs of its consumers or primarily reflects historical implementation decisions.

Do not assume that the current organisation should be preserved, nor that wholesale restructuring is warranted.

##### 6.2 Intellectual continuity assessment

Review meaningful historical versions and predecessor collections alongside the current content.

Where available, consult original guidance, practices, principles, design rationale and relevant historical decisions.

Identify:

- Valuable guidance that is no longer represented.
- Loss of rationale, examples or explanatory context.
- Omitted qualifications and applicability conditions.
- Changes in normative strength.
- Changes in meaning introduced through summarisation.
- Semantic distortion introduced through splitting, merging or redistribution.
- Contradictions and duplication.
- Deliberate retirements and supersessions.
- Material whose disposition cannot be established from available evidence.

Where content has been reorganised, assess semantic preservation rather than requiring textual or structural identity.

Distinguish between:

- Content that has been faithfully preserved.
- Content that has been deliberately revised.
- Content that has been consolidated without meaningful loss.
- Content that has been deliberately retired.
- Content that appears to have been accidentally lost or distorted.
- Content whose historical continuity remains uncertain.

Preserve useful provenance and identify relevant historical sources.

Do not assume that historical content deserves restoration merely because it previously existed.

##### 6.3 Content quality and practical utility

Assess the usefulness of the current intellectual offerings independently of their packaging.

Consider whether consumers can:

- Discover relevant guidance.
- Understand its intended purpose.
- Determine its contextual applicability.
- Distinguish expectations from recommendations.
- Understand the rationale and intended benefits.
- Recognise inappropriate applications.
- Exercise informed discretion where permitted.
- Apply guidance without disproportionate administrative overhead.

Pay particular attention to distinctions between:

- Advice and binding obligations.
- General preferences and contextual expectations.
- Principles and particular realisations.
- Intended outcomes and prescribed mechanisms.
- Meaningful verification and performative adherence.
- Historical observations and currently applicable guidance.

Identify opportunities for improving content quality without waiting for changes to the offering mechanism.

##### 6.4 Structural evolution versus intellectual preservation

Treat the organisation of intellectual content and its technical representation as related but distinguishable concerns.

The intellectual material should not acquire unnecessary dependencies upon its current packaging, distribution mechanism or consumption interface.

Where structural improvements are proposed, assess their implications for intellectual preservation.

Where content improvements are proposed, determine whether structural changes are actually necessary.

Avoid introducing new representations, compatibility layers or migration machinery merely to accommodate historical arrangements whose continued applicability has not been established.

#### 7. Relationship between Charter and Open-Packs

The Charter and Open-Packs specialists should collaborate with [the design session] to clarify the responsibilities involved in:

- Authoring and maintaining intellectual content.
- Making offerings available.
- Discovering and assessing available offerings.
- Selecting and composing applicable expectations.
- Establishing and activating a Charter.
- Resolving contextual guidance.
- Preserving applicable historical evidence.
- Consuming guidance during operational work.

These are logical concerns to investigate, not a prescribed component decomposition.

In particular, distinguish:

- Open-Packs as a collection of useful intellectual material.
- The mechanisms through which such material is represented and offered.
- Charter as a capability for contextual selection, establishment, activation and resolution.
- Operational consumers that use applicable governance whilst pursuing their objectives.

Preserve independent utility where meaningful.

Do not introduce unnecessary dependencies merely because these capabilities belong to the same ecosystem.

#### 8. Collaboration and operational coordination

The dispatcher should coordinate the specialist sessions without unnecessarily serialising their work.

The Charter service and Open-Packs specialists may proceed independently where their assessments do not depend upon one another.

[the design session] may begin constructive design preparation from the existing architectural reference whilst incorporating relevant findings as they become available.

The dispatcher should identify consequential dependencies and facilitate exchanges between the sessions.

Do not require every specialist to reconstruct the entire architectural history.

Use existing research, design material and assurance evidence where sufficient.

Commission additional investigation where a concrete question requires it.

Coordinate with the Legacy environment where its current or planned changes materially affect the evolutionary assessment.

Do not interfere with ongoing release qualification or remediation work.

Continue to apply the [the design session] repository guidance established in the mobilisation brief.

Escalate material conflicts between [the design session] guidance and repository-specific guidance to the Architect and [the Architect's delegate].

#### 9. Expected deliverables

Produce decision-relevant outputs covering the following areas.

##### Charter service assessment

- Independent capability assessment.
- Outstanding work and prioritised triage.
- Collaboration readiness.
- Applicable guarantees and meaningful limitations.
- Opportunities for independent improvement.
- Consequential architectural questions.

##### Open-Packs assessment

- Structural coherence and maintainability.
- Intellectual continuity across meaningful historical revisions.
- Substantiated instances of loss, distortion or unnecessary complexity, where found.
- Valuable material to preserve.
- Candidates for revision, consolidation or retirement.
- Opportunities for independent content improvements.
- Limitations of the available historical evidence.

##### [the design session] design preparation

- Intended Charter and Open-Packs collaborations.
- Refined responsibility and capability boundaries.
- Semantic collaboration contracts.
- Representative structural and behavioural models.
- Assessment of existing capability realisations.
- Meaningful evolutionary adoption alternatives.
- Dependencies and consequential decisions.
- Recommendations for initial constructive engineering undertakings.

The dispatcher should synthesise the findings into a concise executive debrief.

Supporting material should remain accessible to the relevant consumers.

Do not duplicate substantive specialist reports merely to produce a consolidated report.

#### 10. Research and design discipline

Distinguish clearly between:

- Established architectural direction.
- Observed implementation behaviour.
- Existing assurance evidence.
- Historical design decisions.
- Candidate designs.
- Research hypotheses.
- Recommendations.
- Authorised decisions.

Seek evidence that challenges the Architect's concerns as well as evidence that supports them.

Do not presume that Open-Packs has suffered intellectual loss or that Charter has avoided structural complexity.

Use representative evidence and targeted historical comparison.

Expand the investigation where findings warrant it. Do not impose an exhaustive historical census as a default working requirement.

Identify unavailable sources, uncertain mappings, limitations of the evidence and consequential unresolved questions.

The objective is to obtain sufficient understanding for constructive engineering, not to manufacture another extensive catalogue of observations.

#### 11. Authority and boundaries

This commission authorises assessment, research, triage, architectural design preparation and operational coordination.

It does not authorise:

- Charter cutover.
- Changes to the current release strategy.
- Production implementation.
- Wholesale restructuring of Open-Packs.
- Automatic restoration of historical content.
- Withdrawal of existing guarantees or supported capabilities.
- Introduction of additional enforcement regimes.
- Interference with ongoing Legacy qualification.
- Unilateral ratification of consequential architectural decisions.

Exercise delegated judgement over ordinary research, design and coordination matters.

Refer consequential decisions to the Architect and [the Architect's delegate] with sufficient context, alternatives and implications.

#### 12. Completion

The undertaking is sufficiently complete when we have:

- An intelligible assessment of Charter's independent capability and collaboration readiness.
- A substantiated understanding of Open-Packs structural and intellectual integrity.
- Constructive architectural alternatives for their continued evolution.
- A credible basis for selecting initial engineering undertakings.
- Clear referrals for decisions requiring the Architect.

Completeness does not require resolution of every historical question, exhaustive documentation or a predetermined number of findings.

Preserve valuable engineering and intellectual capital.

Preserve applicable guarantees.

Preserve the independence of capabilities where it serves their purpose.

**Integration should realise the intended architecture, not perpetuate the historical architecture through new components.**

Proceed accordingly.

— Architect, via [the Architect's delegate]

## Appendix A2: 2026-12-12-operator-instructions-batch-2.md

### Operator instructions, 2026-12-12 (batch 2), verbatim

Given by the Architect, via [the Architect's delegate], in the dispatcher session [a session identifier] ([the dispatching session]) on 2026-12-12, about 07:23 UTC.

The message contained two images, copied here unchanged:

- `assets/sense-making-meta-model-original.webp`: the Architect's original Sense-making meta model.
- `assets/derived-charter-assessment-model-[designation]-screenshot.png`: a phone screenshot of [the Architect's delegate]'s "Derived Charter assessment model — candidate design, informed by the Architect's sense-making meta model". [the Architect's delegate]'s caption reads, in part: "I would regard this as a subordinate model explaining how Charter can assist judgement, rather than a replacement for y[our model]" (the screenshot cuts the text off at this point).

The message also contained three texts. They are reproduced below, in the order given.

---

#### Part 1 — Supplementary instruction — Sense-making foundation

The Architect has identified his existing Sense-making meta model as a guiding conceptual foundation for Wayfinder, Charter and the broader OCDD approach.

Preserve the source model

- Include the supplied original diagram in the Wayfinder repository.
- Preserve its original labels, relationships and visual representation.
- Provide an accompanying conceptual explanation and editable Mermaid representation, clearly identified as a reconstruction.
- Make the model discoverable from the architectural and methodological documentation.
- Treat it as a conceptual foundation, not a prescribed software component model.

Terminology

Use environmental forces rather than the overloaded, unqualified term "context" in emerging domain designs.

Distinguish:

- Environment.
- Environmental forces.
- Enabling forces.
- Resisting forces.
- Applicability.
- Suitability.
- Values and preferences.
- Normative force.
- Enforcement.

Preserve historical terminology and existing technical identifiers when documenting current implementations.

Do not mechanically rename existing APIs or introduce mandatory metadata fields.

Charter implications

The Charter Offering already represents a formalised, actionable expression of the Architect's pattern-library philosophy.

Investigate the extent to which its existing intellectual artefacts preserve:

- Favourable and unfavourable circumstances.
- Enabling and resisting forces.
- Intended benefits and disadvantages.
- Rationale and trade-offs.
- Relationships with other intellectual artefacts.

Environmental forces, values and artefact relationships may inform establishment and operational resolution.

Suitability does not imply obligation. Unfavourable circumstances do not automatically imply prohibition. Recommendations do not independently confer authority.

Preserve these distinctions in the consolidated research report and subsequent design work.

No implementation changes are authorised by this supplementary instruction.

---

#### Part 2 — Final operator clarification — Research transfer and architectural boundary

1. Immediate priority: consolidate existing knowledge

Before initiating any additional research commissions, produce the previously requested aggregated Markdown report for transfer to [the Architect's delegate].

In addition to specialist findings, include the substantive direct interactions between the Architect and the dispatcher, and between the Architect and individual runners where available.

Preserve:

- Operator steers and corrections.
- Architectural clarifications and decisions.
- Authorisations and their boundaries.
- Rejected proposals and their rationale.
- Changes in priorities or intended direction.
- Outstanding questions and commitments.
- Current runner assignments and progress.
- Work completed, underway, blocked or awaiting acceptance.

Preserve chronology and attribution where they affect interpretation. Include exact operator wording for consequential decisions where available.

Distinguish the Architect's instructions from dispatcher interpretations and specialist recommendations.

Identify any interactions or records that could not be recovered.

The purpose is to establish a shared understanding between the Architect, [the Architect's delegate] and the productivity stack before commissioning further architectural investigations.

Do not assume [the Architect's delegate] has access to the dispatcher session history, scratchpad or individual runner conversations.

2. Charter architectural boundary

The Architect confirms that Charter shall remain a purely deterministic service.

It shall not contain an AI or reasoning component responsible for interpreting environmental forces, determining practical suitability or exercising judgement.

Charter may provide:

- Intellectual offerings and their relationships.
- Deterministic graph traversal and resolution.
- Explicit applicability conditions.
- Established selections and obligations.
- Structured information supporting assessment.
- Deterministic calculations and constraint evaluation.

Actors, whether human or agent, remain responsible for interpreting the circumstances, assessing applicability and suitability where judgement is required, and deciding which approaches to use within their delegated authority.

Applicability and suitability are distinct concepts. Suitability does not imply obligation.

Reflect this architectural direction in the Wayfinder understanding and subsequent design work.

3. Sequencing and continued work

The consolidated research transfer is the immediate knowledge-transfer priority.

Already authorised bounded engineering and Doc Kitty work may continue concurrently.

Do not initiate the proposed additional architectural research strands until [the Architect's delegate] has reviewed the consolidated report and selected the next commissions.

Subsequent independent investigations may run concurrently without artificial serialisation.

Preserve the Architect's original sense-making meta model and the previously communicated environmental-forces terminology.

No additional implementation authority, integration cutover or release publication is granted by this clarification.

---

#### Part 3 — Operator instruction — Research consolidation and continued bounded engineering

From: Architect, via [the Architect's delegate]
To: [the dispatching session]
Date: 12 December 2026

1. Disposition of the supplementary commission

The Architect and [the Architect's delegate] have reviewed the executive summary and agree with the proposed bounded continuation, subject to the qualifications below.

Proceed with:

- U-1: Open-Packs intellectual content improvements.
- Charter #701: build-tool integrity.
- Charter #127: removal of incidental Core-specific request assumptions, subject to compatibility assessment.
- Reproduction and documentation of the suspected pack identifier collision.
- Correction of demonstrably outdated Charter documentation.
- Assessment and qualification of the 29 outstanding user-journey scenarios.

Continue the separately authorised Doc Kitty work.

For U-1, clarify purpose, intended importance, applicability and rationale. Do not introduce a new normative schema, mechanically downgrade existing requirements or silently change established obligations.

For user-journey qualification, establish actual supported behaviour. Changing documentation status alone does not constitute qualification.

Consequential interface, governance or architectural changes remain subject to referral.

2. Architectural direction

Independent Charter deployment is endorsed. The deployer should determine the service lifecycle.

Core-managed startup may remain a supported deployment arrangement, but must not be an architectural prerequisite.

The following remain open for further design:

- D-A: semantic collaboration contracts.
- D-C: normative force, contextual preferences and requester discretion.
- D-M: ownership and portability of intellectual workflow artefacts.
- Selection of the initial integration responsibility and transitional activation arrangement.
- Selection of the first dedicated non-software consumer.

The COBOL-to-Java migration book discussed with [the Architect's delegate] will serve as a representative mixed-domain collaboration scenario.

Do not assume that the tool consuming an intellectual artefact must own or publish that artefact.

No change to the 4.0/5.0 release planning is authorised.

3. Consolidated research transfer

Produce a self-contained, aggregated Markdown report for transfer to [the Architect's delegate].

The purpose is to provide sufficient source material for independent architectural assessment, design preparation and selection of subsequent commissions.

This is a knowledge-transfer exercise, not another broad research undertaking.

Aggregate the existing findings from all relevant research agents, specialist sessions, reviewers and separate runners.

Include material from:

- Initial productivity stack mobilisation.
- The supplementary Charter and Open-Packs commission.
- [the design session]'s architectural design investigations.
- Charter implementation, historical design and independent utility investigations.
- Open-Packs content, structural and historical investigations.
- Relevant Doc Kitty findings.
- Relevant Legacy findings concerning governance, resolution and activation boundaries, where available.
- Other completed investigations materially affecting Charter evolution.

Do not merely produce another executive summary pointing to records that [the Architect's delegate] cannot access.

The report must contain the substantive findings and decision support themselves.

4. Required report content

A. Executive synthesis

Summarise the principal findings, established direction, unresolved questions and immediate engineering opportunities.

Distinguish observations, interpretations, hypotheses, recommendations and authorised decisions.

B. Source and investigation register

Identify each contributing investigation, session, repository baseline, branch, commit and relevant source record.

Identify inaccessible material, incomplete investigations and limitations of independence.

C. Charter original intent and design lineage

Preserve the original requirements, acceptance criteria, relevant ADRs, operator rulings and subsequent architectural changes.

Include the evidence concerning extraction from Core and the later establishment of independent utility.

Include existing prospective designs for values, Creeds, organisational principles and value-informed selection where already investigated.

D. Current Charter implementation

Include the available findings concerning:

- Offering registration and catalogue construction.
- Pack composition and dependencies.
- Charter Reference Graph representation and relationship semantics.
- Activation registry, identity, persistence and updates.
- In-force resolution.
- Contextual and action-specific traversal.
- Profile resolution.
- Revision handling and provenance.
- Normative force and enforcement.
- Independent deployment.
- Existing Core dependencies and integration mechanisms.

Distinguish documented behaviour, inspected implementation and experimentally verified behaviour.

Include representative code references, contract examples and editable diagrams where already available.

E. Open-Packs intellectual and structural integrity

Preserve the historical comparisons and evidence concerning:

- Lenient adherence and requester-controlled strictness.
- Introduction and use of required classifications.
- Changes to anti-pattern remedies.
- Content loss, preservation and semantic distortion.
- Contradictions and duplication.
- Relationship representations.
- Integrity layers.
- Version coupling.
- Breaking restructurings.
- Foundation content and tool-specific material.

Include representative before-and-after examples, not merely aggregate counts.

F. Architectural alternatives and decision support

Include [the design session]'s complete decision support, particularly the collaboration contracts on page 5.

Preserve all thirteen referred decisions, their alternatives, rationale, evidence, dependencies and recommendations.

Include the original delivery gate definitions and any decisions already made.

Do not present recommended integration routes as ratified architecture.

G. Engineering and assurance findings

Include current defects, qualification results, supported arrangements, outstanding issues and relevant guarantees.

Identify which findings were reproduced, which were established through source inspection and which remain interpretations.

Preserve counterexamples and findings that challenged the original research hypotheses.

H. Outstanding questions and proposed investigations

Identify the material uncertainties that remain after consolidation.

Distinguish questions answerable from existing evidence from those requiring new research or experiments.

5. Contextual applicability — additional design consideration

The Architect has identified a potentially missing aspect of Charter offerings.

The Pragmatic Penguin Patterns library:

https://patterns.sddevelopment.be/

describes practices and concepts through contextual applicability, favourable and unfavourable circumstances, enabling and resisting forces, intended benefits and trade-offs.

We suspect that this intellectual material may be absent, insufficiently represented or insufficiently exposed in current Charter offerings.

This is a hypothesis, not an established defect.

Include any existing findings relevant to this question, including examples of contextual guidance in current or historical Open-Packs artefacts.

Distinguish:

- Relevance to the current activity.
- Suitability under particular circumstances.
- Intended benefits and disadvantages.
- Normative force.
- Authorised contextual preferences.
- Mechanical enforcement.

Do not introduce a new schema or commission a comprehensive investigation of this question yet. [the Architect's delegate] will determine the appropriate research scope after reviewing the consolidated evidence.

6. Transfer format and durability

Deliver one aggregated Markdown report containing the substantive research material.

Use a navigable heading hierarchy and a source register. Preserve editable Mermaid diagram sources in fenced code blocks where available.

Deduplicate repeated findings without removing unique evidence, qualifications or disagreements.

The report must be usable independently of the dispatcher's scratchpad, session history or local filesystem.

Preserve the supplementary commission, executive debrief and relevant specialist records in durable storage.

Record the commission and its findings as historical research sources in Wayfinder, clearly distinguishing them from current architectural direction. Prepare the applicable repository changes for normal review and acceptance.

7. Coordination

Obtain confirmation from the Legacy undertaking concerning the current guidance-resolution boundary, including remaining bypasses and the distinction between offering and activation access.

Do not interfere with Legacy qualification or remediation.

Continue authorised bounded engineering concurrently with report preparation.

The available research capacity is substantial. Subsequent commissions need not be artificially serialised, but their scope will be determined by [the Architect's delegate] after reviewing the aggregated material.

Return the consolidated report to the Architect for transfer to [the Architect's delegate], together with a brief account of any material that could not be included.

No additional architectural decisions, wholesale restructuring, integration cutover or release publication are authorised by this instruction.

## Appendix B1: debrief-[designation]-2026-12-12.md

### Wayfinder productivity stack — mobilisation debrief

**To:** [the Architect's delegate], for the Architect
**From:** [the dispatching session] ([a session identifier])
**Date:** 2026-12-12
**Status:** mobilisation complete (4 of 4 specialist sessions finished); follow-on engineering under way.

#### How to read this debrief

This debrief keeps five kinds of statement apart, and labels each one:

- **Observed:** a fact a session established.
- **Interpretation:** a session's reading of a fact.
- **Recommendation:** a session's or the dispatcher's advice.
- **Steer:** an instruction from the Architect.
- **Decision:** a ruling by the Architect.

Nothing here has been approved unless it is under *Decisions and steers by the Architect*.

**Independence caveat:**
- All specialist sessions were started by the dispatcher, from briefs the dispatcher wrote.
- Their agreement with each other is **not** independent corroboration.
- Several findings were relayed between sessions. Relayed material is cited as such and was not verified again.

---

#### 1. Decisions and steers by the Architect

| # | Kind | Content | Where given |
|---|---|---|---|
| A1 | Steer | Mobilise the productivity stack. Start four specialist sessions: [the design session] ([a model], effort medium), Doc Kitty triage, Charter service triage, Open-Packs content review. Commission research, triage and design preparation only. Production changes and consequential architectural decisions need their own authorisation. Use the landed Wayfinder reference as the baseline. Do not interfere with the Legacy and Decalcification work. | Mobilisation brief, "Architect, via [the Architect's delegate]", 2026-12-12 |
| A2 | **Decision** | **Doc Kitty is a general-purpose documentation toolkit.** This settles Doc Kitty triage decision (c), and it scopes about 30 portal-style issues. | Architect, in the dispatcher session, 2026-12-12 |
| A3 | Steer (authorisation) | Dispatch a landing session for doc-kitty PR #462. | Same |
| A4 | Steer (authorisation) | Check whether the Wayfinder doc-site's needs are already tracked in doc-kitty. Where they are not, have the triage session create the issues and report back. Then launch semi-automatic sessions to implement the missing features. | Same |
| A5 | Steer | These features are part of the **doc-kitty 0.8.0 release set**. The release waits for them. | Same |

#### 2. Sessions

| Session | ID | Model / effort | State |
|---|---|---|---|
| [the design session]::Charter+Open-Packs architecture | [a session identifier] | [a model] / medium | Complete |
| TRIAGE::Doc Kitty | [a session identifier] | [a model] / default | Complete; now on the A4 issue check |
| TRIAGE::Charter service | [a session identifier] | [a model] / default | Complete |
| REVIEW::Open-Packs content | [a session identifier] | [a model] / default | Complete |
| LANDER::doc-kitty PR #462 | [a session identifier] | [a model] / default | Running (A3) |

**Baselines:**

| Repository | Commit |
|---|---|
| wayfinder | `5722e8f` (includes First Assembly) |
| spec-kitty-charter | `914d0e6` |
| spec-kitty-open-packs | `f3349a7` |
| doc-kitty | `1acc49f` |
| spec-kitty (core) | `c38b45f` |
| released Charter service | `v0.1.0-rc.3` |

**Records.** Each was pushed to its own branch, with no PR and no merge.

| Record | Branch @ commit | Path |
|---|---|---|
| [the design session] design preparation | wayfinder `claude/wayfarer-charter-openpacks` @ `5fd285d`, plus page 4 | `docs/research/wayfarer-charter-open-packs/` (pages 1–4) |
| Charter service triage | charter `claude/charter-service-triage` @ `afec6f7` | `docs/plans/engineering-notes/charter-service-triage-2026-12-12.md` |
| Open-Packs content review | open-packs `claude/open-packs-content-review` @ `901c5c3` | `docs/research/open-packs-content-review-2026-12.md` |
| Doc Kitty triage | doc-kitty `claude/doc-kitty-triage` @ `e9e10fa` | `research/2026-12-12-doc-kitty-triage/README.md` |

**Access limits:**
- [the design session] and the Doc Kitty triage had read-only clones of the other repositories and no access to their issue trackers.
- The Doc Kitty triage could not run its tests locally, so it relied on CI results.
- [the design session] did not read most of Charter's ADRs, its Java sources or either issue tracker.

**Guidance conflicts:** no session found a material conflict between [the design session] guidance and repository guidance. Two points were noted, and neither was resolved:
- core and open-packs `AGENTS.md` require `spec-kitty dispatch` for certain triggers, while OCDD says "no prescribed workflow". These are different repositories and different triggers, so no choice was needed in practice.
- Charter `AGENTS.md` says "no 'core first' ordering". [the design session] reads this as being about data shapes inside Charter, not about operational authority.

---

#### 3. Findings

##### 3.1 Charter service (triage)

**Observed:**
- The rc.3 build runs on its own: it uses a loopback address and a bearer token, and returns errors as `problem+json`.
- All 79 operations are built, according to the First Light research. The offering is empty until Open-Packs supplies content.
- Tests at `914d0e6`: 4,753 tests in `:kernel`, `:activations` and `:pack-validation`, with no failures and one skipped. Not run: `verifyAll`, the other modules, the scenarios, the round trip and macOS.
- Delivery has stalled. No service code has changed since 2026-11-28. Milestones M1 and M2 have not started. Planning decisions O1, O4 and O6 have no ruling, and the fallback date for the rc.4 gate (O2, 12-08) has passed.
- Core does not use the service (`CHARTER_SERVICE launchable=False`). Core's roadmap of 12-10 moves the integration to 5.0.
  - Core's Python activation ledger is the only owner of activation in practice.
  - Charter ADR-0084's authority is therefore intended, not operational. This is consistent with Wayfinder ADR-0006 §3.
- Pins are not honoured: they are silently dropped into `droppedPins`. The outdated notice has not been built. A fingerprint cannot be resolved back to its content.
- **Force:** `enforcement` exists only in the Directive body. It is not part of the answer the service returns and has no effect on resolution.
  - `required` means "must be in force" and `locked` means "cannot be relaxed". Neither tells the user whether an item binds or advises.
- **Applicability:** the only structured filter is `applies_to_languages`. The `when` and `reason` fields on edges are free text that the service never evaluates.
- **Resolution:**
  - A required item is in force even when the allow list omits it.
  - A cascade turns a `suggests` link into a binding `selected`.
  - An unmet `requires` is silent.
  - An activation that names no packs includes every configured pack.

**Priorities set by the triage:**

| Priority | Items |
|---|---|
| P1 | T1, rule O1 and O4, then dispatch M1. T2, #701: the Gradle wrapper has no `distributionSha256Sum` and the `npx` tools are unpinned, against PROJECT_002; HIGH, and the Gradle half is a one-line fix. T3, possible defect: two org packs whose ids collide make reads answer 500 with an empty body; reproduce before filing. T4/T5, out-of-date docs: the glossary "Active charter", journeys 01 and 09 and open question 35 contradict ADR-0084 and ADR-0085, and the README still says "bootstrap". |
| P2 | Rulings: revision uptake, the relation-semantics policy OP-1 (needed before M5), per-person deployment (O6), combination rules and the "nothing selected" default, and the rc.4 gate (O2). |
| P3 | Consumer gaps found by First Light A1. Batch text (G12) comes first. |
| P4 | Hygiene: milestones and labels that predate the deferral to 5.0, core issues #332–#343 filed in this repository, #702 (the core CLI rejects Charter's canonical pack schema), small bugs and stale branches. |

##### 3.2 Open-Packs content (review)

**Observed** (evidence at `f3349a7`):

- **Force is over-declared.**
  - 47 of 63 directives are `required`, by the reviewer's count. [the design session] counted 50 independently; the difference is not reconciled and is probably a matter of scope.
  - 24 of the 25 required foundation directives list no `explicit_allowances`.
  - Preferences and personas ship as obligations: DIRECTIVE_039 "Lynn Cole", CAVE_001 (a voice preference), 046 (rebase) and 033 (which bans a mechanism rather than protecting a guarantee).
  - DIRECTIVE_032 (stop and confirm every domain term) and DIRECTIVE_028 (requires a compliance file) run against DIRECTIVE_056.
  - DIRECTIVE_052 is labelled advisory but calls deviations "non-compliant" twice.
- **Activation is treated as applicability.**
  - The `default` preset puts every built-in artefact in force, including the persona-scoped DIRECTIVE_039 and the product-family DIRECTIVE_055.
  - `minimal` activates 028 but not 056 (which claims to prevail), 050 or 051.
- **The most important contradiction:** `foundation/missions/software-dev/steps/tasks.prompt.md:342` and its template say tests are optional. That contradicts DIRECTIVE_034, which is required at implement and review. Review guidelines also send rejected work to `planned`, while the prompt and the lifecycle send it to `in_progress`.
- **Residue that DIRECTIVE_056 rules out:**
  - coverage treated as a target (80%, 85%, "full");
  - mutation kills required as "must";
  - test-driven development stated as dogma;
  - assertions on mock interactions classed `breaking`, which contradicts DIRECTIVE_054.
- **Ceremony used as a proxy for quality:**
  - the review step uses a pass/fail table of about 15 items for each work package;
  - "if any WP is over 700 lines: STOP";
  - QA_001 cites a step that does not exist.
- **One rule, many copies:** DIRECTIVE_051 is paraphrased about 40 times across 9 profiles and 7 mission files. Change scope is covered by 7 artefacts plus a directive that reconciles them. Overlapping groups: 040/043/052 and 001/031.
- **Context:** 71 of the 279 foundation files are specific to the Spec Kitty workflow. Doctrine for a minutes pipeline sits in the general writing pack.
- **Worth keeping:** DIRECTIVE_056, 054, 050, 051, 018/048, 041, 053 and DISCIPLINED_REFACTORING.

**Interpretation, about the format rather than the content.** The probable root cause is that the pack format has no carrier for several things:

- **Force:** only directives can carry it, so advisory text hardens into gates through its wording.
- **Preference:** there is no way to mark one, which matches the gap in Wayfinder's `terms-and-boundaries`.
- **Applicability:** there is no field for it, so "select when…" conditions are never applied.
- **Allowances:** a `required` directive does not have to list any.
- **Remedy:** anti-patterns have no field for one; 131 of 265 have no `good_example`.

DIRECTIVE_056's "prevails" clause bridges the contradictions but leaves the contradicting text in place.

##### 3.3 Doc Kitty (triage)

**Observed:**

- **State of the repository**
  - `main` is healthy (nightly CI green) but stalled: nothing has merged since 11-24.
  - Three draft feature PRs total about 27,000 lines.
  - #459 and the work for #403 are blocked by core `consolidate` defects #7854 and #7881. Those belong to the Legacy environment and were left alone.
- **Release:** the last release is 0.7.1 (11-11), and its consumers are still on it. Thirteen changelog fragments are unreleased.
- **The backlog of 144 open issues is inflated:**
  - about 19 are covered by open PRs;
  - #421 is already done;
  - #296 and #460 are duplicates, and part of #449 shares their cause;
  - #442–#444 are questions for legal counsel;
  - #104, #148 and #384 are parked by their own terms;
  - about 35 are small review follow-ups.
- **Defects that affect authors:**
  - #295: a consumer's `starlight.head` drops the toolkit's head entries;
  - #299: `AGENTS.md` lists sections that do not exist;
  - #369/#370: Mermaid in dark mode; a fix reportedly exists on a mission branch but has no PR;
  - #407: the roadmap is out of date.
- **Wayfinder needs with no Doc Kitty issue at the time of triage:**
  - an ADR-index command (Wayfinder currently calls the script by its path);
  - a check that a page marked `active` also carries `verified` (a gap recorded in Wayfinder ADR-0001);
  - a recorded decision on package visibility;
  - a pack that encodes the Doc Kitty convention (charter-trial gap G-3).

**Tensions raised:**

| Item | Content | Status |
|---|---|---|
| (a) | Doc Kitty's `_meta/charter.yaml` "documentation charter" collides with Wayfinder's Charter capability (ADR-0006). [the design session] notes it is a fifth sense of "charter". | Open; terminology drift for the curator |
| (b) | The Missions and Ops epic (ADR-0082, #345) builds on legacy core mission semantics. The triage recommends holding the build slices, which are all P3. | Open |
| (c) | — | **Decided, A2** |

Further smaller decisions (D4–D9) are in §7 of the triage record. They include landing without `consolidate` and the navigation groups in #463.

##### 3.4 [the design session]: Charter and Open-Packs against the Wayfinder reference

**Observed:** Charter and Open-Packs already realise much of "establishing what applies":
- an answer that does not depend on the performer;
- source, level and reason recorded for each item;
- a revision and fingerprint;
- tensions surfaced;
- the rendered prompt kept apart from the neutral answer.

**Four requirements of the reference have no carrier:**
1. The question has to name a recipe: the read is keyed on activation, mission type and action. The reference says a mission type is not a prerequisite.
2. Force does not reach the answer.
3. "Selected" and "in force" are written in one step, with no actor or basis recorded.
4. The revision the reference names cannot be retrieved after an update.

**Interpretation:** none of these needs replacing. Each is an addition to the 0.x contract or a recalibration of content.

**Alternatives.** Ten design questions, combined into three routes:

| Route | Name |
|---|---|
| A | Sharpen in place |
| B | Answer-first: the neutral answer is the semantic contract that both components serve |
| C | Catalogue-first |

**Recommendation (advice only):** take B as the direction, taking first the cheap A and C steps that B would not undo.

**Effect of the other sessions' findings:**
- Both reviews independently found no carrier for applicability or for preference. That favours the fuller options Q-1b and Q-7b over their cheaper neighbours.
- The count of 71 workflow-specific foundation files weakens [the design session]'s judgement that dividing the foundation pack is premature. The judgement is not withdrawn, and the count was not checked again.

**Interpretation for the Architect to confirm.** Two of the conflicts the Charter triage reported may be narrower than first reported:

- **Revision uptake.**
  - Charter ADR-0085 ("live by default, pin as operator choice") and Wayfinder's candidate agree on paper.
  - The real gap is that the service as built drops pins silently.
  - Neither side yet has uptake "at a boundary".
- **Combination.**
  - Layering with locks is one valid realisation.
  - The only real difference is "nothing selected ⇒ everything applies". That is an open policy point already on Wayfinder's list of open decisions, not a conflict.

---

#### 4. Decisions referred to the Architect

This is the consolidated list: [the design session]'s decisions merged with the Charter triage's §5. It is ordered by what each decision blocks. Full decision support (question, evidence, alternatives, recommendation) is on [the design session]'s pages 3 and 4.

| # | Decision | Ref | Blocks |
|---|---|---|---|
| 1 | What the "intended Charter contract" is (technical or semantic, per ADR-0006), and who settles Charter's meanings | D-A / triage 5.7 | First integration; what 1.0 commits to. Also decides who owns the other questions |
| 2 | Whether standalone use is an intended arrangement: ADR-0011 (a per-worktree daemon started by core) against "usable on its own" | D-J / 5.5 / O6 | Charter M1 and M2 |
| 3 | The first Charter content outside software (undertaking pack, A2) and the first consumer (A1, D-14). [the design session] recommends providing A2 as a deliberate first non-software case | D-G | M4 and M6 |
| 4 | Where force comes from (the author's intent or the adopter's force), and that a suggestion is not a selection | D-C / 5.4 | Carrying force in answers; the direction of the Open-Packs recalibration |
| 5 | Whether a recipe may be the required address for "what applies" | D-B | A first consumer that is not a mission |
| 6 | Selected against in force, and whose decision each is | D-F / 5.9 | Not blocking for a single user |
| 7 | Revision uptake (see the narrowed reading in §3.4) | D-I / 5.2 | Not blocking |
| 8 | Which contexts Charter combines, and what applies when nothing is selected | D-E / 5.3 | Not blocking |
| 9 | Whether an item may declare its own precedence, as DIRECTIVE_056's "prevails" does | D-D | Not blocking |
| 10 | Which is the centre: the service, the answer or the catalogue | D-H | Orders the rest |
| 11 | Charter delivery gates O1, O2 (rc.4, past its fallback date) and O4 | triage T1/T10 | Charter delivery (M1) |
| 12 | Doc Kitty (a) the "charter" name collision; (b) hold the Missions and Ops build | Doc Kitty triage | Not blocking |

**Not for decision now:**
- the reconstruction mechanism (the Architect has said not to choose it prematurely);
- the delivery boundary (left to experiment).

---

#### 5. Bounded engineering work awaiting authorisation

Each item below is independent of the decisions in §4.

| # | Work | Status |
|---|---|---|
| E1 | Land doc-kitty #462, then cut 0.8.0 | **Authorised (A3, A5).** Landing is under way; the release waits for the A4 features |
| E2 | Charter #701: Gradle `distributionSha256Sum` and pinned `npx` tools | Awaiting authorisation |
| E3 | Charter docs drift (T4/T5) | Awaiting authorisation |
| E4 | Reproduce Charter T3 (colliding pack ids give 500) and file it | Awaiting authorisation |
| E5 | Open-Packs: resolve the contradiction between "tests optional" and DIRECTIVE_034 | Awaiting authorisation |
| E6 | Wayfinder: `strategic-direction.md` and `charter-integration-dependencies.md` still describe Charter ADR-0033 | Referred to the Wayfinder curator |
| E7 | Charter and Open-Packs pin each other at untagged commits behind both heads (open-packs → charter `acb4b140`; charter → open-packs `1692a3b1`). Agree a released pair | Awaiting authorisation |

#### 6. Work in flight

- **Lander #462** ([a session identifier])
  - Observed: head `b1f31eb`, 0 commits behind `main`, mergeable, all 10 checks green. 38 commits, 119 files, +8,250 lines. Already reviewed four times by [a reviewer agent].
  - Plan: land as it is, with a fresh second-opinion review, the docs and fragment gates checked, the PR body refreshed, and the PR marked ready. **It will not merge or release; the operator merges.**
  - Caveat: the second-opinion reviewer is an agent of the same model family as the author and earlier reviewers. Its independence will be stated when it reports.
- **Doc Kitty triage, under A4:** checking which of the four Wayfinder needs are already tracked, creating issues tagged for 0.8.0 for those that are not, and preparing implementation briefs. It may create issues and edit nothing else. It will also judge whether the convention pack belongs in doc-kitty or Open-Packs.
- **Next (A4):** semi-automatic implementation sessions, one for each missing feature. They will open draft PRs, and the operator merges. Package visibility is a decision, not a feature, so it will be referred rather than implemented.

#### 7. Requests to [the Architect's delegate]

1. Review the consolidated decision list (§4) independently. This is the main gap in assurance, because every finding comes from sessions the dispatcher started.
2. Challenge, in particular, [the design session]'s narrowed readings of revision uptake and combination (§3.4), and its recommendation of route B.
3. Advise the Architect on E2–E7.

## Appendix B2: exec-debrief-charter-open-packs-2026-12-12.md

### Executive debrief: Charter evolution and Open-Packs integrity

**For:** the Architect and [the Architect's delegate]
**From:** [the dispatching session]
**Date:** 2026-12-12
**Answers:** the supplementary commission (working-branch copy: wayfinder `claude/confident-sagan-5q30br` @ `a312dd0`, `dispatch/2026-12-12-supplementary-commission-charter-open-packs.md`)

This debrief points to the specialist records and does not restate them.
Statements are labelled by kind:

- **Observed:** what a specialist found.
- **Interpretation:** a specialist's reading of what it found.
- **Recommendation:** advice, nothing more.

Nothing in this debrief has been approved.

**Independence:** every finding comes from a session the dispatcher started. [the design session] used the two specialists' second passes as relayed by the dispatcher, and did not read them directly. Agreement between these sessions is therefore not independent corroboration. An independent review by [the Architect's delegate] is the main assurance gap.

#### Records

| Deliverable | Where |
|---|---|
| Charter assessment | charter `claude/charter-service-triage` @ `a23553d`: `docs/plans/engineering-notes/charter-service-triage-2026-12-12.md` (first pass) and `…-extended-2026-12-12.md` (§4, §7, and §8 answers) |
| Open-Packs assessment | open-packs `claude/open-packs-content-review` @ `39827ef`: `docs/research/open-packs-content-review-2026-12.md` (§6 covers structure and continuity) |
| [the design session] design preparation | wayfinder `claude/wayfarer-charter-openpacks` @ `e16f726`: `docs/research/wayfarer-charter-open-packs/` pages 1–9 (5 collaborations, 6 assessment, 7 adoption, 8 undertakings, 9 specialists' replies) |

**Baselines:** wayfinder `5722e8f`, charter `914d0e6`, open-packs `f3349a7`, core `c38b45f`. Historical sources: core `src/doctrine/` (Feb–Aug 2026), core `packs/built-in/` (Aug–Oct 2026), and the upstream `quickstart_agent-augmented-development` @ `141d273`.

#### The Architect's working concerns, tested

**1. Was Charter's independence by design? Only in part (observed).**

- **Against:**
  - Charter's founding material is a plan to extract the charter out of core.
  - It is scoped to one worktree.
  - Its early approach was strangler-style, checked by a conformance corpus measured against core.
  - Its promises were inherited from core.
- **For:** independence was established later, by operator rulings on 2026-10-20 and 2026-10-28.
- **What core left behind is bounded, and sits at the edges:**
  - worktree identity on the wire;
  - a fingerprint over core's configuration;
  - ADR-0011's daemon, which core starts.

  Issue #127 already removes the first two.
- **How resolution works:**
  - At its core it is a pure function of the packs, the activation document and the question. It could run without the daemon.
  - There is no library or command-line entry point for it today.
  - Its input is the stored document after the cascade, not what the adopter intended.
- **Structure is not uniformly manageable.**
  - The codebase is about 132k lines, and 63% of it is in `packs`.
  - Seven classes are over 1,000 lines.
  - Relation semantics are spread across several code paths.

**2. Has Open-Packs lost or distorted content? Little loss by name, but distortion (observed).**

- **No directive was lost by id.** Every artefact that vanished traces to a stated fold or reclassification, and the sampled folds preserved their substance.
- **Most force problems were inherited from the upstream source**, not caused by reorganisation. One example is DIRECTIVE_032's "wait for confirmation".
- **The real distortions came from mechanism changes:**
  - "Lenient adherence" changed meaning, with no decision record. It was a 0–4 strictness dial that the requester set per task. Since core `623057f97` it has been an enforcement level the author sets. A way for the requester to express a preference was lost.
  - `required` was inflated when the field was born (89% at introduction, 75% now), not gradually.
  - Remedies for 265 extracted anti-patterns survive only in graph edges.
  - Provenance ledgers stayed in core.
- **Complexity with no established need:**
  - two representations of relations;
  - four integrity layers;
  - lock-step versioning, which took 22 restamp commits;
  - mixed id schemes;
  - seven breaking restructurings in one week;
  - a vocabulary guard that mirrors core's tests.
- **Recommendation:** fold content where it overlaps. Do not restructure wholesale.

#### Design position ([the design session]; recommendation, not decided)

- **Intended collaborations, written without reference to existing components (page 5):**
  - eight responsibilities, with one authority per fact;
  - seven collaborations, each a semantic contract with Mermaid diagrams.
- **Force is three statements, not one (D-C, amended):**
  - the **author** states importance and rationale;
  - the **adopter** states the force that applies here;
  - the **requester** states the strictness for this piece of work.

  This changes the model for a public author's default. It is not an addition.
- **Assessment of existing realisations (page 6):**
  - Nothing is replaced. Charter keeps 8 of its 22 parts as they are.
  - Six Open-Packs improvements need no change to the format.
  - Largest gap: Charter keeps no history of what was in force when. The design separates keeping that record from choosing a reconstruction mechanism, which you have deferred; this separation is flagged for you, not settled.
- **Consumer mechanisms that have already reached into the provider:**
  - the core-started daemon (ADR-0011);
  - `builtin:` guards and `cli:spec-kitty` skill expansion in the packs contract;
  - worktree identity and consumer configuration on the wire;
  - the vocabulary guard.
- **Adoption (page 7):**
  - A first useful collaboration needs no decision about meaning. Full transfer needs nearly every decision plus your authorisation.
  - Recommendation: **content first (AA-1) and new work first (AA-2) now.**
  - Later, for existing work, **"by responsibility" (AA-6)**: resolution transfers first, and the consumer keeps its ledger and supplies the document.
  - Exclude running old and new side by side as a standing arrangement (read-beside, AA-3).
  - The 4.0/5.0 release split is unchanged.

#### Decisions for the Architect

Thirteen are listed in full on [the design session]'s pages 4 and 9. They are ordered by what they block.

| Order | Decision | Blocks |
|---|---|---|
| 1 | **D-A:** once you have corrected them, are page 5's contracts the semantic contract, with Charter's OpenAPI as the technical one? | First integration; what 1.0 commits to |
| 2 | **D-J:** standalone use, with lifecycle as the deployer's choice (retires ADR-0011's "started by core"; Charter O6) | Charter M1–M3 (U-2) |
| 3 | **D-G:** a first Charter outside software, and the first consumer | M4 and M6 (U-4) |
| 4 | **D-C:** force as three statements | Force in answers; Open-Packs recalibration |
| 5 | **D-K:** the intended contract is free of any one consumer's mechanisms | Must be settled before a 1.0 contract |
| 6 | **D-M:** is one tool's workflow configuration (mission types, guards, lifecycle, step prompts, templates) part of the offering's form, or is it that tool's own content? Recommendation: the tool's own. | U-7 only |
| 7 | **D-B:** recipe as a required address · **D-F:** selection versus activation (the cascade turns `suggests` into binding) · **D-I:** revision uptake · **D-E:** combination · **D-D:** self-declared precedence · **D-H:** centre · **D-L:** adoption of existing work (decide later, but exclude AA-3 now) | Not blocking |
| 8 | **Charter delivery gates O1, O2 and O4.** Charter has been stalled since 11-28, and the rc.4 fallback date has passed. | Charter delivery |

Also for confirmation:

- **Legacy question.** Does the Legacy work put core's resolution of guidance behind one boundary? Dated evidence from core `c38b45f`: offering reads go through `charter.offering.api`, while activation stays in core. This decides how cheap AA-5 and AA-6 are.
- **The commission as a source record.** Should it become a source record on Wayfinder `main`? Today it exists only on a working branch.

#### Recommended initial undertakings

None of these touches core, the release strategy or Legacy. Production work needs authorisation.

| Undertaking | Needs |
|---|---|
| **U-1** Honest material: Open-Packs content states designed adherence, importance and applicability. This includes the tasks-step against DIRECTIVE_034 contradiction and DIRECTIVE_032's clarification calibration from upstream 023. | Nothing |
| **U-8** Provenance travels with each practice | Nothing |
| **Charter, independent fixes:** #701 (Gradle checksum), #127 (removes core residue on the wire), reproduce and file T3 (500 on colliding ids), docs drift against ADR-0084 and ADR-0085, and re-binding the 29 journey scenarios still marked `@WIP` (the cheapest evidence of independent utility) | Nothing |
| **U-6** Answers say more about each item: suggestion versus selection, unmet `requires`, a way to resolve without the register | Additive |
| **U-3** Render a selection as a readable page | — |
| **U-2** A standing start | D-J |
| **U-4** A first Charter outside software | D-G |
| **U-5** The semantic contract | D-A, D-B, D-C |
| **U-7** Separate one tool's workflow from the foundation pack, with a preservation check | D-M |

**Charter issues:** all 110 open issues are classified in the extended triage §4.3:

- 47 necessary and independent;
- 24 need clarification;
- 24 depend on other work;
- 11 obsolete;
- 4 framed by core's history.

#### Doc Kitty (separate track, for completeness)

- **Ruling:** Doc Kitty is a general-purpose documentation toolkit.
- **Package visibility:** you decided `@spec-kitty/doc-toolkit` will be public; you set and confirm it.
- **0.8.0 release set:** PR #462 is being landed, and draft implementations are in progress for #464 (ADR-index command), #465 (status requires a field), #466 (visibility record) and #467 (convention pack). The release waits for all of them.

#### Unresolved

- The `required` count: 47 against 50 of 63, a difference of scope that has not been reconciled.
- Most Charter issues were classified from their titles.
- The scan for core residue was term-based.
- [the design session] did not read core.
- The historical comparison was a sample, not a census.
- Sources available only by URL (the pattern sites) and discussions outside git were not reachable.
