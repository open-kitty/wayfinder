---
okf_version: "0.2"
title: "Keystone Q1 to Q4: architectural lens"
description: "How the dispositions on Q1 to Q4 apply to Charter's composition, integrity, write and revision model, and where they cannot yet be expressed. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, keystone]
related:
  - research
  - research/keystone-dispositions-2026-12
---

# Q1–Q4 dispositions: architectural lens (arch)

*Research evidence, 20 December 2026. The report of one of two lightweight lenses (profile architect-alphonso) on the dispositions on Q1 to Q4, kept as it was returned, except for the front matter and this note. Started by the coordinating session with a written brief; not independent of it. Paths under `/home/user` and `/tmp` are in the research container. The coordinating session's reading is on the [findings page](../README.md), Part III.*


Commits checked: Charter `74a5c97` (main), Wayfinder `30a00e3`, Open Packs `7965ea6`. Charter issues were read through `gh api` on 20 Dec. I did not run any code or tests: the runtime claims below come from the source.

## 1. Profile applied

I loaded `architect-alphonso` (spec-kitty 4.0.0rc9) with `agent profile show` and `charter context --action research`. I applied its focus on component boundaries, decisions traced to their sources and component boundaries, and DIRECTIVE_056 (purpose before proxy): each guarantee should keep its purpose, not the current level-keyed mechanism. Q1–Q4 are taken as agreed. I challenge only how they are being read and applied.

## 2. Findings

**Q1: dependency specificity**

- **[HIGH] spec-kitty-charter@74a5c97:service/packs/src/main/java/ai/speckitty/charter/packs/domain/LayerMerge.java:294-305 and PackCompositionResolver.java:817-871 — Fact.**
  Today no dependency decides which copy of an artefact is in force.
  - Holders of an id are grouped by `PackLevel`. The level nearest the project wins (`levelWinners(...).getLast()`), whether or not it depends on the others.
  - Within one level, two holders are a sibling contest even when one `depends_on` the other. `settle` accepts an entry only from a non-contestant (`isDistribution`), so a dependent C cannot win against its own dependency A by holding the same id.
  - A dependent replaces upstream content within a level only through an `overrides` edge on a distinct id. That edge is hidden at read (ADR-0059 R11) and checked by C21.

  So "C depends on A and B, so C's permitted overrides win" is **not expressible** today for a same-id definition. It is expressible for an `overrides` edge.
  — Recommendation: replace `levelWinners` with one winner rule: **the holder that builds on every other holder** (over `depends_on` ∪ `parent_pack`, the relation `PackGraph.buildsOn` already uses).
  - Holders that are not ordered this way are a contest. `settle` decides it or refuses it.
  - Closure order, then pack id, replaces level only as an ordering key, for display, prompt fragments and `setBy`. It never decides a winner.
  - The compose already refuses cycles, so this order is well defined.

- **[HIGH] PackCompositionResolver.java:1027-1045; ADR-0048 Amendment 2026-11-18 — Fact; the consequence is Interpretation.**
  The distribution pack is defined per level ("no pack of level ℓ depends on it"). Removing only the level clause breaks the 18 Nov ruling (C):
  - A project pack that builds on an org distribution becomes the distribution of the org contests.
  - The org pack's settling entry is then refused as `NOT_THE_DISTRIBUTION`.

  — Recommendation: apply Q1 to the settlement itself.
  - Any common dependent of all the contestants may settle.
  - Where two settling entries come from packs on one dependency chain, the more specific pack's entry prevails.
  - Where they come from incomparable packs, the contest is refused, as `TWO_DISTRIBUTIONS` is now.

  This is Charter's detail under Q1, not a new question. It must be settled **before** the level clause goes.

- **[MEDIUM] LayerMerge.java:163-201; PackCompositionResolver.java:1061-1103 — Fact.**
  Presets follow different rules from artefacts.
  - Within a level, a preset copy wins only along `parent_pack` (`presetContests` ignores `depends_on`).
  - The copy that wins within a level replaces its parent's, so the parent's copy "requires nothing".
  - Across levels, the must-have items are unioned.
  - Presets are not artefacts, so **no `overrides` entry can settle a preset contest**.

  Once levels go, a preset id held by two unrelated packs at different levels changes from a union to a refusal that nothing can settle.
  — Recommendation: key preset precedence on the same builds-on relation; the most specific copy applies. Then either extend `settle` to preset ids or accept the refusal. Before landing, check Open Packs for repeated preset ids and same-id artefacts **by full URN**, not by file name; the research checked by file name only (provisioning F12).

