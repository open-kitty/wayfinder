---
okf_version: "0.2"
title: "Keystone dispositions D1 to D4: contract and consumer lens"
description: "Whether the Charter contract supports the intended consumer journeys: the twelve route collisions and their cause, duplicated consultation reads. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, keystone]
related:
  - research
  - research/keystone-dispositions-2026-12
---

# Contract and consumer architecture lens — Keystone D1–D4

*Research evidence, 20 December 2026. The report of one delegate of the
Keystone D1 to D4 squad (Contract and consumer lens, profile paula-patterns), kept as it was returned,
except for the front matter and this note. The delegate was started by the coordinating session with a written
brief and is not independent of it (same session, same model family). Paths
under `/home/user` and `/tmp` are in the research container. The
coordinating session's reading of it, which claims it checked for itself, and
the disposition of each finding are on the
[findings page](../README.md).*

Lens: contract. Profile: `paula-patterns` (squad-delegate mode). Read-only; this file is the only write.

## 1. Profile loaded and what I applied

- `spec-kitty --version` 4.0.0rc9; `spec-kitty agent profile show paula-patterns` and `spec-kitty charter context --action research --profile paula-patterns`, run in `/home/user/wayfinder`.
- **Initialization applied:** squad-delegate mode. I answered from my own lens and did not dispatch the scout swarm. I classify boundary leaks and ownership confusion, and I separate the smallest safe action from the longer-term architecture issue. I patch nothing.
- **Boundaries:** no production work and no taste-only review. Every finding below rests on contract text I read.
- **Directives:** DIRECTIVE_001 (identify the owning boundary before recommending), 003, 030, 032, 041; DIRECTIVE_056 *Purpose before proxy* (Wayfinder governance; it prevails).
- **Tactics:** `anti-corruption-layer` (where Core compensates), `review-intent-and-risk-first`, `paula-patterns-architecture-scout-review` (one synthesized matrix).
- **Purpose before proxy, in practice:** the guarantee D4 protects is that a consumer can name a resource and know which representation it will get. Neither "a generic `{kind}` read" nor "hypermedia" is the guarantee. I judge each mechanism by whether it delivers that.

Sources:
- Charter `main` 888043014, and tag `contract-charter-v0.2.0-rc.6`. The path list is identical in both, and main's version is `0.2.0-SNAPSHOT`.
- Core `754771487d`; Wayfinder 27dbf98; Keystone `keystone.md` (at 64f2002).
- Core and the Charter implementation are **evidence**, not intended architecture.

## 2. Findings

### F1 [HIGH] K4 verified: twelve collisions, and their common cause

Location: `spec-kitty-charter@contract-charter-v0.2.0-rc.6:contracts/charter/openapi.yaml` (paths map, lines ~172–266).

**Fact: the twelve collisions.**
- Generic `getPackArtifact` and `getEffectiveArtifact` (`…/artifacts/{kind}/{artifactId}`) both take `kind` as a free `Slug`. `parameters/ArtifactKind.yaml` says "a slug, not an enum".
- Six literal GET paths per scope match the same URLs: `agent_profile`, `asset`, `skill`, `routing_catalog` and `mission_type` at `/{…Id}`, and `glossary/{contextId}`. Six per scope in two scopes makes twelve. I confirm K4.
- There is a further overlap by method that Keystone does not count:
  - `packs_packId_artifacts_kind_artifactId.yaml` (`deletePackArtifact`): "The literal mission type read path has no DELETE of its own, so a DELETE sent to it is this operation."
  - The PUT-only literal paths for directive, styleguide, paradigm and toolguide overlap the template too.
  - So **which operation answers a URL is decided by HTTP method plus server routing precedence, not by the contract's addressing.**

**Fact: the contract contradicts itself.**
- Both templated operations document a refusal that can never happen: "this templated read refuses them 404 kind_not_found, naming the literal path". The literal operation answers that URL first. #796 (`gh/i796.json`) shows the same.
- `getEffectiveMissionType` describes itself as "the version getEffectiveArtifact names for the same id". `getEffectiveArtifact` cannot be reached for `mission_type`.

