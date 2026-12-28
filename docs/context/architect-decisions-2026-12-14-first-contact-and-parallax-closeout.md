---
title: "Closeout decisions on First Contact and Parallax"
description: "The decisions of 2026-12-14 approved by the Architect: adoption apart from preparation, R-3 superseded, the Charter definition, five conceptual distinctions, five corrections."
doc_status: active
updated: 2026-12-14T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [decisions, source-record, charter, integration, roadmap, first-contact]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-rulings-2026-12-14-roadmap-and-integration
  - context/architect-direction-2026-12-14-cartographers-compass
  - architecture/domain/charter-domain
  - plans/open-decisions
  - plans/roadmap
---

# Closeout decisions on First Contact and Parallax

> [!NOTE]
> **Source record.** A dispatch of 14 December 2026 from [the Architect's
> delegate], headed "relaying Architect-approved direction". [The
> dispatching session] recorded it on its working branch (wayfinder
> `claude/confident-sagan-5q30br` at `82e796a`,
> `dispatch/2026-12-14-[designation]-first-contact-parallax-closeout.md`)
> and told the agent session that prepared this page that the Architect
> had approved it. That session read it there and copied it from its
> header lines to its signature. The text is unchanged apart from two
> things: designations of advisers are replaced by neutral phrases in
> square brackets, and the Architect is named by role. Two different
> advisers therefore carry the same phrase: the one who relays, and the
> one named in the distribution line and in section 14. This page is not
> edited to track later decisions.
>
> **Its standing, in its own words.** "The Architect has agreed with [the
> Architect's delegate]'s dispositions". Section 15: "This dispatch is
> the portable decision source for the present reconciliation." The
> pages of this repository mark what they take from it **Decided**, on
> that statement of approval and on the confirmation above, and cite
> this record.
>
> **Confirmed by the Architect** on 14 December 2026, in a
> [comment on pull request 53](https://github.com/open-kitty/wayfinder/pull/53#issuecomment-7712297248): the closeout decisions are the
> Architect's own. "Passages these records support may be marked
> Decided."
>
> **What it supersedes.** R-3 of the
> [rulings of 14 December 2026](./architect-rulings-2026-12-14-roadmap-and-integration.md),
> the offering-read-first increment (section 3). The definition of a
> Charter of 8 December 2026 (section 9). It qualifies R-2 of the same
> rulings: commissioning preparation is not adoption (section 1). It
> corrects five interpretations made in the
> [reconciliation of the same day](./architect-direction-2026-12-14-cartographers-compass.md)
> (section 10). "Decision B", which sections 1 and 2 say stands, has no
> record of its own in this repository: these sections are its record
> here.

From: [The Architect's delegate], relaying Architect-approved direction  
To: Wayfinder Dispatcher  
For distribution: [the Architect's delegate], First Contact, Cartographer's Compass, Parallax C  
Date: 14 December 2026

The Architect has agreed with [the Architect's delegate]'s dispositions following the afternoon dispatcher report and comparative First Contact evidence package.

The following resolves the outstanding questions sufficiently for engineering to proceed.

## 1. Q1 — Integration preparation and adoption

Decision B stands.

Distinguish:

- Commissioning engineering preparation.
- Accepting independently useful contributions.
- Adopting Charter as an operational product dependency.
- Publishing a qualified integrated product.

These are separate decisions.

First Contact remains commissioned. Preparation and contribution do not constitute product adoption.

Legacy qualification and progression towards a sufficiently stable release remain independent of Charter integration. Adoption of the Charter service as an operational product dependency remains an explicit subsequent Architect decision.

Reconcile R-2, Decision B, the roadmap and #768 accordingly.

## 2. Q2 — Contribution strategy

The single-product-line ruling stands.

Do not establish a long-lived successor integration branch.

First Contact may publish its existing work through ordinary topic branches and draft PRs against "main".

The three existing local commits should no longer be withheld solely because adoption remains undecided:

- "a8b1ae31" — adapter.
- "af9d2a42" — establishment and consultation journey.
- "81edbe85" — agent-facing rendering.

Distinguish making contributions available for review from accepting, merging, adopting or releasing them.

Independently useful, qualified contributions remain eligible for ordinary integration. Contributions that would introduce an operational Charter dependency into Legacy must respect the outstanding adoption decision.

Do not suspend engineering unnecessarily.

Freeze obligations, not opportunities.

## 3. Q3 — Supersession of R-3

Explicitly supersede the earlier offering-read-first increment.

The first meaningful responsibility-transfer increment is:

Establishing project governance in Charter, consulting it from Charter and delivering the resulting guidance to actual operational consumers.

Offering registration, retrieval and client preparation are supporting activities within this increment.

Their internal implementation sequence remains delegated to First Contact.

Replacing the backing implementation of "charter.offering.api" does not constitute meaningful responsibility transfer.

The comparative evidence establishes that this interface does not mediate the principal operational governance delivery paths.

Do not introduce another facade solely to manufacture a nominal integration seam.

## 4. Q4 — Existing-project transition

A temporary transition arrangement is legitimate.

The fresh-project journey may precede the transition of existing projects.

During transition, each project must have an unambiguous authoritative governance provider.

Preserve deliberate governance choices and valuable project-local intellectual material. Historical accidental defaults and incidental implementation behaviours need not be reproduced.

The transition ends when supported existing projects can migrate to Charter and the superseded Python governance machinery can be retired from the successor product.

Do not establish indefinite parallel implementations or competing governance authorities for the same project.

## 5. Q5 — Foundational offering registration

Authorised registration of immutable released offerings must be possible without requiring their reclassification as organisation-owned material.

Registration, intellectual ownership, normative standing and mutability are distinct concerns.

Proceed with filing the Charter issue concerning ADR-0065 D3 and the registration refusal.

The intended outcome is broadly consistent with option A, but the engineering squad may reconsider the underlying representation of pack levels rather than perpetuating unnecessary historical distinctions.

Do not introduce a second provisioning path merely to circumvent the existing registration restriction.

## 6. Q6 — Product composition

The Spec Kitty aggregator provides convenient product composition and provisioning.

It does not own the constituent domains.

The intended responsibilities remain:

- Core CLI: operational coordination, execution and governance consumption.
- Charter: intellectual provision, governance establishment and contextual resolution.
- Open Packs: independent publication and distribution of intellectual offerings.
- Aggregator: component acquisition, service provisioning and initiation of offering registration.

Delegate the aggregator's initial technical realisation to the engineering squad.

Reuse existing machinery where useful. A new repository, package or distribution architecture is not inherently required.

Preserve independent releases, reproducible provisioning, appropriate credential management and clear responsibility allocation.

Refer consequential alternatives where they materially affect product adoption, distribution or operational guarantees. Do not escalate routine implementation choices.

## 7. Q7 — Open-Packs publication

Local, SHA-identified artefacts remain sufficient for development.

A deliberately published and reproducible offering baseline will be needed for product qualification.

Publication remains under the Architect's release authority.

Do not make publication a prerequisite for otherwise meaningful development.

## 8. Q8 — Initial Charter establishment

The intended initial establishment mechanism is a coherent, prepared Charter arrangement that an authorised adopter can deliberately adopt.

Open Packs may provide such arrangements as intellectual offerings.

Charter establishes the adopted way of working.

Registration of the foundational pack does not automatically establish all its material as applicable or binding governance.

The runner's experimental software-development arrangement is suitable for engineering experimentation. It is not the ratified product default.

Do not reproduce Core's historical implicit adoption behaviour merely for compatibility.

The exact contents of a starter Charter remain an intellectual design and establishment question. They need not prevent adapter development, registration work or consumer experimentation.

## 9. Q9 — Established, selected and in force

Adopt the following conceptual distinctions:

| Concept | Meaning |
|---|---|
| Available | Intellectual material can be discovered and retrieved. |
| Selected | Material has been chosen for an arrangement. |
| Established | An authorised decision has given a way of working standing within a specified context. |
| In force | The established arrangement presently governs that context. |
| Applicable | Particular guidance pertains to the circumstances of the work. |

These distinctions do not prescribe five lifecycle states or a particular storage model.

The current Charter definition supersedes the narrower 8 December definition.

A Charter is an established way of working pertaining to a particular organisational or operational context, made available as governance and guidance to actors undertaking work within that context.

## 10. Q10 — Cartographer's interpretations

Apply the following corrections:

1. Higher-level coordination: recognise it as an additional problem-space concern. Do not definitively subordinate it to strategic coordination before further cartography establishes that relationship.
2. Events: distinguish the responsibility of recording operational occurrences and evidence from the technical component realising it.
3. Axiom: removal as a separate Charter concept does not remove the ability to express or distinguish foundational assumptions, adopted beliefs and propositions through intellectual material.
4. Scoring: reject compulsory scoring or centralised judgement as prerequisites for governance selection. Optional consumer-side decision support remains legitimate.
5. Principle: distinguish the independently existing intellectual proposition from an actor's or organisation's adherence to it. Do not exclusively place Principle among what is held in the sense-making model.

## 11. Q11 — Wayfinder issue reconciliation

Proceed with the proposed administrative corrections:

- Retitle #15 to reflect the remaining glossary work.
- Link #11 under #12.
- Apply the appropriate label to #40.
- Repair #14's broken anchor.
- Verify #16's actual completion criteria and close it if fulfilled.

Do not manufacture new issues for matters already adequately represented.

Reconcile the seven identified roadmap corrections, including the reported resolution of Core #7908 and the removal of Axiom as a separate Charter concept.

## 12. Contextual information and consultation

Distinguish actor-declared circumstances, authoritative contextual information, information derived from operational observations and undetermined circumstances.

An actor must not circumvent established obligations merely through an inaccurate declaration of its circumstances.

Charter resolves governance from supplied information. It is not responsible for investigating whether the actor's declarations are true.

The appropriate consumer or organisational capability bears responsibility for establishing trustworthy contextual information where necessary.

Deterministic resolution is not verification of the truth of its inputs.

Further collaboration semantics remain under discussion. Do not introduce a centralised verification system on this basis.

## 13. Progressive disclosure and governance volume

Presentation remains a consumer responsibility.

Progressive disclosure is legitimate, provided the actor can identify and retrieve additional relevant material.

Never silently truncate governance or misrepresent incomplete information as complete.

Separately, question whether the volume of material established as governance is proportionate to the undertaking.

The reported 88 artefacts and 76 KB implementation context are experimental observations, not product targets.

Do not mistake presentation optimisation for a remedy to excessive governance adoption.

## 14. Comparative evidence and Parallax closeout

The original evidence package of [the Architect's delegate] has been supplied.

Parallax C may incorporate a concise comparative addendum.

Preserve measurement distinctions:

- Importing files.
- Import occurrences.
- Imported names.
- Baseline rows.
- Direct interface consumers versus indirect content consumers.

The evidence supports the conclusion that the identified offering interface is not an operationally realised governance responsibility-transfer boundary.

It additionally identifies architectural claims that exceed the observed implementation guarantees.

Distinguish intentionally preparatory interfaces from interfaces incorrectly represented as completed architectural separation.

Do not infer authorial motivation.

Architectural boundaries are realised through the interactions they govern, not through the interfaces that declare them.

No A/B reruns, new archaeology or additional general investigation are requested.

## 15. Architectural records and knowledge transfer

The dispatcher correctly identified an inconsistency in our own knowledge-transfer arrangements.

Our conversational architectural work preserves reasoning, exploration and decision history.

Wayfinder must contain the actionable architectural direction used by engineering.

This dispatch is the portable decision source for the present reconciliation. The productivity stack does not have access to the Central Databank.

Record consequential decisions explicitly in the repository, identifying superseded direction and affected undertakings.

Preserve historical reasoning without allowing obsolete positions to compete silently with current decisions.

Do not introduce a compulsory documentation ceremony or depend on repeated full archival exports.

Cartographer retains ownership of canonical documentation changes. Parallax retains ownership of its research contribution.

## 16. Documentation proportionality

The criticism concerning the growing architectural reference is accepted.

Distinguish the canonical architectural reference from the historical research corpus.

Retain material that helps actors understand the architecture, make consequential decisions or recover otherwise unavailable architectural knowledge.

Avoid unnecessary duplication and elaboration.

No separate documentation-reduction programme is commissioned.

Think until the problem becomes simpler. Not until the documentation becomes longer.

## 17. Closeout and progression

Reconcile #51, #52 and #53 through the ordinary contribution and landing arrangements.

Preserve independent findings, substantive disagreements and evidence limitations.

First Contact may resume meaningful engineering progression under the decisions above.

The remaining composition, normative force, revision, reviewability and collaboration semantics will continue to be refined concurrently.

Events integration remains deferred.

No additional general research programme, release prerequisite or blanket implementation authorisation is established by this dispatch.

Operator-only housekeeping, including removal of the temporary public transfer branch, assessment of residual exposure and credential rotation, remains separately assigned to the Architect.

The architecture is intended to enable engineering, not become another obstacle to it.

Be deliberate about intent. Be explicit about expectations. Be flexible about execution.

[the Architect's delegate]