- **[MEDIUM] The floor, gap G1 — Interpretation.**
  Q1 and Q3 do not decide the floor on their own:
  - Q1 makes overrides subject to *integrity*.
  - Q3 keeps *required presence* as a separate mechanism.
  - Today's floor has two existing behaviours: a union across levels, and replacement along `parent_pack` within a level.

  Under "a pack is a pack", only one of them can become the rule for every dependent. The preserving reading is a **union along the dependency chain** (G1):
  - It keeps the Decided rule that a dependent cannot silently relax a requirement.
  - It loses no expressiveness. An author who wants a relaxable selection uses a convenience preset, which has no must-have items (ADR-0031 and ADR-0042).
  - A dependent can still satisfy a required item through a permitted override (W26).

  In a valid compose, the holders of one preset id form a chain, so a union along the chain equals a union over the whole closure.
  — Recommendation: Charter treats G1 as the reading that preserves existing behaviour and records it. It goes to the Architect only if Charter wants to keep relaxation within a lineage.

**Q3: integrity**

- **[INFO] ADR-0012 d1–d3 and d8; ADR-0063 D2–D3; policy.schema.json; composition rules C21–C23 (`docs/architecture/composition-and-activation-rules.md:298-323`); `MutabilityLevel.permits` — Fact.** The handover's table matches what Charter already has:
  - kind defaults (`kind_defaults`);
  - per-artefact entries (`artifacts`, which win over the kind default);
  - tightening without loosening, with the strictest declared level in force (C22, C23);
  - lock scope keyed on dependency: a declaration counts only for what the declaring pack or a pack it builds on holds (A15);
  - a pack's own policy never binds the pack itself (B8);
  - an override permitted on an `open` target only (C21, IC-15);
  - a deny entry on a locked artefact not applied (`InForceResolution:604-613`);
  - required presence through presets, independent of integrity (ADR-0031 d3; ADR-0012 d7).

  The integrity model is already keyed on dependency, not level, so Q1 needs no change to it.
- **[MEDIUM] ADR-0030 d7 — Fact.** The table's column "remove from derived pack" is decided but **cannot be authored**: no removal entry exists in any schema. This is a real but small contract gap. Recommendation: Charter adds the removal entry when a journey needs it. Nothing blocks on it now.
- **[LOW] composition-and-activation-rules.md:923 — Fact.** Sources disagree on deactivating an `extendable` artefact:
  - ADR-0012 d1 and the `MutabilityLevel` javadoc forbid it.
  - The activation writes refuse only `locked` and required targets (W25). Charter itself marks this ⚠ Unclear.
  - The handover lists only "deactivating locked".

  Recommendation: Charter resolves this under ADR-0030, where deactivation is the project's choice. Do not read the handover as having decided it.
- **[MEDIUM] Three separate seams — Fact.**
  - *Authorisation*: ADR-0087's A1 `offering:publish` covers every pack write, and A2/A3 cover the activation.
  - *Storage writability*: ADR-0065 D3 and #818's `ReadOnlyLevel` judge the **written pack's own** stored level. ADR-0081 adds the read-only-location check.
  - *Downstream composition integrity*: `PerPackPolicy.levelIn` over the closure **without** the written pack (B8), protecting the packs built on it.

  #818 runs `ReadOnlyLevel` through the `MutabilityCheck` port, which is the integrity seam (PackMutabilityPolicy.java:48-52, 332-341). Recommendation: when #818's level check is retired (handover item 6), keep any provenance-keyed successor (G2) as its own named check, not a mutability level.

**Q4: revision adoption**

- **[INFO] ADR-0085 d1–d2; PackPin.yaml — Fact; the reading is Interpretation.**
  - "Always latest" is ADR-0085 d1: a `PackPin` without a `version`.
  - "Pin until changed" is PackPin with a `version`, which is ADR-0085 d2.
  - The preference is therefore already the consumer's, held in the activation document and set by an establishment write (A2).

  Recommendation: the "always pull latest" CLI setting only edits the activation. It must not hold state in Core or poll; that would be the second revision-management subsystem that Q4 forbids.
- **[HIGH] ADR-0085 d2 and d5; ADR-0081 d9; Activation.yaml `droppedPins` — Fact.** Charter holds one version of each pack, so:
  - a pin is **not honoured**: it is reported in `pinNotHeld` and then dropped into `droppedPins`;
  - the content of a replaced version cannot be retrieved, because the history maps a version to a digest only.
