---
title: "Operation Crossroads: the dispositions of 22 December 2026 and the curation commission, as relayed"
description: "After Crossroads, as relayed: Q1 and Q2 disposed, Q3 to Q11 handling directions, the qualification correction, the curation commission and the rulings on Charter #434."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, disposition, handover, crossroads, definition-driven, charter, core, qualification]
authors:
  - K4::Navigator, as relayed
  - The Operator, as relayed
related:
  - context/founding-sources
  - context/architect-handover-2026-12-21-crossroads-saving-grace
  - context/architect-handover-2026-12-21-keystone-consolidated
  - architecture/domain/operational-coordination
  - plans/roadmap
  - plans/open-decisions
---

# Operation Crossroads: the dispositions of 22 December 2026 and the curation commission, as relayed

> [!NOTE]
> **Source record.** Three parts, each with its own way in.
>
> 1. **The Operator's authorisation**, given first-hand to the Custodian
>    Lab dispatcher session on 22 December 2026 and relayed verbatim by
>    that dispatcher to the session that wrote this record. The recording
>    session did not receive it from the Operator directly.
> 2. **The handover** "Crossroads — Research curation and architectural
>    handover", dated 22 December 2026, written by K4::Navigator ("[the
>    Architect's delegate]" in Wayfinder's prose). The Operator gave it to
>    the same dispatcher as the commission brief, and the dispatcher relayed
>    it as verbatim. One part did not come through verbatim: the relay
>    reduced the diagram of section 5 to a line of text, marked
>    "(Mermaid)". It is kept as relayed. As recorded, the text inside the
>    block hashes to SHA-256
>    `73b82e9c45667286bfd3700ec1b86d08e83824422a7a2c7bf33f017678925cbe`
>    (UTF-8, one trailing newline). No hash of the original exists.
> 3. **The Architect's rulings on the Charter lifecycle provision work**
>    (Charter issue 434), given first-hand to the same dispatcher in its
>    question dialogs on 22 December 2026 and relayed by it. They are not
>    recorded in any other repository.
>
> **Standing.** The dispositions Q1 to Q11 are, in the handover's own
> words, "relayed through K4, endorsed by the Operator in conversation".
> There is no separate first-hand confirmation by the Architect of the
> individual rows. The handover says that Q1 and Q2 are "explicit
> dispositions" and Q3 to Q11 "directions on handling the queue, not
> claims that all detailed semantics were newly decided". Under the [glossary](./glossary.md#authority-and-architectural-knowledge)
> the Architect's stated direction applies from the moment it is given.
> This record accepts no decision record and approves no page. Under the
> [glossary](./glossary.md#responsibility-and-authority), the Operator's
> position confers no architectural authority by itself. Not edited to
> track later decisions.
>
> **What it bears on.** The
> [Crossroads synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crossroads-synthesis-2026-12.md);
> [definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution);
> the roadmap's
> [Operation Crossroads](../plans/roadmap.md#operation-crossroads-the-yardstick-first)
> and [section 8](../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution);
> the worklist entry
> [questions left by Operation Crossroads](../plans/open-decisions.md#questions-left-by-operation-crossroads).

## The Operator's authorisation

```text
The Operator authorises a new undertaking to aggregate, curate and reconcile the findings of Operation Crossroads into Wayfinder's published documentation. Use the accompanying Markdown handover as the commission brief. Commission a fresh session, separate from the original Crossroads research session, to consult Wayfinder's current architectural descriptions, applicable decision records, the Crossroads contribution (#136), and relevant Keystone, Clockwork and Event Horizon material. The objective is to recover useful architectural and engineering knowledge and make it readily discoverable by the implementors who will evolve Charter, Open Packs and Core. In particular: Extract the substantive findings, implications, limitations and recoverable engineering capital from Crossroads. Reconcile our recent architectural dispositions with the current Wayfinder reference documentation. Distinguish research evidence from established architectural direction, incumbent implementation behaviour and proposed remediation. Preserve provenance and useful dissent without unnecessarily duplicating raw experimental records. Establish a concise and discoverable description of the intended lifecycle-definition supply and consumption arrangements. Incorporate the corrected standing of the governed consumer journey qualification. Coordinate with the Charter lifecycle provision undertaking and subsequent Core receiving-side investigation. Recover and use existing contribution practices, specialist profiles and applicable guidance by reference. Before presenting the contribution, commission an architectural and evidence review, followed by an editorial pass using the appropriate writer profile. Validate the actual documentation site, including navigation, links and discoverability of the resulting reference material. Return a draft Wayfinder PR, a concise account of the reconciliation performed, and any consequential matters still requiring architectural judgement. The intention is not to establish another research programme or documentation subsystem. Reuse and consolidate existing reference material wherever possible. Charter's lifecycle provision work may proceed concurrently. The documentation undertaking is not a new release prerequisite. No product implementation is authorised by this editorial commission.
```

## The handover

````markdown
# Crossroads — Research curation and architectural handover
**Date:** 22 December 2026
**From:** K4::Navigator, with Operator/Architect endorsement
**Audience:** Custodian Lab dispatcher, Wayfinder editorial session, Charter/Core implementors
**Standing:** Operator-endorsed direction for reconciliation; record the source and status in accordance with Wayfinder ADR-0001. Research recommendations are not automatically architectural decisions. This is a documentation commission, not authority to change product code or add release gates.

## 1. Purpose
Recover the useful intellectual and architectural capital from Operation Crossroads and make it discoverable in Wayfinder's published documentation. The research is valuable; its raw collection is not the intended reading experience for an implementor. An agent evolving Charter or Core should be able to find the current responsibility split, missing seams, applicable decisions, actual limitations and next work without reconstructing the research chronology or reading hundreds of probe files.
The direction is optimistic but evidence-led: the emerging subsystem design is more coherent than the incumbent implementation. Many of the missing capabilities already have accepted design records; closing concrete supply and consumption gaps may deliver useful operation sooner than a wholesale reconstruction. This is a hypothesis, not a schedule or claim of current readiness.

## 2. Primary sources and standing
Read current Wayfinder main and the latest head/status of [Wayfinder #136](https://github.com/open-kitty/wayfinder/pull/136) before editing. The research was inspected at draft head `df983cc12f4211115eb93c2e00b40e5e809ef4a6`; use it as a stable reference if later changes occur. Its root is [Operation Crossroads](https://github.com/open-kitty/wayfinder/tree/df983cc12f4211115eb93c2e00b40e5e809ef4a6/docs/research/operation-crossroads-2026-12/):
- [Research hub](https://github.com/open-kitty/wayfinder/blob/df983cc12f4211115eb93c2e00b40e5e809ef4a6/docs/research/operation-crossroads-2026-12/README.md): findings, method, corrections, limits.
- [Comparison and eleven decision groups](https://github.com/open-kitty/wayfinder/blob/df983cc12f4211115eb93c2e00b40e5e809ef4a6/docs/research/operation-crossroads-2026-12/comparison.md): alternatives, dissent, experiments and decision queue.
- [Supplying side](https://github.com/open-kitty/wayfinder/blob/df983cc12f4211115eb93c2e00b40e5e809ef4a6/docs/research/operation-crossroads-2026-12/supplying-side.md): contract gap inventory; decided versus undecided.
- `needs-and-definition-semantics.md`, `surviving-implementation.md`, `capital-inventory.md`, `experiments.md`, `orchestration.md`, `remediation-practices.md`, `operational-viability.md`; use `evidence/` and `probes/` selectively to verify consequential statements.
- Recover Wayfinder's current operational-coordination domain, Keystone D8 and other dispositions, Event Horizon (including ADR-0008 and its current status), Clockwork, Saving Grace, roadmap, A2/First Contact, and actual release allocation. Use current consolidated descriptions rather than stale ADR wording. See [Core #8393](https://github.com/open-kitty/spec-kitty/pull/8393), [Core #8410](https://github.com/open-kitty/spec-kitty/issues/8410) and the related qualification work; check original comments. Crossroads' studied Core baseline was `e7ad884e` after Saving Grace.
- Charter [ADR-0050](https://github.com/open-kitty/spec-kitty-charter/blob/main/docs/adr/0050-mission-types-and-lifecycles-as-declared-state-machines.md), [ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/main/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md), ADR-0054, and latest contract/service decisions. Verify the current implementation and existing related work (including Charter #434) before asserting a gap remains.
Separate observed tests/code reads, relayed findings, interpretation, established decisions, proposed remediation and actual qualification. Do not equate research PR landing with acceptance under ADR-0001. Do not rewrite historical source records; qualify or supersede them with dated pointers, and reconcile the current domain/architecture pages.

## 3. What to carry forward
### Architectural findings
- External definition supply is not definition-driven execution. At the studied baseline Core accepts external definitions but executes essentially step lists, prompts and file checks, not supplied lifecycles, guards or completion conditions.
- Hard-coded methodology moved in part from Mission Type IDs to step IDs: 19 step names drive file checks; non-work-package acceptance depends on `review` and other incumbent requirements. Some named checks can be impossible to satisfy for a legitimate definition. Do not describe this as intended general-purpose semantics.
- Recorded definition digest is not subsequently checked; edited prompts/blocking flags can take effect silently. Non-work-package step position can reset on a fresh clone without losing committed work; duplicated execution/external effects remain a risk. Distinguish authorised definition evolution from silent alteration and actual continuity from local administrative state.
- Work-package machinery has real strengths (locked append, safe integration, recovery) and defects. Recover guarantees and useful engineering capital separately from the incumbent arrangement. Of 41 assets, advocates agreed or differed only in form on 25 according to the lead's unconfirmed classification; not a mandate to retain 25 implementations.
- Charter validates lifecycle and guard artefacts, but at the investigated revision cannot bind them to a Mission Type or serve them to an executor. ADR-0050 and ADR-0089 already settle much of the missing shape: lifecycle references, step moves/completion, step transitions, action points and complete effective-definition reads. Establish what remains missing today; distinguish work-package lifecycles from undertaking-level progression and completion. Absence of a WP lifecycle does not imply a default one.
- Events restricts state vocabulary and duplicates legality checks. 7,458 of 32,107 recorded moves were rejected by a legality check while all 863 logs folded in the examined sample. `force` is overloaded; it is not reliable proof of an authorised override. Do not claim those moves were all illegal. Event records should represent actual progression and consistency, not a second source of lifecycle legality. Preserve the existing reconciliation/override questions and interim boundaries.
- Tests can preserve knowledge even when implementation-specific test code is disposable: of 90 sampled tests, 11 transferable with fixture changes, 37 preserve useful guarantees but need rewriting, 42 not transferable. One reader's sample, not a population estimate. Recover the 72 plain-language scenarios and meaningful safety/behaviour guarantees where useful. Do not reproduce the incumbent transition table or every historical test as normative methodology.
- The two spikes exposed limitations of both approaches. Adaptation ran supplied lifecycles through a patched path without removing fixed-name coupling; reconstruction ran a scratch executor with scripted performers and limited real-world capabilities. Neither proves production suitability or comparative effort. Counts and timings are evidence, not decision thresholds. The 50 test failures have mixed causes (23 definition gaps, 23 partly attributable to experimental binding); do not treat all as missing requirements. The X-E reachability experiment was descriptive, not a discriminating comparison.
### Behavioural and assurance research
Capture useful lessons in research/assurance material, not normative agent instructions: the lead revised its preferred option after an opposed review, then corrected its interpretation of decision records after verification. Four of five experimental criteria were poorly posed or handed over. Preserve corrections and limitations, including corrections to the Orchestrator findings, without repeating superseded claims as current evidence. This supports Common Ground's observations about apparent configurability, methodological entanglement, competing authority, false assurance, capital-preserving remediation and purpose before proxy. It does not establish a causal effect of new guidance. Review separation is about context and conduct; do not make model-family distinction an automatic veto of useful review.

## 4. Operator/Architect dispositions, 22 December
These are relayed through K4, endorsed by the Operator in conversation. Record provenance and reconcile formal status through the normal Wayfinder process. Do not infer further rulings from a research recommendation.
| Crossroads question | Disposition |
|---|---|
| Q1: implementation route | Definition-driven execution and retirement of hard-coded lifecycle machinery remain the destination. Do not choose adaptation versus selective reconstruction prematurely. Trace actual supply and consumption. Select implementation per concrete findings, recovering valuable capital independently of placement. |
| Q2: parallel implementation | Bounded experiments/coexistence permissible in principle, but **not warranted for this undertaking**. No second executor, further comparative experimentation or parallel product programme. Make the actual operational path definition-driven; selective reconstruction where justified. Responsibility is independent of placement. |
| Q3: step-ID guards | Existing concession is transitional, not successor domain semantics; reconcile the historical ruling with D8. No additional method-name specialisations. |
| Q4: step position | Defer until actual consumption work requires a decision. A fresh clone must not silently imply a new undertaking history. Do not choose a storage technology by inference. |
| Q5: definition integrity | Address when recording and adopting supplied definitions. Preserve truthful provenance and distinguish authorised change from accidental/silent mutation. Exact guarantee and evolution mechanics remain to be established. |
| Q6: operational record location | Defer placement until execution/persistence needs warrant it. Git is not established as universal storage. |
| Q7: executable non-software undertakings | Consistent with already-established general-purpose undertaking model; do not retreat to software-delivery-only merely because incumbent Core is specialised. Not all undertakings need executable definitions or work packages. |
| Q8: confidentiality | Legitimate quality concern; recover applicable guarantees and context when implementing, not a new unbounded requirement programme. |
| Q9: Orchestrator | Defer realisation choice; reuse Clockwork and higher-level coordination research, no presumption of existing loop retention or new service. |
| Q10: Events and append | Reuse Event Horizon role split; preserve reusable append and continuity knowledge until actual boundary decisions. No competing legality authority. Investigate actual contract constraints when needed. |
| Q11: adoption/unavailable guards | Reuse Keystone decisions; escalate actual unresolved cases when consequential. No silent fallback governance or invention of a parallel engine. |
Q1/Q2 are explicit dispositions; Q3–Q11 are directions on handling the queue, not claims that all detailed semantics were newly decided. Do not hold Charter work until every open question has been answered. Where existing direction is sufficient, use it; where a concrete user journey or contract exposes a gap, escalate that question.

## 5. Intended sequencing and responsibility
(Mermaid) Curate Crossroads into Wayfinder → Current architectural reference and evidence links. Charter lifecycle provision → Actual qualified supplying contract; Open Packs representative definitions → Actual qualified supplying contract. Reference → Charter lifecycle provision (information, not a gate); Reference → Core receiving-path investigation; Supplying contract → Core receiving-path investigation → Coherent execution remediation proposal → Qualify real representative journeys. Current governed 4.0 qualification → Progressive dogfooding when demonstrated.
The documentation session and Charter work can proceed concurrently; the B-to-C arrow represents information, not a new gate. Coordinate with Keystone and existing provisioning work. Charter session recovers current contract gaps and existing issues, then implements the already decided graph provision capabilities and qualifies actual service/contract reads. Open Packs authors compatible material; it is not required to reproduce every old guarantee. Core receiving investigation follows a usable supplying contract and traces why semantics are unused, identifies retained/retired machinery, and proposes coherent remediation. Events must support truthful recording; its ownership and later integration remain distinct from Core execution and current 4.0 release allocation. No new release prerequisite is inferred.
**Qualification correction:** Crossroads' comment on Core #8410, as relayed by the Operator, states that it has no evidence counting toward the governed consumer journey because no Charter service was run on any composition. Five related evidence pieces are separately identified by composition in that comment; the earlier proposal not to wait for S1 is superseded. Read that comment and reconcile the qualification plan. Run a coherent actual composition of the latest applicable landed Core, Charter and Open Packs with required provisioning. Do not mix disparate snapshots or substitute a contract double for the live service. Keep existing 4.0 scope and governed qualification separate from later generic FSM work; no new gates. No claim that current main is already ready.

## 6. Editorial realisation requested
Commission a fresh aggregation/curation/editorial session, distinct from the original Crossroads authoring session. Use Wayfinder's own contribution practice, existing profiles and guidance by reference. Recover current root/index/domain structure before choosing pages. Work in a topic branch and coordinate with the Lander if #136 or other relevant PRs are still in flight; avoid duplicating evidence or modifying another active branch without agreement.
- Publish a concise research synthesis (findings, strength/limits, recoverable assets, proposed remedies and links), with research explicitly labelled as evidence rather than operational doctrine. Preserve provenance and useful dissent/corrections. Avoid copying all raw transcripts or probe trees into navigable website pages. Keep raw research available by stable references; propose appropriate archival placement if excessive, but do not delete/rewrite source evidence without approval.
- Update existing architectural domain, logical/collaboration and roadmap/reference descriptions where the established direction needs reconciliation. Make the complete-definition supply → consumption → event-recording split easy to find. Separate as-is, intended design, interim arrangements and outstanding contract gaps. Prefer existing pages, anchors and links to a new parallel architecture.
- Capture Q1/Q2 and the disposition of remaining questions, and make the scope of the next Charter→Core work clear. Preserve already accepted ADRs as historical records; use amendments/supersession/pointers according to ADR-0001. No accidental Accepted status from relayed decisions or merging research. Consolidate current direction so agents need not excavate old ADRs.
- Connect the research to relevant Common Ground/assurance material where already present in Wayfinder, preserving research-versus-guidance separation; do not publish internal Kira lore or create new agent directives/toolguides. Keep public terminology Operator/Architect, not Captain.
- Run an architectural/research review of factual accuracy, decision standing and boundaries, and a writer-profile editorial pass. Ask reviewers to consult original evidence independently of the author's reasoning where practicable. Resolve consequential findings, then validate links, frontmatter, navigation and build of the actual published site. Check that the key pages are discoverable from architecture and research navigation, not merely present on GitHub.

## 7. Return and boundaries
Return a draft Wayfinder PR, concise change map (published pages and research/decision links), unresolved decisions or evidence conflicts, and validation results. Tell the dispatcher and Charter/Core owners where to consult current direction. No separate receipts, dashboards, enforcement machinery or architecture programme. No product implementation in the editorial PR, new release gate, public deployment or merge authority beyond existing arrangements. The separate Charter implementation and subsequent Core receiving-path commissions retain their own authorisation and qualification. If a necessary architectural choice is not covered, ask rather than invent it.
````

## The Architect's rulings on Charter issue 434, as relayed

Given by the Architect in answer to the dispatcher's questions on
22 December 2026, and relayed by the dispatcher as follows. The
questions themselves were not relayed. Their numbers, Q1 to Q3, are the
dispatcher's own and are not Crossroads' Q1 to Q11. The dispatcher's account is that
they concern the Mission that the Charter lifecycle provision session runs
under Charter issue 434.

```text
Q1 "Build them, guards but no actions";
Q3 "Same RC as S1+S2 if ready";
Go;
Q2: "I would add the token. Now, if this is pending a design decision, give me the description of it so I may move to write the design and include it in Wayfinder so it can be used for the implementation."
```

The dispatcher's account of what they refer to:

- Q1: build Charter ADR-0050's step transitions (decisions 8 to 11), with
  guards and without actions.
- Q3: the work joins the Charter release candidate that carries S1 and
  S2 only if it is ready.
- Q2: a terminal outcome token. The design is the Architect's to write in
  Wayfinder, and no draft of it exists yet. This record does not describe
  outcome semantics. The question is the one that Charter
  [ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/203b78a47f273fd8202450c03e621db70af07ee4/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md)
  decision 12 and its question 3 leave open.

## The original, found later the same day

*Added 22 December 2026.* The dispatcher later staged the Operator's
original file on the branch `claude/adoring-davinci-90czab` of this
repository, at commit
[`4319eba`](https://github.com/open-kitty/wayfinder/blob/4319eba5d590cf890646f4fa3d39df3e03101176/handover/2026-12-22/crossroads-curation-and-architectural-handover-2026-12-22.md),
as `handover/2026-12-22/crossroads-curation-and-architectural-handover-2026-12-22.md`
(SHA-256 `67bba8b58eed6b7f190c4fd4e9b5940b0062fc6f3709073205dad243cd018a49`).
The staging branch is not `main` and may not be kept. Compared with the
text above, the original differs in blank lines and line-end spaces, and
in section 5. There the original has the diagram that the relay reduced
to a line. The relayed line also labels the edge from the reference to
Charter's lifecycle provision "information, not a gate"; the original
diagram has no such label, and the words come from the prose that
follows it. The diagram, as the original gives it:

```mermaid
flowchart TD
  A[Curate Crossroads into Wayfinder] --> B[Current architectural reference and evidence links]
  C[Charter lifecycle provision] --> D[Actual qualified supplying contract]
  E[Open Packs representative definitions] --> D
  B --> C
  B --> F[Core receiving-path investigation]
  D --> F
  F --> G[Coherent execution remediation proposal]
  G --> H[Qualify real representative journeys]
  I[Current governed 4.0 qualification] --> J[Progressive dogfooding when demonstrated]
```

The text above is left as it was recorded.

## What this record does not do

- It does not make any research recommendation of Operation Crossroads a
  decision. The handover says so itself: "Research recommendations are
  not automatically architectural decisions."
- It adds no release prerequisite. "No new release prerequisite is
  inferred."
- It authorises no product implementation. The Charter and Core
  undertakings it names keep their own authorisation and qualification.
