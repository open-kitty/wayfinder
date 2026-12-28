---
title: "Definition continuity, execution trust and API semantics: the reference reconciled"
description: "The rulings of 21 December and the Crossroads context recorded and reconciled: work in flight, executable assets, incomplete resolution, shared HTTP conventions, Crossroads."
doc_status: active
updated: 2026-12-21T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [reconciliation, definitions, executable-assets, governance-resolution, http, crossroads]
related:
  - context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api
  - context/architect-handover-2026-12-21-crossroads-saving-grace
  - context/architect-commission-2026-12-21-wayfinder-reconciliation
  - plans/open-decisions
---

# 2026-12-21 — Definition continuity, execution trust and API semantics: the reference reconciled

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft; ADR-0007 keeps its standing,
> and no record is accepted or marked active.

## Added

- Three source records, each with rows in the
  [context index](../context/README.md) and
  [founding sources](../context/founding-sources.md) and a line in the
  site navigation:
  - **[The rulings on definition continuity, execution trust and API semantics](../context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api.md)**,
    sections 2 to 5 confirmed first-hand as the Architect's direction.
  - **[The Crossroads and Saving Grace context](../context/architect-handover-2026-12-21-crossroads-saving-grace.md)**,
    sections 1 and 4 confirmed first-hand as the Architect's direction;
    section 2 is evidence.
  - **[The commission](../context/architect-commission-2026-12-21-wayfinder-reconciliation.md)**,
    as relayed, with the two answers given first-hand.
