---
okf_version: "0.2"
title: "Keystone dispositions D1 to D4: provisioning and information stewardship lens"
description: "Every use of the pack level in Charter, the guarantee each serves, and what can be removed rather than replaced. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, keystone]
related:
  - research
  - research/keystone-dispositions-2026-12
---

# Provisioning and information stewardship lens: D3, "a pack is a pack"

*Research evidence, 20 December 2026. The report of one delegate of the
Keystone D1 to D4 squad (Provisioning and information stewardship lens, profile java-jenny), kept as it was returned,
except for the front matter and this note. The delegate was started by the coordinating session with a written
brief and is not independent of it (same session, same model family). Paths
under `/home/user` and `/tmp` are in the research container. The
coordinating session's reading of it, which claims it checked for itself, and
the disposition of each finding are on the
[findings page](../README.md).*

Lens: `provisioning`. Profile: `java-jenny`. Read-only throughout. Sources are pinned: Charter
`spec-kitty-charter@888043014` (Keystone's `2a2fba2` is an ancestor; between them only `ConfigRoot.java` changed in the
level-relevant paths, so the findings hold at both), the #818 branch `origin/fix/built-in-level-guard@2156f7470`,
`open-packs@7965ea64`, `wayfinder@27dbf98`, and Core `spec-kitty@754771487d` (evidence only).

## 1. Profile loaded and what I applied

`spec-kitty agent profile show java-jenny` and `spec-kitty charter context --action research --profile java-jenny`
(both CLIs 4.0.0rc9) were run in `/home/user/wayfinder`.

- **Initialization and boundary.** Java Jenny is an implementer. Its avoidance boundary includes architectural
  decisions. I applied that boundary to this lens: I inventory code and say what each use of the level guarantees. I
  make no decisions. Where a decision is needed, I put it under §5 as a question.
- **Directives.** DIRECTIVE_010 (specification fidelity): each finding is traced to a decision record or marked
  undecided. DIRECTIVE_043 (close defect classes by construction): I prefer removing a write path over adding another
  guard. DIRECTIVE_044 (canonical sources and unification): one rule in one place. DIRECTIVE_024 (locality of change).
  DIRECTIVE_056 (purpose before proxy), as the brief requires.
- **Tactics.** I used none of the profile's test tactics, because I wrote no code. I used acceptance-test-first only
  as a reading discipline: each guarantee is stated as an observable outcome, so a later scenario can pin it.

## 2. Findings

Each finding has the form `[SEVERITY] location — issue — recommendation`. **F** marks a fact I read myself. **I**
marks an interpretation.

### A. Inventory: where the pack level is read or decides behaviour (38 main-source files, 188 test files, 100 `.feature` files, 18 contract schemas)

1. **[HIGH] `spec-kitty-charter@888043014:service/packs/src/main/java/ai/speckitty/charter/packs/application/PackRegistrationService.java:427-431, 466-469, 243-244`**
   - **Issue (F).** Registration refuses a pack whose `pack_level` is `built-in` (`409 registration_conflict`). A
     replace must keep the stored pack's level (422). An undeclared level defaults to `ORG`. This is the
     implementation of ADR-0065 D3 (`docs/adr/0065-…md:155-159`). Keystone K2 notes that ADR-0065 gives D3 no
     rationale of its own: it inherited the level from Core's bundled-distribution model (`keystone.md:371`). D3 of
     20 December names exactly that cause.
   - **Guarantee it serves.** None that is intrinsic to the pack. The guarantee D3 does want, release fidelity, is
     covered in B.
   - **Recommendation.** Remove the built-in refusal and the "replace keeps the level" check. This is #773 option (a)
     in spirit, but without "keep piecemeal writes refused *for built-in*" (see B). Retire the `ORG` default along with
     the level.
2. **[HIGH] `…/PackUninstallService.java:137-141`** and ADR-0081 (`docs/adr/0081-…md:126`).
   - **Issue (F).** Uninstall refuses a built-in pack.
   - **Guarantee.** None beyond what ADR-0081 already enforces without the level: dependents, closures and the
     read-only-location refusal.
   - **Recommendation.** Remove the level check. Keep the dependents check, the closure check and the read-only
     location refusal, which is the deployer's choice (`StorageRootLocations.java:322-334`).
