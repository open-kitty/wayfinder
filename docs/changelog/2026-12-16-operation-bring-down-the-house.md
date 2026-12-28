---
title: "Operation Bring Down the House: research record and proposed ADR-0007"
description: "Research on removing Core's governance machinery and consuming Charter instead, three source records of 16 December, and ADR-0007 proposed. Nothing is accepted."
doc_status: active
updated: 2026-12-16T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, core, charter, adr, source-record, bring-down-the-house]
related:
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - context/architect-direction-2026-12-16-bring-down-the-house-extension
  - context/architect-correction-2026-12-16-bring-down-the-house-d1
  - context/architect-closeout-2026-12-16-bring-down-the-house
  - context/founding-sources
---

# 2026-12-16 — Operation Bring Down the House: research record and proposed ADR-0007

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page added is a draft and ADR-0007 is Proposed. The
> direction the source records call agreed is recorded as agreed
> direction; no record is marked Accepted or Decided, because no source
> instructs it.

## Research added

- **[Operation Bring Down the House](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/README.md)**,
  kept with the research evidence and not published on the site.
  - [Findings](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/findings.md):
    Core's governance machinery deleted in a local copy; a Mission still
    runs from `init` to a consolidated change with no Charter service.
  - [Extension](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-bring-down-the-house/extension.md):
    the same journey with a live Charter service and Open Packs; the agent
    profiles question; what Core retains, reassessed against five
    responsibilities; the revised sequence; a recommendation; and a
    correction history.
  - The governed results rest on a source build of Charter, because the
    latest release could not read current packs. No agent consumed what
    was delivered. The limits are stated on the pages.

## Source records added

- **[Experimental extension](../context/architect-direction-2026-12-16-bring-down-the-house-extension.md)**,
  relayed by a dispatching session: the Charter-enabled experiment, D-1,
  D-3 and D-10, and a prospective direction for release 4.0.0.
- **[Correction to D-1](../context/architect-correction-2026-12-16-bring-down-the-house-d1.md)**,
  typed to the research session: Mission Types are not intrinsically
  Core's.
- **[Research closeout](../context/architect-closeout-2026-12-16-bring-down-the-house.md)**,
  typed to the research session: "[The Architect] and [the Architect's
  delegate] accept the research as a valuable foundation for Operation
  Saving Grace"; D-1, D-1a, D-3 and D-10 are named as agreed
  direction, and one reading about a generated client is corrected.

## Decision record proposed

- **[ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md)**,
  Proposed. It restates the agreed direction, separates it from the
  outstanding release and implementation decisions, and flags that
  [ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md)
  A4 needs the Architect's reconciliation if Charter integration goes on
  the line that releases 4.0.0. ADR-0004 is not edited.

## Left for the Architect

- Acceptance of ADR-0007, and confirmation of the wording of D-1a, which
  the closeout names without restating.
- The reconciliation of ADR-0004 A4.
- The open decisions listed in the extension, section 7.

## Site

- The three source records, ADR-0007 and this entry are added to the
  sidebar.

## Landing

- Designations replaced as on earlier records: "Captain" reads
  "[the Architect]", "K5::Custodian" "[the Architect's delegate]", and
  "the Custodian Lab" "the lab of [the Architect's delegate]". The
  records say so in their notes.
- The closeout is quoted as written: "[The Architect] and [the Architect's
  delegate] accept the research as a valuable foundation for Operation
  Saving Grace".
- ADR-0007 no longer presents Core's holding of native delivery as agreed:
  the correction gives Core the fourth responsibility, and the fifth is
  this record's proposal.
- The research overview no longer reads Bike Shed as evidence for keeping
  mission definitions in Core, which the correction rejects.
- The correction and closeout notes say that the commission names the
  operator as the Architect.
- None of the three records is confirmed in a public record, and nothing
  here is marked Decided or Accepted; ADR-0007 stays Proposed.
- Review at landing: the ADR, the three records, the changelog and the
  overview were read against each other; frontmatter and link checks pass
  on all of `docs/`.