**Fact: the two scopes fail differently.**
- **Pack scope:** all thirteen item operations, generic and literal, answer the **same schema**, `schemas/Artifact.yaml`, a `oneOf` with exactly one kind-named member. The members include `asset`, `skill`, `glossary`, `agentProfile`, `missionType` and `routingCatalog`. Nothing fails to decode. The six literal GETs add no representation; they are redundant addresses. Their stated purpose is placement in a service module: `RoutingCatalogs` tag, "Its own tag, so that the :artifacts-edge module implements it in a controller of its own".
- **Activation scope:** the representations differ.
  - The generic read answers `EffectiveArtifactRead`. It carries standing (state, level, pack, required) and "embeds no body: its _links.artifact is the pack-scoped read".
  - The literals answer content: `EffectiveAgentProfileRead`, `EffectiveSkillRead`, `EffectiveAssetRead`, `EffectiveGlossaryContextRead` and `EffectiveRoutingCatalogRead`.
  - `getEffectiveMissionType` answers a plain `Artifact` with **no state and no ETag**.
  - The decode failures Keystone verified live here.

**Interpretation: the common cause.** The contract uses the path to select a **representation**, and an **implementing module**, rather than to identify a **resource**.
- One resource, "artifact *K/id* under activation *A*", has two legitimate representations: its standing (metadata) and its content.
- ADR-0074's rule, "a kind gets a literal path only where its body needs one" (`docs/adr/0074-…md:88`, decision 10), resolved that by giving the content a second operation at the same address. It did not give the content and the standing distinct addresses.
- Because the `kind` slug is open, every literal path added afterwards silently carves a hole out of the template.

