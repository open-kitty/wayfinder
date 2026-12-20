---
okf_version: "0.2"
title: "Keystone dispositions D1 to D4: opposed lens"
description: "The case against D1 to D4: counterexamples, lost capabilities, overlooked invariants and the journeys that break. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, keystone]
related:
  - research
  - research/keystone-dispositions-2026-12
---

# Opposed review: D1–D4 (Operation Keystone), lens `opposed`

*Research evidence, 20 December 2026. The report of one delegate of the
Keystone D1 to D4 squad (Opposed lens, profile reviewer-renata), kept as it was returned,
except for the front matter and this note. The delegate was started by the coordinating session with a written
brief and is not independent of it (same session, same model family). Paths
under `/home/user` and `/tmp` are in the research container. The
coordinating session's reading of it, which claims it checked for itself, and
the disposition of each finding are on the
[findings page](../README.md).*

Research only. This report decides nothing and accepts nothing. It is input for the Architect's review.

## 1. Profile loaded and what I applied

- **Profile.** `spec-kitty agent profile show reviewer-renata` (spec-kitty-cli 4.0.0rc9), run in `/home/user/wayfinder`.
- **Initialization, as applied.** A quality gate, not an implementer: I find issues and say what should happen next.
  I do not redesign the decisions.
- **Avoidance boundary.** No product decisions and no implementation proposals beyond naming options.
- **Directives.** The profile's refs 001, 024, 030, 032, 041 and 051.
  - `spec-kitty charter context --action research --profile reviewer-renata` returned the built-in default set
    (DIRECTIVE_001…053), with diagnostics that no activated set is configured.
  - I applied DIRECTIVE_056 (Purpose before proxy) as the brief requires: for each mechanism, I ask which guarantee it
    carries.
- **Tactics.** The profile lists `reverse-speccing` and `language-driven-design`. The charter context returned no
    tactic IDs. I used reverse-speccing in practice: I read the code to find which guarantees pack level carries
    today.
- **Mode.** Explicitly adversarial, per the commission §6. I looked for counterexamples and did not seek
  endorsement.
- **Pins.**
  - wayfinder@27dbf98, plus the untracked source record `docs/context/architect-disposition-2026-12-20-keystone-d1-d4.md`.
  - charter@888043014. Keystone itself is the scratch copies at `64f2002` and `9ea4cf53`.
  - open-packs@7965ea64.
  - spec-kitty (Core)@754771487d.
- **Status of sources.** Charter, Core and Open Packs are **evidence**, never intended architecture.

## 2. Findings

Each finding states whether it is **Fact** (I read it myself) or **Interpretation**, and what I recommend:
*reconsider*, *refine*, or *accept with a named risk*.

**F1 [HIGH] D3: pack level is today the only carrier of "a project cannot silently relax an organisational obligation".**
- **Fact.**
  - `charter@888043014:service/packs/src/main/java/ai/speckitty/charter/packs/domain/LayerMerge.java:40-41,294-304`:
    the precedence of same-id artifacts is grouped by `pack.configured().level()`, "in merge order (built-in, then
    org, then project) the level that applies wins".
  - In the same file, preset must-have items "only tighten across levels": the union is taken across the copies in
    force at each level, while within one level "a replaced copy requires nothing".
  - `InForceResolution.java:532-535` orders overriders by level.
  - Keystone K1 says the same: "Charter's levels (ADR-0012, 0063) do enforce a decided rule, that a project cannot
    silently relax an organizational obligation."
  - The rule itself is Decided at `wayfinder@27dbf98:docs/architecture/domain/contextual-governance.md:242`.
- **Interpretation.** Remove level from precedence and the preset floor collapses to "the last copy replaces". A
  project-level copy of a preset id could then drop the organisation's must-have items silently.
  - Locks survive. ADR-0063 D3 makes the highest level along the closure win, in any order, and
    `open-packs@7965ea64:packs/foundation/policy.yaml` locks `generic-agent`.
  - The preset requirement does not survive.
