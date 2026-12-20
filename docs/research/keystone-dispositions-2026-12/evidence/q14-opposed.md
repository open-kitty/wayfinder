---
okf_version: "0.2"
title: "Keystone Q1 to Q4: opposed lens"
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

# Opposed lens: Keystone Q1–Q4, how the dispositions are being read

*Research evidence, 20 December 2026. The report of one of two lightweight lenses (profile reviewer-renata) on the dispositions on Q1 to Q4, kept as it was returned, except for the front matter and this note. Started by the coordinating session with a written brief; not independent of it. Paths under `/home/user` and `/tmp` are in the research container. The coordinating session's reading is on the [findings page](../README.md), Part III.*


Sources: Charter `74a5c97` (main), Open Packs `7965ea6` (main), Wayfinder `30a00e3` (main). Read-only.

## 1. Profile applied

`reviewer-renata`, loaded with `spec-kitty agent profile show` and `charter context --action research` (RC9 4.0.0rc9; fell back to the catalogue's default directive set). Applied as a quality gate with an adversarial stance: flag problems, don't rewrite. I also applied DIRECTIVE_056: for each reading I asked which guarantee it serves (honest release identity, no silent relaxation, no load-order winners), not which mechanism it keeps. The dispositions themselves are not challenged. No Op was opened: the coordinator's brief is the unit of work, and this run wrote only this file.

## 2. Findings

**F1 [HIGH] Interpretation.** `spec-kitty-charter@74a5c97:service/packs/src/main/java/ai/speckitty/charter/packs/domain/PackCompositionResolver.java:1027-1045` (`isDistribution`) and ADR-0048 Amendment 2026-11-18 (l.101-108): "the distribution pack" is defined per level. It is a pack that "no pack of the contest's level depends on", and "a dependent at another level does not count". `settle` (l.942-975) refuses a contest when a pack that is not the distribution pack declares the edge (`NOT_THE_DISTRIBUTION`), even beside the distribution pack's own edge.
- **Consequence:** if the levels are simply dropped, any pack that depends on a distribution (say a project pack built on the `built-in` umbrella) becomes the new distribution. A contest that is settled today then becomes a refusal.
- **Recommendation:** when Q1 is applied, restate "existing override mechanisms" without levels. For example: the settling pack is a common dependent of the contestants, and when there are several, the most specific of them settles, which follows from Q1 itself. This restates an existing rule. It is not a new framework.

**F2 [HIGH] Fact + Interpretation.** `LayerMerge.java:28-41, 104-129` and `PackCompositionResolver.java:805-819`. Today a bare same-id definition means two different things depending on level:
- **Across levels** it is a legitimate whole-artifact layer override (ADR-0053 d6 as amended, ADR-0059 D3).
- **Within a level** it is a sibling contest, refused unless settled, even when one pack depends on the other ("Specialist packs only add", ADR-0048 d9).

Q1's "its permitted overrides take precedence" does not say which meaning generalises. If a dependent's bare redefinition counts as an override, contests that are refused today within a level become dependent-wins. If only explicit `overrides` relations count, cross-level replacements that are accepted today need a relation or are refused. Whole-artifact override is the open half of KD12 (Q8, OPEN).
- **Recommendation:** surface this as the one consequential gap in applying Q1.

**F3 [MEDIUM] Fact.** Q1 changes no composition result in today's Open Packs:
- No two packs hold the same `kind:id`, checked by declared `id:` across all packs.
- No two packs hold the same preset id. Presets exist in built-in, event-driven, go, internal, qa, rust and spdd, all with distinct ids.
- There are no `overrides` relations, and no `parent_pack` is used.

The counterexamples requested exist, but none is active:
- **Diamond:** `architecture` reaches `foundation` directly and through `writing`, `refactoring` and `testing` (`packs/architecture/pack.yaml`, `packs/refactoring/pack.yaml`).
- **Convenience dependency:** the `built-in` umbrella holds no artifacts, only presets, and pins six packs `==3.14.0` (`packs/built-in/pack.yaml`). `internal` depends on five packs, partly redundantly. Under Q1 each becomes "more specific" because it references, not because it refines. The harm is latent and turns on F2.
- **Unrelated cross-level pair:** a project pack that refines an org pack without `depends_on` is resolved by level today (`LayerMerge` "Across levels"). Under Q1 it becomes an unsettled sibling. No such pack exists in Open Packs; project packs in users' repositories are unknown.
- **Recommendation:** treat the change as a stated behaviour change (accepted→refused for unrelated cross-level pairs; refused→accepted for same-level dependents), not a silent one.

**F4 [MEDIUM] Fact.** `LayerMerge.java:164-200` and `PackCompositionResolver.java:1055-1101` (`presetContests`): preset precedence uses `parent_pack` lineage and level, never `depends_on`. Presets have no `overrides` edge. Q1's dependency specificity does not reach presets unless it is stated, and neither does G1 (the floor tightening along lineage).
- **Recommendation:** say whether Q1 covers presets, and whether lineage means `parent_pack` or also `depends_on`.

**F5 [HIGH] Fact.** Granular writes change content while `pack_version` stays the same, and nothing that is read says so.
- `PackCommitStore.java:585-604`: "A version the history already holds is left with the revision it was registered with: a per-artifact write moved the stored revision, which registers nothing." The removal commit does not touch the history (l.290).
- `PackSourceRecord.yaml`: "never persisted … Absent for a PUT and on getPack".
- `PackRegistration.yaml` exposes `version` and `revision` only.

So `foundation 3.14.0` with a local hotfix reads exactly like the release, apart from an opaque revision. Under Q2 this is a real deficiency.
- **Recommendation, the minimal expression:** getPack exposes the revision ADR-0065 D9 already recorded for the stored `pack_version` (for example `registeredRevision`), or a derived `modified` flag where the two differ. The data already exists, so no version-management system is needed.

**F6 [MEDIUM] Fact.** `PackRegistrationService.java:531-547` (`applyVersionRule` → `requireNewer`): after a hotfix, re-registering the upstream release at the same version is refused `409 pack_version_conflict`. The history allows it (`PackVersionHistory.requireNotReused` matches the registered revision), but the stored-version rule does not. `DELETE` is refused while dependents exist (ADR-0081). Reverting a hotfix to the registered release is therefore not possible by registration.
- **Recommendation:** for #773's remaining detail, let a same-version upload whose revision equals the history's registered revision be accepted as a restore.

**F7 [HIGH] Fact.** Helper writes return `Artifact` or 204 with an ETag (`paths/packs_packId_artifacts_directive_artifactId.yaml:34-66`, `packs_packId_artifacts_kind_artifactId.yaml:90-107`). `notices.activationsAffected` exists only on `PackRegistration`. ADR-0085 D4 ("An update is communicated, not gated") therefore holds for whole-pack registration and not for hotfixes. Only `governanceFingerprint`/ETag drift remains.
- **Recommendation:** under Q4, a hotfix should be communicated as a registration is. Reusing the existing notice is enough; no gate is needed.

**F8 [HIGH] Fact.** `PackPin.yaml`: `version` is "the pack version … as the pack declares it (pack_version)". It is exact and holds no revision. ADR-0085 D2 says the pin "is not yet honoured" (`pinNotHeld`, `droppedPins`).
- **Consequence:** even once pins are honoured, a pin by version cannot hold a revision when Q2's hotfixes keep `pack_version`. Q4's "pin a particular revision" cannot be expressed.
- **Consequence:** "Follow releases within a selected version range" has no field. `version` is a single string; ranges exist only in `depends_on`.

**F9 [MEDIUM] Fact.** Under Q3, writes are authorised by `offering:publish`, which covers all 15 pack writes on a deployment (ADR-0087 table, l.116). It is not per pack, and per-activation entitlement is "later, additive" (ADR-0087 Risks). Integrity does not guard the written pack's own content: `PackMutabilityPolicy` judges the closure without the written pack (B8, #818 body; ADR-0065 note 2026-12-20). Once #818's `ReadOnlyLevel` is treated as transitional, any publisher in the trust domain can edit `foundation` piecemeal. ADR-0087 also names the `overrides` edge written by `putPackRelationship` as a cross-composition lever (Risks, l.301-302).
- **Interpretation:** this is enough only if Q2's honesty requirement (F5, F7) is met. Q2 asks for representation, not prevention, and no new guard should be added.

## 3. Real contract or user-journey deficiencies

1. A locally modified pack cannot be told apart from the release on read (F5). This blocks Q2's "should not misrepresent itself".
2. A hotfix cannot be returned to the registered release by registration (F6).
3. A hotfix's effect on activations is not reported (F7). Q4's automatic adoption becomes silent for granular edits.
4. A pin cannot hold a revision, and a range cannot be expressed (F8). Q4's candidate realisations are only partly expressible. ADR-0085 D2's "not honoured" gap still applies.

All four are additive contract statements over data Charter already holds. None needs a staging or publication system.

## 4. Conflicts with current work

- **#818** (merged): no conflict today. It is the only thing that currently keeps `foundation` free of hotfixes. **Interpretation:** if its level check is retired before deficiency 1 is closed, silent hotfix adoption widens to built-in-labelled packs. Research §10 Phase 3 step 3 assumed the helper writes would be retired; under Q2 they stay. The retirement of #818's check should travel with F5's read, as Charter's own sequencing and not a 4.0.0 gate.
- **#773:** options (a) and (b) bundle "immutability" (no piecemeal writes) for foundational packs. Q2 overrides that part. What is left is the digest-bearing source (b), the restore path (F6) and the read in F5.
- **#823 G4:** compatible; it has already stopped asserting built-in-first. Note: replacing level order with closure order changes the configured-packs fingerprint fold order (#823 body), which is a one-time ETag/fingerprint change.
- **ADR-0092/#826:** no conflict. It already applies "availability is separate from adoption".
- **ADR-0085:** Q4 does not conflict with D1 (live by default = "follow latest"). It conflicts only with D2's unhonoured pins, and with pins being version-keyed while Q2 keeps same-version edits (F8).

## 5. Remaining consequential design questions

1. Under Q1, is a bare same-id redefinition in a dependent an override, or is only an explicit `overrides` relation one? This is tied to the open KD12/Q8 (F2).
2. Without levels, who settles a sibling contest: a common dependent, the most specific one, or the root of the activation? (F1)
3. Does Q1 apply to presets and to the preset floor, along `depends_on` as well as `parent_pack`? (F4)
4. Is a pinned activation's revision held by `pack_version`, or by revision/digest? (F8)

## 6. Verdict

The dispositions can be applied without new machinery. Q1 changes no Open Packs result today, but it is not yet well-defined at three points (F1, F2, F4), because Charter's current settlement and override rules are keyed on level. The Q2 and Q4 combination has one real, cheap deficiency cluster: a hotfixed pack at an unchanged version cannot be seen, cannot be reverted to the release and is not reported, and it is adopted even by pinned activations. Fix the representation before retiring #818's guard.