**Interpretation: the ADR-0007 / ADR-0021 tension hid the defect; it did not cause it.**
- A consumer following `_links` (ADR-0007) never builds the colliding URL.
- A generated client (ADR-0021) builds every URL from templates and does.
- So the defect was invisible to the consumer model the ADRs named, and surfaced only for the consumer model they adopted (#796, found by SG-3).
- The module-driven tags (Keystone §6) explain why pack scope grew six redundant literals.

**Recommendation.** Treat this as one defect with one invariant, and do not fix twelve instances:
- **Invariant:** in each scope, a URL and method resolve to exactly one operation.
- **Invariant:** a path parameter's schema admits only the values its operation answers.

The candidate reconciliation is in §5.

### F2 [HIGH] The collision removes the only per-item standing read for a mission type, and Core compensates

**Fact.**
- `getEffectiveMissionType` is "answered whatever the type's state under the activation" and carries no state.
- `getEffectiveArtifact`, which carries state, is shadowed for `mission_type`.
- Core therefore pages the whole effective list to learn whether one mission type is in force: `spec-kitty@754771487d:src/specify_cli/core/charter_provider.py:290-296,360-370` (`_in_force` → `list_effective_artifacts(kind=mission_type, state=active)`).

**Interpretation.** This is the compensatory consumer machinery D1 forbids. Its cause is a missing address in Charter, not a Core choice.

**Recommendation.** Remediate in Charter: give the per-item standing read an address for every kind (§5). Core's paging then retires.

### F3 [MEDIUM] K7 verified, with a refinement: the second consultation read keeps one behaviour, and Core re-derives it

**Fact.**
- ADR-0088 decision 2 (`docs/adr/0088-…md:111-114`): "`ActionContextWalk.walkConsultation` is the one walk. `getEffectiveActionContext` stays as a consumer entry point". It keeps one behaviour apart: a mission type not in force answers no items.
- The two operations answer different schemas, `EffectiveActionContext` and `EffectiveConsultationContext`.
- The action read lacks `agentProfile`, `consult` and `include=not_listed`. #784 would add `agentProfile` to it.
- Core main calls **both**: `charter_provider.py:231` for a step and `:239` for the project. It checks `skipped.mission_type_not_in_force` itself (`:232`), so it already re-derives the one distinguishing behaviour.
- Wayfinder `charter-domain.md:441-459` (Decided) says the dimensions are "complementary contextual dimensions, not necessarily separate resolution mechanisms".

**Interpretation.**
- The action read is a duplicate capability whose only distinction is already visible in the consultation answer (`skipped.missionTypeNotInForce`).
- Keeping both breaches deterministic resolution by shape, not by content: two askers of the same question get differently shaped answers.

**Recommendation.** I concur with Keystone:
- Redirect #784.
- Retire `getEffectiveActionContext` in the same breaking 0.x minor as F1. A step consultation becomes `GET /activations/{a}/context?missionType=&action=`.
- Do not add a mission-keyed alias.

### F4 [MEDIUM] A parallel containment tree for mission-type steps

**Fact.** A step under an activation has two address families:
- `/activations/{a}/artifacts/mission_type/{mt}/steps/{stepId}` (`getEffectiveMissionStep`), in snake_case under `artifacts`;
- `/activations/{a}/mission-types/{mt}/actions/{action}/{context|prompt|profile-selection}`, in kebab case. `action` is the step id: the step read judges "a step no version of the closure holds a 404 action_not_found, judged as getEffectiveActionContext judges it".

There is no `/activations/{a}/mission-types/{mt}` resource, so the second family hangs from a container that does not exist.

**Interpretation.**
- D4 asks for finer artefacts to be reached through their containing resource. Here the computed views of a step are not reachable from the step.
- The step's prompt is served twice: in the step read's prompt files, and in `getEffectiveStepPrompt`. That needs checking for duplicated knowledge; I did not verify that the two bodies are identical.

**Recommendation.** Decide per view:
- whether it is a sub-resource of the effective step (`…/steps/{s}/prompt`);
- or a consultation with stated dimensions: context, and possibly profile-selection.

Do this in the same minor as F1/F3, not piecemeal.

### F5 [HIGH for D3/D4 journeys] A canonical address that does not resolve for one class of pack

**Fact.** `contracts/charter/paths/packs_packId.yaml` (`getPack`, main lines ~262-270): an identifier that matches no configured pack is 404 `pack_not_found`, "and so is a built-in pack, which is read-only and has no registration summary". "The pack collection, GET /packs, is not declared."

**Interpretation.**
- The pack's classification determines whether its canonical address exists. That is exactly what D3 says a label must not determine, and it breaks D4's "each … aggregate root has an unambiguous canonical address".
- The cause is that `getPack` answers a **registration** representation (`PackRegistration`), not the **pack**.

**Recommendation.**
- `/packs/{id}` should answer the pack for every configured pack.
- Registration status belongs at `/pack-registrations/{id}`, which already exists.
- Coordinate with the provisioning lens (ADR-0065 D3, #773, #818).

### F6 [MEDIUM] Pack identity is stated two ways in one contract

**Fact.**
- `parameters/PackId.yaml`: the registry name, "It is not the pack.yaml's pack_id."
- `getPack`, `getPackArtifact` and `deletePack` all judge the identifier "by name or by declared pack_id".

**Interpretation.**
- Either two identifiers resolve one pack, so there is no single canonical address, or the descriptions are stale.
- A generated client cannot tell which applies.

**Recommendation.** One identifier per pack in the address. If the other is needed, expose it as data on the pack's representation, not as an alternative key.

### F7 [LOW] Duplicated list capabilities with different representations

**Fact.**
- Per-kind list GETs (`…/artifacts/asset`, `skill`, `glossary`, `routing_catalog`) are "unpaged and unfiltered", while the generic `?kind=` list is paged and stateful (`EffectiveSkills` tag text).
- Under an activation, `?kind=asset` is a 400 and the per-kind list is the only list (ADR-0074 decision 9, amended).

**Recommendation.** Fold this into the F1 reconciliation: one collection read per kind per scope. Discovery across kinds stays on the generic list with `_links`.

### F8 [MEDIUM] What the contract assumes of Core semantics

Each item is marked fact or interpretation.
- **Step ids (fact).**
  - The `action` dimension exists only under a mission type ("an action without its mission type is 400", `getEffectiveConsultationContext`).
  - The contract carries nothing about the executable meaning of steps: no `code_producing`, lanes or work packages as semantics. My grep found "work package" only in examples and the changelog.
  - *Interpretation:* that is correct for Charter. The inference of `code_producing` from a step named `implement` is Core's own debt (Keystone §5, K13), not a contract gap.
- **Workspace pointer (fact).**
  - Absent from the contract, which is correct: it is consumer configuration (K13, D7/D8 still open; I assume no outcome).
  - What *is* present is `Charter-Worktree`, required on every response: "The opaque id of the worktree the service serves" (`headers/CharterWorktree.yaml`, ADR-0011, "one daemon per worktree", amended by ADR-0086).
  - *Interpretation:* the header's meaning presumes a service colocated with one Core worktree. That contradicts D4's "Charter is an independently useful service, not an extension of the Spec Kitty CLI". It is a question for the Architect, not a defect to patch.
- **Mission-keyed reads (fact).** These sit on the mission-keyed tree (F4):
  - `getEffectiveActionContext`;
  - `getEffectiveStepPrompt`;
  - `selectAgentProfileForStep`.
  - Mission type and step are Charter-authored material, so keying by them is legitimate. Making them the **only** path to a capability is not, per Wayfinder `charter-domain.md:445`: "must not be prerequisites for governance resolution". `getEffectiveConsultationContext` already satisfies this for context; the prompt and profile-selection reads should be checked the same way.
- **Context vocabulary (interpretation, partially verified).**
  - `env` accepts only facets "the closure's packs declare" (`schemas/ActivationEnvironment.yaml`; an undeclared facet is 422).
  - I found no read that lists the facets an activation's closure resolves; my grep of `paths/` found facets only in the two profile-selection paths.
  - An independent consumer would have to learn "documentation" or "implementation" out of band. That fits D2 (no universal schema) but strains journey 3.

### F9 [LOW] `/meta` is already present in substance; do not add it for its own sake

**Fact.**
- `getPack` answers metadata: identity, version, revision and links.
- `getPackDocument` (`/packs/{p}/doc`) answers README content.
- `getEffectiveArtifact` is in effect "effective metadata" with a link to the authored body.

**Interpretation.** D4's `/meta` convention is the natural name for the activation-scope standing read that F1 displaces (§5). Elsewhere, renaming existing reads to `/meta` would be proxy work.

## 3. Where my lens does not apply

- I did not run the generated clients. The decode failures (Python `ValidationError`) rest on #796 and Keystone's ✓ marks, not on my reproduction. My own verification is limited to contract text.
- Whether ADR-0065 D3 and the built-in level guarantee anything meaningful is the provisioning lens's question. F5 covers only the addressing consequence.
- I did not judge whether the `Artifact` `oneOf` envelope is a "universal DTO" in D4's sense. It is a discriminated union per kind, already released. I treat it as existing material, neither endorsed nor condemned.
- K6 (compatibility knowledge outside the contract) bears on journey 7, but I did not re-verify it.
- I did not assess D2's activation identity semantics beyond the contract surface.

## 4. Journeys (commission §7)

1. **Register and apply governance material to a project: coherent for org/project packs, strained otherwise.**
   - A whole-pack PUT, plus activation writes and selections, carries it.
   - A built-in pack can be neither registered nor read at `/packs/{id}` (F5, #773).
2. **Two activations over shared offerings: coherent.**
   - `/activations/{id}` is opaque per activation. Its closure draws on configured packs, and the ETag is per activation revision.
3. **Different guidance for documentation and implementation under one activation: strained.**
   - `env` facts mark items applicable or inapplicable, "change no item", and must be pack-declared.
   - There is no discovery read for facets (F8).
   - The answer differs by marking, not by set. That is consistent with ADR-0088 direction 1, but the consumer must know the vocabulary out of band.
4. **Discover a pack, inspect its metadata, retrieve an artefact: strained.**
   - Discovery is `/offering`, since there is no `GET /packs`.
   - Metadata is refused for built-in packs (F5).
   - Pack identity is ambiguous (F6).
   - Artefact retrieval works in pack scope, because the colliding literals share one schema (F1).
5. **Effective governance from an independent consumer without Core: strained.**
   - Consultation works.
   - The per-item effective read fails for six kinds in generated clients.
   - A mission type's standing is reachable only by paging (F2).
   - A direct HTTP consumer can only work out which operation answers a URL from server precedence, against documented refusals that cannot happen.
6. **Replace a read-only offering through provisioning without adopting it: outside my lens** (provisioning lens).
   - The contract point: the activation's ETag and revision cover the closure's packs. Whether replacement is "adoption" depends on pinning, which ADR-0085 says is "not yet honor[ed]" (K16).
7. **Consume a new contract without compensatory machinery in Core: strained today, coherent after F1–F3.**
   - Core's paging (F2), its dual consultation calls (F3) and its avoidance of the generic read (Keystone K4, #8373) are all compensations for Charter addressing.
   - Each retires once Charter is remediated. That is D1 working as intended.

## 5. Candidate reconciliation, retirements, gaps and questions

### Candidate addressing reconciliation

This is a candidate, not prescribed. Paths are illustrative.

**Invariants (the guarantee):**
- (a) One operation per URL and method in each scope.
- (b) A path parameter admits only values its operation answers.
- (c) Every independently retrievable resource has one canonical address per scope, authored (`/packs/{p}/…`) or effective (`/activations/{a}/…`). This keeps ADR-0074 decision 12's twin rule.

**Candidate shape:**
- **Content at the item address.** Each kind's item is addressed `…/artifacts/<kind>/{id}` as a literal path for **every** served kind, answering that kind's own schema. There is no templated item read at that position. The `kind` token stays as the path segment, so a client that knows a kind can form the path without a templated operation.
- **Uniform standing at `/meta`.** The kind-generic, bodyless standing read moves to `…/artifacts/{kind}/{id}/meta`, with one schema for every kind (`EffectiveArtifactRead` under an activation). It collides with no literal path, because no literal ends in `/meta`. This restores the per-item standing that F2 lost, and uses D4's `/meta` convention where it earns its place. In pack scope it is optional.
- **Collections.** There is one list per kind, plus the generic `?kind=` list, whose items link (`_links.self`) to the canonical item. That list is the iterative-deepening entry, and hypermedia is the discovery aid, not the only route.
- **Consultation.** `/activations/{a}/context` is the one consultation read. The mission-keyed tree is retired or re-homed under the effective step (F3, F4).
- **Packs.** `/packs/{id}` answers the pack for every configured pack. Registration state stays at `/pack-registrations/{id}` (F5). There is one pack identifier (F6).
- **Kind enum.** The `kind` parameter on `/meta` and on `references` is an enum derived from the kernel's served set. That also discharges K10's hand-kept `SERVED`/`LITERAL_ITEM_KINDS`.

**Minimal alternative.** #796 option 1 makes the shadowed kinds unrepresentable on the templated read. It closes the generated-client failure with the least change, but leaves two addressing models and does not restore F2. It is acceptable only as an interim step if the breaking minor is distant.

### ADRs this would qualify or supersede

These are Charter's records, and Charter decides.
- **Superseded in part:**
  - **ADR-0074**: the read-tree premise "one item read serves every kind … literal path only where its body needs one", and decision 10's "the templated item read does not render them". Decision 12 (twins) and decision 13 (identity, not file path) stand.
  - **ADR-0088** decision 2: "`getEffectiveActionContext` stays as a consumer entry point".
- **Qualified:**
  - **ADR-0007**: REST stays the contract of record, the OpenAPI document is authoritative, and hypermedia is not compulsory. This follows D4.
  - **ADR-0021** D1/D2: the generated client is a convenience view of the contract, not a second authority.
  - **ADR-0019**: the pack resource model, for F5/F6.
  - **ADR-0011**: the meaning of `Charter-Worktree`, as a question.
- **To reconcile:** ADR-0065 D3, through the provisioning lens.

### Candidates for retirement

- The six pack-scope literal GETs, whose schema is identical to the generic read (F1).
- The templated item reads at their current position, together with their unreachable refusal text.
- `getEffectiveActionContext` (F3).
- The duplicate unpaged per-kind lists (F7).
- The hand-kept `LITERAL_ITEM_KINDS` and `SERVED`.
- In Core, after the remediation is released: the `_in_force` paging and the dual consultation calls.

### Genuine missing capabilities and guarantees

- Per-item effective standing for every kind (F2).
- A pack read that works for every pack (F5).
- Discovery of the context facets an activation resolves (F8). This is a question first; it is not shown to be needed beyond journey 3.

### Questions for architectural judgement

1. Is the per-kind literal item address, as against one templated item read with a discriminated envelope, the Architect's reading of "canonical address per resource"? D4's `/packs/{id}/procedures/{slug}` illustration suggests per-kind addressing, with kind as a path noun.
2. Should step-keyed computed views (prompt, profile-selection) be sub-resources of the step, or consultations?
3. Does `Charter-Worktree` survive "independently useful service"?
4. Should the remediation ride the same breaking 0.x minor as K4 and K7? Keystone says yes; it is not on the 4.0.0 path.

## 6. Verdict

D4 is coherent with the contract's evidence, and the contract does not yet meet it. The twelve collisions are one defect:
- The path selects a representation (standing or content) and an implementing module, instead of identifying a resource.
- An open `kind` slug lets every literal added later carve a silent hole in the template.
- ADR-0007's hypermedia model hid this; ADR-0021's generated clients exposed it.

The fix is an invariant, not twelve patches:
- one operation per URL and method;
- parameters that admit only what their operation answers;
- content at the item address and uniform standing at `/meta`;
- one consultation read.

The same remediation removes Core's compensations (F2, F3) as D1 intends. It also exposes one D3/D4 conflict the contract already carries: a built-in pack has no readable canonical address (F5). None of this is a 4.0.0 prerequisite; the pinned rc.6 journey stands. I recommend no reconsideration of D1–D4.
