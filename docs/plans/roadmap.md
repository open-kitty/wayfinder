---
title: Roadmap
description: "The order of work towards integrating Charter, reconciled twice on 14 December 2026: direction, current reality, obligations, open decisions and the first increment."
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Plan
kind: Planning
tags: [roadmap, strategic-direction, charter, integration]
sidebar:
  order: 1
related:
  - plans/strategic-direction
  - plans/charter-integration-dependencies
  - plans/composition-experiment
  - plans/architectural-elaboration
  - plans/discussion-agenda
  - plans/open-decisions
  - ref: context/inception-dossier
    note: Section 10 holds the earlier provisional sequence.
  - context/architect-direction-2026-12-01-ecosystem-composition
  - context/architect-direction-2026-12-01-coherence
  - context/architect-interview-2026-12-01
  - context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys
  - context/design-debrief-2026-12-12-capability-before-integration
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
  - context/architect-handover-2026-12-21-keystone-consolidated
  - context/architect-answers-2026-12-21-keystone-reconciliation
  - context/architect-disposition-2026-12-22-crossroads
  - context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence
  - architecture/system-context
---

# Roadmap

*Plan.*

The roadmap shows the order in which work builds on earlier work. It
carries no dates. Each component plans and tracks its own work; this page
names that work and says what Wayfinder contributes.

It was reconciled on 14 December 2026 with what was merged in Core and
Charter in the three days before, and with six recommendations from the
Architect's delegate, which the Architect ruled on the same day. Seven
things are kept apart below, because they have different standing: what
is established, what exists, what an integration must do, what is worth
doing anyway, what is undecided, what is obsolete, and what comes next.

