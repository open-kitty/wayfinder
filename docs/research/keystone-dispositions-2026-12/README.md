---
okf_version: "0.2"
title: "Keystone dispositions D1 to D9: challenge and reconciliation, December 2026"
description: "The agreed Keystone decisions D1 to D9 on Charter, Core and execution, challenged by an architecture squad: refinements, contradictions, retirements, questions, follow-ups."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, keystone, charter, contract, activation, packs, addressing, reconciliation]
audience:
  - profile: architect
    guidance_text: The short answer, the questions that need your judgement (section 9) and the sequence (section 10).
  - profile: kitty-maintainer
    guidance_text: The consequences per component (section 6) and the retirement candidates (section 7). Nothing here commissions implementation.
related:
  - research
  - context/architect-disposition-2026-12-20-keystone-d1-d4
  - plans/open-decisions
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0006-component-contracts-and-semantic-authority
  - architecture/domain/charter-domain
  - architecture/domain/contextual-governance
  - context/architect-commission-2026-12-20-keystone-clockwork
  - context/architect-handover-2026-12-20-keystone-clockwork
  - context/architect-disposition-2026-12-20-keystone-q1-q4
  - architecture/domain/operational-coordination
  - context/architect-answers-2026-12-21-keystone-reconciliation
---

# Keystone dispositions D1 to D9: challenge and reconciliation

