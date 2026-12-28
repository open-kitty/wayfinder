---
title: "Operation Keystone: the Architect's rulings of 21 December 2026 on the six gaps"
description: "Rulings A to C on the gaps Wayfinder #120 named, relayed, pasted by the Operator and confirmed first-hand: dependency precedence, the floor, modified packs."
doc_status: active
updated: 2026-12-28T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, rulings, keystone, charter, packs, precedence, presets, provenance]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-20-keystone-q1-q4
  - plans/open-decisions
---

# Operation Keystone: the Architect's rulings of 21 December 2026 on the six gaps

> [!NOTE]
> **Source record.** A message from the dispatcher of the lab of [the Architect's delegate], which
> reports Charter's evaluation of the six gaps named in Wayfinder #120 and
> states "The Architect's rulings (21 Dec)" A to C.
>
> **How it reached Wayfinder.**
> 1. The dispatcher of the lab of [the Architect's delegate] wrote the message.
> 2. The Operator pasted it into the Cloud Kitty Root Dispatcher's
>    session (`session_019C2Tk4FVcpEaNNTZmcgAVV`) on 21 December 2026, as
>    that dispatcher reports.
> 3. The Root Dispatcher relayed it verbatim, by session message, to the
>    session that wrote the Keystone research
>    (`session_019C2Tk3MFcaynHuHFhGvRVF`).
>
> The text below is the relayed text with the relay's indentation removed,
> kept in a literal block. No hash of the original exists. As recorded, it
> hashes to SHA-256 `b0c3c09a0299a34d190c813621692e71f84c5b7c27e1d2b72454613712c36dea` (UTF-8, one trailing newline).
>
> **Confirmation.** In the recording session on 21 December 2026, the
> Operator answered a question that quoted rulings A, B and C in full and
> asked whether they were the Architect's rulings, to be recorded as
> Decided. The answer was "Yes, all three". The Operator also holds the
> Architect role.
>
> **Standing.** The rulings are the Architect's direction, which applies
> from the moment it is given
> ([glossary](./glossary.md#authority-and-architectural-knowledge)). They accept no decision record and ratify no page. Charter's
> evaluation in the same message is evidence: Charter Op
> `01MABHPG6NFSV28P73QN89GMMH`, synthesis at
> `spec-kitty-charter@6570088` (branch `ops/forward-bearings-charter`),
> `.kittify/evidence/01MABHPG6NFSV28P73QN89GMMH/synthesis.md`, read by the
> recording session. The implementation order the message gives is
> Charter's, and is not Wayfinder's to decide.
>
> **What it bears on.** Part III of the
> [Keystone research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/keystone-dispositions-2026-12/README.md#part-iii-the-dispositions-on-q1-to-q4-reconciled)
> (sections 22 and 24); the
> [open decisions](../plans/open-decisions.md#provisioning-the-foundation-pack-and-product-composition)
> entry that records D3 and Q1 to Q4.

<!-- rulings: begin -->
```text
Charter has evaluated Wayfinder #120's six gaps (Op 01MABHPG; synthesis on spec-kitty-charter ops/forward-bearings-charter, .kittify/evidence/01MABHPG6NFSV28P73QN89GMMH/synthesis.md). All six are confirmed, with two corrections: gap 1 is broader (EffectiveReadService, GraphProjection and LayerOverride also order by level; project packs replacing an org pack's open artefact without depending on it change behaviour), and a union does not keep today's preset behaviour (it ends decision 01M6ZCXAJ9MTTF9XJSR89F3NYG's parent_pack relaxation).

The Architect's rulings (21 Dec):
- A, accepted. The winner is the holder that builds on every other holder (depends_on ∪ parent_pack), subject to inherited integrity. Unordered holders are a contest settled only by an overrides entry from a common dependent. No depth or order tie-breaks.
- B, union; the relaxation ends. The required-presence floor is the union across the closure.
- C, accepted, implement now. "Modified since registered" is derived on read; restoring the release is allowed; granular writes return activationsAffected; then #818's level guard is retired. Proving the upstream release (#773 digest) waits.

Charter implements in the order: the gap-6 records fix and C now, then retire #818's guard, then A and B; gaps 4 and 5 on demand. Please reflect the rulings in #120.
```
<!-- rulings: end -->