- **[HIGH] Q2 meets Q4 — Interpretation.**
  - The retained per-artefact writes change a pack's revision without changing its `pack_version`.
  - A pin by version therefore takes in local edits silently.
  - Once #818's level check is retired, no level is protected from this.
  - The same holds for "a version range", and for a definition that Core records by pack id and version.

  Under Q2's "do not misrepresent an upstream release", what is adopted is a **revision**. A version label is not enough to identify it.
  — Recommendation: the #773/G2 evaluation should make one of these true:
  - a granular write marks the pack as locally modified (a new version or a provenance flag); or
  - pins and recorded definitions carry the revision or digest.
- **[MEDIUM] ADR-0085 d1 ("work in flight sees the governance that applies now") and d6 (left open) — Fact; the reconciliation is Interpretation.** Wayfinder ADR-0007 I-1 (active) answers the execution half:
  - Core records the consumed executable definition when a Mission is created.
  - An adopted revision changes current guidance, not a running undertaking's state machine.
  - Holding several revisions is **not** needed for this. Core keeps the record.

  Recommendation: read d1 as covering guidance only, and point d6 at I-1 (Charter's decision).
- **[LOW] Interpretation.** Under live adoption, a new revision that adds a `depends_on` brings a new pack into every unpinned closure through an A1 act. ADR-0087 d1 says an A3 write never changes the closure. Q4's "an established preference is authorised adoption" should be read as covering the dependencies of the adopted revision. Say this explicitly in the Wayfinder reconciliation.

## 3. Real contract and user-journey deficiencies

1. **Honoured pins and retained revisions** (ADR-0085 d2 and d5). Needed for "pin until changed", for any range preference, and for reconstruction and audits of legality. They are not needed for the execution qualification.
2. **Version ranges cannot be expressed.** `PackPin.version` is an exact version. A range preference needs a PEP 440 field, which reuses the grammar of ADR-0053 d4, and also needs item 1. This is a gap only if Charter chooses that realisation. The handover lists it as a candidate.
3. **Revision identity under granular writes** (see §2). A pin and a recorded definition cannot tell a local edit apart from the release.
4. **Distribution-pack derivation and preset settlement** have to be restated without the level (see §2).
5. **Removal by a derived pack** has no representation (ADR-0030 d7).
6. **Journey:**
   - A sibling contest between two packs an activation selects, with no common dependent, can only be settled by authoring a pack that depends on both.
   - Authoring that pack needs A1 (`offering:publish`), while composing the activation needs only A2.
   - The activation has no field to settle a contest, and Q1 rules out an ordering stated in the activation as a new framework.

## 4. Conflicts with current work

- **#818 (merged).** No conflict. It is transitional under item 6. Retiring it removes the only protection a version pin has against granular writes (see §2), so G2 should land with or before that retirement.
- **#823 G4.** No conflict. Built-in-first ordering remains in `StorageRootLocations.java:168` and `EffectivePromptQuery.java:57`, and the configured-packs fingerprint folds packs in listing order. Moving to closure order changes every activation's fingerprint once (ADR-0085 d4 signals). Note it in the changelog.
- **#773.** Q2 overtakes the research's "retire the granular writes". Option (b), a source that carries a digest, now also serves Q4 pins.
- **ADR-0092 / #826.** No conflict. ADR-0092 is not on Charter main at `74a5c97`; #826 says it is Accepted. Requirement kinds are definition content: a running Mission keeps its recorded definition under I-1, and Core adopts the contract separately.

## 5. Remaining consequential design questions

1. Does the required-presence floor become a union along every dependency chain (G1), ending relaxation within a lineage? This follows if the preserving reading of Q3 is accepted. Ask the Architect only if Charter wants to keep relaxation.
2. Is it acceptable that settling a contest between selected siblings needs publication authority (A1) to author a settling pack? This is what Q1's "existing mechanisms" means today.
3. Per #773: what is adopted and pinned, `pack_version` or the revision or digest?

## 6. Verdict

Q3 is already expressed by Charter, with two small gaps: removal by a derived pack, and the extendable-deactivation question. Q4 is expressed in the activation document but not honoured: pins, retained revisions, and revision identity under Q2 are missing. Q1 needs Charter to replace a winner rule keyed on level, to restate the derivation of the distribution pack and preset settlement without the level, and to make G1 explicit. All of these are follow-on corrections and no new machinery. Applying the dispositions does not conflict with current work.
