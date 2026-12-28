---
title: "Completing the governance responsibility transfer: research record"
description: "A retirement proposal for the governance machinery Core still carries under ADR-0007, with a squad ledger. Evidence and advice."
doc_status: active
updated: 2026-12-18T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [research, core, charter, open-packs, governance, retirement]
related:
  - adr/0007-core-executes-work-and-consumes-established-governance
---

# 2026-12-17 — Completing the governance responsibility transfer: research record

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing, and every page it adds is a draft.

- Added [the research record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/governance-responsibility-transfer-2026-12/README.md):
  - a [proposal](https://github.com/open-kitty/wayfinder/blob/main/docs/research/governance-responsibility-transfer-2026-12/proposal.md)
    for retiring the governance machinery Core still carries under ADR-0007;
  - a [squad ledger](https://github.com/open-kitty/wayfinder/blob/main/docs/research/governance-responsibility-transfer-2026-12/squad-ledger.md).
- Listed the record in the [research hub](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md).
- 2026-12-18: added the proposal's section 9 (deletion first, after
  [the Architect]'s correction) and the squads of 18 December to the ledger.
- No ADR, architecture page or decision record changed.

## Landing

- The designations "Captain" and "K4::Navigator", and the "Custodian
  Lab" dispatcher, were replaced in this record's own prose by
  "[the Architect]", "[the Architect's delegate]" and the dispatcher of
  the lab of [the Architect's delegate]. Quoted relayed text is unchanged.
- [The Architect] confirmed, in the session landing pull request 74 on
  19 December 2026, that the rulings in proposal §9.1, §9.4, §9.6 and
  §9.7 are theirs, and that this research page is their record. Each
  ruling now carries a note saying so.

## Review at landing

A squad started by the landing session read the change on 19 December
2026 (procedure `adversarial-squad-deployment`, with `researcher-robbie`
as the opposed lens). It approves nothing. The lander folded in:

- removed the excluded research page from this entry's `related:` list,
  keeping the body link;
- attributed "the next release is 4.0.0" and "4.0.0 is not released
  until …" to [the Architect]'s answers in proposal §9.6;
- marked the cross-repository citations without a pinned revision as
  observed, revision not pinned;
- added a since-note to R-1: D-1b is now Decided ("Executable") and
  ADR-0009 Accepted; R-1's framing is kept as written;
- linked ADR-0008 as the merged file instead of its pull request. It is
  still Proposed.
- shortened the record's and the proposal's descriptions to the
  180-character limit.
