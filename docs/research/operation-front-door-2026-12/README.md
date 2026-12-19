---
okf_version: "0.2"
title: Operation Front Door, December 2026
description: "How should agents entering the Open Kitty ecosystem orient themselves, and what would a native Receptionist skill be? Research, 17 December 2026. Evidence and advice."
doc_status: draft
updated: 2026-12-19T00:00:00Z
type: Context
kind: Hub
tags: [research, front-door, harness, orientation, open-packs, core, false-dawn]
related:
  - research
  - research/operation-front-door-2026-12/design
  - research/operation-front-door-2026-12/source-recovery
  - research/operation-front-door-2026-12/catfooding
  - research/operation-front-door-2026-12/evidence/squad-a-researcher
  - research/operation-front-door-2026-12/evidence/squad-b-curator
  - research/operation-front-door-2026-12/evidence/squad-c-architect
  - research/operation-front-door-2026-12/evidence/squad-d-opposed
  - research/operation-front-door-2026-12/evidence/source-front-door-handover
  - research/operation-front-door-2026-12/evidence/source-custodian-lab-handover
  - research/operation-front-door-2026-12/evidence/receptionist-skill-draft
  - research/operation-front-door-2026-12/evidence/trials-2026-12-18
  - research/operation-front-door-2026-12/evidence/trial-e-2026-12-19
  - research/operation-front-door-2026-12/evidence/consumer-evidence-undertaking-i
  - research/operation-front-door-2026-12/evidence/source-commissioning-disposition
  - research/operation-front-door-2026-12/evidence/source-toolguide-amendment
  - research/operation-front-door-2026-12/evidence/toolguide-inventory
  - handbook/delegating-to-specialists
  - research/operation-native-kitty-2026-12
  - research/standing-orientation-2026-12
  - context/architect-disposition-2026-12-16-native-kitty
  - adr/0007-core-executes-work-and-consumes-established-governance
---

# Operation Front Door, December 2026

*Research evidence, 17 December 2026. Evidence and advice, not architecture
and not a decision. The work was done by one coordinating session in Cloud
Kitty and the delegates it started: a research squad of four, an inventory
delegate, and two rounds of architecture and adversarial review. The
delegates are separate from the session but not independent of it. Nothing
was installed, published or integrated, and no repository but this one was
changed.*

