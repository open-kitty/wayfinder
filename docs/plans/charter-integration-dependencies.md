---
title: Dependencies for Charter stability and initial integration
description: A concise account of what bears on a stable, independently usable Charter and on a first integration, by kind of evidence, with what obstructs and what is deferred.
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Plan
kind: Planning
tags: [charter, integration, dependencies, strategic-direction]
sidebar:
  order: 2
related:
  - plans/strategic-direction
  - plans/roadmap
  - plans/composition-experiment
  - plans/discussion-agenda
  - context/architect-direction-2026-12-01-ecosystem-composition
  - context/architect-direction-2026-12-01-core-adapts
  - context/architect-direction-2026-12-01-coherence
  - ref: context/architect-interview-2026-12-01
    note: Answers 3 to 6 are cited below as "interview, answer n".
  - ref: context/architect-direction-2026-12-12-sense-making-and-charter-boundary
    note: The direction of 2026-12-12 on Charter's deterministic boundary and independent deployment.
  - plans/open-decisions
  - context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
---

# Dependencies for Charter stability and initial integration

*Plan.*

This page gathers what is known that bears on two objectives of the
[strategic direction](./strategic-direction.md): a stable Charter that can be
used on its own, and a first integration. It says what obstructs each, what
does not, and where the Architect's involvement is needed. Each component
plans its own work in its own repository. Statements about existing software
are observations with stated limits; an observation does not determine the
intended model.

It was written on 2026-12-01 and revised on 2026-12-12 for the
[direction of that day](../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md): Charter remains a purely deterministic
service, its independent deployment is endorsed, and the deployer decides
its lifecycle. Rows of 2026-12-01 keep their labels; what the assessment
of 12 December adds is labelled as such.

