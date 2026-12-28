---
title: Operation Charter Cartography
description: The architectural approach, evolutionary assessment, research programme, terminology and the Charter domain, formalised from the commission and archive of 8 December.
doc_status: active
updated: 2026-12-08T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [charter, domain-architecture, research, terminology, evolutionary-assessment]
related:
  - context/architect-direction-2026-12-08-charter-cartography
  - architecture/domain/charter-domain
  - plans/research-programme
  - context/glossary
---

# 2026-12-08 — Operation Charter Cartography

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every new or revised page is a draft. No page's status changes,
> no published address changes and no file moves.

The Architect's
[commission of 8 December 2026](../context/architect-direction-2026-12-08-charter-cartography.md)
asked for the current architectural understanding, design approach, working
terminology, research hypotheses and Charter domain design to be formalised
in Wayfinder. It came with a knowledge-transfer archive. On the Architect's
instruction, the archive is not reproduced: only pertinent extracted
information enters derived pages, and the archive is cited by path and
section.

## Added

- **Source record: the
  [commission](../context/architect-direction-2026-12-08-charter-cartography.md)**,
  with designations replaced by neutral phrases.
- **[Architectural approach and evolutionary assessment](../handbook/evolutionary-assessment.md)**
  in the design handbook: seven layers from problem domain to deployed
  service; why a capability need not mean new software; seven evolutionary
  alternatives; the biases to assess symmetrically; and how the position
  changed from 28 November to 8 December, with both earlier sequences kept.
- **[Research programme and hypotheses](../plans/research-programme.md)** in
  plans: the seven bodies of research, the mechanisms they investigate, the
  candidate causal models with their qualifications, the evidence
  discipline, the coordinating agent's witness account, the intervention
  horizons U0 to U4, and the Charter urgency assessments as an evidence
  question.
- **[Charter's collaboration contracts](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/charter-collaboration.md)**:
  what Charter and its six neighbours contribute and rely on, candidate
  exchanges, six material interactions and six diagrams.
- **[Charter scenarios and counterexamples](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/charter-scenarios.md)**:
  the twelve scenarios the commission names, with illustrative non-software
  examples marked as such, and counterexamples where strictness is
  legitimate.
- **Questions DA-22 to DA-33** on the
  [questions page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md#raised-by-the-commission-of-8-december-2026),
  and a reading of how the 8 December direction bears on eight earlier ones.
- **Exchanges X-36 to X-50** in the
  [collaboration catalogue](../architecture/domain/collaboration-catalogue.md).

## Changed

- **[Charter domain](../architecture/domain/charter-domain.md)**: purpose;
  offering, selection and activation; values and creeds; practice
  expressiveness; proportionate enforcement; external controls; evolution and
  applicability.
- **[Glossary](../context/glossary.md)**: a fourth sense of "Charter";
  sections on values and creeds, enforcement and adherence, evolutionary
  assessment and research vocabulary; a table of where definitions disagree.
- **[Complementary perspectives](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/perspectives.md)**:
  six perspectives instead of four, with the earlier position kept.
- **[Capabilities and realisations](../architecture/domain/capabilities-and-realisations.md)**:
  an existing Charter correlation, replacing the earlier deferral, which is
  quoted; CH-3 and CH-4 now cite the service.
- **[Charter](https://github.com/open-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/charter.md)**: dated notes where the evidence
  of 6 December made statements inaccurate.
- Hubs, source-record indexes and the sidebar list the new pages.

## How it was made, and what review found

- **Provenance.** Three agents extracted the archive into memos, each with
  sources and standing for every item. Five agents wrote the pages from those
  memos. The lead session wrote the source record, indexes, questions and
  this entry. Archive material is cited by archive path and section.
- **Review.** One agent reviewed the result against the commission and the
  archive, without the lead's conclusions. It checked about 35 claims against
  the archive and found them sound, including the Independent Lives counts and
  their qualifications, the investigation figures, U0 to U4, the witness
  account's evidence levels and the First Light revisions. It found no
  blocker, eight points to fix and ten smaller ones. All were applied, among
  them:
  - continuity of authorisation is now stated once, as a recorded operational
    position that is not ratified;
  - scenario 3 now follows the consumer evidence: the offering's signing
    directive is scoped in prose to unattended automation, so the conflict is
    one of contextual applicability;
  - the Charter conceptual diagram no longer draws 8 December direction as
    established design;
  - the Architect's candidate proxy-enforcement loop is added to the causal
    models;
  - statements made by the commission itself are tagged as direction, not as
    endorsed candidates.
- **How independent the review was.** The reviewer was an agent commissioned
  by the same session, with the same model and the same archive. It did not
  see the lead's conclusions or the memos. It is a separate reading, not an
  independent one in any stronger sense. It did not check what the Architect
  said during the session, or the rendered site.

## Landing

- Rebased on `main` after the engineering directive *Purpose before proxy*
  landed; references to it now point at its
  [source record](../context/architect-direction-2026-12-08-purpose-before-proxy.md).
- The confirmed definition of Active Charter is restored word for word; the
  service's one-per-project record is kept beside it as an open point (DA-22).
- Marks corrected where a statement read as settled: live adoption (DA-23),
  the enforcement part of Charter's responsibility (DA-24), the qualification
  position on continuity of authorisation (DA-28), and two Charter ADR dates
  known only from the transfer archive.
- ADR-0004 is now named Accepted in the handbook.
- The Architect confirmed publishing the witness account and the Crime Scene
  summaries ([pull request #23](https://github.com/open-kitty/wayfinder/pull/23#issuecomment-7542888919)).
- A review in three lenses (governance and sources, architectural coherence,
  site and publish safety) found no boundary breach; the site builds and its
  link and navigation checks pass. The Mermaid diagrams were not parsed by a
  tool in this review.