- **Recommendation: refine D3; do not reconsider it.**
  - D3 is right that a level a publisher declares must not decide precedence. Wayfinder says the same: "Force is a
    property of the item and of the authority behind it, not of where it sits" (`contextual-governance.md:260`).
  - Charter #773 and #818 sit in the same "built-in is read-only" area. Either could start the reconciliation, so
    say before it starts what replaces level for precedence and the preset floor. The options:
    - **(a) dependency order.** ADR-0048 D9 already refuses an unsettled sibling conflict, so an overriding pack
      must `depends_on` the pack it overrides.
    - **(b) order stated in the activation by its A2 holder**, the adopter.
    - **(c) always-union of must-have items.**
  - If precedence moves silently, the invariant is lost with nothing to show for it.

**F2 [HIGH] D2+D3 combined: no Charter-side carrier remains for organisational authority over a project.**
- **Fact.**
  - K8 (Keystone): `ActivationId` is opaque, may be chosen by the client, and is bound to no project.
  - `charter@888043014:docs/adr/0087-*.md:167-173`: a scope is granted per operation, not per resource.
    `activation:compose` "writes any of them". A deployer who needs isolation "runs one service per project".
  - D2 defers organisational capabilities.
- **Interpretation.** Once level stops carrying authority (D3), an organisation's obligation reaches a project only if:
  - the project's A2 holder includes the organisation's pack in the closure; and
  - locked items make it present (ADR-0012 D7, "locked implies required").

  Leaving the pack out relaxes the obligation silently: Charter cannot see it.
- **Recommendation: accept D2 with a named risk, and state where the guarantee lives.** It lives with the party that
  controls A2 for the project's activation, which is an organisational and deployment matter (ADR-0086 and 0087).
  It does not live in Charter. Without that statement, the Decided rule has no stated realisation. No new Charter
  machinery is proposed.

**F3 [HIGH] Journey 6 contradicts a decided direction: governance is live.**
- **Fact.**
  - `wayfinder@27dbf98:docs/plans/strategic-direction.md:178-183`: "Governance is live … This is the intended
    design" (Architect, interview answer 5).
  - Charter ADR-0085 D1 says an update "applies at once". Its D2 adds: "The service as built does not yet honor [a
    pin]. It holds one version of each pack."
  - ADR-0065 D2, as amended, refuses a non-newer version.
- **Interpretation.** "Replace a read-only offering through authorised provisioning *without implicitly adopting its
  revision*" (commission §7.6) cannot be done today. It also conflicts with live-by-default unless the activation
  pins, and pins are not honoured (K16).
  - D2's "availability is not adoption" applies to selection.
  - Live governance makes a revision replace the earlier one, available and in force together, for every unpinned
    activation.