**The commission.** Operation Catception, Undertaking II, commissioned by
the Cloud Kitty Root Dispatcher on behalf of [the Architect], who, as the
commission relays, keeps architectural and editorial authority over Front
Door with [the Architect's delegate]; whether approval can be delegated is
open under ADR-0001
([D-12](../../plans/open-decisions.md#approval-in-wayfinder-beyond-adr-0001)).
Its intent: agents entering the ecosystem should be able to orient
themselves (their undertaking, the instruments available, the authoritative
material, the applicable guidance, the decision boundaries and appropriate
ways of working) and reach operational readiness without every component
installed or a Charter established. Orientation is the responsibility;
readiness is the outcome, not a certification or a grant. The design
objective was a lightweight, independently consumable native skill, the
"Receptionist", preferably authored in Open Packs. The commission did not
authorise a new service, orchestrator, bootstrap manager, mandatory Mission
regime, scorecard or compatibility framework, nor changes to RC9 or to a
production skill. It is not recorded as a source record: it was relayed,
and is summarised here.

**Short answer.** The guarantee is worth keeping and the gap is real, but
narrower than "write a skill". Most of the material an entering agent needs
already exists with an authoritative home. What fails is **reach**: guidance
exists and does not arrive. RC9 already ships an orientation skill that no
session observed here has installed; its orientation block prints nothing
where Cloud Kitty sessions start; and its pack skills cannot reach a session
outside a governed project.

A Receptionist is a candidate worth a behavioural trial, not yet a
justified addition. The candidate is a thin, pointer-first skill authored as
a plain native `SKILL.md`, **triggered by an always-loaded entry line rather
than by its description**, honest about absence and unavailability, and
qualified by behaviour against the existing standing orientation. Its entry
line carries the same risk the evidence shows for the standing orientation,
which was loaded and did not produce the behaviour. The trial includes an
arm without the skill. On its own, the skill fixes none of the reach
defects; they belong to provisioning and Core.

Two further points complete the answer. The Receptionist's counterpart on
the commissioner's side, agreed by [the Architect] and [the Architect's
delegate], is to commission the undertaking, not the operating manual. And
practical knowledge of the instruments belongs in toolguides, which the
Receptionist points to and does not copy. None yet covers acquiring or
installing an ecosystem instrument, the one consequential gap found there.
The candidate is on the [design page](./design.md).

## 1. How to read this body of research

| Page | Holds |
|---|---|
| This page | The findings, the gaps, the disposition of every squad finding, the limits |
| [Design](./design.md) | Responsibility and boundaries, trigger, structure, home and delivery, consumer journeys, qualification, decisions left, what is reused |
| [Source recovery](./source-recovery.md) | The original SDD framework checked at a pinned revision, and the chronology from it through Native Kitty and False Dawn to Front Door |
| [Practical experience](./catfooding.md) | What the ecosystem's own instruments did for this work, and where they got in the way |
| Evidence | The four delegates' reports ([researcher](./evidence/squad-a-researcher.md), [curator](./evidence/squad-b-curator.md), [architect](./evidence/squad-c-architect.md), [opposed](./evidence/squad-d-opposed.md)); the two source documents ([Front Door handover](./evidence/source-front-door-handover.md), [handover from the lab of [the Architect's delegate]](./evidence/source-custodian-lab-handover.md)); an [illustrative skill draft](./evidence/receptionist-skill-draft.md); [further consumer evidence](./evidence/consumer-evidence-undertaking-i.md) relayed after the first proposal; the [commissioning disposition](./evidence/source-commissioning-disposition.md) and the [toolguide amendment](./evidence/source-toolguide-amendment.md) of [the Architect] and [the Architect's delegate]; the [toolguide inventory](./evidence/toolguide-inventory.md) |

| Marked | Means |
|---|---|
| *Observed* | Read or run at the revision given. *Observed (checked)* means the coordinating session re-read or re-ran it after a delegate reported it. |
| *Relayed* | Reported by another session or person and not checked here. |
| *Interpretation* | This research's reading. |
| *Advice* | What it suggests. [The Architect] and [the Architect's delegate] decide; changes to the reference are the Architect's. |

Capabilities are told apart as **documented**, **implemented**, **observed
in use** and **shown effective**.

Revisions: Wayfinder `b11e4bd`; `open-kitty/open-packs` at `4e4b2c2`;
`open-kitty/doc-kitty` at `006eba9`; the released `spec-kitty-cli` 4.0.0rc9
installed at `/opt/spec-kitty-cli`; `sddevelopment-be/quickstart_agent-augmented-development`
at `141d273c7e`. Core's repository was not cloned: RC9 was read as
installed.

**Method.** The squad was commissioned by `procedure:adversarial-squad-deployment`,
loaded with the released RC9 (`charter context --include`). Four delegates,
each loading its profile with `spec-kitty agent profile show` and
`spec-kitty charter context` before working: a researcher
(`researcher-robbie`, the original framework), a curator (`curator-carla`,
existing material), an architect (`architect-alphonso`, architectural fit
and delivery) and an opposed reviewer (`reviewer-renata`, the case against).
The squad was read-only, and each delegate took between two and a half and
four minutes. The coordinating session checked the consequential claims
itself (section 6).

## 2. Findings

### 2.1 The original framework (scope 1)

*Observed (checked)*, detail on the [source recovery](./source-recovery.md).

- The four files the Front Door handover names are correctly identified,
  and are bot-generated copies that lag their `doctrine/` sources; one
  carries a corrupted path.
- The context assembler is not at its documented path. It exists elsewhere,
  reads the stale copies, treats any unknown mode as minimal, fails on
  `--directives`, and its two modes differ by 17%. Documented and partly
  implemented; not observed in use; not shown effective.
- Its lasting value is a handful of principles: pointers before pasted
  guidance, consultation in proportion to risk, entering kept apart from
  resuming, read-only discovery of facilities. Its mechanisms (immutable
  precedence ranking user requests lowest, a mandatory full read with proof,
  mode aliases, a universal progress log, a two-position switch) are not
  carried forward ([design, section 9](./design.md#9-reused-and-not-reused)).
- No receptionist role existed. Orientation was a protocol every agent
  applied to itself; Bootstrap Bill fused discovery with scaffolding and
  configuration; and the framework's generated `CLAUDE.md` did not route to
  its own bootstrap protocol.

### 2.2 What exists in the ecosystem now (scope 2)

- *Observed (checked).* RC9 ships an orientation skill, `spk-start-here`
  ("Start here for Spec Kitty. Orient CLI users and supported agent-harness
  users"), with `spk-start-command-map` and `spk-start-agent-surface`. They
  orient to operating the product. None is installed at user scope in this
  container, and doc-kitty has no Claude skill root. Documented and
  implemented; not observed in use.
- *Observed (checked).* RC9's `session-start` prints nothing outside a
  `.kittify` project. Inside one, it prints a block whose dispatch route is
  triggered by phrases ("hey spec kitty") and says "ALWAYS run `spec-kitty
  dispatch` … do NOT answer directly", which is the compulsory mediation D2
  objects to.
- *Observed (checked).* In open-packs (`.kittify` at 3.2.5) session-start
  reports "(healthy)" while `profiles list` refuses the project. The health
  string is not a readiness signal.
- *Observed (checked).* `cloud-session-dispatch` is not resolvable by
  `charter context --include` outside its pack. RC9 does not vendor it, nor
  DIRECTIVE_056.
- *Observed.* Open Packs already holds the authoring standard a
  Receptionist must meet: `deployable-skill-authoring` and the
  `context-dump-skill` anti-pattern, which answer the original framework's
  minimal/full question better than the framework did. It also holds
  DIRECTIVE_053 and `op-or-mission-selection`, already paraphrased three
  times (Open Packs, RC9's block, the Cloud Kitty standing orientation),
  slightly differently.
- *Observed.* Wayfinder's own `AGENTS.md` is the best existing model of
  binding by reference: short, pinned to commits, and explicit that its
  summaries are not independent sources of authority.

### 2.3 Native delivery (scope 3)

- *Observed (checked).* RC9 installs pack skills "project-root only (ADR
  2026-09-27-1): never user-global", only where the pack is in force, and
  renders each with a preamble that calls `spec-kitty charter context`
  first. Open Packs skills exist only in `packs/internal`, "NOT shipped to
  consumers". So the Core route cannot carry a Receptionist to a session in
  `/home/user`, and authoring one as a pack component would make it depend
  on the Core it must not require.
- *Observed.* The only orientation that reaches a Cloud Kitty session
  started in `/home/user` is the user-scope standing orientation in
  `~/.claude/CLAUDE.md`. The user-scope hooks fire there and print nothing.
- *Interpretation.* A skill is pulled by description; orientation is needed
  most by an agent that does not know it needs it. A Receptionist left to
  its description repeats the phrase-trigger defect in another form. The
  trigger has to be pushed by something always loaded; the skill is the body
  behind it ([design, section 3](./design.md#3-how-it-is-triggered)).

### 2.4 Wayfinder's direction (scope 4)

- *Observed.* Nothing in the reference names orientation of a performer
  entering work, or distinguishes entering from resuming. "Orientation"
  already means other things there (a Creed's, a profile's, the
  architectural-coherence research's).
- *Interpretation.* The Receptionist is best read as a D1 authored
  operational skill: intellectual material and a native asset in one,
  mostly pointers (D2), proportionate (D4), and not a new logical
  responsibility. ADR-0007's D-3 gives the frame for absence against
  unavailability. Open Door's direction, consultation without Mission
  participation, is what a Receptionist points a performer towards; Bike
  Shed showed the remaining gap is knowing what applies to work that is not
  a Mission step.
- Questions this raises for the Architect are on the
  [design page](./design.md#8-decisions-it-leaves).

## 3. Gaps in current orientation arrangements

1. Nothing orients an agent outside a governed repository except an
   environment-specific block written by a setup script.
2. No map of the landscape: which checkouts exist, what each is for, and
   which the instrument accepts, refuses or has never initialised.
3. No honest readiness signal: "(healthy)" for a refused project.
4. Doctrine RC9 does not vendor cannot be reached by selector outside its
   pack, and RC9 refuses that pack's own repository.
5. Entering and resuming are not distinguished anywhere current.
6. Decision boundaries are spread over Wayfinder ADR-0001, the standing
   orientation, `cloud-session-dispatch` and DIRECTIVE_053.
7. The unit of work for read-only investigation and for refused
   repositories is treated differently by DIRECTIVE_053 and the standing
   orientation.
8. The shipped orientation skills are not available to Claude here.
9. The charter context a session can load is the charter of whatever
   project it stands in, which need not be the governance of its
   undertaking.

Gaps 1, 2, 5, 6 and 9 are orientation gaps a Receptionist can serve. Gaps
3, 4, 7 and 8 are for Core, provisioning and the doctrine's owners, and are
[referred](./design.md#8-decisions-it-leaves).

## 4. Undertaking I and the Dispatcher's observations

*Relayed*, from the Dispatcher, and compared where possible with what this
session saw.

| Observation | Here |
|---|---|
| The setup installs RC9 from the GitHub release index, writes a standing orientation into `~/.claude/CLAUDE.md`, installs RC9's hooks at user scope | *Observed:* all three present in this container; RC9 at `/opt/spec-kitty-cli`, linked from `/usr/local/bin` |
| RC9 was shadowed on PATH by a development build reporting rc10 | *Observed:* not present here; one `spec-kitty` on PATH |
| An editable development install was offered as recovery (now removed) | Not seen here |
| Nothing installed RC9's hooks; orientation was phrase-triggered | Hooks now installed at user scope; *observed* they print nothing in `/home/user` |
| Sessions start in `/home/user`, where session-start prints nothing and `profiles list` fails | *Observed:* this session started there too; `profiles list` there fails with a traceback |
| RC9 refuses open-packs' metadata (3.2.5; needs 3.2.7 or later); Wayfinder has no `.kittify` | *Observed* both |
| RC9's supported upgrade from 3.2.5 depends on PyPI, which a GitHub-only consumer cannot follow | *Observed:* the refusal names `spec-kitty-cli==3.2.7`; the dependency claim is *relayed* |
| The fresh qualification session received the orientation, used RC9, chose a governed Op, fell back to ad hoc on the refusal, and consulted no profiles, charter context or Wayfinder | *Relayed* |
| The Dispatcher named no unit of work and used no Ops or Missions all day before correction | *Relayed* |

*Interpretation.* Cloud Kitty's arrangements already carry most of the
Lab's general arrangements (section 2 of its handover), and its standing
orientation already warns about the starting folder. The Lab's two
corrected defects (a hard-coded path; read-only work skipping an Op) have
Cloud Kitty analogues (the rc10 shadowing; the refused Op). False Dawn's
findings are not taken to apply to Cloud Kitty. What both environments show
is that presence of orientation text does not produce the full behaviour:
Undertaking I's session had the block and consulted none of the guidance it
named.

### A related record

While this research was in review, a record of the standing orientation
itself landed: [Standing orientation for cloud sessions](../standing-orientation-2026-12/README.md),
by another session. It describes the environment arrangement this research
treats as the incumbent: the released CLI, its hooks and a standing
orientation loaded into every session, carrying how to start while a
commission carries what the work is for. That is the baseline the
Receptionist would have to beat ([design, section 7](./design.md#7-qualification)).
The two records were written independently and were not reconciled
here.

### Further consumer evidence, relayed after the first proposal

At the Operator's request the Dispatcher relayed further observations from
Undertaking I, kept as
[evidence](./evidence/consumer-evidence-undertaking-i.md). The letters are
the evidence page's, and the disposition table below uses them.

- **A. A failed open-packs upgrade**, three findings: the release index
  cannot satisfy an index-only install of 3.2.7 or RC9; open-packs'
  metadata and tool surfaces are inconsistent with its stamp; and 3.2.7
  stamped the project after its own upgrade exited with an error.
- **B. A governed Op run on RC9 in doc-kitty:** charter catalogue-miss
  warnings and the incomplete policy summary; an older model identifier in
  advisory routing; and closing the Op committed its record unasked, left
  its evidence untracked and stored an evidence path that resolves only in
  the session's scratch space.
- **C. The Operator's own observation:** a fresh Lander session on the
  corrected environment did not use the existing landing skill, guidance or
  squad procedure until told to, and hand-rolled a landing script. Its
  commission had retyped the rules inline and named nothing to load.

By the Operator's direction, the upgrade and distribution matters are
**referred findings, not design scope**, and no compatibility mechanism is
proposed. Where items bear on the design, their dispositions are below.

### The commissioning disposition

[The Architect] and [the Architect's delegate] then amended the commission
with a disposition, "commission the undertaking, not the operating manual"
([kept as evidence](./evidence/source-commissioning-disposition.md)). It
takes the Lander incident as further evidence of intellectual capital
failing to reach the performer, without asserting that the principle would
have prevented it. This research takes it up as the **commissioning
counterpart** of the Receptionist: the same aim from the commissioner's
end, kept a separate responsibility, with no consultation receipts and no
enforcement ([design, section 10](./design.md#10-commissioning-the-counterpart)).
The qualification approach now varies the commission as well
([design, section 7](./design.md#7-qualification)), and the principle is
added as Candidate guidance to
[Delegating to specialists](../../handbook/delegating-to-specialists.md).

## 5. Disposition of the squad's findings

Every finding has one disposition, per the procedure. *Accepted*: valid,
and this research changed accordingly. *Changed*: resolved another way.
*Deferred*: valid, and left with a rationale.

| Finding (delegate) | Disposition | Where |
|---|---|---|
| Cited files are stale generated copies; one corrupted (researcher) | Accepted | [Source recovery, 1](./source-recovery.md#1-what-source-document-1-said-and-what-checking-found) |
| Assembler path dead; tool partly broken; not used; not shown effective (researcher) | Accepted | [Source recovery, 2](./source-recovery.md#2-the-assembler-qualified) |
| Immutable hierarchy and mandatory full read contradict the small-footprint path (researcher) | Accepted | [Design, 9](./design.md#9-reused-and-not-reused) |
| Runtime sheet's pointer-first, risk-proportionate principle is the strongest reusable idea (researcher) | Accepted | [Design, 4](./design.md#4-structure) |
| Logging conditional and universal at once; do not carry (researcher) | Accepted | [Design, 9](./design.md#9-reused-and-not-reused) |
| Bill fuses discovery and provisioning; split (researcher, opposed) | Accepted | [Design, 2](./design.md#2-boundaries) |
| Session-start silent outside `.kittify` (curator, opposed) | Deferred: valid, a reach defect for Core; referred, not fixed by the design | [Design, 8](./design.md#8-decisions-it-leaves) |
| "(healthy)" for a refused project (curator) | Accepted; the design checks by running a command; referred to Core | [Design, 6](./design.md#6-consumer-journeys) |
| Unvendored doctrine unreachable by selector (curator) | Accepted; pointers by repository and revision | [Design, 4](./design.md#4-structure) |
| The standing orientation is the precursor; absorb its pointers (curator, architect) | Changed: framed as a question for Cloud Kitty's setup, since shrinking it is provisioning | [Design, 3](./design.md#3-how-it-is-triggered) and question 5 |
| The standing orientation is the baseline to beat (opposed) | Accepted | [Design, 7](./design.md#7-qualification) |
| Skill-authoring styleguide and context-dump anti-pattern as the standard (curator) | Accepted | [Design, 9](./design.md#9-reused-and-not-reused) |
| `spk-start-here` exists and is unused; explain why a second skill would reach (opposed, architect, curator) | Accepted: the answer is the pushed entry line; relationship left open | [Design, 3](./design.md#3-how-it-is-triggered) and question 4 |
| Description-triggered skill repeats the phrase-trigger defect (opposed) | Accepted | [Design, 3](./design.md#3-how-it-is-triggered) |
| Carry no versions, paths or syntax; declare omissions (opposed) | Accepted | [Design, 4](./design.md#4-structure) |
| Open Packs reaches harnesses only through Core; author native, outside `internal` (opposed, architect, curator) | Accepted, conditional on a decision | [Design, 5](./design.md#5-home-and-delivery) and question 3 |
| Qualification by behaviour with three arms and declared confounders (opposed) | Accepted | [Design, 7](./design.md#7-qualification) |
| Scope-creep risks into provisioning, adjudication, coordination, rehydration, a mandatory regime (opposed, architect) | Accepted | [Design, 2](./design.md#2-boundaries) |
| Not a new logical responsibility; a D1 skill (architect) | Accepted as interpretation; put to the Architect | [Design, 1](./design.md#1-responsibility) and question 1 |
| Entering against resuming unrecorded in Wayfinder (architect) | Deferred: the Architect's call | Question 2 |
| `dispatch` creates `.kittify`; state the side effect (architect) | Accepted | [Design, 2](./design.md#2-boundaries) |
| Pilot as first walk of X-81/X-82 (architect) | Deferred: the Architect's call | Question 7 |
| DIRECTIVE_053 against the standing orientation on read-only work (curator) | Deferred to the doctrine's owners | Question 6 |
| "Orientation" overloaded; define it (opposed, architect) | Deferred: the Architect's call | Question 1 |
| `onboard-external-agent-to-pack` is a false friend (curator) | Accepted | [Design, 9](./design.md#9-reused-and-not-reused) |
| `packs/README.md` layout omits `skills/` (architect) | Deferred: an Open Packs documentation matter, outside this commission | Not tracked here: for open-packs' maintainers; noted in this table only |
| #8331 and [the Architect]'s ruling on doctrine placement not found in the repositories (curator, architect) | Accepted: both treated as relayed | [Design, 8](./design.md#8-decisions-it-leaves), question 3 |
| Charter context answered with the host project's charter, not the undertaking's (all four) | Accepted | Gap 9; [practical experience](./catfooding.md) |
| *Relayed:* the release index cannot satisfy an index-only install of 3.2.7 or RC9 (A.a) | Accepted as bearing on journey 2: an upgrade from 3.2.5 is not available to a GitHub-only consumer, and the Receptionist reports that rather than advising one. The remediation is referred | [Design, 6](./design.md#6-consumer-journeys) and question 8 |
| *Relayed:* open-packs' metadata and tool surfaces inconsistent with its stamp (A.b) | Deferred: referred to Core and to open-packs' maintainers; no design bearing beyond "check readiness by running a command" | Question 8 |
| *Relayed:* a version stamped despite a failed migration (A.c) | Accepted as bearing on the design: a version stamp is no more a readiness signal than a health string | [Design, 4](./design.md#absence-and-unavailability) and question 8 |
| *Relayed:* charter catalogue-miss warnings and incomplete policy summary in a governed Op (B) | Accepted: corroborates gap 9 from a separate session | Gap 9; [design, journey 5](./design.md#6-consumer-journeys) |
| *Relayed:* closing an Op commits its record unasked, leaves evidence untracked, stores an unresolvable evidence path (B) | Accepted as a side effect the Receptionist names alongside `dispatch`'s; the defects are referred | [Design, 2](./design.md#2-boundaries) and question 8 |
| *Relayed:* advisory routing names an older model identifier (B) | Deferred: referred to Core; not an orientation matter | Question 8 |
| *Relayed:* a Lander with the standing orientation and a commission did not find the existing guidance for its task (C) | Accepted: the Receptionist's guidance question now asks for existing operational guidance for the task's kind before a performer builds its own | [Design, 1](./design.md#1-responsibility); [skill draft](./evidence/receptionist-skill-draft.md) |
| *Relayed:* the commission retyped rules inline instead of pointing (C) | Changed: answered by the commissioning disposition of [the Architect] and [the Architect's delegate] ("commission the undertaking, not the operating manual"), taken up as the commissioning counterpart of the Receptionist and as Candidate guidance for dispatchers; not a Receptionist responsibility | [Design, 10](./design.md#10-commissioning-the-counterpart); [Delegating to specialists](../../handbook/delegating-to-specialists.md) |

### The toolguide amendment

[The Architect] and [the Architect's delegate] then asked that existing
toolguides be recovered before anything new is authored, and that the design
use the existing artefact vocabulary
([kept as evidence](./evidence/source-toolguide-amendment.md)). A curator
delegate inventoried toolguides, product documentation, native skills and
historical material ([inventory](./evidence/toolguide-inventory.md)). In
short: of 28 toolguides, none covers acquiring, installing or upgrading an
ecosystem instrument; that knowledge sits in about ten places of product
documentation and RC9's own hints, which disagree and are partly wrong as
observed. The design now names what it points to by artefact kind, treats
toolguides as plain files readable without Charter or an instrument, and
records the consolidation of a toolguide per instrument as advice to the
instruments' owners, not authored here
([design, section 11](./design.md#11-artefact-kinds-and-toolguides)).

### Architecture and independent review before landing

As the commissioning disposition asked, two delegates reviewed the
contribution as it stood after the disposition was taken up and **before
the toolguide amendment** (folded at `63fa17c`; they did not see design
section 11, the inventory or question 9): an architecture review
(`architect-alphonso`) and an independent review (`reviewer-renata`), each
loading its own profile and the review guidance through the instrument.
Both returned "land with changes" and found no structural objection. Their
findings and what was done with them:

| Finding (reviewer) | Disposition | Where |
|---|---|---|
| The new commissioning habit did not reconcile with D4: pointing must not strip obligations (architecture) | Accepted | [Design, 10](./design.md#10-commissioning-the-counterpart); [Delegating to specialists](../../handbook/delegating-to-specialists.md) |
| The skill draft's mandated orientation note was a readiness declaration in another form (both) | Accepted: now an optional working aid, not a deliverable | [Skill draft](./evidence/receptionist-skill-draft.md); [design, 4](./design.md#4-structure) |
| The skill draft carried Cloud Kitty facts as universal rules (both) | Accepted: replaced by pointers to the environment's and repository's own statements | [Skill draft](./evidence/receptionist-skill-draft.md) |
| The skill draft paraphrased DIRECTIVE_053 a fourth time (architecture) | Accepted: now a pointer | [Skill draft](./evidence/receptionist-skill-draft.md) |
| "No command syntax" overstated (architecture) | Accepted: qualified to the probes the questions need | [Design, 4](./design.md#4-structure) |
| The absence/unavailability table extends D-3 by analogy (architecture) | Accepted: marked *Interpretation* | [Design, 4](./design.md#absence-and-unavailability) |
| "Justified" overstated what the evidence supports; the entry line carries the risk the evidence shows (independent) | Accepted | Short answer |
| The cheapest competitor, a pointing commission without the skill, was not clearly a cell of the trial (independent) | Accepted | [Design, 7](./design.md#7-qualification) |
| Rows marked Accepted that were only referred; an untracked deferral (independent) | Accepted: relabelled | Section 5 |
| The handbook note could be read as approval; overlap with "delegate outcomes" (independent) | Accepted: "not ratified by the Architect" added, and the difference stated | [Delegating to specialists](../../handbook/delegating-to-specialists.md) |
| A relayed claim unlabelled; a quotation without its location (independent) | Accepted | [Design, 8 and 9](./design.md#8-decisions-it-leaves) |
| Proportionality: a long record for a thin skill (independent, for information) | No change: the record follows Wayfinder's research practice; the skill itself stays thin | — |

The two reviewers are delegates of this session, of the same model family;
their agreement is not independent corroboration.

### The combined review after the toolguide amendment

After the toolguide work, as the second amendment asked, one combined
round covered both amendments: an architectural assessment
(`architect-alphonso`) and an adversarial review (`reviewer-renata`).
"Independent" and "adversarial" are the amendments' words. In practice both
were delegates briefed by this session with the objective, authority and
sources. Each loaded its own profile and guidance through the instrument,
worked read-only, and took about twenty minutes. Both returned "land with
changes", found no structural objection, and found the earlier round's
fixes sound but, in two places, incomplete.

| Finding (reviewer) | Disposition | Where |
|---|---|---|
| The upgrade-floor page was named wrong at the wrong step; step 3, not step 1 (adversarial) | Accepted: corrected after checking the page | [Design, 11](./design.md#11-artefact-kinds-and-toolguides) |
| "The correct route does not exist yet" overstated: the `pip`/`pipx` route with the index resolves, unproven end to end (adversarial) | Accepted: restated; the case for not authoring rests on scope and ownership | [Design, 11](./design.md#11-artefact-kinds-and-toolguides) and question 9 |
| "Consolidate into a toolguide" would add an eleventh copy and fixed the home in advice (architectural) | Accepted: one authoritative source per instrument, others point to it; its home left to question 9 | [Design, 11](./design.md#11-artefact-kinds-and-toolguides) |
| The handbook's must-not-miss exception was unbounded, and stated a reading of D4 as fact (adversarial) | Accepted: narrowed to stating the obligation briefly with its source and pointing to its procedure; the D4 reading marked as this research's interpretation | [Delegating to specialists](../../handbook/delegating-to-specialists.md); [design, 10](./design.md#10-commissioning-the-counterpart) |
| "All but one toolguide concerns third-party tools" overstated (adversarial) | Accepted | [Design, 11](./design.md#11-artefact-kinds-and-toolguides) |
| The kinds table attributed to Charter's glossary what is the amendment's wording (architectural) | Accepted | [Design, 11](./design.md#11-artefact-kinds-and-toolguides) |
| The record implied the first review round covered the toolguide work (architectural) | Accepted: the first round is dated before it | Section above |
| Counts stale: delegates, sources, decisions (both) | Accepted | This page; [research index](../README.md); changelog |
| The skill draft did not say install guidance is known to diverge (architectural) | Accepted: one line in its references, not its body | [Skill draft](./evidence/receptionist-skill-draft.md) |
| Section 10 restated the disposition's list a third time (architectural) | Accepted: it points instead | [Design, 10](./design.md#10-commissioning-the-counterpart) |
| Reviews recorded as labels, and the editorial pass not recorded (both) | Accepted: described above; the editorial pass is recorded next | Below |

### The editorial pass

A writer delegate (`comms-cleo`, loading its profile and the writing pack's
`plain-language` and `ai-writing-tells` styleguides itself) edited this
page, the design, the source recovery, the practical-experience page, the
changelog entry and the new handbook habit. It changed wording and
structure only: no heading, quotation, source reference, status or
description changed, and nothing under `evidence/` was touched. It fixed
one broken anchor. It flagged four points; the coordinating session
resolved them as follows. A sentence in design section 10 claimed one
change where there was none: reworded to say the disposition changes
nothing in the Receptionist itself. The two review rounds use different
words for the same roles: kept, because the amendments do, and explained
above. The source recovery's capability labels now match this page while
the delegate's evidence keeps its own: kept, as evidence is verbatim.
Anchors in the research folder are not checked by the repository's
validation: checked once by the coordinating session before landing.

### Realisation and qualification, 18 December 2026

After #72 landed, [the Architect] and [the Architect's delegate] kept
Front Door open for its remaining objectives: publishing independently
consumable material, a candidate realisation and behavioural
qualification. Two things followed, both drafts or evidence, not
decisions.

- **Published as a draft.** Three procedures in Open Packs' `foundation`
  pack, in open-kitty/open-packs pull request 425:
  `orient-on-entering-work`, `rehydrate-an-undertaking` and
  `commission-by-reference`. They are recovered from the original
  framework and this research, add no directive, scope themselves by
  their entry conditions and ask for no record of being followed. Unit of
  work: ad hoc under Open Packs' contribution practice, because RC9 refuses
  that repository.
- **Trials.** Five fresh sessions: inline against reference-directed
  commissioning, a bare entry with and without the Receptionist, and one
  rehydration ([record](./evidence/trials-2026-12-18.md)). On one small
  task: the reference-directed commission served at least as well as
  inline rules, with less friction; the Receptionist added orientation
  habits at no visible cost but did not change the answer, so it reads as
  an optional aid rather than a requirement, pending the further trial in
  the Architect's answer 4; rehydration from records
  worked and found that the nine decisions of design section 8 had not
  reached the worklist. They are now
  [referred there](../../plans/open-decisions.md#referred-by-operation-front-door-on-17-december-2026),
  those that concern the reference.
- **Answers of 18 December 2026.** The Architect answered five follow-up
  questions ([source record](../../context/architect-answers-2026-12-18-front-door.md)):
  the commissioning principle reflects the Architect's intended direction,
  with its rationale in Wayfinder and its operational guidance in Open
  Packs; one further bounded trial of orientation for a fresh contributor
  without a knowledgeable commissioner, concluding without a Receptionist
  if the standing orientation and existing material suffice.
- **Concluded, 19 December 2026.** The further trial
  ([record](./evidence/trial-e-2026-12-19.md)) gave a fresh contributor an
  objective (draft an install-and-upgrade toolguide for `spec-kitty`)
  with no commissioner and no pointers. With the standing orientation
  only, it found Core's current installation documentation, checked it
  first-hand, kept within the repository's practice, named what it could
  not do and asked the one decision that was not its own. No need for a
  Receptionist was demonstrated, and on the operator's confirmation in the
  recording session the investigation concludes **without introducing a
  Receptionist skill**. The design's Receptionist sections stand as
  research, not as a proposal; the procedures in open-packs pull
  request 425 and the commissioning principle are unaffected.

  **Rationale.** The guarantee Front Door served is that a contributor can
  orient itself. Across both trial rounds the existing arrangements served
  it: the standing orientation, commissioning by reference, the
  procedures and the discoverable product and pack documentation.
  Introducing no further mechanism is therefore a successful outcome of
  the investigation, not a deferral, in the operator's words "a
  legitimate successful outcome". The limits stand: one session per arm,
  the same model family throughout, product documentation as the
  authority in the last trial, and whether a fresh contributor finds
  Wayfinder unprompted untested.

  **Not part of Front Door.** Qualifying a fresh dispatcher (a
  coordinating session that commissions others) is a separate follow-up
  experiment. Front Door does not stay open for it.

## 6. What the coordinating session checked itself

Re-read or re-run after the delegates reported:

- the absence of `spk-start-here` from every Claude skill root here, and
  its text;
- the `packs/internal` "NOT shipped" statement;
- the project-only pack-skill rule and the charter-context preamble in
  RC9's source;
- the phrase-triggered block and its "ALWAYS run dispatch";
- Wayfinder's "neither rigid inheritance nor last-writer-wins is presumed";
- in the original framework: the four blob identities, the stale copies,
  the corrupted line, the old and new assembler paths and the immutable
  hierarchy;
- session-start and `profiles list` in open-packs;
- the unresolvable `cloud-session-dispatch` selector.

Everything else on the delegates' pages is their reading.

## 7. Limits

- **One coordinating session, one model family.** The delegates were briefed
  by the session that synthesised them; their agreement is not independent
  corroboration. The opposed lens was briefed to oppose, which is not the
  same as an independent critic.
- **Static reading, mostly.** Commands were run where noted. No skill was
  installed, and the candidate design has not been exercised in any
  session. Nothing here shows that a Receptionist would change behaviour.
- **Claude Code's skill and hook behaviour** is stated as documented
  capability, not re-verified against the vendor's documentation.
- **Core was read as installed**, not at a repository revision; its ADRs
  are cited as RC9's source cites them.
- **False Dawn was not read**; Undertaking I's session transcript was not
  read. Both are known through relays.
- **The briefs oriented the delegates.** The research cannot use its own
  delegates as evidence of what an unoriented agent would do.
