---
okf_version: "0.2"
title: Research evidence
description: Historical records and investigation findings about existing implementations. Pertinent evidence, kept apart from guidance - not architecture and not decisions.
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Hub
agent:
  priority: 0.3
---

# Research evidence

This section holds what we have observed: historical records and
investigation findings about existing implementations. It also keeps pages
that have left the architectural reference, as written. They are evidence.
They are kept apart from guidance, and nothing here is a requirement or a
decision.

## What this section is

- **Evidence that can inform design.** An existing implementation can reveal
  capabilities, constraints, failure modes and assumptions. It does not
  determine the intended model (see
  [reasoning and evidence](../handbook/reasoning-and-evidence.md)).
- **Evidence with stated limits.** Each body of research says what was and was
  not exercised and verified.
- **Historical records are not revised.** A finished investigation's records
  are kept as written and are not rewritten to follow later architectural
  decisions. Where one is known to overstate, a note on it says so; the text
  stays. Research still in progress says so on its page.
- **Kept here by the Architect's direction** of 2026-12-01
  ([direction](../context/architect-direction-2026-12-01-research-placement.md)).
  [How this sits with ADR-0003](#how-this-sits-with-adr-0003) is below.
- **In the repository, not on the site.** By the Architect's decision of
  2026-12-01 this section is kept in the repository and is not published on
  the documentation site. Site pages link to it on GitHub.
- **Public.** Everything here is in a public repository. Unindexed draft
  material is not private material; a record is checked for public
  suitability before it is added.

## Bodies of research

| Research | Asked | Kept |
|---|---|---|
| [Operation Rosetta](./operation-rosetta/README.md), 30 November 2026 | What can the existing Charter ecosystem express, where are its boundaries and what does it guarantee? | Here: synthesis, nine reports, verification; the probe files are in the repository, not on the site |
| [Architectural coherence under distributed execution](./architectural-coherence/README.md), from 1 December 2026 | Do locally rational engineering decisions add up to architectural compromise, and would orientation help? A working hypothesis under test. | Here: problem statement, four stream reports and a synthesis |
| [Operation Independent Lives](./independent-lives/README.md), 7 December 2026 | Do the operational difficulties in the existing execution layer reveal missing or conflated responsibilities, inadequate collaboration contracts, implementation defects, or combinations of these? | Here: synthesis, a write-up for readers, seven work-package reports, an evidence register, an independent review and the corrections made after it; the probe files are in the repository |
| [Operation Crime Scene](./crime-scene/README.md), 8 December 2026 | Do the existing Spec Kitty CLI and Charter service repositories show engineering practice optimised for observable proxies instead of their intended benefits, and did that materially cause complexity, low-value verification, friction or misleading assurance? | Here: synthesis, the two streams' reports and addenda with their reviews, the charter stream's working files, a participant's analysis kept apart, a review of the synthesis and a corrections register; the core data bundle is in the repository. Each review was by a separate reviewer subagent with a fresh brief, run from the same session (see the [synthesis, section 7.6](./crime-scene/00-synthesis.md#76-what-independence-do-adversarial-subagent-reviews-provide)) |
| [Operation Switchyard](./operation-switchyard.md), 10–11 December 2026 | How do the Architect's original intent for placement, topology and coordination and Core's implementation at `7b376ae019` differ, are the divergences still justified, and what can responsibly be simplified? Includes a confirmed data-loss defect found during simplification. | Here: a page derived from the synthesis, with its evidence labels, its unratified recommendations and the decisions put to the Architect; the synthesis and its working files are not in this repository |
| [Operation Hidden Treasure](./hidden-treasure/README.md), 11 December 2026 | How can the existing ecosystem contribute to realising Wayfinder's intended architecture: what is worth carrying forward, where do current arrangements compromise it, and where should the intended architecture be reconsidered? Two working hypotheses under test, neither assumed. | Here: an executive debrief, a review of Wayfinder's own reference, a capability assessment with two evidence pages, operational probes, the relationship with remediation, evolutionary options and feedback to the architecture. Five separately briefed lines run from one coordinating session; not independent corroboration of one another |
| [Operation Clear Deck](./clear-deck/README.md), 11 December 2026 | Can the reference be reconciled into one coherent, current account of the intended architecture: what is kept, what is consolidated and what is retired? Not an investigation of implementations. | Here: an executive debrief, the triage of the earlier question registers, and the glossary as at revision `173498b`. It moved the three historical records below |
| [Operation First Assembly](./first-assembly/README.md), 11–12 December 2026 | Design, not investigation: how do the responsibilities collaborate in a directly invoked Governed Operation, a coordinated Mission and an interrupted execution, and what does that ask of a realisation? Nothing was executed. | Here: a debrief, the four design-line documents and the synthesis, kept as written. What the Architect decided and what stays Candidate is on the architecture pages |
| [Productivity stack, Charter and Open-Packs](./productivity-stack-2026-12/README.md), 12 December 2026 | How independent and collaboration-ready is Charter, has Open-Packs kept its structural and intellectual integrity, and what are the design alternatives for their evolution? Assessment, triage and design preparation; no implementation. | Here: the supplementary commission as given, the mobilisation and executive debriefs, and where the specialist records are; the consolidated research transfer. The specialist sessions were started by one dispatching session and are not independent corroboration of one another |
| [Realisations of the Charter responsibilities](./charter-realisations/README.md), 12 December 2026 | What existing software and content could carry the responsibilities around ways of working, and what do the Architect's rulings and the delegate's debriefs say of their evolution? Evidence and candidates, not direction. | Here: the evidence at pinned revisions, the realisations one by one, posture and purpose, and the consumer journeys; many rows relayed from other sessions. Moved from the architecture reference at landing; the short reading is in [candidate realisations](../architecture/candidate-realisations.md#charter-realisations-against-the-guidance-responsibilities) |
| [Operation Evolutionary Bridge](./evolutionary-bridge-2026-12/README.md), 13 December 2026 | Can Core evolve towards the intended architecture in small steps, and what did the lab of the Architect's delegate find when it tested its own expectations? Evidence and recommendations, not decisions. | Here: the lab's synthesis and debrief at pinned revisions, and a later [reconciliation with the reference](./evolutionary-bridge-2026-12/reconciliation.md) with traces, a referral and a handover note; several items in it are relayed and say so. |
| [Operation Pawl and Claw](./pawl-and-claw-2026-12/README.md), 13 December 2026 | Have the architectural ratchets caused significant friction in maintaining the Core CLI repository? Evidence and advice, not decisions. | Here: the findings at pinned revisions; the working record with every source reference is in the delegate lab's branch in Core. |
| [Open Book, Wayfinder issue 40: input for discussion](./operation-open-book/wayfinder-issue-40-input.md), 13 December 2026 | Are the restated Charter exchanges, the eight responsibilities and the seven collaborations the intended ones, and is their mapping to the ten logical responsibilities right? Input to a discussion; everything in it is Candidate. | Here: the five restated exchanges beside their original wording, with the differences; why X-75 was withdrawn; R1 to R8 and K-1 to K-7 as worded at a pinned revision; R5 before and after its rename; the mapping as a separate question. |
| [Direction check on 72 hours of merged work](./direction-check-2026-12-14.md), 14 December 2026 | Does the work merged into Core and Charter between 11 and 14 December 2026 move the ecosystem in the direction Wayfinder documents, or make later change harder, and what does it mean for integrating Charter into Core? | Here: a finished investigation's executive debrief and assessment at pinned revisions, kept as written, with its own roadmap inputs and the decisions it puts to the Architect; it decides nothing. Counts are from git history, not the GitHub API; most source reading was by two sub-readers briefed from one session |
| [Operation Parallax](./operation-parallax-2026-12/README.md), 14 December 2026 | Is the direction of 14 December sound, what does an adversarial reading find against it, and what follows for the roadmap and for Wayfinder's open issues? Evidence and advice, not decisions. | Here: a synthesis with a roadmap delta (applied to the roadmap page after the closeout of that evening) and decision agenda, proposed dispositions of the eleven open issues, the two commissioned reports at pinned revisions, and the starting inventory at `c390458`. Sessions started by one dispatching session; not independent corroboration of one another. The operational laboratory's findings are compared only as a relayed export records them |
| [Operation Bike Shed](./operation-bike-shed-2026-12/README.md), 15 December 2026 | Can an artificial contributor consume the Charter service directly, without the Spec Kitty CLI, and what does that say about which of Core's governance mechanisms remain necessary? Evidence and advice, not decisions. | Here: the assessment with its reproducible calls, and as evidence the contributor's brief, report, API transcript and candidate change to Open Packs. One contributor run on one task; the contributor was started by the assessing session and is not independent of it. Core was read by a sub-reader and never run. |
| [Operation Loose Ends](./operation-loose-ends-2026-12/README.md), 17 December 2026 | What was the inherited tracker integration (the `spec-kitty tracker` command group and the `spec-kitty-tracker` package) for, what does it guarantee, what would retiring it cost, and what does it teach about interoperability with external work-management systems? Evidence and advice, not decisions. | Here: inventory, history, retirement consequences with a bounded proposal, scenarios and questions, and the provenance of the preserved 0.5.2 artefact. Core was read and its tracker tests run, never changed; the package was read, never installed or run. Sub-readers were started by the researching session and are not independent of it. |
| [Operation Unencumbered Kitty](./unencumbered-kitty/README.md), 15 December 2026 | Can the historical doctrine and Charter implementation be removed from Core wholesale, with its necessary capabilities taken from the Charter service? Evidence and advice, not decisions. | Here: the findings at pinned revisions, the commission as given, and the probe files. A destructive experiment in a local clone, with the Charter service built from `main`; one further agent, started by the same session, used the service directly and its report is relayed |
| [Operation Native Kitty](./operation-native-kitty-2026-12/README.md), 16 December 2026 | Has Spec Kitty's native harness adaptation atrophied while its governance, coordination and enforcement machinery grew? Evidence and advice, not decisions. | Accepted by the Architect on 16 December 2026, with its counterexamples and limits; the hypothesis superseded by "diminished independent utility despite increasing integration breadth" ([disposition](../context/architect-disposition-2026-12-16-native-kitty.md)). Here: the findings with their limits, the dispatcher's notes on the [commission](../context/architect-direction-2026-12-16-operation-native-kitty.md), and as evidence the historical sweep of Core at ten releases and the browser verification of the site's section navigation. A static reading: nothing in Core was run or changed. |
| [Operation Bring Down the House](./operation-bring-down-the-house/README.md), 16 December 2026 | Which of Core's internal governance machinery can go, what does Core keep, and how would it consume Charter while staying useful without it? Evidence and advice, not decisions. | Here: the findings at pinned revisions, the commission as given, and the probe files. A removal experiment in local copies of Core: a Mission runs end to end with the machinery deleted, with no Charter service and with one. The governed runs use a source build of Charter, because the latest release cannot read current packs. Four test directories were run, not the suite; no agent consumed what was delivered. The first pass's D-1 was corrected by the Architect the same day; the extension page carries the revision. |
| [Operation Ghost Fleet](./operation-ghost-fleet-2026-12/README.md), 17 December 2026 | Historical record of an experiment: the unattended agent fleet (SkyKitty) that worked Core's tracker from September to November 2026, and its retirement from Core. | Here: what the repository and tracker record, the Architect's assessment kept apart as experiential evidence, what could and could not be corroborated, and two candidate observations for the experiments register. Written by the session that carried out the retirement; not an independent reading |
| [Operation Open Channel](./operation-open-channel-2026-12/README.md), 17 December 2026 | How can independently useful systems of work collaborate with external trackers and request systems without becoming responsible for each other's operation: outbound telling, intake, correspondence, disclosure and the alternatives? Evidence and candidates for a design session, not decisions. | Here: the findings with twelve scenarios, six alternatives and ten questions for the Architect, an evidence register of Events and Core at pinned revisions and of seven external systems from public documentation, and the commission as relayed in condensed form. A static reading; three sub-readers started by the research session are not independent of it; much vendor documentation was read from search extracts |
| [First Contact's write rule and pointer schema](./first-contact-write-rule.md), 17 December 2026 | What of Core PR #8257 (First Contact) is not carried by the governed integration that supersedes it? | Here: the rule for a write to Charter that gets no answer, with its negative test and the operator ruling it implements (relayed; not recorded in a Wayfinder source record), and the pointer-schema drift between #8257 and #8317. The live measurements stay in Bring Down the House. Read and run by the session that took over #8257; some items are relayed from Saving Grace's session and say so |
| [Operation Event Horizon](./operation-event-horizon/README.md), 17 December 2026 | Does the allocation of transition authority across Open Packs, Charter, Core and Events obstruct configurable Mission Type lifecycles, and does it keep producing liabilities? A hypothesis under challenge. Evidence and advice, not decisions. | Here: the findings at pinned revisions, a reproducible consumer journey on the released CLI with its transcript, two agent trials with briefs and reports verbatim, three diagrams, alternatives, proposed refinements and the decisions put to the Architect; the commission as relayed. Charter was not run and no Java was run; three source readers and two performing agents were started by the research session and are not independent of it. One status row was written by hand and is marked. Everything proposed was Candidate when written; the [disposition of 17 December](../context/architect-disposition-2026-12-17-event-horizon.md) decided the eight questions it put forward, rejecting one of its suggestions |
| [Standing orientation for cloud sessions](./standing-orientation-2026-12/README.md), 17 December 2026 | After Operation False Dawn, what does the operator's standing orientation for the `SpecKitty` cloud environment do, why does it exist, and does it give continuity of understanding or only of instructions? Evidence and proposals, not decisions. | Here: the record, with its labels, a proposed amendment to the ways of working put to the Architect, and the commission as relayed. One session, working ad hoc; False Dawn's own record was not found, so its findings are relayed |
| [The Untangled Kitty reconciliation pages](./untangled-kitty/README.md), 11 December 2026 | Historical record, not an investigation: how the design of Operation Untangled Kitty was reconciled with the Architect's decisions, and what a critical review said of it. | Here: four pages that left the architectural reference on 11 December 2026, kept as written, with an index of what replaced them |
| [The domain pages of 7 to 9 December 2026](./cartography/README.md) | Historical record: the questions, reconciliation, interaction semantics, Charter collaboration and scenarios, and correlations written for the domain architecture. | Here: ten pages that left the reference on 11 December 2026 (one a copy as at `173498b`), kept as written |
| [The founding solution architecture](./founding-solution-architecture/README.md), 29 November to 1 December 2026 | Historical record: the solution-space description of an engine that interprets lifecycles and of event-mediated execution, with the decomposition and language of 29 November. | Here: ten pages kept as written, three of them copies as at `173498b`. The only committed record of the Architect's confirmations of those dates; its normative force now depends on [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md) |
| [The activation authority records](./activation-authority-records.md), 1 December 2026 | What do the accepted records of Charter and of Core (the existing spec-kitty implementation, which today carries several responsibilities at once) say about authority over the Active Charter, and do they contradict? | Here: the passages, without a reconciliation |
| [The Wayfinder charter proposal trial](./wayfinder-charter-proposal-trial.md), 3 December 2026, with the [proposed configuration](./wayfinder-charter-proposal-trial-configuration/README.md) | What does the existing Charter offering provide for an architectural knowledge repository, what is missing, and what friction does adoption meet? Exercised with a legacy CLI the Architect describes as incompatible with the Charter-service-aligned packs; the proposed charter was not adopted. | Here: findings, the tooling report and why the agent opened governed Ops |
| [Charter composition, first reading of the interview](./charter-interview-composition-first-reading.md), 5 December 2026 | How does the Charter model represent the composition patterns the charter interview showed? The first reading, kept with its qualification: an override is not a fork, and `refines` is live in the service. | Here: the original section, and the qualifying note |
| Operation Legacy, from 30 November 2026 | Independent advice on qualifying Core's 4.0 line, under a hypothesis of confused ownership and a repair treadmill. | The reports are not in this repository. Their claims that bear on Crime Scene are read against its findings [here](./crime-scene/legacy/README.md). See also the [research programme](../plans/research-programme.md#operation-legacy) |
| Operation Excavation, 8 December 2026 | Reconstruct intent, responsibility migration and complexity genealogy. Execution and results unconfirmed; no report located. | Nothing to keep yet. See the [research programme](../plans/research-programme.md#operation-excavation) |
| Operation First Light, 6 December 2026 | Does Charter let an undertaking select, adapt, extend and consume shared guidance? A reconnaissance and two delivery mappings; the Architect retained the second as consolidated consumer evidence. | Not in this repository. See the [research programme](../plans/research-programme.md#operation-first-light) |
| Emerging Patterns & Experiments | A capture convention, with registers of candidate patterns and experiments drawn from the other bodies. | Not in this repository. See the [research programme](../plans/research-programme.md#emerging-patterns--experiments) |
| Architecture recovery investigation, November 2026 | How is the existing Spec Kitty implementation built, and what can be recovered from it? | In the Spec Kitty core repository. See [historical implementation evidence](../architecture/observed-implementation.md). |

## Dated reports, not current facts

Statements in this section about the state of a repository, a pull request, a
build or a release are reports as of their date. They were not re-verified
when the page was written unless the page says so. Two that matter for
reading the research:

- **Operation Rosetta** did not run the Charter service.
- **Operation First Light** (1 December 2026) did, once, standalone and on
  scratch-corrected content: seven of eleven capabilities demonstrated, three
  with friction, one gap. Its record is kept in the Charter repository. It is a
  reported observation on one revision, and not a statement of release
  readiness.

## Where guidance lives instead

In the design handbook, the architecture pages and the decision records. The
[index](../README.md#four-different-things) says which is which.

## How this sits with ADR-0003

Accepted [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md),
decision 2, says of historical observations and implementation evidence:
"They are kept in investigation records or the relevant component
repositories." The Architect has said how to read it: "Investigation records
may reside within Wayfinder. This is consistent with the distinction between
using knowledge and owning its maintenance. No superseding ADR is necessary
on this account"
([direction](../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
section 1).

The records in this section are investigation records. They are kept as
written and are not maintained as descriptions of any implementation.
ADR-0003 is not edited.
