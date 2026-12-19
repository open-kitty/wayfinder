---
title: Capabilities and realisations
description: Ecosystem capabilities for each domain, candidate realisations, what a cited source records about them today, and the existing Charter service set beside the domain model.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, historical-record, domain-architecture, capabilities, realisation]
audience:
  - profile: architect
    guidance_text: Every capability name and every label is proposed here. Adequacy is yours to judge; the rows only say what a source records.
  - profile: kitty-maintainer
    guidance_text: Nothing here allocates a capability to your component or asks for one to be built. Say where a realisation you know of is missing.
  - profile: software-engineer
    guidance_text: A capability is something the ecosystem must be able to do. A tracker, a review or a checklist may already do it.
  - profile: innocent-bystander
    guidance_text: Read the principle first. The tables cite narrow cases, mostly from this repository, and judge nothing.
related:
  - research
  - architecture/domain
  - research/cartography/interaction-semantics
  - research/cartography/questions
  - research/cartography/generic-capabilities
  - operations/repository-governance
  - operations/ways-of-working
  - context/glossary
  - ref: context/architect-direction-2026-12-07-cartography-clarification
    note: The addendum that states the principle and the assessment categories.
  - ref: context/architect-direction-2026-12-08-charter-cartography
    note: The commission whose section 9 asks for the existing Charter correlation.
  - research/founding-solution-architecture/charter
  - architecture/domain/charter-domain
  - research/cartography/charter-scenarios
---

# Capabilities and realisations

> [!NOTE]
> **Historical record.** This page is a copy, as at revision `173498b`, of a
> page of the architectural reference that was rewritten on 11 December 2026.
> It is kept as written. It is not current architecture. The current reference
> is the [domain architecture](../../architecture/domain/README.md); what
> replaced this page: the [capability
> view](../../architecture/domain/capabilities-and-realisations.md); the
> existing Charter correlation is kept only here. Only this note, the
> frontmatter and link targets have changed, and the pages it links to have
> been rewritten since.

This page lists, for each domain, the things the ecosystem must be able to
do, some ways each could be done, and what a source records about how it is
done today. It exists so that a later ecosystem capability map can be laid
beside the [domain pages](../../architecture/domain/README.md).

*View: domain decomposition.*