*Part I (sections 1 to 12) covers D1 to D4. [Part II](#part-ii-d5-to-d9-the-keystone--clockwork-extension) (sections 13 to 19) covers D5 to D9, added later the same day. [Part III](#part-iii-the-dispositions-on-q1-to-q4-reconciled) (sections 20 to 25) reconciles the dispositions of the Operator and [the Architect's delegate] on Q1 to Q4; where a recommendation in Parts I and II is superseded or qualified, a dated marker says so.*

> [!NOTE]
> **Research, not a decision.** Commissioned on 20 December 2026 by the
> Operator and Architect, through the Cloud Kitty Root Dispatcher, by the
> text recorded as
> [Operation Keystone: dispositions D1 to D4, as relayed](../../context/architect-disposition-2026-12-20-keystone-d1-d4.md).
> Run as Spec Kitty Op `01MAAC5VN8CM031QW2P56G32D6` (architect-alphonso),
> read-only outside Wayfinder. The four decisions are the Operator and
> Architect's agreed direction; this page does not restate them as its
> own, re-decide them or mark anything Accepted or active. Every line
> marked **Recommendation** is the squad's or this session's, and nothing
> more ([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> Charter, Core and Open Packs are cited as evidence, never as intended
> architecture. It commissions no implementation.

**Labels.** **Decided**: the Architect's recorded direction or an accepted
decision record. **Agreed (20 Dec)**: the four decisions of the commission,
as relayed. **Verified**: checked first-hand by the coordinating session
at the pinned revision. **Interpretation**: a reading, by a lens or by
this session. **Recommendation**: a proposal for the Architect or a
component owner.

**Pinned revisions.** Wayfinder `27dbf98` (main). Charter `888043014`
(main); Keystone at `64f2002` (the commissioned revision) and pull request
#822 head `9ea4cf53` (adds its sections 13 and 14); #818 head
`2156f7470`, merged later the same day at `0ee331c3`; contract tag `contract-charter-v0.2.0-rc.6`. Open Packs
`7965ea64`. Core (spec-kitty) `754771487d`.

**Numbering.** The commission's decisions are written **D1 to D4**.
Keystone's own open-decision table is written **KD1 to KD15**. They
overlap: D1 answers KD1, D2 answers part of KD2, D3 answers KD3 and D4
answers KD4. KD5 to KD13 are under deliberation and nothing here assumes
their outcome; KD14 is open and KD15 accepted, as the dispatcher reports.

## 1. Short answer

**No lens recommends reconsidering any of the four decisions. Three need
refining, and one needs a decision taken before Charter acts on it.**

- **D1 (contract authority)** answers the Charter half of the open entry
  [The contracts Core adapts to](../../plans/open-decisions.md#the-contracts-core-adapts-to).
  It takes the alternative Wayfinder did *not* recommend, the published
  contract, and removes that alternative's stated cost ("Differences are
  then all Core's to close") by directing remediation to Charter. Two
  refinements are needed. One defines "compensatory machinery" so that it
  does not forbid duties Wayfinder already gives consumers. The other
  gives an interim rule for the time between a Charter defect and its
  released fix, because Core 4.0.0 may neither wait nor take new
  prerequisites.
- **D2 (activation and consultation)** matches the five standings,
  Charter's boundary and the consultation Charter already serves (Charter
  ADR-0088). **Recommendation:** accept it with one risk named. With no levels and no
  organisational model in Charter, "a project cannot silently relax an
  organisational obligation" holds inside an activation. Between an
  organisation and a project it is carried by whoever may compose the
  project's activation, outside Charter.
- **D3 (a pack is a pack)** holds against the source, and continues the
  Architect's answer of 14 December (Q5). The pack level decides real
  outcomes in only two places, and both carry a **Decided** guarantee:
  - which copy of an artifact wins across levels ("project over org over
    built-in");
  - the preset must-have floor, which only tightens across levels.

  **Recommendation:** retire the level only after those two carriers are
  replaced. Otherwise
  a project can silently drop an organisation's must-have items
  (**Verified**). Everything else that reads the level either guarantees
  nothing or duplicates a guarantee already carried elsewhere.
  Charter #818, which makes the built-in level read-only on every write,
  rests on the premise D3 retires. Its purpose is real. It has merged,
  and the Operator's ruling, as relayed, keeps it and decides it together
  with this research (section 6).
- **D4 (resource addressing)** is the right rule, and Charter's contract
  does not meet it yet. The twelve route collisions have **one common
  cause** (**Verified**): the path selects a representation (an item's
  standing or its content) and the service module that implements it,
  instead of naming a resource. An open `kind` slug lets every literal
  path carve an unseen hole in the generic one. The fix is one invariant,
  not twelve patches.

**Journeys.** Of the seven representative journeys, two are coherent today
(2 and 3, with caveats), four are coherent once Charter is remediated (1,
4, 5 and 7), and one, journey 6, conflicts with a decided direction and
needs a ruling (section 5).

**Nothing found here calls for a new service, permissions framework,
compatibility framework, universal DTO, context model or 4.0.0 gate.**
Most of what follows removes Charter machinery rather than adds any.

## 2. The decisions, and what they settle in Wayfinder

The decisions and their rationale are in the
[source record](../../context/architect-disposition-2026-12-20-keystone-d1-d4.md),
verbatim; they are not repeated here. This section says what each one
settles among Wayfinder's existing records (**Interpretation**, the domain
lens's and this session's).

| Decision | What it settles | What it leaves open |
|---|---|---|
| **D1** | The Charter half of "The contracts Core adapts to": Core adapts to the supported, published contract, which Charter owns and publishes. No central schema repository. Consistent with [ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md) ("A component owns its technical contract") | The Events half of the same entry. Where ADR-0004's word "intended" now points (to Charter's remediation, not to a second contract Core targets) |
| **D2** | Charter does not model projects, organisations or undertakings. An activation identifies an established arrangement; several projects may draw on the same offerings. Consultation reads; it does not change the arrangement | DA-22's cardinality moves to the consumer's binding of a project to an activation. Who owns that binding is KD7, open |
| **D3** | B5's instruction "Review the rationale behind Charter ADR-0065 D3 and issue #773" is answered in direction. Pack level decides none of mutability, ownership, authority, access, registration, precedence, resolution or eligibility | What carries precedence and the preset floor instead (section 3.3). The whole-artifact half of KD12 |
| **D4** | One canonical address and representation per independently retrievable resource. Hypermedia and generated clients are both conveniences; the published contract is the authority | Per-kind literal addresses against one templated read; forward reading of kinds a client does not know (section 3.4) |

**Agreed direction against candidate realisation.** The four decisions are
agreed direction. The paths in D4, the `/meta` convention, every
retirement and every sequence step below are candidate realisations: they
are Charter's to choose under ADR-0006, or the Architect's to rule where a
question says so.

## 3. Findings, counterarguments and proposed refinements

Each lens's report is kept as evidence (section 12). This section gives
the synthesis. Where lenses disagreed, it says how this session
adjudicated, from the source. Section 11 gives the disposition of every
finding.

### 3.1 D1: contract authority

**Coherent.** D1 is consistent with ADR-0006 and with ADR-0004's own
"Adapting is not blind compliance". Charter already owns the pack schemas
(Charter ADR-0015), and Open Packs validates against them, so no
canonical schema repository is needed (opposed lens, conceded).

**Challenge: there is no interim rule.** (Opposed F10; domain F4.)
- Core already routes around the contract.
  - It pages the whole effective list to learn whether one mission type is
    in force, because the per-item read that carries the standing is
    shadowed (`spec-kitty@754771487d:src/specify_cli/core/charter_provider.py:290-370`;
    contract lens F2).
  - It calls both consultation reads and re-derives the one behaviour that
    sets them apart (contract lens F3).
- Compatibility rules every consumer must copy live in generator flags,
  not in the contract (Keystone K6): a second contract in effect.
- Core 4.0.0 pins rc.6 and may take no new prerequisite. So when a Charter
  fix is unreleased, Core can neither wait nor, read literally,
  compensate.

**Refinements (Recommendation).**
1. **Define compensatory machinery** as a consumer re-deriving, validating
   or substituting a meaning Charter owns: resolution, standing,
   combination, pack validity. It excludes the duties Wayfinder gives
   consumers: adherence, application, presentation, fail-closed handling,
   local copies for discrepancy detection and the recorded consumed
   definition
   ([charter domain](../../architecture/domain/charter-domain.md), "What
   Charter answers for"; ADR-0007 I-1). Forward Bearings §1 already draws
   this line for Core's filesystem safety.
2. **An interim rule.** A narrowly scoped, recorded routing around a
   *released* Charter defect, linked to the Charter issue that fixes it
   and retired when the fix is released, is an adaptation in ADR-0004's
   sense, not compensatory machinery. Core's mission-type paging is the
   first instance; #796 is its Charter issue.
3. **Compatibility semantics belong in the contract document** (openness,
   refusal statuses), not in generator configuration (Keystone K6, #133,
   #130). This follows from D1's "the published API contract describes".

### 3.2 D2: activation and consultation

**Coherent.** (Domain F8, F9; opposed, conceded.)
- Charter ADR-0088 already consults an activation with every dimension
  optional.
- The `env` facets are those the closure's packs declare, so the
  vocabulary comes from the material and there is no universal schema.
  `open-packs@7965ea64:packs/foundation/facets.yaml` declares `activity`
  (implementation, drafting, review and others).
- Applicability marks items without changing what is in force.
- D2's rationale also gives a basis for not adding aggregate roots.
  Keystone K8's "no proposal state" need not be a Charter aggregate; a
  selection not yet established may be held by the client.

**Challenge: where the organisational guarantee now lives.** (Domain F2;
opposed F2.) The rule "a project-level preference cannot silently relax an
applicable organisational obligation" is **Decided**
([contextual governance](../../architecture/domain/contextual-governance.md),
"Establishing what applies"). With D2 and D3 together:
- Inside one activation, locks still hold. Charter ADR-0063 D3 takes the
  highest mutability level declared along the closure, in any order, and
  never reads the pack level (**Verified** in the provisioning lens's
  inventory; spot-checked).
- Between an organisation and a project, Charter cannot know an
  obligation exists. A holder of `activation:compose` can leave the
  organisation's pack out. That act is authorised and appears in the
  revision history, so it is not silent to Charter's record, but Charter
  cannot refuse it. Charter ADR-0087 grants scopes per operation, not per
  activation, and a deployer who needs isolation "runs one service per
  project" (**Verified**, ADR-0087 decision 7).

**Refinement (Recommendation).** Accept D2 with this risk named, and state
in Wayfinder where the guarantee is carried: within an arrangement by
declared locks, and between contexts by authority over who may compose an
activation, exercised outside Charter until an organisational capability
exists. D2 already says such capabilities "are not prerequisites". This
needs the Architect's confirmation (Q3).

**Smaller points.**
- *Context Charter already holds.* An activation's established
  environment facts are part of the arrangement, not a context model
  (opposed F11). Charter's glossary statement "One active charter per
  project" is a cardinality Charter cannot check under D2. It is Charter's
  to retire or restate as a consumer convention (domain F5).
- *The unambiguous provider.* Wayfinder's "each project must have an
  unambiguous authoritative governance provider" becomes a consumer-side
  guarantee, carried by the project's binding to one activation. That
  binding is KD7, open. D2 makes KD7 the place where this guarantee is
  honoured; it does not decide KD7 (domain F5; opposed journey 5).
- *Journey 3 depends on material.* Open Packs rarely authors applicability
  conditions against the `activity` facet, and the contract offers no read
  that lists the facets an activation's closure resolves (contract F8). An
  independent consumer learns the vocabulary out of band. This fits D2 (no
  universal schema), and the remedy is authored conditions in Open Packs,
  not Charter machinery.

### 3.3 D3: a pack is a pack

**What the level decides today.** The provisioning lens inventoried every
use in Charter (38 main-source files). The level decides an outcome in
these places:

| Use | Where (Charter `888043014`) | Guarantee behind it | Disposition (Recommendation) |
|---|---|---|---|
| Registration refuses `built-in` (409) | `PackRegistrationService.java:427-431`; ADR-0065 D3 | None intrinsic. ADR-0065 gives D3 no rationale of its own (Keystone K2) | Remove |
| Uninstall refuses `built-in` | `PackUninstallService.java:137-141`; ADR-0081 | None beyond the dependents, closure and read-only-location checks, which stay | Remove the level check |
| `getPack` answers 404 for a built-in pack | `contracts/charter/paths/packs_packId.yaml` (**Verified**) | None. The pack has no canonical address | Remove; `/packs/{id}` answers every pack (section 3.4) |
| Cross-level precedence: "project over org over built-in" | `LayerMerge.java`; ADR-0053 d6 (**Verified**), ADR-0059 D3 | **Decided** rule, partly: "a project cannot silently relax"; but Wayfinder rejects "most specific wins" as universal | Replace first (Q1) |
| Preset must-have floor, a union across levels only | `LayerMerge.copiesInForceAtEachLevel` (**Verified**) | **Decided**: the same rule. Within a level, a child copy by `parent_pack` replaces its parent's, and the parent's then "requires nothing" | Make the floor tighten along lineage too, first (G1) |
| A pack may depend only on its own level or one nearer built-in | `PackCompositionResolver.java:1255-1274`; ADR-0048 d7 | An authoring property of an offering, not a service invariant | Remove from Charter; Open Packs may check it in its own CI |
| Built-in read-only on every write (PR #818) | `ReadOnlyLevel` at `PackMutabilityPolicy`, on branch `fix/built-in-level-guard` | Release fidelity: see below | Merged and kept; retire its level check in a follow-up if the direction is accepted (section 6) |
| Validators and pack-doctor | `LevelRules`, `OrgFragmentRules`, pack-doctor `--pack id:level` | None: the configured and declared levels are now one source | Remove; key the fragment rule on content |
| Ordering and display | `InForceResolution`, prompt fragment order, `StorageRootLocations` | None | Replace with closure order, then pack id; note the prompt-order change |

The mutability policy (Charter ADR-0012, ADR-0063: `open`, `extendable`,
`locked`, "tighten, never loosen") does **not** read the pack level. Its
"levels" are mutability levels. Keystone K19 runs the two together; the
correction is for Keystone (section 8). Ordinary consumers already cannot
write any pack. Every pack write takes `offering:publish` (Charter
ADR-0087, **Verified**), so D3's "ordinary consumer operations are
read-only" is carried by scopes today.

**The guarantee #818 is really about.** (Provisioning F11; opposed F6.)
What the built-in guard adds beyond scopes is that a *publisher* cannot
edit a released offering piecemeal. The per-artifact and per-relationship
"helper" writes change a pack's revision but not its `pack_version`. After
such an edit, `foundation 1.4.0` in the store no longer equals release
1.4.0. The meaningful guarantee is **release fidelity**: what is served
under a pack id and version is what was registered for that version. That
holds for any pack registered from a released source, whatever its label.
The Architect's B6 ("no uncontrolled upgrades of registered content") is
close to it in spirit; the mechanism is not decided.

**Refinements (Recommendation).**
1. **Replace the two carriers first** (Q1). The lenses converge on a
   removal-first answer:
   - Precedence by explicit `overrides` relations only, extending today's
     within-level rule to the whole closure.
   - A same-id contest that no `overrides` settles is refused, as
     `pack_sibling_conflict` already does within one level. This is
     Wayfinder's candidate rule 5, "not established, and referred".
   - The preset floor tightens along `parent_pack` lineage as well as
     across packs (G1).

   The opposed lens names two alternatives the Architect may prefer:
   precedence by dependency order, or an order stated in the activation by
   the party that composes it.

   > **Disposition of 20 December** ([Q1 to Q4](../../context/architect-disposition-2026-12-20-keystone-q1-q4.md), as relayed): **qualified by Q1.** Precedence follows dependency-chain specificity; explicit resolution is recommended only for siblings that no dependency orders. See section 21.
2. **Close the defect class by removing the path, not by guarding it**
   (Q2). Retire the helper writes, so that whole-pack registration under
   the version rule is the only way content changes. Charter ADR-0065 D1
   already calls them "helpers … not the way to bring a pack to a known
   state". Then no read-only guard is needed for any pack. If a supported
   journey needs piecemeal edits, key writability on provenance
   (`PackSourceRecord`), not on level.

   > **Disposition of 20 December** ([Q1 to Q4](../../context/architect-disposition-2026-12-20-keystone-q1-q4.md), as relayed): **superseded by Q2.** Granular writes stay for legitimate journeys; whole-pack registration is the default. See section 21.
3. **#773** (Q2 also). Option (a), whole-pack registration of a built-in
   pack, becomes simply registration once the level gates nothing. Option
   (b), a digest-bearing source for a released offering, is a provenance
   requirement for any pack, not for a class of packs. It is the stronger
   form of release fidelity. Option (c), the status quo, is ruled out by
   D3.
4. **One superseding Charter decision record** that cites D3, rather than
   five separate amendments, keeps the history readable: ADR-0065 D3,
   ADR-0048 d7, ADR-0053 d6 and d8, and ADR-0059 D3. Charter's to decide.

**Counterarguments recorded.**
- *Trust.* (Opposed F5.) In Core, the level carries a naming-trust signal:
  the `spk-` and `spec-kitty-` skill prefixes are reserved for built-in
  material (`spec-kitty@754771487d:src/charter/offering/pack_skills/validation.py:39-40`).
  Charter's guard trust does not depend on level: assets run only from
  packs the project explicitly trusts (Charter ADR-0054 decision 7). Under
  D3, trust and anti-impersonation attach to provenance and to an
  adopter's explicit trust decision, never to level. The open decision on
  [pack-supplied executable code](../../plans/open-decisions.md#whether-and-how-pack-supplied-executable-code-is-trusted)
  stays open. Accepted with the risk named.
- *A shared offering replaced by any publisher.* (Opposed F4.) Today the
  built-in refusal is the only thing that stops a publisher replacing
  `foundation`. Once it goes, one project's publisher on a shared service
  can replace a pack another project draws on, and under live governance
  that changes the other project's governance at once. Charter ADR-0087
  already answers isolation with one deployment per trust domain. D3 rules
  out a new permissions framework, so the risk is recorded, not built
  against. Accepted with the risk named.
- *"Personal" packs.* D3 names a personal level. Charter has no such level
  (`PackLevel` is `BUILT_IN`, `ORG`, `PROJECT`), so there is nothing to
  retire there.

**Adjudication.** The domain lens proposed retiring cross-level precedence
outright, with no replacement. The opposed lens proposed choosing a
replacement before any removal. From the source, this session finds that
both are right on different carriers. Precedence can be removed in favour
of explicit `overrides`, because Open Packs relies on no cross-level
replacement: no org pack holds an id a built-in pack holds. That was
checked by file name only, not by full URN (provisioning F12). The preset
floor cannot simply be removed. It must first change (G1), or the
**Decided** rule is lost silently.

### 3.4 D4: resource addressing

**The twelve collisions, and their one cause.** (Contract F1, **Verified**.)
- At `contract-charter-v0.2.0-rc.6` and on Charter main, the generic item
  reads `getPackArtifact` and `getEffectiveArtifact`
  (`…/artifacts/{kind}/{artifactId}`) take `kind` as a free slug ("a slug,
  not an enum").
- Six literal GET paths per scope match the same URLs: `agent_profile`,
  `asset`, `skill`, `routing_catalog`, `mission_type` and
  `glossary/{contextId}`. That makes twelve.
- Four further literal paths (directive, styleguide, paradigm, toolguide)
  overlap the template for PUT only. So which operation answers a URL is
  decided by method and server routing precedence, not by the contract.
- The cause: the path chooses a *representation* and an *implementing
  module*, instead of naming a *resource*. Charter ADR-0074 gives a kind
  "a literal path only where its body needs one". That gave an item's
  content a second operation at the same address, instead of giving its
  content and its standing distinct addresses.
- Hypermedia (Charter ADR-0007) hid the defect: a link-following consumer
  never builds the colliding URL. Generated clients (Charter ADR-0021)
  expose it, because they build every URL from templates. The tension did
  not cause the defect.

**The two scopes fail differently.**
- *Pack scope.* The six literals answer the same `Artifact` schema as the
  generic read. They are redundant addresses whose stated purpose is
  placement in a service module.
- *Activation scope.* The representations differ. That is where generated
  clients fail, as #796 recorded and Keystone verified. It also leaves no
  per-item read of whether a mission type is in force, which is why Core
  pages the list.

**Further D3 and D4 findings in the contract** (contract lens).
- A built-in pack has no readable canonical address (F5, **Verified**).
- Pack identity is described two ways: `PackId` "is not the pack.yaml's
  pack_id", while the operations accept either (F6).
- The step views hang from a kebab-case tree whose parent resource does
  not exist (F4).
- Every response carries `Charter-Worktree`, which presumes a service
  beside one Core worktree (F8).

**Overlapping consultation operations.** (Contract F3; Keystone K7.)
- Charter ADR-0088 decision 2 keeps `getEffectiveActionContext` "as a
  consumer entry point" beside the one consultation walk.
- Its only distinct behaviour, answering no items for a mission type not
  in force, is already visible in the consultation answer.
- Two askers of the same question get differently shaped answers.
- **Recommendation.** Redirect #784, retire the mission-keyed read in the
  same breaking minor as the collisions, and do not grow both.

**Candidate reconciliation** (contract lens; **Recommendation**, Charter's
to decide). The paths are illustrative.
- **Invariants**, the guarantee D4 asks for:
  - one operation per URL and method in each scope;
  - a path parameter admits only the values its operation answers;
  - one canonical address per resource, authored at `/packs/{p}/…` or
    effective at `/activations/{a}/…`.
- **Shape.**
  - Each kind's content at its own item address.
  - One uniform, bodyless standing read at `…/{kind}/{id}/meta`, for every
    kind. It collides with nothing and restores the per-item standing Core
    lacks. This is where D4's `/meta` convention earns its place.
  - One consultation read.
  - `/packs/{id}` answers the pack for every pack, while registration state
    stays at `/pack-registrations/{id}`.
  - One pack identifier.
- **Supersedes in part:** Charter ADR-0074's read-tree premise, and ADR-0088
  decision 2.
- **Qualifies:** ADR-0007 (REST stays the contract of record; hypermedia
  not compulsory), ADR-0021 (the generated client is a convenience, not a
  second authority), ADR-0019 and ADR-0011.
- **Minimal interim alternative.** #796 option 1: make the shadowed kinds
  unrepresentable on the templated read. It is acceptable only if the
  breaking minor is distant, because it keeps two addressing models.

**Counterarguments recorded.** (Opposed F7, F8, F9.)
- *The illustrative paths repeat the cause one level up.* If kinds become
  path segments directly under a pack, beside literal children such as
  `meta`, `doc` and `presets`, a future kind spelled like one of them
  collides. **Refinement:** name the common cause in the rationale: an
  open-vocabulary segment must not share a parent with literal segments,
  unless that vocabulary reserves those words. The candidate above keeps
  kinds under `artifacts/`, which has no literal siblings.
- *Forward reading of new kinds.* The generic item read is the only read
  that serves a kind a client did not know when it was generated. Removing
  it loses that for MCP and community consumers that discover kinds
  through `getKindTaxonomy`. Keeping a kind-agnostic envelope may be the
  "universal DTO" the commission rules out. The list read already takes a
  closed enum, so openness is inconsistent today. This is a question for
  the Architect (Q7).
- *`/meta` beside `getPack`.* `GET /packs/{id}` already returns metadata,
  while `PUT` on the same path takes an archive. A `/packs/{id}/meta` that
  repeats `getPack` would be a second address for one representation,
  which D4's own rule forbids. **Refinement:** use `/meta` only where the
  base resource has distinct substantive content. The commission already
  says it is "not a requirement".

## 4. Contradictions in existing records

**Wayfinder.** Nothing is contradicted outright. D1 to D4 consolidate
decided direction more than they reverse it. These records need
reconciliation (**Recommendation**; approval markers only on the
Architect's instruction):

| Record | Effect | Proposed reconciliation |
|---|---|---|
| [Open decisions](../../plans/open-decisions.md#the-contracts-core-adapts-to), "The contracts Core adapts to" | The Charter half is answered by D1; its recommendation (the second alternative) is overtaken | Done in this contribution: a **Decided** note recording D1 as relayed. The Events half stays open |
| [Open decisions](../../plans/open-decisions.md#provisioning-the-foundation-pack-and-product-composition), "Provisioning the foundation pack" | B5's instruction to review Charter ADR-0065 D3 is answered in direction by D3 | Done in this contribution: a **Decided** note recording D3 as relayed |
| [ADR-0004](../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md) (title word "intended") and [ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md) | Qualified by D1: Core adapts to the supported, published contract; the intended architecture steers Charter's remediation | A pointer note on each, only on the Architect's instruction (Q6) |
| [Charter domain](../../architecture/domain/charter-domain.md), "Authority and local copies": "The standing of the existing service as that contract is an open decision" | Overtaken by D1 | Amend after review; with the [glossary](../../context/glossary.md) row "Charter service" |
| [Charter domain](../../architecture/domain/charter-domain.md), the open cardinality of activations; DA-22 | Under D2, cardinality is the consumer's binding | Amend after review, pointing to KD7 |
| [Contextual governance](../../architecture/domain/contextual-governance.md), "Establishing what applies" and "Rules of combination" | The rule stands; its carrier changes | After Q3: say where the rule is carried, and that pack origin is not a layer |
| [Charter domain](../../architecture/domain/charter-domain.md), "Evolution and applicability"; [strategic direction](../../plans/strategic-direction.md) "Governance is live" | In tension with journey 6 (section 5) | After Q4 |
| [Forward Bearings disposition](../../context/architect-disposition-2026-12-20-forward-bearings.md) §8, "protect read-only built-in packs against unintended modification" | The same day's D3 says a label must not determine mutability. §8's purpose stands; its wording names the label | A source record is not edited. This page records the reading: §8's purpose is release fidelity (section 3.3) |
| [Closeout of 14 December](../../context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout.md), Q5 | Consistent: "Registration, intellectual ownership, normative standing and mutability are distinct concerns"; the squad "may reconsider the underlying representation of pack levels" | None: D3 completes it |

**Charter** (evidence; Charter's to reconcile, referred through the
dispatcher):
- ADR-0065 D3, ADR-0048 d7, ADR-0053 d6 and d8, ADR-0059 D3 (D3).
- ADR-0074's read-tree premise and ADR-0088 decision 2 (D4).
- ADR-0007 and ADR-0021 qualified (D4).
- The glossary's "One active charter per project" (D2).
- `compose-packs.md` and the descriptors page where they state level
  rules.
- PR #818's premise (D3).

**Open Packs** (evidence):
- `docs/architecture/overview.md` and `docs/glossary/index.md` describe a
  built-in pack as one that "ships with the CLI".
- `scripts/ci/charter_service_check.py` places built-in packs as files and
  asserts that the offering's level equals the descriptor's.

## 5. Qualification through the representative journeys

Each lens judged the journeys from its own side. This is the synthesis.
"Today" means the released rc.6 and Charter main. "After" means after the
remediation in section 10.

| # | Journey | Today | After | What decides it |
|---|---|---|---|---|
| 1 | Register and apply published governance material to a project | Strained: `foundation` is refused (#773, Keystone K2), so org packs then fail `pack_dependency_unknown` | Coherent | D3. "Apply" remains strained by Keystone K1, a publisher's governing preset putting items in force; that is KD2's remainder, not decided here |
| 2 | Two activations using shared offerings | Coherent mechanically | Coherent, with a named risk | D2. No isolation within one service (Charter ADR-0087 decision 7); a replacement by one project's publisher reaches the other at once (opposed F4) |
| 3 | Different guidance for documentation and implementation work under one activation | Coherent in the contract | Coherent | D2. Depends on Open Packs authoring conditions against `activity`; no facet-discovery read |
| 4 | Discover a pack, inspect its metadata, retrieve an artefact | Strained: no `GET /packs`, a built-in pack has no metadata read, two pack identities | Coherent | D3 and D4 (contract F5, F6) |
| 5 | Retrieve effective governance from an independent consumer without Core | Strained: six kinds fail in generated clients; a mission type's standing only by paging; which activation to consult lives in Core's workspace pointer | Coherent for reading; finding the activation stays with KD7 | D4; KD7 open |
| 6 | Replace a read-only published offering by authorised provisioning without implicitly adopting its revision | Impossible | Depends on Q4 | Conflicts with **Decided** "Governance is live" ([interview of 1 December](../../context/architect-interview-2026-12-01.md), Q5; realised in Charter ADR-0085: an update "applies at once, unless the active charter pins a version", **Verified**), and pins are not yet honoured (Keystone K16) |
| 7 | Consume a newly published Charter contract without compensatory domain machinery in Core | Strained: Core pages, calls both consultation reads and avoids the generic read | Coherent | D1 with the interim rule (section 3.1); D4's remediation retires each compensation |

Journey 6 is the one consequential conflict. "Availability is not
adoption" was agreed for *selection*. Under live governance, a new
revision of an adopted pack is available and in force together for every
unpinned activation. Journey 6 holds only if one of these is true:
- "availability is not adoption" extends to revisions, which qualifies
  the Architect's answer that governance is live;
- or the journey is read as holding for pinned activations, which needs
  Charter to hold more than one revision of a pack (Keystone K16).

That is the Architect's judgement (Q4), not a Charter defect.

## 6. Consequences for Charter, Core and Open Packs

**Charter** (all candidate, all Charter's under ADR-0006, none a 4.0.0
prerequisite):
- One breaking 0.x minor for addressing (D4):
  - the addressing invariant;
  - #796 widened to all twelve collisions;
  - the mission-keyed consultation read retired (#784 redirected);
  - `/packs/{id}` for every pack;
  - one pack identifier;
  - compatibility rules in the contract (#133, #130, #724).

  KD15's removal of `excluding` fits the same minor.
- One superseding decision record for D3, in this order:
  - first the preset floor along lineage (G1) and precedence by explicit
    `overrides`;
  - then the removal of the level gates;
  - then the helper writes retired, or writability keyed on provenance
    (Q2). *Superseded by the disposition on Q2 of 20 December: the
    granular writes stay (section 21).*
- **PR #818: merged, kept, and to be decided with this research.** It is a
  correct fix on the carrier D3 retires, and it puts the level deeper into
  the write seam (`MutabilityCheck`). This page first recommended that it
  not land as written. It had already merged, on 20 December at
  `0ee331c3` (**Verified**), before that recommendation reached the
  Custodian Lab. The Operator's ruling, relayed by the Root Dispatcher from
  the Lab's dispatcher: keep #818 and decide it together with this
  research. The Operator confirmed this ruling as theirs in the landing
  session of #117 on 20 December. If the Architect accepts the direction, a follow-up retires
  the per-artifact helper writes and #818's level check (Q2). *Qualified
  by the disposition of 20 December: the helper writes stay (Q2), and
  #818's level check is transitional implementation (section 21).* #818's
  scenarios (24 of 102 red before the fix) stay as acceptance evidence,
  re-targeted at the chosen carrier. #818 is the Lab's.
- `Charter-Worktree` on every response, and the glossary's "One active
  charter per project", are questions for Charter under D2 and D4.

**Core** (evidence; nothing new for 4.0.0):
- The pinned rc.6 journey stands.
- Core reads `pack_level` only in its local engine and its vendoring code,
  which Saving Grace retires. No service-client path depends on the
  `level` field (provisioning F13), so D3 asks nothing of Core.
- Under D1's interim rule (section 3.1), Core's mission-type paging and
  dual consultation calls are recorded adaptations. They retire when
  Charter's breaking minor is released and Core re-pins.
- The narrow trust signal in the skill-prefix reservation leaves with the
  local engine (opposed F5).

**Open Packs** (evidence):
- Once Charter stops reading the level, register the built-in packs like
  any other, and retire the place-as-files route and its level-equality
  assertion.
- Keep `pack_level` only as a descriptive label until a later major
  version. Remove it from `pack.yaml` only after Charter stops reading it.
- If Open Packs wants foundational packs never to depend on opt-in packs,
  check that in its own CI.
- Author applicability conditions against the `activity` facet, so that
  journey 3 is useful.

## 7. Candidates for machinery retirement

Each is a removal. None needs a replacement beyond the two carrier changes
in section 3.3.

| Candidate | Lens | Condition |
|---|---|---|
| Built-in refusal on registration and on uninstall; "a replace keeps the level"; the `ORG` default | Provisioning F1, F2 | After the carriers change |
| `getPack`'s 404 for a built-in pack | Contract F5 | With D4's minor |
| Level-based cross-level replacement and the `PackLevel` rank | Provisioning F4; domain F1 | After Q1 |
| The `pack_level_violation` dependency rule | Provisioning F5 | None |
| `LevelRules`, `OrgFragmentRules` (re-keyed on content or dropped) and the pack-doctor level suffix | Provisioning F9 | None |
| Level as an ordering key | Provisioning F8 | A changelog line for prompt order |
| `PackRegistration.level` and the required `pack_level` beside `depends_on`; the `level` readback fields | Provisioning F10 | Under Charter ADR-0022's breaking-change rule |
| #818's `ReadOnlyLevel` (merged) | Provisioning F3; opposed F6 | In the follow-up, if the direction is accepted (Q2); its scenarios kept |
| ~~The per-artifact and per-relationship helper writes and the artifact `DELETE`~~ Withdrawn: the writes stay (disposition on Q2, section 21); only operations with no genuine capability may go | Provisioning F11; Keystone K3 | Q2, answered |
| The six pack-scope literal GETs; the templated item reads at their present position, with their unreachable refusal text | Contract F1 | D4's minor |
| `getEffectiveActionContext` | Contract F3; Keystone K7 | D4's minor |
| The duplicate unpaged per-kind lists | Contract F7 | D4's minor |
| Hand-kept `SERVED` and `LITERAL_ITEM_KINDS` | Contract; Keystone K10 | Derived from the kernel |
| Compatibility rules in generator flags | Opposed F10; Keystone K6 | Moved into the contract |
| In Core, after re-pinning: the mission-type paging and the dual consultation calls | Contract F2, F3 | After Charter's release |
| In Open Packs: the place-as-files route for built-in packs | Provisioning F12 | After Charter registers them |

## 8. Genuine missing capabilities or guarantees

None of these needs a new subsystem.

- **G1. The preset floor along lineage.** It is a correction to an
  existing rule. Without it, removing levels opens a silent-relaxation
  path (**Verified**).
- **G2. Release fidelity as a stated invariant.** What is served under a
  pack id and version is what was registered for it. It becomes true by
  construction if the helper writes are retired; otherwise it needs one
  rule keyed on provenance at the existing `MutabilityCheck` seam.
- **A per-item standing read for every kind** under an activation. Its
  absence is the cause of Core's paging.
- **A canonical read for every pack.**
- **A stated carrier for the organisational guarantee** once levels go
  (section 3.2, Q3). It is a statement, not machinery.
- **Several revisions of a pack held at once**, only if Q4 keeps journey
  6 as written.
- **Forward reading of kinds a client does not know**, only if Q7 keeps
  it.

**Corrections for Keystone** (#822, through the dispatcher, Keystone's to
fold):
- K19 treats Charter's mutability levels (ADR-0012, ADR-0063) as if they
  were pack levels. The guarantee that the level carries is narrower: the
  preset floor and cross-level precedence.
- K3's disposition "the fix should not wait for D3: under either option,
  piecemeal writes to a built-in-level pack stay refused" is overtaken by
  D3 of 20 December.
- K4's "twelve" is right for GET. Four more PUT-only overlaps exist.

## 9. Questions requiring architectural judgement

For the Architect, in the order they unblock Charter. None is a 4.0.0
gate.

1. **Q1 (D3).** Once the pack level decides nothing, what carries
   precedence and the preset floor?
   - The squad recommends explicit `overrides` only, with unsettled
     contests refused, and the floor tightening along lineage.
   - Alternatives: dependency order, or an order stated in the activation.
   - Who may declare a settling `overrides`? The "distribution pack"
     (Charter ADR-0048) is defined per level today.

   > **Disposition of 20 December** ([Q1 to Q4](../../context/architect-disposition-2026-12-20-keystone-q1-q4.md), as relayed): **answered**: dependency-chain specificity (section 21).
2. **Q2 (D3).** May the per-artifact helper writes be retired, so that
   whole-pack registration is the only way content changes?
   - If a supported journey needs piecemeal edits, is writability then
     keyed on provenance?
   - Is #773 option (b), a digest-bearing source, wanted for any pack
     registered as a released offering?

   > **Disposition of 20 December** ([Q1 to Q4](../../context/architect-disposition-2026-12-20-keystone-q1-q4.md), as relayed): **answered**: no to retirement; the revision and digest detail of #773 is evaluated against Q2 (section 21).
3. **Q3 (D2 with D3).** Is the rule "a project cannot silently relax an
   organisational obligation" satisfied by two carriers?
   - Within an arrangement: declared locks.
   - Between contexts: authority over who may compose an activation,
     exercised outside Charter.

   If so, may Wayfinder record that?

   > **Disposition of 20 December** ([Q1 to Q4](../../context/architect-disposition-2026-12-20-keystone-q1-q4.md), as relayed): **answered in substance**: Charter honours declared integrity and selection within an activation; authority over the activation is a separate concern (section 21). The sub-question "may Wayfinder record that?" is **not answered** by the disposition and stays **open**.
4. **Q4 (journey 6).** Does "availability is not adoption" extend to
   revisions of an adopted pack, qualifying "governance is live"? Or does
   journey 6 hold only for pinned activations, which needs several
   revisions held?

   > **Disposition of 20 December** ([Q1 to Q4](../../context/architect-disposition-2026-12-20-keystone-q1-q4.md), as relayed): **answered**: availability is not adoption for revisions too, with consumer-selected automatic adoption (section 21).
5. **Q5 (D1).** Is a narrowly scoped, recorded adaptation in Core,
   permitted while a Charter fix is unreleased, consistent with D1?
   - It is linked to the Charter issue.
   - It is retired with the release.

   Is "compensatory machinery" as defined in section 3.1 the intended
   reading?

   > **Disposition of 20 December** ([Q1 to Q4](../../context/architect-disposition-2026-12-20-keystone-q1-q4.md), as relayed): **pending architectural confirmation**; a proposal, not a ruling (section 21).
6. **Q6 (D1).** May ADR-0004 and ADR-0006 carry a pointer note to D1? An
   approval marker or a note on an accepted record needs the Architect's
   instruction.
7. **Q7 (D4).** Is a minimal, kind-agnostic envelope, at a non-overlapping
   address, a "universal DTO"? The envelope holds an id, kind, revision,
   links and an opaque body. Or do consumers learn of a new kind only
   through a new contract release?
8. **Q8 (D3 and KD12).** Does D3 settle the pack-level half of KD12, so
   that "highest level wins" is gone? Whole-artifact override stays open
   under KD12.

**Referred to component owners, not the Architect:**
- `Charter-Worktree` (Charter);
- the glossary cardinality (Charter);
- per-kind literal against templated item addresses (Charter, within the
  invariant);
- whether step views are sub-resources or consultations (Charter);
- version discipline under one `pack_version` (Open Packs, Keystone K18).

## 10. Proposed reconciliation sequence

Grounded in Keystone's sequence (section 10 of the research source) and in
work already in flight. No new undertaking is proposed. Nothing here is a
4.0.0 gate. Every step needs its owner's own authorisation; this page
commissions none.

**Phase 0: now, no implementation.**
- The Architect reviews this contribution and answers Q1 to Q4. Q5 to Q8
  can follow.
- #818 has merged and is kept, to be decided with this research (the
  Operator's ruling, relayed). Its scenarios stay as acceptance evidence.
- Keystone folds the corrections of section 8.
- Wayfinder amends the reference pages of section 4 after review.

**Phase 1: the 4.0.0 qualification, unchanged.**
- Core pins rc.6 by digest, and Saving Grace proceeds.
- The foundation pack enters by the documented manual journey that the
  [Forward Bearings disposition](../../context/architect-disposition-2026-12-20-forward-bearings.md)
  of 20 December accepts.
- Charter answers defects only.
- Core's existing routings are recorded as interim adaptations under Q5.

**Phase 2: Charter, one breaking 0.x minor** (Keystone's phase 2).
- **Entry:** Q7 answered, and the A2 pin fixed.
- **Content:**
  - the D4 addressing invariant and #796 widened;
  - #784 redirected and the mission-keyed read retired;
  - `/packs/{id}` for every pack and one pack identifier;
  - #133, then #130, and #724;
  - KD15.

**Phase 3: Charter, the D3 decision record.** This may share phase 2's
minor if ready.
- **Entry:** Q1 and Q2 answered.
- **Order:**
  1. G1 and precedence by `overrides`;
  2. the level gates removed;
  3. the helper writes retired, with #818's level check (or G2 by
     provenance); *superseded by Q2 of 20 December: the writes stay, and
     #818's level check is transitional (section 21);*
  4. #773 closed by the new record;
  5. Open Packs registers its built-in packs and drops the place-as-files
     route.

  The internal consolidation of #636 absorbs the level-keyed copies
  (Keystone phase 3).

**Phase 4: the first final release** (Keystone's phase 4).
- Core re-pins and retires its interim adaptations (journey 7).

**Phase 5: after Core 4.0.0.**
- Several revisions held, if Q4 asks for it.
- KD7 settles where the project's binding to an activation lives
  (journey 5).
- An organisational capability, when one is commissioned, revisits Q3.

## 11. Disposition of the squad's findings

Every finding is accepted, changed or deferred (`procedure:adversarial-squad-deployment`).
**A**: accepted into the synthesis. **C**: accepted with a change, said
where. **Q**: became a question for the Architect. **R**: referred to a
component owner. **D**: deferred, with the condition.

| Lens | Findings |
|---|---|
| Domain (architect-alphonso) | F1 C (adjudicated with opposed F1: precedence removed, floor changed first, §3.3). F2 Q3. F3 A (§2; register note added). F4 A (§3.1). F5 A, KD7 not decided (§3.2). F6 Q8. F7 Q4. F8 A, remedy to Open Packs. F9 A. F10 A (§3.4; the candidate keeps Pack and Activation as the roots). F11 A. F12 A |
| Contract (paula-patterns) | F1 A (**Verified**; the "twelve" refined to twelve GET plus four PUT-only). F2 A (§3.1, §8). F3 A. F4 R (Charter). F5 A (**Verified**). F6 R (Charter). F7 A (§7). F8 R for `Charter-Worktree`; facet discovery D, until journey 3 shows a need beyond authored conditions. F9 C, combined with opposed F9 |
| Provisioning (java-jenny) | F1, F2 A. F3 C: #818 had merged; kept and decided with this research, per the Operator's ruling (§6). F4 C (with opposed F1). F5 A. F6 A, keep. F7 A as G1 (**Verified**). F8 A. F9 A. F10 A. F11 Q2 and G2. F12 A, the file-name limit stated. F13 A |
| Opposed (reviewer-renata) | F1 Q1 and G1. F2 Q3. F3 Q4 (**Verified**, ADR-0085). F4 A, risk named. F5 A, risk named, the open decision unchanged. F6 Q2. F7 C, the refinement adopted (§3.4). F8 Q7. F9 C (§3.4). F10 Q5. F11 A (§3.2) |

**Divergences.** On D3's precedence, the domain lens said remove and the
opposed lens said replace first. They were adjudicated from the source in
section 3.3: remove precedence, change the floor. On journey 6, the
provisioning lens found it coherent with its R1. The domain lens found it
strained, and the opposed lens impossible. ADR-0085 decides the matter
(**Verified**), so it became Q4. The other lenses converged, from distinct
evidence.

## 12. Method, limits and evidence

**Unit of work.** A research Op, as the commission names. It needed no
Mission: there are no work packages, no implementation and no hand-over.
Orientation followed Open Packs' foundation procedure
`orient-on-entering-work` (`open-packs@71814e0`) in proportion to the
work.

**The squad.** Four delegates, run in parallel
(`procedure:adversarial-squad-deployment`). Each loaded its profile with
`spec-kitty agent profile show` and `spec-kitty charter context` under
Spec Kitty 4.0.0rc9, and said what it applied.

| Lens | Profile | Report |
|---|---|---|
| Domain architecture | architect-alphonso | [evidence/squad-domain.md](./evidence/squad-domain.md) |
| Contract and consumer architecture | paula-patterns | [evidence/squad-contract.md](./evidence/squad-contract.md) |
| Provisioning and information stewardship | java-jenny | [evidence/squad-provisioning.md](./evidence/squad-provisioning.md) |
| Opposed review | reviewer-renata, in an explicitly adversarial mode | [evidence/squad-opposed.md](./evidence/squad-opposed.md) |

**Brief.** One shared written brief named the question, the sources, the
constraints and the commission. It gave no draft conclusions. The
commission text was given to each delegate in full.

**Checked first-hand by this session.**
- The twelve collisions, plus four PUT-only overlaps, against the contract
  on Charter main.
- `getPack`'s 404 for a built-in pack.
- ADR-0053 d6's "project over org over built-in".
- ADR-0087's `offering:publish` table and decision 7.
- `LayerMerge.copiesInForceAtEachLevel` (G1).
- ADR-0085's live default and its pin.
- The Decided text of
  [contextual governance](../../architecture/domain/contextual-governance.md).
- The text of Charter #773, #796, #818, #822 and #823.

**Limits.**
- The delegates share this session's model family and one brief, so
  their agreement is weaker evidence than agreement between unrelated
  reviewers.
- The commission asks that a review not be discounted for that reason
  alone. Each consequential claim above was checked at source where it is
  marked **Verified**. Otherwise it rests on the lens that made it.
- No generated client was run. The decode failures rest on #796 and on
  Keystone's checks.
- Nothing was run against a live service.
- The provisioning lens's Open Packs override check is by file name, not
  by URN.
- No reviewer checked this synthesis after it was written. The landing
  review is the first.

**Coordination.**
- The findings for Keystone (section 8) and for the Lab (#818, section 6)
  go through the Cloud Kitty Root Dispatcher. No Charter repository or
  pull request was edited.
- Clockwork's reconciliation with Keystone bears on KD7 and KD8, not on
  D1 to D4. Nothing here changes it.
- Nothing here bears on Saving Grace's lane, beyond confirming that Core's
  `pack_level` reads are in the code it retires.

## Part II. D5 to D9: the Keystone × Clockwork extension

> [!NOTE]
> **Added later on 20 December 2026**, under Spec Kitty Op
> `01MAAKJX7PWA7DMDH1NE9BSA1Y` (architect-alphonso). The Operator's
> [commission](../../context/architect-commission-2026-12-20-keystone-clockwork.md),
> as relayed, extends this squad to D5 to D9 of the Operator and
> [the Architect's delegate] handover, recorded on its own by the Custodian Lab's session as
> [Operation Keystone × Clockwork: the Operator's dispositions and design handover](../../context/architect-handover-2026-12-20-keystone-clockwork.md)
> (SHA-256 `6704215e…d3ad`; the recording session of this research
> checked the staged file it was made from against that hash).
> Part I is kept as written; section 18 says what Part II changes
> in it. The labels are Part I's.

**Pinned revisions, Part II.**
- Wayfinder `6a0f91b` (main after Clockwork's #103, #109, #110 and #118).
- Charter `888043014`, and main `c1aa2a3bd` where cited.
- ADR-0092 on branch `kitty/mission-requirement-kinds-01MAAC7F` at
  `e579991e6`; it is not on Charter main.
- Open Packs `7965ea64`.
- Core `754771487d`.

**What the handover says of its own standing.** D1 to D9 are "Direct
Operator-agreed architectural direction". Its sections 4 (Clockwork
evidence) and 5 (methodological entanglement and the Agentic Reasoning
Scaffold) are research interpretations, and its diagrams illustrate. The
handover restates D1 to D4 in its own words. Part I was written against
the earlier relay, and nothing in the restatement changes its findings.

## 13. Short answer for D5 to D9

**No lens recommends reconsidering any of D5 to D9.**
- **Accepted:** D5, D6 and D9, each with a small refinement.
- **Need refining:** D7 and D8.
- **D1 to D9 together cohere** with Wayfinder's intended architecture.
  The risk that remains is vocabulary that still carries the incumbent
  method, not a conflict over who is responsible for what.

- **D5 (relationship identity)** is mostly deletion.
  - Charter enforces the structural one-per-pair rule nowhere.
  - Its graph walks already cope with several edges between the same
    artefacts, and with cycles.
  - The one live harm is the relationship write. It "replaced the one
    already registered in its slot, the same unordered pair and pair
    class" (**Verified**, Charter's contract), so a different proposition
    is silently overwritten.
  - Refinement: identity is the relationship's full authored content.
- **D6 (statement-level force)** is already largely realised.
  - Charter's contract keeps the author's stated force (`enforcement`)
    apart from established authority (`required`, `state`).
  - Two of Charter's descriptions still present the author's token as how
    strictly an item binds. That is wording, not machinery.
- **D7 (unavailable governance)** answers ADR-0007's D-3a in behaviour,
  per operation, and answers Wayfinder #83. Two refinements:
  - "A recorded definition may permit progression without a fresh call"
    must not turn into the governance cache ADR-0007 forbids.
  - With the connection kept in each consumer's own configuration, two
    consumers can point one project at different activations.

  Two existing records conflict with D7, both **Verified**:
  - Core's pointer key `on_unavailable: report` grants exactly the
    exemption D7 rules out;
  - Charter's required `Charter-Worktree` header contradicts Charter's own
    ADR-0086.
- **D8 (definition-driven execution)** is the most consequential, and it
  is consistent with Wayfinder.
  - Roadmap §8 already records a future undertaking that must show
    "materially different lifecycles". The proposed ADR-0008 and Charter
    ADR-0089 already decide its Work Package half.
  - D8 widens that to the whole undertaking definition.
  - The decisive gaps are in Charter's contract, not in Core.
    - It carries steps, a lifecycle kind and guards.
    - It carries no Mission-level transitions, no actions and no declared
      terminal outcomes (**Verified**).
    - It does carry CLI commands and a software-specific
      `requires_substantive_spec` (**Verified**).
    - So a research loop cannot be expressed, and today an executor can
      only learn behaviour from step names.
  - The strongest counterexample is Charter's guard schema. It fixes a
    closed list of built-in guards, including `review-approved` and
    `spec-kitty-pre-review` (**Verified**), so every executor would have
    to implement Spec Kitty's review.
- **D9 (project-authored governance)** is already possible by ordinary
  registration. Charter's contract scenarios register a project pack.
  #452's acceptance criteria target the retired synthesiser.
- **The handover's §5 research reading** holds at contract level, not
  only in content. It needs a falsifiable test.
  - Under that test, Charter ADR-0092's single ID format mostly keeps a
    real guarantee: references a generic executor can parse.
  - Its `gated` coverage, which presumes planned Work Packages, is the
    part to reconcile.

None of this is a 4.0.0 gate. Core's surviving machinery was not assessed
(section 17).

## 14. Findings by decision

### 14.1 D5: relationship identity and cardinality

**Where the rule lives** (provisioning lens, Facts):
- Charter's `Relationship` equality is keyed on an unordered pair plus a
  "pair class", with copies in `sameSlot`, `stored()`,
  `GraphRules.tensions` and `DoctrineGraph.merge`, which only a test
  calls.
- ADR-0027 D1, ADR-0028 D3, ADR-0036 §4 and ADR-0045 state it.
- `RelationRow.heldAs` exposes it.
- `GraphRules` has no cardinality rule (Keystone K9, confirmed).
- Open Packs' curation dropped 39 reverse and 17 same-direction edges to
  satisfy it, and its `test_graph_edge_identity.py` copies it.
- A live case from the same day (**Verified**). Landing Open Packs #425,
  the lander left out two proposed `suggests` edges:
  `rehydrate-an-undertaking` → `orient-on-entering-work`, and
  `orient-on-entering-work` → `tactic:op-or-mission-selection`. The reverse
  edges already exist, and
  `test_no_new_pair_has_edges_in_both_directions` refuses the pair.
  The commit records: "ADR-0027 keeps one edge per pair"
  (`open-packs@050cbc6d`, item B; relayed by the Root Dispatcher from the
  Open Packs lander). If D5 is adopted, that test and ADR-0027's rule are
  the mechanism in conflict, and the two edges are candidates to restore.

**What stays, by meaning:**
- tension symmetry;
- the single `enhances` edge of a step enhancement;
- the acyclicity rules already stated per relation (`specializes_from`,
  `overrides`, `enhances`).

The walks (`ActionContextWalk`, `Reachability`, `EdgeIndex`) need no
change. The Operator's qualification ("if … graph walking extremely
difficult") does not arise.

**Refinements (Recommendation).**
- A "genuine duplicate" is the same full authored content: source,
  relation, target, condition and reason. Charter's round-trip comparator
  (`MeaningComparator`) already computes that.
- Today the walk keeps the `when` and the reason of only one edge per
  pair (opposed F1). Under D5 an effective read should keep each
  proposition's own condition and provenance.
- Op `01MA6DP2`'s "one per direction" recommendation is superseded by D5.
- Retiring the per-artifact helper writes (Part I, Q2) also removes the
  need to re-specify the relationship write contract. *Superseded: the
  writes stay under the disposition on Q2 of 20 December, so the
  relationship write contract is re-specified under D5 (section 21).*

### 14.2 D6: statement-level normative force

**Coherent** (domain, contract and provisioning lenses). Charter already
keeps three things apart, per artefact:
- the author's intent (`enforcement`);
- established authority (`required`, selection, `state`);
- applicability.

That is what D6 asks for. #516's five-value taxonomy is deferred, with a
reopening condition: a concrete consumer journey.

**Refinements (Recommendation).**
- Keep the one rule already in force, that an answer says whose decision
  a force is. An author's token must never read as the adopter's
  decision (domain F8).
- Reword `Directive.enforcement` and `DirectiveRegistration`: today they
  say the token is how strictly an item binds (opposed F3).
- The word `required` carries both senses; cross-reference the two.
- Under D6, the preset must-have floor of Part I binds only through
  adoption. This amends Part I's Q1 (section 18).

### 14.3 D7: provider discovery and unavailable governance

**Coherent** (contract lens).
- D7 keeps D-3's three outcomes and splits the unavailable case into
  "refuse that operation" and "remain usable".
- That answers D-3a per operation, with no project-level policy yet.
- It answers #83 ("who owns the policy?"): no one yet; richer
  continuation is deferred.
- The contract needs no pointer or unavailability schema.
- It also settles Part I's open dependency on KD7. The "unambiguous
  provider" guarantee sits in each consumer's own configuration.

**Conflicts with existing records (Verified; the owners' to resolve):**
- Core main's `governance_provider.py` carries `on_unavailable: refuse |
  report`. Under `report`, "an operation that hands work to a performer
  continues" with a stated gap. D7: a pointer "does not intrinsically
  authorise a governance exemption". That is Core's and Saving Grace's
  to decide, not this squad's.
- Charter's `Charter-Worktree` header is required on every response,
  while Charter ADR-0086 says "Nothing in the service or its contract may
  assume" a service per worktree. Part I's open question on this header
  is now answered in direction: it is Charter's to retire or redefine.

**Refinements (opposed F5, F6).**
- "If no applicable obligation requires one" cannot be judged during an
  outage without treating the recorded definition as current governance.
  ADR-0007 forbids that cache. The definition should declare which steps
  consume current guidance (Q15).
- Two consumers configured differently can point one project at
  different activations. That is accepted as a named risk; D7 rules out a
  universal pointer schema.

### 14.4 D8: definition-driven undertaking execution

**What Wayfinder already intends** (execution and domain lenses; Facts):
- Roadmap §8 is **Decided**: a future undertaking, sequenced with Saving
  Grace, whose "qualification must demonstrate materially different
  lifecycles".
- The proposed ADR-0008 and the 17 December rulings decide the Work
  Package half: executable definitions, coordination decides
  transitions, Events records them.
- Charter ADR-0089 (accepted 18 December) carries a lifecycle reference,
  `work_package_moves`, `completes_when` and guards on transitions,
  though not yet in its schema.

D8 is an extension of that, not a contradiction.

**Candidate minimum definition semantics.** The execution lens tested
three journeys against Charter's published schema:
- software development, with rework;
- architectural research, with a loop back for more evidence;
- retirement, with an external guard and an irreversible step.

| Element | Needed for | Must not include | In Charter's contract today |
|---|---|---|---|
| Definition identity (id, revision) | Work in flight keeps its definition; facts reference it | A cache of current governance | Pack id and version; the digest is the consumer's |
| Steps (purpose, role, inputs, outputs) | All three | Behaviour keyed on a step id; tool commands as the practice | Carried, with `substeps.command` and `path_conventions` |
| Progression (moves, back-edges, dependencies) | Rework; research's loop; retirement's ordering | Schedules, retries, a universal stage list | **Not carried**: list order only |
| Lifecycle (open states, transitions, terminal states with an outcome) | All three | A global lane list; a `force` bypass | Lifecycle kind carried; terminal outcome not; the Mission's lifecycle reference decided, not built |
| Guards (named condition, configuration, policy when indeterminate) | Review approved; challenge answered; replacement qualified | The implementation; an expression language; Events evaluating them | Carried, with a closed built-in list that is method-specific |
| Actions (a named capability request) | A workspace; a performer brief; an attributed external act | Arbitrary code; a workflow script | **Not carried**; the step-name binding stands in |
| Completion (a step's condition; the undertaking's ending) | All WPs done; "sufficient" is a judgement; retired or withdrawn | Ending treated as fulfilment; numerical thresholds | `completes_when` decided, not built; `requires_substantive_spec` |

Every element above is **Candidate**: a minimum as a ceiling, not a
platform. The read-off:
- Charter's contract today carries enough for the software Work Package
  half.
- It cannot express research's loop, or retirement's external guard and
  irreversible action.
- The gaps are Charter's to correct, which is D1 applied.
- Open Packs owns the remedy for research: its research mission type is
  authored as the software pipeline, linear and with
  `requires_substantive_spec: true` (**Verified**).

**Refinements (Recommendation).**
1. **Scope.**
   - The FSM direction concerns Core's realisation.
   - Coordination stays mechanism-neutral, as
     [operational coordination](../../architecture/domain/operational-coordination.md)
     ("required for none") already decides.
   - An undertaking definition is optional: a Governed Operation still
     needs none.
   - Read "where an undertaking is coordinated through a supplied
     definition, Core interprets it" (Q9).
2. **Several instances.** One definition yields a Mission-level
   progression and one instance per Work Package (Charter ADR-0089
   decision 3). "FSM loop" undersells that, but it is a matter of wording
   only.
3. **Completion is the arrangement's ending.** Fulfilment of the
   Objective stays with whoever is accountable for it (I-01) (Q10).
4. **Guards bind the arrangement that runs the definition.** They are
   governance only where established. Whether the closed built-in guard
   list belongs in Charter's contract or is a capability each executor
   declares is a question (Q11).
5. **Actions name capabilities, never code**, until pack-supplied code
   is decided (#157; open-decisions "pack-supplied executable code")
   (Q13).
6. **Roadmap §8's "Engineering capital to keep"** reads as guarantees to
   keep: recorded-definition continuity and lifecycle-neutral record
   integrity. It does not read as code to keep (Q12).
7. **Legality audit after the fact** needs definitions retrievable by
   revision. That is the same gap as Part I's journey 6 and Keystone K16
   (opposed F9).

**Events under D8** (execution lens, from ADR-0008 and the direction of
18 December).
- *Must:* record attributable progression facts, with open state ids and
  a reference to the definition revision; keep record integrity and its
  own continuity semantics; record an override as an attributed decision;
  supply facts to projections.
- *Must not:* hold an edge table (it holds one today, per Clockwork);
  evaluate guards; consult Charter; own a lane vocabulary; be mandatory.
- **A usable test:** a rule that would change when the definition
  changes is legality, not continuity.

**Higher-level coordination.** The dispatcher, one session per
undertaking and the per-repository landers already carry decomposition,
sequencing, referral and landing with existing instruments (Living
Blueprint; ADR-0009, accepted). D8's executor runs one undertaking's
definition, and coordination across undertakings is another
responsibility. No orchestration service follows. Stable reasoning paths
go first to Open Packs procedures.

### 14.5 D9: project-authored governance

**Coherent.**
- Charter's contract scenarios already register a project-level pack
  through ordinary registration (journey-11, provisioning lens).
- ADR-0007 condition 4 ("A route for a project's own governance material
  into Charter … Not met") rests on a synthesiser's output that D9 does
  not require.
- #452's acceptance criteria target that synthesiser.

**Recommendation.**
- The Architect may record condition 4 as met by ordinary registration,
  once a hand-authored pack is registered and activated within the
  existing governed journey "where practicable". That is no new gate
  (Q16).
- Reframe or close #452.
- **Named risk:** existing projects' local material is migrated by hand
  (opposed F10). D9 rules out automated legacy migration as a
  prerequisite.

### 14.6 The handover's §5: methodological entanglement, and ADR-0092

**Accepted as a lens, with a test** (opposed F11): a constraint is
entanglement if it holds only for one way of working and nothing in the
intended semantics needs it. Under that test, the evidence is in the
contract, not only in content:
- `substeps.command` carries `spec-kitty` CLI commands;
- `requires_substantive_spec` is a required field;
- `path_conventions.tests` presumes code;
- the built-in guard list includes review semantics;
- the research mission type copies the software pipeline;
- RC9 falls back to `software-dev-default`.

All of this is evidence, and interpretation where marked in the reports.
Wayfinder's own domain pages are largely free of it. The exception is
"lane", which is used both for a lifecycle state and for a grouping of
Work Packages (domain F15).

**ADR-0092 (requirement kinds; accepted on 20 December, as relayed; on a
Charter branch).** The Operator ruled that it proceeds, flagged for
reconciliation against §5.
- *What it keeps:*
  - it moves type-blind requirement kinds out of Core into the
    definition;
  - "absent means none";
  - references a generic executor can parse.

  That is §5's "traceability and meaningful references".
- *What is residual prescription:*
  - one universal `PREFIX-digits` format, which presumes enumerable
    atomic requirements;
  - `coverage: gated`, which presumes planning into Work Packages.
- *Reconciliation without reopening it:*
  - Wayfinder records the reading that the format is the syntax for
    types that declare requirement kinds. It is not a requirement that
    any undertaking carries numbered requirements.
  - The journey-semantics undertaking (section 17, U1) tests research and
    documentation with no requirement kinds.
  - Any other reference form follows as an additive Charter decision, on
    evidence.

## 15. Records requiring qualification or supersession (D5 to D9)

**Wayfinder** (**Recommendation**; changes only after review, and any
approval marker on the Architect's instruction):

| Record | Proposed treatment |
|---|---|
| [ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md) §3, D-3a and "Not decided here" | D-3a answered in behaviour by D7, per operation; a pointer note that the recorded-definition permission is bounded by I-1 |
| ADR-0007, release condition 4 | Recorded as met by ordinary registration once qualified (Q16) |
| [ADR-0008](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md) (Proposed) | Extended for D8, or D8 recorded apart: the Architect's choice; its standing is KD11, open (Q17) |
| [Roadmap](../../plans/roadmap.md) §8 | Scope widened to undertaking execution; "engineering capital" read as guarantees; "with Saving Grace" read as after it; no longer called "R-1" where that collides with the roadmap's R-1 (Q12) |
| [Open decisions](../../plans/open-decisions.md): "ADR-0007's undecided list", "Statement-level normative force", "The vocabulary of intellectual relationships", "Establishment by interview and synthesis", "Recipes and binding governance in Charter" | Notes for D7, D6, D5 (identity settled, vocabulary still open), D9 and guards respectively, citing the handover's source record |
| [Operational coordination](../../architecture/domain/operational-coordination.md), [candidate realisations](../../architecture/candidate-realisations.md) | Say that the state machine is agreed for Core's realisation, and stays a candidate for coordination generally |
| [Knowledge establishment and guidance](../../architecture/domain/knowledge-establishment-and-guidance.md), "Five normative concerns" | Add communicative purpose (D6) |
| [Glossary](../../context/glossary.md) | An entry for "undertaking definition"; "lane" disambiguated; "fulfilment" against D8's "completion" |
| Wayfinder #83 | Answerable by D7 after review |

**Charter, Open Packs and Core** (evidence; their owners decide; referred
through the dispatcher):
- **Charter:**
  - ADR-0027 D1 and D4, ADR-0028 D3, ADR-0036 §4, ADR-0045 and the
    relationship contract (D5);
  - ADR-0054's closed built-in guard list (D8);
  - the `enforcement` and `required` wording (D6);
  - ADR-0011 decision 2's `Charter-Worktree` against ADR-0086 (D7);
  - ADR-0050 and ADR-0089's unbuilt fields (D8);
  - ADR-0092's `gated` coverage (§5);
  - #808 rescoped to deletion, #516 deferred, #452 reframed or closed.
- **Open Packs:**
  - the pair test and curation ranking (D5);
  - the research mission type's software shape;
  - `substeps.command` and the path conventions (D8, §5).
- **Core:** `on_unavailable: report` (D7).

## 16. Questions requiring architectural judgement (D5 to D9)

They continue Part I's numbering. None is a 4.0.0 gate. Q9 to Q11 shape
the definition-semantics work most.

9. **Q9 (D8).** Is the FSM direction scoped to Core's realisation, with
   coordination left mechanism-neutral and an undertaking definition
   optional, so that a Governed Operation needs none?
10. **Q10 (D8).** Is "Completion" the arrangement's ending, with
    fulfilment of the Objective left to the accountable party?
    - Which minimal terminal outcomes are shared? For example: completed,
      abandoned, ended unfulfilled. This is Charter ADR-0089's Q3.
11. **Q11 (D8).** Do a definition's guards bind the arrangement that runs
    it, rather than act as governance unless established?
    - Is Charter's closed built-in guard list part of its contract, or a
      capability each executor declares?
12. **Q12 (D8).** Does D8's "do not presume preservation" supersede
    roadmap §8's "engineering capital to keep", read as guarantees?
    - Which register does the handover's "its R-1" mean? This session did
      not guess. The roadmap's R-1 is the release-gate ruling of
      14 December, and §8 has no R-1 of its own.
13. **Q13 (D8).** Do actions name capabilities, and never code, until
    pack-supplied code is decided?
14. **Q14 (D5).** Is relationship identity the full authored content,
    including its condition and reason?
    - Which relations are acyclic by meaning? Candidates: `requires` as a
      strict prerequisite, and `refines`.
    - Should an effective read list every suggester with its provenance?
15. **Q15 (D7).** Must a definition declare which steps consume current
    guidance, so that progression without a fresh call never relies on a
    governance cache?
16. **Q16 (D9).** May ADR-0007 condition 4 be recorded as met by ordinary
    registration, once a hand-authored pack is qualified within the
    existing journey?
17. **Q17 (D8 and KD11).** Is ADR-0008 extended for D8, or is D8 recorded
    apart? This depends on KD11 (stale and Proposed records), which is
    open and is not presumed here.

## 17. Recommended follow-up undertakings, and a sequence

Named, scoped and conditioned; **none is commissioned here**, none is a
4.0.0 gate, and each needs its owner's authorisation. They are merged
from the lenses so that nothing overlaps.

| | Undertaking | Owner | Entry condition | Scope, and what it is not |
|---|---|---|---|---|
| U0 | Wayfinder reconciliation | Wayfinder (an Op) | Architect review of this contribution | Section 15's Wayfinder rows and Part I's section 4. No new concepts |
| U1 | Journey-derived definition semantics | Wayfinder research (a Mission) | Q9 answered; Saving Grace's result available for its last step | Minimum semantics from contrasting journeys (software delivery, research, retirement, migration, documentation). Absorbs Clockwork's Q1, Charter ADR-0089's Q2 to Q4, ADR-0008's undecided list, the §5 audit and the ADR-0092 test. Reads Core only as recorded evidence. Not a workflow language |
| U2 | Executable definition reads and content | Charter (a Mission) and Open Packs | U1 reviewed; shares the breaking 0.x minor of Part I's phases 2 and 3 where possible | Mission-level transitions, actions as capability requests, terminal outcomes, ADR-0089's fields; the `Charter-Worktree` and force wording; relationship identity (D5); Open Packs authors research with its loop and one contrasting type. No guard execution in Charter |
| U3 | Assessment of Core's surviving capability | Core, with Clockwork | **Saving Grace complete**; U1 available | Retain, adapt, replace or retire, against U1's semantics. Not started before Saving Grace |
| U4 | Definition-driven execution and its qualification | Roadmap §8's undertaking | U2 released; U3 disposed | Software, research and retirement through one executor, with no special cases keyed on step ids; retire Events' edge table alongside |
| U5 | The Events progression record | Events | U1's needs for facts and definition references | Designed beside U2, realised with U4. Continuity, not legality |
| U6 | Higher-level coordination practice | Ongoing (ADR-0009) | None | Stable reasoning paths distilled into Open Packs procedures. No service |
| — | Charter relationship identity and Open Packs pair test | Charter, then Open Packs | Q14 answered; ordered with Part I's Q2 | One superseding Charter record, then deletions. Folds into U2 if timing allows |
| — | Issue hygiene: #808, #516, #452; Wayfinder #83 | Each owner | This contribution reviewed | Rescope, defer, reframe or close, each citing its disposition |
| — | D9's qualification run | The existing governed journey | None beyond the journey | A hand-authored project pack registered and activated. Folded in, not a new undertaking |

**Sequence.** U0, then U1 (with U6 throughout), then U2 with U5's design.
Then, once Saving Grace is complete, U3, and then U4 with U5. Part I's
phases 2 and 3 run in Charter beside U1 and U2. U1 assesses no machinery,
so the Architect may let it begin before Saving Grace ends; only its last
step needs Saving Grace's result.

## 18. What Part II changes in Part I

- **Q1 and the preset floor.** Under D6, the floor binds only through
  adoption and is attributed to its author (domain F9). Part I's G1 stays
  as the minimum correction, and Q1 should be read with this in mind.
- **KD7, journey 5 and Q3's carrier.** D7 places the binding of a project
  to an activation in each consumer's configuration. Part I's open
  dependency on KD7 is settled in direction.
- **`Charter-Worktree`**, a question for Charter in Part I, is now
  answered in direction by D7 and Charter ADR-0086.
- **Q2 (helper writes)** gains a second reason: retiring them also
  removes the relationship write contract D5 would otherwise re-specify.
  *Superseded by the disposition on Q2 (section 21).*
- **Charter #818** stays as section 6 records it.

## 19. Disposition of the second round's findings, and its method

**Method.** The same procedure as Part I, extended rather than repeated.
- The four first-round delegates were resumed with their earlier context
  and a second brief.
- One lens was added: execution and coordination, planner-priti.
- Each lens reloaded its profile.
- One shared brief forbade assessing Core's surviving machinery.
- Two lenses received a relayed input on ADR-0092.

**Checked first-hand by this session.**
- The handover's hash.
- The relationship write's "replaced the one already registered in its
  slot".
- The built-in guard list.
- The absence of transitions and actions from the mission-type schema,
  and the presence of `substeps.command` and `requires_substantive_spec`.
- The research mission type's `requires_substantive_spec: true`.
- `on_unavailable` in Core's `governance_provider.py` at `754771487d`.
- `Charter-Worktree` required, against ADR-0086's text.
- ADR-0092's absence from Charter main.

**Limits.** Part I's limits apply. In addition:
- No definition was run.
- The provisioning lens's count of dropped Open Packs edges is its own.
- The minimum semantics are a candidate drawn from three journeys, not
  from qualification.

| Lens | Report | Dispositions |
|---|---|---|
| Domain (architect-alphonso) | [round2-domain.md](./evidence/round2-domain.md) | F1 to F3 became Q9 to Q11. F4 became Q17. F5 became Q12. F6 and F12 adopted (§14.3). F8 and F9 adopted (§14.2, §18). F10 became Q16. F14 to F16 adopted into U0. The rest adopted |
| Contract (paula-patterns) | [round2-contract.md](./evidence/round2-contract.md) | C1 adopted (§14.3). C2 and C4 adopted and referred to Core and Charter (**Verified**). C6's gaps G1 to G4 adopted into U2 (**Verified**). C9 and C10 adopted (§14.2). C11 and C12 adopted (§14.5). Its questions 2 and 4 folded into U1 |
| Charter model (java-jenny) | [round2-provisioning.md](./evidence/round2-provisioning.md) | D5 findings adopted (§14.1, the upsert **Verified**). Q-D5a to Q-D5d became Q14. Q-D5e joined Part I's Q2. Q-D9 became Q16. Its follow-ups F-1 to F-3 merged into section 17 |
| Opposed (reviewer-renata) | [round2-opposed.md](./evidence/round2-opposed.md) | F1 changed and became Q14. F3 adopted (§14.2). F5 became Q15. F6 adopted as a named risk. F7 became Q11 (**Verified**). F9 adopted (§14.4). F10 adopted as a named risk. F11 and F12 adopted (§14.6). Its follow-up (c) folded into the governed journey |
| Execution (planner-priti) | [round2-execution.md](./evidence/round2-execution.md) | §A and §B adopted (§14.4; the schema gaps **Verified**). Q-E1 and Q-E3 became Q12. Q-E2 became Q9. Q-E4 became Q10. Q-E5 became Q13. §C and §D adopted. §E and §F adopted (§14.6). U0 to U6 merged into section 17 |

**Divergences.**
- On D7, the contract lens accepted it and the opposed lens refined it.
  The refinement is adopted as Q15, because the cache ADR-0007 forbids is
  **Decided**.
- On ADR-0092, the opposed lens found its format a guarantee and the
  execution lens found it a residual prescription. Both are kept: the
  syntax serves traceability, and its universality and `gated` coverage
  are what §14.6 reconciles.

## Part III. The dispositions on Q1 to Q4, reconciled

> [!NOTE]
> **Added on 20 December 2026**, under Spec Kitty Op
> `01MAASPYEZ7BYQSWXQ0TVXT8Z6` (architect-alphonso), after this page was
> merged.
> - **The handover.** The Operator and [the Architect's delegate] answered Part I's Q1 to Q4 in a
>   handover recorded as
>   [Operation Keystone: dispositions on Q1 to Q4](../../context/architect-disposition-2026-12-20-keystone-q1-q4.md),
>   as relayed: Q1 to Q4 "agreed", and Q5 "pending architectural
>   confirmation".
> - **Its section 8** asks Wayfinder to correct and qualify this
>   research. Part III does that.
> - **Earlier parts.** Parts I and II are kept, with short dated markers
>   where a recommendation is superseded or qualified.
> - **Method.** It reuses the existing research. Two lightweight lenses
>   checked the readings with consequences: an architectural lens
>   (architect-alphonso) and an opposed lens (reviewer-renata), with
>   reports under `evidence/`.
> - **Standing.** Nothing here is accepted, and Q5 to Q8 stay open.

**Pinned revisions, Part III.**
- Charter main `74a5c97`.
- Open Packs `7965ea6` (main).
- Wayfinder `30a00e3`.

## 20. What the dispositions say, in brief

Quoted from the source record; read it for the full text.

| | Disposition | In its words |
|---|---|---|
| **Q1** | Agreed | "Use ordinary dependency-chain specificity rather than a fixed hierarchy of pack classifications." A dependent's "permitted overrides take precedence"; "A dependent pack cannot acquire permission to override an artefact that an upstream pack has protected"; siblings with no ordering: "explicit resolution through existing composition or override mechanisms. Arbitrary load order should not decide the conflict" |
| **Q2** | Agreed | "Whole-pack registration is the default"; granular modification "must remain possible" for interactive authoring, governance editors, interview-assisted establishment, contextual refinement and hotfixes; "do not implement the recommendation to retire all per-artefact and per-relationship write operations"; "A locally modified pack should not misrepresent itself as an unchanged upstream release" |
| **Q3** | Agreed | "Recover and preserve the established integrity levels"; required presence (governing presets) kept apart from permitted modification; "Within an established activation, Charter honours declared integrity and selection constraints. Authority over establishing or changing the activation itself is a separate concern" |
| **Q4** | Agreed | "Availability does not imply adoption. This principle also applies to newly published revisions"; automatic adoption "appropriate for most ordinary consumer journeys"; "The consumer determines its update preference"; "An established automatic-update preference constitutes authorised adoption"; "Core should not acquire a second governance revision-management subsystem"; an adopted revision is not "permission to replace a running undertaking's FSM" |
| **Q5** | Pending | A proposal to tell consumer adaptations from compensatory machinery; "not yet a ruling or authorisation to introduce further adaptations" |

## 21. Recommendations superseded or qualified

| Where | Recommendation | Now |
|---|---|---|
| §3.3 refinement 1; §6; §10 phase 3; Q1 | Precedence by explicit `overrides` only, with the dependency order as an alternative | **Qualified by Q1.** Precedence follows dependency-chain specificity, subject to integrity. Explicit resolution is recommended for siblings no dependency orders |
| §3.3 refinement 2; §6; §7; §10 phase 3 step 3; Q2; §14.1; §18 | Retire the per-artifact and per-relationship helper writes ("removal first", R1) | **Superseded by Q2.** The writes stay. Only operations with no genuine capability may be retired. What stays from the research is release fidelity (G2), now read as Q2's "not misrepresent itself as an unchanged upstream release" (§22) |
| §3.3 refinement 3; §6 (#773) | #773 option (b) as a provenance requirement | **Qualified by Q2.** The revision and digest detail of #773 is evaluated against Q2's semantics, with no staging, publication or version-management system |
| §6, §10 (#818) | Retire #818's level check with the helper writes | **Qualified by Q2, Q3 and §8.6 of the handover.** The level check is transitional implementation, not a domain requirement. The helper writes stay. The opposed lens adds an order: retire the level check only together with the change that makes a locally modified pack visible on read (§22, D3) |
| §3.2; Q3 | The organisational guarantee carried by locks within an arrangement and by authority over its composition | **Answered by Q3**, in the same terms. Pack authors declare protections; Charter honours them within an activation; authority over the activation is separate and needs no organisational model in Charter |
| §3.3, G1 | The preset floor to tighten along lineage | **Kept, and consistent with Q3.** The handover's §8.3 asks to "Preserve the existing mutability policy and governing-preset mechanisms unless concrete evidence calls for further refinement". The architectural lens reads a union along the dependency chain as the reading that preserves existing behaviour, not a new rule (§22, D4) |
| §5 journey 6; Q4; §14.4 item 7 | Journey 6 conflicts with live governance; several revisions held if journey 6 is kept | **Answered by Q4.** Revisions are adopted by the consumer's preference, and automatic adoption is authorised adoption. ADR-0085's live default is therefore one preference, "always latest", not a conflict. Pins and retained revisions become real deficiencies only for the "pin" and "range" preferences (§22) |
| §3.1; Q5 | An interim rule and a definition of compensatory machinery | **Pending.** Q5's proposal matches §3.1 closely. It is not a ruling, and §3.1 stays a recommendation |
| Part II, §14.4 | An adopted revision and a running undertaking's definition | **Confirmed by Q4's qualification.** Wayfinder ADR-0007 I-1 (the recorded consumed definition) already carries it; no new mechanism |
| Q6 to Q8; Q9 to Q17 | — | **Open.** Unchanged |

## 22. Real contract and user-journey deficiencies

Each item is evidence. Each was **Verified** by this session where
marked, and none is a 4.0.0 gate. They are Charter's to evaluate under
its own contract ownership.

- **D1. Same-id precedence by dependency cannot be expressed** (**Verified**).
  - `LayerMerge` groups the holders of an id by pack level, and the level
    nearest the project wins.
  - Within one level, a dependent and its dependency holding the same id
    are a sibling contest.
  - `isDistribution`, which decides who may settle a contest, compares
    levels.
  - On this page's reading of Q1, the winner is the holder that builds on
    every other holder; holders not ordered that way are a contest,
    settled or refused. Whether a bare same-id redefinition in a dependent
    counts as one of its "permitted overrides" is open (section 24, item 4).
    *Since 21 December, the Architect's [rulings](../../context/architect-rulings-2026-12-21-keystone-gaps.md), ruling A: this winner rule is
    decided. Whether a bare redefinition counts is this page's reading of
    ruling A (section 24, item 4). See section 26.*
  - The settlement rule has to be restated without the level before the
    level is dropped. Otherwise an organisation's settling entry is
    refused once a project pack builds on it (architectural lens).
- **D2. Presets do not follow dependency at all.**
  - Within a level, a preset copy wins only along `parent_pack`.
  - Presets are not artefacts, so no `overrides` entry settles a preset
    contest.
  - Without levels, two unrelated packs holding one preset id go from a
    union to a refusal nothing can settle (both lenses). Q1 implies
    keying preset precedence on the same dependency relation.
  - *Decided since, by ruling B of 21 December: the required-presence
    floor is the union across the closure. Charter's evaluation corrects
    this page: a union does not keep today's behaviour; it ends a
    `parent_pack` child's relaxation (section 26).*
- **D3. A locally modified pack can pass as the release** (**Verified**).
  This is the gap Q2 names.
  - A granular write changes a pack's revision while `pack_version` and
    its release provenance stay the same.
  - A pin is by `pack_version` (`PackPin.version`, "as the pack declares
    it"), so a pinned activation takes in a local hotfix unseen.
  - The release cannot be restored at the same version: `requireNewer`
    answers "send a newer pack_version, or the content that is stored".
  - Nothing on read says the stored content differs from the registered
    release.
  - The minimum, without a version-management framework, is one of
    these:
    - a granular write marks the pack as locally modified, by a new
      version or a provenance flag shown on read;
    - pins, and recorded definitions, carry the revision or digest
      rather than the version label alone.
  - *Decided since, by ruling C of 21 December: "modified since
    registered" is derived on read, restoring the release is allowed, and
    granular writes return `activationsAffected` (section 26).*
- **D4. Honoured pins, retained revisions and version ranges.**
  - Charter holds one version of each pack. A pin to a version no longer
    held is reported and dropped (Charter ADR-0085 decisions 2 and 5).
  - `PackPin.version` is an exact version.
  - These are deficiencies for Q4's "pin until changed" and "within a
    range" preferences. They are not deficiencies for "always latest",
    nor for the execution qualification, which ADR-0007 I-1 carries.
- **D5. Removal by a derived pack cannot be authored** (**Verified**).
  - The integrity table's third column ("remove from derived pack") is
    decided in Charter ADR-0030.
  - ADR-0030 decision 7 leaves the removal entry's shape undecided.
  - This is a small gap, for when a journey needs it.
- **D6. One journey strain.**
  - Two packs an activation selects, with no common dependent, can only
    be settled by authoring a pack that depends on both. That needs the
    publisher scope (`offering:publish`), while composing the activation
    needs only the composer's.
  - The activation has no field to settle a contest, and Q1 rules out a
    new precedence framework.
  - This is recorded as a strain, not a proposal.

**Interpretations to state explicitly** (architectural lens):
- Under Q4, an adopted revision that adds a `depends_on` brings a new
  pack into the closure. "An established automatic-update preference
  constitutes authorised adoption" is read as covering the dependencies
  of the adopted revision.
- On this lens's reading, which places the preference in the activation
  (Q4 leaves placement open), an "always pull latest" setting only edits
  the activation's pin. It
  holds no state in Core and does not poll, so it is not the second
  subsystem Q4 rules out.
- Three seams stay distinct, as section 8.4 of the handover asks:
  - **composition integrity:** the mutability policy over the closure,
    without the written pack;
  - **storage writability:** ADR-0065 D3, #818's level check and the
    read-only location;
  - **authorisation:** ADR-0087's scopes.

  A successor to #818 keyed on provenance, if Charter adopts one, is its
  own named check, not a mutability level.

**What does not need changing** (**Verified** for the schema; otherwise
the architectural lens's reading of Charter's records).
- The integrity table is what Charter already expresses: kind defaults,
  per-artefact entries, tightening without loosening, lock scope keyed on
  dependency, and required presence through presets
  (ADR-0012, ADR-0031, ADR-0063, `policy.schema.json`).
- The integrity model is already keyed on dependency, not level.
- Q1 needs no change to it.
- Q1 changes no composition result in today's Open Packs: no shared ids,
  no `overrides`, no `parent_pack` (opposed lens).

## 23. Conflicts with current work

- **Charter #818** (merged). It is transitional by section 8.6 of the
  handover. The only point to carry is an order: retire its level check
  together with deficiency D3's change, or a registered offering loses its
  only protection against piecemeal edits other than the deployment-wide
  publisher scope (opposed lens).
- **Charter #773** (open). Its option (a) becomes ordinary registration
  under D3. What remains is the revision and digest treatment, which is
  deficiency D3 under Q2.
- **Charter #823 G4** (open). No conflict (**Verified**). It stops
  pinning built-in packs first in a listing test, and leaves the sort for
  the D3 reconciliation.
- **Charter ADR-0092 and #826** (on a branch, and an issue). No conflict
  with Q1 to Q4. The sequencing point the dispatcher flagged (an absent
  field meaning the base four kinds, against meaning none) is unaffected.
- **Saving Grace and Core.** None. On the architectural lens's reading, the
  update preference sits in the activation (Q4 leaves placement open), so Core needs no revision management. Core's recorded
  definition (ADR-0007 I-1) already separates an adopted revision from a
  running undertaking.

## 24. Remaining consequential design questions

Only those the dispositions leave genuinely open. **These are not new
decisions.** The first three are Charter's detail under Q1 to Q4, unless
Charter refers them; the fourth is for the Architect; the last three are
the earlier open questions.

1. **The settlement of contests without levels** (D1). ~~Which dependents
   may settle a contest?~~ When two settling entries both exist, which
   prevails?
   *Since 21 December:* the first question is **decided** by ruling A:
   only an `overrides` entry from a common dependent settles a contest; no
   depth or order tie-breaks (section 26). Ruling A does not say which of
   two conflicting settling entries prevails; that stays **open**.
2. ~~**Preset precedence and the floor** (D2). Preset precedence keyed on
   dependency. Is the must-have floor a union along the dependency chain,
   which is the reading that preserves existing behaviour?~~
   *Since 21 December:* the floor is **decided** by ruling B: the union
   across the closure. Charter's evaluation reports that the question's
   premise, that a union preserves existing behaviour, does not hold
   (section 26). Whether ruling A's dependency order also decides preset
   precedence is not stated; this page reads it so.
3. ~~**How a local modification shows** (D3). A new version, a provenance
   flag, or revision-carrying pins. Q2 sets the rule; Charter chooses the
   form, with #773.~~
   *Since 21 December:* **decided** by ruling C: derived on read as "modified since registered". Still
   **open**: proving that a pack is the upstream release (#773's digest),
   which "waits".
4. **What counts as an override under Q1** (D1). Is a bare same-id
   redefinition in a dependent one of its "permitted overrides", or only
   an explicit `overrides` relation? The opposed lens's F2
   ([q14-opposed.md](./evidence/q14-opposed.md)) names this the one
   consequential gap in applying Q1; it is tied to the open Q8 (KD12's
   whole-artifact half). Its F3 asks that the change in which pairs are
   accepted or refused be stated as a behaviour change, not made silently.
   For the Architect's judgement, as the handover asks for consequential
   ambiguity.
   *Since 21 December:* this page reads ruling A as answering this item:
   the winner is the holder that builds on every other holder, subject to
   inherited integrity, so a dependent's same-id redefinition wins where
   integrity permits. Ruling A does not name bare redefinitions; the
   Architect to confirm the reading. F3's behaviour change is stated by
   Charter's evaluation (section 26), not by the ruling. Q8
   (KD12's whole-artifact half) stays open; ruling A says which holder
   wins, not the grain of what it replaces.*

5. **Q5** is pending, as is "compensatory machinery".
6. **Q6 to Q8** (Part I) and **Q9 to Q17** (Part II) stay open.
7. **Deactivating an `extendable` artefact.** Charter's sources disagree:
   ADR-0012 d1 forbids it, while the activation writes refuse only
   `locked` artefacts. The handover names only "deactivating locked
   artefacts". It is Charter's to resolve, and is not read here as
   decided.

## 25. Method and evidence, Part III

- **Lenses.** Two lenses, each loading its profile, on one brief that
  named the dispositions as agreed and asked only how they are read and
  applied. No new comprehensive investigation, as the handover asks.
- **Checked first-hand by this session:**
  - `PackPin.version` ("as the pack declares it (pack_version)");
  - `requireNewer`'s refusal text;
  - `isDistribution` comparing levels;
  - ADR-0030 decision 7;
  - #823's G4 rescope;
  - the hash of the recorded handover.
- **Limits.**
  - The two lenses share this session's model family and brief.
  - Nothing was run.
  - Open Packs was checked by the opposed lens for shared ids by
    identifier, and the architectural lens asks for a check by full URN
    before any landing in Charter.

| Lens | Report |
|---|---|
| Architectural (architect-alphonso) | [q14-architectural.md](./evidence/q14-architectural.md) |
| Opposed (reviewer-renata) | [q14-opposed.md](./evidence/q14-opposed.md) |

## 26. The Architect's rulings of 21 December on the gaps

> [!NOTE]
> **Added on 21 December 2026**, under Spec Kitty Op
> `01MABJJA6B2JNS2KMN9B2RY0HR` (architect-alphonso). The source record is
> [Operation Keystone: the Architect's rulings of 21 December 2026 on the six gaps](../../context/architect-rulings-2026-12-21-keystone-gaps.md).
> - **How the rulings reached this session.** They were relayed by the
>   dispatcher of the lab of [the Architect's delegate], pasted by the
>   Operator to the Root Dispatcher, and
>   relayed by it.
> - **Confirmation.** The Operator confirmed them first-hand in this
>   session as the Architect's.
> - **Standing.** Nothing is accepted.

**The rulings**, in the record's words:
- **A.** "The winner is the holder that builds on every other holder
  (depends_on ∪ parent_pack), subject to inherited integrity. Unordered
  holders are a contest settled only by an overrides entry from a common
  dependent. No depth or order tie-breaks."
- **B.** "The required-presence floor is the union across the closure",
  and the `parent_pack` relaxation ends.
- **C.** "'Modified since registered' is derived on read; restoring the
  release is allowed; granular writes return activationsAffected; then
  #818's level guard is retired. Proving the upstream release (#773
  digest) waits."

**What they settle here.**
- Section 24 item 1's first question (ruling A), item 2's floor (ruling
  B) and item 3 (ruling C).
- The winner rule of Q1 in section 22 (D1), which ruling A states.
- Section 24 item 4, on this page's reading of ruling A, for the
  Architect to confirm.

**What stays open.**
- Q5 to Q8, and Q9 to Q17.
- #773's proof of the upstream release.
- Deactivating an `extendable` artefact (section 24, item 7).
- Section 24 item 1's second question: which of two settling entries
  prevails.
- Gaps D4 (pins, retained revisions, ranges) and D5 (removal by a derived
  pack), which Charter takes on demand ("gaps 4 and 5 on demand").
- D6 (one journey strain). Charter's order names "the gap-6 records fix"
  first; whether that is this page's D6 is not stated.

**Charter's evaluation**, which is evidence: Op `01MABHPG6NFSV28P73QN89GMMH`,
`spec-kitty-charter@6570088`,
`.kittify/evidence/01MABHPG6NFSV28P73QN89GMMH/synthesis.md`, read by this
session. It confirms all six gaps, with two corrections to this page.
- **Gap 1 is broader than section 22 states**, as Charter's synthesis
  reports (the code citations below are its own, not verified here).
  - Across levels, a project pack today replaces an organisation pack's
    open artefact without depending on it (`EdgeIndexRules.java:53-82`).
    Under ruling A that becomes a refused contest. This changes behaviour
    for packs users write; no Open Packs pack is affected.
  - Three more places order by level: `EffectiveReadService.java:1100-1102`,
    `GraphProjection.java:41`, and the level on each `LayerOverride` side
    in the contract.
  - `LEVEL_VIOLATION` (ADR-0048 d7) also depends on levels.
- **A union does not keep today's preset behaviour.**
  - Section 22 (D2) and section 24 item 2 said that it does; Charter's
    evaluation reports that it does not.
  - Today, within a level, a `parent_pack` child's copy replaces its
    parent's, and drops the parent's must-have items (operator decision
    `01M6ZCXAJ9MTTF9XJSR89F3NYG`, rules C29 and C31). Ruling B ends that.
  - No current pack uses `parent_pack`.

Its gap 3 adds that a locally modified pack breaks Charter's own
invariant IC-16 ("one version label never names two contents").

**Implementation order**, which is Charter's and is recorded only as
relayed:
1. the gap-6 record fix, and C, now;
2. then the retirement of #818's guard;
3. then A and B;
4. gaps 4 and 5 on demand.

## 27. Since 21 December: the rulings Q1 to Q8, and the reference

> [!NOTE]
> **Added on 21 December 2026**, under Spec Kitty Op
> `01MABKV5KSV0HN5CQ20FEBENE7` (architect-alphonso). This research is
> kept as written; this section only says where its questions now stand
> and where the current direction is stated.

**What answered them.**
- The [consolidated handover of 21 December](../../context/architect-handover-2026-12-21-keystone-consolidated.md)
  gives rulings Q1 to Q8 on section 9's questions, confirmed first-hand as
  the Architect's direction. Q5 is no longer pending: "Correct the
  authoritative provider; do not rebuild it in a consumer", with a narrow
  temporary adaptation only by demonstrated necessity. Section 3.1 is read
  with it.
- The [Architect's answers of the same day](../../context/architect-answers-2026-12-21-keystone-reconciliation.md),
  answer 1, settle section 24 item 4 **against** this page's reading of
  ruling A: a whole replacement is an explicit override naming its target
  and authored-against version, and "A bare same-id redefinition in a
  dependent is refused or surfaced, not silently winning".

**Where the current direction is stated.** Not here. Pack composition is on
[composing packs](../../architecture/domain/knowledge-establishment-and-guidance.md#composing-packs);
contracts, unavailable governance and addressing on the
[logical architecture](../../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation);
execution on
[definition-driven execution](../../architecture/domain/operational-coordination.md#definition-driven-execution).

**Questions of Part II, as this session reads them** (*a reading, not a
decision*):
- Settled in substance: Q12 (D8: no presumed preservation), Q16 (D9;
  ADR-0007 condition 4 carries a pointer).
- Mostly settled: Q9 (the state-machine direction is for Core's executor;
  a Governed Operation may need no definition, by answer 4), Q13 (actions
  are declared apart from their implementation; trust in pack-supplied
  code stays open).
- Partly answered: Q10, by answer 4 (the executor judges only the
  definition's completion conditions; the shared terminal outcomes stay
  open).
- Open: Q11, Q14, Q15 (D7 allows progression without a fresh call where
  no applicable obligation requires one, and does not say how that is
  known), Q17 (with KD11).

**Still open from sections 24 and 26:** which of two `overrides` entries
prevails when both would settle the same contest; #773's proof of the upstream release; deactivating an
extendable artefact (Charter's); how an upstream revision is notified.
*Since 21 December 2026, later the same day*, two of these are answered
([the Architect's answers](../../context/architect-answers-2026-12-21-keystone-reconciliation.md)): which of two `overrides`
entries prevails is ruling A applied recursively, the settlers being
themselves a contest
([answer 5](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#5-two-settling-overrides-ruling-a-applied-recursively)); and the
notice of an upstream revision is Charter's to decide, Wayfinder
recording only the guarantee
([answer 8](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#8-notice-of-an-upstream-revision-is-charters-to-decide)).
