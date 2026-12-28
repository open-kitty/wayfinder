---
title: "First Contact's write rule and pointer schema"
description: "Research record keeping two findings from Core PR #8257 (First Contact): the no-answer write rule with its negative test, and the pointer-schema drift with #8317."
doc_status: active
updated: 2026-12-17T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, core, charter, integration, first-contact]
related:
  - adr/0007-core-executes-work-and-consumes-established-governance
---

# 2026-12-17 — First Contact's write rule and pointer schema

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page added is a draft and is research evidence and
> advice.

## Research added

- **[First Contact's write rule and pointer schema](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-contact-write-rule.md)**,
  kept with the research evidence and not published on the site. A short
  record kept so that two findings survive the closing of Core PR
  #8257 (First Contact): the rule for a write to Charter that gets no
  answer, with its negative test, and the drift in the pointer schema
  between #8257 and #8317. Items relayed from Saving Grace's session say
  so. A row was added to the research hub.

## Architecture: unchanged

No architecture page, decision record or plan was changed. ADR-0007's open
decisions, including D-4 and D-5, stay open.

## Review at landing

A pre-merge review squad (procedure `adversarial-squad-deployment`;
profiles reviewer-renata, and researcher-robbie as the opposed lens) read
the change on 17 December 2026. The lander folded in:

- Presented the governed integration as Saving Grace's plan as relayed,
  not settled direction, and noted that D-4 and D-5 stay open (ADR-0007,
  Not decided here) and that the extension marks departure 3 Qualified.
- Made the mission-type refusal consistent with the drift section: proposed
  under a new code (relayed), not carried.
- Marked the 14 December operator ruling as relayed and not recorded in a
  Wayfinder source record, on the page and in the hub row.
- Noted that #8317's head is not pinned in this record.
- Marked `openkitty-charter-client` as relayed, with no version pinned.
- Labelled "keep the rule and the test's three assertions" a
  recommendation.

Questions left to the Architect or author:

- Has anyone decided D-4 or D-5 since ADR-0007?
- Who proposed the fourth refusal code, `CHARTER_MISSION_TYPE_NOT_IN_FORCE`,
  and how does it square with the extension's departure 2 (Confirmed)?
- Where was the 14 December operator ruling given?
- Which designation applies: the Captain was retired on 14 December but
  reappears here as the approver.
- Which head of #8317 was read?

This review approves nothing.
