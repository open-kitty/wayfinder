---
title: Open decisions
description: The consequential architectural decisions still open, the Candidate answers recorded for them, what the design does not yet answer and what is left to solution design.
doc_status: draft
updated: 2027-01-02T00:00:00Z
type: Plan
kind: Planning
tags: [decisions, questions, proposal]
related:
  - context/architect-disposition-2027-01-02-ecosystem-field-study
  - context/architect-ruling-2026-12-26-events-full-cut
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - context/architect-disposition-2026-12-11-hidden-treasure
  - context/architect-direction-2026-12-11-clear-deck
  - context/architect-disposition-2026-12-11-clear-deck
  - context/architect-answers-2026-12-12-first-assembly
  - context/architect-direction-2026-12-12-sense-making-and-charter-boundary
  - context/architect-direction-2026-12-14-cartographers-compass
  - context/architect-direction-2026-12-16-operation-native-kitty
  - context/architect-disposition-2026-12-16-native-kitty
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition
  - context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers
  - context/architect-ruling-2026-12-18-installer-placement
  - adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary
  - context/architect-handover-2026-12-21-keystone-consolidated
  - context/architect-rulings-2026-12-21-keystone-gaps
  - context/architect-answers-2026-12-21-keystone-reconciliation
  - context/architect-disposition-2026-12-22-crossroads
  - context/architect-answers-2026-12-28-landing-and-approval
  - context/architect-decisions-2026-12-28-required-review-and-merge-authority
  - context/architect-disposition-2026-12-30-execution-service
  - context/architect-rulings-2026-12-25-events-ledger-and-write-route
  - context/architect-disposition-2026-12-25-events-402-undertaking-progression
  - context/architect-rulings-2026-12-25-events-reads-and-storage-boundary
  - context/architect-rulings-2026-12-25-events-persistence-and-continuity
  - context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence
  - context/architect-rulings-2026-12-25-events-write-contract
  - context/operator-evaluation-2026-12-25-ecosystem-curation
  - context/operator-decisions-2026-12-25-orchestrator-api-withdrawal
sidebar:
  order: 2
---

# Open decisions

*Plan.*

The consequential architectural decisions that are still open. This is the
one worklist: another page that lists an open question links here rather
than keeping its own. Each entry says what has to be decided, the credible
alternatives and what depends on it. Where part of a matter is settled,
the entry says what is **Decided** first and then what is not.
Matters a component decides in its own records are named where they
arise and are not tracked here.

