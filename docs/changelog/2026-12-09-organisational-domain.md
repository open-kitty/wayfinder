---
title: Organisational and accountability domain
description: The organisational domain revised to the Architect's debrief of 9 December and classified as supporting; pages reconciled with the Crime Scene dossier.
doc_status: active
updated: 2026-12-09T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [organisational-domain, classification, authority, research]
related:
  - context/architect-direction-2026-12-09-organisational-domain
  - architecture/domain/organisational-domain
  - plans/research-programme
---

# 2026-12-09 — Organisational and accountability domain

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft. No address changes.

The Architect's
[debrief of 9 December 2026](../context/architect-direction-2026-12-09-organisational-domain.md)
gives the purpose, strategic classification, responsibilities, vocabulary,
boundaries, collaboration guarantees and realisation considerations of the
organisational domain. It came with the instruction to update the
documentation accordingly, and the statement "We will use the findings and our
earlier understanding/design to refine and classify the envisioned domains."
It landed in the same pull request as the Operation Crime Scene dossier.

## Added

- **Source record: the
  [debrief](../context/architect-direction-2026-12-09-organisational-domain.md)**,
  listed in the [Context hub](../context/README.md), in
  [source records](../context/founding-sources.md) and in the sidebar.
- **Glossary: "Supporting domain"**, with the meaning proposed from the
  debrief's reason for the classification.
- **Glossary: "Operator"**, as the Architect clarified it on 9 December: the
  actor driving the current session or group of sessions, not a separate
  accountability role.

## Changed

- **[Organisational and accountability domain](../architecture/domain/organisational-domain.md)**,
  renamed from "Organisational domain" at the same address. It follows the
  debrief: purpose; classification as a **supporting domain**, the first
  classification of a domain of 7 December; the six responsibilities; the
  boundaries, which settle assignment and exclude technical access
  permissions; the five collaboration guarantees, with uncertainty about
  authority kept apart from its absence; and the realisation
  considerations, which need no dedicated service. A new section sets the
  Crime Scene findings on deviation authority and on Charter's merge bypass
  beside the guarantees, as evidence.
- **[Questions](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md):** the debrief's bearing
  on DA-04, DA-05, DA-06 and DA-12. DA-06 now records the classification as
  direction; this page reads DA-05 as largely settled.
- **[Glossary](../context/glossary.md):** the organisational domain entry
  follows the debrief.
- **Domain hub and sidebar** use the new name.
- **Pages reconciled with the Crime Scene dossier.** Operation Charter
  Cartography described Crime Scene from loading summaries. With the full
  dossier now in the repository:
  - the [research programme](../plans/research-programme.md) gives the
    dossier's headline findings, its evidence scale E0 to E5, and its answer
    to the Charter urgency question: the merge-bypass concern was one of the
    two U0 flags, revised after review to U2. Neither urgency is adopted
    here. The archive's summary figures stay, dated, with the dossier's
    corrections beside them;
  - the [Charter scenarios](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/charter-scenarios.md) cite
    the dossier's corrected figures;
  - [DA-32](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/questions.md#da-32-research-evidence-to-settle)
    records what the dossier answers;
  - the [research hub](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md)
    lists Crime Scene once.
  On who commissioned Crime Scene: the dossier says "the operator", which the
  Architect clarified on 9 December means the actor driving the sessions,
  here the Architect. The transfer archive attributes the commission to the
  qualification function; what part it played is not recorded.

## Landing

- The history of the pull request was regrouped: the work-in-progress commit
  and its validation fixes became one commit, with the content unchanged.
- The Crime Scene reviews are no longer called independent: they were run by
  a separate reviewer subagent with a fresh brief, from the same session
  (synthesis §7.6).
- The Architect confirmed the meaning of **Operator**, and the entry is
  simplified: the one at the wheel
  ([pull request #22](https://github.com/open-kitty/wayfinder/pull/22#issuecomment-7554478032)).
- Descriptions of `spec-kitty-charter`'s branch protection and dependency
  verification carry the date they were observed, on the Architect's
  instruction; the supply-chain gaps are raised in that repository.
- Pages that predate the debrief say so: the capabilities page awaits
  re-mapping of the organisational rows, and the reconciliation page records
  the classification of this domain alone.
- A review squad of three opus agents (publish safety, governance and
  sources, site and coherence) found no personal data to scrub and no
  boundary breach. It shares a model with the authors. The site builds and
  its checks pass.