- **Recommendation: a question for architectural judgement; do not treat it as a defect.** Does "availability is not
  adoption" extend to revisions, which would qualify answer 5? Or does journey 6 hold only for pinned activations,
  which needs several revisions held (ADR-0085 D2's gap)?

**F4 [MEDIUM] D3 + ADR-0087: a shared offering can be replaced by any publisher.**
- **Fact.** `offering:publish` covers `registerPack*` and `deletePack` for every pack (ADR-0087 D3 table). Today the
  built-in refusal (`PackRegistrationService.java:430`, per K2) is the only thing that stops a publisher from
  replacing `foundation`. Option (a) of #773 (`gh/i773.json`) removes that refusal.
- **Interpretation.** In journey 2, one service serving two projects:
  - one project's publisher can replace a pack the other project draws on;
  - under live governance, that changes the other project's governance at once.
  - The closure impact check (ADR-0087 l.298) protects against breaking a closure, not against changing its content.
- **Recommendation: accept with a named risk.** Isolation means one deployment per trust domain (ADR-0087 D7).
  - D3 rightly forbids a new permissions framework, so record the risk rather than build anything.
  - #773 option (b), which requires a digest-bearing source, is the cheapest provenance signal. It is not authority,
    and it is not prescribed here.

**F5 [MEDIUM] D3 and trust: level carries a naming-trust signal in Core (evidence).**
- **Fact.** `spec-kitty@754771487d:src/charter/offering/pack_skills/validation.py:39-40,174` reserves the
  `spk-`/`spec-kitty-` prefixes for built-in skills ("Namespaces and trust").
- **Fact.** Charter's guard trust does *not* depend on level. ADR-0054 D7: "asset-backed guards run only from packs the
  project explicitly trusts". Its "built-in guards" are closed ids in client code, not built-in packs.
- **Fact.** `wayfinder@27dbf98:docs/plans/open-decisions.md:578-587`: trusting pack-supplied code "is a safety
  boundary that no Wayfinder record addresses yet".
- **Interpretation.** D3 does not weaken executable-code trust in Charter, which is already per pack. It does remove
  the incumbent's guard against a pack impersonating foundational names.
- **Recommendation: accept with a named risk.** Record that trust and anti-impersonation attach to provenance and an
  explicit adopter trust decision, never to level. The open decision stays open.

**F6 [MEDIUM] #818 adds level-keyed machinery on the day D3 retires its premise.**
- **Fact.** `gh/i818.json` introduces `packs.domain.ReadOnlyLevel` and applies it at `PackMutabilityPolicy` for every
  write. The level-keyed validators `LevelRules` (`PACK_LEVEL_MISMATCH`) and `OrgFragmentRules` (an org pack must
  have a fragment) exist in `service/pack-validation/.../placement/`.
- **Interpretation.** The guarantee worth keeping is that "a registered pack changes only whole". If per-artifact
  writes are retired, which is K3's opposed question, the guard is not needed at all.
- **Recommendation: refine.** Hold #818 until the Architect answers this: does any intended consumer need
  per-artifact writes?
  - If none does, retire the writes rather than guard them.
  - If one does, make writability one rule for all packs, not keyed on level.

**F7 [MEDIUM] D4: the illustrative addressing reproduces the K4 collision class at the level above.**
- **Fact.** Artifact kinds are open: `contracts/charter/parameters/ArtifactKind.yaml:16` says "a slug, not an enum".
  `/packs/{packId}` already has literal children `doc`, `presets`, `relationships` and `artifacts`.
- **Interpretation.** Take D4's examples `/packs/{id}/procedures/{slug}` beside `/packs/{id}/meta`:
  - If kinds become a path segment directly under the pack, any future kind spelled `meta`, `doc` or `presets`
    collides with a literal sibling.
  - That is the same common cause as K4: a templated segment whose value space includes literal siblings.
- **Recommendation: refine D4's rationale.** Name the common cause: open-vocabulary segments must not share a parent
  with literal segments, unless the vocabulary reserves those words. The illustrative paths show nothing more than
  that.

**F8 [MEDIUM] D4: removing the generic read loses forward reading of new kinds; keeping it is close to a universal DTO.**
- **Fact.**
  - The generic `getEffectiveArtifact` is the only read that serves a kind a client did not know at generation time.
  - The list read already takes the closed enum `ActivatableKind` (`contracts/charter/schemas/ActivatableKind.yaml`).
    Core builds it as `module.ActivatableKind("mission_type")` at `charter_provider.py:357-366`.
  - Openness is therefore already inconsistent: the list read is closed, the item read is open.
  - K4: `EffectiveArtifactRead` "has no field for the profile's governance and lineage".
- **Interpretation.** Resolving #796 with an enum (option 1) means:
  - a new kind becomes a breaking contract change;
  - MCP and community consumers that discover kinds through `getKindTaxonomy` lose their read path.

  Keeping a kind-agnostic envelope is arguably the "universal DTO" the commission rules out.
- **Recommendation: a question for architectural judgement.** Is a minimal, kind-agnostic envelope a universal DTO?
  It would hold the id, kind, revision, links and an opaque body. One option: keep it at a non-overlapping address
  as discovery's fallback.
- **Accept D4 itself.** One canonical address per resource is right.

**F9 [LOW] D4: `/meta` implies what `/packs/{id}` itself returns.**
- **Fact.** `GET /packs/{packId}` (`getPack`) returns metadata, and `PUT` on the same path takes an *archive*
  (`contracts/charter/paths/packs_packId.yaml`).
- **Interpretation.** If `/packs/{id}/meta` is metadata, `/packs/{id}` should become the substantive content: the
  archive, symmetric with `PUT`. Otherwise `/meta` is a second address for the same representation, which D4's own
  rule forbids.
  - The released Python client already fails on non-JSON content types (K6, #724), so content negotiation on
    `/packs/{id}` would bite generated clients.
- **Recommendation: refine.** Apply `/meta` only where the base resource has distinct substantive content.

**F10 [MEDIUM] D1: "published contract authoritative" plus "remediate Charter" leaves no stated interim rule.**
- **Fact.**
  - Wayfinder `open-decisions.md:1304ff` warns that taking the published contract as the intended one means
    "Differences are then all Core's to close, whether or not that was meant". The section still records the
    standing of Charter's published contract as open.
  - ADR-0004 lists among its Consequences: "Core carries the cost of adapting. An adaptation layer may grow".
  - Core already routes around the contract: it pages the whole list with snapshot checks to learn whether one
    mission type is in force (`charter_provider.py:344-369`). Keystone calls this "compensatory complexity".
  - Generator flags carry compatibility rules every consumer must copy (K6).
  - Core 4.0.0 may take on no new prerequisites and pins rc.6.
- **Interpretation.** When Charter's release lags, Core can neither wait (no new prerequisites) nor compensate (D1).
  Generator configuration is a de facto second contract, which D1 says must not exist.
- **Recommendation: refine D1, without new machinery.**
  - Distinguish an *adaptation* (ADR-0004: choosing calls and mapping representations) from *compensatory domain
    machinery*. Permit narrowly scoped, recorded routing around a released defect, linked to the Charter issue.
  - Require compatibility semantics to live in the contract document, not in generator flags.

**F11 [LOW] D2: Charter already holds some of the project's context.**
- **Fact.** `EnvQuery.yaml` classifies stated facts "against the activation's established facts". Pack facets refuse
  unknown dimensions with `422 environment_facet_unknown`. The Charter glossary states "One active charter per
  project" (K8).
- **Interpretation.** Under D2, are established environment facts part of the arrangement (fine) or a context model
  (retire)? The glossary's cardinality contradicts D2.
- **Recommendation: refine.**
  - Say that established facts belong to the arrangement.
  - Retire the "per project" cardinality from Charter's glossary.

## 3. Where my lens does not apply (concessions)

- **D3 is in line with the Decided Wayfinder model, not against it.**
  - Wayfinder (`contextual-governance.md:260-276`) does not accept layer position as the rule.
  - J4 (`architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md:118`) forbids conflating publisher and
    adopter authority. A publisher-declared `pack_level: org` that is used as adopter precedence does exactly that.
  - My challenge is to the sequencing and the replacement carrier (F1, F6), not to the decision.
- **D1 is consistent with ownership of the pack format.** Charter ADR-0015 makes Charter canonical for pack schemas,
  and Open Packs CI validates against them. No canonical-schema repository is needed.
- **Locks survive D3.** ADR-0063 D3 is order-free. The level-dependent part is narrower than "mutability".
- **Journey 3 works.** `open-packs@7965ea64:packs/foundation/facets.yaml` declares `activity` (implementation,
  drafting, review …) and `medium`. ADR-0088 marks applicability without changing what is in force, exactly as D2
  says.
- **Open Packs dependency order already matches level order.** Every org pack `depends_on` built-in packs. Moving
  precedence to dependency order (F1a) changes no current Open Packs result. I inferred this from the `pack.yaml`
  files and did not run it.

## 4. Journeys (commission §7), against D1–D4 combined

1. **Register and apply published material: strained.**
   - Today: impossible for `foundation` (#773, K2).
   - Under D3: coherent to register.
   - "Apply" is strained by K1: a governing preset puts must-have items in force with no act by the adopter.
2. **Two activations on shared offerings: strained.**
   - Mechanically fine.
   - No isolation: ADR-0087 D7.
   - No guard against two activations claiming one project (K8).
   - One project's publisher changes the other's governance live (F4).
3. **Different guidance for documentation and implementation: coherent.** It needs the pack-declared facets (F11 caveat).
4. **Discover, inspect metadata, retrieve an artifact: coherent after #796.**
   - The six shadowed kinds fail today in generated clients (K4).
   - `/meta` needs F9's care.
5. **Independent consumer, no Core: strained.**
   - Which activation a repository uses lives in Core's workspace pointer (`charter_provider.py:109`
     `state.pointer.activation_id`; K13).
   - D2 says "the systems possessing that information can provide it". For a repository, that system is today Core.
   - Who owns the pointer is D7, which is not assumed here.
6. **Replace without adopting the revision: impossible.** Unpinned activations conflict with the decided live
   governance, and pins are not honoured (F3).
7. **New contract, no compensation in Core: strained.**
   - Core already compensates (F10).
   - The next breaking 0.x minor that fixes K4 and K7 changes operations Core 4.0.0 may pin against.
   - It is achievable only if D1 permits a recorded interim adaptation.

## 5. Retirement, missing guarantees, questions

**Candidates for retirement** (each conditional on F1's replacement being chosen first):
- `PackLevel`'s role in `LayerMerge.levelWinners` and `InForceResolution` ordering;
- `LevelRules` `PACK_LEVEL_MISMATCH` and `OrgFragmentRules`;
- the built-in refusal in `PackRegistrationService` and `PackUninstallService`;
- #818's `ReadOnlyLevel`;
- per-artifact pack writes, if no intended consumer needs them (K3);
- `level` in `PackRegistration`;
- the mission-keyed consultation read, folded into ADR-0088's (K7);
- generator-flag compatibility, moved into the contract (K6).

**Genuine missing guarantees:**
- a stated carrier for "cannot silently relax an organisational obligation" once level goes (F1, F2);
- holding several revisions, if journey 6 is kept (F3);
- forward-compatible reading of new kinds (F8).

**Questions for architectural judgement:**
1. Under D3, what determines precedence and the preset floor: dependency order, the activation's stated order, or
   always-union?
2. Does "availability is not adoption" extend to revisions, which would qualify "governance is live"?
3. Is a minimal kind-agnostic envelope a "universal DTO"?
4. Under D2, where does the project-to-activation binding live, and who owns its schema? This is tied to D7, which is
   not assumed here.
5. Under D1, is a recorded, narrowly scoped interim adaptation in Core permitted while a Charter fix is unreleased?

## 6. Verdict

**Recommendation per decision:**
- **D1:** refine, with an interim adaptation rule and contract-held compatibility.
- **D2:** accept with a named risk.
- **D3:** refine its sequencing.
- **D4:** refine its rationale.

I recommend outright reconsideration of none of them.

**Why D3 needs a sequence.** Its premise matches Wayfinder's own Decided model, but level is today the only realised
carrier of the tighten-only preset floor and of precedence. Retiring it via #773 or #818 before choosing a
replacement would silently lose a Decided invariant (F1). D2 then leaves that invariant to whoever holds A2 for an
activation, which is outside Charter (F2).

**Why journey 6 needs a ruling.** As written, it conflicts with the decided "governance is live" (F3). That calls for
the Architect's judgement, not a fix in Charter.

**What D4 needs.** Its sound core needs one precise statement of the collision cause (F7). It also needs an answer on
forward reading of new kinds (F8), or it will trade generated-client failures for consumers that cannot read new
kinds.