It was reconciled on 2026-12-14 with the rulings and the
[closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md)
of that day. Earlier rows are kept as written.
[Section 6](#6-reconciled-with-the-roadmap-of-14-december) holds what
the first increment now depends on.

## How to read the labels

| Label | Means |
|---|---|
| **First Light** | Run on the Charter service by the First Light assessment of 2026-12-01: one assessment in one agent session, against a service built from Charter's main branch without Core. It is being recorded in the Charter repository. |
| **Reported** | Told to this session by the dispatcher (the coordinator of the Charter work), and not verified here. |
| **Research** | Read by [Operation Rosetta](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/README.md) in documents, contracts or source, or observed in Core's own Python charter. That research did not run the Charter service. |
| **Decision** | An accepted decision record of the named repository. A dagger (†) means "accepted, superseded in part". |
| **Assessment** | Reported by the productivity stack's Charter triage and design preparation of 2026-12-12, at Charter `914d0e6` and its release candidate `v0.1.0-rc.3`, and kept in the [consolidated research transfer](https://github.com/open-kitty/wayfinder/blob/main/docs/research/productivity-stack-2026-12/consolidated-research-transfer.md). Not re-verified here; its sessions were not independent of one another. |
| **Check** | Read by the [direction check of 14 December 2026](https://github.com/open-kitty/wayfinder/blob/main/docs/research/direction-check-2026-12-14.md) at Core `4b9b2852379b` and Charter `b03865580a35`. It read source, mostly through two sub-readers, and ran nothing. |
| **Triage** | From two triage debriefs of 14 December 2026, relayed and not held in this repository. Core issues were not readable by the Charter triager, long issue bodies were skimmed, and most verdicts came from sub-readers. |
| **Ruled** | The Architect's [rulings of 14 December 2026](../context/architect-rulings-2026-12-14-roadmap-and-integration.md) on six recommendations, R-1 to R-6, with the qualifier used there. |
| **Dispatch** | Detail from the dispatch of 14 December 2026 by the Architect's delegate that the rulings accept but do not restate, as summarised to this session. |
| **Direction** | The Architect's direction of 2026-12-01, including the [interview](../context/architect-interview-2026-12-01.md) answers, and the [direction of 12 December 2026](../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md). |

Some terms. **Core** is the existing spec-kitty implementation, which today
carries several responsibilities at once. A **pack** is a published set of
guidance content; **Open Packs** is the repository that holds the published
packs. An **Active Charter** is the governance in force for one project or
engagement. The **offering** is everything the registered packs make
available to choose from. A **pin** is a recorded, fixed revision of
something a component depends on. The
[Charter overview](../architecture/domain/charter-domain.md) says what Charter is for.

## 1. A stable, independently usable Charter

"Usable on its own" is judged by scenario: "Any client, agent or human.
Usability is determined by the scenario or "can this be used to achieve my
goal/describe how to do it?"" (interview, answer 3). The five parts of the
route of 1 December, and who owned each, are in an
[earlier revision of the roadmap](https://github.com/open-kitty/wayfinder/blob/173498b/docs/plans/roadmap.md).
What bore on them:

| Subject | What is known | Label |
|---|---|---|
| Pack content and the service | Current Open Packs content does not load: 24 agent profiles use short directive codes the service refuses, and one such file makes the whole offering unreadable. A rewrite of the codes worked in a scratch copy. The rewrite merged on 2026-12-01 (Open Packs pull request 361, main at `1c8959f246`); loading the merged content has not been re-run here. | First Light; merge verified on GitHub |
| Pack content and Core | Core is said to read an older, pinned Open Packs revision that still uses the short codes. Whether Core reads the rewritten codes end to end is not established. | Reported |
| A reproducible distribution | No released build of the service's main branch exists; the assessment built it from source. A provisional baseline is named in the [experiment plan](./composition-experiment.md#the-distributions). | First Light; Reported (the baseline) |
| | Release candidate rc.3 is published as a jar and as native builds for Linux, macOS and Windows. Charter and Open Packs pin each other at untagged commits behind both heads; no released pair is agreed. *Since:* service rc.4, rc.5 and rc.6 were tagged on 16, 17 and 19 December 2026, and rc.6 ships as a jar only: Charter retired its native builds (Charter's ADR-0090, evidence: spec-kitty-charter `docs/adr/0090-the-service-is-distributed-as-a-jar-native-image-retired.md` at `956ec71`), as [ADR-0010](../adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md) permits | Assessment; Decision (ADR-0010; Charter's ADR-0090) |
| Standalone operation | The service builds, starts and serves without Core. Its defaults assume Core's launcher: a random port, a token from an environment variable only, registration and pack sources switched off. | First Light |
| | rc.3 runs on its own on a loopback address with a bearer token. No start script exists yet; a standalone launch needs about eleven flags. | Assessment |
| | Independent deployment is endorsed and the deployer decides the lifecycle; a start managed by Core may stay a supported arrangement but is not a prerequisite. Charter's ADR-0011 (one service per worktree, started by Core) appears overtaken by this (Candidate reading, not directed); it is already superseded in part by ADR-0034 (local and hosted deployment options); whether to amend it is Charter's (evidence: spec-kitty-charter `docs/adr/0011-seam-runtime-fail-closed-daemon-and-freshness.md` and spec-kitty-charter `docs/adr/0034-local-and-hosted-deployment-options.md` at `914d0e6`). | Direction (12 December); Assessment (the ADR reading) |
| Delivery | No service code has changed since 2026-11-28. Charter's milestones M1 (a start script) and M2 have not started; its gates O1 and O4 have no ruling, and the fallback date for O2 (rc.4, 2026-12-08) has passed. | Assessment |
| Guidance people and agents can consume | Guidance for a task is served over HTTP, each item naming its pack, level and reason. An agent has to manage the token, links, concurrency headers, and a second call for each item's text. No read tool or adapter exists. | First Light |
| Correctness for initial use | Eleven checks: seven demonstrated, three with friction, one gap (updates, below). | First Light, partly established |

The first row was the one the others waited on in practice: while the
published content did not load, no scenario with real content could run. With
the rewrite merged, the next check is that the merged content loads.

### Live governance

A pack update takes effect at once for every existing Active Charter. First
Light reported no way to stay on the earlier version, and the Architect's
ruling on First Light first recorded this as a limitation. The Architect has
since chosen "Intended: governance is live" from the options put
(interview, answer 5). Work in flight sees the change. A fingerprint of the
governing set changes on an update, which lets a consumer notice; that is an
experimental mitigation, not a guarantee. *Since 21 December 2026*, read
with Keystone ruling Q4 (**Decided**): publishing a revision does not adopt
it, and the consumer's update preference decides
([Charter domain](../architecture/domain/charter-domain.md#evolution-and-applicability)).

Being able to say what applied to earlier work is a second capability
beside live governance, not an alternative to it
([direction](../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
section 3). The governance that applies now, the governance that applied
then, the evidence of what was done, and the Mission's own definition are
four distinct things; the
[Charter page](../architecture/domain/charter-domain.md#live-governance-and-historical-provenance)
has the Architect's diagram. A fingerprint alone is not enough unless what it
refers to stays retrievable. No mechanism is chosen.

Charter's ADR-0033 (d6 and d7) decided project-level version pins and
opt-in upgrades (evidence: Charter ADR-0033 at `acb4b140b`, via the [activation authority records](https://github.com/open-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md)),
and the Charter team was asked to examine the difference. Charter's
ADR-0085, accepted on 5 December 2026, now agrees with the direction:
governance is live, a pack update applies at once, unless the active
charter pins a version as the operator's choice; it supersedes ADR-0033 d7
(evidence: spec-kitty-charter `docs/adr/0085-governance-is-live-a-pack-update-applies-at-once-unless-the-active-charter-pins-a-version.md` at `914d0e6`, Accepted, 5 December 2026). The service as built does not yet honour a pin. A pin to a
version the service no longer holds is dropped on the next write and
reported only as `droppedPins` or `pinNotHeld`; the notice that a Charter
is outdated is not built; and a cited fingerprint cannot be resolved back
to the guidance it covered, which ADR-0085 itself calls "a gap against the
stated goal" (Assessment; [transfer](https://github.com/open-kitty/wayfinder/blob/main/docs/research/productivity-stack-2026-12/consolidated-research-transfer.md), section D).

The same subject appears in two other places. First Light lists "update
semantics" as a Charter product decision (section 3), and
[D-07](./open-decisions.md#recipes-and-binding-governance-in-charter) asked whether a
running Mission keeps the definition it started with. *Since 21 December
2026* it does, unless an authorised decision moves it
([work in flight](./open-decisions.md#whether-work-in-flight-keeps-its-definition)).
They relate as
follows: answer 5 gives the direction for governance; how the Charter
service realises it is Charter's product decision; D-07 keeps what the answer
leaves open.

### A known limitation

Malformed content in one pack can block reads that do not involve it. The
Architect's ruling on First Light records this as a limitation. Whether to
keep it is one of First Light's product decisions (section 3).

## 2. A first integration

The direction sets five
[conditions](./strategic-direction.md#conditions-for-the-first-automated-integration).
What is known that bears on each:

| Condition (short) | What is known | Label |
|---|---|---|
| Charter keeps authority over guidance and governance resolution | The service resolves guidance for an Active Charter and explains each item's source. | First Light |
| | Charter remains a purely deterministic service: it may resolve, traverse, evaluate explicit applicability conditions and supply structured information for assessment; it does not interpret environmental forces, judge suitability or exercise judgement. Those stay with the actors. | Direction (12 December) |
| | The resolution core is already deterministic: a function of the packs, the activation document and the question. It has no library or command-line entry point, and its input is the stored document after the cascade, not what the adopter selected. | Assessment |
| | Core resolves guidance today with its own Python charter and does not call the service. Two pack formats exist, and most files valid for one reader are not valid for the other (note 1). | Research (R5, R6) |
| The coordinating capability consumes Charter without reproducing it | Several rules exist in more than one place: kind and relation vocabularies, activation rules, and the work-package lifecycle. | Research (R3, R5) |
| | The service offers role-based profile selection and a contextual read. The research reports that Core uses its own selection instead. | Research (R3, R8, R9) |
| Integration reduces competing semantic authorities | The service is authoritative for the selected governance; the local copy serves to find discrepancies and to recover (note 2). | Direction (interview, answer 4) |
| | The accepted Charter and Core records agree about today and contradicted in words about the state after routing (note 2). Charter's ADR-0084 of 5 December 2026 now makes the service's stored activation document the authoritative Active Charter, superseding ADR-0033 d1 to d3 (evidence: spec-kitty-charter `docs/adr/0084-the-charter-service-holds-the-authoritative-active-charter.md` at `914d0e6`, Accepted). | Decision (Core ADR 2026-10-16-1; Charter ADR-0033, ADR-0034); Evidence (Charter ADR-0084) |
| | Core does not call the service; its own activation ledger is the only owner of activation in practice. ADR-0084's authority is intended, not operational. | Assessment |
| Provenance, failure behaviour and guarantees are understood | Each served item names its pack, level and reason. | First Light |
| | The contract offers a revision of the Active Charter and a fingerprint of the governing set. No Mission record in Core carries a charter identity today. | Research (R4) |
| | A refusal or transport failure at the boundary is passed on with no fallback. | Decision (Charter ADR-0011†) |
| | One unreadable pack file makes the whole offering unreadable. | First Light; Decision (Charter ADR-0073) |
| | Nothing the research read states what work in flight is meant to see when governance changes. | Research (R4), uncertain |
| | Work in flight sees a change of governance. | Direction (interview, answer 5) |
| | The force of an item does not reach the answer: `enforcement` appears only in a directive's body, and `required` and `locked` say whether an item is in force or may be relaxed, not whether it binds or advises. A `suggests` relation cascades into a binding selection; an unmet `requires` is silent. | Assessment |
| No speculative integration infrastructure | A manual experiment comes first, to find out what has to cross the boundary. | Direction |

Note 1. The comparison of pack formats uses the research's own classifier,
which approximates the service's file kinds. The lifecycle rules were found
in Core's code, in a pack file and in the events library. On profile
selection the research gave two descriptions of Core's behaviour and did not
reconcile them.

Note 2. On who holds the Active Charter, the accepted records agree about
today: Core's files are the authority until activation is routed to the
service. For the state after routing they contradicted in words on which
copy is the authoritative record, and on deployment topology. The passages
are in
[the activation authority records](https://github.com/open-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md).
The Architect's direction of 2026-12-01 is quoted in section 3. On the
record, Charter's ADR-0084 has since followed that direction (Assessment). On deployment
topology, the direction of 12 December endorses independent deployment.
Core's records are not re-read here.

### When Core and an intended contract differ

Core adapts to the intended Charter and Events contracts. The decision, the
steps for examining a difference and the wider principle are in
[ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md)
and are not repeated here.

Three cautions for reading the table above:

- The research compared Core with contracts as published, which are not
  always the intended ones. A row there is an observation to examine, not a
  verdict on either side.
- Core's current main branch "may be examined for integration assessment and
  research, without granting its implementation normative authority over the
  intended contracts".
- ADR-0004 does not resolve the records on activation authority. The
  Architect's answer 4 gives the direction at ecosystem level; the component
  records are unchanged by it.

## 3. What obstructs, and what does not

The direction asks to "identify architectural questions that genuinely
obstruct these objectives" and to "defer questions that do not materially
affect the immediate operating envelope". The Architect has said what that
envelope is: "Standalone Charter and manual composition constitute the
immediate focus. This is a statement of strategic priority, not an exhaustive
product capability boundary."

### Charter's independent use

No architectural question was found to obstruct it. One question bears on
it and now has direction: for a client that uses Charter on
its own, which copy of the selected governance is the record. The activation
records show that the two readings of the component records differ for such
a client
([section 4 (a)](https://github.com/open-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md#4-consequences)).

The Architect answered it as direction on 2026-12-01: "In a multi-user
environment, the service wins by default. Though, in general: the service is
autorative, the local copy serves to identify discrepancies, or recover from
failed persistance/changes. The operator decides what happens." (interview,
answer 4).

A later direction the same day sharpened it: "The Charter service is
authoritative", and a local copy "does not constitute a competing source of
authority" ([direction](../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
section 2). What the operator decides is how to respond to a discrepancy, not
which copy is authoritative. The four things the Architect keeps apart are on
the [Charter page](../architecture/domain/charter-domain.md#authority-and-local-copies).

Charter's own record ADR-0033 called the local file "the source of truth"
(evidence: Charter ADR-0033 at `acb4b140b`, via the [activation authority records](https://github.com/open-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md)). The
Architect asked the Charter team to examine this and the other affected
records, and to propose explicit supersession where necessary
([direction](../context/architect-direction-2026-12-01-wayfinder-and-charter.md), section 4).
Charter did: ADR-0084 and ADR-0085, accepted on 5 December 2026, supersede
ADR-0033 d1 to d3 and d7 respectively (evidence: spec-kitty-charter `docs/adr/0084-the-charter-service-holds-the-authoritative-active-charter.md` and spec-kitty-charter `docs/adr/0085-governance-is-live-a-pack-update-applies-at-once-unless-the-active-charter-pins-a-version.md` at `914d0e6`). Charter's own glossary, two of its journeys
and one open question still carry the earlier wording; correcting
demonstrably outdated Charter documentation is part of the bounded
continuation the Architect authorised on 12 December.

Since 12 December 2026, Charter's independent use is also a matter of
deployment: it is endorsed, and the deployer decides the service lifecycle
([direction](../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md), part 3).

Two responsibilities are left unallocated on purpose
([D-13](./open-decisions.md#settled-earlier)): who
maintains local copies, and who detects and communicates discrepancies. Not
every client need keep a copy. Standalone use and the experiment are to
inform the allocation.

The other open items are engineering and product matters in the Charter and
Open Packs repositories. First Light names four decisions it proposes to take
after a period of use; they are Charter's, and two of them would amend an
accepted Charter record. The Architect's direction: "First Light should
continue investigating its outstanding product decisions and propose changes
where appropriate. Accepted architectural records must not be silently
amended."

| First Light decision | Touches |
|---|---|
| One service per person, where the design has one per worktree | Charter ADR-0011†. Appears overtaken by the endorsement of independent deployment on 12 December 2026 (Candidate reading, not directed); already superseded in part by ADR-0034; whether to amend it is Charter's |
| Failure isolation: keep whole-offering failure, or refuse only what depends on the bad pack | Charter ADR-0011† and ADR-0073 |
| Update semantics: live updates, or a way to stay on a version | [Live governance](#live-governance); the direction is answer 5, and Charter's ADR-0085 decides live by default with a pin as the operator's choice |
| A lighter change process for small fixes found in use | Charter's own governance |

### The manual experiment

Nothing obstructs it. Everything below is something the
[experiment](./composition-experiment.md) can observe.

### Questions an automated integration will answer, knowingly or not

These bear on the direction's conditions. None is a precondition.

| Question | State | Where |
|---|---|---|
| What is the first increment? | **Decided** at closeout on 14 December: establishing project governance in Charter, consulting it and delivering the guidance to operational consumers ([section 6](#6-reconciled-with-the-roadmap-of-14-december)). It supersedes the offering-read-first increment (R-3). The first dedicated non-software consumer stays open. | [Closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#3-q3--supersession-of-r-3); [D-14](./open-decisions.md#charter-matters-left-open-on-12-december-2026), the earlier register's |
| What is the semantic collaboration contract with Charter, and where does force come from? | Open for further design (D-A, D-C). | [Worklist](./open-decisions.md#charter-matters-left-open-on-12-december-2026) |
| Does the tool that consumes a workflow artefact own or publish it? | Not to be assumed (direction of 12 December). Ownership and portability are open (D-M). | [Worklist](./open-decisions.md#charter-matters-left-open-on-12-december-2026) |
| How is authority over the Active Charter divided? | Direction given (answer 4); two points open. | [D-13](./open-decisions.md#settled-earlier); [the records](https://github.com/open-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md) |
| What does work in flight see when governance changes? | Direction given (answer 5): it sees the change. Reproducing past work is open. | [Live governance](#live-governance); [agenda](./discussion-agenda.md) C5 |
| Does a record of work cite the governance that applied? | Open. | Agenda C5 |
| Where does Charter's serving stop and Harness Adaptation start? | Not drawn yet: "Let the experiment show" (answer 6). | [Experiment](./composition-experiment.md#what-to-record) |

On authority over the Active Charter the Architect distinguishes five
aspects: selecting or changing governance; validating, composing and
resolving it; the authoritative record; persistence and deployment; and
consumption. Answer 4 speaks to the third.

### Deferred

These do not affect first practical use. They stay on the
[discussion agenda](./discussion-agenda.md): what a Mission's lifecycle is
(C1); which checks a work definition may name (C2); obligations and assurance
(C3); composing governance from several sources (C4); participation and
authority (C6); which vocabulary context governs (C7); values, creeds and
tensions (C8).

## 4. Reusing existing packs

The direction asks to "reuse the existing foundation and architecture packs
where appropriate", with Wayfinder-specific guidance complementing them.

| Pack | Already provides (Open Packs, as inspected 2026-11-30) |
|---|---|
| `foundation` | General directives, among them architectural integrity, decision documentation, conceptual alignment, context-aware design and living documentation; procedures, tactics and the fallback agent profile |
| `architecture` | Paradigms for domain-driven design, deep modules and incremental C4 modelling; architecture and analysis tactics; two architect profiles. It builds on `foundation` and two other packs. |

What is specific to Wayfinder and in neither pack is small: who approves and
how ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)),
what Wayfinder describes
([ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md)), the kinds of
statement and the distinctions in the [design handbook](../handbook/README.md),
and Wayfinder's glossary. Whether that becomes a pack that builds on those
two, and when, is open.

## 5. Where the Architect's involvement is needed

Each subject is listed once. None is a precondition for the work above.

| Subject | Belongs to | State |
|---|---|---|
| The undertaking for the manual experiment | [Composition experiment](./composition-experiment.md) | Commissioned by the Architect on 2026-12-01: an article, "When Local Success Produces Systemic Failure" |
| The four First Light decisions in section 3 | Charter | First Light proposes deciding after use; per-person operation appears overtaken by the endorsement of independent deployment (Candidate reading, not directed), and update semantics decided in Charter's ADR-0085 |
| Charter issue 685 (stricter reference checks) | Charter | The dispatcher lists it as awaiting the Architect; First Light lists it as safe to defer ("let usage decide") |
| Which consumer integrates first | Wayfinder, with the experiment's evidence | Open by direction ([D-14](./open-decisions.md#charter-matters-left-open-on-12-december-2026), the earlier register's); since 12 December split into the initial integration responsibility and the first non-software consumer ([worklist](./open-decisions.md#charter-matters-left-open-on-12-december-2026)); since 14 December ruled for the initial integration: the Core command line ([roadmap](./roadmap.md#the-six-rulings)) |
| What the rulings of 14 December leave open | The Architect | Exact baseline selection and publication; the specific ownership decisions of R-5; the outstanding domain proposals ([roadmap](./roadmap.md#5-undecided)) |
| D-A, D-C and D-M, left open on 12 December | Wayfinder | Open for further design ([worklist](./open-decisions.md#charter-matters-left-open-on-12-december-2026)) |
| Charter's delivery gates O1, O2 and O4 | Charter | Unruled; the O2 fallback date has passed (Assessment). Overtaken in part: "No particular release number is inherently required" (Ruled, R-4) |
| Authority over the Active Charter | Wayfinder for the direction; the Charter and Core records for their own wording | Direction given (answer 4); two points open ([D-13](./open-decisions.md#settled-earlier)); the component records differ in wording and are not reconciled here |
| Reproducing past work under live governance | Wayfinder | Open ([D-07](./open-decisions.md#recipes-and-binding-governance-in-charter)) |
| ADR-0004 | Wayfinder | Accepted by the Architect on 2026-12-01 |

## 6. Reconciled with the roadmap of 14 December

**Decided** ([closeout decisions of 14 December 2026](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md)).
The first increment is "establishing project governance in Charter,
consulting it from Charter and delivering the resulting guidance to
actual operational consumers". This section says what it depends on, and
keeps a prerequisite apart from an improvement. "Freeze obligations, not
opportunities": an item is a prerequisite only for the step named, and
only if that step's obligations cannot hold without it. The
[roadmap](./roadmap.md) holds the progression.

### What the first increment depends on

| Step | Depends on | Label |
|---|---|---|
| The undertaking | Preparation is commissioned under Charter epic 768. Adopting Charter as an operational product dependency is "an explicit subsequent Architect decision"; contributions that would add that dependency to Legacy respect it | Decided (closeout, Q1); Ruled (R-2) |
| | One product line: ordinary topic branches and draft pull requests, no long-lived successor branch | Decided (Q2) |
| A named baseline | Local, identified artefacts suffice for development. A published, reproducible offering baseline is needed for product qualification, under the Architect's release authority | Decided (Q7); Ruled (R-4, in direction) |
| | "Resolve consequential changes before making the relevant compatibility commitment": Charter issues 127, 130, 133 and 724; the commitment that Charter's ADR-0022 defers (issue 128) | Ruled (R-4); Triage |
| Making material available | Authorised registration of immutable released offerings, without reclassifying them as organisation-owned. To be raised against Charter's ADR-0065, decision 3. No second provisioning path | Decided (Q5) |
| | Only the foundational pack is registered by default; registering it establishes nothing. "The standard Charter installation journey should acquire and register the foundation pack by default" ([answers of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), B5), and "the installer or provisioning mechanism may ship alongside Charter" (the disposition, section 2); registering does not activate either ([disposition of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md)) | Decided (Q8; 19 December) |
| Establishing a project's governance | A coherent, prepared arrangement that an authorised adopter deliberately adopts. What a starter arrangement contains is an open design question and does not hold up adapter, registration or consumer work | Decided (Q8) |
| | Who owns project-specific material and who provisions it: "Specific ownership decisions remain open for the domain-model discussion" (Charter issue 452) | Ruled (R-5, in principle) |
| Consulting it | The force of each item reaching the answer; enforcement is served on every effective read | Check |
| | Declared circumstances are used as supplied: resolution does not verify its inputs | Decided (closeout, section 12) |
| | Where force comes from (D-C) | [Worklist](./open-decisions.md#statement-level-normative-force) |
| Delivering it to operational consumers | The complete context delivered or marked incomplete; progressive disclosure is legitimate, silent truncation is not (Core issue 7908) | Decided (section 13); Triage |
| | The actual delivery paths. The offering interface "does not mediate the principal operational governance delivery paths", and no facade is added "solely to manufacture a nominal integration seam" | Decided (Q3) |
| Existing projects, afterwards | A temporary transition is legitimate. Each project has one unambiguous authoritative governance provider; deliberate choices and project-local material are preserved, accidental defaults need not be | Decided (Q4) |

### Improvements, and not prerequisites

| Item | Why it is not a prerequisite | Label |
|---|---|---|
| The loopback guard and the per-activation "not found" of Charter issue 127 | Neither changes what a consumer's contract guarantees | Triage |
| A next release candidate | Needed for the commitment, not to begin. *Since:* service rc.4, rc.5 and rc.6 were tagged on 16, 17 and 19 December 2026, as the [roadmap](./roadmap.md#4-worth-doing-on-their-own) records | Triage; Ruled (R-4); done |
| Tag protection (Charter issue 196); the schema canon (issues 178, 761, 763, 417, 433) | Quality of the service, independent of a consumer | Triage |
| Values, creeds, principles and paradigms (Charter issues 16 and 725, and the Open Book package) | "Continue domain refinement alongside integration. Only decisions materially affecting the capability being integrated need precede that increment." V-A, V-C and I-A are separate decisions | Ruled (R-6, in direction); Dispatch |
| Fixing Core issue 7908 now | A defect in the mechanism an integration replaces; fixed for today's users on its merits | Triage |
| Core's release line | "Legacy release qualification and successor integration remain distinct undertakings". *Since 19 December 2026* this row is overtaken: "Successful Charter integration is a release gate for Core 4.0.0", which is the Core CLI release ([answers](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), A1 and A2). Charter integration is a prerequisite of that release, not an improvement beside it | Ruled (R-1); overtaken, Decided (A1, A2) |

### What this overtakes on this page

- **Section 1's table of five parts** is a state of 1 December. Charter
  has since gained a quickstart, a generated client, scoped tokens and
  applicable environments (Check). The table is kept as written.
- **"No speculative integration infrastructure: a manual experiment comes
  first"** (section 2). The experiment remains worthwhile and is not a
  gate; the first increment is decided (above).
- **"The force of an item does not reach the answer"** (section 2) was
  true at the pin of 12 December. Enforcement is now served on effective
  reads (Check). Where force *comes from* is still open.
- **That Core resolves guidance itself and does not call the service**
  (section 2) was true until 21 December 2026
  ([what changed](../architecture/candidate-realisations.md#what-carries-the-responsibilities-today)).

### What the evidence does not establish

- No behaviour. The check read source and ran nothing.
- The cost of the first increment. Nothing here measures it.
- The Core side of Charter's triage: those issues were not readable to it.