> [!IMPORTANT]
> **The integration undertaking is commissioned.** **Decided**
> ([rulings of 14 December 2026](../context/architect-rulings-2026-12-14-roadmap-and-integration.md), R-2): "The 12 December
> instruction not to commission Core integration yet is superseded.
> Commission the integration undertaking now under Charter epic #768."
> The earlier instruction is in the
> [revised rulings of 12 December](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#9-governing-purpose)
> and is kept there as history. All six recommendations were accepted,
> three of them "in direction" or "in principle"; the
> [table below](#the-six-rulings) says which. With them: "The Legacy
> release undertaking remains independent. Events integration remains
> deferred." "No publication authority is implied."

> [!IMPORTANT]
> **Reconciled again the same evening.** A [closeout dispatch](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md)
> from [the Architect's delegate], which says it relays direction the
> Architect approved, settles four things this page had wrong or open.
> They are marked *Closeout* below.
>
> - **Preparing is not adopting.** Commissioning preparation, accepting
>   useful contributions, adopting Charter as an operational dependency
>   of the product, and publishing a qualified integrated product "are
>   separate decisions". The undertaking stays commissioned. Adoption
>   "remains an explicit subsequent Architect decision".
> - **One product line.** No long-lived successor integration branch;
>   work is offered through ordinary topic branches and draft pull
>   requests.
> - **The first increment is not offering reads.** That part of R-3 is
>   superseded. The first increment establishes a project's governance
>   in Charter, consults it there and delivers the guidance to the
>   consumers that use it.
> - **A fresh project may go first.** A temporary transition is
>   legitimate, and it has an end.

## How to read the standing of a statement

| Mark | Means |
|---|---|
| **Decided** | The Architect's direction or ruling, with its source record. For the rulings of 14 December, used only where the record rules without a qualifier, as R-2's supersession of the instruction of 12 December |
| **Accepted** | The Architect's [rulings of 14 December 2026](../context/architect-rulings-2026-12-14-roadmap-and-integration.md), with the qualifier used there: accepted, accepted in direction, or accepted in principle |
| *Dispatch* | Detail from the delegate's dispatch of 14 December, "From reconnaissance to realisation", that the rulings accept but do not restate. As summarised to the session that prepared this page; the dispatch is not in this repository |
| *Observed* | From the [direction check of 14 December](https://github.com/open-kitty/wayfinder/blob/main/docs/research/direction-check-2026-12-14.md) at Core `4b9b2852379b` and Charter `b03865580a35`. It read source and ran nothing; most of its reading was by two sub-readers |
| *Triage* | From two triage debriefs of 14 December (49 Core issues, 116 Charter issues), relayed to this session and not held in this repository. Their stated limits: Core issues were not readable by the Charter triager; long issue bodies were skimmed; most per-issue verdicts came from sub-readers |
| *Closeout* | From the [closeout dispatch](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md) of 14 December, by its section number. It is the delegate's record of direction it says the Architect approved, kept as a source record, which also records the Architect's confirmation. Where it supersedes a ruling it is cited beside that ruling, not in place of it |
| *Parallax* | Evidence from [Operation Parallax](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-parallax-2026-12/synthesis.md) of 14 December, at its pins and with its limits |
| **Candidate** | A reading by the session that prepared this page |

## 1. Established direction

Each is **Decided**, by the record named.

- **Core adapts to the intended Charter contract**; for Events only once
  that contract is sufficiently described
  ([ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md),
  [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)).
  *Since 21 December 2026* (**Decided**, Keystone D1,
  [consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md)): Charter owns and publishes the
  authoritative technical contract of each release; Core and other
  consumers adopt the supported published contract, through instruments
  such as generated clients; where it fails to represent the intended
  semantics, Charter is corrected, not Core's duplicated representations.
  A release contract binds interaction with that release and is not an
  immutable commitment; "A qualified released Charter RC may satisfy the
  present Core release journey"
  ([contracts and the direction of adaptation](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation)).
- **Charter is a deterministic service, deployed independently**; the
  deployer decides how it runs
  ([direction of 12 December](../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md)).
  "Charter itself does not require an LLM. Its consumers are not subject
  to that restriction"
  ([clarification](../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#1-immediate-correction-of-interpretation)).
- **Independent utility and optional composition are success criteria**
  ([revised rulings, section 9](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#9-governing-purpose)).
- **Capability before integration**, while Charter is unwired; no
  compatibility between candidates is owed yet
  ([debrief of 12 December](../context/design-debrief-2026-12-12-capability-before-integration.md),
  direction as relayed). *Since 21 December 2026*, **superseded**
  (**Decided**, [the Architect's answer 7](../context/architect-answers-2026-12-21-keystone-reconciliation.md#7-the-40-line-keeps-its-own-track-and-capability-before-integration-are-superseded)):
  by the one evolving product line
  ([ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md#4-one-evolving-product-line-d-10),
  section 4) and by Charter integration gating Core 4.0.0 (A2, below).
  Kept as the direction of its day
  ([worklist](./open-decisions.md#whether-the-40-line-still-keeps-its-own-track)).
- **The proxy and shadow approach is retired as the target.** "This does
  not prohibit justified temporary transition mechanisms"
  ([revised rulings, E7-D4](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#6-integration-preparation)).
  *Since 21 December 2026*, Keystone ruling Q5 and Keystone D7
  (**Decided**, [consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md)): "Prefer not to allow
  workarounds and failover mechanics", and no shadow resolver or fallback
  governance engine. An operation that needs unavailable authoritative
  input is refused and the unavailability reported; unrelated operations
  stay usable. A narrow, temporary adaptation "may be justified by
  demonstrated necessity and utility", if it preserves the provider's
  authority, identifies the actual defect and is retired when a corrected
  release is adopted; it is never a second implementation of
  applicability, standing, combination or validation. Q5 bounds E7-D4:
  "Any temporary transition mechanism around Charter is held to Q5's
  conditions" (**Decided**, [the Architect's answer 6 of 21 December 2026](../context/architect-answers-2026-12-21-keystone-reconciliation.md#6-keystone-ruling-q5-bounds-e7-d4));
  E7-D4's text is kept as the ruling of its day.
- **Five conditions on a first automated integration:** Charter keeps
  authority over resolution; the coordinating capability does not
  reproduce it; fewer competing authorities, not more; provenance and
  failure behaviour understood; no speculative infrastructure
  ([strategic direction](./strategic-direction.md#conditions-for-the-first-automated-integration)).
- ~~**The Legacy release line is a separate undertaking.** No additional
  service integration is introduced into it
  ([strategic direction](./strategic-direction.md#the-legacy-release)).~~
  **Superseded.** There is one evolving product line, with RC9 as its
  baseline ([ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md#4-one-evolving-product-line-d-10), section 4, accepted on 16 December 2026),
  and "Successful Charter integration is a release gate for Core 4.0.0"
  (**Decided**, [answers of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), A2).
- **The Charter integration undertaking is commissioned**, under Charter
  epic 768, superseding the instruction of 12 December
  ([rulings of 14 December](../context/architect-rulings-2026-12-14-roadmap-and-integration.md), R-2). "This does not waive the
  compatibility obligation. The authoritative responsibility transfer
  must rely on a suitable established contract and qualified baseline."
  "No publication authority is implied."
- **Events integration remains deferred** (same rulings, the follow-up
  on R-2). *Since 25 December 2026* it is direction for Core's rebuild and
  gates no release
  ([section 9](#9-objectives-still-outstanding-25-december-2026)).
- **The Legacy release and the successor integration are distinct
  undertakings.** Core's re-scoped release gate is ratified; "Qualified
  discretionary contributions may continue without becoming mandatory
  release prerequisites" (same rulings, R-1). *Since 19 December 2026*
  (**Decided**, [answers](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), A1
  to A3): 4.0.0 is the Core CLI release, and "Successful Charter
  integration is a release gate for Core 4.0.0"; Events service
  integration does not gate it ([section 2](#2-where-things-stand)).
  *Since 21 December 2026*, the heading of this entry is **superseded**
  (**Decided**, [the Architect's ruling at landing](../context/architect-answers-2026-12-21-keystone-reconciliation.md#9-the-r-1-heading-of-14-december-is-superseded),
  which extends [answer 7](../context/architect-answers-2026-12-21-keystone-reconciliation.md#7-the-40-line-keeps-its-own-track-and-capability-before-integration-are-superseded)):
  there is one product line (ADR-0007, section 4), and Charter
  integration gates Core 4.0.0 (A2); the handover of 21 December speaks
  of "the already established 4.0.0 governed Charter integration
  qualification" ([consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md), section 1).
  The entry is kept as the ruling of its day, as is the strategic
  direction's own-track sentence
  ([worklist](./open-decisions.md#whether-the-40-line-still-keeps-its-own-track)).
- **Charter's requirement kinds are a target for 4.0.0, not a release
  condition** (**Decided**, [the Architect's answer 3 of 21 December 2026](../context/architect-answers-2026-12-21-keystone-reconciliation.md#3-charter-826-is-a-target-not-a-release-condition)).
  Charter issue 826 (closed by 831; Charter ADR-0092 on `main`, not yet
  released) is planning intent that Charter's contract carries it for
  4.0.0. It is not added to ADR-0007's release conditions, and pack
  authoring and Core adoption are separate matters.
- **Project-authored governance goes through Charter's ordinary
  journeys** (**Decided**, Keystone D9, [consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md)).
  Manual registration and activation of conforming, independently
  authored material is enough for the present release direction. No
  synthesiser, interview, special project-pack representation,
  compatibility translation or automated legacy-governance migration is a
  4.0.0 prerequisite.
- **The initial consumer is the Core command line** (same rulings,
  R-3). This answers [D-14](./open-decisions.md#charter-matters-left-open-on-12-december-2026), the earlier register's,
  for the initial integration; the first dedicated non-software consumer
  stays open. R-3 went on, "beginning with a coherent authoritative
  offering-read capability"; that beginning is superseded (*Closeout*,
  §3; [section 7](#7-the-next-increment-and-the-progression-after-it)).
- **Adoption is its own decision** (*Closeout*, §1). "First Contact
  remains commissioned. Preparation and contribution do not constitute
  product adoption." The Legacy release's progress towards a
  sufficiently stable release stays independent of it.
- **One product line** (*Closeout*, §2). "Distinguish making
  contributions available for review from accepting, merging, adopting
  or releasing them."

## 2. Where things stand

*Observed*, by the direction check, unless marked.

*Since 21 December 2026* the first three rows are history for Core: its
`main` asks Charter through the generated client and holds no charter package
of its own
([what changed](../architecture/candidate-realisations.md#what-carries-the-responsibilities-today)).

| | Core | Charter |
|---|---|---|
| Calls to the Charter service | None | — |
| Governance resolution | Its own Python charter, 77,521 lines; 574 import lines from it in 132 files | The service, with a contract that changed 22 times in the window, 11 of them breaking |
| Where governance reaches a consumer | Not through the module once named as the seam. `charter.offering.api` has no importer in the command line; agents get their governance through the activation package and direct scans of the pack tree (*Parallax*; *Closeout*, §3 and §14). The charter package still imports nothing above it | A generated Python client, checked against the built service |
| How guidance reaches a harness | A provider model writes native commands and skills for 17 harnesses, instruction or rules files for 13 of them, native agent definitions for five and plugin bundles for four, and is actively maintained. What it writes mostly directs the agent back to the command line: six of fourteen consumer commands are shims, and the instruction block says to run `spec-kitty dispatch` and not to answer directly (*Observed* on 16 December, [Native Kitty](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-native-kitty-2026-12/README.md), a static reading) | It serves prompts and fragments and renders nothing. It has a skills read interface with nothing built in to serve (*Observed*, same source) |
| Release | *Until 19 December:* a re-scoped gate (Core pull request 8039), nothing that needs Charter or Events integration gates 4.0.0, ratified on 14 December. *Since 19 December 2026* (**Decided**, [answers](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), A1 to A3): 4.0.0 is the Core CLI release; "Successful Charter integration is a release gate for Core 4.0.0"; Events service integration does not gate it | *Observed* on 14 December: no service release since rc.3. *Since:* service rc.4, rc.5 and rc.6 tagged on 16, 17 and 19 December 2026; rc.6 ships as a jar only (Charter retired native builds: Charter's ADR-0090, evidence: spec-kitty-charter `docs/adr/0090-the-service-is-distributed-as-a-jar-native-image-retired.md` at `956ec71`; as [ADR-0010](../adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md) permits) |
| Rule on staging | "No new compatibility shims; callers migrate in one change" (Core pull request 8086) | No compatibility between candidates while unwired |

**Responsibilities transferred from Core to Charter in the window: none.**
The two advanced in parallel. Charter gained capability, among it
applicable environments, scoped tokens, closure-scoped collisions and a
quickstart. Core removed liabilities and repaired its own landing and
upgrade paths.

**What stood in the way was small and mostly not code** (*Observed*, the
check's own summary): no named baseline; no integration undertaking with
an owner; and three descriptions of the plan that disagreed (section 6).
The second is now answered by the rulings, and the Charter tracker has
been restructured to match (section 6). The baseline is still to be
selected.

**The defect this page reported is fixed.** Core's `charter context`
kept the first eight policy bullets and silently dropped the rest (Core
issue 7908). It was fixed on 14 December, with a test that states the
guarantee at the command surface (*Parallax*).

## 3. Obligations of an integration

What an integration increment must do to count. **Accepted** (R-3), and
**accepted in direction** (R-4), unless marked.

**An increment is done when:**

- the capability takes its authoritative information from Charter;
- its callers have migrated;
- the mechanisms it supersedes are retired;
- its guarantees are preserved;
- unavailability and failure are communicated intelligibly.

**When a superseded mechanism is retired** (the Architect's
[clarification of 29 December 2026](../context/architect-clarifications-2026-12-29-retirement-compatibility-reachability.md#1-retirement-order)): one
that competes for authority with its successor, or bypasses it, "is retired
before the transfer or together with it, not afterwards". "The guarantee and
a working route remain until the replacement is available"; where the old
mechanism is the only route, the change is made in one step. Unrelated
clean-up "is scheduled on its own value".

In the words of the
[ruling of 14 December 2026](../context/architect-rulings-2026-12-14-roadmap-and-integration.md):
"Transfer the responsibility and its callers.
Retire superseded mechanisms. Preserve relevant guarantees and
intelligible failure behaviour." "Do not introduce a permanent shadow,
competing authority or speculative integration framework." *Dispatch:* "A successful service
call alone doesn't count", and no permanent fallback in Python or routing
proxy. This agrees with the retired proxy and shadow target and with
Core's own rule against new shims (*Observed*).
**One transition is wanted and has an end** (*Closeout*, §4). A fresh
project may be served by Charter before existing projects are carried
over. "During transition, each project must have an unambiguous
authoritative governance provider." It ends "when supported existing
projects can migrate to Charter and the superseded Python governance
machinery can be retired from the successor product". No indefinite
parallel implementation, and no second authority for one project.

**What is preserved is intent, not behaviour** (*Closeout*, §4 and §8).
"Preserve deliberate governance choices and valuable project-local
intellectual material. Historical accidental defaults and incidental
implementation behaviours need not be reproduced."

**The baseline** (**accepted in direction**, R-4): "Select an
identifiable, reproducible baseline and matching contract, client,
service and intellectual material." "No particular release number is
inherently required. Exact baseline selection and publication remain
separately decidable." *Dispatch:* it also names the Core revision, and
is qualified for the capabilities consumed.

**Before the compatibility commitment, the consequential contract changes
are settled** ("Resolve consequential changes before making the
relevant compatibility commitment", R-4). "Preparation, contract refinement,
baseline selection and implementation planning may proceed before the
compatibility commitment" (R-2). *Dispatch*, for which changes: the
deployment assumptions of Charter issue 127 (the
per-worktree headers and the pack-only fingerprint, *Triage*), the start
interface and token naming, and rulings on Charter issues 130, 133 and
724. The commitment covers "the intended guarantees of the consumed
contract, not incidental behaviour". Two more, from the day's evidence:
that released, immutable offerings can be registered without being
re-classed as an organisation's own (*Closeout*, §5; the service refuses
it today), and what a read says when part of the offering cannot be read
(*Parallax*: the service refuses the whole answer, Core skips the file;
neither is the standard). The operational runner reports that issues
130, 133 and 724 do not hold Core up (*Parallax*, relayed).

**A guarantee to preserve** (*Closeout*, §13; from Core issue 7908):
the consumer delivers the complete context, or marks it explicitly
incomplete. "Never silently truncate governance or misrepresent
incomplete information as complete." How much is shown first is the
consumer's choice; an acceptance check of the first increment.

**Freeze obligations, not opportunities** (*Dispatch*; **accepted** with R-1 of 14 December). Qualification attaches to the selected baseline. Being eligible to
integrate does not make a contribution a prerequisite, and an open issue,
a design question or a better model may land before, during or after an
increment without becoming a condition of it.

## 4. Worth doing on their own

None of these is a condition of integration. Each stands on its merits.

| Improvement | Where | Standing |
|---|---|---|
| The loopback guard and the per-activation "not found" of Charter issue 127 | Charter | *Triage:* improvement |
| ~~A next release candidate of the service~~ | Charter | Done: Service rc.4, rc.5 and rc.6 were tagged on 16, 17 and 19 December 2026 (tags `service-v0.1.0-rc.4` to `service-v0.1.0-rc.6` in spec-kitty-charter); rc.6 ships as a jar only (Charter retired native builds: Charter's ADR-0090, evidence: spec-kitty-charter `docs/adr/0090-the-service-is-distributed-as-a-jar-native-image-retired.md` at `956ec71`; as [ADR-0010](../adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md) permits). Which release qualifies Core 4.0.0 is not decided here (R-4) |
| Tag protection (Charter issue 196) and the schema canon (issues 178, 761, 763, 417, 433) | Charter | *Triage:* improvement |
| The remaining work of Core's release line | Core | ~~Independent: neither side waits on the other~~ **Superseded** on 19 December 2026: "Successful Charter integration is a release gate for Core 4.0.0"; integration with the Events services does not gate it (**Decided**, [answers](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), A2 and A3; see also [ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md#4-one-evolving-product-line-d-10), section 4, intended direction) |
| The domain refinement of section 5 | Wayfinder, Charter | "Only decisions materially affecting the capability being integrated need precede that increment" (**accepted in direction**, R-6) |
| The [manual composition experiment](./composition-experiment.md) | Wayfinder | Not displaced. Charter's own demonstrations on real content are evidence towards it (*Observed*) |
| Material that does not assume the command line. The served procedures name Core's commands, so a consumer without Core cannot perform their steps (*Observed*, [Bike Shed](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bike-shed-2026-12/README.md), sections 5 and 6; [Unencumbered Kitty](https://github.com/open-kitty/wayfinder/blob/main/docs/research/unencumbered-kitty/findings.md), section 6) | Open Packs, as author | *Advice* of both studies; not directed. It serves step 6 and costs nothing in step 3 |
| Native delivery that is useful without a Mission: skills that carry practice, pointers that do not make mediation compulsory, and proportionate projections that say what they left out ([harness adaptation](../architecture/logical-architecture.md#harness-adaptation)) | Whoever delivers to harnesses; today Core | The bounds are **Decided** ([disposition of 16 December](../context/architect-disposition-2026-12-16-native-kitty.md), D1 to D4): harness adaptation, environment provisioning and product composition are distinct responsibilities that may share an implementation, and no service, repository or deployment boundary is mandated. *Advice* of [Native Kitty](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-native-kitty-2026-12/README.md). No implementation is commissioned |

## 5. Undecided

Semantic questions that an integration will meet. None stops the first
journey from being built and walked. The
[worklist](./open-decisions.md) is where each is tracked; this table
says which step needs it.

| Question | Needed by | Where it is held |
|---|---|---|
| **Who owns project-specific intellectual material, and who provisions it?** **Accepted in principle** (R-5): "Distinguish intellectual ownership, provisioning, registration, consumer selection and authoritative governance resolution. Specific ownership decisions remain open for the domain-model discussion." *Dispatch:* Core may scaffold project assets without owning their meaning or adoption; Charter must be able to consume properly authored project material; do not assume Charter owns project-pack generation because of Charter issue 452 | The establishment and activation increment, where Charter issue 452 is now placed | The domain-model discussion, of which no record exists yet; held on the [worklist](./open-decisions.md#what-the-rulings-of-14-december-leave-open). Narrowed by [ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md) for Mission Type definitions |
| **Whose is the order in which an asset is selected?** Open under the same ruling (R-5). *Dispatch:* not inherently Charter's alone. Shared traversal mechanics, consumer-specific asset selection and authoritative governance resolution are three things. Ratified precedence is preserved; the implementation is not the specification. *Since 21 December 2026:* precedence between packs follows dependency, not level (**Decided**, Keystone ruling Q1 and the Architect's ruling A; [composing packs](../architecture/domain/knowledge-establishment-and-guidance.md#composing-packs)) | The activation increment | [Worklist](./open-decisions.md#what-the-rulings-of-14-december-leave-open); evidence in the [Evolutionary Bridge reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/evolutionary-bridge-2026-12/reconciliation.md), section C |
| Principle and Paradigm; relationship semantics; normative force; Values; Creeds; establishment and collaboration contracts. **Accepted in direction** (R-6): "No blanket ratification of the outstanding Principle, Values, Creed or relationship-semantics proposals is implied." *Dispatch:* do not ratify D.1 option 1; V-A, V-C and I-A are separate decisions; guidance about a lifecycle is distinct from owning its execution. Axiom is no longer a separate Charter concept (the direction of 14 December, as relayed; no source record in this repository) | None. No representation of Principle, Creed or values now proposed is needed by any step below (*Parallax*) | The Open Book package (Charter pull request 762); Charter issue 16, re-scoped to the Values and Creeds undertaking with issue 725 as its umbrella and its decisions taken separately; [worklist](./open-decisions.md#charter-matters-left-open-on-12-december-2026) |
| Whose statement a served force is, and who may depart from it (D-C); what a performer's own declaration of its circumstances may do; where the policy for unreadable governance is held; what a relation may bring into force | Not walking the first journey, which makes each an explicit choice. What a project establishes by default, and the compatibility commitment (*Parallax*) | [Parallax synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-parallax-2026-12/synthesis.md#4-decision-agenda); [worklist](./open-decisions.md#charter-matters-left-open-on-12-december-2026); the policy for unreadable governance under [governance that is incomplete or cannot be read](./open-decisions.md#governance-that-is-incomplete-or-cannot-be-read), *decided in direction on 21 December 2026* ([incomplete resolution](../architecture/logical-architecture.md#incomplete-resolution)) |
| The contents of a starter Charter. "The intended initial establishment mechanism is a coherent, prepared Charter arrangement that an authorised adopter can deliberately adopt"; the runner's arrangement "is not the ratified product default" (*Closeout*, §8) | The product default; not adapter, registration or experiment | [Worklist](./open-decisions.md#provisioning-the-foundation-pack-and-product-composition) |
| The semantic collaboration contracts (D-A), who owns workflow artefacts (D-M) | None named | [Worklist](./open-decisions.md#charter-matters-left-open-on-12-december-2026) |
| ~~Who holds the legality of a change of standing~~ **Decided** on 17 December 2026: operational coordination, against the definition it interprets; the record's keeper records ([transition authority](../architecture/domain/operational-coordination.md#transition-authority)). What follows from it is [section 8](#8-a-future-undertaking-definition-driven-transition-execution) | Section 8 | [Worklist](./open-decisions.md#who-holds-the-legality-of-a-change-of-standing) |
| Who owns the root checkout (*Triage:* Core issues 7909, 7919, 7974) | None here | Core |

## 6. Obsolete

Plans and responsibilities that no longer describe the intended course.
They are kept where they are as history; they should not be worked to.

| What | Why it is obsolete | Standing |
|---|---|---|
| The "4.x cutover" of Core as a whole to the Charter service, in Charter's milestones | The proxy and shadow target is retired; an integration proceeds by capability | **Decided** for the target; *Observed* that the page still says it |
| Core's plan that the Python offering "stays in core and is replaced in place" | One of three accounts that disagree; the third, Charter's delivery plan, says no plan exists | *Observed* |
| The Charter tracker's "4.x cutover" milestone and its issues 6, 14, 69, 70 and 74 | They described the retired plan. Since closed: the milestone is closed and the five issues closed as not planned; epic 768 and a milestone "Integration (responsibility transfer)" replace them; "Post-cutover" is renamed "Charter capability" | *Triage* for the earlier state. The [rulings](../context/architect-rulings-2026-12-14-roadmap-and-integration.md#the-disposition) name "the creation of #768 and the completed tracker restructuring"; its detail is as the dispatching session relayed it |
| The three-wheel packaging plan | Recorded in Core as cancelled | *Observed* |
| A service started per worktree as the only arrangement | The deployer decides (Charter's ADR-0086); it is one option among several | **Decided** for independence; *Observed* for the leftover launch policy in Core |
| A release number as the condition for integrating | "No particular release number is inherently required" | **Accepted in direction** (R-4) |
| The instruction of 12 December not to commission Core integration yet | Superseded on 14 December | **Decided** (R-2). Kept in its record as history |
| This roadmap's earlier sentence that the first integration is "chosen from what the experiment shows" | The initial consumer and first capability are now ruled (R-3); the experiment stays worthwhile and is not a gate | **Accepted** for the consumer; **Candidate** for the reading of the experiment |
| Offering reads as the first increment, and replacing the backing of `charter.offering.api` as a transfer of responsibility | "Explicitly supersede the earlier offering-read-first increment." The interface "does not mediate the principal operational governance delivery paths" | *Closeout*, §3, beside R-3; *Parallax* |
| A long-lived successor integration branch | One product line | *Closeout*, §2 |
| Commissioning read as adoption | Four separate decisions | *Closeout*, §1 |
| Core's implicit adoption where nothing was selected, as something to reproduce | "Do not reproduce Core's historical implicit adoption behaviour merely for compatibility" | *Closeout*, §8 |
| The First Light table of 1 December on this page | Overtaken: its five parts were a state on that day | What bore on them is on the [dependencies](./charter-integration-dependencies.md#1-a-stable-independently-usable-charter) page |

*Dispatch*, and *Triage* agrees: do not let the structure of a tracker
decide what the architecture means.

## 7. The next increment, and the progression after it

Steps 1 and 2 are **accepted** (R-2, and R-4 in direction). Step 3 is
*Closeout*, §3, in place of the offering reads R-3 began with. Steps 4
to 6 are the intended progression. The sequence "expresses intended
progression, not compulsory stages" (*Dispatch*).

```mermaid
flowchart TD
    S1["1. An undertaking, with ownership<br/>and completion conditions"]
    S2["2. Consequential contract changes,<br/>then a named baseline"]
    S3["3. First increment: a project's governance<br/>established in Charter, consulted there,<br/>delivered to its consumers"]
    S4["4. Existing projects carried over;<br/>the Python governance machinery retired"]
    S5["5. A usable integrated baseline<br/>for our own use"]
    S6["6. Direct consumption and<br/>alternative coordination"]
    S1 --> S2 --> S3 --> S4 --> S5 --> S6
    AD["Adopting Charter as an operational<br/>dependency of the product:<br/>the Architect's decision, not yet taken"]
    AD -. "before the product depends on it" .-> S3
    DR["Domain refinement, alongside"]
    DR -.-> S3
    DR -.-> S4
```

*Step 1 is commissioned. Step 2 and the building of step 3 may proceed
now. Nothing here adopts Charter into the product.*

*Note, 21 December 2026:* the box "not yet taken" is as of 14 December.
Since 19 December "Successful Charter integration is a release gate for
Core 4.0.0" (A2), and the handover of 21 December calls the governed
Charter integration qualification "already established" for 4.0.0
([consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md), section 1). The diagram is kept as drawn.

| Step | What it is | Notes |
|---|---|---|
| 1 | **The Charter integration undertaking**, commissioned under Charter epic 768 (**Decided**, R-2). "[The Architect's delegate] owns operational realisation and qualification. [The Architect's delegate] owns architectural reconciliation, intended responsibilities, collaboration semantics and domain-model refinement." *Dispatch:* ratification, consequential allocation and publication are the Architect's | "Preparation and contribution do not constitute product adoption" (*Closeout*, §1) |
| 2 | Settle the contract changes of section 3, then select the baseline (**accepted in direction**, R-4) | Cheap while unwired. Local, identified builds are enough to develop against; a published offering baseline is needed for qualification and is the Architect's to release (*Closeout*, §7) |
| 3 | **The first increment** (*Closeout*, §3): "Establishing project governance in Charter, consulting it from Charter and delivering the resulting guidance to actual operational consumers." Registration, retrieval and client preparation are supporting activities inside it; their order is the undertaking's | A fresh project may go first (*Closeout*, §4). "Do not introduce another facade solely to manufacture a nominal integration seam." The guarantee from Core issue 7908 applies |
| 4 | Existing projects are carried over, and the superseded Python governance machinery is retired | This ends the transition of section 3. Needs the ownership questions of section 5 for project material. *Since 21 December 2026* (Keystone D9): carrying over is by Charter's ordinary registration and activation; automated legacy-governance migration is not a 4.0.0 prerequisite |
| 5 | An integrated baseline usable for our own work | |
| 6 | Consumers that use Charter directly, and coordination by other means | Independent utility, exercised. Two studies of 15 December tried it early, as research and not as this step: a capable contributor did consume the service directly for a bounded task, and could not learn what applies to work that is not a mission step (since addressed in direction by Operation Open Door, whose proposed revision of resolution is on the [candidate realisation](../architecture/candidate-realisations.md) page), nor leave a record of what governed its work ([Bike Shed](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bike-shed-2026-12/README.md); one session); removing Core's own governance wholesale is not yet possible, and the served material still assumes Core's command line ([Unencumbered Kitty](https://github.com/open-kitty/wayfinder/blob/main/docs/research/unencumbered-kitty/findings.md); a local, destructive probe). Direct consultation and delivery into a harness's native form are complementary ways to the same answer ([harness adaptation](../architecture/logical-architecture.md#harness-adaptation); [commission of 16 December](../context/architect-direction-2026-12-16-operation-native-kitty.md)), and a native artefact may be a pointer to the direct route ([disposition](../context/architect-disposition-2026-12-16-native-kitty.md), D2), so the "delivering" of step 3 and the "direct consumption" of this step are not rivals |

**Roles in the whole** (*Closeout*, §6). The aggregating product
"provides convenient product composition and provisioning. It does not
own the constituent domains." The Core command line coordinates,
executes and consumes governance. Charter provides intellectual
provision, the establishment of governance and contextual resolution.
Open Packs publishes and distributes intellectual offerings
independently. The aggregating product acquires the components,
provisions the service and initiates the registration of offerings.
Events stays separate.

*Since 19 December 2026* (**Decided**,
[disposition](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md),
section 2). The aggregating product is the spec-kitty repository's
product-level role, not the Core command line's, and gives back to the
product nothing being removed from Core. Charter is installable and
useful without Core, and its standard installation journey "should
acquire and register the foundation pack by default"
([answers](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), B5); the product composes that arrangement rather than
reproducing it. Provisioning a service is not operating it, and "No
compulsory central runtime orchestrator is implied." The reading is on
[candidate realisations](../architecture/candidate-realisations.md#the-intended-product-composition).

**What each increment records** (*Dispatch*): the responsibilities
transferred, the mechanisms retired, the guarantees preserved, the
operational and compatibility implications, and what remains. Progress is
not measured by counts of pull requests or lines.

## 8. A future undertaking: definition-driven transition execution

**Decided**
([agreed design of 17 December 2026](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md),
further disposition 7, as relayed and confirmed): "Record a separate
future undertaking for definition-driven state-transition execution and
retirement of the incumbent hard-coded machinery, sequenced with Saving
Grace. Its qualification must demonstrate materially different
lifecycles, not merely reproduce the existing nine-lane
software-development state machine."

It is recorded here and not commissioned. It is not a step of section 7,
and it authorises no implementation, service, merge or release. "Do not
interrupt unrelated release or overhaul work."

*Since 24 December 2026* the Operator has commissioned the undertaking in
Core ([Core issue 8538](https://github.com/open-kitty/spec-kitty/issues/8538)).
It is the destination and not a release prerequisite
([section 9](#9-objectives-still-outstanding-25-december-2026)). How Core
divides the work is Core's.

**Widened on 21 December 2026** (**Decided**, Keystone D8,
[consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md), confirmed first-hand as the Architect's
direction). The undertaking is definition-driven *undertaking*
execution, not only Work Package transitions: the supplied definition
carries steps, progression, lifecycle, guards, actions and completion
conditions, and Core's executor is to be "a non-preconfigured FSM loop
defined by the supplied configuration from Charter". "Ensure that current
Core does not accidentally take over the successor design." The full
account is on
[definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution).
The heading of this section is kept so that links to it hold.

**The label "R-1".** The handover of 21 December cites this section as
"its R-1, not the similarly named Saving Grace register". *Wayfinder's
reading:* that is R-1 of the
[governance-transfer research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/governance-responsibility-transfer-2026-12/proposal.md#6-decisions-reserved-for-the-architect),
"Is the lifecycle's transfer part of 4.0?", which the
[worklist](./open-decisions.md#adr-0007s-undecided-list-and-the-governance-transfer-questions)
ties to this section. It is not this page's R-1 of 14 December (the
release-gate ruling, [below](#the-six-rulings)), and not R-1 of Saving
Grace's own register. Nothing is renamed. D8 answers that question in
substance: the undertaking follows Saving Grace and is "not a new 4.0.0
gate".

| | |
|---|---|
| **What it is for** | Operational coordination decides Work Package transitions from the executable definition it was given, and the hard-coded machinery and its copies are retired ([transition authority](../architecture/domain/operational-coordination.md#transition-authority)). *Since 21 December 2026:* the executor interprets the whole definition an arrangement runs, and must not infer its semantics from hard-coded Mission Type, step or state identifiers (Keystone D8) |
| **Qualification** | **Decided**: materially different lifecycles are demonstrated. Reproducing the nine-lane software-development machine from a definition is not enough. [AS-11](../architecture/acceptance-scenarios.md) is the illustrative case. Keystone D8 adds: qualify meaningfully different undertaking definitions through the same generic mechanism, and remove obsolete special cases and assurance machinery |
| **Sequencing** | **Decided**: with Operation Saving Grace. How is not stated. *Since 21 December 2026*, qualified by Keystone D8 ([answer 2](../context/architect-answers-2026-12-21-keystone-reconciliation.md#2-pointer-notes-on-adr-0005-adr-0007-adr-0008-and-adr-0011)): **after** Saving Grace, in a *candidate* sequence that is "not a production commission" and "not a new 4.0.0 gate": complete Saving Grace and the 4.0.0 Charter qualification; recover minimum definition semantics from contrasting real journeys; assess surviving Core capabilities; reconcile Open Packs and Charter's contract, then retire hard-coded progression; qualify different definitions through one mechanism ([the sequence](../architecture/domain/operational-coordination.md#definition-driven-execution)) |
| **Depends on** | A Mission Type being able to name its Work Package lifecycle: "Establish the appropriate contract representation with Charter and Open Packs" (disposition 1). **Open**; relayed as being worked in Open Packs issue 412, item 5, with Charter (not verified by this page). And coordination obtaining "a sufficiently complete executable definition", for which "Amend SG-3's provisioning proposal accordingly" (disposition 2). *Since 22 December 2026:* Charter has decided its representation in its own records, as evidence of its contract, by [ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/203b78a47f273fd8202450c03e621db70af07ee4/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md) (accepted 18 December), decisions 1 and 11. It was not built at Charter `203b78a`. *Since 25 December 2026* Charter serves a Mission Type's lifecycle and guards ([evidence](../architecture/observed-implementation.md#definition-supply-and-consumption-after-saving-grace)). The worklist's standing of the question is [unchanged](./open-decisions.md#who-holds-the-legality-of-a-change-of-standing) |
| **Meanwhile** | "Freeze proposed work that would extend Events' operational lifecycle semantics. Classify the outstanding issues according to their underlying needs and intended responsibility allocation. Do not discard legitimate problems merely because their proposed solutions belong in the wrong component" (disposition 5). The interim correction continues and is not extended into Java (disposition 6; [observed implementation](../architecture/observed-implementation.md#transition-authority-incumbent-and-interim)). On 18 December 2026 it was reshaped around removing the rollback exemption, with the same removal in both Java folds, "not as the completed realisation of Event Horizon" |
| **If the capability leaves Core** | "prefer a dedicated operational module. This is not a decision to create another service". *Since 21 December 2026* this preference is qualified by Keystone D8: "If a separate transition management capability is later useful, consider it on its own merits"; do not import the incumbent design into new services. *Since 30 December 2026* ([source record](../context/architect-disposition-2026-12-30-execution-service.md)): a persistent operational execution service is the intended direction. Extracting responsibilities step by step is favoured where practical, without "an extensive preliminary renovation of machinery we intend to retire". Its [design](../design/execution-domain-and-undertaking-custody.md) is a candidate, nothing is commissioned, and it is no prerequisite of the current Core cutover |
| **Engineering capital to keep** | Configurable Mission step sequences; freezing and hashing of the consumed definition; the record's lifecycle-neutral integrity checks ([research disposition](../context/architect-disposition-2026-12-17-event-horizon.md)). *Since 21 December 2026, read as guarantees, not mechanisms* (Keystone D8): "Preserve operational integrity, recorded-definition continuity and relevant governance obligations." "Do not presume restoration of RC9's partial definition-driven layers or preservation of current Core"; what survives is assessed for retention, adaptation, replacement or retirement |
| **Evidence** | The incumbent at three Core revisions, read by Operation Clockwork: the Work Package lifecycle fixed in code throughout ([observed implementation](../architecture/observed-implementation.md#definition-driven-execution-incumbent)). Evidence, not a list of things to restore |

**Decided** ([rulings on executable lifecycles](../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md),
ruling 5, as relayed and confirmed): "Deferred to the definition-driven
execution undertaking (Disposition 7): concrete progression facts,
override representations, and continuity and projection contracts."
Until then the allocation is preserved: Charter supplies lifecycle
definitions; coordination interprets and executes the transitions;
"Events records facts: integrity, attribution, ordering, continuity; not
legality, guards or adjudication." And the definitions are executable
(D-1b): what the undertaking retires is a machine that takes no
definition, not a faithful interpreter of one.

**Candidate**, this page's reading of what the undertaking would have to
settle first: how today's reducers are divided between record-level
continuity and legality, the line itself being drawn in principle by the
[direction of 18 December 2026](../context/architect-direction-2026-12-18-event-horizon-reconciliation.md);
the record-level semantics for missing predecessors, duplicates,
competing writes and historical recovery; the representation of a progression fact and of an
override; how readers that compile against the closed state list are
carried over; and when the coordinating software stops asking the event
package's validator anything. They are on the
[worklist](./open-decisions.md#who-holds-the-legality-of-a-change-of-standing).

[ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)
(proposed, not accepted) gathers this direction into one decision record.
Keystone D8 confirms its substance; its standing is unchanged, and whether
it is extended for D8 is open.

### Operation Crossroads: the yardstick first

**Decided** ([Crossroads and Saving Grace context](../context/architect-handover-2026-12-21-crossroads-saving-grace.md), sections 1
and 4, confirmed first-hand as the Architect's direction, 21 December
2026). It is research and authorises no implementation. *Wayfinder's
reading:* it carries out the candidate steps 2 and 3 of
[the sequence](../architecture/domain/operational-coordination.md#definition-driven-execution).

- **The yardstick before the assessment.** The record incorporates "U1"
  into its opening activity; the record does not define "U1". The opening
  activity recovers actual needs from representative undertaking journeys and the
  minimum expressive and execution semantics they require, before
  surviving Core is assessed. "Do not use the historical Core
  implementation as the normative yardstick."
- **Two options against one understanding.** Evolutionary adaptation of
  the surviving implementation, and selective reconstruction from
  recovered intellectual and engineering capital, are compared against
  the same grounded understanding; assets are retained, adapted,
  composed, extracted, replaced, introduced or retired at the
  appropriate capability or asset level.
- **Conditional and bounded.** Crossroads "remains conditional on Saving
  Grace landing". It is "not a comprehensive new requirements programme,
  a successor FSM design commission or permission to implement". It
  first recovers Keystone, Clockwork, Event Horizon and existing Open
  Packs material (among it Open Packs' procedures, tactics, templates,
  profiles, toolguides and Mission Types) before it proposes
  additions.
- **Distinctions kept.** Operational reality and execution state;
  contribution completion and integration; undertaking fulfilment and
  authorised acceptance; lifecycle terminality and migration safety;
  applicable governance and its provider's availability; execution
  versus coordination and event recording; lifecycle legality versus
  record continuity and integrity; higher-level coordination versus
  individual execution and delegation. "A merge is evidence of integration,
  not universal fulfilment."

**Release readiness stays separate.** Crossroads assesses Core's
FSM–Events entanglement and its implications for 4.0 release readiness,
and surfaces consequential recommendations for the Operator's decision.
It declares no release gate. Its findings are recommendations, kept
apart from the conditions already agreed for 4.0.0
([section 3](#3-obligations-of-an-integration); the Architect's
[answer 7](../context/architect-answers-2026-12-21-keystone-reconciliation.md#7-the-40-line-keeps-its-own-track-and-capability-before-integration-are-superseded)),
and deferred work is not converted into a gate (the
[rulings of 21 December](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), section 6).

**Dispositions to preserve meanwhile** (section 4 of the record). Core
#8334's `report` behaviour stays transitional for 4.0.0
([contracts](../architecture/logical-architecture.md#correct-the-provider-do-not-rebuild-it));
the Documentation Mission Type declares its FR and SC identifiers
untracked, and "useful requirements do not require artificial WP
traceability"; "Relocated needs are not implementation inheritance or
automatic obligations"; and Saving Grace is not burdened with unrelated
compatibility machinery or broad scope expansion.

**Saving Grace, as evidence.** Core pull request 8393 was open at the
record's inspection (head `a277de47`); on 21 December 2026 the same
head was found by git not to be on Core's `main`. The changes it
reports are the pull request's own account, not intended architecture,
and Saving Grace landing does not establish generic execution.

Saving Grace merged on Core's `main` as `e7ad884e`, the revision
Crossroads studied.

### After Crossroads: the next work

**What Crossroads found**, in one line: the supplied definition is
validated by Charter and consumed by nothing, so supplying a definition
from outside is not yet executing it. The research is curated for
implementors in a
[synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crossroads-synthesis-2026-12.md),
and as evidence on
[historical implementation evidence](../architecture/observed-implementation.md#definition-supply-and-consumption-after-saving-grace).
It is evidence and a recommendation, not a decision. *Since 25 December
2026* it is also history: Core's `main` executes a supplied work-package
lifecycle (same page).

**The dispositions of 22 December 2026**, written by [the Architect's
delegate], relayed and endorsed by the Operator
([source record](../context/architect-disposition-2026-12-22-crossroads.md)).
No separate first-hand confirmation by the Architect of each row was
given. Two are explicit:

- **The route (Q1).** "Definition-driven execution and retirement of
  hard-coded lifecycle machinery remain the destination. Do not choose
  adaptation versus selective reconstruction prematurely. Trace actual
  supply and consumption. Select implementation per concrete findings,
  recovering valuable capital independently of placement."
- **No parallel implementation (Q2).** Bounded experiments and
  coexistence are "permissible in principle, but **not warranted for this
  undertaking**. No second executor, further comparative experimentation
  or parallel product programme."

Q3 to Q11 are "directions on handling the queue, not claims that all
detailed semantics were newly decided". They are on the
[worklist](./open-decisions.md#questions-left-by-operation-crossroads).
"Do not hold Charter work until every open question has been answered."

**The order of the work**, as relayed in the handover's section 5 and
endorsed by the Operator. The Architect's disposition earlier the same
day, relayed by the dispatcher to the research session and not read at
source, sets the same order: Charter's lifecycle provision first, Core's
receiving side once there is an actual lifecycle contract
([as the research recorded it](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/commission.md#the-architects-disposition-after-crossroads-as-relayed)).
Each undertaking keeps its own authorisation and qualification.
*Wayfinder's reading:* together they are step 4 of the
[candidate sequence](../architecture/domain/operational-coordination.md#definition-driven-execution).

```mermaid
flowchart LR
  R["Wayfinder reference<br/>(this curation)"]
  C["I. Charter lifecycle provision<br/>Charter issue 434"]
  O["Open Packs<br/>representative definitions"]
  S["A qualified supplying contract"]
  K["II. Core receiving-side investigation"]
  P["A coherent execution<br/>remediation proposal"]
  Q["Real representative journeys<br/>qualified"]
  R -.->|"information, not a gate (as relayed)"| C
  R -.-> K
  C --> S
  O --> S
  S --> K --> P --> Q
```

| | Undertaking I: Charter lifecycle provision | Undertaking II: Core's receiving side |
|---|---|---|
| **Starts** (as of 22 December) | Then, concurrently with that curation | Once Charter supplies an actual lifecycle contract. *Since 25 December* it does ([evidence](../architecture/observed-implementation.md#definition-supply-and-consumption-after-saving-grace)) |
| **Does** | Recovers the current contract gaps and issues; builds the graph-provision capabilities already decided in Charter; qualifies the actual service and contract reads | Traces why the supplied semantics go unused; says which machinery is retained and which retired; proposes a coherent remediation |
| **Already ruled** | By the Architect on 22 December, as relayed: build ADR-0050's step transitions (decisions 8 to 11), "guards but no actions"; join the Charter release candidate that carries S1 and S2 only "if ready"; a terminal outcome token is wanted ([source record](../context/architect-disposition-2026-12-22-crossroads.md#the-architects-rulings-on-charter-issue-434-as-relayed)). Later the same day the Architect ruled on it: optional, author-defined outcome identifiers, no universal vocabulary; "Reconcile the outcome semantics with the current Charter lifecycle-provision Mission." The ruling "does not broaden the current Mission into action execution, event emission or Core redesign" ([ruling](../context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md)) | Q1 and Q2 above. Recover capital as guarantees, not as the incumbent's arrangement. *The ruling's elaboration, not the ruling, adds:* exercise "unfamiliar graphs, branches, rework and guard refusal", and prefer "recovering existing useful capabilities to building new compensating machinery" |
| **Does not** | Execute actions or emit events: the current Mission is not broadened "into action execution, event emission or Core redesign" ([ruling](../context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md)) | Build a second executor or run comparative experiments |

The handover, as relayed, also says that Open Packs authors compatible
material, and it is "not required to reproduce every old guarantee".
Events must support truthful recording. Events' ownership and later
integration stay distinct from Core's execution
and from the 4.0.0 release allocation
([transition authority](../architecture/domain/operational-coordination.md#transition-authority)).
**No new release prerequisite** follows from any of this, and this
curation is not one either.

**The governed 4.0.0 qualification stays on its own track**
([Core issue 8410](https://github.com/open-kitty/spec-kitty/issues/8410),
milestone M2, A2 above).

- **Crossroads counts for none of it.** "Crossroads holds no evidence
  that counts for the governed consumer journey": no Charter service was
  run on any composition
  ([its comment](https://github.com/open-kitty/spec-kitty/issues/8410#issuecomment-7939225640)).
  It names five related pieces, each with the composition it ran on.
  The second, Core refusing five of Open Packs v0.3.0's Mission Types for
  `requirement_kinds`, is addressed by
  [Core pull request 8406](https://github.com/open-kitty/spec-kitty/pull/8406):
  Core now accepts and checks the field, and does not yet act on it
  (read at Core `9d9cb7f1`).
  Crossroads' own earlier proposal not to wait for Charter's next change
  is superseded.
- **The composition.** [Core issue 8410](https://github.com/open-kitty/spec-kitty/issues/8410)
  is the record of which composition is to qualify, what has been exercised
  and with what result. It holds the Operator's decisions of 21, 22 and 27
  December 2026. By the last, a composition counts as qualified only through
  recorded evidence that it was exercised, never because it was released.
- **How it is run**, by the handover's qualification correction, as
  relayed: one coherent composition of the latest applicable landed Core,
  Charter and Open Packs, with the required provisioning done by real
  registration. No mix of snapshots, and no contract double in place of
  the live service. It is kept apart from the later definition-driven
  work, and current `main` is not claimed ready. The correction applies
  to the issue's existing qualification and adds no criterion to it until
  the issue carries it.

## 9. Objectives still outstanding, 25 December 2026

The Operator's ruling D5 of 25 December 2026 is to carry forward only
objectives that are still outstanding, confirmed first-hand by the Operator on 26 December 2026, in the Operation Curator session. It was first relayed to
the Core documentation reconnaissance, which proposed the list below (*evidence*:
[`open-kitty/spec-kitty@f86ddb69:kitty-ops/research/01MAQBMWGQCHC7EC8QG73S1K32/debrief/core-docs-debrief.md`](https://github.com/open-kitty/spec-kitty/blob/f86ddb69ff98661e660f1fc5325b9dcd8b2449cd/kitty-ops/research/01MAQBMWGQCHC7EC8QG73S1K32/debrief/core-docs-debrief.md),
Part D.2). It adds no objective. Issue states were read on 25 December
2026.

| Objective | Standing | Where on this page |
|---|---|---|
| The governed Charter integration qualification for Core 4.0.0 ([Core issue 8410](https://github.com/open-kitty/spec-kitty/issues/8410), open) | Outstanding. A release gate (A2) | [Section 8](#after-crossroads-the-next-work) |
| Definition-driven execution: Core runs the authored lifecycle ([Core issue 8538](https://github.com/open-kitty/spec-kitty/issues/8538), open) | Outstanding. The destination, not a release prerequisite | [Section 8](#8-a-future-undertaking-definition-driven-transition-execution) |
| Core writes and reads Events facts only through the Events services' clients, addressed by Mission identity, with persistence owned and configured by Events | Outstanding. **Decided** in direction ([rulings of 25 December 2026](../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md)); reported as part of the rebuild under Core issue 8538; "No additional research undertaking or release gate is commissioned" | [Not on this roadmap](#not-on-this-roadmap), note |

**Not carried forward.** Objectives already met, or overtaken, stay
where they are recorded, as history: the commissioning of the Charter
integration undertaking (section 7, step 1) and the separate Legacy
release line (section 1, superseded). Core's own 4.x roadmaps hold other
objectives, among them general-availability legs, exit criteria and a
Team Kitty theme; the reconnaissance does not carry them forward, and
they were never on this page. Objectives the reconnaissance names as
Core-local (one execution context across topologies, quality debt) are
Core's to plan
([what Wayfinder contributes](#what-wayfinder-contributes)).

## The six rulings

Ruled on 14 December 2026
([source record](../context/architect-rulings-2026-12-14-roadmap-and-integration.md)). The qualifier is the Architect's.

| | Ruling | In the ruling's words | On this page |
|---|---|---|---|
| R-1 | **Accepted**; for Charter integration, see A2 | "Ratify Core #8039's re-scoped release gate. Legacy release qualification and successor integration remain distinct undertakings." Read with the [answers of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), A2: "Successful Charter integration is a release gate for Core 4.0.0". *Since 21 December 2026* R-1's heading of 14 December, that the two "are distinct undertakings", is superseded ([answer 9](../context/architect-answers-2026-12-21-keystone-reconciliation.md#9-the-r-1-heading-of-14-december-is-superseded)) | Sections 1 to 3 |
| R-2 | **Accepted; earlier restriction superseded** | "Commission the integration undertaking now under Charter epic #768." "This does not waive the compatibility obligation." "The Legacy release undertaking remains independent. Events integration remains deferred." "No publication authority is implied." | Sections 1 and 7 |
| R-3 | **Accepted**; its "beginning with" since superseded (*Closeout*, §3) | "Core CLI is the initial consumer, beginning with a coherent authoritative offering-read capability." | Sections 1, 3, 6 and 7 |
| R-4 | **Accepted in direction** | "Select an identifiable, reproducible baseline and matching contract, client, service and intellectual material." "Exact baseline selection and publication remain separately decidable." | Section 3 |
| R-5 | **Accepted in principle** | "Distinguish intellectual ownership, provisioning, registration, consumer selection and authoritative governance resolution. Specific ownership decisions remain open" | Section 5 |
| R-6 | **Accepted in direction** | "Continue domain refinement alongside integration." "No blanket ratification of the outstanding Principle, Values, Creed or relationship-semantics proposals is implied." | Sections 4 and 5 |

The dispatch numbered its recommendations D1 to D6. They are R-1 to R-6 here and in the source record, because D1 to D10 already name rulings of 12 December. The governance-transfer research uses R-1 to R-8 for other questions; see [open decisions](./open-decisions.md#adr-0007s-undecided-list-and-the-governance-transfer-questions).

## What Wayfinder contributes

- The [account of dependencies](./charter-integration-dependencies.md),
  reconciled with this page.
- For each increment, a description of the responsibility that moved and
  the guarantees relied on. An increment does not wait for it.
  **Candidate:** it is written for what that increment moves, when it
  is scoped, and not ahead of a consumer.
- The domain refinement of section 5, in
  [design sessions](../handbook/design-sessions.md), with what the
  increments teach brought in as evidence.
- Answers to the architectural questions that genuinely obstruct the work.
  Wayfinder does not plan or track the engineering.

## The earlier order of work

Until 14 December this page gave the order as: Charter usable on its own,
then a manual composition experiment, then the smallest meaningful
automated integration chosen from what the experiment showed, with
architectural elaboration throughout. That order followed the
[strategic direction](./strategic-direction.md) of 1 December. What
changes with the rulings of 14 December:

- "Charter usable on its own" is no longer a stage to finish. Charter is
  in use on its own terms and keeps gaining capability.
- The manual experiment remains an investigative technique, "not a
  mandatory waiting period", as the direction always said. It no longer
  sits between Charter and the first integration.
- The initial consumer is ruled, not left to the experiment. The first
  capability was ruled as offering reads and, the same day, redirected
  to establishment and consultation (section 7).

The [inception dossier](../context/inception-dossier.md#10-two-independent-development-tracks)
of 29 November holds a still earlier provisional sequence, kept as a
historical record.

## Not on this roadmap

Left out on purpose; leaving them out decides nothing about them.

- A Charter contract 1.0, and a hosted Charter.
- Events integration. *Note, 25 December 2026:* Core's reads and writes
  through the Events services' clients are now direction for the rebuild
  ([section 9](#9-objectives-still-outstanding-25-december-2026)); they
  gate no release. Whether this roadmap takes Events integration on as
  its own sequence is the Architect's to say.
- Creeds and values as data: the concepts are in refinement (section 5);
  a representation waits for a consumer that needs one.
- Any organisational intelligence capability.

## Limits

- Prepared by one agent session from the direction check, two relayed
  triage debriefs, a summary of the delegate's dispatch and the relayed
  rulings. The dispatch and the debriefs were not read in full and are
  not in this repository. The rulings are quoted from their source
  record, whose text the dispatching session relayed and reports having
  checked against its transcript; this session did not read the
  conversation.
- The rulings say "Reflect the creation of #768 and the completed
  tracker restructuring." The detail of that restructuring given in
  section 6 is the dispatching session's account; the tracker was not
  read.
- The reconciliation of the evening was made by the session that wrote
  the Parallax synthesis, from the closeout dispatch as the dispatching
  session recorded it. That dispatch is the delegate's account of what
  the Architect approved; its source record, added since, holds the
  Architect's confirmation. Statements marked *Parallax* are that research's,
  much of it relayed.
- Nothing was run. Statements about Core and Charter are the check's, at
  its pins, and carry its limits: counts from git, not the tracker; two
  sub-readers; nothing built.
- Issue numbers and priorities are as the triage reported them on
  14 December.
- The reading of which earlier statements are obsolete is this session's,
  except where a decision is cited.
