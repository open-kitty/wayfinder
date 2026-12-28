---
title: "Operation Open Channel: research on interoperability with external systems of work"
description: "A research record on telling, intake, correspondence and disclosure between the ecosystem and external trackers. No architecture page changed."
doc_status: active
updated: 2026-12-17T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, interoperability, events, trackers]
related:
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/collaboration-catalogue
  - architecture/invariants
---

# 2026-12-17 — Operation Open Channel: research on interoperability with external systems of work

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. The research is evidence and candidates for a design session.

## Research added

- **[Operation Open Channel](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-open-channel-2026-12/README.md)**,
  kept with the research evidence and not published on the site. It asks
  how independently useful systems of work can collaborate with external
  trackers and request systems without becoming responsible for each
  other's operation. It distinguishes eight responsibilities, reads what
  Events and Core realise at pinned revisions and what seven external
  systems document, sets out twelve scenarios and six alternatives, and
  puts ten questions to the Architect. Its leanings are candidates, not
  direction.

## Review at landing

A pre-merge review squad (procedure `adversarial-squad-deployment`;
profiles `reviewer-renata`, `researcher-robbie` and `architect-alphonso`
as the opposed lens) read the change on 17 December 2026. The lander
folded in:

- Put section 12 (Limits) before section 13 in the findings; anchors kept.
- Marked as **Candidate** the notification row of section 3 and the
  "considered is not established" half of the Undertaking row, now its
  own row; the ADR-0007 row now says a *governance* provider.
- Said that Wayfinder *states* most of the semantics, partly as decided
  direction and partly as candidates, in the findings and the README.
- Relabelled the authority column of section 2 to show where it is
  inference.
- Marked the credentials statement of section 8.3 as **Candidate**.
- Matched the evidence register's re-check claim to the findings' list
  (E-1, E-3, E-5, E-8, E-9).
- Replaced the misattached quotation "enforced nowhere" with the
  relay's own words on narrow delivery.
- Named the field `manual_review_required` as a field.
- Added to the register that Core produces MissionCreated, phase events
  and MissionReopened, and Loose Ends' non-independent corroboration of
  the hosted-era remnants.
- Pointed the Loose Ends citation at its landed pages and noted that
  Loose Ends found the Beads and Dolt observation "not confirmed as a
  defect".

Left to the Architect or author:

- The vendor sources in E-10 are cited by access date and `main`, not
  pinned commits, and each row does not say whether it was read directly
  or from extracts. Is that sufficient for G-10?

It approves nothing.

## Not changed

- No architecture page, decision record, approval marker or page status.
- The research hub gains one row.
