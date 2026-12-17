---
title: "Saving Grace SG-6: ADR-0007 reconciled and accepted"
description: "ADR-0007 restated for Operation Saving Grace, ADR-0004 A4 read with it, the glossary updated, and ADR-0007 accepted by the Architect. No other status changed."
doc_status: draft
updated: 2026-12-16T00:00:00Z
type: Changelog
kind: Changelog
tags: [adr, core, charter, release, source-record, saving-grace]
related:
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - context/architect-direction-2026-12-16-saving-grace-sg6
  - context/delegate-response-2026-12-16-saving-grace-sg6
  - context/architect-acceptance-2026-12-16-adr-0007
  - context/glossary
  - context/architect-closeout-2026-12-16-bring-down-the-house
  - context/founding-sources
---

# 2026-12-16 — Saving Grace SG-6: ADR-0007 reconciled and accepted

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. One approval
> is recorded in this change: the Architect accepted ADR-0007, and the
> marker was entered on the Architect's instruction
> ([record](../context/architect-acceptance-2026-12-16-adr-0007.md)). No
> other page's status changed. The direction it restates came from a
> commission relayed by a dispatching session.

## Source record added

- **[Operation Saving Grace SG-6, as relayed](../context/architect-direction-2026-12-16-saving-grace-sg6.md)**:
  the commission for this reconciliation and [the Architect]'s statements of
  D-1, D-1a, D-2, D-3 and D-10 as the dispatching session passed them on.
  The page says which passages are the dispatcher's summary and which are
  offered as [the Architect]'s own words.

- **[[the Architect's delegate]'s architectural decision response](../context/delegate-response-2026-12-16-saving-grace-sg6.md)**,
  relayed: endorsement of ADR-0007's direction, confirmation of D-1, D-1a,
  D-3 and D-10, two qualifications on what is principle and what is
  implementation, and the instruction to update the glossary. It is not
  the Architect's approval, and says so.

## Decision record revised, then accepted

- **[ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md)**,
  Accepted on 2026-12-16 by the Architect. The acceptance is of the
  architectural direction and the reading of the accepted records; it
  does not establish that implementation is complete or that the release
  conditions are met:
  - D-1a now carries [the Architect]'s wording: an ungoverned project supplies
    executable definitions explicitly, duplicates are refused, and a
    governed project never falls back to local definitions. One executor
    serves both. The wording it replaces is kept under Alternatives.
  - D-10 restated: one product line, RC9 as baseline, stable 4.0.0
    embodying the replacement as the intended direction.
  - Four kinds of statement are separated: architectural direction,
    implementation decisions, experimental findings, and outstanding
    release conditions.
  - Section 6 reads ADR-0004 A4 with the direction: on one product line,
    the Legacy restriction on new service integration does not constrain
    the capability replacement. No accepted text is changed.

  - [the Architect's delegate]'s endorsement and confirmations are recorded beside the
    [the Architect]'s wording, and the three voices ([the Architect]'s authorisations,
    [the Architect's delegate]'s statements, the research session's interpretations)
    are tabulated.
  - Two architectural principles are separated from the implementation
    decisions they were first filed with: the consumed definition stays
    distinguishable from later governance; consuming or distributing is
    not owning.

## Glossary

- **[Legacy and Successor](../context/glossary.md)** redefined as
  historical terms that no longer imply two concurrently maintained
  product lines, in the treatment [the Architect's delegate] suggested. Earlier records
  that use the terms are not edited.

## Accepted record touched

- **[ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md)**:
  a pointer note in Status and a row in its editorial corrections. No
  decision text changed.

## Research record

- The [extension](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/extension.md)
  now carries [the Architect]'s D-1a in its table of agreed direction and
  records the replaced wording in its correction history.

## Research record corrected

- The [extension](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/extension.md),
  section 10a, gains a fourth correction, from SG-2's reproduction of its
  test attribution: most of the failures it left unexplained are an
  artefact of the recording instrument, and the 27 it put down to the
  wheel build hook are a child process that cannot start. The observation
  is kept as observed and the two corrected cells are marked. The
  conclusion is unchanged. It is here, not in the research pull request,
  because that one had landed.

## Landing folds

- Merged with `main` after the research pull request (#62) landed with
  its own folds. Designations are replaced by neutral role phrases on the
  pages this change adds, as on earlier records; one source record's file
  name changed with it.

## Left for the Architect

- Confirmation of the ADR-0007 marker in the pull request that introduces
  it (ADR-0001 §2), since an agent session entered it.
- Confirmation of the glossary wording.
- The release decision and its six conditions, which the acceptance does
  not touch.