- **[Work in flight keeps its recorded definition](../architecture/domain/operational-coordination.md#work-in-flight-keeps-its-recorded-definition)**,
  a subsection of definition-driven execution (rulings, section 2).
- **[Executable assets: trust and authority](../architecture/logical-architecture.md#executable-assets-trust-and-authority)**,
  with Open Packs' checksum and SBOM publishing direction (section 3).
- **[Incomplete resolution](../architecture/logical-architecture.md#incomplete-resolution)**
  and a row in Keystone D7's table (section 4).
- **[Shared interface conventions](../architecture/logical-architecture.md#shared-interface-conventions)**,
  with the HTTP mapping of a resolution result (section 5 and section 4).
- **[Operation Crossroads: the yardstick first](../plans/roadmap.md#operation-crossroads-the-yardstick-first)**
  on the roadmap, under section 8.
- Three leads in the Common Ground catalogue's
  [recorded but not yet catalogued](https://github.com/open-kitty/wayfinder/blob/main/docs/research/common-ground/README.md#recorded-but-not-yet-catalogued),
  with pointers from four related findings to existing entries.

## Changed

- **[Open decisions](../plans/open-decisions.md)**: dated notes deciding
  in direction
  [incomplete governance](../plans/open-decisions.md#governance-that-is-incomplete-or-cannot-be-read),
  [work in flight](../plans/open-decisions.md#whether-work-in-flight-keeps-its-definition)
  and, in part,
  [executable code](../plans/open-decisions.md#whether-and-how-pack-supplied-executable-code-is-trusted);
  KD13 qualified; section 6's notes on
  [who answers for an Undertaking](../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result)
  and
  [reconciling diverging records](../plans/open-decisions.md#reconciling-diverging-records-of-progression),
  both still open.
- **[ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md)**:
  a second dated pointer note in Status, for sections 5 and 3, and a row
  in its editorial corrections. No decision text changed; the Architect
  authorised the note in the landing session.
- Pointers on [INV-02](../architecture/invariants.md#inv-02-charter-determines-what-applies),
  the [Charter domain](../architecture/domain/charter-domain.md),
  the [architecture overview](../architecture/README.md#the-direction-in-brief)
  and the roadmap's section 5.

## How it was done

A Spec Kitty Op (`architect-alphonso`, `01MACWECNXWFMSRZ57HXSTW22M`).
Before editing, a three-lens squad (Open Packs'
`adversarial-squad-deployment`) challenged the plan: an architect lens
(`architect-alphonso`), a researcher lens (`researcher-robbie`) and an
opposed lens (`reviewer-renata`), each loading its profile itself. The
opposed lens could not load repository Charter context (no
`.kittify/charter/charter.yaml`), and said so. The architecture review
and the editorial pass ran on the draft
([below](#review-and-editorial-pass)).

### Squad findings and their dispositions

| Finding | Disposition |
|---|---|
| A standalone page for section 5 would read as an API standard; fold it into the logical architecture (architect, opposed) | **Changed**: a subsection, [shared interface conventions](../architecture/logical-architecture.md#shared-interface-conventions), before D4, which is named as Charter's instance |
| "Provider" means the established service in D7 and a pack inside a resolution in section 4 (opposed) | **Adopted**: stated, as Wayfinder's reading, under [incomplete resolution](../architecture/logical-architecture.md#incomplete-resolution) |
| Section 2 could be read as a freeze against live governance (architect) | **Adopted**: "Live applicable guidance and recorded execution semantics are distinct" stated, with scenario 6 |
| The ADR-0007 pointer must say "answers", not "supersedes" (opposed, architect) | **Adopted**: the note says it supersedes nothing |
| Checksums could be read as settling KD10 or as adoption criteria (architect, opposed) | **Adopted**: stated as Open Packs' publishing direction, not proving an upstream release; no algorithm or format named |
| `resolutionStatus` and `PARTIAL` read as field names (opposed) | **Adopted**: the guarantee is stated; the names are marked illustrative; the JSON stays in the source record |
| Four scopes of trust must not become four policy engines (opposed) | **Adopted**: one sentence, no table of scopes |
| Section 3 "isolation" is not workspace isolation (architect) | **Adopted**: distinguished inline |
| Fail-open pre-review gate (FR-016) against "no false assertion that the check passed" (all three) | **Deferred with rationale**: not verifiable here; recorded as not verified on the [worklist](../plans/open-decisions.md#whether-and-how-pack-supplied-executable-code-is-trusted), and put to the lab of [the Architect's delegate] for relay |
| Crossroads must not fold its 4.0 findings into the agreed release conditions (opposed) | **Adopted**: kept apart in the roadmap subsection |
| Crossroads realisation material and the #8393 metrics stay in the source record (opposed) | **Adopted**: the roadmap cites the record; no metrics copied |
| The FR/SC disposition must not become a rule for every Mission Type (architect, opposed) | **Adopted**: worded as a statement about the Documentation Mission Type |
| No resurrection of RC9's layers or salvage automation (opposed) | **Adopted**: stated beside the authorised-change rule |
| Section 6's open questions stay out of the reference (opposed) | **Adopted**: dated notes on two worklist entries only |
| "U1" collides with the research programme's urgency horizon (researcher) | **Adopted**: glossed at first use |
| Common Ground: three candidates are new, four are duplicates (researcher, opposed) | **Changed**: three leads, not entries, because their evidence was not read here; four pointers to existing entries |
| Who may authorise moving running work, and where a guard's consequences are declared, are the Architect's (architect) | **Deferred with rationale**: recorded as open on the worklist |
| Whether recipes count as executable definitions (researcher) | **Changed**: answered as Wayfinder's reading (a recipe is a Mission Type), marked as a reading |
| Descriptions over 180 characters (researcher) | **Adopted**: trimmed |
| Keystone residues of section 6 (researcher) | **No change needed**: each is settled or already tracked (KD10, KD11, KD12, D-4); none is new |

### Review and editorial pass

**Architecture review** (`architect-alphonso`, independent, on
`d610fcc`): LAND-WITH-REMEDIATION. Its repository Charter context could
not be loaded (no `.kittify/charter/charter.yaml`). All ten findings
were text-only and **accepted**: the ruling's own words for what section
4 qualifies (the worklist entry, not the rule of 14 December on silent
truncation); the downstream reading of D7, the KD10 sentence, the
recipe answer, two lines in the executable-code entry and the
Crossroads mapping labelled as Wayfinder's readings; the dropped limit
on built-in, organisation and personal pack semantics and a central
trust service restored; the source named in D7's new row; dated pointers
from the three-answers model on
[contextual governance](../architecture/domain/contextual-governance.md)
and [collaborations around ways of working](../architecture/domain/guidance-collaborations.md);
all eight Crossroads distinctions listed; a pointer from the
evolutionary sequence to Crossroads; the layering line dropped; the
diagram cited for the referral case. Its question, which decision
section 4 qualifies, is answered by the ruling's section 7, which links
the worklist entry.

**Editorial pass** (`comms-cleo`, the writer profile, applying the
[ways of working](../operations/ways-of-working.md) on language and
writing): sentence splits, wrapping and word order on the lines this
change added; no quotation, standing mark, link or heading changed. The
source records' hashes were rechecked after it. Its question, whether
"does not settle KD10" is a reading, is answered from the ruling, which
does not name KD10: it is labelled a reading. Left as found: mixed
capitalisation of "undertaking", which predates this change.

## Evidence and checks

- Core pull request 8393: head `a277de478a2d`, the snapshot's, found by
  a shallow git fetch on 21 December 2026 not to be on Core's `main`.
  Its merge state and checks were not read: this session has no GitHub
  API access to Core.
- Open Packs at `e193c0392a76`: per-pack tree digests and per-release
  archive checksums exist; per-asset checksums and SBOMs do not (the
  researcher lens's reading, evidence only).

## Review at landing

An opposed review (architect-alphonso) at landing found every Decided
claim traceable to the rulings confirmed first-hand, and nothing made a
release gate (LAND-WITH-REMEDIATION). Text-only fixes:
- the Architect's answer of 18 December on in-flight Missions is quoted
  exactly and linked, and its bearing on an upgrade labelled as
  Wayfinder's reading;
- "one does not intrinsically confer the next" keeps the ruling's
  qualifier in the open decisions;
- the executable-semantics list is credited to Keystone D8 as a reading,
  with Q11 left open, and the scenario 6 line is labelled as a reading;
- the roadmap follows the record's wording on "U1", which the record
  does not define;
- two purpose clauses in the shared interface conventions are labelled as
  readings;
- finding dispositions read "Adopted", not "Accepted", which is a
  governance term;
- the entry on what a partial resolution answers no longer says no
  question remains: where the "established obligations" are declared is
  not drawn, and may join the open question on a required guard's
  consequences (the Architect's choice in the landing session).

In the landing session the Architect confirmed rulings §§2–5 and
Crossroads §1 and §4 as his, and authorised the pointer note on ADR-0007,
whose wording now says so.

## Follow-up after landing

After pull request 126 landed, the lab of [the Architect's delegate]
replied to the coordination block, relayed by the Root Dispatcher. Its
points are reports, recorded as relayed, and decide nothing:

- **Apparent Interoperability:** the Operation Crossroads landing probe
  is cited as evidence on the lead in the
  [Common Ground catalogue](https://github.com/open-kitty/wayfinder/blob/main/docs/research/common-ground/README.md#recorded-but-not-yet-catalogued),
  with its limits. The probe's recorded output was read first-hand at
  `d8ebca5`.
- **Charter:** the trust warning belongs to adoption (Charter issue 157),
  and the completeness outcome is Charter issue 841; both added to the
  residues on the [worklist](../plans/open-decisions.md).
- **Saving Grace's fail-open gate:** still not verified here; a pointer to
  the pending trace in Core #8393 is added.
- No change for Core #8334 or the Open Packs publishing direction.

A Spec Kitty Op (`architect-alphonso`, `01MACYDWQ3W3FR44E5JXN610KG`).

At landing of this follow-up, the lander removed an adviser designation
from the Common Ground lead (the catalogue renders persons by role only)
and marked Charter issue 841 as not verified here, on the Operator's
confirmation in the landing session.