Where to look: open questions for the Architect are under
[raised by the records of 16 to 19 December 2026](#raised-by-the-records-of-16-to-19-december-2026),
[raised on 20 December 2026](#raised-on-20-december-2026),
[raised on 22 December 2026](#raised-on-22-december-2026),
[raised on 23 December 2026](#raised-on-23-december-2026),
[raised on 24 December 2026](#raised-on-24-december-2026) (resolved the same day),
[raised on 25 December 2026](#raised-on-25-december-2026),
[raised on 28 December 2026](#raised-on-28-december-2026),
[raised on 30 December 2026](#raised-on-30-december-2026),
[Candidate answer recorded](#candidate-answer-recorded),
[can wait for solution design](#can-wait-for-solution-design) and the
three sections of referrals; questions set aside until a condition is
met are under [deferred](#deferred-until-a-stated-condition); decided
matters with a residue open the page, and settled ones close it. A line beginning **Recommendation**
is a recommendation and nothing more: approval belongs to the Architect
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).

What is decided is not repeated as a question. Each entry links the
architecture page that states the direction it builds on, and holds only
what that direction leaves open.

The reference carries a constructive design, written as Candidate; the
entries are read against it. Design choices that need no architectural
decision first are listed [apart](#left-to-solution-design). No open
decision holds up remediation or release work, and nothing here proposes a
cutover: intended architectural authority is not current operational
authority.

*Since 21 December 2026.* The
[consolidated Keystone handover](../context/architect-handover-2026-12-21-keystone-consolidated.md),
the [rulings A to C](../context/architect-rulings-2026-12-21-keystone-gaps.md)
and the [answers](../context/architect-answers-2026-12-21-keystone-reconciliation.md)
of that day, each confirmed first-hand, decide several entries here in
whole or in part. Each affected entry carries a dated note, and keeps
its earlier text or says where it is. Later the same day, the
[rulings on definition continuity, execution trust and API semantics](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md),
confirmed first-hand, decide three more entries in direction: work in
flight, executable assets and incomplete governance. Their notes say
what is left, and whether it is a realisation choice or a question for
the Architect.

## Decided in direction, with a residue for solution design

### Refusal, lapse and concurrent attempts

**Decided**
([answers of 12 December 2026](../context/architect-answers-2026-12-12-first-assembly.md#2-silence-takeover-and-exclusivity)):
the five rules stated on
[silence, takeover and exclusivity](../architecture/domain/work-packages-and-execution.md#silence-takeover-and-exclusivity).

**Left open.** What holds when a binding constraint was never conveyed,
when a referral is never answered, or when a delegation is exceeded. How
work that cannot be repeated is protected where no arrangement can enforce
exclusivity: no record prevents an irreversible act in the world.

The answer settles the entry as put; these residues fall outside the five
rules.

Sources: UK-36, UK-63, UK-66, UK-32, UK-60; DA-20.

### Custody, the operational record and the Coordination destination

**Decided**
([disposition](../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.3): custody remains seated within the
[work context](../architecture/domain/work-context.md). Custody of
contributions and results is distinct from the recording and preservation of
operational facts. They are distinct logical responsibilities and need
not be separate domains, bounded contexts, deployed services or storage
mechanisms.

#### A home for custody of results and the operational record

This earlier entry is merged here. Where custody is seated is Decided
above; who holds the Coordination destination's records follows.

**Decision required, in part.** Who holds the records of the Coordination
destination. *Since 25 December 2026* Events keeps the operational facts it
records
([rulings](../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md#2-confirmed-reading-and-immediate-boundary));
and custody holds an Undertaking's authored documents
([answers of 28 December](../context/architect-answers-2026-12-28-left-luggage.md)).
What is left is the rest of the Coordination role
([Q9 of Operation Left Luggage](#questions-left-by-operation-left-luggage)),
and whether the first ruling also chooses the three-way split. The Architect's
[answer of 12 December 2026](../context/architect-answers-2026-12-12-first-assembly.md#1-custody-and-the-operational-record)
leaves the question open for the first implementation to test. Both
readings are **Candidate**. The reference writes the three-way split as the
working Candidate, with the alternative beside it. The two readings, a three-way split and custody over
all three places, are stated with their consequences on
[who keeps coordination records](../architecture/domain/information-ownership.md#who-keeps-coordination-records).
Incorporation, with three parts and three owners, is Candidate on
[incorporation in three parts](../architecture/domain/placement-and-lifetimes.md#incorporation-in-three-parts).

**What the first implementation should test.**

- Whether a question to the keeper of facts (was this entry accepted;
  does the record extend what was last accepted) is in practice a
  different question from one to the custodian of the place (is it
  reachable; may it be retired).
- Who refuses to retire a Coordination destination that pending
  operations still read, and on what knowledge.
- Who checks the record against a witness it already holds, and whether
  that check has a natural owner under each reading.
- Whether the keeper of facts needs to judge whether an entry is
  admissible, and which reading places that judgement more naturally.
- In a separated arrangement, who supplies the record's witness once the
  record no longer inherits the product's history.
- Which reading leaves fewer facts with two claimed keepers.

**Depends on it.** The custody and operational-record rows of the
responsibilities; who keeps each fact; who provides history integrity;
continued availability of a Coordination destination.

Sources: UK-67, UK-15, UK-56, UK-30, UK-69, UK-18; D-16; Hidden Treasure
F-05, F-06.

### Who holds the legality of a change of standing

**Decided** ([disposition of Operation Event Horizon](../context/architect-disposition-2026-12-17-event-horizon.md),
17 December 2026). The holder is named: "Operational coordination
interprets the executable definition, determines legitimate progression
and establishes fulfilment. Events records the resulting occurrences"
(D-3), and "Events does not independently determine the legality of
Mission-specific lifecycle transitions" (D-2). (The recording session
read this as the third alternative of the earlier entry, kept at the
pinned revision named at the end of this entry; the disposition does not
name an alternative.) With it:

- A Mission Type specifies or references its Work Package lifecycle
  definitions (D-1), and no universal state vocabulary is mandated (D-4).
- An override is an authorised decision; "A Boolean force flag is not, in
  itself, evidence of authority" (D-5).
- "One source for the transition table" by generating synchronised
  copies is rejected as the direction (D-6).
- Interim remediation of the incumbent machinery may continue; "Avoid
  introducing additional lifecycle-specific rules or compensating
  machinery that would further entrench the existing responsibility
  allocation" (D-7). No release or Operation Saving Grace is interrupted.
- Core's two meanings of Mission Type, its mislabelled first step, the
  missing connection between Mission Types and lifecycle definitions, and
  the deficiencies in acquiring and interpreting definitions are referred
  to Operation Saving Grace (D-8).

**Decided further** the same day
([agreed design](../context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md),
as relayed and confirmed): options B and C of the research are adopted.
"Remove Mission-specific transition adjudication from Events." The
record's keeper "relinquishes responsibility for operational lifecycle
legality, transition guards and adjudication"; state names are "open
identifiers"; a progression fact carries "a reference to the executable
definition"; and "State vocabulary belongs to the authored lifecycle
definition", so no component owns a universal lane vocabulary. Ruled
out: generated duplicate state machines, a runtime Charter lookup by
Events, a permanent compatibility validator, a new service. The
allocation is on
[operational coordination](../architecture/domain/operational-coordination.md#transition-authority);
the future undertaking and the freeze are on the
[roadmap](./roadmap.md#8-a-future-undertaking-definition-driven-transition-execution).
Option A, confirmed on 13 December 2026 (see the end of this entry), is
therefore an interim alignment of the incumbent copies, not the
direction.

**D-1b is decided** ([rulings on executable lifecycles](../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md),
as relayed and confirmed). Operation Bring Down the House asked whether
the Work Package lifecycle is Core's code or authored material Core
executes, and ADR-0007 left it under "Not decided here". The answer:
"**Executable.** Mission Types specify or reference executable lifecycle
definitions. Operational coordination interprets them, including
transitions, guards, actions and applicable verification." ADR-0007's
text is unchanged; a pointer note was added to it on the Architect's
instruction of 17 December 2026.
With it: terminal outcomes are declared per lifecycle (ruling 3), and
Work Package decomposition is contextual (ruling 4). The representation
questions in the table below are **deferred** to the future undertaking
(ruling 5), not left for anyone to settle piecemeal.

**Still open, and consequential for the design.** The representation
questions are deferred to the future undertaking (ruling 5); none is an
obligation before it.

| Question | Why it matters | Standing |
|---|---|---|
| The representation by which a Mission Type specifies or references a Work Package lifecycle | Nothing can be definition-driven until it exists. "Establish the appropriate contract representation with Charter and Open Packs" | Open. Relayed as in hand in Open Packs issue 412, with Charter items L-1 to L-7 proposed for Charter's own records ([as relayed](../context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md#3-the-charter-items-as-relayed)). *Since:* Charter's ADR-0089, "The mission type references its work-package lifecycle", reads Accepted on 18 December 2026, with its questions 3 to 5 left open (evidence: `open-kitty/spec-kitty-charter` `docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md` at `956ec7184b`). What remains is the Open Packs side (issue 412, not verified here) and those three questions. *Since 25 December 2026* Charter serves a Mission Type's lifecycle and guards ([evidence](../architecture/observed-implementation.md#definition-supply-and-consumption-after-saving-grace)) |
| Where record-level continuity ends and lifecycle legality begins | Today's reducers do both: they compare `from` with what is held, and they also apply review-rollback and approval rules by state name. The first is the record's; the second is not | **Decided**, as a principle, on 18 December 2026 ([direction](../context/architect-direction-2026-12-18-event-horizon-reconciliation.md), as relayed and confirmed): "A → B" then "C → D" "is inconsistent unless an intervening transition establishes C", and detecting that is the record's; whether either move is permitted is coordination's ([legality and the consistency of the record](../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record)). How the reducers of that day are divided no longer needs an answer: the Python Events package that held them is retired with Events 13 ([ruling of 26 December 2026](../context/architect-ruling-2026-12-26-events-full-cut.md)) |
| Record-level semantics for missing predecessors, duplicates, competing writes and historical recovery | "Distinguish established event order from delivery order. Missing predecessors, duplicate events, competing writes and historical recovery require appropriate record-level semantics." Reported: "Fully strict continuity changed 50 work packages and requires additional design decisions"; one package replay case, "a migration-seed authority case", "requires investigation of its intended guarantee"; "Historical forced repairs and migration seeds remain provisionally supported" | Open, narrowed on 25 December 2026: the ledger keeps record-level continuity, idempotency and concurrency checks, state-valued from/to, with previous-event preconditions only where a real consumer requires them, and reports inconsistencies without adjudicating them ([write port](#the-events-write-port-and-cores-append-module)). Added 18 December 2026; questions each answer must face are on [operational history](../architecture/domain/decisions-and-operational-history.md#legality-and-the-consistency-of-the-record). Whether an override written as a `force` flag keeps standing beyond the provisional support is tied to the override representation below |
| The representation of a progression fact, of an override and of a refusal | "The precise event representation … remain[s] design work". An override must carry attribution, authority, scope, rationale and evidence | *Since 25 December 2026*, the progression fact is **decided in direction**, at every scope ([disposition of Events 402](../context/architect-disposition-2026-12-25-events-402-undertaking-progression.md), B and D): "Record the source, destination and triggering event of an actual transition, together with attribution and applicable definition provenance" (B2); "Distinguish step issuance, progression, reaching the end, acceptance, fulfilment and outcome. None automatically implies the others"; an authored backward transition or reopening "is ordinary lifecycle progression" (D4). The exact shape is solution design. **Still deferred:** exceptional overrides, "a separate concern" (D4). **Still open:** a refusal. And see [the definition a row carries](#the-definition-a-row-carries) |
| Projection semantics for readers that do not know a lifecycle | No universal vocabulary is mandated, yet "completion, acceptance and cancellation may remain meaningful". How a reader learns them is unstated | Open, narrowed on 18 December 2026: a reader, such as a community-built interface, may learn "meaningful lifecycle and state descriptions" from Charter directly, and without Charter it can still read the record ([an interface built on the record and Charter](../architecture/logical-architecture.md#an-interface-built-on-the-record-and-charter)). What a definition must say about its states for that to work is, *Candidate*, Charter's and Open Packs' contract |
| Concurrency and delivery | Named as design work | Open |
| When the incumbent machinery and the coordinating software's call to the event package's validator are retired, and how existing logs and readers are carried over | "Do not silently rewrite history" | Open; the future undertaking's. *Since 26 December 2026* ([ruling on the full cut](../context/architect-ruling-2026-12-26-events-full-cut.md)): the Python Events domain package, with its reducers, is retired in Events 13.0.0, with no transitional wheel, and the relocation of the status fold into Core is rejected. No adapters or migration machinery, and history is preserved "without preserving its authority over the contemporary implementation" (confirmed through Events' ADR-0011) |
| Which proposed Events work is frozen, and where each underlying need belongs | Disposition 5 asks for a classification by need | Open; not Wayfinder's to do alone. For Events pull request 331 the direction of 18 December 2026 gives the interim shape: the rollback exemption removed, D3 and D4 withdrawn, the same removal in both Java folds ([observed implementation](../architecture/observed-implementation.md#transition-authority-incumbent-and-interim)) |
| The exact rejection-edge semantics left open on 13 December | Now a property of one lifecycle definition, not of the record | Open, and re-homed |
| How diverging records of progression are reconciled | A forced rejection can today set aside a concurrent approval without trace | **Deferred** until Core adopts Events 13; see [reconciling diverging records of progression](#reconciling-diverging-records-of-progression) |

Nothing here authorises implementation, a release or Events integration.
Extracting state-transition management from Core is not a question
waiting: the agreed design says only that "Should we subsequently decide
to extract state-transition management from Core, a dedicated
operational module is the preferred direction. This is not a commission
to introduce another deployable service."
*Since 21 December 2026*, Keystone D8 qualifies that preference
(**Decided**, [consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md),
confirmed first-hand): "If a separate transition management capability
is later useful, consider it on its own merits"
([definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution)).
*Since 30 December 2026* a persistent operational execution service is the
intended direction; what it leaves open is
[below](#the-execution-service-what-the-direction-leaves-to-design).

The direction is gathered in the proposed
[ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md),
which is not accepted.

The entry as it stood before the disposition, with the question put
(which responsibility owns the rule), its three alternatives, the
recommendation and the Architect's confirmation of 13 December 2026
([source record](../context/architect-confirmation-2026-12-13-option-a.md)),
is kept for its reasoning at
[revision `ee2beb5`](https://github.com/open-kitty/wayfinder/blob/ee2beb5d8a7db42dfc4526f06f3bcbb338e1973e/docs/plans/open-decisions.md#who-holds-the-legality-of-a-change-of-standing).
The disposition above answers it.

Sources: the
[reconciliation of the Evolutionary Bridge research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/evolutionary-bridge-2026-12/reconciliation.md),
sections A and F, with its limits; Core issue 8177.

### Establishment by interview and synthesis

**Decided** ([G-11 dispositions of 20 December 2026](../context/architect-disposition-2026-12-20-g11.md),
as relayed; Q1 to Q5). The quoted words are the dispositions'.

- **Purpose (Q1).** "Enable people and teams to discover, develop,
  challenge, articulate and establish their intended ways of working in
  an informed manner", using existing intellectual material and authoring
  more "without requiring expertise in the underlying governance
  representation". "An interview is an instrument, not a domain
  concept." The capability "is not restricted to inexperienced teams or
  initial establishment".
- **Responsibilities (Q2).** R-6 is split into four: authoring reusable
  intellectual material ("Open Packs and other authors"); facilitating
  elicitation, discussion and interpretation ("any suitable human, agent
  or application"); authorising adoption ("the contextually appropriate
  governance authority"); and supporting establishment, deterministic
  resolution and distribution of established governance ("Charter").
  "No exclusive ownership of elicitation is assigned to Core or another
  component."
- **Retention (Q3).** Charter retains established governance and what is
  needed to understand and resolve it; rationale and authored material
  stay in their natural homes. Complete conversations, exhaustive answer
  or provenance ledgers, duplicated decisions and additional bookkeeping
  are not mandated. The distinction between supplied information,
  interpretation, recommendation and authorised adoption is kept, and
  material intended for adoption is not silently discarded.
- **Authority (Q4).** "Authority is contextual." No universal approval
  ritual, comprehension assessment or organisational authority model in
  Charter.
- **Journeys and 4.0.0 (Q5).** The instruments are "potentially
  complementary", not alternatives. "G-11 introduces no additional 4.0.0
  release gate."

Earlier, and still standing: the interview keeps "the intelligent,
adaptive character of the original interview design" and is not reduced
"to a fixed questionnaire"
([clarification of 12 December 2026](../context/architect-clarification-2026-12-12-ai-assisted-establishment.md),
sections 1 and 2); the incumbent implementation may be retired, and its
successor is "an intellectual authoring and decision-support capability"
([Forward Bearings](../context/architect-disposition-2026-12-20-forward-bearings.md),
section 4).

**Deferred, not open.** Where a facilitating instrument is placed: "Determine
placement when a relevant consumer need arises" (Q6). A future
Organisational domain for propagating responsibilities and decision
authority: "a deferred architectural consideration" (Q4).

**Residue outside Wayfinder.** Charter ADR-0020 and ADR-0014 D-4 are
referred to Charter's owners (Q6). Issue 40 is not ratified by this
entry (Q7); the
[research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/establishment-by-interview-2026-12/README.md),
section 9, sorts its propositions for separate assessment.

*Since 21 December 2026* (**Decided**, [consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md),
Keystone D9, confirmed first-hand). "Project-authored material is
legitimate through Charter's ordinary offering, registration and
establishment mechanisms. Manual registration and activation of
conforming independently authored material is sufficient for the
present release direction." Core's synthesiser or interview, a special
project-pack representation, compatibility translation and automated
legacy-governance migration are not 4.0.0 prerequisites; Charter #452 is
to be reconsidered against this. "The interview is an instrument, not a
domain concept."

Sources: the records above; ADR-0007, Not decided here; the
[Bring Down the House findings](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/findings.md),
D-6; the governance-responsibility-transfer research, R-6.

### The senses of "skill"

**Decided** ([answers of 19 December 2026](../context/architect-answers-2026-12-19-senses-of-skill.md)).
S1: content, governed record and native form are semantic concerns that
may coexist in one authored artefact; provenance is orthogonal and
competence is outside the classification. S2: Charter's `skill` kind is an
invocable entry point that may carry substance, refer to material, or both;
Core's unconditional "no substance of its own" rule "does not reflect the
ratified Native Kitty direction" (D1).
S3: Charter's general contract must not be restricted to Spec Kitty's
command line; describing an invocation is not executing it. **Residue for
solution design:** the Charter reconciliation of
[spec-kitty-charter#807](https://github.com/open-kitty/spec-kitty-charter/issues/807),
including the rationale for the incumbent `builtin:`/`cli:spec-kitty`
restriction, and a referral to Core on its rule. The
[research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/senses-of-skill-2026-12/README.md)
holds the evidence.

### The home and standing of the commissioning practice

**Decided** ([answers of 18 December 2026](../context/architect-answers-2026-12-18-front-door.md#3-wayfinder-79)):
the principle "commission the undertaking, not the operating manual",
agreed on 17 December 2026, "reflects the Architect's intended direction";
its architectural rationale belongs in Wayfinder, and its reusable
operational guidance in Open Packs. The rationale is kept on
[Delegating to specialists](../handbook/delegating-to-specialists.md), by
the recording session's placement. **Left open:** whether
the procedure `commission-by-reference` proposed in open-packs pull
request 425 is the right form of that guidance, which is for Open Packs'
review.

### Who starts the Charter service

**Decided** on 12 December 2026
([direction](../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md),
part 3, section 2): "The deployer should determine the service
lifecycle. Core-managed startup may remain a supported deployment
arrangement, but must not be an architectural prerequisite."

**Since.** The operator's direction of 18 December 2026 reads: "Core no
longer installs, launches or manages Charter. It consumes an available
service endpoint"
([source record](../context/architect-direction-2026-12-18-native-distribution.md)).
It directs Core's realisation. The Operator's commission of 19 December
2026 reads the matter so: "The possibility of Core-managed or
composition-managed Charter startup is deferred, not prohibited"
([commission](../context/architect-commission-2026-12-19-clear-bearings.md));
the commission decides no architectural question.

**Left for the Architect.** Whether the words of 18 December qualify
"may remain a supported deployment arrangement", or only describe what
Core does now.

**Since 19 December 2026.** The Architect's
[disposition](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md)
tells provisioning ("acquiring, installing and configuring") apart from
service operation ("providing the capabilities owned by an individual
system") and states that "No compulsory central runtime orchestrator is
implied." The [answers](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md) add that "service lifecycle management"
is not a release prerequisite for 4.0.0 (A2), and: "Do not introduce a
requirement that Core itself must launch a service before that service
may be distributed or included in a composed product offering" (A3).
*Interpretation:* none of these answers the question left above; they
make it a question about what Core may offer, not about what anything
requires.

### Reaching Charter, and keeping Events' records, from a short-lived environment

**Open**, since 29 December 2026
([clarification](../context/architect-clarifications-2026-12-29-retirement-compatibility-reachability.md#3-reachability)).
"That a service can be deployed independently does not show that every
environment can reach it, or that what it stores outlives that
environment." **Unclear**, as two separate questions:

- **Charter:** "the smallest authorised way for a performer in a
  short-lived remote environment to consult it".
- **Events:** when its records have to outlive the environment they were
  made in, and which persistence arrangement then serves.

**Why it matters:** a performer that cannot reach Charter cannot ask what
applies to its work, and records that end with the environment break the
continuity that [Events persistence](../architecture/system-context.md#events-persistence)
asks for. **Evidence** (read on 29 December 2026): Charter documents a
container arrangement, to be published beyond the local machine only behind
a proxy that ends TLS (spec-kitty-charter `docs/guides/run-in-a-container.md`
at `22dd1c1e`). The Events services accept local connections only
(spec-kitty-events at `3a1e9bb6`, `BindGuard.java`). "No hosting platform,
public exposure or topology is chosen", and no work is commissioned.

### Who owns step position

**Decided** on 25 December 2026, for the undertaking
([disposition of Events 402](../context/architect-disposition-2026-12-25-events-402-undertaking-progression.md), confirmed by the Operator and Navigator
and given first-hand; "U-1 is resolved"). The condition below was met: Core's
rebuild needs to record an undertaking's creation and step progression
without work packages, and to read them back from a fresh clone.

- The step position is a fact of the undertaking. "An undertaking has its
  own lifecycle. Where work packages exist, each has its own lifecycle."
  "Both scopes possess their own recorded progression" (A1), and "An
  undertaking's position is not derived from its work packages" (A2).
  "Undertakings without work packages are entirely legitimate" (A3).
- Its record is the undertaking's operational history, which Core writes
  and Events records. "The latest recorded destination is a factual
  projection, not a lifecycle judgement" (B1). Events "does not determine
  the appropriate position or next action".
- "A fresh clone must reconstruct its operational standing from the
  authoritative history it received. Clone-local runtime state is a
  reconstructible cache" (C2); superseded in part, see "Where" below.
  "Restarting an executor must not implicitly reset the undertaking's
  progression" (C3).
- **Where, later on 25 December:** Events owns persistence and its
  physical ledger layout; Core uses both service clients and addresses
  the Mission by identity, not by a ledger path. Mission and work package
  progression form one coherent history without mandating physical file
  merger. Continuity means recovering that authoritative history through
  the configured arrangement; clone-local portability is a property of the
  chosen arrangement, not a universal obligation. The earlier committed-file
  and Core status Git-publication ruling is superseded
  ([later ruling on persistence](../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md), sections 2–3;
  [rulings on persistence and continuity](../context/architect-rulings-2026-12-25-events-persistence-and-continuity.md), both confirmed first-hand).
  The default persistence for Events 13.0.0 is "Repository folder for now".
  The earlier source is retained as history.
- Cancellation and archival are not states an author must declare: an
  authorised operator can cancel at any point, Core effects it and Events
  records it; archival "is not undertaking progression".

The position stays the undertaking's fact, decided by Core and recorded by
Events.

**Still deferred**, as the disposition says: concurrent Mission-level
positions, "until an actual definition and consumer require them" (B3), and
the broader custody and placement decisions for other undertaking
records, which need not block this work
([the default placement of coordination records](#the-default-placement-of-coordination-records)).
Events persistence is decided in direction as above.

*The entry as it stood before, kept for its reasoning.* It was **Deferred** until Core's receiving-side investigation
([the next work](./roadmap.md#after-crossroads-the-next-work), Undertaking II)
needs a decision on it. As relayed on 22 December 2026: "Defer until actual
consumption work requires a decision. A fresh clone must not silently imply
a new undertaking history. Do not choose a storage technology by inference"
([source record](../context/architect-disposition-2026-12-22-crossroads.md),
row Q4; a direction on handling the queue, with no separate first-hand
confirmation by the Architect).

**The question kept for then.** Is the position reached in an undertaking's
steps a fact of the undertaking, of each unit of work, or of both; and so
whose record holds it? Crossroads put it as its unresolved requirement U-1
([research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/needs-and-definition-semantics.md#8-unresolved-requirements-in-one-place)).

**What was known meanwhile**, as evidence about the incumbent and not as an
answer. *Since:* this is out of date at Core `5b203a2e`, where the committed
`mission-events.jsonl` is the record and the ignored directory a cache that a
fresh clone rebuilds from it (evidence: open-kitty/spec-kitty,
[`src/runtime/next/progression_record.py`](https://github.com/open-kitty/spec-kitty/blob/5b203a2e/src/runtime/next/progression_record.py),
lines 1 to 37; not run here). After Saving Grace, a Work Package's state is in the committed
record, and the step an undertaking without Work Packages has reached is in
a directory that git ignores. A fresh clone of such an undertaking answers
that it has not started and issues its first step again; no committed work
is lost ([research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/surviving-implementation.md#36-operational-state-and-continuity)).
The one constraint the direction gives already applies: a fresh clone "must
not silently imply a new undertaking history".

**Not to be confused with** [custody and the operational record](#custody-the-operational-record-and-the-coordination-destination),
which decides custody of contributions and results, or
[the default placement of coordination records](#the-default-placement-of-coordination-records),
which is about where records are placed once it is known whose they are.

### The Events write port and Core's append module

**Decided in direction** on 25 December 2026: both questions below are
answered ([disposition of Events 402](../context/architect-disposition-2026-12-25-events-402-undertaking-progression.md), sections E and F;
[rulings and answers of the same day](../context/architect-rulings-2026-12-25-events-ledger-and-write-route.md), confirmed first-hand).

1. *The write port.* The writer decides nothing from its own rules. Events
   is "a simple ledger: ledger checks only; no state logic or calculated
   state" (ruling 1). It keeps "structural validation, identity,
   attribution, ordering, correlation, idempotency, concurrency, durable
   append, retrieval and record-level continuity checks" (E1). Asked which
   continuity check that is, the Architect answered "State-valued from/to":
   Events holds a subject's last destination and compares it with the row's
   source. A previous-event identifier or expected-tail precondition is
   legitimate where a real consumer requires it, scoped to the progression
   or resource, with no global chain (E2). Inconsistencies are reported, not
   adjudicated (E4).
   Mission-level recording goes "through the intended Events service and
   generated client once the route is available" (E3). Once a route exists,
   Core writes Mission-level rows only through it (ruling 4). The service
   with its generated client is "the default and recommended way of
   working", and "within the open kitty ecosystem, we use the client". An
   in-process binding of the same contract remains admissible, and a
   consumer of the Events service may write its own client or entry point:
   "each component / domain is useful on it's own", and "we will not stop
   them" (the Architect's answer and clarification, first-hand).
   *Later the same day* ([rulings on reads and the storage boundary](../context/architect-rulings-2026-12-25-events-reads-and-storage-boundary.md),
   confirmed first-hand): "Services only" covers reads too. Core reads
   status through the Events read service and its client, not by parsing
   `status.events.jsonl` in-process, and "A partial last line is treated as
   not yet written". This narrows "one contract, two bindings" for Core's
   reads. For `spec-kitty-events` issue 404, the storage boundary is "a
   configured root, with no git"; identity comes from the rows; and the
   lock is Events-owned and scoped to the ledger file.
   *Subsequently, 25 December* ([persistence and checkout independence](../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md), sections 1–3;
   [rulings on persistence and continuity](../context/architect-rulings-2026-12-25-events-persistence-and-continuity.md), both confirmed first-hand):
   Events owns the physical layout and persistence of its records; Core
   addresses the Mission by identity through both service clients, and both
   Events contracts address by `mission_id` in 13.0.0. The earlier
   caller-supplied ledger location and Core status Git publication are
   superseded. Keep an authorised service storage scope, identity checks,
   Events-owned locking and record integrity; no interpretation of Core's
   directory conventions, `meta.json` or Git topology. A configured
   root/state directory bounds the service's storage, not the consumer's
   checkout. A separate owned checkout is not intrinsically an invalid
   writer. No compatibility layer preserves the superseded filesystem
   conventions. "Service-backed recording does not transfer Git commit or
   publication responsibilities to Events."
   *Later the same day* ([rulings on the write contract](../context/architect-rulings-2026-12-25-events-write-contract.md), confirmed
   first-hand):
   - The service mints event ids on all routes, and a client-sent
     `event_id` is no longer accepted.
   - Every write route takes an optional idempotency key, recorded in the
     row it produced.
   - Mission-level rows extend Core's `mission_next` rows with
     `mission_id`, `definition` and from/to/event.
   - The tail check is optional, with validity by from/to continuity.
   *Since 26 December 2026* ([ruling on the full cut](../context/architect-ruling-2026-12-26-events-full-cut.md), confirmed
   first-hand): the Java services are Events' sole implementation, the
   published OpenAPI contracts are authoritative, and the Python Events domain
   package is retired. It follows that the in-process binding of "one contract,
   two bindings", and the in-process binding said above to remain admissible,
   are superseded. Generated clients are the default, and custom clients are
   still permitted. On "no state logic or calculated state", see the same
   record: "Projections, not judgement".
   *Evidence, 27 December 2026.* Events 13.0.0 carries out the cut as
   follows (`open-kitty/spec-kitty-events` at `f141778e`, the merge of #443,
   read first-hand; evidence, not intent):
   - **The Python package is deleted**, with its models, schemas,
     conformance gate, reducers, upcasters and the Java binding
     ([`COMPATIBILITY.md`](https://github.com/open-kitty/spec-kitty-events/blob/f141778e/COMPATIBILITY.md), section `13.0.0`; Events
     ADR-0011).
   - **The contracts** are three OpenAPI modules under `contracts/`:
     `mission-write`, `mission-status` and `service-launch`.
   - **One fold for both services.** The two Java services share one line
     rule and one fold (`LedgerFold`, `service/domain-model`), so the write
     service's continuity check and the read projections cannot disagree.
   - **Clients.** Each release ships a generated Python client per module.
     As relayed, Core writes its own launcher client against
     `service-launch`, which the permission for custom clients allows.
   - **Strict clients.** They refuse an unknown member of a closed form, so
     a member added to a served form waits for a major release ("Adds only
     in a major", the Operator's ruling of 26 December 2026, relayed).

   So the in-process binding has no Events realisation left: the contract
   has one realisation, the services, and their clients.
2. *The append module.* "Retire competing Core append machinery when its
   consumers have transferred and its legitimate guarantees are recovered"
   (E3). The write-side work stays with the Events owner; the session
   reports that PR 416 needs logical Mission addressing. Do not duplicate
   remediation or retain Core status commits/merge projection once the
   legitimate guarantees are recovered.

**What is left**, for solution design and not for the Architect: the
Mission-level route and its representation, from S1b's actual consumer
requirements, recovering existing event contracts first.

**Evidence of the gap**, at stated revisions; evidence, not intent. At
`spec-kitty-events` `39ec1d2`: every row kind requires `wp_id`, and
"facts about a whole undertaking are an open question"
([`COMPATIBILITY.md`](https://github.com/open-kitty/spec-kitty-events/blob/39ec1d27b4f9abeb8f1eec0d705a23ae1942c1f2/COMPATIBILITY.md),
lines 690 to 693); the write contract has no Mission-level route and states
that "The service is authoritative: it owns the lane state machine, the
guards and dependency gating"
([`contracts/mission-write/openapi.yaml`](https://github.com/open-kitty/spec-kitty-events/blob/39ec1d27b4f9abeb8f1eec0d705a23ae1942c1f2/contracts/mission-write/openapi.yaml),
line 10); and the service finds a Mission by scanning `kitty-specs/*/meta.json`
([`FilesystemMissionCatalog.java`](https://github.com/open-kitty/spec-kitty-events/blob/39ec1d27b4f9abeb8f1eec0d705a23ae1942c1f2/service/command-cli/src/main/java/org/speckitty/commandcli/adapter/out/mission/FilesystemMissionCatalog.java),
lines 39 to 53). At #387's head `200b321`, the routes include
`operational-facts`, but every request still needs a work package
(evidence, as read first-hand by the #402 research:
[its record](https://github.com/open-kitty/spec-kitty-events/blob/f41ce5b/kitty-ops/research/2026-12-25-402-mission-level-rows-grounding.md),
finding F4, at `f41ce5b`). At Core `5b203a2e`, the committed progression record is
appended by Core directly, with no retirement marker
([`progression_record.py`](https://github.com/open-kitty/spec-kitty/blob/5b203a2e/src/runtime/next/progression_record.py),
line 179), outside the inventory that
[`event_log_append.py`](https://github.com/open-kitty/spec-kitty/blob/5b203a2e/src/kernel/event_log_append.py)
retires (lines 51 to 53).

*The entry as it stood before, kept for its reasoning.* It was **Deferred** until a boundary decision is actually taken on how operational
facts reach Events, or until Core's own schedule for retiring its interim
append module comes due, whichever is first. As relayed on 22 December 2026:
"Reuse Event Horizon role split; preserve reusable append and continuity
knowledge until actual boundary decisions. No competing legality authority.
Investigate actual contract constraints when needed"
([source record](../context/architect-disposition-2026-12-22-crossroads.md),
row Q10; a direction on handling the queue, with no separate first-hand
confirmation by the Architect).

**What is already decided, and stays where it is.** Who decides legality
and what Events records:
[who holds the legality of a change of standing](#who-holds-the-legality-of-a-change-of-standing).
This entry adds nothing to that. It gives a home to two things that entry
does not name.

**The two questions kept for then.**

1. *The write port.* Core has a port through which a write service could
   be bound, and none is bound
   ([research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/surviving-implementation.md#38-integration-with-the-events-ledger)). If one is bound, does the writer decide
   anything from its own copy of the lifecycle's rules? The direction
   already answers in principle: "No competing legality authority."
2. *The append module.* Core's module for a locked, whole append to a
   record is marked interim in its own source and scheduled for retirement
   (evidence: open-kitty/spec-kitty,
   [`src/kernel/event_log_append.py`](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/src/kernel/event_log_append.py),
   line 1, at `e7ad884e`). Crossroads found it the one part of Core that a
   different executor could use as it stands
   ([research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/capital-inventory.md#10-the-write-discipline)).
   The direction asks that this knowledge be kept "until actual boundary
   decisions". Whether the module itself is kept, moved or replaced is the
   question.

**Not a commission.** Nothing here asks for the port to be bound, for the
module to be kept past its schedule, or for a new investigation. "Investigate
actual contract constraints when needed."

## Raised by the records of 16 to 19 December 2026

Questions that the records of these days leave open and that had not
reached this worklist (found by the review of 19 December 2026; see
[sources](#sources)). Each is for the Architect, and none is resolved
here except where an entry records a later decision; none holds up Operation Saving Grace or the current release
sequence. Each entry records what is decided and then what is not.

### Provisioning the foundation pack, and product composition

**Decided** on 14 December 2026: the product composition
([closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#6-q6--product-composition),
Q6, confirming the dispatch of 14 December): the aggregator has "product
composition, service provisioning and initiation of offering
registration" (the dispatch's words), and "Only the foundational pack is
registered by default"
([candidate realisations](../architecture/candidate-realisations.md#the-intended-product-composition)).
Registering the foundational pack establishes nothing; a first Charter
is established by adopting a prepared arrangement (Q8). Core's
distribution stops carrying the built-in pack, which "does not prohibit
a convenient product distribution from provisioning compatible packs
alongside Core"
([ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md),
I-2).

**Decided** on 18 and 19 December 2026. The
[installer-placement ruling of 18 December](../context/architect-ruling-2026-12-18-installer-placement.md): "Charter should
provide an independently useful installation arrangement that provisions
and registers the foundation pack. Product aggregation may compose this
arrangement but must not be required for independent Charter utility.
Registration does not imply establishment." The
[disposition of 19 December](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md): Charter is independently installable;
product composition is the spec-kitty repository's product-level role,
"not an intrinsic responsibility of the Core execution engine". The
[answers of the same day](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md):

- "The standard Charter installation journey should acquire and register
  the foundation pack by default." "Charter must remain capable of
  operating with alternative offerings or an initially empty catalogue"
  (B5).
- "Product composition may initiate offering registration through
  Charter's supported capabilities. It is not the exclusive means of
  doing so" (B5). Q6's "initiation of offering registration" is refined,
  not withdrawn.
- "Explicitly configured initial provisioning is permissible", provided
  first-start registration "does not become an intrinsic requirement of
  the Charter service" (B6).
- Native Kitty's D3 "is refined, not superseded"; "Environment
  provisioning is a form of provisioning" (C7).
- "Review the rationale behind Charter ADR-0065 D3 and issue #773.
  Distinguish compulsory embedded governance from the provisioning of an
  externally authored pack" (B5): Charter's to carry out.

**Decided** on 20 and 21 December 2026, and consolidated on
[composing packs](../architecture/domain/knowledge-establishment-and-guidance.md#composing-packs),
which is where the current direction is read: "A pack is a pack"
(Keystone D3); precedence by declared dependency, not by pack
classification, subject to authored integrity (Keystone ruling Q1, with
ruling A); authored integrity as open, extendable or locked (ruling Q3);
the required-presence floor as the union across the closure (ruling B);
whole-pack registration as the default write, with granular edits kept
and a locally modified pack never passing as an unchanged release
(ruling Q2, with ruling C); availability of a revision is not its
adoption (ruling Q4); replacement, enhancement and granular edit kept
apart, with the authored-against version (ruling Q8); and a whole
replacement only by an explicit override, so that a bare same-id
redefinition does not silently win (answer 1); and, where two
`overrides` entries would settle the same contest, ruling A applied to
the settlers (answer 5). Sources: the
[dispositions on D1 to D4](../context/architect-disposition-2026-12-20-keystone-d1-d4.md)
and [on Q1 to Q4](../context/architect-disposition-2026-12-20-keystone-q1-q4.md)
of 20 December, as relayed; the
[consolidated handover of 21 December](../context/architect-handover-2026-12-21-keystone-consolidated.md)
(D1 to D9, Q1 to Q8), the
[rulings A to C](../context/architect-rulings-2026-12-21-keystone-gaps.md)
and the
[answers of the same day](../context/architect-answers-2026-12-21-keystone-reconciliation.md),
each confirmed first-hand. Incumbent level-based guards, including
Charter #818's, are transitional implementation, not domain
requirements; the reconciliation of Charter ADR-0065 D3, #773 and #818
is Charter's.

*Since 21 December 2026.* This entry once quoted the records of
20 December and rulings A to C in full, and read "Q5 is pending" and
"Still open: … Q5 to Q8". Keystone rulings Q5 to Q8 are now decided in
the handover. The earlier quoted texts are kept verbatim in their source
records, so this shortening deletes no history: D3 in the
[dispositions on D1 to D4](../context/architect-disposition-2026-12-20-keystone-d1-d4.md)
and Q1 to Q4 in the
[dispositions on Q1 to Q4](../context/architect-disposition-2026-12-20-keystone-q1-q4.md),
both of 20 December, and rulings A to C in the
[rulings of 21 December](../context/architect-rulings-2026-12-21-keystone-gaps.md).
The research's
[Part III](https://github.com/open-kitty/wayfinder/blob/main/docs/research/keystone-dispositions-2026-12/README.md#part-iii-the-dispositions-on-q1-to-q4-reconciled)
stands as written.

**Still open on pack composition.**

- proving that a registered pack is the upstream release (#773's digest:
  "waits", ruling C);
- deactivating an `extendable` artefact (Charter's sources disagree;
  Charter's to resolve);
- whether dependency order also decides preset precedence, and whether
  ruling B's union reaches presets that were never applied.

*Since 21 December 2026*, two matters once listed here are decided
([the Architect's answers](../context/architect-answers-2026-12-21-keystone-reconciliation.md)):

- which of two `overrides` entries prevails when both would settle the
  same contest: **Decided**,
  [answer 5](../context/architect-answers-2026-12-21-keystone-reconciliation.md#5-two-settling-overrides-ruling-a-applied-recursively),
  ruling A applied recursively. "The settlers are themselves a contest:
  the one that builds on the other wins; if unordered, the composition is
  refused and surfaced until a common dependent settles it. No new rule."
- how, and by whom, an upstream revision is notified (ruling Q8 asks for
  notice and mandates no notification service): **Decided**,
  [answer 8](../context/architect-answers-2026-12-21-keystone-reconciliation.md#8-notice-of-an-upstream-revision-is-charters-to-decide),
  Charter's to decide. Wayfinder records only the guarantee that notice
  is given; "the mechanism is wholly Charter's".

**Keystone's earlier register, checked on 21 December 2026.** The
handover asks that "D10–D13 in the earlier Keystone register" be
"checked against the new rulings, not assumed resolved or blindly
reopened" (section 7). That register is Keystone's own open-decision
table (evidence: `open-kitty/spec-kitty-charter`
`docs/plans/engineering-notes/keystone-architectural-coherence-2026-12-20.md`,
section 9, at `f9f1d88`); the
[Keystone research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/keystone-dispositions-2026-12/README.md)
writes its entries KD10 to KD13. Where each stands, as this page reads
it:

- **KD10** (release archives and version identity): partly informed by
  Keystone ruling Q2 and ruling C, so a locally modified pack does not
  pass as an unchanged release; proving the upstream release (#773's
  digest) waits. Open.
- **KD11** (stale and Proposed records): open. The records concerned on
  Charter's side, such as Charter's ADR-0091 and its ADR-0022 D6, are
  Charter's; on Wayfinder's, ADR-0008 and ADR-0011 stay Proposed.
- **KD12** (combination semantics, "highest level wins"): settled in
  substance for packs by Keystone ruling Q1, ruling A and answers 1
  and 5;
  combining expectations across contexts stays open
  ([how expectations from several contexts combine](#how-expectations-from-several-contexts-combine)).
- **KD13** (an incomplete or unreadable offering): partly informed by
  Keystone D7 and ruling Q5, which speak of an unavailable provider, not
  a partly unreadable offering. Open. *Since 21 December 2026, later:*
  decided in direction by section 4 of the
  [rulings on definition continuity, execution trust and API semantics](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md),
  which "qualifies KD13"
  ([governance that is incomplete](#governance-that-is-incomplete-or-cannot-be-read)).

The full reading is on
[candidate realisations](../architecture/candidate-realisations.md#the-intended-product-composition),
and the proposed durable record is
[ADR-0011](../adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md).

*Before 18 December.* The Architect's answers of 18 December 2026 to the
research session read "I am leaning on charter loads foundation pack by
default, as an empty service is rather useless, no?" and "the charter
service needs to ship with an installer that loads the latest foundation
pack by default, rather than make the cli responsible for that"
([research record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/governance-responsibility-transfer-2026-12/proposal.md#94-the-architects-answers-of-18-december),
sections 9.4 and 9.6; confirmed as the Architect's at the landing of
pull request 74). This entry once read them two ways, as an installer
counted as product composition or as the service seeding its own
catalogue, and the research recommended the installer be "the
aggregator's". Both are overtaken by the records above; the research
stands as written.

**Still open.**

- who offers the prepared arrangement a first Charter adopts (ADR-0007's
  undecided D-4; the research recommends Open Packs, as a preset, with
  Core adopting and not establishing);
- what a starter Charter contains (Q8: a first Charter is established by
  adopting a prepared arrangement; the
  [roadmap](./roadmap.md#5-undecided) lists it).

**Why it matters.** The default registration has an owner, Charter's
installation journey, and a bare service stays neutral because the
default stays out of the service's intrinsic requirements (B6).

Sources: the records above; the research record, sections 6, 9.4 and
9.6; ADR-0007, Not decided here; the
[Bring Down the House extension](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/extension.md),
D-4.

### Governance that is incomplete or cannot be read

**Decided:** a consumer delivers the complete context or marks it
explicitly incomplete: "Never silently truncate governance or
misrepresent incomplete information as complete"
([closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md),
section 13). An unavailable provider is never silently read as an absent
one (ADR-0007, section 3).

**What is unclear.** What an answer says when part of what applies cannot be
read, and whose policy that is. Today the service refuses the whole
answer and Core skips the file; neither is the standard (*Parallax*, as
the [roadmap](./roadmap.md#3-obligations-of-an-integration) reports).
The roadmap lists "where the policy for unreadable governance is held"
as undecided and points here; this worklist held no entry. One related
case is settled, as confirmed at the landing of pull request 74:
incumbent governance left in a project is re-authored
as pack material, not salvaged or refused (the Architect's ruling of
18 December 2026, [research record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/governance-responsibility-transfer-2026-12/proposal.md#97-incumbent-governance-is-re-authored-not-salvaged-18-december-later),
section 9.7, which retires the earlier answer "Refuse, point out the
error").

**Why it matters.** The compatibility commitment covers "the intended
guarantees of the consumed contract"; this one is not yet stated.

*Since 21 December 2026* (**Decided** in direction, the
[rulings](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), section 4, confirmed first-hand). What an answer says:
where meaningful partial resolution is possible, the available material
is returned with an explicit report of partial success, of what is
unresolved and why; no applicable governance, an unavailable provider,
incomplete resolution, complete resolution and outright failure are kept
apart. Whose policy: "Charter owns truthful resolution. Consumers
determine sufficiency in the intended operation under established
obligations and legitimate authority." Over HTTP, a meaningful result is
200 with a mandatory completeness outcome. The reference states it under
[incomplete resolution](../architecture/logical-architecture.md#incomplete-resolution) and the
[shared interface conventions](../architecture/logical-architecture.md#shared-interface-conventions). Today's
incumbent behaviour above stays evidence, and the transitional `report`
behaviour of Core 4.0.0 is not reversed. **Left:** the vocabulary and
representation are Charter's realisation choices (Charter files the
completeness outcome as `open-kitty/spec-kitty-charter` issue 841,
waiting for its modelling pause, as relayed from the lab of [the
Architect's delegate] on 21 December 2026; Charter's record, not verified
here); no further semantic
question is known here. Where the "established obligations" that judge
sufficiency are declared is not drawn, and may be the same question as
where a required guard's consequences are declared, left for the
Architect under [pack-supplied executable code](#whether-and-how-pack-supplied-executable-code-is-trusted).

### Whether work in flight keeps its definition

**Decided, in part.** A Mission records the executable definition it
consumed at creation and is interpreted against that record, which "is
not a cache" of Charter's answer; current guidance and applicability
stay live (ADR-0007, I-1 and section 3). Mission Types specify or
reference executable lifecycle definitions
([D-1b](#who-holds-the-legality-of-a-change-of-standing)). Across an
upgrade, the Architect's answer of 18 December 2026 is to warn the
operator and not proceed until they decide
([research record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/governance-responsibility-transfer-2026-12/proposal.md#94-the-architects-answers-of-18-december),
answer 2).

**What is unclear.** I-1 serves a principle ADR-0007 states in its
section 5: "The identity, revision and provenance of the executable
definition consumed by an undertaking must remain distinguishable from
subsequently applicable governance." Two things are left. Does
"distinguishable" also mean that running work is interpreted against the
definition it started with? And does the principle cover a Work Package
lifecycle that a Mission Type references? This entry also absorbs the
question of whether work in flight keeps the recipe revision it started
with (see
[recipes and binding governance](#recipes-and-binding-governance-in-charter)).

**Why it matters.** Until the first is answered, whether a definition
can change under running work is a realisation choice; the wording of
[INV-02](../architecture/invariants.md#inv-02-charter-determines-what-applies)
depends on it.

*Since 21 December 2026* (**Decided**, in part,
[consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md),
Keystone ruling Q4 and D8). "Automatic adoption of guidance does not by
itself authorise swapping a running undertaking's recorded executable
definition" (Q4), and D8 asks to "preserve operational integrity,
recorded-definition continuity and relevant governance obligations".
So adopting a new revision of guidance does not by itself authorise
changing the definition running work is interpreted against; whether an authorised decision may
move running work to a new definition, and how, is still open, and is
reconciled with Clockwork
([definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution)).
*(Answered later the same day: below.)*

*Since 21 December 2026, later* (**Decided**, the
[rulings](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), section 2, confirmed first-hand). Both questions are
answered yes: running work ordinarily continues under the executable
definition and referenced lifecycle revisions recorded when it was
established, and the principle covers referenced Work Package
lifecycles. An authorised decision may move existing work onto another
definition where operational integrity, legitimate outcomes, relevant
obligations and revision provenance are preserved, without rewriting
history. Live applicable guidance stays distinct from recorded execution
semantics
([work in flight](../architecture/domain/operational-coordination.md#work-in-flight-keeps-its-recorded-definition)).
**Left.** The mechanism, compatibility mapping and representation of a
change are deferred realisation choices, and no migration framework or
release prerequisite follows. *Wayfinder's reading:* a recipe is a
Mission Type, and a Mission Type in executable form is the definition
the rule covers, so the recipe question absorbed here is answered with
it. One question stays open for the Architect: who holds the authority
to move running work, which belongs with
[who answers for an Undertaking](#who-answers-for-an-undertaking-and-who-accepts-a-result).

*Direction of 22 December 2026, recorded and not yet reconciled.* On the
open point raised by Operation Clockwork's follow-up, that the provider
answers a resolved definition while Core's record holds the authored form,
the Architect's direction, stated as intuitive, is that Core's copy is to
be removed and Charter supplies the Mission Type definition under the
published contract
([source record](../context/architect-direction-2026-12-22-charter-supplies-the-definition.md)).
What Core then records of a definition it was served, and what this means
for the first consumption work, is not settled here.

*Since 23 December 2026* (**Decided** in direction, as relayed,
[retirement commission](../context/architect-commission-2026-12-23-afterimage-retirement.md), Q4 and Q5).
"Silent mutation must not be accepted as authorised change": a fingerprint
discrepancy in the recorded definition is reported, and operations that
depend on its integrity are refused, while inspection and recovery stay
possible; authorised amendment "must preserve truthful provenance". Core
judges whether it can execute a supplied definition and "must not silently
discard unsupported executable semantics". **Left:** both are aligned with
Crossroads Undertaking II, and Q5 is resolved "against the intended
supplied-definition contract during Crossroads".

### What a qualified JVM journey promises

**Decided:**
[ADR-0010](../adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md),
Accepted: every Java service offers a qualified JVM journey on every
supported OS; native compilation is optional.

**What is unclear.** Three of ADR-0010's open questions reach beyond one
component: Q1, what makes a journey "adequately qualified"; Q5, read
with it, whether a supported OS needs a release-gating journey or one
that runs and is reported (Charter and Events are reported to differ);
and Q2, whether decision 3 binds every Java service or Charter only.
They are held in the ADR and not restated here. Q3 and Q4 are the
components'. Related: what a service promises at start and in operation
is not stated at ecosystem level; the operator has asked that Charter's
startup requirement be revisited, distinguishing "cold startup,
operational readiness and request-response latency"
([source record](../context/architect-direction-2026-12-18-native-distribution.md)).

**Why it matters.** Until "qualified" is defined, each component judges
its own qualification.

*Since 25 December 2026: a departure, raised and not decided.* Both
components have stopped qualifying macOS, and each now says its jar is
"expected to run" there but is not qualified. Evidence, at the stated
revisions, not intended architecture:

- **Charter**, 23 December 2026. Its release pipeline no longer runs a
  macOS jar journey. A release is qualified on Linux x64, Linux arm64 and
  Windows x64, and "the jar is expected to run on macOS but is not
  qualified there". The commit quotes the Operator: "if it fails again, we
  are removing the Mac run from the pipeline" (open-kitty/spec-kitty-charter,
  commit [`761098a`](https://github.com/open-kitty/spec-kitty-charter/commit/761098a26344654d69466c4ddb95a40df4ddc336),
  with its ADR-0090 amendment of that day).
- **Events**, 25 December 2026, reported as on the Operator's ruling. Its
  service pipeline has no macOS jobs, and its ADR-0009 is amended: "Events
  now keeps macOS as a supported platform that is expected to run, not
  qualified". The amendment names this "A departure from Wayfinder
  ADR-0010", to be raised here, and calls ADR-0010's question 5 "Moot since
  2026-12-25: neither Events nor Charter runs macOS in CI any more"
  (open-kitty/spec-kitty-events, merge
  [`0859805`](https://github.com/open-kitty/spec-kitty-events/commit/0859805d80811945aa547c783147237d41fc26cf)
  of pull request 408,
  [`docs/adr/0009-macos-runs-the-service-jars.md`](https://github.com/open-kitty/spec-kitty-events/blob/0859805d80811945aa547c783147237d41fc26cf/docs/adr/0009-macos-runs-the-service-jars.md),
  lines 145 and 185 to 189).

*The tension, as this entry reads it.* ADR-0010, Accepted, decision 1:
"Every Java service of the ecosystem offers a supported, qualified JVM
journey on every OS the ecosystem supports", and "A platform is supported
when that journey is qualified there". Read so, "supported, expected to run,
not qualified" is not a state the record allows. Question 5 asked whether a
supported OS needs a gating journey or one that runs and is reported. Both
components now do neither on macOS, so the question has a third reading.

**Answered by the Architect**, first-hand, on 25 December 2026, in the
session that raised this note (`session_019C2Tk2cpxGRZRmyxXTGNoq`):
"MacOS is supported, by means of the Java JVM being cross platform. Native
builds are not supported currently." macOS is a supported OS, through the
JVM journey, and it has no native build. The record of the answer is this
note; ADR-0010 is not edited. **Still open**, and not decided by the answer:
whether a supported OS's JVM journey must be qualified in a component's CI,
which ADR-0010's questions 1 and 5 hold. Both components now leave macOS
out of CI.

*As first raised:* is macOS a supported OS under
ADR-0010? If so, ADR-0010 calls for a qualified journey there, and the two
components depart from it. If not, which status, if any, does "expected to
run, not qualified" have under the record? The research and rulings behind
ADR-0010 are in
[pull request 86](https://github.com/open-kitty/wayfinder/pull/86); why Events
gated macOS is in [pull request 89](https://github.com/open-kitty/wayfinder/pull/89).

### ADR-0007's undecided list and the governance-transfer questions

[ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md#not-decided-here)
lists D-1b, D-3a, D-4 to D-9 and D-11 as not decided by it; the
governance-transfer research put R-1 to R-8
([research record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/governance-responsibility-transfer-2026-12/proposal.md#6-decisions-reserved-for-the-architect)).
Where each stands:

- **Answered in substance on 21 December 2026.** D-3a (R-3): is
  "continue or refuse when the provider cannot be asked" stated per
  project or per operation, and who owns the key that states it?
  *Wayfinder's reading:* Keystone D7 answers the behaviour per operation
  ([consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md),
  D7, confirmed first-hand): an operation that requires unavailable input
  is refused, unrelated and recovery operations remain usable, a pointer
  "does not intrinsically authorise a governance exemption", and richer
  authorised continuation policy is deferred "until a concrete need
  establishes it"; connection and credentials are consumer
  configuration, with no universal pointer schema. Who owns the key that
  states richer continuation policy is deferred by D7, not answered. The
  table is on
  [contracts and the direction of adaptation](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation).
  **Transitional for Core 4.0.0** (**Decided**,
  [disposition of 21 December 2026](../context/architect-disposition-2026-12-21-unavailable-provider-transitional.md)):
  Core #8334's qualified behaviour, which continues under `report` when an
  established provider is unavailable, is retained as an explicitly
  transitional arrangement. That is a discrepancy against D7, which
  refuses an operation needing unavailable input; continuing does not
  establish governance adherence, and no fallback mechanism or release
  prerequisite follows. Tracked in Wayfinder
  [#83](https://github.com/open-kitty/wayfinder/issues/83).
  *Before 21 December* this item read "Open for the Architect", and
  continued: the behaviour is decided, in that it
  "depends on the applicable obligation and on the operation"
  (ADR-0007, section 3); the form is not. The research recommends
  refusing only hand-offs that need the provider now, and a per-operation
  statement as the target, with the key owned by the pointer schema's
  owner, not Core. D-4 is held under
  [provisioning the foundation pack](#provisioning-the-foundation-pack-and-product-composition);
  D-6 (R-6) is answered under
  [establishment by interview](#establishment-by-interview-and-synthesis).
- **Decided or answered.** D-1b, on 17 December 2026
  ([above](#who-holds-the-legality-of-a-change-of-standing)). R-5, a
  governed project offline, by ADR-0007 section 3: unavailability is
  reported, with no shadow resolver.
- **The release decision**, which ADR-0007 reserves to the Architect:
  R-1 of the governance-transfer research, whether the lifecycle transfer (the future undertaking on the
  [roadmap](./roadmap.md#8-a-future-undertaking-definition-driven-transition-execution))
  is part of 4.0; R-8, what 4.0.0 contains. The Architect's answer of 18
  December 2026, "Wait for Charter", keeps 4.0.0 until a governed project
  can run end to end (research record, section 9.6). **Decided** on 19 December 2026
  ([answers](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md), A1 to A3 and B4): "4.0.0 refers to the Core CLI
  release"; "Successful Charter integration is a release gate for Core
  4.0.0"; automated Charter installation, service lifecycle management,
  integrated ecosystem provisioning and an installer are not release
  prerequisites; Events service integration "is successor work and does
  not gate 4.0.0". That R-1 is not answered by these.
  *Since 21 December 2026* it is answered in substance by Keystone D8
  ([consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md),
  D8, confirmed first-hand): definition-driven execution is a candidate
  sequence that follows Saving Grace and the current 4.0.0 Charter
  qualification, and "is not a new 4.0.0 gate"
  ([definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution)).
- **D-5 is Operation Saving Grace's**, by ADR-0007 section 6: how the
  client reaches Core's distribution.
- **Proposed as the components', for the Architect to confirm.** ADR-0007
  lists these under "Not decided here", and no record of the Architect
  assigns them; the assignments are this register's reading. D-7 and R-4, how old
  migrations retire (Core's; the Architect asked "See if we can write a
  single, consolidated 3.2.7 to current migration"); D-8, pack
  instructions that name `spec-kitty charter …` (Open Packs' wording);
  D-9 and R-7, profiles when no provider is established (Core's, unless
  profiles are supplied explicitly, which would extend D-1a to a second
  kind); D-11, Charter's contract version (Charter's); R-2, where an
  ungoverned project's Mission Type comes from (Core's, within ADR-0007
  section 2).

## Raised on 20 December 2026

A question raised when Charter reconciled its former Core issues
(Operation Forward Bearings, on the Operator and Architect's disposition
of 20 December 2026), and one raised when Wayfinder corrected its stale
release statements, on the Operator's referral of the same day. Both were
for the Architect and hold up no current release work. *Since
21 December 2026*, the second is decided, and is kept here with its
decision so that its links still lead to it.

### Whether, and how, pack-supplied executable code is trusted

**Decided elsewhere, as evidence.** Charter's ADR-0054 (Accepted
2026-11-02; amended by ADR-0077 and ADR-0089) makes a guard an artefact
*implemented by* an executable pack asset or by a closed built-in id,
which its consumer runs, failing closed (evidence:
`open-kitty/spec-kitty-charter`
[`docs/adr/0054-guards-are-enforced-checks-implemented-by-executable-assets.md`](https://github.com/open-kitty/spec-kitty-charter/blob/1f9e74bc19f8f055636c1c1843b3740360677490/docs/adr/0054-guards-are-enforced-checks-implemented-by-executable-assets.md)
at `1f9e74bc19`). Running code that arrives in a pack is a safety boundary
that no Wayfinder record addresses yet. *(Overtaken on 21 December 2026:
see the note at the end of this entry.)*

**What is unclear.**

- Who decides that a pack's executable assets may run: the adopter at
  establishment, the project, the organisation, or the operator at run
  time?
- Is that trust given per pack, per release (digest) or per asset?
- What sandbox is the minimum: no shell, an allowlisted runtime, a
  read-only repository, no network?
- What happens when trust is absent: refuse, warn and skip, or run under
  a stricter sandbox?
- Is a warning on registration or establishment Charter's to give
  (`open-kitty/spec-kitty` issue 2536, relayed in
  `open-kitty/spec-kitty-charter` issue 815)?

**Why it matters now, although nothing gates Core 4.0.0 on it.** Core
4.0.0 keeps one built-in pre-review gate, fail-open (Operation Saving
Grace, FR-016). A guard runner, and the later definition-driven
lifecycle undertaking (R-1 of the governance-transfer research, under
[ADR-0007's undecided list](#adr-0007s-undecided-list-and-the-governance-transfer-questions)),
would execute pack code. Deciding trust before anyone builds a runner
avoids building one against an unstated safety model.

**Related.** Charter's side of the question is
`open-kitty/spec-kitty-charter` issue 157 ("Trust policy for executable
pack assets, and SBOMs", open). The former Charter issue 340 (a guard
runner in Core) is folded into a deferred Core issue that waits on the governance-transfer research's R-1
and on this entry. Raised by the Custodian Lab's Operation Forward
Bearings, on the Operator and Architect's disposition of 20 December
2026, §7; this entry records a question and no decision.

*Since 21 December 2026* (**Decided** in part, the
[rulings](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), section 3, confirmed first-hand; stated under
[executable assets](../architecture/logical-architecture.md#executable-assets-trust-and-authority)).
Registration, adoption, trust, authorisation and execution are distinct,
and one does not "intrinsically confer the next". Against the questions above:

- *Who decides:* execution authority is established in the consuming
  context (*Wayfinder's reading:* which actor within it is that
  context's to say).
- *Per pack, release or asset:* any, "as appropriate"; none is
  mandatory.
- *Minimum sandbox:* none is prescribed; established permission,
  security and isolation mechanisms are reused where adequate.
- *When trust is absent:* unavailable, unauthorised, failed and passed
  are told apart; the established consequences apply or the matter is
  referred, and no check is reported as passed that did not pass.
- *A warning on registration:* not answered by the ruling; Charter's to
  consider (issues 2536 and 815). *Since, as relayed from the lab of
  [the Architect's delegate] on 21 December 2026:* Charter records that
  the trust warning belongs to adoption, not registration
  (`open-kitty/spec-kitty-charter` issue 157). Charter's record, not
  verified here.

**Left for the Architect:** where the established consequences of a
required guard that cannot run are declared, which turns on whether a
definition's guards bind the arrangement that runs it (Keystone research
Q11, on [definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution)).
**Not verified here:** whether Core 4.0.0's fail-open pre-review gate
reports a gate that could not run as anything other than passed; Saving
Grace's specification was not read. *As relayed from the lab of [the
Architect's delegate] on 21 December 2026:* Saving Grace is tracing every
path on which the fail-open gate cannot run, and any false "passed" is to
be fixed in Core #8393 before it merges; the result is pending, and this
stays unverified until it is reported. *Wayfinder's reading:* fail-open is
consistent with the ruling as an established consequence only if the
report is truthful.
Open Packs' checksum and SBOM direction is a publishing direction, not a
registration or adoption criterion. *Wayfinder's reading:* it does not
settle KD10.

### Whether the 4.0 line still keeps its own track

**Decided, 21 December 2026: superseded** ([the Architect's answer 7](../context/architect-answers-2026-12-21-keystone-reconciliation.md#7-the-40-line-keeps-its-own-track-and-capability-before-integration-are-superseded)).
"The 4.0 line keeps its own track" in the strategic direction, and
"Capability before integration, while Charter is unwired" in the roadmap,
are superseded by
[ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md#4-one-evolving-product-line-d-10),
section 4 (one evolving product line), and by the
[answers of 19 December](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md),
A2 ("Successful Charter integration is a release gate for Core 4.0.0").
Both sentences are kept with a dated note. What the strategic direction
says of Events service integration not gating 4.0.0 (A3) is not
affected. Not open; the entry below is kept as the question was put.

**What is stated.** The
[strategic direction](./strategic-direction.md), on the Legacy release:
"The 4.0 line keeps its own track and its own qualification. This
direction does not widen it."

**What changed since.** The
[answers of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md),
A1 and A2: "4.0.0 refers to the Core CLI release", and "Successful
Charter integration is a release gate for Core 4.0.0". The roadmap
corrections of 20 December marked the page's other release statements;
this sentence was left for the Operator, who referred it here as a
question for the Architect on 20 December 2026.

**What is unclear.**

- Is the 4.0 line still a track of its own, apart from the successor
  integration, now that Charter integration gates 4.0.0?
- Is its qualification still its own, or does qualifying 4.0.0 now
  include the Charter journey?
- Is the sentence to be marked superseded, reworded, or kept for what
  still holds, such as Events service integration not gating 4.0.0
  (A3)?

*Since 21 December 2026.* The
[consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md),
§1, confirmed first-hand, directs: "Complete Saving Grace and the
already established 4.0.0 governed Charter integration qualification."
*Wayfinder's reading, not an answer:* read with ADR-0007 and the answers
of 19 December, 4.0.0 is the Core CLI release and its qualification
includes the governed Charter integration journey, so the sentence looks
overtaken for that integration, while what it says of Events service
integration (A3) still holds; the handover adds no new 4.0.0
prerequisite, and Charter #826 (requirement kinds) is a target for
4.0.0, not a release condition
([answers of 21 December](../context/architect-answers-2026-12-21-keystone-reconciliation.md),
answer 3). No source answers the questions above. They stay open for the
Architect, and the sentence stays as written, with a dated pointer to
this question. *(Overtaken the same day by answer 7: decided, above.)*

## Raised on 22 December 2026

### Questions left by Operation Crossroads

**Source.** Operation Crossroads left eleven questions for the Architect
([comparison, section 15](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/comparison.md#15-decisions-for-the-architect),
research evidence). On 22 December 2026 [the Architect's delegate] gave a
disposition for each, relayed and endorsed by the Operator
([source record](../context/architect-disposition-2026-12-22-crossroads.md)).
Q1 and Q2 are explicit; Q3 to Q11 are "directions on handling the queue,
not claims that all detailed semantics were newly decided". No separate
first-hand confirmation by the Architect of each row was given. "Do not
hold Charter work until every open question has been answered. Where
existing direction is sufficient, use it; where a concrete user journey
or contract exposes a gap, escalate that question."

This entry adds no new question of its own. Each row says where the
matter already lives.

| | Question | Disposition, as relayed | Where it lives |
|---|---|---|---|
| Q1 | The route to definition-driven execution | **Disposed, as relayed:** the destination stands; adaptation or selective reconstruction is chosen by concrete findings from tracing supply and consumption | [The next work](./roadmap.md#after-crossroads-the-next-work) |
| Q2 | A bounded pilot beside the incumbent | **Disposed, as relayed:** permissible in principle, "not warranted for this undertaking" | The same |
| Q3 | "Key guards on step ids" beside D8 | Transitional, "not successor domain semantics"; reconcile the historical ruling with D8; "No additional method-name specialisations" | [Definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution): no hard-coded identifiers. The historical ruling and its standing are recorded [below](#the-ruling-key-guards-on-step-ids-and-its-standing). **Left:** the reconciliation with D8 itself |
| Q4 | Who owns step position | Deferred until consumption work requires it; "A fresh clone must not silently imply a new undertaking history" | [Who owns step position](#who-owns-step-position), **decided** on 25 December 2026. The nearest earlier entry, [custody and the operational record](#custody-the-operational-record-and-the-coordination-destination), holds custody of results, not step position |
| Q5 | What the recorded-definition guarantee is | Addressed when recording and adopting supplied definitions; truthful provenance; authorised change kept apart from silent mutation; "Exact guarantee and evolution mechanics remain to be established" | [Whether work in flight keeps its definition](#whether-work-in-flight-keeps-its-definition) |
| Q6 | Where the operational record lives | Deferred; "Git is not established as universal storage" | [The default placement of coordination records](#the-default-placement-of-coordination-records) |
| Q7 | Executable definitions beyond software delivery | The general-purpose undertaking model stands; "Not all undertakings need executable definitions or work packages" | [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md) |
| Q8 | Confidentiality as a guarantee | Recover the applicable guarantees when implementing; "not a new unbounded requirement programme" | [Which existing guarantees are supported](#which-existing-guarantees-are-supported) |
| Q9 | The Orchestrator's future | Deferred; reuse Clockwork and the higher-level coordination research; no presumption of retaining the loop or of a new service | [How higher-level coordination is realised, and the Orchestrator](#how-higher-level-coordination-is-realised-and-the-orchestrator), deferred. Clockwork's research and [operational coordination](../architecture/domain/operational-coordination.md) are the context. **Decided** by the Operator on 25 December 2026 and approved by the Architect first-hand on 26 December 2026: Core's machine interface is withdrawn and the Orchestrator archived ([source record](../context/operator-decisions-2026-12-25-orchestrator-api-withdrawal.md)). How higher-level coordination is realised stays deferred |
| Q10 | Events and the append module | Reuse Event Horizon's role split; keep the append and continuity knowledge; "No competing legality authority" | [Who holds the legality of a change of standing](#who-holds-the-legality-of-a-change-of-standing); in part [reconciling diverging records](#reconciling-diverging-records-of-progression). For the write port and the append module: [the Events write port and Core's append module](#the-events-write-port-and-cores-append-module), **decided in direction** on 25 December 2026 |
| Q11 | Moving running work; a guard that cannot run | Reuse Keystone's decisions; escalate actual cases; "No silent fallback governance or invention of a parallel engine" | [Whether work in flight keeps its definition](#whether-work-in-flight-keeps-its-definition) and [who answers for an Undertaking](#who-answers-for-an-undertaking-and-who-accepts-a-result), for moving running work; [governance that is incomplete](#governance-that-is-incomplete-or-cannot-be-read), for a guard that cannot run |

#### The ruling "Key guards on step ids", and its standing

**What it is.** An answer the Operator gave on 20 December 2026 in the
session that coordinated Operation Saving Grace, when that Mission removed
Core's table of guards keyed on the Mission Type's identifier. It is
recorded in that Mission's own files, not in Wayfinder (evidence:
open-kitty/spec-kitty,
[`kitty-specs/core-consumes-only-01MA3P9W/tasks/WP07-closed-world-definitions-and-declared-capabilities.md`, lines 132 to 135](https://github.com/open-kitty/spec-kitty/blob/e7ad884e81fc68688d7131fc9a81c4669f154c2f/kitty-specs/core-consumes-only-01MA3P9W/tasks/WP07-closed-world-definitions-and-declared-capabilities.md#L132-L135),
at `e7ad884e`, the commit at which Saving Grace merged). As recorded there:
the step guards "apply when the recorded definition declares the step they
belong to", and "the Mission Type id table goes". A confirmation of the same
day ("Accept: both apply", relayed there) is recorded as meaning that
declared blocking outputs are always checked in addition to any step guard. A note by the Mission's coordinator, not the Operator's
words, states the consequence: "any definition declaring a step named
`validate`, `publish`, `audit` or `design` gets those steps' guards."

**Its standing.** Transitional, as relayed on 22 December 2026: "Existing
concession is transitional, not successor domain semantics; reconcile the
historical ruling with D8. No additional method-name specialisations"
([source record](../context/architect-disposition-2026-12-22-crossroads.md),
row Q3). That row is a direction on handling the queue; no separate
first-hand confirmation of it by the Architect was given. So the ruling
describes how the incumbent executor behaves after Saving Grace. It is not
intended architecture, and it does not qualify the reference's sentence
that Core's executor "must not infer undertaking semantics from hard-coded
Mission Type, step or state identifiers"
([definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution)).

**Left.** The reconciliation itself: what replaces a guard that a step's
name brings with it, once a definition can declare its own conditions.
Crossroads observed one effect the Mission's notes do not mention: such a
guard cannot be satisfied when the definition does not declare the file it
asks for, so the Mission cannot finish
([research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/surviving-implementation.md)). That is evidence
about the incumbent. The Operator's instruction to that research was that
such findings "must not prematurely commit us to repairing the surviving
implementation"
([as relayed](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/commission.md#the-operators-instruction-on-the-first-findings-as-relayed)).

**Terminal outcomes, answered in direction since.** Which terminal
outcomes definitions share was open as Charter
[ADR-0089](https://github.com/open-kitty/spec-kitty-charter/blob/203b78a47f273fd8202450c03e621db70af07ee4/docs/adr/0089-the-mission-type-references-its-work-package-lifecycle.md)
question 3 and Keystone research Q10. The Architect's
[ruling of 22 December 2026](../context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities.md)
answers it in direction: "Lifecycle definitions may declare optional,
author-defined terminal outcome identifiers. No universal outcome
vocabulary is mandated." The elaboration adds "absent a concrete consumer
need". **Left:** the field and its representation are Charter's to
record, and are solution design. A shared vocabulary is not mandated;
whether a concrete consumer later needs one is not decided. ADR-0089
decision 12 raises one candidate: knowing whether a Work Package ended
complete or abandoned without reading its state's name. It is not ruled
on. The same
ruling says how executable capabilities are expressed and invoked
([outcomes and capabilities](../architecture/domain/operational-coordination.md#supply-consumption-and-recording)).

## Raised on 23 December 2026

### Questions left by Operation Afterimage

**Source.** [Operation Afterimage](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-afterimage-2026-12/README.md)
(research evidence) asked which responsibilities of incumbent governance
and Charter-owned provisioning remain in Core after Saving Grace, at Core
`main` `f40386603b26`. It found no shipped catalogue and no implicit
fallback, and a small remainder; its
[debrief](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-afterimage-2026-12/debrief.md)
proposes five retirement slices, R1 to R5, and leaves the questions below.
The Operator asked, as relayed on 23 December 2026, for them to be recorded
here before any retirement work starts. Each row says what is open and
where an existing entry already holds part of it. A line beginning
**Recommendation** is the research session's, and nothing more.

| | Question | What the evidence shows | Bears on |
|---|---|---|---|
| Q1 | May Core hold a default Mission Type at creation? (below) | `create` without a type selects `software-dev` (Core `core/mission_creation.py:703`, evidence) | Retirement slice R1 |
| Q2 | Are Core's step-named commands (`/spec-kitty.specify`, `.plan`, `.tasks`, `.analyze`, …), its `spk-mission-*` skills and its Core-authored specify and plan interview questions Core's, or definition material? | Open Packs step prompts call `/spec-kitty.analyze` 17 times and `/spec-kitty.specify` 10 times, so retiring the names needs both repositories; Open Packs still references `/spec-kitty.charter`, which Core no longer ships. The interview gate is Core's; the question text is authored material | [The ruling "Key guards on step ids"](#the-ruling-key-guards-on-step-ids-and-its-standing) (no further method-name specialisations); Core #8447; Undertaking II |
| Q3 | Can two self-stated profiles establish review independence? | Core counts two identities with the same tool and model but different `--profile` as independent (`status/models.py:466-482`, evidence). Since Saving Grace a stated profile is recorded as unverified | [Who answers for an Undertaking and who accepts a result](#who-answers-for-an-undertaking-and-who-accepts-a-result) |
| Q4 | Must Core refuse a recorded definition that has been changed since it was recorded? | The recorded copy's digest is written and never compared on reading; an edited copy runs (evidence, lens A run R6) | [Whether work in flight keeps its definition](#whether-work-in-flight-keeps-its-definition): "truthful provenance" and "authorised change kept apart from silent mutation" |
| Q5 | Must a Charter-served definition meet the same closed-world admissibility as a supplied one? | A served field outside the fixed list Core re-lays (`core/charter_provider.py`, `_write_definition`) is dropped silently; the same field in a supplied definition is refused. Read in the code, not run | The same entry; Charter's contract owner |
| Q6 | How do the explicit-supply surfaces behave in a governed project? (below) | `mission-type record` recorded a local definition into a running Mission with the provider unreachable, exit 0; `design-context` reads the local store before creation; `list`, `show` and `add` offer only the local store | Retirement slice R2; Core #8446, #8463 |
| Q7 | Should Core report rc9's leftovers in the user's home directory (`~/.kittify/missions/`, retired `spk-charter-*` skills)? | They stay after an upgrade and no notice names them. A co-installed rc9 still uses them and reinstalls the skills, so deleting them is not an option. **Recommendation:** at most a notice | The upgrade notice (Saving Grace FR-008) |
| Q8 | When does `agent_profiles_manifest.json`, with its 52 `.gitignore` lines, end? | Kept by design after an upgrade, so that another clone's stale copies do not show as untracked; no condition ends it | A sunset, not a removal |
| Q9 | In a governed project, is Core's default retrospective policy execution or governance? | Core applies its own policy whether or not a provider is established; Charter is not consulted | [Governance that is incomplete or cannot be read](#governance-that-is-incomplete-or-cannot-be-read) (consumers judge sufficiency) |
| Q10 | Should `init` write `.kittify/AGENTS.md` at all? | It carries incumbent instructions (commit `.kittify/charter/charter.md`) beside valid rules, and nothing points agents at it, so its valid rules do not reach them either | Retirement slice R4 |
| Core #8470 | `consolidate` refuses a commit of a supplied Mission Type made before review | Listed, not examined or decided; an Undertaking II question | Undertaking II |

*Since 23 December 2026* (**Decided**, as relayed; the
[retirement commission](../context/architect-commission-2026-12-23-afterimage-retirement.md), which states
that "The architectural dispositions Q1–Q10 have been confirmed"; the
Architect confirmed them first-hand in the landing session of pull request
145).
Each row gives the disposition in the commission's words, shortened, and
what it leaves. The table above is kept as it was raised.

| | Disposition, as relayed | Left |
|---|---|---|
| Q1 | "Retire Core's implicit default Mission Type." An explicit user or project selection, or one supplied by Charter's governing context, "is legitimate"; no new default-selection functionality "without an established consumer need"; recorded Mission Type data "must reflect the actual definition" | Nothing architectural. Retirement is slice R1 |
| Q2 | Core "may provide useful execution capabilities, including specialised methodological operations"; "The authored Undertaking or Mission Type determines whether, when and how these capabilities are invoked"; retire "hard-coded orchestration, implicit mandatory invocation and assumptions concerning particular step identifiers"; packs need not "ship every implementation" | How the authored definition invokes a capability is Crossroads Undertaking II's, with which the commission aligns this question; see [the ruling "Key guards on step ids"](#the-ruling-key-guards-on-step-ids-and-its-standing) |
| Q3 | A subagent "operating in a separate context window and loading the applicable review profile is a legitimate distinct reviewer", even on the same model and tooling; "distinct self-asserted profile names alone do not establish independence"; "Record the actual circumstances of the review"; "No identity-verification framework is commissioned" | Nothing architectural; realised in Core's review mechanisms |
| Q4 | "Silent mutation must not be accepted as authorised change." Report fingerprint discrepancies and "refuse operations dependent upon the integrity of the recorded definition"; permit inspection and recovery; authorised amendment "must preserve truthful provenance" | Aligned with Undertaking II; see the note under [whether work in flight keeps its definition](#whether-work-in-flight-keeps-its-definition) |
| Q5 | "Charter owns provision. Core judges whether it can execute the supplied definition." Core "must not silently discard unsupported executable semantics, nor duplicate Charter's authoring and composition validation" | "Resolve against the intended supplied-definition contract during Crossroads" |
| Q6 | Governed projects consume applicable definitions from Charter: create and design-context obtain it; list and show "present the applicable offering"; local addition "must not provide competing governance authority"; record and amend "require the legitimate source and necessary authorisation"; "An unavailable provider is not an absent provider"; explicit ungoverned supply is retained "using the same executor" | Nothing architectural. Retirement is slice R2, coordinated with Charter's consumption work |
| Q7 | Remove dependence on the incumbent layout; do not destructively remove co-installed versions' artefacts; "Existing relevant migration notices suffice"; no further discovery or cleanup machinery | Nothing |
| Q8 | "Stop generating obsolete artefacts for new projects"; retain transitional information "only while a demonstrated migration requirement warrants it"; no sunset-tracking mechanism | Nothing |
| Q9 | Core may provide retrospective execution and recording; "The applicable definition and governance determine whether a retrospective occurs", its timing, completion implications, proposal generation and authorisation; "Address through definition-driven execution rather than a dedicated retrospective-policy service"; keep historical records readable | Aligned with Undertaking II (definition-driven execution) |
| Q10 | "Retire the unused incumbent `.kittify/AGENTS.md` scaffold"; preserve operator-authored material; deliver necessary Core guidance "through native delivery mechanisms that actual consumers use"; no wholesale transfer of "obsolete repository-specific governance and assurance obligations" | Nothing |
| Core #8470 | "remains an Undertaking II question" | Undertaking II |

#### Q1: a default Mission Type at creation

**What is open.** Whether Core may choose a Mission Type when the operator
names none, and if a default is wanted, who owns it. Four cases are kept
apart:

1. **A default hard-coded in Core.** Today's behaviour: `software-dev`
   when no type is named, in governed and ungoverned projects alike.
   *Reading:* selection is responsibility 3 of ADR-0007 section 1, which is
   not Core's, and Core #8458 admits only explicit supply. This case
   conflicts with both.
2. **A default chosen explicitly by the user or project**, for example a
   project setting. It is explicit supply by another route; whether it is
   wanted, and where it would be stated, is the question.
3. **A default supplied through Charter's governing context**, as part of
   what applies in an established activation. Charter would own it; Core
   would consume it like any other answer.
4. **Standalone execution of an explicitly supplied definition.** Not a
   default at all: the operator names the type and supplies the definition
   (ADR-0007 D-1a). Untouched by this question.

**Recommendation.** Retire case 1 (slice R1). Whether case 2 or 3 is
wanted is the decision; neither exists today.

*Since 23 December 2026* (**Decided**, as relayed,
[retirement commission](../context/architect-commission-2026-12-23-afterimage-retirement.md), Q1). Case 1
is retired; cases 2 and 3 are legitimate, and neither is to be built
"without an established consumer need"; case 4 is untouched.

#### Q6: explicit-supply surfaces in a governed project

**Decided already.** A governed project obtains its definition through
Charter and must not silently fall back to local definitions (ADR-0007
D-1a); an unavailable provider is never read as absent (section 3); the
transitional `report` arrangement continues an operation without
establishing adherence
([ADR-0007's undecided list](#adr-0007s-undecided-list-and-the-governance-transfer-questions), D-3a).

**What is open.** How the surfaces that serve explicit supply behave once a
project is governed. Three situations are kept apart, and a fourth thing
is not one of them:

1. **Governed consumption:** the provider answers; the definition is
   Charter's, recorded at creation.
2. **Governed, provider unavailable:** reported; the operation continues
   or refuses according to its obligation. A local definition is not the
   answer here. Unavailability does not make a governed project
   ungoverned.
3. **Ungoverned:** no provider established; definitions are supplied
   explicitly.
4. **Standalone execution** of an explicitly supplied definition belongs to
   situation 3 only.

Today `mission-type record`, `design-context` and `mission-type
list`/`show`/`add` work from the local store in situations 1 and 2 as well.
They need no provider at all, so provider availability is not what
legitimises them, and it must not become what does. The choice for each is
to obtain its answer through the provider, to refuse or report as the
governed seam does, or to state that the project is governed and serve the
ungoverned store only on explicit request.

**Recommendation.** Provider or refuse for `record` and `design-context`;
for `list`, `show` and `add`, name the provider and stop presenting the
local store as the project's source (slice R2).

**Why it matters.** R2 waits on it, and it is cheaper to settle before
governed projects exist outside Core's qualification (Core #8410).

*Since 23 December 2026* (**Decided**, as relayed,
[retirement commission](../context/architect-commission-2026-12-23-afterimage-retirement.md), Q6). As
recommended for `record` and `design-context`, and for `list` and `show`
more strongly: they "present the applicable offering". Local addition
"must not provide competing governance authority". "Never silently
substitute a local definition. Continue or refuse according to the actual
operation and obligation, preserving unrelated inspection and recovery
capabilities."

## Raised on 24 December 2026

### Questions left by Operation Front Door II

**Source.** [Operation Front Door II](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-ii-2026-12/README.md) (research
evidence) asked how people and agents can administer Charter conveniently,
whether Pack Composer can be revived as a consumer of Charter's API, and
which frontend foundations would permit a later Kitty Studio. Its
[debrief](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-ii-2026-12/debrief.md) proposes slices S0 to S7, and its
[frontend architecture](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-ii-2026-12/frontend-architecture.md) proposes a
solution shape. Both are proposals. The questions below were raised open
and resolved the same day (below the table). A line
beginning **Recommendation** is the research session's, and nothing more.
Charter evidence was gathered at pre-release (the rc.10 release head
`6deb9453`). rc.10 was tagged later the same day at `03579a6`, with the same
service and contract, and the walk was repeated against the released jar
(research evidence, E-1b).

| | Question | What the evidence shows | Bears on |
|---|---|---|---|
| Q-1 | A web frontend needs something between the browser and Charter. Is a stateless same-origin host acceptable under "no new backend", or should Charter offer a browser mode? | Charter refuses any request carrying `Origin` or `Sec-Fetch-*`, with a valid token; "The browser checks are always on" (Charter ADR-0018 D9, kept by ADR-0087, Accepted). Run: a direct browser call failed, and a stateless host with a read-scoped token worked. Events' read service has the same posture. **Recommendation:** the stateless host, under [INV-04](../architecture/invariants.md#inv-04-presentation-holds-no-authoritative-state) | Slices S2 to S4; [administering Charter through an interface](../architecture/logical-architecture.md#administering-charter-through-an-interface) |
| Q-2 | Does a hosted or multi-user Charter frontend wait for Charter's authorisation decision? | Scopes apply per operation, not per activation; tokens are configured by the deployer; no issuer exists (Charter ADR-0034, ADR-0087, #396). Per-user rules in a host would re-decide them outside Charter | Q-1; Charter |
| Q-3 | Where does the Charter frontend live, and under what name? Should Charter's system context stop placing "the pack composer" under Team Kitty as a reader of the Mission Status Read API? | Pack Composer's server keeps its own PocketBase registry, activations and conflict rule, and retires; part of its web UI survives. Charter's `product.md` still places it under Team Kitty. **Recommendation:** selective reconstruction, a fresh start that harvests the presentation parts | S2; Charter's documents |
| Q-4 | Is a persisted draft of an activation wanted? | Pack Composer held a "charter draft" in the browser. Charter offers `dryRun` on pack operations, not on activations. **Recommendation:** view state only, until submitted; any persistence is Charter's | S3 |
| Q-5 | Is discovery of registrable packs a Charter operation, or a consumer reading Open Packs' registration index? | Charter lists what is registered, not what could be. Open Packs publishes `registration-index-v<X.Y.Z>.json` with each release | S4 |
| Q-6 | Until Charter merges the offering, does an interface show only the effective reads of each activation? | "Merging is not applied yet (#10, #11)" (Charter `paths/offering.yaml`). **Recommendation:** yes; an interface does not merge | S2 |
| Q-7 | Where do the agent bootstrap and the administration toolguide live? | A fresh agent with an endpoint and a token administered Charter in nine requests. The gap comes before that: getting, starting and connecting to Charter. No guidance for the service exists in Open Packs or RC9; Charter's own guides address people. The Architect's answers of 18 December put rationale in Wayfinder and reusable operational guidance in Open Packs | S1; [Front Door](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-2026-12/README.md) and Open Reach (#97) |
| Q-8 | Does Charter's gate stand as the only route to an operational MCP adapter? | Charter ADR-0007 defers MCP as "one more thin adapter over the shared use-case seam"; the Operator's R4 puts "a minimal read-only agent script and real usage" first, and the script does not exist. **Recommendation:** no adapter outside Charter | S1; Charter Q7 |
| Q-9 | Should a Mission Status module consume Events' lane-bound contract behind an adapter now, or wait for a lifecycle-agnostic projection that names its definition? | Events' `StatusLane` is Core's nine lanes; its phases and `lifecycleStatus` are fixed; status facts name no definition. Charter publishes authored lifecycle states and transitions | S6; [an interface built on the record and Charter](../architecture/logical-architecture.md#an-interface-built-on-the-record-and-charter) |
| Q-10 | Which framework does a shared presentation layer use: Angular, or framework-neutral Web Components? | Pack Composer's UI is Angular with signals; Ocelle Studio's Mission components are Lit. Angular consumes custom elements natively. Needed only when S5 starts | S5, S7 |
| Q-11 | Who is the first human consumer of a Charter administration interface? | None is named in the evidence; Charter's guides address a `governance-lead`. The Architect's answer of 18 December on another proposal: "The absence of a demonstrated need is a legitimate outcome." **Recommendation:** name one before S3 and S4 | S3, S4 |

*Since 24 December 2026* (the Operator, first-hand, in the research
session that prepared this entry, in answer to Q-1): "Host is acceptable
for now, we can revisit this later". The stateless same-origin host is
therefore acceptable to the Operator as the provisional direction under
the commission's "no new backend". This is the Operator's answer on the
commission's boundary, not the Architect's ruling. Q-1 stays open for the
Architect, and the Operator may revisit it.

*Corrected 24 December 2026,* after the independent review of pull request
146. Two corrections to the Q-1 row of the table above, which is kept as
raised:
- Charter's guard checks `Origin`, `Sec-Fetch-Site` and `Sec-Fetch-Mode`, not
  every `Sec-Fetch-*` header.
- Events' read service does not have "the same posture". It is loopback-only
  and refuses cross-site requests and foreign origins, but admits a
  same-origin page on its own loopback port.

Q-1's disposition concerns Charter and stands.

*Since 24 December 2026* (**Decided**, as relayed: "Operator and K4::Navigator
disposition, 24 Dec 2026, relayed by the Root Dispatcher"; the Operator
acting as Architect, as the message states, and confirmed first-hand in
the landing session of pull request 146; [disposition](../context/architect-disposition-2026-12-24-front-door-ii.md)).
**All eleven questions are resolved.** Each row gives the disposition in its
own words, shortened, and what it leaves. The table above is kept as it was
raised.

| | Disposition, as relayed | Left |
|---|---|---|
| Q-1 | "Accept a thin, stateless same-origin host provisionally. It is a transport adapter, not another governance backend." | Resolved, provisionally; may be revisited |
| Q-2 | "Initial delivery targets local, single-operator use. Multi-user authorisation semantics belong to Charter and are deferred." | Resolved. Multi-user authorisation is Charter's, deferred |
| Q-3 | "Retain `open-kitty/pack-composer`. Selectively reconstruct its implementation, preserving useful presentation components and retiring the competing backend. Correct outdated ecosystem references." | Resolved. Correcting Charter's references is Charter's own practice |
| Q-4 | "Ordinary unsaved frontend state suffices. No dedicated draft persistence mechanism." | Resolved |
| Q-5 | "Consume Open Packs' published registration index. Charter remains authoritative for registered packs." | Resolved |
| Q-6 | "Present the information Charter actually provides. Do not reproduce composition or resolution logic in the frontend." | Resolved |
| Q-7 | "Charter owns its operational documentation. Open Packs distributes discoverable skills and toolguides referencing it." | Resolved |
| Q-8 | "Defer until actual usage demonstrates a requirement. No competing operational adapter." | Resolved |
| Q-9 | "Reject a temporary lane-bound Mission Status adapter. Address the underlying contract during Events evolution." | Resolved. The contract is preserved below as a dependency |
| Q-10 | "Angular initially, Atomic Design, feature-local signals and RxJS where useful. Defer shared packaging and federation decisions until justified by actual consumers." | Resolved. Shared packaging and federation wait for actual consumers |
| Q-11 | "The Operator explicitly volunteers as the first customer." | Resolved |

*Note, 25 December 2026.* Team Kitty, the classification Q-3 quotes from
Charter's documents, is retired, with its "Multiplayer Mode" consumer line
and with Build Kitty and Brain Kitty: the Operator's ruling D1 of
25 December, confirmed first-hand by the Operator on 26 December 2026, in the Operation Curator session (*evidence* of the relay: [Core documentation reconnaissance debrief](https://github.com/open-kitty/spec-kitty/blob/f86ddb69ff98661e660f1fc5325b9dcd8b2449cd/kitty-ops/research/01MAQBMWGQCHC7EC8QG73S1K32/debrief/core-docs-debrief.md), Part C.2, at `open-kitty/spec-kitty@f86ddb69`). The
[ecosystem portfolio](../architecture/ecosystem-portfolio.md) takes the
place of the product lines. Team Kitty also leaves the maintained Events
ecosystem with hosted SaaS and Zeitgeist infrastructure
([Operation Ghost Town dispositions](../context/architect-disposition-2026-12-26-ghost-town.md)).
The rows above keep the name as a quotation
of Charter's text at the time; correcting Charter's references stays
Charter's own practice.

**Also recorded by the same disposition.**

- **A preserved architectural dependency: the Events finding.**
  - *What was found:* Events' Mission Status contract "embeds Core's lane
    vocabulary and lacks a lifecycle-definition reference". This
    corroborates
    [Operation Crossroads](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/README.md)
    and Golden Calf, which has no research record in Wayfinder at this
    revision. It is named in the
    [Afterimage retirement commission](../context/architect-commission-2026-12-23-afterimage-retirement.md).
  - *Intended direction:* "lifecycle-agnostic operational facts and status
    projections, with definition identity and authored semantics obtained
    from Charter".
  - *What the frontend must not do:* "reconstruct the FSM, adjudicate
    transition legality or assume all undertakings are software
    development".
  - *Next:* "Departure's execution journeys inform later Events design."
    There is "No temporary adapter, and no new release prerequisite."
- **Not requirements.** "The research's implementation options are not
  mandatory requirements: intent tables, universal Result wrappers and
  contract-pin enforcement."
- **Evidence kept apart.** "Keep pre-release experimental evidence clearly
  distinct from demonstrated consumption of the released composition." The
  research's Charter evidence is pre-release throughout.

## Raised on 25 December 2026

### The definition a row carries

**Decided** ([rulings and answers](../context/architect-rulings-2026-12-25-events-ledger-and-write-route.md), confirmed first-hand;
[disposition of Events 402](../context/architect-disposition-2026-12-25-events-402-undertaking-progression.md), D). "Every row carries `definition`,
Mission-level rows included" (ruling 2). "Progression under an executable
definition carries its actual definition identity and revision" (D1), and
"A different definition may be adopted only through an authorised change
that preserves historical provenance. Do not silently reinterpret previous
events" (D2). On a Mission-level row, the Architect chose the Mission Type
definition as frozen at creation, with its fingerprint; the part naming a
lifecycle names the definition's Mission-level progression, or becomes
optional. "Events' shape changes; nothing is invented."

**Decided** later on 25 December 2026 ([rulings on the write contract](../context/architect-rulings-2026-12-25-events-write-contract.md),
confirmed first-hand). A definition-less row carries "a declared `ungoverned`
or `user-defined` marker plus an optional label". So a legitimate
definition-less operation declares that no definition applies, and no
reference is fabricated (D1).

*Before the ruling*, Wayfinder recommended a form distinct from a reference,
and a name other than "ungoverned", because ungoverned operation "supplies a
definition explicitly, through the same executor boundary". The Architect
chose both names. Which marker fits which case, and the exact form, are the
Events contract's.

*Since 26 December 2026* ([ruling on the full cut](../context/architect-ruling-2026-12-26-events-full-cut.md)): the Python models
cited below are retired. The published OpenAPI contracts are authoritative,
so the evidence below describes a superseded representation.

**Evidence of the gap**, at stated revisions; evidence, not intent.
`DefinitionReference` requires three non-empty strings, including a
`lifecycle_id`, and has no absent form
([`definition_reference.py`](https://github.com/open-kitty/spec-kitty-events/blob/39ec1d27b4f9abeb8f1eec0d705a23ae1942c1f2/src/spec_kitty_events/definition_reference.py),
lines 49 to 81, at `39ec1d2`). Three of the four operational fact types
carry no `definition`. At Core `5b203a2e`, Mission creation records no
definition reference or fingerprint, although the frozen definition's
`provenance.yaml` holds both
([`mission_payload.py`](https://github.com/open-kitty/spec-kitty/blob/5b203a2e/src/specify_cli/core/mission_payload.py),
lines 53 to 93). None of this was run here.

### Where an undertaking's records are kept

**Raised** on 25 December 2026 by the Architect's ruling on
`spec-kitty-events` issue 404 ([source record](../context/architect-rulings-2026-12-25-events-reads-and-storage-boundary.md), confirmed first-hand).
The ruling sets Events' storage boundary: a configured root with no git,
identity from the rows, and an Events-owned lock scoped to the ledger file
([the Events write port](#the-events-write-port-and-cores-append-module)).
It keeps one exception: "the read listing and the unscoped stream stay as a
stated exception, pending an architectural decision (likely an undertaking
storage domain)". In the Operator's own words when the ruling was given, as
the Events implementer reports them: "leave them for now, they will likely
move to the mission/undertaking storage domain / module. Still undecided.
The specs, plans, etc. are still written as now. Only events are sent to
the event service writer ( for now ). pending architectural decision."

**The question.** How are an undertaking's records found and listed
without reading Core's layout? Should that belong to an undertaking storage
domain, and to whom? Until it is answered, the read listing and the
unscoped stream may still find records through Core's layout, as a stated
exception. Section F of the
[disposition of Events 402](../context/architect-disposition-2026-12-25-events-402-undertaking-progression.md)
rules that out for everything else: "Events must not discover its records by
interpreting Core's directory conventions, 'meta.json', or Git topology".

**Partly decided in direction, later on 25 December** ([persistence and checkout independence](../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md);
[rulings on persistence and continuity](../context/architect-rulings-2026-12-25-events-persistence-and-continuity.md)):
Events owns the whereabouts and durability of event records, not Core.
Use a repository-scoped configured service arrangement for the present
rebuild; the consumer's checkout is immaterial to storage addressing.
The earlier convention of caller-supplied physical ledger location is
superseded. *Later the same day* ([rulings on the write contract](../context/architect-rulings-2026-12-25-events-write-contract.md),
confirmed first-hand): "the listing comes from the service's own storage",
so the read listing no longer depends on Core's layout. As the option the
Operator chose describes it, the unscoped stream also enumerates the
service's own storage. That leaves the stated exception with nothing to
cover; Mission display fields wait for the storage-domain decision. Custody of other
artefacts and default coordination-record placement remain separate
([the default placement of coordination records](#the-default-placement-of-coordination-records)).
*Since 28 December 2026:* how Core finds, writes and publishes those other
artefacts today, and the questions that leaves, are in
[the questions left by Operation Left Luggage](#questions-left-by-operation-left-luggage).

**Future design, not a delivery prerequisite.** Events issue
[417](https://github.com/open-kitty/spec-kitty-events/issues/417) is
reported filed for a shared service with several projects. Registration
using the existing activation/project identity and selecting the storage
location/type are the Architect's initial design direction. The authority
to register, identity scope, isolation and storage guarantees remain to
be designed before implementation. No shared-service requirement, new
provider or new Charter dependency in the present rebuild.

## Raised on 28 December 2026

### Questions left by Operation Left Luggage

**Source.** [Operation Left Luggage](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-left-luggage-2026-12/README.md)
(research evidence) traced how Core `main` at `b003da20` resolves the
destination roles, workspaces and an undertaking's authored material, and
where that material is written, read and published. It did so for
[wayfinder#180](https://github.com/open-kitty/wayfinder/issues/180), against
the candidate decomposition of 28 December 2026, which the Architect endorsed
for further design only. It found no single resolution mechanism, identity
and the Target inferred from where a command runs, and a reconstruction
(Core issue 8538, S1b) that retires the status half of that machinery and
not the artefact half. Its
[debrief](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-left-luggage-2026-12/debrief.md)
proposes five refinements to the candidate (R1 to R5), keeps the opposed
review's dissent beside them, lists ten simplification opportunities (LL-1
to LL-10), and leaves the questions below. A line
beginning **Recommendation** is the research session's, and nothing more.
Nothing here is a commission, and no release prerequisite is added.

| | Question | What the evidence shows | Bears on |
|---|---|---|---|
| Q1 | Is undertaking custody a new logical responsibility, or the holding part of the Decided work-context concern? | Custody's seat in work context is **Decided** ([custody and continued availability](../architecture/domain/placement-and-lifetimes.md#custody-and-continued-availability)), "No domain is added"; the candidate names undertaking custody next to coordination without saying which. The opposed review holds that no new capability is needed yet. **Recommendation:** part of work context. **Answered in direction on 28 December 2026** ([source record](../context/architect-answers-2026-12-28-left-luggage.md), first-hand): part of the work-context concern. | [Custody, the operational record and the Coordination destination](#custody-the-operational-record-and-the-coordination-destination) |
| Q2 | Does "undertaking identity" mean the Undertaking's identity, independent of its arrangement, or the Mission's `mission_id`? Are Governed Operations and their Op records in scope? | `mission_id` identifies one Mission arrangement; Governed Operations are keyed by invocation id under `kitty-ops/`; an Undertaking may see several arrangements in succession ([who is the authority for what](../architecture/domain/information-ownership.md#who-is-the-authority-for-what)). Core finds a Mission by its `meta.json` on disk here, the largest defect cluster found. **Recommendation:** the Undertaking's; `mission_id` as today's addressing identifier; the creator mints, custody holds the index and resolves. **Answered in direction on 28 December 2026** ([source record](../context/architect-answers-2026-12-28-left-luggage.md), first-hand): the Undertaking's own identity; Governed Operations in scope. | Answering for an Undertaking |
| Q3 | Wayfinder treats plan and task documents as derived from coordination's facts; Core derives Work Package facts from the documents. Which direction is intended? | Work Package identity comes from `wps.yaml` and `tasks/WP*.md` in Core; `tasks.md` is regenerated. A custody holding "authored working material" would hold Core's de facto authority over Work Packages. **Recommendation:** Wayfinder's direction, reached through the reconstruction's recorded definitions and facts, not through custody. **Answered in direction on 28 December 2026** ([source record](../context/architect-answers-2026-12-28-left-luggage.md), first-hand): facts are authoritative. | [Who is the authority for what](../architecture/domain/information-ownership.md#who-is-the-authority-for-what) |
| Q4 | Does "keep today's file-based arrangement" mean committed objects at declared refs, with identity independent of the checked-out branch, or working-tree files? And where does an arrangement declare a shared custodian? | Core reads the working tree; a read of Missions from refs exists but only the doctor uses it. A local binding cannot be kept from bypassing a shared authority unless the arrangement says whether one exists. **Recommendation:** committed objects at declared refs, working-tree reads labelled; the Git remote is the shared authority until a hosted custodian is commissioned, declared in the arrangement statement. | [The default placement of coordination records](#the-default-placement-of-coordination-records) |
| Q5 | Is custody a module of the composed product (composition A) or an independent component (B, by the Events precedent), and is an HTTP adapter wanted before a consumer integrates? | The superseded in-process binding of Events was a second implementation of an independent component's authority, not an adapter over one. The earlier dashboard's artefact routes had a security record (#4249, #4768, #6422 in Core). **Recommendation:** a module with a published contract; a CLI verb with `--json` first, the loopback adapter when spec-kitty-events#455 integrates. **Not answered on 28 December 2026**: "Undecided yet, pending investigation results, trade-off, and discussion" on [Open Kitty discussion 20](https://github.com/orgs/open-kitty/discussions/20) ([source record](../context/architect-answers-2026-12-28-left-luggage.md)). **Settled in part on 30 December 2026** ([source record](../context/architect-disposition-2026-12-30-execution-service.md)): no requirement to embed custody in Core's CLI first, so the recommendation's sequence is superseded, and the CLI is itself a consumer of the execution service. What stays open is [below](#the-execution-service-what-the-direction-leaves-to-design). | [Where an undertaking's records are kept](#where-an-undertakings-records-are-kept) |
| Q6 | Does custody ingest what performers write in a working place, or do performers write through custody? | Agents write spec, plan, research and work-package bodies directly; Core scaffolds, validates and commits them, deciding the partition again by path. Concurrent authorship (#163) argues for a read-only first slice. **Recommendation:** ingest, and only after a read-only slice. | [Harness adaptation](../architecture/logical-architecture.md#harness-adaptation) |
| Q7 | For a decision that cites an uncommitted artefact, is a content hash enough to keep the revision distinguishable, or must the revision be retained? | `spec.md` is uncommitted by design while empty, `meta.json` can stay untracked on a protected Target, and agents commit when they choose. **Recommendation:** a hash, with the arrangement saying that it does not retain. | [Presence](../architecture/domain/placement-and-lifetimes.md#presence) |
| Q8 | May a non-eligible or credential-named artefact be answered as absent, or must the caller learn that something is withheld? | Events' earlier artefact read answered it as absent, so that it could not be used to find secret files; the commission asks to distinguish absent from inaccessible. **Recommendation:** absent, stated in the contract; inaccessible means a place that cannot be reached. | The first consumer slice |
| Q9 | Are review narratives, acceptance and issue matrices and tracer files custody documents in the Coordination role, or facts for Events? Where do Op records belong: with the invoking checkout, with the project, or as Events facts? | They ride the coordination branch today and are projected onto the Target at consolidation; S4 replaces predicates over Git windows, not this placement. Op records follow whichever checkout ran the command and are found by searching every worktree; no reconstruction slice covers them. **Recommendation:** documents in custody, their verdicts facts; Op records decided separately. | [The Events write port and Core's append module](#the-events-write-port-and-cores-append-module) |

**Bearing on related entries.** For [where an undertaking's records are
kept](#where-an-undertakings-records-are-kept) (#164): the defects are in how
authored material is found, not where it is stored, so moving it first is
not indicated. For #165, a shared Git and persistence library: the need for
shared primitives is shown inside Core, and the needs of Events (a configured
root with no Git) and of custody in the Git arrangement differ, so a library
shared across repositories is not shown to be needed. For the
[Coordination destination's records](#custody-the-operational-record-and-the-coordination-destination):
since the rulings of 25 December, *in Wayfinder's reading*, the three-way
split is in effect taken for event facts, which is the Architect's to
confirm; for the kinds of authored material Q9 names, the question stays
open.

### Questions from Core S1b-α

**Source.** Core's reconstruction session S1b-α raised five questions on
successor behaviour. They were
[checked and mapped](../context/core-s1b-alpha-questions-2026-12-28.md)
(evidence), and the Architect
[answered two](../context/architect-answers-2026-12-28-landing-and-approval.md)
on 28 December 2026. What stays open:

| | Question | What is known | Who takes it up |
|---|---|---|---|
| SA-1 | Should undertakings land as a whole by default? If parts may land, what must hold first, what is finally accepted, and what happens to landed parts if the rest is abandoned? | Landing in parts is ruled for S1b-α only. The Architect questions "the 'all undertakings land as a whole' idea". A [Candidate](../architecture/domain/collaboration-catalogue.md) lets incorporation run "per Work Package or per arrangement". Joining S1b-α's lanes needed conflict resolutions that no work package's approval covers. The Mission's records stay on its own branch until all its parts have landed (an interim ruling in Core), so for a while the Target holds the content without its record. *Added 28 December:* the Operator ruled, for Core's implementation of transition actions, that Core executes an edge's authored `land` actions inside consolidation, which stays the incorporation boundary, and that several land actions in one incorporation are one landing. As an interim implementation it leaves this question open ([rulings](../context/operator-rulings-2026-12-28-core-transition-actions.md)). Ruling 2 there supersedes Core's "Record, don't execute" Decision Moment of 26 December. | The Architect |
| SA-2 | When approved work is carried onto a changed base, who judges whether something it depends on changed, and by what? What of work that was edited or reconciled on the way? | **Answered in direction:** for unedited work, the approval stands unless a dependency moved. An identical file tree does not show that. Core's accepted ADR 2026-10-04-5 binds approval to a commit and would need an amendment. *Added 28 December:* the Operator ruled that Core pull request 8626 lands with its history cleaned, so its 8 approval-stamp commits will not be on `main` and the review of the integrated result takes their place ([addendum](../context/core-s1b-alpha-questions-2026-12-28.md#addendum-28-december-2026-how-8626-lands)). One instance, not a general rule: for that integrated landing, the review evidence attaches to the reviewed result, not to the lane-approval commits. The loss is chosen, so it is no case for approval keyed to content; that mechanism (candidate 2) is still not commissioned. | The Architect for who judges; Core for the mechanism |
| SA-3 | Does a "consolidation" in the Events 13 `LandingFact` include a landing by pull request? | The schema accepts one per work package; its description speaks of "a consolidation", and it has no field for the pull request. Core's C-010 makes landing the action of the authored `approved -> done` edge, which a pull-request landing bypasses. *Added 28 December:* under the Operator's rulings on transition actions, Core executes `land` only inside `consolidate`; Core pull request 8680 gives a pull-request landing no way to take a land edge, so the question is untouched ([rulings](../context/operator-rulings-2026-12-28-core-transition-actions.md)). | Events for the contract's meaning; Core as the producer |

### Standing authority to land low-risk changes

**Open.** Should a class of low-risk changes be allowed to land without a
direct confirmation each time, and in which repositories?

- **Today.** No such authority is granted. In Wayfinder only the Architect may
  instruct a merge
  ([repository governance](../operations/repository-governance.md#authority-to-instruct-merges));
  asked on 28 December 2026 whether others may
  ([decision](../context/architect-decisions-2026-12-28-required-review-and-merge-authority.md)), the Architect
  answered "None for now". Other repositories set their own rules.
- **Where the question comes from.** The
  [trial of 28 December 2026](../context/architect-disposition-2026-12-28-constraint-aware-delivery.md),
  as relayed, names it as "a candidate for the Operator to define and revoke
  explicitly" and says it is "NOT granted". The Operator's
  [requirements of the same day](../context/operator-requirements-2026-12-28-shared-context-and-authority.md),
  first-hand, call it "a question for the Operator, not a grant".
- **For.** Cloud Kitty's dispatcher, working on Core, proposes it: each
  confirmation of a low-risk change costs the Operator a round trip
  ([evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/constraint-aware-delivery-2026-12/README.md)).
- **Against.** A change that touches only tests or continuous integration can
  remove the sole protection of a critical guarantee, so kinds of file are a
  poor test. The Custodian Lab's dispatcher, who also names the Operator's
  attention as the limit, proposes grouping decisions instead.
- **Terms the relayed text attaches.** Judge by consequences and actual scope.
  Contracts, security, releases, overrides and consent that an environment
  requires stay direct decisions.
- **Who takes it up.** The Operator, for each repository; for Wayfinder, as
  the Architect.

## Raised on 30 December 2026

### The execution service: what the direction leaves to design

**Decided in direction**
([disposition of 30 December 2026](../context/architect-disposition-2026-12-30-execution-service.md)):
a persistent operational execution service, with execution and undertaking
custody distinguished, and Core's CLI as a consumer. *Favoured* "where
practical": extracting capabilities step by step over untangling the incumbent
first. *Endorsed* as a first increment, not commissioned: read-only custody.
The candidate design is
[execution domain decomposition and undertaking custody](../design/execution-domain-and-undertaking-custody.md).
Nothing here is a commission or a prerequisite of the Core cutover.

The disposition names the first five as design concerns. The other four are
this page's.

| | Open | What is known |
|---|---|---|
| ES-1 | Implementation language | Nothing is chosen. An outside consumer, Ocelle Studio, asks for a jar that works on macOS. The [local assessment](https://github.com/open-kitty/wayfinder/blob/main/docs/research/execution-service-assessment-2026-12/README.md) suggests starting in Python inside Core, because the rules for where documents are kept are Python there and a second implementation would duplicate them "unless Core also reads through it". Under the direction Core's CLI does read through the service, so that exception may apply once the reads have moved. |
| ES-2 | Repository placement | Nothing is chosen. |
| ES-3 | Deployment topology: one service or several, one per project or shared, who starts it, how a caller finds it, and what works offline | Execution and custody are distinguished as responsibilities, which does not make them two services. A caller that must first start a service is the cost Left Luggage found in composition B. The same questions are open [for Charter](#who-starts-the-charter-service). **Answered in part, 1 January 2027, as relayed** ([disposition](../context/operator-disposition-2027-01-01-custody-service-lifecycle.md)): a caller reuses a configured or running service, and otherwise Core provisions and starts it on demand, without starting and stopping it for each command. One service or several, and one per project or shared, stay open. |
| ES-4 | Revision semantics: which state a read answers from, and how a revision is named and kept | Q4 and Q7 [above](#questions-left-by-operation-left-luggage). Ocelle Studio asks for a document as it was when a phase was reviewed. The local assessment suggests a Git commit with a content hash, and uncommitted drafts only on request and marked. Whether Events records enough to tie a review to a revision was not checked. |
| ES-5 | Authoritative undertaking identity: who mints it, where it is recorded, and how it relates to `mission_id` | Answered in direction: the Undertaking's own identity, with `mission_id` as today's addressing identifier (Q2 above). Its realisation is open. |
| ES-6 | Freshness and concurrency in a process that outlives one command | The experiment the disposition accepts "does not establish production readiness or concurrent execution correctness". Which observations may be reused within an operation, and which must be repeated immediately before a change, has to be said per guarantee. Agents edit files and move branches directly, so a resident process must notice that or read again. |
| ES-7 | What is extracted after custody, and when each displaced path in Core is retired | [Retirement order](../context/architect-clarifications-2026-12-29-retirement-compatibility-reachability.md#1-retirement-order) applies: a competing mechanism goes before the transfer or together with it, and a working route remains throughout. |
| ES-8 | How far work depends on the service | Keystone D8 says to avoid "compulsory runtime mediation" ([definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution)). The disposition says standalone operation "must not become a justification for retaining competing authoritative implementations". A design has to satisfy both. **Answered in direction, 1 January 2027, as relayed** ([disposition](../context/operator-disposition-2027-01-01-custody-service-lifecycle.md)): "No permanent alternative Python implementation is authorised." A command that needs custody refuses, truthfully and with what to do, when it is unavailable; Java is no prerequisite of unrelated commands. Open: how the service and its runtime reach Linux, Windows and macOS hosts. A supplied JVM runtime, one of the alternatives named, would need [ADR-0010](../adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional.md) decision 3 reconsidered. |
| ES-9 | *Answered 30 December 2026.* Whether the service is Core's executor made persistent, or a component beside Core | Core's executor made persistent ([the Architect's answer](../context/architect-approval-2026-12-30-execution-service.md)). [ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md) stands: Core keeps the execution of work and the operational decision, and its CLI becomes a client of the service. |

**Bearing on related entries.** #164 (where authored material lives) and #165
(a shared Git and persistence library) stay open. *This page's reading:* a
custody capability that answers by identity could come before either, since its
consumers would not depend on where the material is kept. That rests on a
recorded identity index, which Core lacked at the research's pin.

## Raised on 2 January 2027

### The field-study disposition: what the direction leaves to design

**Decided in direction**
([disposition of 2 January 2027](../context/architect-disposition-2027-01-02-ecosystem-field-study.md)):
the instrument follows the undertaking; expectations about Missions and Ops
belong to repository governance; discovery across a repository does not permit
mutation of other sessions' work; records say what happened. *Envisaged*: a
baseline governance check-in through Charter, provisioned with each
activation. *Preferred*: Charter-provisioned material as the applicable
guidance authority. *Favoured*: an undertaking ULID with a readable name,
resolved through the Execution service. Nothing here is a commission.

The disposition names the check-in interaction, provenance, freshness and
offline behaviour as design concerns (FS-1, FS-3, FS-4) and says the
relationship in FS-2 "needs to be explicit". The projection part of FS-3, and
FS-5 and FS-6, are this page's.

| # | Question | What bears on it |
|---|---|---|
| FS-1 | The check-in interaction: what a performer asks, what it gets back, and through which surface | The disposition lists five things it should establish. It "must be available independently of an undertaking's lifecycle" and "should not itself require an elaborate tracked procedure". Whether it needs anything beyond what an activation and the existing read surface already give is not settled. |
| FS-2 | How repository-authored guidance relates to Charter-provisioned material | "Repository-specific authored guidance remains legitimate. Its relationship to Charter needs to be explicit." |
| FS-3 | Provenance and freshness of provisioned guidance, and of any projection generated from it | Named as design concerns. A generated projection must not become a second, hand-kept source; the field study found the same fact kept by hand in several places and drifting. |
| FS-4 | Offline behaviour | Named as a design concern. The same question is open for [reaching Charter from a short-lived environment](#reaching-charter-and-keeping-events-records-from-a-short-lived-environment). |
| FS-5 | Where the five identities are carried, and who resolves an undertaking's identity | Repository identity, undertaking identity, workspace or checkout, mutation target and revision, and authority are to be kept apart. The ULID through the Execution service is favoured, not decided; see [the execution service](#the-execution-service-what-the-direction-leaves-to-design). |
| FS-6 | How a maintenance operation states its scope across workspaces and shows its effects | "Maintenance operations affecting multiple workspaces must be explicitly scoped and their effects made visible." The component owns the design. |

## Deferred until a stated condition

Questions deliberately set aside. Each keeps its reasoning in its record
and is taken up again when its condition is met. A deferred question is
not an obligation in the meantime.


### Shared operational context and authority

**Deferred** until after Departure II, by the Operator's
[instruction of 28 December 2026](../context/operator-requirements-2026-12-28-shared-context-and-authority.md):
"Design only. Defer further investigation and implementation". It adds
consumer requirements to two open issues, and chooses no design:
[#162](https://github.com/open-kitty/wayfinder/issues/162), how governance and
authority are provisioned, and
[#163](https://github.com/open-kitty/wayfinder/issues/163), a shared canvas for
people and agents in different harnesses.

**What is already decided, and stays.**

- A view derived from authoritative information never competes with it
  ([INV-03](../architecture/invariants.md#inv-03-derived-representations-do-not-compete-with-authoritative-information)).
- When an established *governance* provider cannot be reached, that is
  reported and what needs it is refused, with a transitional exception for
  Core 4.0.0
  ([contracts and the direction of adaptation](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation)).
  Whether the same holds for an authority source is part of #162.
- Charter, Core and Events keep the responsibilities they have
  ([who owns what](../architecture/logical-architecture.md#who-owns-what-in-the-ecosystem)),
  and guidance still reaches an agent in its harness's own form
  ([harness adaptation](../architecture/logical-architecture.md#harness-adaptation)).

*A reading:* the dashboard the requirements ask for would be one realisation of
[operational awareness](../architecture/domain/operational-awareness.md), a
concern Wayfinder already describes.

**The questions kept for then.**

| | Question | For | Already open, at least in part, at |
|---|---|---|---|
| SC-1 | How does a participant find out who holds authority over a matter, its limits, what stays reserved, and whether a delegation was changed or withdrawn? | #162 | [Authority sources and delegation scope](#authority-sources-and-delegation-scope) |
| SC-2 | How are relayed information, a proposal, an authorised decision, a recorded fact and a consent a platform requires told apart where they are shown together? | Both | The same entry, for what is declared against what is established |
| SC-3 | Should low-risk work have a delegation that can be revoked, judged by consequences? | #162 | [Standing authority to land low-risk changes](#standing-authority-to-land-low-risk-changes) |
| SC-4 | What shared picture do people and agents in independent harnesses need (work, owners, dependencies, contested surfaces, blockers, decisions waiting, what limits the flow), and how does it show what is stale, unavailable or uncertain? | #163 | [What operational history is authoritative for](#what-operational-history-is-authoritative-for) |
| SC-5 | How are updates, handoffs, revised instructions and acknowledgements attributed and recovered, so that the Operator is not the relay? | #163 | [Coordination needs behind the relay burden](#what-the-design-does-not-yet-answer) |
| SC-6 | How is review evidence found, and its applicability to this contribution and its integration judged? | #163 | [SA-2](#questions-from-core-s1b-α) |
| SC-7 | How do participants recover decisions, rationale, findings and correspondence, with source and supersession, and tell history, current authority and unverified recollection apart? Who may read what? | #163 | Not found |

*A reading:* who answers, decides and acts is described under the
[organisational domain](../architecture/domain/organisational-domain.md),
a draft page.

**To settle when it is taken up.** Three points the reconciliation found:

- *"Authorisation semantics".* The requirements place these with Charter. The
  decided allocation gives Charter the semantics of established governance and
  says that it does not own organisational authority. Whether they fit depends
  on which is meant; the Operator should say before a design relies on it.
- *Departure II* is named in Wayfinder as an exercise by a consumer of the
  released ecosystem. Its scope and completion are not recorded here, so
  nothing says how to tell that this condition is met.
- *The "already proposed" experiments* across harnesses and with scoped
  delegation, which the requirements would extend, were not found by a
  search of Wayfinder. The nearest is the
  [composition experiment](./composition-experiment.md), which is not shown to
  be the source.

**Bearing on other questions.** Where artefacts are kept
([#164](https://github.com/open-kitty/wayfinder/issues/164)) and a shared Git
and persistence library
([#165](https://github.com/open-kitty/wayfinder/issues/165)) are related and
not prejudged. The account of the messagebox test that #163 asks for still
comes first there, within that experiment's distribution limits. The
requirements rule out a mandatory scheduler, a new orchestrator, a permission
engine, a custom hook stack, a universal event bus, a prescribed central
database, identity surveillance, and a board that people must keep up by hand.
They also describe a later trial with consumers, and ask that it not be judged
by dashboard activity or throughput alone.

Nothing here is a commission or a release prerequisite.

### Model Atlas and GapDB: deferred intellectual capital

**Deferred** until actual demand shows a need. In the words of the
[evaluation of 25 December 2026](../context/operator-evaluation-2026-12-25-ecosystem-curation.md), Operator-endorsed and confirmed
first-hand: "Neither repository requires an integration experiment or a new
release at present."

**The questions kept for then.**

1. *Descriptive capability evidence.* A candidate relationship: observed
   capabilities with provenance (Model Atlas, or a future evidence
   capability), behaviour observed in experiments (Muster), applicable
   expectations (Charter), and the choice of a performer by the responsible
   consumer. Who would hold each, and through which boundary? The
   relationship "is a candidate relationship, not an accepted integration
   design, a prerequisite for Charter, or a commissioning of a new selection
   service".
2. *Coordination beyond Git.* GapDB's lessons on acknowledgement, resource
   ownership, recovery and conditional changes. Where, if anywhere, do they
   apply? They "are not reasons to extend Charter or Events into a
   coordination engine". See also
   [where an undertaking's records are kept](#where-an-undertakings-records-are-kept).

What is kept meanwhile, and the dispositions, are on
[ecosystem portfolio and stewardship](../architecture/ecosystem-portfolio.md#deferred-intellectual-capital).
Nothing here is a commission.
### Reconciling diverging records of progression

**Deferred** until Core adopts Events 13, the 13.x release line of
`spec-kitty-events` (the research found Core pinned to
`spec-kitty-events>=11.5.0,<12`). The
Architect selected, on 18
December 2026, "Accept the interim risk (Recommended)": "Record the risk
as accepted for the interim in #85, and keep the design question open
for when Core moves to Events 13. No new work." The Architect confirmed
on 19 December 2026 that the selection stands
([source record](../context/architect-direction-2026-12-18-reconciliation-research.md)).

**The risk accepted for the interim.** Under Core's forced rejections, a
concurrent approval can be set aside without trace. The reasons given:
no real Core log contains the case, and Core's merge driver flags it
where it runs; the research notes that the second holds only on the
driver's path.

**The questions kept for then**, put in the
[research record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/reconciliation-event-2026-12/README.md#7-constraint-questions-for-the-architect),
section 7, with its design alternatives in section 6:

1. Is an approval a consequential decision in the sense of the
   direction's "Ensure that convergence does not come at the expense of
   silently discarding a consequential decision"? The rule stands; only
   its reach is open.
2. May consumers act on a state the fold chose while a divergence is
   unresolved?
3. Is the reconciler's report and the holder's decision one record or
   two?
4. Does coordination validate the authority of a record that sets rows
   aside?
5. Which arrangement declares convergence across clones, with what
   witness?
6. Is the trigger the move to Events 13, or also Core ceasing to force
   rejections? The research proposes both; the selection names the
   first.
7. Scope: the record of progression only, a shared vocabulary, or a
   shared mechanism?

The direction of the same morning stands meanwhile: Core's forcing
behaviour is "an interim implementation arrangement, not a ratification
of the long-term semantics of force", and "The event ledger must not
acquire responsibility for selecting the operationally correct outcome
merely because it detects the conflict."

*Since 21 December 2026.* The [rulings](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), section 6, keep this
deferred and add: distinguish "record consistency from lifecycle
legality and decision authority; existing interim risk disposition is
not the final design". Nothing here is decided by them.

*Since 25 December 2026.* The
[disposition of Events 402](../context/architect-disposition-2026-12-25-events-402-undertaking-progression.md)
agrees and keeps this deferred: Events is to "Report inconsistencies
without adjudicating conflicting operational outcomes" (E4), and
concurrent progression "remain[s] deferred".

### How higher-level coordination is realised, and the Orchestrator

**Deferred** until a concrete consumer journey or contract shows a
coordination need that performers working from guidance do not meet. (A
second trigger, a decision on whether the incumbent's machine interface is a
commitment of the 4.x line, is answered below.) As relayed on 22 December 2026: "Defer
realisation choice; reuse Clockwork and higher-level coordination research,
no presumption of existing loop retention or new service"
([source record](../context/architect-disposition-2026-12-22-crossroads.md),
row Q9; a direction on handling the queue, with no separate first-hand
confirmation by the Architect).

**The question kept for then.** By what means higher-level coordination is
realised. What becomes of the external Orchestrator is answered below. The
allocation of responsibilities is not reopened: it is on
[operational coordination](../architecture/domain/operational-coordination.md),
and the four external systems Clockwork compared stand as architectural
reference
([rulings of 20 December 2026](../context/architect-rulings-2026-12-20-outstanding-decisions.md#109--external-systems)).

**What is known meanwhile**, as evidence. Core's guide calls the
Orchestrator experimental and not a supported route for 4.0.0. Crossroads
found that acceptance refuses the Missions it drives because one identity
is recorded for implementer and reviewer, and that nine of its ten
end-to-end tests pass against Core's machine interface with the suite
unedited
([research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-crossroads-2026-12/orchestration.md)). Its candidate dispositions
there are candidates. Nothing is retained or retired by this entry, except
as decided below.

**Decided: the machine interface.** On 25 December 2026 the Operator decided
that Core withdraws its machine interface `orchestrator-api`, that the
Orchestrator and `spec-kitty-mcp` are archived, and that the Architect records
the withdrawal here
([source record](../context/operator-decisions-2026-12-25-orchestrator-api-withdrawal.md)).
On 26 December 2026 the Architect approved this closure, as proposed,
first-hand in the landing session. So:

- the question "whether the incumbent's machine interface is a commitment
  of the 4.x line" is answered *no*, and is no longer a trigger for this
  entry;
- Crossroads' kept item "a programmatic surface for external drivers and
  agents that versions honestly" is dropped rather than kept;
- what becomes of the external Orchestrator is answered: it is archived.

How higher-level coordination is realised stays Deferred, on the first
trigger alone. Core records its side in its own decision record (evidence:
open-kitty/spec-kitty issue 8569).

## Candidate answer recorded

Six entries. The direction is decided, the reference states a Candidate
answer with its alternative, and the decision is the Architect's to take
when a first consumer depends on it.

### Who answers for an Undertaking and who accepts a result

**Decided**
([disposition](../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.2): an Undertaking should have an identifiable accountable party.
Accountability, responsibility for the work, authority to assess and authority
to accept are distinguished and may rest with one actor. No mandatory
separation of duties. Authority that is not established is not manufactured.

**Decision.** What falls to the accountable party where the context names
nobody else; and when a disposition exists.

**Candidate.**
[The accountable party](../architecture/domain/organisational-domain.md#accountability-for-an-undertaking)
judges fulfilment, replaces a coordinator, is the last holder of open
obligations and is where "acceptance authority not established" is
referred. These are defaults a context may override. When a disposition
exists is stated, with its alternative, on
[the basis of an acceptance](../architecture/domain/organisational-domain.md#the-basis-of-an-acceptance).

**Alternative.** Each default left to the context and "not established"
otherwise, which can leave a half-done operation ownerless.

**Still open.** Who the accountable party is where the context does not
say; whether delegation moves accountability.

**Depends on it.** Who holds what is outstanding when an arrangement ends;
replacing a coordinator; the resting answer "no disposition stated", which
every readout must show as ordinary; delegated fulfilment; the addressee
of the referral and termination journeys (UJ-10, UJ-11).

Sources: UK-57, UK-65, UK-14, UK-31, UK-35, UK-58, UK-04; DA-08, DA-10;
Hidden Treasure F-08.

*Since 21 December 2026.* The [rulings](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md), section 6, keep this
open: "identify accountable party, authority and relevant disposition
without mandatory separation or new organisational machinery. Defaults
and delegation still to be discussed." One more thing now depends on it:
who may authorise moving running work onto another executable definition
([work in flight](#whether-work-in-flight-keeps-its-definition)).

### Who keeps an established dependency available

**Decided**
([disposition](../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.4): an established dependency has an identifiable dependent, an
identifiable provider or responsible party, a description of what must remain
available, and conditions under which it is satisfied, transferred,
substituted or discharged. No universal registry, declaration ceremony or
indefinite retention.

**Decision.** What counts as established, and what a custodian does when
it cannot ask.

**Candidate.** The four elements apply to
[availability dependencies](../architecture/domain/work-packages-and-execution.md#dependencies);
an ordering dependency is coordination information with no provider. The
need and the hold are two facts, and a dependency is
[established](../architecture/domain/placement-and-lifetimes.md#established-dependencies)
when the custodian has it where it looks at the time it acts. What a
custodian does when it cannot consult is stated under
[continued availability](../architecture/domain/guarantees.md#continued-availability).
The dependent judges a substitute.

**Alternative.** All four elements for every dependency, which makes a
ceremony of every "after". Or a custodian that cannot ask proceeds and
reports, which permits a loss the dependent could not prevent.

**Depends on it.** The semantics of
[retirement and deletion](../architecture/domain/placement-and-lifetimes.md#retirement-and-deletion);
the breach test of
[continued availability](../architecture/domain/guarantees.md#continued-availability);
holds across Undertakings on anything but version-control references, which
are not designed.

Sources: UK-68, UK-11, UK-13; Hidden Treasure F-02, F-03.

### How expectations from several contexts combine

**Decided**
([disposition](../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.5): combining expectations belongs within the Charter problem space.
A project-level preference cannot silently relax an organisational obligation;
a general preference need not override a deliberately selected one. Neither
"most restrictive wins" nor "most specific wins" is universal. The semantics
are developed through scenarios, and consequential policy is referred to the
Architect.

*Since 21 December 2026.* Precedence among packs within an adopted
closure is decided: it follows declared dependency, subject to authored
integrity, and the required-presence floor is the union across the
closure (Keystone ruling Q1, rulings A and B,
[composing packs](../architecture/domain/knowledge-establishment-and-guidance.md#composing-packs)).
That is not a rule for combining expectations from different contexts,
which this entry keeps open. An organisation's pack has no precedence
by being the organisation's: what must not be relaxed is protected by
authored integrity and required presence, and by who may establish.
Still open: whether those together carry all of what "cannot silently
relax an organisational obligation" asks.

**Decision.** Whether the rules the design used stand, and two policy
points: whether the terms of an Undertaking bind, and what applies where
nothing was selected.

**Candidate.** The six
[rules of combination](../architecture/domain/contextual-governance.md#rules-of-combination).
Terms that an accountable party sets bind within the Undertaking and
cannot relax what a wider authority made binding. Where nothing was
selected, only what the offering scopes to this kind of work applies.

**Alternative.** Terms only select, or bind only where a wider context
empowers them. Where nothing was selected: the whole catalogue, or "not
established" until someone selects.

**Still open.** Whether law, a contract or a client are contexts of the
same kind. The precise definitions of Mission and Governed Operation, and
any governance implications of the names.

**Depends on it.** Selecting and composing a Charter; recording a waiver
or deviation; the standing of a result produced under an arrangement that
was not permitted.

Sources: UK-23, UK-60, UK-24, UK-61, UK-27, UK-01, UK-02; DA-24, DA-26,
DA-27.

### What the lightest arrangement keeps

**Decided:** no compulsory artefact, and progressive formalisation
without restart or duplicated history
([ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md),
Decision 3).

**Decision.** Whether the architecture states a floor for a record of
directly invoked work, and how work and attempt are identified in it.

**Candidate.** The architecture requires no record of work. Where an
arrangement keeps one, it keeps the minimum of an
[Execution attempt](../architecture/domain/work-packages-and-execution.md#execution-attempt),
claims no disposition, and is kept where a successor looks. Work and
attempt are two identities; one value may serve for both where the record
of the first attempt is also the first statement of the work, and every
reference says which it names.

**Alternative.** Distinct work and attempt identifiers in every record:
unambiguous, at one more value everywhere. Or no floor at all, and
"elaborate later" cannot be tested.

**Depends on it.** Elaborating direct work into a Mission by reference;
one derivation of who performed; whether one attempt record serves every
arrangement, which is a
[structural alternative](../architecture/candidate-realisations.md).

### What operational history is authoritative for

**Decided:** the five things about history are distinct, and a history is
not claimed to detect its own truncation universally; see
[five things about history](../architecture/domain/decisions-and-operational-history.md#five-things-about-history).

**Decision.** What "authoritative" promises in each arrangement, and who
checks a record.

**Candidate.** Each fact has
[one authority](../architecture/domain/information-ownership.md#who-is-the-authority-for-what);
where it is represented twice, the arrangement names the witness against which
divergence is found. A record prevails over a derived view, and its absence
establishes nothing. Under
[history integrity](../architecture/domain/guarantees.md#history-integrity)
whoever relies on a record checks it at the moment of relying, and the keeper
also checks it against any witness it already holds. Sufficiency to
reconstruct is a guarantee only of an arrangement that declares it.

**Alternative.** The reader-side check only, which leaves a truncated
record accepted by its own keeper.

**Depends on it.** Where records are kept; recovery design; the wording
of INV-03.

Sources: UK-10, UK-19, UK-20; D-09, D-10.

### Which existing guarantees are supported

**Decided:** existing supported guarantees are not silently weakened
([disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md)),
and existing behaviour is not ratified indiscriminately
([disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
section 4); see
[existing supported guarantees](../architecture/domain/guarantees.md#existing-supported-guarantees).

**Decision.** Which existing guarantees bind, in which form; and whether
each supported arrangement owes a statement of what it provides.

**Candidate.** Six
[purposes, with their form in the Git arrangement](../architecture/arrangement-statements.md#existing-guarantees-and-their-purposes)
on the paths named. Each arrangement a product supports has one
[arrangement statement](../architecture/arrangement-statements.md#what-an-arrangement-declares),
as documentation and not as a gate.

**Alternative.** Every existing entry binds as worded, which would
sanctify incidental behaviour. Or the set stays in component records,
unnamed here. A statement written only on request.

**Depends on it.** The default placement; what a successor arrangement
must keep; who ratifies the set, which is not settled.

Sources: UK-18, UK-38; D-04, D-05; Hidden Treasure evolutionary options,
section 1.

## Can wait for solution design

### Charter matters left open on 12 December 2026

**Decided**
([direction of 12 December 2026](../context/architect-direction-2026-12-12-sense-making-and-charter-boundary.md),
parts 2 and 3): Charter remains a purely deterministic service, and "actors,
whether human or agent, remain responsible for interpreting the
circumstances, assessing applicability and suitability where judgement is
required, and deciding which approaches to use within their delegated
authority"; independent Charter deployment is endorsed, with the deployer
determining the service lifecycle and Core-managed startup a supported
arrangement but not a prerequisite; "Do not assume that the tool consuming
an intellectual artefact must own or publish that artefact." See
[a deterministic service, judgement with actors](../architecture/domain/charter-domain.md#a-deterministic-service-judgement-with-actors).
No change to the 4.0/5.0 release planning is authorised.

**Left open for further design**, in the direction's words:

- "D-A: semantic collaboration contracts." It bears on
  [the contracts Core adapts to](#the-contracts-core-adapts-to).
- "D-C: normative force, contextual preferences and requester discretion."
  *Since 21 December 2026*, decided in part by Keystone D6: force is
  established by adoption and applicability, not by an author's label
  ([statement-level normative force](#statement-level-normative-force)).
- "D-M: ownership and portability of intellectual workflow artefacts."
- "Selection of the initial integration responsibility and transitional
  activation arrangement."
- "Selection of the first dedicated non-software consumer."

The identifiers D-A, D-C and D-M are those of the decision support
prepared for the supplementary commission of 12 December 2026, kept with
its alternatives and recommendations in the
[productivity stack record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/productivity-stack-2026-12/README.md).
They are not this page's earlier D-01 to D-16. The recommendations there
are advice, not decisions.

**Scenario.** "The COBOL-to-Java migration book discussed with [the
Architect's delegate] will serve as a representative mixed-domain
collaboration scenario." *Since* described, as *Candidate*, on
[knowledge, establishment and guidance](../architecture/domain/knowledge-establishment-and-guidance.md)
and, as scenarios S-3 to S-5, on
[collaborations around ways of working](../architecture/domain/guidance-collaborations.md).

**Affected by the deterministic boundary.** Five *Candidate* exchanges
on the [Charter domain](../architecture/domain/charter-domain.md#collaboration)
were written before the direction and give the Charter domain a share in
judging suitability: X-37 (earlier name "Candidate Charter"; restated: see
Charter domain), X-38 (earlier name "Approach
recommendation", asking "Which applicable approaches suit the situation,
and why"; restated: see Charter domain), X-42 (earlier name "Selection
advice request", asking "Which ways of working suit this context?";
restated: see Charter domain), X-39 (Tension explanation: "what each choice would
cost", a trade-off assessment) and X-40 (Reassessment notice: "may make a
selection or activation unsuitable"). The "unsuitable" notification
bullet in the Charter domain's list of notifications and the glossary row
"Value-informed selection" ("identify suitable approaches") are affected
in the same way. They are not rewritten here. A reading consistent with
the direction, offered for the Architect to confirm: Charter returns
structured information and deterministic consequences only, and the actor
assesses suitability. Other pages that conflate applicability and
suitability are read the same way until revised.

**Proposed since, for the Architect to confirm or correct.** The reading
above is now written out as a restatement of X-37, X-38, X-39, X-40 and
X-42 on the
[Charter domain](../architecture/domain/charter-domain.md#charter-composition-exchanges)
page, with the earlier wording kept beside it. Candidate contracts for
"D-A: semantic collaboration contracts" are proposed on
[collaborations around ways of working](../architecture/domain/guidance-collaborations.md),
and the problem they serve on
[knowledge, establishment and guidance](../architecture/domain/knowledge-establishment-and-guidance.md).
Existing realisations are read against them on
[realisations of the Charter responsibilities](../architecture/candidate-realisations.md#charter-realisations-against-the-guidance-responsibilities).
All are drafts.

**Referred with the same decision support, and not addressed by the
direction.** Each has its question, evidence, alternatives and a
recommendation in the record named above. They are listed so that the
worklist is complete, not because anything waits on them today.

| | Question | The proposed pages assume |
|---|---|---|
| D-B | May asking what applies require a recipe and a step as its address? | No: a recipe and a step are one stated circumstance among others. |
| D-D | May an item declare its own precedence over others? | No: precedence is stated by whoever establishes. |
| D-E | Which sources of established expectations does Charter combine, for now? | Those held as packs in layers, said openly. See [how expectations combine](#how-expectations-from-several-contexts-combine). |
| D-F | Is a selection that is not in force a thing in Charter, and does an establishment record its decider and basis? | The proposal is the selector's; an establishment records a stated decider and basis. |
| D-H | Which is the centre as the components evolve: the service, the answer on what applies, or the catalogue as something people read? | Nothing; the pages are written so as not to depend on the answer. |
| D-I | Is "live by default, or an explicit hold" an acceptable reading of revision uptake, and is a hold that cannot be kept told and never dropped? | Yes to both, as Candidate. |
| D-K | Should the intended contract be free of any one consumer's mechanisms? | Yes. Bounded removal of some is already authorised in Charter. |
| D-L | For work a consumer already governs, does authority move once, by responsibility, or by kind? | Nothing. This is the direction's "initial integration responsibility and transitional activation arrangement". *Largely overtaken, for the Architect to confirm:* the first increment is ruled (closeout Q3); "each project must have an unambiguous authoritative governance provider" (Q4); ADR-0007 says the transition of authority "becomes explicit, project by project" (section 7) and states what Core does with and without an established provider (section 3). |

**Decided since, on applicable environments**
([rulings of 12 December 2026](../context/architect-rulings-2026-12-12-applicable-environment-semantics.md),
D1 to D4). In the rulings' words: "Applicability conditions may define
the scope of binding obligations", and "Inapplicability is not an
exemption"; "Combine established and operational environmental
information", and "Do not impose a universal rule that requester-supplied
information may only tighten applicability"; "Preserve uncertainty
explicitly"; "Separate established adoption from operational
applicability". They are reflected on
[knowledge, establishment and guidance](../architecture/domain/knowledge-establishment-and-guidance.md#conditional-obligations-and-adoption).
"Do not interpret these rulings as approval of a particular schema, facet
grammar, migration mechanism or API change."

**Decided since, on intellectual representation**
([rulings of 12 December 2026](../context/architect-rulings-2026-12-12-intellectual-representation.md),
D5 to D10). Pack-declared facets under a
domain-independent grammar; language applicability as one application of
a general capability, as direction; optional considerations that Charter
does not interpret; three states of an author's allowances, with
authorship and governance authority distinct. Deferred by decision:
deriving forces, and conditional steps and forms. They are reflected on
[knowledge, establishment and guidance](../architecture/domain/knowledge-establishment-and-guidance.md#representing-what-is-known).
Not approved by them: the mechanism that replaces the language filter,
which waits on compatibility and migration evidence.

**Decided since, as transitional**
([authorisation of the first applicable-environment increment](../context/architect-authorisation-2026-12-12-enlightened-kitty-i1.md),
12 December 2026; superseded in part the same day, see "Revised the
same day"). The existing language mechanism is
retained temporarily, with its inconsistency with D4 documented and
generalised applicability as the intended successor: "The transitional
arrangement is not the intended permanent architecture." A known limit
where an overriding item does not pertain is "accepted as a bounded
limitation, not ratified as the intended final semantics". Request
information is told apart as refinement, contradiction, unauthorised
alteration and deliberate circumvention, and "Charter must not infer
intent from contradictory information".

**Opened by it.** The distinction between one item *replacing* another and
being a *conditional specialisation* of it, as part of later work on what
relationships mean. A tracked item for converging the language mechanism
on generalised applicability. "D-C and the values-and-Creeds decisions
remain under architectural consideration."

**Still open there.** "The concrete mechanism for protecting established
information remains open. Protected and releasable facets are candidate
mechanisms, not approved architectural requirements."

**Direction since, as relayed** (two debriefs of 12 December 2026 by the
Architect's delegate on the Architect's clarification of that day; the
delegate's wording, not a ruling:
[capability before integration](../context/design-debrief-2026-12-12-capability-before-integration.md) and
[recover the purpose](../context/operational-debrief-2026-12-12-recover-the-purpose.md)).
Capabilities are what is invested in, not their current implementations.
Capability comes before integration: Charter and Open Packs are evolved
and qualified on their own, in parallel with the delivery of a working
tool to existing users; integration follows as a later undertaking that
transfers governance responsibilities and removes redundant mechanisms,
with no permanent duplicate authority. Compatibility with earlier release
candidates is not required while nothing depends on them. This bears on
D-L above and on the "initial integration responsibility and transitional
activation arrangement": it gives their direction and settles neither.
It is reflected on
[realisations of the Charter responsibilities](../architecture/candidate-realisations.md#evolutionary-alternatives).
*Since 21 December 2026*, "capability before integration" is superseded
by the one evolving product line and by Charter integration
gating Core 4.0.0 (**Decided**,
[the Architect's answer 7](../context/architect-answers-2026-12-21-keystone-reconciliation.md#7-the-40-line-keeps-its-own-track-and-capability-before-integration-are-superseded);
[entry](#whether-the-40-line-still-keeps-its-own-track)); the paragraph is
kept as the direction of its day.

**Architect-endorsed direction since, relayed** (the design transfer of
12 December 2026 by the Architect's delegate,
["Charter: knowledge, composition and delegated judgement"](../context/design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement.md);
the delegate's wording, not a ruling). On D-C: five normative concerns are distinct
(authorial recommendation, adopter-established force, applicability,
discretion, enforcement), "An author's strong conviction does not itself
establish governance authority over consumers", and an obligation may
govern an outcome or a manner. On D-D: an author's contraindication "is
not automatically an adopter prohibition", and relationships "do not
themselves imply normative inheritance". Also endorsed: the distinction
of philosophy, practice and procedure; Principle as a concept and
Paradigm as a collection composed by relationship; open composition with
relationships added by whoever composes. Reflected on
[knowledge, establishment and guidance](../architecture/domain/knowledge-establishment-and-guidance.md#philosophy-practice-and-procedure).

**Decided since** ([direction of 14 December 2026](../context/architect-direction-2026-12-14-cartographers-compass.md)):
Principle is a first-class intellectual concept; a Creed is not a
Charter; prescription and judgement are complementary; and Charter's
responsibility boundary is ratified. What that direction leaves open is
under [referred on 14 December 2026](#referred-on-14-december-2026).

**Opened by it.** Whether Principle is a distinct kind of artefact
(since narrowed: its conceptual identity is decided, its representation
is [referred](#principle-identity-and-local-expression)). Who
may add relationships between independently authored material, with what
scope and persistence, and what they do to resolution. How the five
concerns, and outcome against procedural obligations, are represented.

**Decided since, on the afternoon decision sheet**
([rulings of 12 December 2026](../context/architect-rulings-2026-12-12-afternoon-decision-sheet.md);
wording since revised where marked, and see below). In the rulings' words:

- A2: "Distinguish profile availability, adoption, operational
  applicability, suitability and actor allocation."
- V-B: "Refusal requires a legitimately established binding constraint
  applicable to the attempted composition, not merely an attributed
  statement."
- V-D, in the [revised record](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#4-values-creeds-and-principles),
  section 4 (wording since revised): "Specificity may determine an
  effective preference for a narrowly defined display or calculation
  policy", which "does not constitute universal governance precedence or
  permission to override obligations".
- N1: "Preserve reviewable and attributable governance changes"; "A
  committed export is a promising realisation, not a universal domain
  requirement."
- N2: "Preserve synthesis as an intellectual authoring capability"
  (wording since revised; see below).
- E-D4, labelled E7-D4 in the [revised record](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#6-integration-preparation),
  section 6: "Retire the proxy/shadow approach as the intended target
  architecture. This does not prohibit justified temporary transition
  mechanisms." This bears on D-L above. *Since 21 December 2026*, bounded
  by Keystone ruling Q5 (**Decided**, [answer 6](../context/architect-answers-2026-12-21-keystone-reconciliation.md#6-keystone-ruling-q5-bounds-e7-d4)).
- A1: the language mechanism is retained for the first increment and
  converged in the second. (Superseded the same day; see below.)
- General direction: organisations establish ways of working with
  Charter, document them with Doc Kitty and distribute them through their
  own means, "without requiring Spec Kitty".

**Left open by them.** V-A and V-C, awaiting a revised conceptual
assessment: "Do not prematurely settle representation." N3:
revision-selection decisions, deferred (since ruled; see below). B2 and
the sub-decisions of B3, to be supplied for assessment (B2-1 to B2-3,
B3-1 and B3-4 since ruled, the rest left to engineering judgement; see
below).

**Revised the same day** ([the Architect's revised rulings of 12 December
2026](../context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md)). They supersede the sheet above
where the two differ. In their words:

- A1, reversed: "Converge language applicability with the general
  environmental facet mechanism within the current constructive
  undertaking"; "Supersede staging B as the intended qualification
  baseline." The transitional arrangement recorded above no longer stands
  as the baseline.
- The limit on overriding: "Do not accept it indefinitely merely because
  it has been documented." It is under investigation.
- N1, refined: "Distinguish proposals, established governance and
  historical evidence."
- N2, refined: "Preserve and broaden synthesis as an intellectual
  authoring capability supporting organisational learning."
- N3, no longer deferred: "Distinguish availability of offering
  revisions, authorised adoption of revisions, operational use of
  established governance and preservation of historical evidence."
  Suitable realisations and retention are to be investigated.
- Design direction for twelve consumer journeys, J1 to J12, set out on
  [realisations of the Charter responsibilities](https://github.com/open-kitty/wayfinder/blob/main/docs/research/charter-realisations/README.md#design-direction-for-twelve-consumer-journeys).
  J2, "Prefer explicit adoption over implicit universal inclusion", bears
  on the policy point "what applies where nothing was selected" under
  [how expectations combine](#how-expectations-from-several-contexts-combine);
  that entry is not changed here. J4, "Publisher authority must not be
  conflated with adopter authority", bears on D-C.
- Development posture: "do not deliberately retain known conceptual
  inconsistencies merely to achieve a narrower release increment."
- Governing purpose: "Independent utility and optional composition are
  success criteria."

**Clarified the same day** ([the Architect's clarification of 12 December
2026 on AI-assisted establishment, values and Creeds](../context/architect-clarification-2026-12-12-ai-assisted-establishment.md), given directly to
the session that prepared the proposed pages; the linked page is its
source record). It "establishes the responsibility boundary and intended
capabilities. It does not prematurely ratify unexamined technical
representations or calculation policies." Decided by it: "Charter itself
does not require an LLM. Its consumers are not subject to that
restriction" (section [1](../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#1-immediate-correction-of-interpretation)); the interview is to keep "the intelligent, adaptive
character of the original interview design" and is not reduced "to a fixed questionnaire"
(section [2](../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#2-intended-incremental-interview)); an authored question bank
is "a useful addition to the intellectual offering" (section [3](../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#3-authored-interview-material--i-a)); tenets do not
replace value preferences (section [4](../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#4-values-and-tenets--v-a)); unknown, neutral, conflicting and
deliberately unexpressed preferences are distinct (section [5](../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#5-trade-offs-and-acquiescence)); recommendation,
confirmation and establishment are kept apart, with attribution (section [6](../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#6-provenance-and-establishment--cr-6)); and,
after establishment, the same boundary applies: an agent "may use
Charter's deterministic responses alongside its own reasoning to assess
suitability, select techniques, identify alternatives and act within
delegated authority", Charter "should not attempt to replace" that
judgement, and "Actor independence remains an architectural objective"
(section [7](../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#7-operational-guidance)). Still
to be brought together with representative interview scenarios, and so
still open as representations: "the substantive V-A, I-A, C5, CR-6 and
I8 design decisions" (section [8](../context/architect-clarification-2026-12-12-ai-assisted-establishment.md#8-requested-reconciliation)).

**B2 and B3, ruled the same day** ([the Architect's rulings of 12 December
2026 on B2 and B3](../context/architect-rulings-2026-12-12-b2-b3.md)).
**Decided**, in their words:

- B2-1: "Defer activation-specific visibility and entitlement machinery
  where appropriate for the current deployment model. Distinguish
  discoverability from access. Do not claim isolation between mutually
  untrusted consumers where it is not implemented. Document the actual
  trust boundary."
- B2-2: "Plain scoped bearer tokens are proportionate to the current
  needs. No OAuth or identity-provider infrastructure is required."
- B2-3: "Separate offering publication authority from activation
  composition and modification authority. Ensure that modification
  permissions cannot circumvent establishment or replacement
  restrictions. Selection, exclusion and preset application can
  themselves constitute consequential governance changes. Delegate exact
  scope names and implementation."
- B3-1: "Assess composition incompatibilities within the relevant
  closure. Independent publication must not require compatibility with
  every other available offering. Continue meaningful pack validation."
- B3-4: "Require explicit selection of root packs for an activation.
  Registration of additional offerings must not silently alter
  established governance. Declared transitive dependencies may be
  resolved deterministically without manual enumeration. Revision
  adoption and dependency evolution remain separate concerns."

The same reply also directs "Proceed with construction" and "Demonstrate
the resulting capabilities"; see the record for these and its other
qualifications.

**Still substantive work, by the same account.** Normative character
(D-C); values and creeds; the design of authority and of security; the
integration contract and its compatibility commitment, when a consumer
is to be integrated.

**Depends on it.** The first integration of Charter with a consumer;
carrying force in Charter's answers; the recalibration of Open-Packs
content; separating one tool's workflow content from shared offerings.

Sources: the direction of 12 December 2026, part 3, section 2.

### Recipes and binding governance in Charter

*Since 21 December 2026*, **decided in part**
([consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md),
Keystone D8 and ruling Q4): an executable definition carries steps,
progression, lifecycle, guards, actions and completion conditions, and
Core's executor interprets it without inferring semantics from
hard-coded identifiers
([definition-driven execution](../architecture/domain/operational-coordination.md#definition-driven-execution));
automatic adoption of guidance "does not by itself authorise swapping a
running undertaking's recorded executable definition" (Q4). Whether advisory recipes and binding
governance follow one update rule stays open below.

**Decided:** see
[Mission Types](../architecture/domain/undertakings-and-coordination.md#mission-types)
and
[evolution and applicability](../architecture/domain/charter-domain.md#evolution-and-applicability).

**Decision required.** Whether advisory recipes and binding governance are
one responsibility under one update rule, or are told apart. With it: how
Mission Type, Mission definition and Charter revisions relate. Whether
work in flight keeps the revision it started with is now held under
[whether work in flight keeps its definition](#whether-work-in-flight-keeps-its-definition).

**Why it matters.** One rule, "applies at once", would cover both a style
hint and the step definition of running work. Recipes evolve by practice;
binding governance is adopted by an authority.

**Alternatives.**

- *One responsibility, a rule per kind.* Binding items apply at once.
  Running work stays on the recipe revision it began with until someone
  authorised moves it.
- *A separate library of coordination knowledge* that governance may
  recommend or require. Governance stays small. Two paths of distribution.
- *Everything live.* Simplest. Steps can change under running work.

**Recommendation.** One responsibility with a rule per kind. Physical
separation is left to the design. Whichever is taken, enforcing either kind is
the consumer's and not Charter's (**Decided**, 14 December 2026:
[what Charter answers for](../architecture/domain/charter-domain.md#what-charter-answers-for-and-what-it-does-not)).

**Depends on it.** Charter's collaboration contracts; reconstructing the
governance that applied to earlier work; the wording of INV-02.

Sources: UK-05; DA-09, DA-23; D-07; Hidden Treasure F-07.

### The default placement of coordination records

**Decided:** see
[co-located and separated arrangements](../architecture/domain/placement-and-lifetimes.md#co-located-and-separated-arrangements).
The default is a separate product decision.

**Decision required.** Which arrangement the product offers by default,
and which existing topologies stay supported.

**Why it matters.** Co-location lets one change cover a contribution and
its record. Separation gives clearer review and independent lifetimes, and
makes partial success the normal case. Either touches guarantees that are
supported today.

**Alternatives.** Records on the lines that carry the product; a line or
namespace of their own in the same repository; a separate repository or
service. What each gives, costs and asks of the model is on
[candidate realisations](../architecture/candidate-realisations.md). Only
the first is observed; the other two are design.

**Recommendation.** None: the evidence does not choose.

**Depends on it.** Placement resolution; the separated-records and
partial-success journeys (UJ-13, UJ-16, UJ-17); release and support
policy, which is outside this reference.

Sources: D-09; Hidden Treasure evolutionary options, section 2.

### What an assurance claim establishes

**Decided:** see
[assurance claims](../architecture/domain/organisational-domain.md#assurance-claims).
Independent review is not required everywhere.

**Decision required.** Whether decision authority and identity are
represented in the system, recorded honestly as assertions, or left to the
organisation outside it.

**Why it matters.** A record that names an approver reads as proof that
the approver acted. The design records the basis of an acceptance and
marks identity as asserted or established; it builds no way to verify
either.

**Alternatives.**

- *Retain and say so.* Records name roles and a rule compares them;
  nothing verifies who acted. Free and true. The gap stays.
- *Tighten the comparison.* Closes the cheapest bypass. A proxy improved
  is still a proxy.
- *Introduce an authority model* that binds an act to a verifiable
  identity. Supplies what is absent, and is not designed.

**Recommendation.** Retain and say so now.

**Depends on it.** Statements of review independence; continuity of an
authorisation across a change of content; whether authorisation integrity
becomes a numbered invariant.

Sources: DA-28, UK-62; D-08; Hidden Treasure evolutionary options,
section 4.

### The contracts Core adapts to

**Decided:**
[ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md)
stands, qualified by
[ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)
for Events only: Core is not required to conform to an Events contract
that has not been sufficiently described. The Charter obligation stands as
written.

**Decided** ([disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
section 3): a component owns its technical contract, and a domain
responsibility owns the semantic meaning that the contract expresses.
That settles how Decision 2 sits with each component keeping authority
over its own contracts and design; the reconciliation of the accepted
records is
[ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md),
accepted on the Architect's instruction. Intended architectural authority is
distinguished from current operational authority: the intended authority
of the Charter service transfers nothing from an existing ledger until an
authorised transition.

**Decided** on 20 December 2026, for Charter, and confirmed first-hand on
21 December
([Keystone dispositions, D1](../context/architect-disposition-2026-12-20-keystone-d1-d4.md);
[consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md),
D1): "Charter owns, maintains and publishes its technical
contract." "Core and other consumers adapt to the supported, published
Charter contract." "Where Charter's technical contract fails to
represent its intended responsibilities, remediate Charter rather than
introduce compensatory machinery in Core." "There is no requirement for
another canonical schema repository or central contract-management
system." Wayfinder's reading (not part of the decision): this
answers the Charter half of the decision below; the Events
half stays open. The
[reconciliation research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/keystone-dispositions-2026-12/README.md)
proposes refinements (an interim rule for released defects, and what
counts as compensatory machinery) and questions for the Architect; it
decides none of them.

*Since 21 December 2026.* The consolidated handover adds, in D1: "A
release contract is authoritative for interaction with that release, not
an immutable architectural commitment", and "A qualified released
Charter RC may satisfy the present Core release journey". Keystone ruling
Q5 answers what counts as compensatory machinery: refuse an operation
that needs unavailable authoritative input; "Prefer not to allow
workarounds and failover mechanics"; a narrow temporary adaptation "may
be justified by demonstrated necessity and utility" if it preserves the
provider's authority, identifies the defect and is retired with the
corrected release. Keystone D4 and ruling Q7 bound the contract's shape. All three
are read on
[contracts and the direction of adaptation](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation).
So the first question below is answered for Charter: the contract Core
adapts to is Charter's published release contract.

**Decision required.** Two things were open. Whether the Charter
service's design is the intended Charter contract that Core adapts to,
and where that contract is described: answered for Charter by Keystone
D1 (above). For Events, *since 26 December 2026* the published OpenAPI
contracts are authoritative
([ruling](../context/architect-ruling-2026-12-26-events-full-cut.md)). Core uses the write and read clients of that service
([rulings of 25 December](../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md#2-confirmed-reading-and-immediate-boundary)).
Still open: who describes the semantic contract, and how ADR-0005's exemption
is read beside this.

**Why it matters.** Hidden Treasure reports that the Charter service and
the running implementation differ in many recorded, deliberate ways. Until
the contract has a stated home, "adapt to the contract" can be read two
ways, and remediation and contract work can pull apart.

**Alternatives.**

- *Take the Charter service's published contract as the intended one.*
  Nothing to decide; design proceeds. Differences are then all Core's to
  close, whether or not that was meant.
- *Decide, before the first integration relies on it, whether Charter's
  intended contract is sufficiently described and where.*
- *Decide the standing of the Charter service outright*: target contract,
  recorded design knowledge, or parallel product.

**Recommendation.** The second. The first increment is no longer part
of the choice (**Decided**,
[closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#3-q3--supersession-of-r-3)). The Events contract is described by the domain
responsible for each meaning it carries, per
[authority over meanings and contracts](../architecture/logical-architecture.md#authority-over-meanings-and-contracts).

**Depends on it.** The semantic contracts with Charter and Events; which
copy is the record for each meaning held more than once.

**Since, for Events.** The question "who describes the Events contract"
predates the disposition of 17 December 2026. Operational coordination
now decides whether a move is permitted, against the definition it
interprets, and Events records what occurred
([who holds the legality](#who-holds-the-legality-of-a-change-of-standing);
gathered in the proposed
[ADR-0008](../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md)).
What the Events contract must say is now record-level: continuity, the
representation of progression, override and refusal, and projection
semantics, which are rows of that entry's table. Where it is described,
by whom, and what makes it sufficiently described stay with this
entry.

Sources: D-02, D-13, D-14; DA-16, UK-03; Hidden Treasure F-04.

### What the rulings of 14 December leave open

**Decided** on 14 December 2026
([rulings on the roadmap and the Charter integration undertaking](../context/architect-rulings-2026-12-14-roadmap-and-integration.md)):
six recommendations are accepted, and the instruction of 12 December not
to commission Core integration yet is superseded. The integration
undertaking is commissioned under Charter epic 768. R-3, which made
authoritative offering reads the first increment, is superseded at
closeout (below). "This does not waive the compatibility obligation." "The Legacy
release undertaking remains independent. Events integration remains
deferred." "No publication authority is implied." *Since 25 December 2026*
Events integration is direction for Core's rebuild and gates no release. The
[roadmap](./roadmap.md#the-six-rulings) carries them.

**Decided at closeout** ([closeout decisions of 14 December 2026](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md),
approved by the Architect). The table gives each decision, what it
supersedes or qualifies, and the undertakings it affects. The
[roadmap](./roadmap.md) is reconciled separately.

| | Decision | Supersedes or qualifies | Affects |
|---|---|---|---|
| Q1 | "Commissioning engineering preparation", "accepting independently useful contributions", "adopting Charter as an operational product dependency" and "publishing a qualified integrated product" are separate decisions. First Contact stays commissioned; adoption is "an explicit subsequent Architect decision". | Qualifies R-2: "commissioned" is preparation, not adoption | First Contact; Charter epic 768; the Legacy release undertaking, which stays independent |
| Q2 | One product line. No long-lived successor integration branch; ordinary topic branches and draft pull requests. "Freeze obligations, not opportunities." | An earlier recommendation of a separate successor branch | First Contact; Legacy |
| Q3 | The first increment is "establishing project governance in Charter, consulting it from Charter and delivering the resulting guidance to actual operational consumers". Offering registration, retrieval and client preparation support it. Replacing the backing of the offering interface "does not constitute meaningful responsibility transfer". | **Supersedes R-3**, the offering-read-first increment | First Contact; the roadmap's first stage |
| Q4 | A temporary transition arrangement is legitimate; a fresh-project journey may come first; "each project must have an unambiguous authoritative governance provider"; no indefinite parallel implementations. Deliberate choices are preserved, accidental defaults need not be. | Any reading of the compatibility obligation as reproducing historical behaviour | First Contact; existing projects |
| Q5 | "Registration, intellectual ownership, normative standing and mutability are distinct concerns." Authorised registration of immutable released offerings must be possible without reclassifying them as organisation-owned. No second provisioning path. | A restriction in the Charter service (its ADR-0065, decision 3), to be raised there | Charter; Open Packs |
| Q6 | The product composition: Core CLI, Charter, Open Packs and an aggregator that "does not own the constituent domains". A new repository or package "is not inherently required". Read with the [disposition of 19 December 2026](../context/architect-disposition-2026-12-19-provisioning-and-product-composition.md) and its [answers](../context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md): the aggregator is the spec-kitty repository's product-level role, not Core's; Charter's standard installation journey acquires and registers the foundation pack by default, and composition may initiate registration, not exclusively (B5). | Confirms the dispatch of the same day | The product; [realisations](../architecture/candidate-realisations.md#the-intended-product-composition) |
| Q7 | Local, identified artefacts suffice for development; a published, reproducible offering baseline is needed for product qualification; publication stays under the Architect's release authority. | Narrows R-4's open baseline question | Open Packs; qualification |
| Q8 | A first Charter is established by adopting "a coherent, prepared Charter arrangement". Registering the foundational pack establishes nothing. The experimental arrangement is "not the ratified product default". | Core's historical implicit adoption, which is not to be reproduced "merely for compatibility" | First Contact; [Charter domain](../architecture/domain/charter-domain.md#from-intellectual-material-to-practice) |

Also decided there and stated on the architecture pages: the definition
of a Charter and five conceptual distinctions (Q9); resolution is not
verification of its inputs (section 12); progressive disclosure, never
silent truncation (section 13).

**Decision required.** Three things the rulings name as still to decide:

- **The baseline.** "Exact baseline selection and publication remain
  separately decidable." Accepted in direction only: "an identifiable,
  reproducible baseline and matching contract, client, service and
  intellectual material".
- **Ownership on the line between Core and Charter.** Accepted in
  principle only: "Distinguish intellectual ownership, provisioning,
  registration, consumer selection and authoritative governance
  resolution. Specific ownership decisions remain open for the
  domain-model discussion." *Narrowed since:*
  [ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md)
  places Mission Type definitions and reusable process material outside
  Core, which interprets and executes them, and gives the source of a
  Mission Type definition (sections 1 and 2). What remains: who owns and
  provisions project-specific material, what a starter Charter contains
  (with [provisioning the foundation pack](#provisioning-the-foundation-pack-and-product-composition)),
  and whose is the order in which an asset is selected
  ([roadmap](./roadmap.md#5-undecided)). No record of "the domain-model
  discussion" exists in this repository; until one does, these questions
  are held here. *Since 21 December 2026*, two are answered in
  substance: project-specific material enters through Charter's ordinary
  registration (Keystone D9,
  [establishment by interview](#establishment-by-interview-and-synthesis)),
  and precedence in composing packs follows declared dependency, not
  classification or order (Keystone ruling Q1 and ruling A,
  [composing packs](../architecture/domain/knowledge-establishment-and-guidance.md#composing-packs)).
  Consumer-specific asset selection stays as stated.
- **The domain proposals.** "No blanket ratification of the outstanding
  Principle, Values, Creed or relationship-semantics proposals is
  implied." The
  [direction of the same day](../context/architect-direction-2026-12-14-cartographers-compass.md)
  and the closeout decisions establish named points of them, and leave
  representation, relationship vocabulary and schema open; what remains
  is under [referred on 14 December 2026](#referred-on-14-december-2026).

**Why it matters.** The first affects when the compatibility commitment
can be made; the commitment is not waived. The second is needed by the
establishment and activation increment, where Charter issue 452 is
placed. The third precedes an increment only for "decisions materially
affecting the capability being integrated".

**Recommendation.** None here. The cost of the first increment is not
measured
([dependencies](./charter-integration-dependencies.md#what-the-evidence-does-not-establish)).

**Depends on it.** The compatibility commitment; the establishment and
activation increment; the first dedicated non-software consumer, which
is still open under
[Charter matters left open on 12 December 2026](#charter-matters-left-open-on-12-december-2026)
(the earlier register's D-14).

Sources: the [roadmap](./roadmap.md); the
[direction check of 14 December](https://github.com/open-kitty/wayfinder/blob/main/docs/research/direction-check-2026-12-14.md).

### Approval in Wayfinder beyond ADR-0001

**Decision required, in part.** Five points
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
leaves open; three are since decided, and one in part:

- whether one entry of a register page can be approved while others stay
  candidates, and how that is marked. **Decided in part** on 28 December
  2026: a page may be `active` while it explicitly marks some of its own
  statements *Candidate*; approval covers its Decided and unmarked text and
  the statement that X is Candidate, not X, and every later edit needs
  re-approval ([approvals of 28 December 2026](../context/architect-approvals-2026-12-28-curation-pass.md)). How a single register entry is approved on its
  own stays open;
- whether the Architect can delegate approval, and how the role is handed
  over;
- which pages that hold no architectural knowledge may be `active`, and
  by what act. **Decided** on 28 December 2026: source records, changelog
  entries, hubs and operations pages may be `active` by the act of §2; on a
  source record or a changelog entry the `verified` stamp means "checked as
  a faithful record", not architectural approval; a never-approved page may
  be retired directly ([approvals of 28 December 2026](../context/architect-approvals-2026-12-28-curation-pass.md));
- whether a document status of its own would serve better than `active`
  with a stamp. **Decided** on 28 December 2026: no; a `record` status was
  offered and not chosen ([approvals of 28 December 2026](../context/architect-approvals-2026-12-28-curation-pass.md));
- whether a confirmation given to the session that lands a pull request,
  and recorded by it, meets §2's requirement that the markers be
  "authored or explicitly confirmed by the Architect in the pull request
  that introduces them". **Decided** on 19 December 2026: "The lander's
  recorded confirmation is sufficient", a standing ruling
  ([ruling of 18 December 2026](../context/architect-ruling-2026-12-18-landing-confirmation.md)).

The last point is the practice of recent landings (ADR-0009, ADR-0010).
Operation Clear Bearings found that ADR-0010's Status cited "the
Architect's ruling of 18 December 2026" without a source record. The
Architect confirmed on 19 December 2026, in the landing session, that the
ruling is theirs and standing; it is now recorded
([ruling of 18 December 2026](../context/architect-ruling-2026-12-18-landing-confirmation.md)).

**Why it matters.** Most pages of the reference are drafts. As the
Architect approves, the unit of approval decides how much can be
approved at once.

**Recommendation.** None. It is a decision about the Architect's own
practice.

Sources: D-12, D-04; for the last point, the review of 19 December
2026.

## Referred by Operation Front Door on 17 December 2026

[Operation Front Door](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-2026-12/README.md)
put nine decisions in its
[design, section 8](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-2026-12/design.md#8-decisions-it-leaves),
and its landing review two more; none had reached this worklist (found by
a rehydration trial on 18 December 2026). The entries below are those that
concern the reference; the rest are for the owners of Open Packs, Core and
the cloud environment and stay on the design page. The further trial the
[answers of 18 December 2026](../context/architect-answers-2026-12-18-front-door.md#4-receptionist-qualification)
asked for concluded on 19 December 2026 without a Receptionist
([trial](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-front-door-2026-12/evidence/trial-e-2026-12-19.md)),
so referrals 3 and 4 have lapsed and referral 1 is narrowed to the
concept. Nothing here holds up other work. Every **Recommendation** is the preparing session's and
nothing more.

| | Referral | A decision is wanted |
|---|---|---|
| 1 | [Orientation on entering work as a concept](#orientation-on-entering-work-as-a-concept) | Before the orientation procedure is treated as more than candidate material; the Receptionist part has lapsed |
| 2 | [Entering and resuming](#entering-and-resuming) | With 1 |
| 3 | A native asset that is not a pack component ([as put](https://github.com/open-kitty/wayfinder/blob/ee2beb5d8a7db42dfc4526f06f3bcbb338e1973e/docs/plans/open-decisions.md#a-native-asset-that-is-not-a-pack-component)) | **Lapsed** on 19 December 2026: no Receptionist skill is to be published. It may return with another native asset |
| 4 | The first walk of delivery into a native form ([as put](https://github.com/open-kitty/wayfinder/blob/ee2beb5d8a7db42dfc4526f06f3bcbb338e1973e/docs/plans/open-decisions.md#the-first-walk-of-delivery-into-a-native-form)) | **Lapsed** on 19 December 2026 for Front Door; X-81 and X-82 stay unexercised ([below](#what-the-design-does-not-yet-answer)) |
| 5 | [The home and standing of the commissioning practice](#the-home-and-standing-of-the-commissioning-practice) | Decided on 18 December 2026; the form of the Open Packs guidance is left to its review |

### Orientation on entering work as a concept

**Unclear:** whether orientation of a performer entering work is a concept
the glossary should hold, distinct from a Creed's or a profile's
"orientation", and whether a Receptionist is rightly read as an authored
operational skill under D1 of the
[Native Kitty disposition](../context/architect-disposition-2026-12-16-native-kitty.md)
rather than a new logical responsibility. **Why it matters:** the word is
already used in three senses. **Recommendation:** a glossary term, and the
D1 reading. **Since:** the Receptionist part lapsed on 19 December 2026;
the concept question stands with the orientation procedure.

### Entering and resuming

**Unclear:** whether the reference records entering work and resuming it
as a distinction. The original framework kept them apart; the reference
records only work-package resumption after an interruption. **Why it
matters:** the two draw on different records and different guidance.
**Recommendation:** record it, as a distinction of the performer's
activity, not as two responsibilities.

## Referred by Operation Open Door on 16 December 2026

The [reconciliation direction of 16 December 2026](../context/architect-direction-2026-12-16-open-door-reconciliation.md)
settled the shape of [consulting a Charter with or without an
Undertaking](../architecture/domain/charter-domain.md#consulting-a-charter-with-or-without-an-undertaking).
The work it reconciled left the matters below. None holds up that
capability. Evidence is from `open-kitty/spec-kitty-charter` at
`b04bc71779b62258c3ef0877e80ad58246b6c32d` (pull request 780, its
ADR-0088 then *Proposed*, accepted later that day) and
`open-kitty/open-packs` at `ce51f84`, and is
evidence, not intended architecture. Every **Recommendation** is the
preparing session's and nothing more.

| | Referral | A decision is wanted |
|---|---|---|
| 1 | [Whether activities qualify scope through authored relationships](#whether-activities-qualify-scope-through-authored-relationships) | Before activity is represented beyond conditions |
| 2 | [Role as a dimension of its own](#role-as-a-dimension-of-its-own) | When a consumer states a role with no profile; not now |
| 3 | [Explaining a conditional requirement](#explaining-a-conditional-requirement) | Kept separate by the direction; with statement-level normative force |
| 4 | [Governance for ordinary work in the offered material](#governance-for-ordinary-work-in-the-offered-material) | For Open Packs; soon, since consultation without a recipe now exists |

### Whether activities qualify scope through authored relationships

**Decided:** activities "may qualify the scope of established
governance" and declarations "do not independently establish, revoke or
relax obligations". **Unclear:** whether an activity qualifies scope
only through an author's condition on an item, as today, or also through
a relationship that whoever establishes may author, as a recipe step
does. **Why it matters:** in the offered material an activity facet is
declared and rarely written, so stating an activity changes almost
nothing (evidence: spec-kitty-charter `docs/plans/engineering-notes/open-door-open-packs-evidence-2026-12-16.md`
at `b04bc71`, finding 3). **Alternatives:** conditions only, which keeps
one mechanism and leaves the scope with the author; or an establishable
relationship, which lets an adopter scope to an activity as to a step,
at the cost of a second mechanism for one meaning.
**Recommendation:** conditions only, until a case needs the adopter to
scope.

### Role as a dimension of its own

**Decided:** "Roles may inform consultation and contextual resolution.
Charter does not thereby acquire responsibility for organisational role
assignment or authority verification." **Unclear:** whether a stated
role, with no profile, is a dimension of resolution, or reaches
governance only through the profile that fills it. The proposed
realisation accepts a profile, not a role (ADR-0088, decision 5).
**Why it matters:** a binding expectation attached to a role is not
advice carried in a profile
([contextual governance](../architecture/domain/contextual-governance.md#contexts-that-govern-work)).
**Recommendation:** wait for a consumer that states a role without a
profile.

### Explaining a conditional requirement

**Unclear:** an answer says that an item is in it because another
requires it, but not under what condition the requiring relationship
holds, where the author wrote one. **Why it matters:** an actor cannot
tell an unconditional requirement from one that pertains only in some
circumstances, which [K-3](../architecture/domain/guidance-collaborations.md#k-3-asking-what-applies-to-a-piece-of-work)
asks it to be able to do ("why it pertains"). The direction keeps it "as
a separate referral unless it directly compromises the correctness of
this contribution". **Recommendation:** carry the condition and reason
of the reaching relationship on each item; decide with
[statement-level normative force](#statement-level-normative-force).
*Since 29 December 2026* Charter's `main` does the first half: each item
names the relationships that reached it, with the author's condition and
reason ([spec-kitty-charter#782](https://github.com/open-kitty/spec-kitty-charter/issues/782),
evidence). Statement-level force stays open.

### Governance for ordinary work in the offered material

**Observed** (evidence: spec-kitty-charter `docs/plans/engineering-notes/open-door-open-packs-evidence-2026-12-16.md`
at `b04bc71`): an activation over the shipped minimal preset tells an
actor outside a recipe, who states only its circumstances, that nothing
applies, because each directive the preset establishes is scoped to
recipe steps. Profiles carry most guidance for ordinary work and
require 12 to 18 artefacts the presets do not adopt; some profiles name
material in their text that their relationships do not (point 4 of the
direction). **Unclear:** which material is meant for work outside any
recipe, and whether starter arrangements should establish it.
**Alternatives:** author that material unscoped; have profiles require
it; or give the minimal arrangement unscoped governance. What a starter
arrangement contains is already an open design question
([initial establishment](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#8-q8--initial-charter-establishment)).
**Recommendation:** refer to Open Packs, with the congruence of profile
text and relationships, and reconcile what profiles require with what
presets adopt. *Since 29 December 2026* this is partly addressed
(evidence): Open Packs corrected scopes that hid general guidance from
ordinary work ([open-packs#550](https://github.com/open-kitty/open-packs/issues/550),
[#554](https://github.com/open-kitty/open-packs/issues/554)), and a Charter
activation can name what holds for all work
([spec-kitty-charter#783](https://github.com/open-kitty/spec-kitty-charter/issues/783)).
What profiles and procedures require, as against suggest, is still open in
[open-packs#406](https://github.com/open-kitty/open-packs/issues/406).

## Referred on 14 December 2026

The [direction of 14 December 2026](../context/architect-direction-2026-12-14-cartographers-compass.md#16-required-architectural-referrals)
asks that the unresolved issues it lists be made explicit, each with
what is unclear, why it matters, the evidence, the alternatives with
their consequences, and whether a decision is required now. They are
gathered here. What that direction decided is on the architecture pages
and is not repeated as a question. Every **Recommendation** is the
preparing session's and nothing more.

Several were settled the same day by the
[closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md), approved by the Architect; each entry
says so where it applies, and the integration decisions among them are
gathered under
[what the rulings of 14 December leave open](#what-the-rulings-of-14-december-leave-open).
None of what remains holds up the first increment as it is now defined:
establishing a project's governance in Charter, consulting it and
delivering the guidance to operational consumers. The closeout keeps
"composition, normative force, revision, reviewability and collaboration
semantics" as matters refined concurrently. Referrals 1 to 3 and 7 are
the ones that increment will meet first.
In order of consequence:

| | Referral | A decision is wanted |
|---|---|---|
| 1 | [Principle identity and local expression](#principle-identity-and-local-expression) | Before Charter chooses a representation for principles (its item D.1) |
| 2 | [The vocabulary of intellectual relationships](#the-vocabulary-of-intellectual-relationships), with composition against adoption | With 1 |
| 3 | [Statement-level normative force](#statement-level-normative-force) | Before force is represented beyond today's tokens |
| 4 | [Charter's existing enforcement vocabulary against the boundary](#charters-existing-enforcement-vocabulary-against-the-boundary) | A confirmation; soon, since the boundary is ratified |
| 4a | [Responsibility leakage into Charter: what the evidence shows](#responsibility-leakage-into-charter-what-the-evidence-shows) | Two wordings to confirm; the two allocations that concern Events are decided |
| 5 | [Decision-point semantics and event admissibility](#decision-point-semantics-and-event-admissibility) | "Before Events integration is taken up" was the trigger; it has been, for Core's rebuild, so the timing is due for the Architect's word. Admissibility against lifecycle legality was **decided** on 17 December 2026 ([who holds the legality](#who-holds-the-legality-of-a-change-of-standing)); decision-point semantics stay open |
| 6 | [Authority sources and delegation scope](#authority-sources-and-delegation-scope), with accountability against decision authority | Before any organisational capability is designed; not now |
| 7 | [Applicability, suitability and authorised exceptions](#applicability-suitability-and-authorised-exceptions) | With 3 or 6 |
| 8 | [Creed composition and contextual inheritance](#creed-composition-and-contextual-inheritance) | Before a Creed is represented; not now |
| 9 | [Value-impact assessments: representation and attribution](#value-impact-assessments-representation-and-attribution) | With 8 |
| 10 | [Objective ownership and the commissioning of Undertakings](#objective-ownership-and-the-commissioning-of-undertakings), with cross-initiative coordination | Placement decided at closeout; the rest can wait for a case |
| 11 | [Conceptual domains and their possible realisations](#conceptual-domains-and-their-possible-realisations), with information ownership and independent utility | One reading decided at closeout; the rest can wait |

Evidence from other repositories was read on 14 December 2026 by
research agents of the preparing session and is evidence, not intended
architecture: `open-kitty/spec-kitty-charter` at
`0d08a187a71093e9760aeee81e12eaf6552f7d51`, with pull request 762 read
from git only (head `c97ad35ccbba2a45756a6fd6902d5a18f0871798`, merged as
`ac031396d8b187ff80794914e1bbf4aee7ddf17f`); and
`open-kitty/spec-kitty-events` at
`86df42496c945afbc9cf9c55063edcb431db72ed`. The Core command line was
not read: what a client actually does with Charter's answers is not
established here.

A further source was supplied late on 14 December and is cited below by
name: the "Operation Parallax architectural source export, 14 Dec 2026", an export of working pages kept by the
Architect's delegate, received from a temporary branch (`bb7780f2`) and
read outside this repository. It is not committed here and cannot be
followed from these pages. By its own account it "carries no authority
for ratification"; its statements keep the standing they had where they
were written, and several are reports by others that it did not verify.
It is used as supplementary grounding, and where it differs from a
record in this repository the difference is stated and not resolved.

### Principle identity and local expression

**Decided:** see
[kinds of knowledge](../architecture/domain/knowledge-establishment-and-guidance.md#kinds-of-knowledge).
A Principle is a first-class intellectual concept, and a principle
stated inside another artefact stays legitimate.

**What is unclear.** Three things. What identifies a principle, so that
it can be authored, referenced and adopted by itself. How a principle
stated in place inside a paradigm or a styleguide relates to an
independent one that says the same: the same principle, a citation of
it, or a separate statement. And whether a representation that gives a
principle a citable name only inside its host is acceptable in the
meantime.

**Why it matters.** Direct adoption needs something to adopt. If the
only handle on a principle is its host, adopting the principle means
naming the host, and a reader may take the host as adopted with it.

**Evidence.** In the Charter service a principle is `{name, description}`
on a paradigm or styleguide and is not a kind (ADR-0067). The discussion
package of pull request 762, item D.1, counts "400 principles: 71 on
paradigms, 329 on styleguides" in the published packs and finds the same
idea written separately in different packs. It offers three options and
recommends, as a proposal, "Option 1 now", with a dedicated kind
revisited "when two independently published packs need to share one
principle by identity".

**Alternatives and their consequences.**

- *Citation of a field* (`kind:artifact-id#name`; D.1 option 1). No
  change to the contract. A principle cannot be authored without a host,
  two packs cannot share one, and what "adopt this principle" records is
  a reference into something else.
- *A principle kind* (option 2). Meets all four properties of the
  direction. Adds a kind to the contract, the pack schema and the graph
  rules, and needs a rule for the 400 in-place statements, which stay
  legitimate.
- *A glossary term per shared principle* (option 3). Light. The
  direction says a principle is not a glossary definition, and a term
  "carries no obligation and relates to no practice".
- *Both forms, with a stated relation between them.* An independent
  principle where one is shared or adopted directly, in-place statements
  elsewhere, and a way to say that an in-place statement expresses an
  independent one. Needs that relation to be defined (next entry).

**Decision required now?** Not for the integration under way. Before
Charter settles D.1, yes: its recommended option predates the direction
and, taken as the end state, would be the embedded-reference-only
representation the direction says not to retain.

**Recommendation.** Confirm that option 1 may stand only as an interim
citation convention, and that the conceptual end state is the fourth
alternative. Leave the trigger and the schema to Charter's design.

**Settled at closeout, on Axiom and on where a Principle sits.** An
earlier revision referred what removing Axiom loses, and a reading that
placed a Charter Principle only among what is held. Both are
**Decided** ([closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#10-q10--cartographers-interpretations)):
removing Axiom "does not remove the ability to express or distinguish
foundational assumptions, adopted beliefs and propositions through
intellectual material", and a Principle as an independently existing
proposition is distinguished from adherence to it.

### The vocabulary of intellectual relationships

**Direction:** adhering to a principle adopts no practice that supports
it (**Decided**), and "An intellectual relationship does not inherently
establish normative force" (**Decided**, section 7)
([relationships are not governance](../architecture/domain/knowledge-establishment-and-guidance.md#relationships-are-not-governance)).
"The exact relationship vocabulary, technical representation and schema
remain undecided."

**What is unclear.** Which relationships to principles exist and what
each means. The direction gives three as examples: a directive may
"support a principle, be informed by it or express a particular
realisation of it". And, with it, how composing intellectual material is
kept apart from adopting it when both are expressed as relationships.

**Why it matters.** The direction's warning is that different statements
"must not collapse into one graph-edge semantic". The risk is concrete:
if a principle is related to practices by a relation that already
carries adoption consequences, adopting the principle adopts the
practices, which the direction rules out.

**A candidate on record.** The dispatch of 14 December on Charter's
conceptual centre proposes, in its section 4, four acts: composition,
specialisation, replacement and normative qualification
([four acts on material](../architecture/domain/knowledge-establishment-and-guidance.md#four-acts-on-material-as-a-candidate)).
It is "a candidate for further architectural discussion" and says: "Do
not prematurely settle RS1–RS4, P2–P3 or statement-level force on this
basis." Those identifiers are not defined in this repository. *A
reading:* normative qualification is not a relationship between
artefacts but establishment, and belongs with
[statement-level force](#statement-level-normative-force) and not in
this vocabulary.

**Evidence.** The Charter service has thirteen authored relations
(`requires`, `suggests`, `applies`, `scope`, `vocabulary`,
`instantiates`, `refines`, `specializes_from`, `enhances`, `overrides`,
`reconciles_tension`, `rejects`, `tension`). Its glossary says of a
paradigm that "Adopting it brings in the directives, tactics,
styleguides and procedures it points at". Its glossary and conceptual
model describe a `supports` relation that is not in the service's
relation enumeration. D.1 option 2 would relate a principle "by an
existing relation". On these pages, a composer's added relationship
"confers no force" (X-80).

**Alternatives and their consequences.**

- *Reuse existing relations for principles.* No new vocabulary. Those
  with adoption consequences must then be barred for principles, or the
  ruled-out inheritance appears by construction.
- *A small set of purely intellectual relations* (supports, informed by,
  realises), defined as carrying no consequence for adoption or
  resolution. Keeps the two apart by kind. Adds vocabulary, and needs a
  statement of what discovery may traverse.
- *Leave relations to prose* inside each artefact. Nothing to build.
  Discovery through principles, which the direction wants, has nothing
  to follow.

**Decision required now?** No. With the previous entry.

*Since 21 December 2026* (**Decided**, [consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md),
Keystone D5 and ruling Q8, confirmed first-hand). Relationship identity
"follows semantic meaning, not occupancy of a graph-edge slot". Several
meaningful relationships between the same artefacts, reciprocal ones
included, are legitimate; the universal one-relationship-per-unordered-pair
restriction is retired and not replaced by one per direction.
Cardinality, symmetry and acyclicity "require justification specific to
relationship semantics"; "A traversal algorithm's need to avoid cycling
is not in itself a domain invariant." Ruling Q8 adds that an artefact
that depends on, overrides or enhances material in another pack
identifies the source pack by stable id and the version it was authored
against
([composing packs](../architecture/domain/knowledge-establishment-and-guidance.md#composing-packs)).
Still open: the vocabulary itself, as below; what a relationship's
identity consists of and what counts as a genuine duplicate; and which
relations are acyclic by meaning (the
[Keystone research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/keystone-dispositions-2026-12/README.md#16-questions-requiring-architectural-judgement-d5-to-d9),
Q14).

**Recommendation.** The second, with one rule stated for all of them:
an intellectual relation is never traversed to decide what is adopted or
what binds.

### Statement-level normative force

**Architect-endorsed direction, relayed:** force is established by
whoever adopts, and an author's conviction is not force
([five normative concerns](../architecture/domain/knowledge-establishment-and-guidance.md#five-normative-concerns)).
The direction of 14 December adds that an adopting authority "may
establish TDD as recommended, expected by default or mandatory".

**What is unclear.** What force attaches to: a whole artefact, or a
statement within it. And whether "recommended, expected by default or
mandatory" is a vocabulary or an illustration.

**Why it matters.** A directive often holds an outcome that must be met
and a manner that is advised. One force per artefact makes the adopter
choose between over-binding the manner and under-binding the outcome.
It is also what separates the direction's seven items "intended outcome"
and "required or permitted means".

**Evidence.** In the Charter service, force is a token on the directive,
stated by its author: `required`, `lenient-adherence` or `advisory`. The
contract says Charter "does not tell an outcome obligation from a
procedural one". A separate lever, a governing preset's required items,
lets an adopter make an artefact's adoption mandatory. So today an
author states force per artefact and an adopter can require adoption,
which is neither adopter-established force nor statement-level. This is
the matter the Architect left open on 12 December as D-C
([above](#charter-matters-left-open-on-12-december-2026)).

**Alternatives and their consequences.**

- *Force per artefact, set at adoption.* Simple, and moves force to
  where the direction puts it. Authors split artefacts to separate
  outcome from manner.
- *Force per statement, set at adoption.* Expresses the distinction
  directly. Needs statements to be identifiable, which meets the same
  question as principle identity.
- *Author's token as a default, adopter's decision overrides.* Closest
  to what exists. The answer must then say whose statement each force
  is, or an author's default reads as the adopter's decision.

**Decision required now?** No. Before force is represented beyond
today's tokens.

**Recommendation.** None between the first two. Whichever is taken, the
third's rule holds: an answer says whose statement a force is.

*Since 21 December 2026* (**Decided**, [consolidated handover](../context/architect-handover-2026-12-21-keystone-consolidated.md),
Keystone D6, confirmed first-hand). Three things are distinguished: the
author's normative intent ("obligation, recommendation, default or
discretionary guidance"); "authority established by adoption and
contextual applicability"; and communicative purpose ("instruction,
rationale, background or example"). "Examples are not weak
requirements. An author labelling an instruction REQUIRED does not
establish its authority over a consumer." The universal five-value
statement-authority taxonomy of Charter #516 (INVARIANT / REQUIRED /
DEFAULT / EXAMPLE / BACKGROUND) is not introduced "at present"; structured
statement semantics are revisited "when a concrete consumer journey
establishes a need", and "This is not a prohibition on structured
governance." So where force comes from is decided (adoption and
applicability); what it attaches to, an artefact or a statement, and how
it is represented stay open, as above. The direction is read on
[five normative concerns](../architecture/domain/knowledge-establishment-and-guidance.md#five-normative-concerns).

### Charter's existing enforcement vocabulary against the boundary

**Decided:** Charter "does not enforce how consuming actors use that
governance", and keeps its own responsibilities for access control,
authority over its records, integrity, deterministic resolution and
intelligibility
([what Charter answers for](../architecture/domain/charter-domain.md#what-charter-answers-for-and-what-it-does-not)).
The direction asks that existing semantics that conflict be highlighted.

**What was found.** No statement in the Charter repository, as read,
says that Charter verifies or enforces a consumer's conduct. Several of
its decisions say the opposite in terms: "The charter service does not
run a machine and does not check that a client follows it" (ADR-0050),
and of a directive's force, "Charter passes the token through as
authored and judges no outcome". The word "enforce" is nevertheless used
there for four different things.

| Use in the Charter repository | What it is | Against the boundary |
|---|---|---|
| Activation writes "enforce the required set"; deactivating a required artefact is refused; integrity levels on derived packs; scoped tokens | Charter guarding its own records | Within it: "Authority to establish or modify its records", "Access control", "Information integrity" |
| The `enforcement` field of a directive, `required` meaning "The directive must be followed" | A statement of force | Within it, as "serving an enforcement expectation". The field's name invites the other reading |
| A guard as "an enforced check", with "the charter declares it and the client runs it" | A declaration the client executes | Within it. The glossary line and the ADR title ("guards are enforced checks") read alone say more than the decision does |
| "the primary way a rule is enforced"; "how you adopt and enforce governance across projects"; the guide "Enforce presets on an organization's projects"; "the governance authority of the Brain Kitty product line"; "the sole authority that decides which charter artifacts apply to a given mission run" | Descriptions of the product | The first three describe required adoption, which is Charter's own record. The last two read as the "universal organisational authority service" and "decision engine" the direction rules out, though what they describe is resolution |

**Why it matters.** The boundary is ratified, and a consumer reading
"enforced" in Charter's contract may reasonably expect Charter to have
done the enforcing.

**Alternatives.** Leave the vocabulary and rely on the decisions that
qualify it. Or ask Charter to distinguish, in its own words, guarding
its records, stating force, and declaring checks a client runs. Renaming
fields is neither proposed nor needed: the direction of 12 December
keeps an implementation's historical terms.

**Decision required now?** A confirmation of the reading in the table is
enough. Any change of wording is Charter's to make under its own
governance.

**Recommendation.** Confirm the reading, and pass the fourth row to
Charter as an observation.

*Note, 25 December 2026.* "The Brain Kitty product line" in the fourth
row quotes Charter's text. The product-line classification is retired
(see the note under the
[dispositions of Front Door II](#raised-on-24-december-2026)); the quotation
is kept as evidence of that text.

### Responsibility leakage into Charter: what the evidence shows

**Decided:** what Charter owns, may express and does not thereby own
([what Charter answers for](../architecture/domain/charter-domain.md#what-charter-answers-for-and-what-it-does-not)).
The
[second supplement](../context/architect-direction-2026-12-14-cartographers-compass.md#grounding-assignment)
asks for a review of "actual or potential responsibility leakage" in
eight areas, each concern classified as: 1, legitimate representation or
consultation; 2, actual ownership of a responsibility; 3, incidental
implementation coupling; 4, unresolved semantic allocation; 5, a
genuinely useful shared capability. It adds: "Do not recommend
relocation or extraction merely because a concept appears in more than
one domain." None is recommended here.

**What was found, in one sentence.** In the Charter repository as read,
nothing was found that executes, tracks, verifies or records operational
work: the leakage the steer guards against is not present there as
ownership. What was found is vocabulary and a few couplings that invite
it, and, in the Events repository, one responsibility that is owned
where the steer says it should not be allocated.

The classifications are the preparing session's reading of evidence
gathered by its research agent; three of the quoted statements were
re-read at source by the session itself (the Events write-service
contract, Charter's `role_pins` and its built-in guard list).

| Area | What exists (evidence, not intended architecture) | Class | Why |
|---|---|---|---|
| Lifecycle declarations, guards and emits | Charter "owns the model of a state machine (states, transitions, guards, events)" and "does not run a machine and does not check that a client follows it" (ADR-0050). "An action only emits... The client sends the events" (ADR-0050, decision 16); "The charter service sends no events" (ADR-0051). At load it checks a guard's schema; "the client enforces" (ADR-0054). Emits and the event registry are decided and not built. | 1 | Declaration and well-formedness only: "intellectual guidance concerning operational lifecycles". |
| The built-in guard list | A closed enumeration in Charter's code of one client's lane predicates, such as `REVIEW_APPROVED`, "the checks a client's own code implements". | 3 | Charter's kernel knows one consumer's checks by name. It evaluates none of them. |
| Workflow artefacts: mission types, steps, routing catalogue, procedures | Read-only surfaces. No parameter or schema carries a mission, run or work-package identifier; the service is "a pure, rebuildable read model of files on disk". A request may say what the client is doing; nothing of it is stored. | 1 | No Mission progression is held. |
| Statement-level normative authority | Force is a token on a directive, "as its author states it"; integrity rules and validation criteria are plain lists with no force of their own. Separately, an adopter may make adoption mandatory (`mustHave`) and a pack may lock an artefact. Charter refuses its own writes that break these. | 1 and 4 | Representation; and an unallocated question, already [referred](#statement-level-normative-force): force is authored, per artefact, and for directives only. |
| Organisational roles and authority | "Steps name roles, never profiles." Profiles carry a role and a `performer` ("an agent or a human"). An organisation's `role_pins` bind a role to a profile, tighten-only. No owner, approver or holder appears in any schema, and there is no identity model beyond configured bearer tokens. Charter's four authorities (publication, composition and establishment, modification, consultation) are over its own operations. | 1 and 4 | Kinds of role and Charter's own establishment authority are within the boundary. A role pin, and human-or-agent on a profile, say which kind of performer fills a role: governance of how work is done, or an assignment of responsibility expressed as governance. |
| Activation versus operational execution | The activation document is "packs, selected, deactivated and environment". No operation records that a practice was performed, a guard's verdict or compliance. "Charter emits no permission." | 1 | Adoption only. |
| Asset provisioning and selection; profile and model selection | Charter serves asset bytes and "does not render"; "command projection is core-side". For a role it returns candidates: "several are a tie the service does not break", "the client picks"; model routing is "advisory only". The answer speaks of "the established allocation" under a pin. A skill's target pattern names one client's command line. | 1 and 5; 4 for the word "allocation"; 3 for the client's name in the contract | Deterministic ranking and candidate lists are a useful shared capability and decide nothing. "Allocation" is coordination's word on these pages, and a consumer could take the answer for the assignment. |
| Mission commissioning and objective ownership | Charter holds no objectives, Missions or commissioning. Its glossary's "Charter-Mediated Selection" calls the project or organisation charter "the sole authority that decides which charter artifacts apply to a given mission run"; the entry is imported from the Core glossary and describes resolving the activated set. | 1; 4 for the wording | Contextual resolution. "Sole authority... for a given mission run" can be read as authority at the level of a run. |
| Events: decision points and approval semantics | The decision-point reducer treats only a human Mission owner as able to resolve, on fields the producer asserts, and drops other resolutions from the reduced state as anomalies. Separately, the Events repository's write-service contract says: "The service is authoritative: it owns the lane state machine, the guards and dependency gating"; its lane machine is "ported from core" and its refusals include `reviewer_approval_required`. It does not read Charter's declared lifecycle. | 2 and 4, of Events and not of Charter | The repository that keeps the record also holds the rule for which change of standing is legal, and a rule for who may decide. The same lane machine and review guard are declared in Charter and enforced in the Events repository with no stated link between them. |

**What is unclear.** Two wordings. The other two items were settled at
closeout and on 17 and 24 December 2026.

- **Roles.** Whether saying that a role is filled by a human, or by a
  given profile, is governance (how this organisation works) or the
  assignment of a responsibility (who does it).
- **"Allocation" in a selection answer.** Whether Charter's answer for a
  role is a candidate list, as its decisions say, or the allocation, as
  the word suggests.
- **The lane machine, held twice.** **Decided.** Charter declared it, and
  the Events repository's write service enforced a hardcoded copy. Operational
  coordination decides
  ([who holds the legality of a change of standing](#who-holds-the-legality-of-a-change-of-standing)),
  and in Events 13 "legality stays in Core"
  ([answers of 24 December 2026](../context/architect-answers-2026-12-24-events-13.md)).
- **The write service in the Events repository.** **Decided** at
  closeout: the recording responsibility is distinguished "from the
  technical component realising it". So a service in that repository
  that refuses writes on domain grounds is not, for that reason, part of
  the recording responsibility. The previous item settles the rest.

**Why it matters.** The two left are small and are about words. The
other two decided where "what may happen next" is authoritative.

**Alternatives that were weighed**, for the last two together. *Wayfinder's
reading:* the disposition of 17 December matches the second, with the
definition supplied through Charter; it names no alternative itself.

- *Record and legality are one responsibility.* The keeper of the record
  refuses illegal entries, so the record never holds one. This is what
  existed before Events 13. It gives the record's keeper a say over progression, which the
  supplement's sentence on Events reads against, and it loses the entry
  that shows an illegal thing was attempted.
- *Legality belongs to coordination; the record admits on its own
  terms.* The four questions (admissibility, legality, authorisation,
  evidence) have four owners. Matches the supplement. Needs coordination
  to hold the rule that the write service holds today, and says nothing
  yet about how.
- *Legality is declared once, in Charter, and enforced by whoever
  consumes it.* One source for the lane machine. Consistent with
  Charter's boundary only while Charter declares and others enforce;
  the enforcing party is then the second alternative's question again.

**Decision required now?** No; the wordings can wait.

**Recommendation.** None is needed on the last two. On the first two, ask Charter to say in its
own contract that a pin constrains candidates and assigns nobody, and
that a selection answer is a proposal; both follow from decisions it has
already made.

### Decision-point semantics and event admissibility

**Decided** (direction of 14 December 2026, section 11):
recording a decision is not granting authority, and recording a
rationale is not approval. Events integration "remains a
separate evolutionary undertaking". The scenario is illustrative
([a decision moment during a Mission](../architecture/domain/decisions-and-operational-history.md#a-decision-moment-during-a-mission)).

**What is unclear.** Four things. Whether a decision moment as the
direction describes it is the existing decision point, a use of it, or
something beside it; the existing contract already calls its own
version "Decision Moment V1", so the name is taken. What an authority field in a recorded event means
when nothing verifies it. Whether a recorded decision by an actor
without the authority is admissible as an event. And how a referral to
an authority holder, and an authorised exception to a binding
obligation, are recorded.

**Why it matters.** The existing contract fixes "human mission owner" as
the only holder of final authority and reports anything else as an
anomaly. The direction has authority delegated within limits and located
by the organisation, and has an authorised actor decide alone. Read
strictly, the existing rule would flag as anomalous exactly the
autonomous decision the scenario allows.

**Evidence.** The
[table on the decisions page](../architecture/domain/decisions-and-operational-history.md#a-decision-moment-during-a-mission).
In short: five event types and five states; an ADR form with required
rationale, alternatives and evidence references and three asserted
authority fields; a planning-interview form with none of those, which is
the only form with producer rows; a reducer that checks the asserted
fields against each other and reports anomalies without rejecting; no
referral, delegation, exception or governance reference; a
denied-authority event that exists as a schema only. The contract's
changelog calls it "frozen for Decision Moment V1". One discrepancy
inside that repository: its documentation's state diagram allows an
override from open, widened or discussing, and its code allows it only
from resolved. Earlier research here found 983 resolved decision points
in a ledger, all of the planning-interview form
([Hidden Treasure](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/existing-capabilities-governance-and-events.md)).
The Architect's
[confirmation of 13 December 2026](../context/architect-confirmation-2026-12-13-option-a.md)
already keeps lifecycle legality, actor authorisation and event
admissibility apart.

**Alternatives and their consequences.**

- *Asserted authority, recorded as an assertion.* The record says what
  the producer claimed and is read as a claim. Fits what exists and the
  distinctions above. The reducer's owner-only rule would need to become
  a report and not a judgement of validity.
- *Authority referenced, not asserted.* The event carries a reference to
  where the delegation is established. Verifiable by a reader. Needs an
  organisational source to refer to, which is only prospective.
- *Authority verified at admission.* An event from an unauthorised actor
  is refused. Makes the record of what occurred depend on a judgement of
  who may decide, and loses the record of an unauthorised decision,
  which is itself something that occurred.

**Decision required now?** No. Before the Events integration is taken
up.

**Recommendation.** The first now and the second when there is something
to reference. Against the third: what occurred is recorded whether or
not it was authorised.

### Authority sources and delegation scope

**Decided:** the organisational domain's purpose, boundaries and
realisation (9 December 2026), and that a prospective organisational
capability is recognised and not commissioned (14 December 2026;
[a prospective capability](../architecture/domain/organisational-domain.md#a-prospective-capability)).

**What is unclear.** Where authoritative information about delegation
comes from when Charter resolution needs it, and how it is told from
what an actor declares. What a delegation's scope is expressed in:
decisions, kinds of work, environments, amounts of risk. What an
"operational frame" is. And how accountability and decision authority
are related where they are not the same party.

**Why it matters.** "An actor's declaration of its operational
circumstances must not grant it additional authority." That holds only
if what an actor declares and what an authority established can be told
apart when both arrive in one request.

**Evidence.** These pages already say that who may decide has three
answers, and that a caller-supplied label establishes nothing. The
Charter service has four authorities over its own operations and five
token scopes (ADR-0087), which govern Charter's records and not who may
decide about work. The Events contract carries an asserted authority
role and a path that nothing reads. No material from the Spaghetti SaaS
undertaking is in this repository or in Charter's. "Operational frames"
appears in the direction's list without a definition. *A reading, not a
finding:* the bounds within which a delegate may act without referring,
which is this domain's "scope and limits of delegated authority".

**Alternatives and their consequences.**

- *Established with governance.* Whoever establishes a Charter also
  states the delegation information resolution may use. One place.
  Moves towards Charter owning organisational authority, which the
  direction rules out.
- *Supplied with each request, attributed.* The asker passes delegation
  information with its source, and the answer says which inputs were
  declared and which were authoritative. Charter owns nothing. Depends
  on the source being checkable.
- *Not an input at all.* Charter resolves governance only, and the actor
  asks the organisation separately. The cleanest boundary. Any allowance
  that depends on who is asking stays undetermined in Charter's answer.

**Decision required now?** No. Accountability against decision
authority is already
[on the worklist](#who-answers-for-an-undertaking-and-who-accepts-a-result),
and the direction's statement that the two "may be related without
being identical" agrees with what is decided there.

**Recommendation.** The third as the default and the second where an
allowance turns on delegation. Ask the Architect what "operational
frames" means before it is used as a term.

*Added 28 December 2026:* consumer requirements for finding, limiting and
withdrawing delegated authority are
[deferred](#shared-operational-context-and-authority), with
[#162](https://github.com/open-kitty/wayfinder/issues/162).

### Applicability, suitability and authorised exceptions

**Decided:** the five states of an obligation (12 December 2026, D1).
Also **Decided**, on 14 December 2026: that
inapplicable guidance and applicable guidance judged unsuitable are
different; and that "a binding obligation requires an appropriately
authorised exception"
([exceptions](../architecture/domain/contextual-governance.md#exceptions-and-failure)).

**What is unclear.** Who may authorise an exception to an obligation
that came from a particular context, and how that is known at the moment
of work. What an actor does between finding a binding practice
unsuitable and receiving an answer. And whether an author-declared
allowance and an authority's exception are one thing or two.

**Why it matters.** This is the path every actor with sound judgement
and limited discretion will take. If it is slow or unintelligible, the
practical outcomes are silent deviation or compliance against the
objective.

**Evidence.** The Charter contract has three states of author-declared
allowances (unspecified, none declared, specified; ruling D10) and no
separate exception. Ruling D10 says the absence of declared allowances
does not establish that no authority can authorise an exception. The
Events contract has no exception or waiver record. Who may waive what
was made binding is rule 6 of the candidate
[rules of combination](../architecture/domain/contextual-governance.md#rules-of-combination),
claimed for one scenario.

**Alternatives and their consequences.**

- *Allowance and exception are two things.* An allowance is written into
  the material by its author; an exception is a decision by an authority
  for a case. Matches D10. Two things to represent.
- *One thing with two sources.* Simpler to consume. Blurs who decided.

**Decision required now?** No.

**Recommendation.** The first. What the actor does while waiting is
already an open matter under
[refusal, lapse and concurrent attempts](#refusal-lapse-and-concurrent-attempts)
and is not reopened here.

### Creed composition and contextual inheritance

**Decided:** a Creed expresses intellectual orientation and is not a
Charter; one Creed may stand behind different operational expectations
([Creed and Charter](../architecture/domain/knowledge-establishment-and-guidance.md#creed-and-charter)).
"The exact composition, inheritance, revision, scope and representation
mechanisms remain open."

**What is unclear.** Whether a project's Creed inherits, refines or
merely cites an organisation's. Whether a Creed is established by the
same act and authority as a Charter. Whether a Charter records which
Creed informed it. And what happens to established Charters when a
Creed is revised.

**Why it matters.** "An organisation may retain a consistent Creed
whilst establishing different operational expectations" is only useful
if a reader of one Charter can find the Creed behind it and tell which
differences were deliberate.

**Evidence.** The Charter glossary describes a project creed as "prose
telling agents the intent, plus value weights with rationales"; its
notes record the carrier as not built. The shape of a creed is open as
V-A ([above](#charter-matters-left-open-on-12-december-2026)). The
Architect's clarification of 12 December keeps tenets and value
preferences complementary and says a sparse creed may be more
informative than a full one.

**Alternatives and their consequences.**

- *A Creed is intellectual material, cited by Charters.* It is authored
  and offered like other material, and establishment refers to it. No
  inheritance mechanism. A revision changes nothing in force until
  someone re-establishes.
- *A Creed is established per context, layered.* Organisation, then
  project. Familiar. This is the storage hierarchy the direction's
  diagram brief says to avoid prescribing, and it invites reading a
  Creed as governance.
- *Both: authored once, adopted per context.* A Creed is material, and
  adhering to it is an authorised act like any adoption. Consistent
  with how principles are now treated. More to represent.

**Decision required now?** No.

**Recommendation.** The third, as the one that treats a Creed as the
direction treats a Principle.

### Value-impact assessments: representation and attribution

**Decided:** "Attributed value-impact assessments may inform situated
decision-making. They do not replace it." "Do not introduce a mandatory
value-scoring system, a fixed numerical allocation budget or an
automated judgement mechanism."

**What is unclear.** Whose statement an assessment is and how that is
shown. Whether an assessment is a number, a direction, or prose with a
rationale. And what becomes of the earlier design material that is
numerical: a signed preference from -1 to 1, a 100-point budget and
calculated effects.

**Why it matters.** An unattributed number next to a practice reads as a
property of the practice. The direction's word is "attributed".

**Evidence.** Charter ADR-0028 has impacts as `{value, strength,
rationale}` per artefact; its ADR-0014 has "100 points to distribute".
The discussion package of pull request 762 proposes that impacts become
attributed statements that "Charter never derives". This is V-C
([above](#charter-matters-left-open-on-12-december-2026)). The
[glossary](../context/glossary.md#values-and-creeds) entry for value
preference no longer states a numerical form as its definition.

**Alternatives and their consequences.**

- *Attributed statements, numbers optional.* An assessment names its
  assessor and may carry a strength. Calculations stay possible on
  request and are marked as the asker's.
- *Prose only.* Nothing to mistake for a score. Nothing to compare.
- *Numbers as the model, attribution added.* Least change. Keeps the
  budget as the centre of establishment.

**Settled at closeout.** The reach of "mandatory": "reject compulsory
scoring or centralised judgement as prerequisites for governance
selection. Optional consumer-side decision support remains legitimate"
([closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#10-q10--cartographers-interpretations)).
A budget or a calculation is therefore a consumer's choice.

**Decision required now?** No.

**Recommendation.** The first.

### Objective ownership and the commissioning of Undertakings

**Decided** ([closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#10-q10--cartographers-interpretations)):
higher-level coordination is "an additional problem-space concern", not
to be "definitively subordinate[d]" to strategic coordination "before
further cartography establishes that relationship"
([domain hub](../architecture/domain/README.md#higher-level-coordination-an-additional-concern)).
An earlier revision placed it within strategic coordination as a
Candidate and asked for confirmation; the placement is withdrawn.
Strategic and operational coordination remain distinct, and an Objective
stands above the Undertakings that pursue it.

**What is unclear.** How the additional concern relates to strategic
coordination, which already holds "deciding what is worth pursuing": the
cartography the decision defers. Who holds an Objective that several
Undertakings serve, and who may commission an Undertaking against it.
Whether initiatives and programmes compose recursively, and how
coordination works between initiatives that do not share an owner.
Whether "commissioning" is the same act as "establishing" an
Undertaking. "The exact terminology, information ownership,
commissioning semantics and oversight mechanisms remain open."

**Why it matters.** The structural view has no box for the concern yet.
When the cartography is done it either gains one or redraws the line
around strategic coordination.

**Evidence.** The strategic coordination page holds goals, priorities
and establishing Undertakings, and lacks relations between
Undertakings, dependencies, effort and collective oversight. The
[methodology](../context/methodology.md#collaboration-between-initiatives)
describes collaboration between initiatives informally. "Objectives
above Undertakings" and "nested Undertakings and delegated fulfilment"
are listed [below](#what-the-design-does-not-yet-answer) as unexercised.

**Decision required now?** No. It waits for the cartography and for a
case that exercises it.

**Recommendation.** When it is taken up, start from what the strategic
coordination page already holds, so that "deciding what to pursue" is
not described twice. Treat "commissioning" as establishing an
Undertaking together with entrusting it to someone, which are already
two acts on that page.

### Conceptual domains and their possible realisations

**Decided:** domains are not components, and a capability need not mean
new software. Also **Decided**, on 14 December 2026:
"not every problem domain or
coordination capability described by OCDD needs a dedicated software
component". The seven concerns of the direction's table "do not
establish deployment topology, mandatory services or a synchronous
interaction chain"
([seven concerns, correlated](../architecture/domain/README.md#seven-concerns-correlated)).

**Decided at closeout:** the responsibility of recording operational
occurrences and evidence is distinguished "from the technical component
realising it". "Events" in the table is the responsibility.

**What is unclear.** One reading the correlation depends on, and one
wider matter. Whether "Collaborating actors" is a
concern beside the domains or the participants in all of them. And, for
each concern that has an independently useful capability in prospect,
who owns its information and what it must be able to do alone: the
organisational capability, anything for higher-level coordination, and
Charter's own independent utility now that it is "an independently
useful intellectual library".

**Why it matters.** The table places a component name (Events), a
mechanism (the event bus) and people (actors) in one list with four
concerns of the problem space. Read as a list of parts, it would become
the component model these pages say a domain map is not.

**Evidence.** The logical architecture has an *Operational record*
responsibility and says the intended Events contract "is not yet
described". The domain hub puts carrying messages among the generic
capabilities, where "no meaning lives". The
[information ownership](../architecture/domain/information-ownership.md#who-is-the-authority-for-what)
page gives each operational fact one authority and is Candidate. The
rulings of 14 December on the roadmap accept, under R-5, distinguishing
"intellectual ownership, provisioning, registration, consumer selection
and authoritative governance resolution", with specific ownership
decisions left open.

**Alternatives and their consequences.**

- *Read the table as concerns, of different kinds.* As the hub now does.
  Nothing is added to the structural view.
- *Read it as the intended set of collaborating parts.* Simple to
  communicate. Contradicts the direction's own closing sentence on that
  section.

**Decision required now?** Only confirmation of the reading on actors.
The ownership questions wait for the designs they belong to.

**Recommendation.** Confirm the first. Take information ownership for
the organisational capability and for higher-level coordination when
either is taken up, starting from the test already used for Charter:
can it be used alone to achieve a goal.

## Decided on 16 December 2026, after Operation Native Kitty

### Harness adaptation and native delivery

**Decided** ([disposition of 16 December 2026](../context/architect-disposition-2026-12-16-native-kitty.md), D1 to D4).

The [commission of 16 December 2026](../context/architect-direction-2026-12-16-operation-native-kitty.md) asked that harness adaptation
be recovered and elaborated, and that outstanding questions be put to the
Architect. The elaboration is on
[harness adaptation](../architecture/logical-architecture.md#harness-adaptation).
Four questions were put, each with alternatives and a recommendation,
from the evidence of
[Operation Native Kitty](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-native-kitty-2026-12/README.md)
(a static reading of `open-kitty/spec-kitty` at `341cb19158`,
`open-kitty/open-packs` at `ce51f84` and `open-kitty/spec-kitty-charter`
at `6ce345d`; evidence, not intended architecture). The Architect decided
all four the same day. The questions as put, with their evidence and
alternatives, are in
[pull request 60](https://github.com/open-kitty/wayfinder/pull/60), at
[`f0fb943`](https://github.com/open-kitty/wayfinder/blob/f0fb943baed61cc202dc96a59f682ff0d11add0b/docs/plans/open-decisions.md#harness-adaptation-and-native-delivery).

| Question put | Recommendation | Decided |
|---|---|---|
| 1. Are authored operational skills intellectual material, a delivery asset, or both told apart? | Both, told apart | **D1.** "An authored operational skill may contain intellectual material, constitute a native delivery asset, or fulfil both purposes." The concerns are distinguished semantically; separate artefacts, storage locations or ownership boundaries are not required to express the distinction. |
| 2. May a native artefact be only a pointer into coordination? | Allow it for a recipe's steps, which narrows the drafted "must not be fused" row | **D2.** "Pointers are legitimate", including to Charter consultation or operational coordination. "The objection is to unnecessary compulsory mediation, not indirection itself." The [row](../architecture/logical-architecture.md#carried-together-and-not-fused) is narrowed accordingly. |
| 3. Where does native provisioning sit: with delivery, with places to work, or with the aggregating product? | With delivery, for meaning | **D3.** Three logical responsibilities: harness adaptation, environment provisioning and product composition. They may share an implementation; no separate service, repository or deployment boundary is mandated. The recommendation is not taken: provisioning is told apart from preparing native forms. |
| 4. How much must a native form carry? | In proportion | **D4.** "Proportionate delivery with authoritative access": complete material, a contextual selection, a summary or a reference, chosen for contributor capability, circumstances and harness affordances. Meaning, provenance and normative force are preserved; consequential obligations are never silently omitted; incompleteness and retrieval failures are made intelligible. Compulsory duplication of the entire applicable Charter is not required. |

**Left to solution design.** Which component or product carries each of
the three responsibilities of D3; the form of a pointer, of a selection
and of a statement of what was left out; how a performer learns that a
reference could not be followed. "No additional implementation
commission or service decomposition is authorised by these decisions."

**Also settled the same day.**

- **The Open Door direction is recorded.** The three sentences an earlier
  revision cited as relayed are items 1, 3 and 4 of the
  [Open Door reconciliation direction](../context/architect-direction-2026-12-16-open-door-reconciliation.md),
  which follows the
  [Open Door commission](../context/architect-direction-2026-12-15-operation-open-door.md).
- **The hypothesis is superseded.** The research findings are accepted,
  with their counterexamples and limits. The hypothesis of recent harness
  adaptation atrophy is superseded by "the more precise observation of
  diminished independent utility despite increasing integration
  breadth", and no further historical investigation is required for this
  undertaking.

## What the design does not yet answer

Work not done, rather than decisions waiting. Allocation to repositories
and technical contracts are [left to solution design](#left-to-solution-design);
identity under
[what an assurance claim establishes](#what-an-assurance-claim-establishes);
Events under [the contracts Core adapts to](#the-contracts-core-adapts-to).
Besides those:

- **The separated arrangement is unobserved.** Its record's witness, and
  the one shared line that exclusivity across clones would need, are not
  designed.
- **The rules of combination rest on one scenario**, one rule never
  exercised.
- **The all-or-nothing monolith is not excluded.** The
  [five separability checks](../architecture/logical-architecture.md#five-separability-checks)
  are reasoning aids with no measure.
- **Delivery into a native form is unexercised as a collaboration.**
  X-81, X-82 and UCap-29 were written from a historical reading of one
  implementation, within the bounds the
  [disposition of 16 December 2026](../context/architect-disposition-2026-12-16-native-kitty.md) sets. No worked collaboration
  and no experiment has walked them.
- **Coordination needs behind the relay burden.** The delegate's
  direction of 18 December 2026 asks that the burden of relaying between
  sessions be recorded as evidence for UCap-10 and UCap-11, and that
  actual coordination needs be investigated "through the existing
  provisional realisation before selecting notification or persistence
  mechanisms"; "No implementation authorised"
  ([Living Blueprint record](../context/architect-commission-2026-12-18-living-blueprint.md)).
  The evidence is on [discover before building](../handbook/discover-before-building.md).
  The needs are not yet stated. *Added 28 December 2026:* two dispatchers
  report late and crossed messages, conflicting rulings by two routes, and
  approvals relayed to sessions that could not act on them
  ([evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/constraint-aware-delivery-2026-12/README.md),
  testimony). The relayed trial asks that three things be kept apart: finding a decision that
  was already made, holding a grant of authority, and giving a consent that a
  platform requires. Consumer requirements that state some of the
  needs are
  [deferred](#shared-operational-context-and-authority).
- **Compatibility across the pack format, Charter's interface and
  Core.** Each owns its own contract version (D-11 is Charter's), but who
  declares which releases work together is not stated. ADR-0007's first
  release condition was unmet when this was written; Charter has since
  reported a release that reads Open Packs v0.2.1
  ([entry of 20 December 2026](../changelog/2026-12-20-release-conditions-1-and-4.md)).
  Whether the condition is met is the Architect's to say.
- **Unexercised:** Objectives above Undertakings; nested Undertakings and
  delegated fulfilment; publication and preservation as dispositions;
  reflection into recipes; storage other than version control. Nobody is
  compelled to look for a stray change that conflicts with nothing. How a
  replacement report names content that cannot be attributed to a
  contribution is untested; the duty to report stands.

## Left to solution design

Design choices. The direction is enough to begin each; none needs an
architectural decision first.

- The floor of a mechanism that follows a recipe: initial state,
  terminality, a pending transition apart from state.
- Recursion and delegated fulfilment: delegation does not by itself make
  the pursuit an Undertaking (accepted in principle by the Architect on 20 December 2026 ([rulings](../context/architect-rulings-2026-12-20-outstanding-decisions.md#108--clockwork); [answer 2](../context/architect-answers-2026-12-20-clockwork.md#the-operators-message-on-the-research), relayed)). Left open: who may establish an
  Undertaking for a delegated pursuit (with
  [who answers for an Undertaking](#who-answers-for-an-undertaking-and-who-accepts-a-result)),
  whether a pursuit that is not one is a nested arrangement or an
  attempt, and how far such nesting is part of the architecture.
- Which component or repository carries each responsibility and holds
  each contract, which copy is the record for a meaning held more than
  once. This is the next design step. The first increment is no longer
  among them (**Decided**,
  [closeout decisions](../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md#3-q3--supersession-of-r-3)).
- Technical contracts: identifier formats, the form of an operation
  intent, the convention by which a contribution names its work and
  attempt, correlation, duplicate delivery, recovery. A component owns
  them.
- The commands, queries, facts and notifications of each collaboration,
  with who consults governance and who reports.
- Contribution identity, provenance and external references.
- Who judges that a decision or an event is operationally significant, and
  what record is proportionate to it.
- Who notices that a recorded decision, authorisation or assurance has
  lapsed or no longer applies to the current result.
- Who maintains local copies of an Active Charter and who detects a
  discrepancy.
- What a neutral state readout contains.
- Packaging and deployment.
- Allocating expectations to components and binding them to verification.
- How a role that a recipe asks for is bound to a holder.
- Selecting and activating a Charter, and activation per context.
- Values, creeds and scores, and exclusivity between offering elements.
  Values and Creeds have since been referred for decision:
  [Creed composition](#creed-composition-and-contextual-inheritance) and
  [value-impact assessments](#value-impact-assessments-representation-and-attribution).
  Scores and exclusivity remain here.
- How a Charter says that a practice is met by a guarantee provided
  elsewhere.
- How applicable expectations reach an actor invoked directly.
- Where technical permissions are allocated.
- Whether a human participant is an Execution Provider. The Architect
  kept this for discussion on 1 December 2026.
- Whether a first realisation must support storage other than version
  control (UJ-14).
- Classifying the domains as core, supporting or generic. Deferred by the
  Architect; the organisational domain is supporting.

## Settled earlier

Not open. Listed so that an old question is not asked again.

| Settled | By |
|---|---|
| The current problem-space direction takes precedence over incompatible earlier solution-space assumptions | [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md), Accepted (Decision 1 of the [disposition](../context/architect-disposition-2026-12-11-hidden-treasure.md)) |
| Authority over a meaning or contract follows domain responsibility | ADR-0005 (Decision 2) |
| Shared work semantics: Work Package, Execution attempt, Contribution and disposition | ADR-0005 (Decision 3) |
| Placement roles are logical; co-located and separated arrangements are both supported | ADR-0005 (Decision 4) |
| What Core adapts to: ADR-0004 stands, qualified for Events only; the proposed ADR-0002 is withdrawn. The residue is [above](#the-contracts-core-adapts-to) | ADR-0005; the Architect's answer of 11 December 2026 |
| "Governed Operation" is kept as the name of an arrangement, meaning direct governed invocation. Definitions and governance implications of the names stay open, under [how expectations combine](#how-expectations-from-several-contexts-combine) | The Architect's [answer](../context/architect-answers-2026-12-11-clear-deck.md) of 11 December 2026 |
| ADR-0005 is confirmed | [Disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md), section 2.1 |
| An Undertaking should have an identifiable accountable party; accountability, responsibility, authority to assess and authority to accept are distinguished; no mandatory separation of duties. A Candidate answer is [recorded](#who-answers-for-an-undertaking-and-who-accepts-a-result) | The same disposition, section 2.2 |
| Custody remains seated within the work context; custody and the recording of operational facts are distinct logical responsibilities. The residue is [above](#custody-the-operational-record-and-the-coordination-destination) | Section 2.3 |
| What an established dependency should have; pursuing an Undertaking does not imply maintaining all it depends on; no universal registry. A Candidate answer is [recorded](#who-keeps-an-established-dependency-available) | Section 2.4 |
| Combining expectations belongs within the Charter problem space; neither "most restrictive wins" nor "most specific wins" is universal. A Candidate answer is [recorded](#how-expectations-from-several-contexts-combine) | Section 2.5 |
| The ten logical responsibilities are retained as candidates; neither seven nor ten is a required decomposition; they are validated through constructive design | Section 2.6; [logical architecture](../architecture/logical-architecture.md#the-responsibilities) |
| A component owns its technical contract; a domain responsibility owns the semantic meaning it expresses. Event mediation is a candidate realisation, not an unconditional requirement. Intended authority is not operational authority | Section 3; reconciled in [ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md) |
| Existing implementation behaviour is not ratified indiscriminately; the four guarantees are to be specified for representative arrangements | Section 4; a Candidate answer is [recorded](#which-existing-guarantees-are-supported) |
| [Silence, takeover and exclusivity](../architecture/domain/work-packages-and-execution.md#silence-takeover-and-exclusivity). The residue is [above](#refusal-lapse-and-concurrent-attempts) | The Architect's [answers of 12 December 2026](../context/architect-answers-2026-12-12-first-assembly.md#2-silence-takeover-and-exclusivity), answer 2 |
| Silent overwrite and undo: [protection against silent overwrite](../architecture/domain/guarantees.md#protection-against-silent-overwrite) | The same answers, [answer 3](../context/architect-answers-2026-12-12-first-assembly.md#3-silent-overwrite-and-undo) |
| Both readings of who holds the Coordination destination's records stay Candidate, for the first implementation to test. The entry is [above](#custody-the-operational-record-and-the-coordination-destination) | The same answers, [answer 1](../context/architect-answers-2026-12-12-first-assembly.md#1-custody-and-the-operational-record) |
| What an Undertaking is, and modelling restraint | [Direction of 11 December 2026](../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking) |
| Domain and subdomain are kept; Objective is strategic; no Value Realisation domain; Charter need not own every guard | [Response of 7 December 2026](../context/architect-response-2026-12-07-cartography-and-independent-lives.md) |
| No organisational service; the organisational domain is supporting | [Direction of 9 December 2026](../context/architect-direction-2026-12-09-organisational-domain.md) |
| The Charter service is authoritative for the Active Charter, as intended architectural authority; operational authority stays where it is until an authorised transition (disposition of Operation Clear Deck, section 3) | [Direction of 1 December 2026](../context/architect-direction-2026-12-01-wayfinder-and-charter.md), section 2 |
| The scope of Wayfinder: intended architecture, not descriptions of implementations | [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md) |
| The act of approval and the accountable role | [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) |
| Wayfinder's `main` keeps one required approving review and the pull-request-only bypass; the bypass is routine, since the GitHub review is not the approval act ([#11](https://github.com/open-kitty/wayfinder/issues/11); [repository governance](../operations/repository-governance.md#branch-ruleset)) | The Architect's [decision of 28 December 2026](../context/architect-decisions-2026-12-28-required-review-and-merge-authority.md) |
| No maintainers are appointed yet to instruct merges in Wayfinder; revisited when the community circle forms ([#12](https://github.com/open-kitty/wayfinder/issues/12); [authority to instruct merges](../operations/repository-governance.md#authority-to-instruct-merges)) | The same decision |
| "The 4.0 line keeps its own track" and "Capability before integration" are superseded by the one evolving product line and by Charter integration gating Core 4.0.0. The entry is [above](#whether-the-40-line-still-keeps-its-own-track) | The Architect's [answer 7 of 21 December 2026](../context/architect-answers-2026-12-21-keystone-reconciliation.md#7-the-40-line-keeps-its-own-track-and-capability-before-integration-are-superseded) |
| How this repository is run, and five rulings on the knowledge base (the operator's answers Q-01 to Q-14 of 29 November 2026) | Kept verbatim in the [record of the worklist](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/question-triage.md#the-operators-answers-of-29-november-2026) |

The Architect's answers of 11 December 2026 were given to the reconciliation's
referral and are kept in their own
[source record](../context/architect-answers-2026-12-11-clear-deck.md). The
[disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md)
ruled on the five matters that shape the solution architecture and named
Operation First Assembly, whose design the reference now carries as Candidate.
Its record, with the scenarios the Candidate answers were derived from, is
under
[First Assembly](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md).

## Sources

This page replaces three registers: the Untangled Kitty questions (UK-01
to UK-70), the domain questions (DA-01 to DA-33) and the earlier open
decisions (D-01 to D-16). The
[record of the worklist](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/question-triage.md)
lists every entry with where it went, and maps the old anchors of this
page to the new ones. The UK and DA registers as they stood are kept in
the research record, which the
[record of the reconciliation](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md)
indexes. The earlier text of this page, with the decisions D-01 to D-16,
is at
[revision `173498b`](https://github.com/open-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/plans/open-decisions.md).

The entries under
[raised by the records of 16 to 19 December 2026](#raised-by-the-records-of-16-to-19-december-2026)
and [deferred until a stated condition](#deferred-until-a-stated-condition),
and the restructuring of 19 December 2026, come from the curator review
of Operation Clear Bearings
([commission](../context/architect-commission-2026-12-19-clear-bearings.md)).
It verified at source the findings of a review squad's debrief of the
same day, which was not published.

The direction the entries build on is in the Architect's
[disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md),
the
[disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md)
and the
[answers of 12 December 2026](../context/architect-answers-2026-12-12-first-assembly.md).

Hidden Treasure's
[architectural feedback](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/architectural-feedback.md),
[architectural review](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/architectural-review.md)
and
[evolutionary options](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/evolutionary-options.md)
are research evidence and recommendation. Statements here about existing
components are its observations. Nothing in them is decided by being used
here.
