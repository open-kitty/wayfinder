---
title: Proportionate review and corroboration
description: "The Architect's definition of 13 December 2026 recorded, a glossary term added, and existing wording on review independence corrected in three places."
doc_status: active
updated: 2026-12-13T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [source-record, review, assurance, independence]
related:
  - context/architect-definition-2026-12-13-proportionate-review-and-corroboration
  - context/glossary
  - operations/repository-governance
  - architecture/domain/organisational-domain
---

# 2026-12-13 — Proportionate review and corroboration

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft.

## What was added

- **One source record** under context: the Architect's definition of
  [proportionate review and corroboration](../context/architect-definition-2026-12-13-proportionate-review-and-corroboration.md),
  with the rest of the message that gave it. It is entered in the Context hub, the
  [source records](../context/founding-sources.md) and the site
  navigation.
- **One glossary term**,
  [proportionate review and corroboration](../context/glossary.md), marked
  **Decided** and quoted.

## What was corrected

The Architect asked for existing wording to be corrected in preference to
a new layer of guidance. Three places:

- [Repository governance](../operations/repository-governance.md#engineering-directive):
  the reading of the "adversarial squad" passage asked that reviewers be
  called independent only with a statement of whether they share a model,
  a brief or a commissioning session. It now asks for the review actually
  performed to be described, with limitations where they materially affect
  confidence, and says that sharing a model or a session does not by
  itself make a review not independent.
- [Assurance claims](../architecture/domain/organisational-domain.md#assurance-claims):
  the candidate statement of independence as a relationship between the
  assessor and the producer is replaced by the decided one, a
  characteristic of the assessment and its relationship to the work.
  Proportion is now stated as decided, not as a reading.
- The glossary's entry for **assurance claim** said "how independently";
  it now says what review was performed and with what limits.

## What was not changed

- **The ways of working** are ratified and are not edited. Their
  "several independent reviewers, each with a different lens" is read in
  the light of the definition, as repository governance now says.
- **Earlier changelog entries, research records and source records** that
  say reviewers "share a model and a session and are not independent of
  each other" are records of what was written then and stay as written.
  Under the definition, that sentence states a limitation and is not a
  finding that the review lacked value. New entries describe the review
  performed and its material limitations instead.
- **The delegation handbook**, including its habits for dispatchers, was
  read and holds no wording that makes independence depend on a model or
  a session. Nothing was changed there.
- No taxonomy, score, model-diversity requirement or review step was
  added.

## Limits

Written by one agent session. The record's text was first taken from the
dispatching session's relay, which was partial; the curator session then
checked it against that session's transcript and supplied the full
message, which the record now holds. The authoring session did not read
the transcript itself. The message also names Charter's `DIRECTIVE_046`,
"the landing procedure and dispatcher guidance"; of these only the
dispatcher guidance is in this repository, and it needed no change. The
pages were searched for wording on review independence by text search and by reading the passages found; a passage that uses none
of the searched words would have been missed. Not reviewed by anyone
else.

## Landing

- Rebased on `main` after pull requests #41 to #43; the two commits are one.
- At landing, a reviewer checked every passage marked Decided against the
  source record, and searched the live pages for wording on review
  independence. Folded:
  - Paraphrases inside Decided passages in the glossary, the
    organisational domain and repository governance are now exact quotes
    (they had dropped "contribute to", "anchoring and conflicts of
    interest", and turned an instruction into a description), or are
    marked *Candidate* where they are this repository's reading. The
    glossary entry also quotes "Do not treat complete independence as a
    prerequisite for useful assurance".
  - The context hub's summary keeps "merely": different models, profiles
    or sessions are not to be required "merely to satisfy a nominal
    independence criterion".
  - Two live pages the search had missed: UCap-27 in
    [capabilities and realisations](../architecture/domain/capabilities-and-realisations.md)
    now matches the glossary's "assurance claim", and
    [methodology in practice](../context/methodology-in-practice.md)
    gains a *Candidate* reading of its lesson on "independent" review.
