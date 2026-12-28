---
title: "Operation Common Ground: commission, as relayed, and the Operator's choices"
description: "The Operator's commission of 2026-12-21 for the Common Ground research catalogue, as relayed, and the Operator's choices in the authoring session."
doc_status: active
updated: 2026-12-21T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, commission, research, common-ground, catalogue]
authors:
  - The Operator, as relayed
related:
  - context/founding-sources
  - plans/research-programme
---

# Operation Common Ground: commission, as relayed, and the Operator's choices

> [!NOTE]
> **Source record.** Two parts.
>
> 1. **The commission, relayed verbatim.** The Operator's commission of
>    21 December 2026, given in the Cloud Kitty Root Dispatcher's session.
>    The Dispatcher relayed it to the session that prepared the catalogue,
>    marked as the Operator's commission, verbatim. **The recording session
>    did not receive it from the Operator directly.** The text is copied
>    unchanged.
> 2. **The Operator's choices, given first-hand.** The decisions the
>    Operator took in the authoring session itself, in answer to questions
>    that session put, recorded as answered.
>
> **Standing.** The commission is the Operator's, for a piece of research
> consolidation. It decides no architectural question and approves
> nothing. The commission itself says the catalogue "introduces no new
> enforcement machinery or implementation commitments". What it produced
> is the
> [Common Ground research catalogue](https://github.com/open-kitty/wayfinder/blob/main/docs/research/common-ground/README.md),
> research evidence kept in the repository and not published on the site.
>
> **Terms in it.** "The Central Databank" is the Operator's private store
> of research records. "The Archivist export" is the archive prepared from
> it by an adviser acting as archivist and supplied to the authoring
> session by the Operator; it is described, with its checksum, in the
> catalogue's
> [sources](https://github.com/open-kitty/wayfinder/blob/main/docs/research/common-ground/sources.md).
> It is not committed.

## The commission

```text
Operation Common Ground — Research reconciliation and publication
Objective: Consolidate the architectural and agentic engineering research recovered from the Central Databank into Wayfinder, preserving its evidence, intellectual substance and research standing.
Preparation
Consult Wayfinder's current architectural direction, contribution practices, research programme, glossary, handbook and existing investigation records.
Use the supplied Archivist export as additional source material.
Commission a lightweight research squad to assess existing coverage, overlaps, terminology differences, evidence quality and the appropriate publication structure before proceeding with authoring.
Intended outcome
Establish a coherent, discoverable research catalogue containing:

* Architectural patterns and anti-patterns.
* Behavioural observations and failure mechanisms.
* Candidate explanations and causal models.
* Remediation approaches and their trade-offs.
* Experimental findings and outstanding hypotheses.

Aggregate, reconcile and cross-link the supplied material with Wayfinder's existing investigations.
Where a finding is already documented, prefer enriching or referencing the existing material over duplicating it.
Preserve useful distinctions, competing interpretations, counterexamples and source qualifications.
Publication boundary
The research catalogue should occupy a distinct section of the Wayfinder repository and, where appropriate, its published website.
Investigate the existing information architecture before selecting its exact placement.
The catalogue is research material. Its presence does not establish architectural acceptance, governance, applicability or an obligation to implement proposed remediations.
Keep the following concerns distinct:

1. Architectural research and observed failure mechanisms.
2. Accepted architectural direction.
3. Recommended architectural practices.
4. Contextually applicable operational guidance.
5. Established governance.

Make this distinction apparent through organisation, navigation and language.
The research corpus should remain directly discoverable for relevant architectural and investigative work without becoming automatically loaded operational context for every performer.
Positive guidance
Where research has implications for agent behaviour, identify the corresponding constructive practice.
For example, research concerning structural ossification may inform guidance about preserving behavioural guarantees and exercising judgement when evaluating tests.
The research itself remains available as supporting material rather than being incorporated wholesale into agent instructions.
Any proposed amendments to existing operational guidance should be identified separately and routed to the appropriate owners.
Evidence and judgement
Distinguish observations, verified findings, interpretations, hypotheses, recommendations and accepted decisions.
Retain references to source investigations, code evidence, documented decisions and relevant external research.
Catalogue entries should be sufficiently developed to be useful to architects and researchers, without manufacturing certainty where the evidence is incomplete.
Review and completion
Commission an architectural and research review of the consolidated material, followed by an editorial pass using the applicable writer profile.
Resolve duplication, misleading classifications, unsupported generalisations and inconsistencies with established architectural direction.
Return a draft Wayfinder PR, together with a concise account of coverage, remaining gaps, significant interpretative choices and decisions reserved to the Architect.
This undertaking is knowledge consolidation and publication. It introduces no new enforcement machinery or implementation commitments.
```

## The Operator's choices in the authoring session

Given first-hand on 21 December 2026, each in answer to a question with
stated options. The wording is the option the Operator chose.

| Question put | Choice |
|---|---|
| Where should the catalogue go, given that the research section is not published on the site and the research programme already lists the register? | "Restructure research-programme": move the Emerging Patterns register out of the research programme into the new research body and leave a summary |
| How should sensitive and editorial material be treated (an employer's programme, personal material, real names, private links, profanity, persona labels)? | "Exclude and anonymise": no editorial or personal material; names, the employer and private links dropped; profanity paraphrased; persona labels replaced by neutral role phrases |
| How should sources that are not public in Wayfinder be cited? | "Commit selected excerpts": short, checked excerpts of the key unpublished sources, kept as evidence |
| When should the publication review the archive asks for take place? | "On the draft PR": the authoring session pushes and opens a draft pull request once its own reviews pass, and the Operator reviews it there |
| Should the commission be kept as a source record? | "Yes, record it": this page |

The archive itself was supplied by the Operator in the same session.

## What the record does not say

Recorded by the authoring session, not by the Operator:

- The commission names a "published website, where appropriate". The
  research section is excluded from the site by the
  [direction of 1 December 2026](./architect-direction-2026-12-01-research-placement.md).
  The catalogue stays in the repository. Whether any of it is published is
  a question for the Architect, listed on the catalogue's hub.
- The commission is the Operator's. Where it bears on Wayfinder's own
  practice (the research programme's shape), the catalogue lists the
  question for the Architect rather than treating the commission as a
  ruling on it.
