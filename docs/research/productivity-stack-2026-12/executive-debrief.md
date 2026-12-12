---
title: "Executive debrief: Charter evolution and Open-Packs integrity"
description: "The dispatching session's executive debrief of 2026-12-12 answering the supplementary commission. Kept as written."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, productivity-stack, charter, open-packs, historical-record]
related:
  - research
  - research/productivity-stack-2026-12
  - research/productivity-stack-2026-12/supplementary-commission
  - research/productivity-stack-2026-12/mobilisation-debrief
---

# Executive debrief: Charter evolution and Open-Packs integrity

> [!WARNING]
> **Historical research record, kept as written. Not guidance and not a
> decision.** The dispatching session's executive debrief answering the
> [supplementary commission](./supplementary-commission.md), 12 December
> 2026. Nothing in it has been approved; its recommendations, including
> the design session's routes and proposed undertakings, are advice. The
> Architect's response to it is part 3 of the [direction of 12 December
> 2026](../../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md).
> Copied from the dispatching session's working branch (wayfinder
> `claude/confident-sagan-5q30br` at `bfcd55e`,
> `dispatch/exec-debrief-charter-open-packs-2026-12-12.md`); designations
> of agents, sessions and roles are replaced by neutral phrases in square
> brackets, and model names and session identifiers are withheld the same
> way, as for earlier records ([pull
> request #8](https://github.com/spec-kitty/wayfinder/pull/8#issuecomment-7492597079)).
> The text is otherwise unchanged.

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

## Records

| Deliverable | Where |
|---|---|
| Charter assessment | charter `claude/charter-service-triage` @ `a23553d`: `docs/plans/engineering-notes/charter-service-triage-2026-12-12.md` (first pass) and `…-extended-2026-12-12.md` (§4, §7, and §8 answers) |
| Open-Packs assessment | open-packs `claude/open-packs-content-review` @ `39827ef`: `docs/research/open-packs-content-review-2026-12.md` (§6 covers structure and continuity) |
| [the design session] design preparation | wayfinder `claude/wayfarer-charter-openpacks` @ `e16f726`: `docs/research/wayfarer-charter-open-packs/` pages 1–9 (5 collaborations, 6 assessment, 7 adoption, 8 undertakings, 9 specialists' replies) |

**Baselines:** wayfinder `5722e8f`, charter `914d0e6`, open-packs `f3349a7`, core `c38b45f`. Historical sources: core `src/doctrine/` (Feb–Aug 2026), core `packs/built-in/` (Aug–Oct 2026), and the upstream `quickstart_agent-augmented-development` @ `141d273`.

## The Architect's working concerns, tested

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

## Design position ([the design session]; recommendation, not decided)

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

## Decisions for the Architect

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

## Recommended initial undertakings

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

## Doc Kitty (separate track, for completeness)

- **Ruling:** Doc Kitty is a general-purpose documentation toolkit.
- **Package visibility:** you decided `@spec-kitty/doc-toolkit` will be public; you set and confirm it.
- **0.8.0 release set:** PR #462 is being landed, and draft implementations are in progress for #464 (ADR-index command), #465 (status requires a field), #466 (visibility record) and #467 (convention pack). The release waits for all of them.

## Unresolved

- The `required` count: 47 against 50 of 63, a difference of scope that has not been reconciled.
- Most Charter issues were classified from their titles.
- The scan for core residue was term-based.
- [the design session] did not read core.
- The historical comparison was a sample, not a census.
- Sources available only by URL (the pattern sites) and discussions outside git were not reachable.