3. **[HIGH] PR #818, `fix/built-in-level-guard:service/packs/…/domain/ReadOnlyLevel.java`, wired into `PackMutabilityPolicy`.**
   - **Issue (F).** #818 makes the built-in level read-only on every write and states the rule "once". It was
     authorised by Forward Bearings §8 ("protect read-only built-in packs against unintended modification",
     `wayfinder@27dbf98:docs/context/architect-disposition-2026-12-20-forward-bearings.md:204`). D3 of the same day
     says the classification "must not intrinsically determine mutability".
   - **(I)** D3 supersedes #818's premise, but not its purpose: unintended modification of published offerings. #818
     is a correct fix to the wrong carrier, and merging it would put the level deeper into the write seam
     (`MutabilityCheck`).
   - **Recommendation.** Do not merge #818 as written. Keep its scenarios as the acceptance evidence (24 of 102 failed
     red), re-targeted at the carrier chosen under B.
4. **[HIGH] Precedence. `…/packs/domain/LayerMerge.java:8-23, 294-303`; `PackCompositionResolver.java:47-53, 1276-1281`; ADR-0059 D3 (`docs/adr/0059-…md:178-184`); ADR-0053 d6 (`…0053…md:119-121`).**
   - **Issue (F).** The level orders the merge: built-in, then org, then project. When the same id is held at two
     levels, the later level's artifact replaces the other whole, and no edge is needed. Within one level, a contest
     is refused (`pack_sibling_conflict`) unless the distribution pack's `overrides` entry settles it.
   - **(I)** Across levels, this is "most specific wins". Wayfinder's decided text rejects it as a universal rule
     (`docs/architecture/domain/contextual-governance.md:242-246`, Clear Deck §2.5). It calls ordered layers "one
     realisation" that "presume an order of layers, which the direction does not" (`:273-277`).
   - **Recommendation.** Remove level-based replacement. Every same-id contest becomes what a same-level contest is
     today: refused unless an explicit `overrides` edge settles it. That edge is already gated by mutability (finding
     6). Settlement by the "distribution pack" is defined per level (ADR-0048 `…0048…md:100-108`) and needs restating
     without levels. See Q2.
5. **[MEDIUM] Level rule for dependencies. `PackCompositionResolver.java:1255-1274`; ADR-0048 d7 (`…0048…md:170-172`), `pack_level_violation`.**
   - **Issue (F).** A pack may depend on, or take a parent from, only its own level or one nearer built-in.
   - **Guarantee (I).** Foundational material stays self-contained, so no foundational pack depends on an opt-in
     pack. That is an authoring property of an offering. It is not a service invariant: `depends_on` already orders
     packs and refuses cycles.
   - **Recommendation.** Remove it from Charter. If Open Packs wants the property, its own CI can check it.
6. **[none: keep] The mutability policy. ADR-0012 d1 and d3, ADR-0063 d3. `PerPackPolicy.java:15-17`; `PackMutabilityPolicy.java:39-50` (C22 lock scope); `EdgeIndexRules.java:47-80` (C21); `InForceResolution.java:178-206, 210`.**
   - **(F)** None of these reads the pack level. An artifact's force comes from:
     - the highest `open`, `extendable` or `locked` declared along the closure ("tighten, never loosen",
       ADR-0012 d3, `…0012…md:103-105`);
     - lock scope, by `depends_on` and `parent_pack` lineage: "an enterprise pack enforces a built-in practice" by
       building on it, not by being at org level;
     - a forbidden override of a non-`open` target (`override_not_permitted`), judged with the winner left out;
     - explicit `overrides` edges, which apply only to `open` targets (`InForceResolution.java:190-206`);
     - locked artifacts, which are always in force (`base()`).
   - **Recommendation.** This already carries the guarantee "a project cannot silently relax an organisational
     obligation", and it needs no levels. Keep it as the carrier.