> [!NOTE]
> **Candidate material.** The capability names, the candidate realisations
> and every label are **Proposed here**: the weakest standing on the
> [hub](../../architecture/domain/README.md). Nothing on this page proposes software, allocates a
> capability to a component or a logical responsibility, or judges that
> anything is adequate or inadequate. Terms are defined in the
> [glossary](../../context/glossary.md), not here.
>
> [!NOTE]
> **This page predates the Architect's responses of 7 December 2026 to
> [DA-19](./questions.md#da-19-which-perspective-first) and
> [DA-21](./questions.md#da-21-assessing-realisations).** They say not to
> begin with an exhaustive ecosystem-wide capability map and: "Do not
> populate exhaustive capability matrices without evidence." Rows without
> evidence may be cut.

## What this page does and does not do

The addendum asks seven things "For each capability and cross-domain
interaction", from purpose to retained autonomy
([architectural emphasis](../../context/architect-direction-2026-12-07-cartography-clarification.md#architectural-emphasis)).

- **For interactions,** the seven are set out on
  [interaction semantics](./interaction-semantics.md).
- **For capabilities,** this page gives two things only: purpose (the
  capability phrase and its domain) and realisations.
- **Not established for any capability:** semantic inputs and outputs,
  meaning and provenance, responsibility and decision authority, guarantees,
  failure and uncertainty semantics, and retained autonomy. This is an open
  point, carried by [DA-21](./questions.md#da-21-assessing-realisations).

## The principle

**Confirmed**, in the Architect's addendum: a capability stays independent of
how it is realised. "Do not mistake the absence of a Spec Kitty implementation
for the absence of an ecosystem capability." The hub gives the other
statements under [Domains are not components](../../architecture/domain/README.md#domains-are-not-components).

## How to read the tables

- **Capability.** A responsibility from the "Responsibilities" section of the
  domain page, shortened. Every listed responsibility has a row; ORG-3 joins
  two. Nothing is added. The identifiers (`SC-1` and so on) exist only so
  that a conversation can point at a row. The organisational rows (`ORG-1`
  to `ORG-4`) are not re-keyed. *Updated 2026-12-09:* pending re-mapping to the six responsibilities of the debrief of 9 December.
- **Candidate realisations.** Ways the capability could be provided. The list
  is not complete and prefers none.
- **Label and basis.** Each row opens with one label and then gives its
  source.

The addendum offers six
[categories](../../context/architect-direction-2026-12-07-cartography-clarification.md#realisation-assessment) and calls them "illustrative
assessment categories, not a mandatory classification scheme". This page
uses three labels:

| Label | Meaning here |
|---|---|
| **Realisation cited** | A cited page or source records at least one way the capability, or the named part of it, is provided today, in the case named. It stands in place of "Existing and adequate" and "Existing but potentially inadequate", which need a judgement of adequacy, and of "Available through external tools or human practices", since every realisation cited is of that kind, except the two that cite the existing Charter service (CH-3 and CH-4). |
| **Hypothesis** | The preparing agent supposes a realisation. No source read for this page records it. |
| **Unresolved** | No source read for this page settles the matter. It does not mean the capability is absent. |

"Not yet demonstrated" and "Genuinely missing" are not used: no source read
supports either. A row may add that the rest of the capability is Unresolved.

Three limits apply to every row:

- **Adequacy is not judged here.** Whether a realisation is adequate or
  inadequate is the Architect's judgement. Where a source reports a
  shortfall, the row says "the source reports" and draws no verdict.
- **A cited realisation is a recorded rule, setting or document.** That it is
  followed, or works, is not claimed.
- **Wayfinder's own practice is one small case.** It shows that such a
  realisation is possible in one repository with one Architect. It does not
  show that the capability is realised across the ecosystem.

## Strategic coordination

Domain page: [strategic coordination](../../architecture/domain/strategic-coordination.md).

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| SC-1 | Keep Goals and Objectives stated | Epics and features in an issue tracker; planning and design documents; a conversation that is written down | **Realisation cited**, in general terms. The handover: "Existing realisations include epics and features in issue trackers, planning documents, and arguably parts of Wayfinder." Whether any of them states Goals and Objectives in the newly confirmed senses is Unresolved. |
| SC-2 | Make alternatives and priorities visible enough to choose between | A roadmap; an ordered backlog; a comparison in a design document | **Realisation cited**, in Wayfinder, for an order of work. The [roadmap](https://github.com/open-kitty/wayfinder/blob/0f5bf19cb2dba95d075cbb58490bec5041624452/docs/plans/roadmap.md#the-order-of-work) shows one and calls it "a candidate". How alternatives that were not chosen stay visible is Unresolved. |
| SC-3 | Make the commitment to an undertaking explicit | A recorded commission; an issue moved to a committed state; a signed-off plan | **Realisation cited**, in one instance. The [handover](../../context/architect-direction-2026-12-07-operation-cartography.md) is a recorded commission: "Commissioned by: Architect". Who commits in general is open ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)). |
| SC-4 | Relate outcomes back to the Objective, and effects back to the Goal | A review meeting; a retrospective; a follow-up report; measurements read by a person | **Unresolved.** No producer of "realised effects" is identified ([X-35](../../architecture/domain/collaboration-catalogue.md)), and where rollout and follow-up belong is open ([DA-11](./questions.md#da-11-value-realisation)). |

The handover says of such mechanisms: "These are mechanisms supporting the
concern, not its defining concepts."

## Organisational domain

Domain page: [organisational domain](../../architecture/domain/organisational-domain.md).

*Updated 2026-12-09:* pending re-mapping to the six responsibilities of the debrief of 9 December.

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| ORG-1 | Answer, for a given decision, who may make it | A decision record; a responsibility table; team topology; an organisational management tool | **Realisation cited**, in Wayfinder, for two decisions. [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md) names who ratifies, and [repository governance](../../operations/repository-governance.md#authority-to-instruct-merges) records who may instruct a merge. The source reports of authorised maintainers: "None are recorded yet". |
| ORG-2 | Make the scope and limits of a delegation explicit | A written commission with guardrails; a mandate; a role description | **Realisation cited**, in Wayfinder, in one instance. The handover states the limits of its own commission as [guardrails](../../context/architect-direction-2026-12-07-operation-cartography.md#10-guardrails). The ways of working ask that "what decision authority has been explicitly delegated" be kept apart from three other things ([authority and participation](../../operations/ways-of-working.md#authority-and-participation)). For any other scope, Unresolved. |
| ORG-3 | Tell which decisions must go to a human, and give escalation somewhere to go | A stated reservation of decisions; a list of questions for the authority holder; an on-call or committee route | **Realisation cited**, in Wayfinder, for the first half. "In Wayfinder, ratification and the authorisation of merges are reserved to the designated human authorities" ([ways of working](../../operations/ways-of-working.md#authority-and-participation)). For the second half, a **Hypothesis**: the [questions for the Architect](./questions.md) act as an escalation route. Escalation in general is Unresolved. |
| ORG-4 | Keep allocated responsibility distinct from ability or permission | Recording authority separately from access rights; a review of the two side by side | **Realisation cited**, in Wayfinder. [Repository governance](../../operations/repository-governance.md#authority-to-instruct-merges) states "Authority, not permission." and lists technical permissions in a separate table. How role holders are bound to roles elsewhere is open ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)). |

## Charter domain

Domain page: [Charter domain](../../architecture/domain/charter-domain.md).

**Changed position (8 December 2026).** Until this revision, this section
said: "The existing Charter service gets no label here: its assessment is
**left to the separate Charter undertaking**, whose investigations the
handover says not to duplicate" (page of 7 December 2026). That followed the
handover of 7 December: "[A separate,] independent Charter alignment
undertaking remains separate. Do not duplicate its implementation or
capability investigations"
([handover](../../context/architect-direction-2026-12-07-operation-cartography.md#37-charter-domain)).
The commission of 8 December now asks to "Assess the existing Charter service
design and relevant demonstrated capabilities against the emerging domain
model"
([commission](../../context/architect-direction-2026-12-08-charter-cartography.md#9-work-package-g--existing-charter-correlation),
section 9). So CH-3 and CH-4 now cite the service where evidence shows it, and
the [existing Charter correlation](#existing-charter-correlation) below sets
the service beside the domain model. No new investigation was run for this;
the evidence is historical and reported from other repositories.

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| CH-1 | Say what applies to a piece of work in its context | A page of agreed practices that people read; an instruction file that points to it | **Realisation cited**, in Wayfinder. The ratified [ways of working](../../operations/ways-of-working.md) state the practices that apply to work in Wayfinder, and [AGENTS.md](https://github.com/open-kitty/wayfinder/blob/main/AGENTS.md) points to them. |
| CH-2 | Say why it applies, and where each item came from | Citations on a page; a table of sources | **Realisation cited**, in Wayfinder. The ways of working end with a table of [sources](../../operations/ways-of-working.md#sources) that names, for each section, the interview answer or governance it comes from. |
| CH-3 | Hold reusable definitions of how work may be conducted | A written procedure or template; the existing Charter service | **Realisation cited**, in the existing Charter service (evidence). The First Light reconnaissance of 6 December ran the service (`spec-kitty-charter` `main` `80f820fa` and release rc.3) and observed pack-scoped reads of "mission types with steps and skeletons, presets, glossary, assets with payloads", and directives returned as structured artefacts (transfer archive, `sources/supporting/operation-first-light-reconnaissance.md`, Appendix A, capability inventory). By means other than the service: Unresolved. *Changed on 8 December 2026; was Unresolved.* |
| CH-4 | Compose governance from several sources that need not know each other | Pages that cite each other by hand; the existing Charter service | **Realisation cited**, in the existing Charter service (evidence). The same reconnaissance observed composition and resolution "across built-in, org and project layers, including same-id replacement and `overrides` (with provenance), and locked items refused" (§ 1). Sources are not wholly independent: packs declare `depends_on`, and a conflict between packs at one level is refused unless the distribution pack names the winner ([Rosetta synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/00-synthesis.md#2-established-semantic-capabilities), by reading, `acb4b140b`). By other means: Unresolved. *Changed on 8 December 2026; was Unresolved.* |
| CH-5 | Stay useful on its own, to a person with no tooling | A page that reads complete without any tool | **Realisation cited**, in Wayfinder. Of the ways of working: "Once ratified, this page is authoritative and useful in its own right", and "Nothing here requires activating or integrating any tooling" ([Charter](../../operations/ways-of-working.md#charter)). |

### Existing Charter correlation

The existing Charter service set beside the Charter domain model of
8 December, by the commission's eight categories. It answers section 9 of the
[commission](../../context/architect-direction-2026-12-08-charter-cartography.md#9-work-package-g--existing-charter-correlation).

> [!NOTE]
> **Evidence, not intended architecture.** Every finding below is reported
> from another repository and is historical. None is current operational
> qualification, which remains the qualification function's responsibility.
> "Do not mistake the absence of a particular service mechanism for the
> absence of a capability": a gap in the service may be met elsewhere, and
> the category "Capabilities provided externally" says where.

**The evidence and its revisions:**

| Short name | What it is | Revision | Standing |
|---|---|---|---|
| Rosetta | Operation Rosetta, 30 November 2026: a reading of Charter's records and code; the service was not run ([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/00-synthesis.md)) | `spec-kitty-charter` `acb4b140b` | **Inspected** by reading; independently verified |
| Reconnaissance | First Light reconnaissance, 6 December 2026: the service run on loopback, one investigator per strand (transfer archive, `sources/supporting/operation-first-light-reconnaissance.md`) | `spec-kitty-charter` `main` `80f820fa`, release rc.3; Open Packs `88c38e6b` | **Inspected** and run (OBS), or source-supported (SRC) |
| Mapping v1 | Corrections from an independent review and a semantics check (transfer archive, `sources/supporting/operation-first-light-delivery-mapping.md`) | as above | Reviewed |
| Consumer evidence v2 | A reclassification of the existing evidence, with no new investigation (transfer archive, `sources/supporting/operation-first-light-delivery-mapping-v2.md`) | as above | The Architect agreed "to retain … v2 as consolidated consumer evidence and stop reclassification" (transfer archive, `sources/wayfinder.md` § First Light — v2 evidence disposition, 6 December). Its allocations of limitations to responsibilities are "hypotheses, not code findings". |

Domain concepts are those of the [Charter domain](../../architecture/domain/charter-domain.md):
offering, selection (at establishment and during work), activation,
contextual resolution, values, creeds and impacts, relationships, adherence
and enforcement, revision applicability, and independent utility.

| Category | Domain concept | Finding | Basis |
|---|---|---|---|
| **Existing demonstrated capabilities** | Offering | Pack registration with diagnostics and an audit log; offline validation of 19 packs with 0 violations; deliberately broken packs refused. | Reconnaissance § 1 (OBS) |
| | Selection, at establishment | Artefact-level selection, cascade over relations, presets; a deny list that persists across pack upgrades; required and locked items refused. | Reconnaissance § 1, Appendix D § 2 (OBS) |
| | Selection, local adaptation | Same-id replacement at a later layer, with provenance; the `overrides` edge, observed on rc.3 (on `main`, unresolved). | Consumer evidence v2 § 2.1 (OBS) |
| | Activation | The service-stored activation is the authoritative record (ADR-0084, accepted 2026-12-05). One write is composition, adoption and activation at once: "Charter has two stages, not four." | Reconnaissance § 0, Appendix D § 1 (OBS, DOC) |
| | Contextual resolution | Effective reads: in force, skipped with reason, required, policy, tensions with suggested resolutions, graph, revision and governance fingerprint; task context per Mission type and action, with `appliesThrough`. | Reconnaissance § 1 (OBS) |
| | Relationships | A tension is reported and never refused; a reconciler carries `when` and `reason`. | Reconnaissance Appendix D § 2 (OBS) |
| | Revision applicability | Live inheritance (ADR-0085). Change signals: fingerprint and ETag change, stale ids, `pinNotHeld`, dropped pins. A write guarded by an earlier ETag is refused (412), so a client can bind its write to the governance it inspected. | Reconnaissance § 1, Appendix D § 1 (OBS) |
| | Independent utility | Consumed without Core by four kinds of consumer: a human contributor, an AI collaborator, a conventional tool and an administrator. | Reconnaissance § 4 (OBS) |
| **Supported by code or design inspection** (not run) | Offering | Composition over a `depends_on` graph; a same-level conflict refused unless the distribution pack names the winner. | Rosetta § 2 |
| | Adherence and enforcement | A binding floor from governing presets, derived and never stored; integrity levels `open`, `extendable`, `locked`, which tighten and never loosen. Directive enforcement levels (`required`, `lenient-adherence`, `advisory`), `scope` and allowances are served but "not used in resolution". Guards are declared in packs and checked at load; the client executes them. | Rosetta § 2; reconnaissance § 1 (SRC), Appendix D § 4 |
| | Values, creeds and impacts | Concept and decision only: a creed with a value set (AMMERSE by default) and creed weights as a 100-point budget (ADR-0014); artefact `impacts` with value, strength and rationale, and tension as a relationship (ADR-0028). No schema, endpoint or content. Separately, an AMMERSE impact-analysis tactic asks for −1 to +1 per value, as "conversation prompts, not deterministic verdicts". | [R8](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/r8-creeds-values-judgement.md) F2, F9 |
| | Selection support | A model recommendation by weighted sum, advisory only, ties not broken (ADR-0080). | Rosetta § 2 |
| **Existing mechanisms that may be reusable** (**Proposed interpretation**) | Offering, Charter, Active Charter | Pack offering, activation document and effective reads. A scratch activation id with `If-Match` gives an inspectable candidate, as a workaround; nothing marks it as a candidate. | Reconnaissance Appendix D § 1 (INF and OBS) |
| | Relationships | `tension` and `reconciles_tension` exist; `suggests` and `rejects` link to tactics, procedures and anti-patterns. "A suggests edge may support discovery, interview questions or candidate selection without itself imposing an obligation" (the Architect, 6 December). Mutual support and exclusivity as such were not found. | Consumer evidence v2 § 2.1; transfer archive, `sources/wayfinder.md` § First Light — architectural scope clarification |
| | Values and impacts | ADR-0028 `impacts` (decided, unbuilt) for artefact impact; the impact-analysis tactic for signed preferences. | R8 F2, F9 |
| | Selection during work | `appliesThrough`, the `scope` relation, language filters. Per-Mission-type `contextActivations` were "left out" of the document (ADR-0020 ruling 2). | Reconnaissance Appendix D § 2 (SRC) |
| | Revision applicability | Live inheritance with pins and a fingerprint; ADR-0033 project-level pins and opt-in upgrades. | Reconnaissance § 1; Rosetta |
| **Semantic or interface deficiencies** | Selection | No selection or narrowing below a whole artefact (L1). A cascade stores suggestions as selected, so "a suggestion becomes binding"; unmet `requires` is silent; no pre-adoption state (L7). No decline reason (L4). | Consumer evidence v2 § 2.2 (OBS, SRC) |
| | Relationships | Edge reasons are dropped from the effective graph: 0 of 31 kept (L3). | Consumer evidence v2 § 2.2 |
| | Adherence and enforcement | Applicability and proportionality are not structurally expressible: `when` is prose, `scope` and allowances are unused, enforcement has three fixed levels (L6). | Consumer evidence v2 § 2.2 |
| | External guarantees | Nothing can say "met by / defined in X outside Charter" (L5), the "largest source of forced duplication". | Consumer evidence v2 § 2.2 |
| | Revision applicability | No notice when a replaced shared artefact changes upstream (L2); a pin is "a version label, not honoured" (L9); no activation history; a content-only change reports no affected activation. | Consumer evidence v2 § 2.2; reconnaissance Appendix D § 6 |
| | Activation | No dry run for an activation write. | Reconnaissance Appendix D § 2 |
| | Independent utility | The generated client builds from source but is not published; the REST service is usable directly. The release rc.3 refuses 7 of 9 organisation packs of current content. | Reconnaissance § 0, § 1 (OBS) |
| **Misplaced responsibilities** (candidates) | Adherence and enforcement | Runtime enforcement, lane guards and gates are code in Core, and its gate handlers fail open; Charter declares, the client executes. Intended (ADR-0054) and actual allocation differ. | Rosetta § 3.4 (L23), § 4.1 |
| | Selection (interview) | Shipped interview content makes the agent responsible for "structuring and normalizing the user's answers", and has each question "include a recommended answer". | Reconnaissance § 6 (verified) |
| | Offering | Bundled directives bring in obligations unrelated to what was selected: a representation problem, not a model one. | Consumer evidence v2 § 2.3 |
| | Activation | Charter's own glossary entry "Active charter" (local file as source of truth) and two user journeys contradict ADR-0084 and ADR-0085. | Reconnaissance § 5 (OBS) |
| **Capabilities provided externally** | Activation (authority) | Decision authority, adoption approval and ratification records are "Not represented" in Charter; in Wayfinder they are ADR-0001 markers and CODEOWNERS. Provisional position: "Proposed state, adoption and ratification stay in Wayfinder's records." | Reconnaissance § 5; mapping v1 § 4 |
| | Adherence and enforcement | Charter "Enforces: only its own write integrity". Enforcement of practices on work belongs to consumers: "agents, reviewers, CI, repository governance". Cross-repository compliance policing: organisation CI or a commercial package (ADR-0031). | Reconnaissance § 5, Appendix D § 5 |
| | Organisation | Who does what is outside Charter and its packs (the Architect, 1 December). Accountability records sit in Core and Events; an Events decision point is a "plausible home" for adoption records (INFERENCE). | [Charter](../founding-solution-architecture/charter.md#what-it-does-not-do); reconnaissance Appendix D § 5 |
| **Genuine capability gaps** (as the sources classify them; not adequacy verdicts) | Values, creeds and impacts | Absent at every layer; value and creed metadata coverage 0% of 729 artefacts. | Rosetta § 3.2 (L12); reconnaissance § 6 |
| | Selection | Proposed, adopted and active not distinguished, with no actor or reason on adoption ("Unresolved product/architectural decision"); no trace from an interview answer to an artefact; removal by a derived pack "ruled, not built". | Reconnaissance §§ 1, 6, 7; Appendix D § 2 |
| | Revision applicability | Pin honouring is a "justified gap" held by ADR-0085; reconstructing past governance from a fingerprint is not built. | Consumer evidence v2 (P13); reconnaissance Appendix A |
| **Unresolved** | Selection | `overrides` on `main`; whether "adoption evidence" needs a definition. | Consumer evidence v2, Uncertainties; mapping v1 § 5 |
| | Activation | Which Rosetta ambiguity on activation authority ADR-0084 settles. ADR-0084 is reported from the reconnaissance and has not been read for this page. Whether the selected Charter, the Active Charter and contextual activations need distinct carriers. | Rosetta § 3.5; reconnaissance § 0 |
| | Adherence | The word "required" has more than one meaning in the service's records. | Rosetta § 3.5; R8 F5 |
| | Revision applicability | What a Mission in flight should see when governance changes; who owns revision applicability and value declarations ("remain open", 8 December). | Rosetta; transfer archive, `sources/wayfinder.md` § Values, Creeds and relationships |
| | Relationships | Whether exclusivity and mutual support need any carrier ([scenario 12](./charter-scenarios.md#12-an-offering-with-conflicting-supporting-or-exclusive-practices)). | This page |
| | Offering | The generality of the reusable-knowledge candidates, which rest on one consumer. | Consumer evidence v2, Uncertainties |

**A changed position on values and interviews.** Keep the two dates apart:

- **6 December.** A provisional position recorded from the Architect's
  disposition: "Value or creed metadata and an interview engine are deferred"
  (mapping v1 § 4). The reconnaissance asked "whether value or creed metadata
  is worth adding at all, given that the real interview elicited practices"
  (decision 4).
- **8 December.** The Architect's direction puts signed value preferences,
  artefact impact assessments, relationships and interview-assisted
  establishment into the **design** scope, with no implementation
  commissioned (transfer archive, `sources/wayfinder.md` § Values, Creeds and
  relationships).

The 8 December direction does not answer the reconnaissance's evidence that
"the real interview elicited practices, not values" (reconnaissance § 6). That
remains open.

**Urgency.** Two assessments of the Charter repository's governance conflict.
They are treated as an evidence question under
[Charter urgency](../../plans/research-programme.md#charter-urgency-an-evidence-question),
not resolved here, and no remediation follows from this page.

## Operational coordination

Domain page: [operational coordination](../../architecture/domain/operational-coordination.md). The
handover says "The Mission Engine is principally concerned with operational
coordination." That names an intended responsibility. The existing
implementation is not assessed in Wayfinder
([historical implementation evidence](../../architecture/observed-implementation.md)).

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| OC-1 | Know the current state of each committed undertaking and what may happen next | An issue tracker; pull request state; a task board | **Hypothesis:** issue trackers, pull request state or task boards provide this. No source read for this page records it. |
| OC-2 | Decide whether a requested progression is permitted, against the applicable definition and the evidence | Branch protection; required checks; human review; hooks and builds | **Realisation cited**, in Wayfinder, for one progression: a change reaching `main`. The [branch ruleset](../../operations/repository-governance.md#branch-ruleset) requires a pull request, one approving review, resolved review threads and the `docs-validate` check. The source reports that `docs-build` was decided as a required check and is "Not applied as of 2026-12-06". |
| OC-3 | Keep decomposition and dependencies coherent at every level | A roadmap that shows what builds on what; linked issues; parent and child undertakings | **Realisation cited**, in Wayfinder, at one level. The [roadmap](https://github.com/open-kitty/wayfinder/blob/0f5bf19cb2dba95d075cbb58490bec5041624452/docs/plans/roadmap.md#the-order-of-work) shows "what builds on what". The same semantics at every level of recursion: Unresolved. |
| OC-4 | Ask for work to be done and take its outcome as evidence, never as authority | A commission; a review request; a rule on what an outcome may confer | **Realisation cited**, in Wayfinder, for the second half and for architectural authority only. "Nothing else confers it: no merge, review, label, CI result, agent statement, record or signature" ([ways of working](../../operations/ways-of-working.md#authority-and-participation)). Otherwise Unresolved. |
| OC-5 | Notice when a decision is needed that it may not make, and refer it | A rule that work stops and asks; a question list; a review request | **Hypothesis:** the [questions for the Architect](./questions.md) are one instance of referral. No source read records a practice of noticing and referring. |
| OC-6 | Keep termination and fulfilment apart | A closing note that says whether the Objective was met | **Unresolved.** Who assesses fulfilment is open ([DA-10](./questions.md#da-10-who-assesses-fulfilment)). |

## Collaborative execution

Domain page: [collaborative execution](../../architecture/domain/collaborative-execution.md).

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| CE-1 | Do the work asked for, within capability and authorisation | People; teams; agents in a harness; machines; manual collaboration | **Realisation cited**, in Wayfinder. "Agents may research, write, review, analyse and do other entrusted work, within the scope of their assignment and the applicable governance" ([ways of working](../../operations/ways-of-working.md#authority-and-participation)). How staying within authorisation is ensured is Unresolved. |
| CE-2 | Say what happened, attributably | Commit trailers; a signed report; a pull request description; a spoken report that is minuted | **Realisation cited**, in Wayfinder, for attribution. Contributors are to "Identify the contributing agent" ([attribution](../../operations/ways-of-working.md#attributing-agent-contributions)), and the ruleset sets "Extra approval for unattributed changes" ([repository governance](../../operations/repository-governance.md#branch-ruleset)). Correlating an outcome with the request it answers is Unresolved. |
| CE-3 | Refuse explicitly what cannot or may not be done | A participant who says no and why; an explicit error from a tool | **Unresolved.** No source read for this page records how refusal is realised today. |

## Operational awareness

Domain page: [operational awareness](../../architecture/domain/operational-awareness.md).

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| OA-1 | Make the state of work intelligible to those who need it | A board; a dashboard; a weekly summary | **Hypothesis:** trackers and pull request lists serve this for work in progress. No source read for this page records it. |
| OA-2 | Bring what matters to the people it matters to | A review request; a mention; a note to a named person | **Realisation cited**, in Wayfinder, for one case. CODEOWNERS "requests the Architect's review on each pull request but blocks nothing" ([repository governance](../../operations/repository-governance.md#codeowners)). Doing so "without burying it" is Unresolved. |
| OA-3 | Make a choice intelligible before consent is asked | A question put with its alternatives and consequences; a briefing | **Unresolved.** The failure to avoid is described as the [Airlock Problem](../../architecture/assurance.md#the-airlock-problem). No source read records a realisation shown to avoid it. |
| OA-4 | Never become a competing source of truth | A view that is rebuilt from the record and holds nothing of its own | **Realisation cited**, in Wayfinder, for one case. "The site is a rendering, not a dependency" ([publication](../../operations/repository-governance.md#publication)). Otherwise Unresolved. |

## Work context

Domain page: [work context](../../architecture/domain/work-context.md).

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| WC-1 | Make what the work needs findable and usable | An index page; a glossary; a published site; a shared folder; a worktree | **Realisation cited**, in Wayfinder, for documents. The docs tree is rendered as a site, and "the Markdown reads the same on GitHub" ([publication](../../operations/repository-governance.md#publication)). For other kinds of resource, Unresolved. |
| WC-2 | Keep what the work produces, so that later work and judgement can rely on it | Version control; pull requests; source records; a filing system | **Realisation cited**, in Wayfinder. "Changes reach `main` through pull requests" ([ways of working](../../operations/ways-of-working.md#proposing-changes-and-merging)), and knowledge provenance is kept in "citations, source records, research evidence with its limits" ([traces](../../operations/ways-of-working.md#tools-coordination-and-traceability)). Where the event record and artefacts are stored in general is open ([D-09](../../plans/open-decisions.md#the-default-placement-of-coordination-records)). |
| WC-3 | Say whether a needed thing is available | A link check; a stated limit in a report; a person who answers | **Realisation cited**, in Wayfinder, for one narrow case: the `docs-validate` check that "Internal links resolve" ([continuous validation](../../operations/repository-governance.md#continuous-validation)). Otherwise Unresolved. |

## Generic capabilities

No rows. The Architect ruled that mapping these "is unnecessary at this
stage. Do not elaborate it merely for completeness" (ruling C-15); the
[generic capabilities](./generic-capabilities.md) page keeps what is retained.

## What the rows show

- **Counts.** Of the 29 rows, 22 are labelled Realisation cited, 3 Hypothesis
  and 4 Unresolved. Until 8 December 2026 the counts were 20, 3 and 6: CH-3
  and CH-4 moved from Unresolved to Realisation cited on the evidence of the
  existing Charter service.
- **For 22 rows, at least one realisation is cited that uses no new
  software.** For 20 of them it is a document, a recorded rule or a
  repository setting. Nineteen of those come from Wayfinder's own records,
  each for a narrow case; SC-1 rests on the handover's general statement. The
  other two, CH-3 and CH-4, cite the existing Charter service, as evidence
  reported from another repository. This shows that such a realisation is
  possible. It does not show that the capability is realised across the
  ecosystem.
- **Four rows are Unresolved:** SC-4, OC-6, CE-3 and OA-3. Many other rows end
  with an Unresolved remainder: what holds beyond Wayfinder, at more than one
  level of recursion, or beyond the one case cited. CH-3 and CH-4 keep one:
  realisation by means other than the service.
- **One guard is cited, for one progression.** The branch ruleset in OC-2 is
  of the kinds the addendum lists: "Guards may be realised through hooks,
  builds, checks, branch protection, log analysis engines or human review."
  The [behavioural influence](./behavioural-influence.md) page holds that
  lens.

The rows judge nothing. Whether any realisation is adequate, and whether any
simpler alternative is inadequate, is the Architect's judgement.

## Open questions

Grain, capabilities that cross domains, how adequacy is judged, the scope of
an assessment, the weight of Wayfinder's own practice and the six aspects not
established above are carried by
[DA-21](./questions.md#da-21-assessing-realisations). Two further points:

- **What "demonstrated" means.** "Not yet demonstrated" needs a notion of
  demonstration: by whom, and in which scenario.
- **Findings from other undertakings.** How do findings about existing
  implementations enter this page, and who supplies them? Partly answered on
  8 December 2026: the Architect's commission brought the First Light
  evidence in through a transfer archive, and the
  [existing Charter correlation](#existing-charter-correlation) records it.
  How later findings arrive, and how their currency is kept, stays open.
- **The correlation's grain.** The correlation is by domain concept, not by
  capability row. Whether it should become rows of this page is open.

## Traceability

- Addendum of 2026-12-07:
  [architectural emphasis](../../context/architect-direction-2026-12-07-cartography-clarification.md#architectural-emphasis),
  [realisation assessment](../../context/architect-direction-2026-12-07-cartography-clarification.md#realisation-assessment)
  and [review emphasis](../../context/architect-direction-2026-12-07-cartography-clarification.md#review-emphasis).
- [Commission and design handover](../../context/architect-direction-2026-12-07-operation-cartography.md),
  sections 3.4 to 3.7 and 10.
- The "Responsibilities" section of each [domain page](../../architecture/domain/README.md#the-domains),
  from which every capability is taken.
- [Ways of working](../../operations/ways-of-working.md#evidence-and-intent),
  for the evidence discipline this page follows, and
  [repository governance](../../operations/repository-governance.md), for
  Wayfinder's recorded practice.
- [Research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md):
  evidence with stated limits, not guidance. Apart from the
  [existing Charter correlation](#existing-charter-correlation), this page
  repeats none of it.
- [Commission of 2026-12-08](../../context/architect-direction-2026-12-08-charter-cartography.md),
  section 9, for the existing Charter correlation. Evidence from
  `spec-kitty-charter` (`main` `80f820fa`, release rc.3; and `acb4b140b`),
  reported through the transfer archive's First Light records
  (`sources/supporting/operation-first-light-reconnaissance.md`,
  `operation-first-light-delivery-mapping.md`,
  `operation-first-light-delivery-mapping-v2.md`) and through
  [Operation Rosetta](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/00-synthesis.md).
- Related lenses: [behavioural influence](./behavioural-influence.md),
  [interaction semantics](./interaction-semantics.md) and
  [perspectives](./perspectives.md).