7. **[HIGH] The preset floor depends on the level. `LayerMerge.java:186-205` (`copiesInForceAtEachLevel`); `PackCompositionResolver.java:1056-1100`.**
   - **Issue (F).** A preset's must-have items are the union of the copy in force *at each level*. Within a level, a
     child copy (by `parent_pack`) replaces its parent's copy, and "a copy a same-level copy replaced requires
     nothing". Two unrelated copies at one level are refused. "Presets are not artifacts, so no `overrides` edge
     settles a contest."
   - **(I) Counterexample.** Collapse the levels and keep this code. A project pack that extends an org pack's preset
     of the same id then drops the org's must-have items without any refusal. That is exactly the silent relaxation
     Wayfinder forbids. Today the level, and only the level, prevents it.
   - **Recommendation.** Before or with removing levels, make the floor a union along `parent_pack` lineage as well.
     "Tighten, never loosen" then applies to presets as ADR-0012 d3 applies it to artifacts. This changes an
     existing rule. It adds no machinery.
8. **[LOW] Ordering and display only.**
   - **(F)** These uses of the level decide no outcome:
     - `InForceResolution.java:532-541`: the overrider order (#439).
     - `EffectivePrompt`/`EffectivePromptQuery`: fragment order is level, then pack name.
     - `StorageRootLocations.java:168`: built-in is listed first.
     - Readback fields `level` in 18 contract schemas (`contracts/charter/schemas/PackLevel.yaml`, `LayerOverrideSide`,
       `OfferingPack`, `Effective*Read`, `EffectivePromptFragment`, `ModelRecommendationCatalog`, `VocabularyTerm`).
     - `PackRegistration.yaml:68-78`: `level` is an enum of `org` and `project`.
   - **Recommendation.** Replace the order keys with closure order, which is already computed, and then the pack id.
     Fragment order is observable in prompts, so the change needs a changelog line. The contract `level` fields can
     stay as an optional descriptive label, which D3 permits, or be retired under ADR-0022's breaking-change rule.
     Retirement is preferable, so that no consumer infers semantics from them.
9. **[LOW] Validators and pack-doctor. `pack-validation/…/placement/LevelRules.java`, `OrgFragmentRules.java`, `Placement.java`, `set/PackSetCheck.java:160, 279-296`; `pack-doctor/…/Arguments.java:447-533` (`--pack id:level` suffix).**
   - **Issue (F).** The validators check `PACK_LEVEL_MISSING` and `PACK_LEVEL_MISMATCH` (configured against declared
     level), and `ORG_FRAGMENT_MISSING` (an org pack must carry `drg/fragment.yaml`).
   - **(I)** Configured and declared levels are now the same source: `StorageRootLocations.java:509-523` reads
     `pack_level` from `pack.yaml`, so the mismatch rule protects nothing. An org pack's need for a fragment is a
     content rule keyed on the level. The guarantee (a pack's graph is readable) should be keyed on content.
   - **Recommendation.** Remove LevelRules and the pack-doctor level suffix. Re-key the fragment rule on content, or
     drop it if the whole-pack closure checks already cover it.
10. **[LOW] Schema. ADR-0053 d8 (`…0053…md:133-134`) makes `pack_level` required whenever `depends_on` is present.**
    - **Recommendation.** Make it optional and descriptive, then deprecate it. Removing it from Open Packs'
      `pack.yaml` files must come *after* Charter stops reading it, or every pack becomes `ORG` by default, which is
      harmless once the level means nothing.

### B. The guarantee #818 and #773 are really about

11. **[HIGH] What "built-in is read-only" protects.**
    - **(F)** The helper writes need `offering:publish`, which is A1, publication authority (ADR-0087 table
      `…0087…md:83-88`; e.g. `contracts/charter/paths/packs_packId_artifacts_directive.yaml:3-6`). So for every
      *ordinary consumer* (A2–A4), *every* pack is already read-only, whatever its level. D3's "ordinary consumer
      operations are read-only" is carried today by scopes.
    - **(F)** What the built-in guard additionally stops is the *publisher* editing a released offering piecemeal.
      Helper writes and artifact `DELETE` change the revision but not `pack_version`, and the version-to-digest history
      is kept (ADR-0065 D9, `…0065…md:297-301`). After such an edit, `foundation 1.4.0` no longer equals release 1.4.0.
    - **(I)** That is the meaningful guarantee: **release fidelity**. Content served under a pack id and version is the
      content registered for that version, with its provenance. It applies equally to an org pack registered from a
      digest-bearing source (#773 option (b)). It is decided in spirit by B6 ("no uncontrolled upgrades of registered
      content", `…provisioning-and-product-composition-answers.md:105-107`). The mechanism is not decided.
    - **Recommendation (removal first).** Two candidates, each from existing means:
      - **(R1)** Retire the per-artifact and per-relationship *helper* writes and the artifact `DELETE`.
        ADR-0065 D1 already calls them "helpers … not the way to bring a pack to a known state". Keystone counts
        three copied per-kind registration services as compensatory complexity (`keystone.md:71-72`). Without them,
        every content change is a whole-pack registration under the version rule. The defect class #818 fixes is then
        closed by construction (DIRECTIVE_043): no guard is needed, at any level.
      - **(R2)** If the helpers must stay, refuse them on any pack whose stored provenance is a released source.
        `PackSourceRecord` already exists. The rule is keyed on provenance, not level.
    - R1 removes machinery. R2 replaces it. I recommend R1, subject to Q1.

### C. Open Packs

12. **[MEDIUM] `open-packs@7965ea64:packs/*/pack.yaml`.**
    - **(F)** Seven packs declare `built-in`: `foundation`, `writing`, `testing`, `refactoring`, `architecture`,
      `planning-analysis` and the `built-in` umbrella. Eleven declare `org`. None declares `project`.
    - **(F)** The level was chosen to satisfy ADR-0048 d7
      (`docs/architecture/adr/2026-11-11-1-split-built-in-…md:84`).
    - **(F)** `scripts/ci/charter_service_check.py:16-21, 430-436` places built-in packs as files, because
      registration refuses them, and asserts that the offering's `level` equals the descriptor's.
    - **(I)** I compared step-prompt and artifact file names across packs. No org pack holds an id that a built-in
      pack holds: the duplicate prompt names belong to different mission types. Open Packs therefore relies on no
      cross-level replacement, and collapsing levels breaks none of its compositions. This is an approximate check by
      file name, not a full URN comparison.
    - **Recommendation.** After Charter stops reading the level:
      - register the built-in packs through `charter_service_check.py`;
      - drop its level-equality assertion;
      - keep `pack_level` only as a label until a later major version;
      - rewrite `docs/architecture/overview.md:62-65` and `docs/glossary/index.md:25` ("ships with the CLI").

### D. Core (evidence only)

13. **[LOW] `spec-kitty@754771487d:src/charter/offering/packs/*`, `src/specify_cli/upgrade/migrations/m_4_0_0rc7_pack_level_backfill.py`, `cli/commands/charter/pack_vendor.py:148`.**
    - **(F)** Core reads `pack_level` only in its local engine and its vendoring code, which Saving Grace retires.
    - **(I)** I found no service-client path that depends on the `level` field.
    - **Recommendation.** No Core compensation. Do not add a level to the consumer journey.

## 3. Where my lens does not apply

- I have not judged whether ADR-0087's scope split (A1–A4) is the right authority model. I rely on it only as an
  existing means.
- I have not judged route design (D4) or the activation semantics (D2), beyond confirming that activations read the
  level only for display (`activations/…/EffectiveSet.java`, `MergedSnapshot.java`).
- The "personal" pack named in D3 has no counterpart in Charter: `PackLevel` has `BUILT_IN`, `ORG` and `PROJECT`. There
  is nothing to retire there.
- The read-only *location* refusal (a link from outside the config root) is a deployment fact, not a classification.
  D3 does not touch it, and I do not recommend removing it.
- My Open Packs override check is file-name based (finding 12). A URN-level confirmation belongs to that repository's
  own CI.

## 4. Representative journeys (commission §7)

- **1. Register and apply published material: strained today, coherent after the change.** `foundation` is refused
  by D3 (#773's reproduction), and org packs then fail `pack_dependency_unknown`. Removing finding 1 makes the journey
  ordinary registration.
- **2. Two activations on shared offerings: coherent.** No level is involved. Closures are per activation.
- **4. Discover a pack, inspect it and retrieve an artifact: coherent.** `level` is readback only.
- **5. An independent consumer reads effective governance: coherent.** Precedence becomes explicit (`overrides` and
  policy), which a consumer can reason about without knowing a level order. Fragment order changes (finding 8).
- **6. Replace a read-only offering by authorised provisioning without adopting it: coherent with R1, impossible with
  #818 merged as is.**
  - **#818 as is.** It refuses whole registration of a built-in pack, so a new `foundation` release cannot be
    registered.
  - **With R1.** Registration (A1) replaces the offering under the version rule. Ordinary consumers cannot write it
    (scopes). Activations are not re-pointed implicitly: adoption is A2 (ADR-0087), and an established closure is
    pinned by its activation.
  - **Caveat (I).** Whether a replaced pack version silently changes what an existing activation resolves depends on
    how closures pin versions. That is D5–D13 territory and I make no assumption about it.
- **"Org house rules" (Charter journey-04): coherent only once finding 7 is fixed.** Without levels, two unrelated
  copies of one preset id are refused. That is safe, but it forces the project pack to declare `parent_pack`, and
  `parent_pack` today drops the parent's floor.

## 5. Retirement candidates, genuine gaps, questions

**Retire (remove, not replace):**

- the D3 refusal and the "replace keeps the level" check (finding 1);
- the uninstall level check (finding 2);
- #818's `ReadOnlyLevel` (finding 3);
- level-based cross-level replacement and the `PackLevel` rank (finding 4);
- the `pack_level_violation` rule (finding 5);
- level as an ordering key (finding 8);
- `LevelRules` and the pack-doctor level suffix (finding 9);
- `PackRegistration.level`, which is required today, and the required `pack_level` with `depends_on` (finding 10);
- the per-artifact and relationship helper writes, if Q1 agrees (R1);
- Open Packs' placed-as-files route for built-in packs (finding 12).

**Genuine gaps (existing rules to correct, no new subsystem):**

- **(G1)** The preset floor must tighten along lineage, not only across levels (finding 7). Otherwise removing
  levels opens a silent-relaxation path.
- **(G2)** Release fidelity (finding 11) is a real guarantee with no stated invariant. If R1 is not taken, it needs one
  rule keyed on provenance, judged at the existing `MutabilityCheck` seam.

**Questions for architectural judgement:**

- **Q1.** May the helper writes be retired (R1)? Or does a supported journey need piecemeal edits of a stored pack?
  If one does, which packs may be edited, by provenance?
- **Q2.** Without levels, who may settle a same-id contest?
  - The distribution pack (ADR-0048) is defined per level.
  - Candidates using existing means: (a) a pack that `depends_on` the other may override it, if the target is open;
    (b) the activation's own root pack.
  - Is explicit `overrides` acceptable as the *only* precedence, which removes the implicit "project wins"?
- **Q3.** #773: (a) becomes moot once the level no longer gates registration. Is (b), a digest-bearing source, wanted
  as a provenance requirement for *any* pack registered as a released offering? It is the stronger form of G2.
- **Q4.** Should ADR-0065 D3, ADR-0048 d7, ADR-0053 d6 and d8, and ADR-0059 D3 be superseded by one new Charter ADR
  that cites D3 of 20 December? Or should each be amended? I prefer one ADR, so that the history stays readable.

## 6. Verdict

D3 holds against the source. The pack level is load-bearing in two places only:

- **Implicit cross-level precedence ("project over org over built-in").** Wayfinder has already decided against
  treating it as a universal rule.
- **The preset must-have union.** This is the one place where the level currently stops a project silently relaxing
  an organisation's obligation.

Everything else that reads the level either has no guarantee behind it or duplicates a guarantee that is already
carried elsewhere:

- registration, uninstall, the dependency direction, validators, pack-doctor and ordering;
- ordinary-consumer read-only, carried by the ADR-0087 scopes;
- obligation protection, carried by the ADR-0012/0063 policy along the closure, with C21 and C22 lineage scope and
  locked artifacts always in force.

The guarantee "a project cannot silently relax an organisational obligation" survives the removal of levels if, and
only if, the preset floor is made to tighten along lineage (G1). PR #818 should not land as written. Its purpose,
protecting published offerings, is real, but its carrier is the classification D3 retires. The removal-first answer is
to retire the piecemeal helper writes, so that whole-pack registration under the version rule is the only way content
changes. The decision on that belongs to the Architect (Q1).
