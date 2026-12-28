---
okf_version: "0.2"
title: "Operation Left Luggage, lens 4: consumers and compositions"
description: "The candidate direction against Wayfinder's architecture, compositions A and B against four situations, which records need shared custody, and an illustrative first-slice contract."
doc_status: draft
updated: 2026-12-28T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, left-luggage]
related:
  - research/operation-left-luggage-2026-12/evidence
  - research/operation-left-luggage-2026-12/debrief
---

*Research evidence, kept as returned by the delegate. Not architecture and not
a decision. Core `open-kitty/spec-kitty` is cited at
`b003da20c0d9b6eda133e7eff71d01554faa7fd8`; code paths are relative to that
repository's root. The [debrief](../debrief.md) is the session's reading of it.*

# L4: Consumer and composition comparison

Lens: CONSUMER AND COMPOSITION COMPARISON. Design and research only; nothing was changed in any repository.

Pins: Core `open-kitty/spec-kitty` at `b003da20` (clone `/home/user/open-kitty/spec-kitty`); Wayfinder `/home/user/wayfinder` at `c8db22f` (branch `research/undertaking-custody-boundaries`, off main `ee9d5ee`); Events `open-kitty/spec-kitty-events` cloned read-only into the scratchpad, main at `8f2c59a2`. I also read `service-v0.1.0-rc.5` = `c4ae9879` and the cut commits `8e3000d9` and `cc4ec683`. Wayfinder issue #180 was read through the REST API. I could not read Events #455, so its content comes from the commission's summary.

Markers: **[O]** observed by running, **[R]** read in code or docs at the pin, **[I]** my interpretation, **[Rec]** recommendation. Wayfinder standing words (Decided, Candidate) are quoted from the page cited.

---

## 1. Summary

1. [I] Most of the candidate direction matches Wayfinder text that is already Decided. Workspaces are places, not identifiers. A destination that cannot be determined is refused. Finding is not authority. No second set of records is started silently. Endpoints are not services. Problem descriptions follow RFC 9457. No artefact route returns to Events. Its new contributions are three: **undertaking identity** as something custody holds; **authored working material** as a distinct custody object; and the **A/B composition rule** ("a local binding must not bypass a shared authority").
2. [I] There are three real tensions with Wayfinder text:
   - Wayfinder's custody row covers *contributions and results in the Target and Contribution roles*. Spec, plan and task files appear on information-ownership as *derived representations* of coordinating work's facts ("a plan document", "Task files, prompts"), not as custody objects.
   - The "custody covers all three places" reading of who keeps coordination records is in tension with the 25 Dec rulings that give Events the persistence and layout of event records. The candidate direction implicitly takes the three-way split for event facts.
   - Charter's addressing guarantee says "a universal artefact-body DTO is not necessary". A generic content route needs the "actual transfer/export journey" justification, which #455 can supply.
3. [R] Core at `b003da20` already holds the ingredients of a first slice:
   - one kind/partition classifier (`src/mission_runtime/artifacts.py:63-147, 187-268, 270-375`);
   - a read-surface resolver for each kind (`src/mission_runtime/resolution.py:3998`);
   - definition-declared artefact patterns (`src/runtime/next/mission_definition.py:331-336`);
   - git-object reads without a checkout (`src/specify_cli/missions/_read_path_resolver.py:2112-2142`).

   All of these are keyed by **slug and checkout path**, not by identity. The classifier infers the Mission from the path (`artifacts.py:518-540`), and the resolver walks `kitty-specs/*/meta.json` (`src/specify_cli/context/mission_resolver.py:239, 643`). The candidate direction forbids exactly that.
4. [R] Artefact reads have moved twice and been cut once:
   - the bundled dashboard in Core, removed by #5530;
   - Core's Java Mission Status service (#957/#5533, `kitty-specs/mission-status-artifact-reads-01M57KY3/route-inventory.md`);
   - moved to Events (#6117, ADR 2026-10-29-1) and served there up to `c4ae9879`;
   - removed by `cc4ec683` and `8e3000d9` (25 Dec, #380).

   Events located Missions by walking `kitty-specs/<name>/meta.json` under a project root (`FilesystemMissionArtifactSource.java:24-70, 179` at `c4ae9879`). That is the Core-layout knowledge the Architect has since ruled out for Events.
5. [I] **A against B turns on one question: is custody a module of the composed product, or an independent component?**
   - The Events precedent (in-process binding superseded on 26 Dec) was the removal of a **second implementation** (the Python domain package) of an independent component's authority. It was not a ban on in-process adapters.
   - Composition A has one implementation behind two adapters, so the precedent does not exclude it.
   - If custody is an independent component, the same precedent ("within the open kitty ecosystem, we use the client") points to B for every consumer, Core's CLI included.
6. [I] In the existing Git arrangement the **shared authority for authored material is the Git remote and its refs, not a process**. B's "one running authority" only adds consistency in situation (iii) if it is network-hosted. That is the shared-service design Events #417 defers. A loopback B adds a process and buys nothing over A.
7. [Rec] Design the first slice as composition A:
   - one custody domain service in the Spec Kitty product;
   - a CLI verb with `--json` and a loopback HTTP adapter with a published OpenAPI;
   - both adapters mapping one refusal enumeration.

   Make the binding a property of the **undertaking's declared arrangement**, not of the install. Where an arrangement names a shared custodian, the local binding routes to it, or refuses with "custodian unavailable". It never falls back to local files. B is kept as the realisation for a hosted shared custodian, when a demonstrated need appears.

---

## 2. Wayfinder's architecture against the candidate direction

### 2.1 Where it already matches

| Candidate direction | Wayfinder text | Standing |
|---|---|---|
| Logical capabilities, not mandatory services | "The responsibilities are **logical**. They are not packages, repositories, processes, services or deployment units" (`logical-architecture.md:35-42`); "Responsibilities must earn their existence" (Clear Deck 2.6, cited at `logical-architecture.md` notes) | Decided |
| Spec Kitty stays the product composition | The spec-kitty repository "may fulfil" product composition "as a product role, distinct from Core's domain responsibility"; "These distinctions do not imply separate deployable applications" (`logical-architecture.md:532-640`, disposition of 19 Dec) | Decided |
| Workspaces are places to perform, not durable identifiers | *Providing places to work*: "Does not own: Anything that must outlive the environment" (`logical-architecture.md:63`); "an environment may be removed without ending the work" (`placement-and-lifetimes.md`, *Things that end separately*) | Candidate (row) / Decided (lifetimes) |
| Filesystem/Git ops are not artefact ops; no path-derived identity | "Meaning, place and environment … are separate concerns"; "A repository or a worktree is one realisation of this concern … not where files live" (`work-context.md` audience note and *Boundaries*); roles "independent of physical placement, execution topology and storage mechanism" (`placement-and-lifetimes.md:47-55`) | Decided |
| Refusals: absent, inaccessible, invalid scope | "a missing or inaccessible destination is reported distinctly from an empty one"; "a destination that cannot be determined is refused, not defaulted" (`placement-and-lifetimes.md:133-143`); "unreachable is not empty" (`candidate-realisations.md` third structural choice) | Decided / Candidate |
| Not a second authority over progression or governance | Custody "makes no decision about the work" (`work-context.md`, *Responsibilities*); "Holding is not deciding"; the keeper "does not acquire the meaning" (`information-ownership.md:125-150`) | Candidate wording, Decided seat |
| Neither composition permits a second ledger or two custody definitions | "One authority per fact … A design with two stores each declared authoritative for one fact, and no witness between them, is excluded" (`information-ownership.md`, rule 1); "a second set of records taken as authoritative is not silently started" (`placement-and-lifetimes.md:136`) | Candidate / Decided |
| CLI and HTTP over one domain service; prefer OpenAPI, generated clients | "Endpoints are not services … Several endpoints may delegate to one domain or business service" (`logical-architecture.md:1168-1172`); problem+json (`:1156-1163`); generated clients the default for Charter and Events (`:981-984`, `:1012-1020`) | Decided (as preferences "applied proportionately") |
| No artefact routes return to Events | Disposition of Events 402, section F: "Events must not discover its records by interpreting Core's directory conventions, 'meta.json', or Git topology" (`open-decisions.md:1619-1622`) | Decided |
| A decision referring to an artefact revision keeps it distinguishable | Disposition "naming the content identity and the basis of authority"; presence answers "present as accepted / changed since acceptance / absent / not established" (`information-ownership.md` table; `placement-and-lifetimes.md:440-452`) | Candidate |
| Keep today's file-based arrangement initially | "Git is a tactical choice, not a requirement of the domain"; "a configurable storage location never means untracked local files. In a Git-backed deployment, coordination records are still committed and pushed" (`candidate-realisations.md:286-301`) | Confirmed 29 Nov, kept as a statement about the arrangement |
| An undertaking storage domain | Architect, 25 Dec: the listing and stream "stay as a stated exception, pending an architectural decision (likely an undertaking storage domain)"; Operator: "they will likely move to the mission/undertaking storage domain / module. Still undecided. The specs, plans, etc. are still written as now" (`context/architect-rulings-2026-12-25-events-reads-and-storage-boundary.md`; `open-decisions.md:1600-1612`) | Raised; the question is open |

### 2.2 Where it adds something new

- [I] **Undertaking identity as a custody concern.** Wayfinder says who is the *authority* for the Undertaking's Objective, scope and accountable party: the accountable party (`information-ownership.md:57`). It treats "Metadata of a Mission" as a derived representation. It says nothing about **who mints and answers for the identifier** that every component addresses by. Since 25 Dec that identifier is `mission_id` for Events. The candidate direction gives custody the identifier, which is new. It should be stated as "custody holds and resolves the identifier". It should not say that custody is the authority for the Undertaking: that authority stays with the accountable party.
- [I] **Authored working material** as a named class held in custody, distinct from the Target's product files, contributions and Events' history. Wayfinder has the roles and the facts. It has no object for "the undertaking's documents", which today live in the Target repository but are not product.
- [I] **The composition rule** ("a local binding must not bypass a shared authority"; identical refusals in both bindings). Wayfinder has the D7 table for an *established governance provider* (`logical-architecture.md:1046-1058`). The candidate direction applies the same shape to custody, which is new: no provider established leaves ordinary local operation; an established provider that is unavailable is reported and never treated as absence.
- [I] **A storage adapter for artefact operations** that exposes no arbitrary host-file access. Wayfinder's "consumer owns safe local application (path containment, for example)" (`logical-architecture.md:1040-1042`) is the nearest text. The candidate direction puts containment **inside the custody domain boundary**, not in the consumer.

### 2.3 Where it conflicts or needs reconciling

| # | Tension | Wayfinder text | Candidate direction | [I] Reading |
|---|---|---|---|---|
| C1 | **What custody holds** | Custody of contributions and results: "Holds what work produced, in the Target and Contribution roles" (`logical-architecture.md:64`). Plan and task files are listed as *derived representations* of arrangement state and Work Package statement (`information-ownership.md:58-59`). | Custody holds the undertaking's authored working material (spec, plan, tasks …). | They can be reconciled. Keep the **content** (the authored document, in custody) apart from the **facts drawn from it** (arrangement state and Work Package identity, coordinating work's authority). A task file is custody material; whether WP03 exists and where it stands is not. Wayfinder needs a sentence that says this, or the custody row grows unnoticed. |
| C2 | **Seat** | "Custody remains seated within the work context" and "No domain is added" (Clear Deck 2.3; answers of 11 Dec, `work-context.md` *Sources*). | "Undertaking custody" is named as a logical capability next to coordination and workspace infrastructure. | It is compatible if "undertaking custody" is read as a *realisation grouping* inside work context, not a new domain. It conflicts if it is read as a new domain or bounded context. The Wayfinder PR should say which. |
| C3 | **Who keeps coordination records** | Two Candidate readings: three-way split, or custody covering all three places (`information-ownership.md:153-189`; `open-decisions.md:112-158`). | Undertaking artefacts are distinct from Events' history; "neither permits … a second ledger". | Since 25 Dec Events owns the persistence and layout of event records (`open-decisions.md:510-524`). So the "custody keeps all facts" reading survives only as a statement about *logical* keeping, with Events realising it for event facts. The candidate direction takes the three-way split **for event facts**. For authored material in the Coordination role (review-cycle files, acceptance and issue matrices) the question stays open. The worklist entry should record this narrowing, or ask the Architect whether it is intended. |
| C4 | **Events "services only" and the in-process binding** | "Services only" covers reads (25 Dec). The in-process binding of "one contract, two bindings" is superseded (26 Dec) (`open-decisions.md:500-545`). | Composition A is an in-process domain service with CLI and HTTP adapters. | §4.5 below: the precedent is about a second implementation of an independent component. It does not exclude A for a module of the composed product. |
| C5 | **Generic content representation** | "A universal artefact-body DTO is not necessary … A raw representation 'may be justified for an actual transfer/export journey'" (`logical-architecture.md:1222-1228`; a guarantee of *Charter's* contract). | A content read for any eligible artefact. | This is Charter's guarantee, not a binding rule for custody. Read as a convention, it asks the slice to justify a raw read by a real journey. The #455 read-only viewer is such a journey. Typed semantic access (for example parsed WP frontmatter) belongs to the owning contract, not to the raw read. |
| C6 | **Presentation and mediation** | "Do not prescribe a dedicated UI backend, API gateway, orchestration service or compulsory mediation through Core" (`logical-architecture.md:296-300`). | An HTTP API, possibly hosted by the Spec Kitty product. | The custody API is a capability with its own authority (what material is held), not a UI backend. It must not grow presentation fields (lane counts, progress); the route inventory shows the dashboard's appetite for them (R01, R16, R18). |
| C7 | **Identity from a checkout path** | Roles are independent of physical placement; "Finding is not authority" (`placement-and-lifetimes.md:96`). | "Must not infer undertaking identity from a checkout path." | This is not a conflict with Wayfinder. It conflicts with **Core today** (§3.2). |

---

## 3. Core's current read surfaces for artefacts (what a first slice would wrap)

Scope: enough to know what a slice wraps. The full I/O trace belongs to another lens.

### 3.1 What exists

| Surface | Where | What it does | Addressing |
|---|---|---|---|
| Kind taxonomy and partition | `src/mission_runtime/artifacts.py:63-147` (21 kinds), `:187-235` (`_PRIMARY_ARTIFACT_KINDS`), `:237-258` (`_PLACEMENT_ARTIFACT_KINDS`, COORD), `:380-412` (`artifact_home_for`) | One classifier: planning and identity kinds (spec, plan, tasks, WP prompts, research, contracts, checklists, decisions ledger, retrospective, meta.json) live in PRIMARY "for every topology". Acceptance and issue matrices, status state, decision log, tracer files and review cycles live in COORD. [R] | By kind |
| File→kind classifier | `artifacts.py:270-339` (basename map), `:341-375` (directory map), `:481-500` (`kind_for_mission_file`), `:518-558` (`_artifact_kind_for_path`) | Classifies a path under `kitty-specs/<slug>/…`. **The Mission slug is read from the path** (`:530-537`). [R] | Path-derived identity |
| Read-surface resolver | `src/mission_runtime/resolution.py:3998-4060` (`resolve_artifact_surface`) | `(repo_root, mission_slug, kind) → ResolvedSurface`. PRIMARY kinds resolve to the primary dir. COORD kinds resolve to the coordination worktree when it is materialised, and raise `CoordinationBranchDeleted` or `CoordinationWorktreeUnmaterialized` otherwise. "CWD-invariant: the canonical primary root is resolved first." [R] | Slug plus repository root |
| Kind-aware read dirs | `src/specify_cli/missions/_read_path_resolver.py:1603` (`resolve_planning_read_dir`), `:1842-1897` (`resolve_partition_read_dir`, which refuses RETROSPECTIVE and has its own authority at `src/specify_cli/retrospective/writer.py:40`) | Per-kind read dir; two degrades return the handed dir. [R] | Slug or dir |
| Handle→Mission resolver | Port `src/mission_runtime/mission_resolver_port.py:66-107` (fail-closed, request-scoped); adapter `src/specify_cli/context/mission_resolver.py:239` (`_iter_mission_dirs`), `:643` (`_build_index`), `:1027` (`resolve_mission`) | Resolves a ULID, mid8 or slug by walking `<repo_root>/kitty-specs/*/meta.json`. Missions without `mission_id` are skipped. [R] | Identity, resolved **through the checkout layout** |
| Branch-only Missions | `_read_path_resolver.py:2112-2142` (`branch_only_mission_metas`) | Reads committed `meta.json` straight from `kitty/mission-*` refs ("read-only git, no checkout"). [R] | Git refs |
| Definition-declared artefacts | `src/runtime/next/mission_definition.py:331-336` (`artifact_patterns`), `:771` (`frozen_definition`, from `<mission>/mission-type/`, fingerprint-verified); used by `src/specify_cli/core/worktree.py:47-107` | Inventories only the files the **recorded definition** declares. Refuses a Mission without a recorded definition (`worktree.py:56-66`). [R] | Feature dir |
| `--json` listing today | `spec-kitty agent mission check-prerequisites --json [--paths-only]`: `src/specify_cli/cli/commands/agent/mission_check_prerequisites.py:509-524`; payload from `validate_feature_structure`, `src/specify_cli/core/worktree.py:110-240` | Returns `available_docs`, `artifact_files` and `artifact_dirs` as **absolute host paths**, plus legacy aliases (`FEATURE_DIR`, `SPEC_FILE` …). It is a prompt aid, not a read contract: no content, no refusal taxonomy, no size or secret policy. [R] | Feature dir |
| Content hashing | `src/specify_cli/dossier/hasher.py:29` (`hash_file`), `:142` (`compute_dossier_snapshot_hash`) | Per-artefact SHA-256 and a snapshot hash. A candidate for a revision identity outside Git. [R] | Path |
| Status reads | `spec-kitty agent tasks status --json` (CHANGELOG 4.0.0rc5 entry, `CHANGELOG.md:1227-1242`) | Status, not artefacts. Superseded for the Events path by S1b (reads through the Events client). [R] | Handle |
| Bundled dashboard | Removed (#5530; migration `src/specify_cli/upgrade/migrations/m_4_0_0rc5_retire_bundled_dashboard.py:1-22`). Its artefact routes had traversal (#4249, `CHANGELOG.md:1678`) and token-leak (#4768) defects. [R] | n/a |

[R] Re-verified Switchyard finding: references to `kitty-specs` at `b003da20` are 317 uses of `KITTY_SPECS_DIR` plus 36 string literals, across 117 files under `src/`. Switchyard reported "334+" at `7b376ae0`. The order of magnitude is unchanged; I did not reproduce Switchyard's counting method, so the two numbers are not strictly comparable.

### 3.2 What that means for a first slice

- [I] **Wrap:** the kind classifier and partition (as *placement knowledge for the Git arrangement*, behind the storage adapter); the read-surface resolver; git-object reads at a ref; the recorded definition's artefact patterns (for **definition-driven eligibility and kind**, avoiding a methodology-specific kind enum).
- [I] **Do not wrap as-is:**
  - Path-derived identity (`artifacts.py:530-537`) and the `meta.json` walk as the only way from identity to location. The custody domain must take `undertakingId` and ask the storage adapter for the undertaking's material. The adapter may still walk `kitty-specs/*/meta.json` in the Git arrangement, as that arrangement's index. It must not be the domain's notion of identity, and no host path may leave the boundary.
  - The absolute-path payload of `check-prerequisites --json`. It is the opposite of the #455 redaction rule.
- [I] Existing refusals map onto the commission's taxonomy (§6): `CoordinationBranchDeleted`, `CoordinationWorktreeUnmaterialized`, `StatusReadPathNotFound`, `MissionSelectorAmbiguous`, `MissionDefinitionNotFoundError`, `MissionDefinitionAlteredError`. Today they are exceptions inside CLI flows, not a published vocabulary.
- [I] Placement routing (`routes_through_coordination`, coordination worktrees) is part of what S1b and S2b retire for *status*. The PRIMARY/COORD partition for *authored material* is not superseded by any slice I could find. It stays the Git arrangement's placement rule until a placement decision changes it. Limitation: I did not find S1b's own scope document at the pin (§9).

---

## 4. Composition A against composition B

### 4.1 The two compositions

```mermaid
flowchart LR
    subgraph A["Composition A: one process per use, two adapters over one in-process domain service"]
        direction TB
        CLI_A["CLI adapter<br/>spec-kitty … --json"]
        HTTP_A["HTTP adapter<br/>loopback, OpenAPI"]
        DOM_A["Custody domain service<br/>identity · eligibility · scope · refusals"]
        SA_A["Storage adapter<br/>Git arrangement: kitty-specs, refs, worktrees"]
        WS_A["Workspace infrastructure<br/>scoped FS + Git primitives"]
        CLI_A --> DOM_A
        HTTP_A --> DOM_A
        DOM_A --> SA_A --> WS_A
    end
    UIa["#455 desktop app / dashboard"] -->|"HTTP + generated client"| HTTP_A
    Agent_a["Harness session / agent"] --> CLI_A
```

```mermaid
flowchart LR
    subgraph B["Composition B: one running authority; the CLI is a client"]
        direction TB
        SVC["Custody service process<br/>HTTP adapter, OpenAPI"]
        DOM_B["Custody domain service"]
        SA_B["Storage adapter<br/>its own configured root or clone"]
        SVC --> DOM_B --> SA_B
    end
    CLI_B["CLI<br/>generated HTTP client"] -->|"HTTP"| SVC
    UIb["#455 desktop app"] -->|"HTTP"| SVC
    Agent_b1["Local session"] --> CLI_B
    Agent_b2["Cloud session"] -->|"HTTP, if network-reachable"| SVC
```

*[I] Both diagrams are logical. In both, the domain service holds the only definitions of eligibility, scope and refusal. Only the transport between the CLI and the domain service differs.*

### 4.2 The four situations

| Criterion | (i) #455 desktop and loopback dashboard | (ii) Local, ungoverned, single developer, offline | (iii) Shared human/agent workspace (several sessions, cloud and local, concurrent) | (iv) Existing Git arrangement (kitty-specs on target and coordination branches, lane worktrees, fresh clones) |
|---|---|---|---|---|
| **Deployment** | A: the app runs `spec-kitty … serve` (HTTP adapter) or a library entry point, one per project, next to the Events read service it already starts. B: the same process, but it must also be running for every CLI read. Equal for the app; B costs more for the CLI. | A: nothing to start; the CLI reads in-process. B: a service must be started or auto-spawned on each read (ports, tokens, lifecycle). The Events precedent names this cost: "every read needs the service running" (option text, 25 Dec). **A clearly.** | A per session: each session reads its own checkout. B with one authority: a **network-hosted** service with authentication and project registration, i.e. the shared-service design Events #417 leaves to future design (`open-decisions.md:1638-1646`). A loopback B cannot serve cloud and local together. | A: wraps the existing resolver and git reads in the user's repo. B: the service needs its own clone or access to the user's repo. "A separate owned checkout is not intrinsically an invalid writer" (25 Dec) permits that, but it doubles the checkouts to keep in step. |
| **Consistency** | Read-only; staleness lies between the working tree and the committed ref. Both need a `source` stamp (working tree or ref@commit). | Single writer; no issue. | Git is the consistency mechanism today (push/fetch, merge). A hosted B gives read-your-writes across sessions, **only if all writes go through it**. Otherwise it is a second view of Git. | Material is split across PRIMARY (target branch) and COORD (coordination branch or worktree). A fresh clone has no coordination worktree, so `CoordinationWorktreeUnmaterialized` (`resolution.py` docstring). Both compositions inherit this. Revision reads come from git objects. |
| **Access control** | Loopback, Host/Origin guard and bearer token (the #455 proposal). The same in both. | OS user; nothing more. | B must authenticate sessions and authorise per undertaking. Wayfinder: "Finding is not authority" (I-07); "Being able to write a destination is none of the four and establishes no authority". A needs no new authority: it inherits Git's. | Repository permissions. Neither composition may widen them. |
| **Ergonomics** | Same OpenAPI; the generated client is the same. | A: `spec-kitty artefacts list --undertaking <id> --json` works with nothing running. | A: each session sees its clone's state, labelled. B: one view, but it fails when the network or the service is down. | A: works from any checkout; already "CWD-invariant" (`resolution.py:4033-4035`). |
| **Failure modes** | Service not started; the port is taken; a stale token (dashboard history #4768). | B: the service is not running, which is a failure that A cannot have. | B: unreachable service. It must be reported as "custodian unavailable", never as empty (D7 shape; "unreachable is not empty"). A: stale local clone, which is presented as current unless stamped. | Coordination branch deleted, worktree unmaterialised, branch-only Mission (`_read_path_resolver.py:2112`), ambiguous handle. |
| **Enforcing "a local binding must not bypass a shared authority"** | n/a (single project, local). | n/a: no shared authority is established, so this is ordinary local operation. | **This is where the rule bites.** The undertaking's arrangement must *declare* its custodian. When a shared custodian is declared, A routes to it (it becomes B for that undertaking) or refuses. It must not read or write local files instead. When none is declared, Git is the shared authority: reads are stamped with their ref, and writes publish through Git. | Same as (iii). The shared authority is the remote ref. A "bypass" is writing material without committing it, or presenting the working tree as the committed state. |
| **Identical refusals** | One refusal enumeration in the domain. The HTTP adapter maps it to status plus problem `type`. | The CLI adapter maps the same enumeration to the JSON `type` and an exit code. | B: the CLI passes problem+json through, with a generated client and no re-interpretation. | The same. Storage-specific exceptions are mapped once, in the storage adapter, to domain refusals. |

### 4.3 What decides it

- [I] For (i), (ii) and (iv), A is as good or better, and B adds a process with nothing in return.
- [I] For (iii), B is better **only as a hosted shared service**. That is a product and security undertaking: registration, identity scope, isolation, authentication. Wayfinder records it as future design for Events (#417), "not a delivery prerequisite".
- [I] The binding should be chosen **per undertaking arrangement**, not per installation. That is the only form in which "a local binding must not bypass a shared authority" can be enforced: the CLI must know that a shared authority exists for *this* undertaking.

### 4.4 How the rules are enforced, by construction

| Rule | Mechanism [Rec] |
|---|---|
| No duplicated policy | Eligibility, scope, size cap, text rule, secret rule and the refusal enumeration live only in the domain service. Adapters translate transport. In Core, an architectural gate of the kind Core already uses (`tests/architectural/…`, AST-scanned import rules, e.g. the layer ledger cited at `mission_resolver_port.py:14-18`) can forbid file reads of undertaking material outside the storage adapter. |
| Identical refusals | One conformance scenario set run through both adapters (CLI JSON and HTTP), compared field by field. Events did this with goldens against a reference reader (`tests/test_read_service_goldens.py`, named in `8e3000d9`). |
| No local bypass | The arrangement declares the custodian (Git arrangement: none beyond the repository; hosted: an endpoint). Resolution of the binding follows the D7 shape: no custodian declared, ordinary local operation; declared and reachable, use it; declared and unavailable, report it, refuse what needs it, and keep unrelated operations usable. A silent fallback to local files is excluded ("a second set of records taken as authoritative is not silently started"). |
| No second ledger or custody definition | Custody keeps no event facts. Listings exclude Events' records (`status.events.jsonl`, `status.json`), as Events itself did at `c4ae9879` (`ArtifactListing.yaml`). Status, reviews-as-recorded and claims come from Events' read service. |

### 4.5 The Events precedent: what it implies for custody, and what it does not

[R] What happened:
- **25 Dec:** "Services only" covers reads. Core reads status through the Events read service and client, "not by parsing `status.events.jsonl` in-process". This "narrows 'one contract, two bindings' for Core's reads".
- **26 Dec:** the Java services become Events' sole implementation; the Python Events domain package is retired; "the in-process binding of 'one contract, two bindings' … [is] superseded"; custom clients are still permitted (`open-decisions.md:500-545`; `context/architect-ruling-2026-12-26-events-full-cut.md`).

[I] What it implies:
- **There is one implementation of an authority.** The superseded in-process binding was a *second implementation*, the Python models and reducers, of what the Java service decides. Custody must likewise have one implementation of eligibility, scope and refusal. A CLI with its own file reader next to an HTTP service, or a Java service with a Python mirror, repeats exactly what was superseded.
- **Another component's storage is never read directly.** If custody becomes an independent component with its own storage layout, consumers (Core included) must not read that storage directly. That is the custody analogue of "not by parsing `status.events.jsonl`".
- **Breaking changes are acceptable; broken software is not.** That supports designing the slice cleanly, without restoring the Events-era contract for compatibility.

[I] What it does not imply:
- It does **not** forbid composition A when custody is a module of the composed product and the CLI and HTTP adapters share one implementation in one codebase. "Endpoints are not services" (Decided) already allows several adapters over one service.
- It does **not** say who hosts custody. Events was ruled an independent component ("each component / domain is useful on it's own"). Whether custody is a module of Core or of the product composition, or an independent component, is the open question that decides A or B.
- It does **not** transfer to custody Events' "configured root, with no git" storage boundary. For Events that boundary keeps a recorder out of Core's topology. Custody in the Git arrangement *must* read Git, through workspace infrastructure's Git primitives. That is a storage-adapter concern, not a domain concern.

[Rec] Record in the Wayfinder PR that the Events precedent constrains custody to **one implementation per authority**, and to **client-only access to another component's storage**. Say explicitly that it does not by itself choose B.

---

## 5. Which records need shared custody, and which stay native files

[R] marks the Core placement (`artifacts.py` partition and the paths named). The classification and its reasons are [I].

| Artefact kind | Today (Core `b003da20`) | Classification | Reason |
|---|---|---|---|
| Spec (`spec.md`) | PRIMARY kind SPEC; `kitty-specs/<m>/` on the target branch | **Shared custody candidate** (stored as files in the Target repo under today's arrangement) | Authored working material, read by people and agents in other sessions (#455). Not product. Its revision matters to later decisions. |
| Plan, research, data model, contracts, quickstart | PRIMARY: FINALIZED_EXECUTION_PLAN, RESEARCH, DATA_MODEL, CONTRACT, CHECKLIST (quickstart) | **Shared custody candidate** | As for spec. C1 applies: the plan *document* is custody material; arrangement state drawn from it is coordinating work's. |
| Tasks index (`tasks.md`, `wps.yaml`), lane state (`lanes.json`) | PRIMARY TASKS_INDEX and LANE_STATE | `tasks.md`: **shared custody candidate** (content). `wps.yaml` and `lanes.json`: **coordination-owned arrangement records**, held as custody files but not authoritative for WP identity or standing | Information-ownership lists "Task files, prompts" as derived representations of the Work Package statement (`:59`). A lane is "an arrangement and not an identity" (`logical-architecture.md` not-fused table). |
| WP prompts (`tasks/WP*.md`) | PRIMARY WORK_PACKAGE_TASK | **Shared custody candidate** for the content. WP identity and standing stay with coordination and Events. | Performers in other sessions read them. Any status fields in frontmatter are not authority (INV-03). I did not verify which fields WP frontmatter still carries at the pin. |
| Decisions (`decisions/index.json`, `DM-*.md`) | PRIMARY DECISION_LEDGER (re-homed from COORD, #5023: `artifacts.py:107-125`) | **Shared custody candidate (contested)** | The decision *document* is authored material. The decision as a *fact with provenance* is the holder's statement, kept in the Coordination role, and who keeps it is open (C3). Revision identity matters most here. |
| Decision log (`decisions.events.jsonl`) | COORD DECISION_LOG | **Events-owned fact (target)**; today a Core-written native file | An event stream. If kept, it belongs with Events' records, not in an artefact listing. [I] Probably within S2b's reach; not verified. |
| Reviews (`tasks/<wp>/review-cycle-N.md`) | COORD REVIEW_CYCLE (`artifacts.py:99-107, 377`) | Narrative: **shared custody candidate** (Coordination role). Verdict: **Events-owned fact** | Events serves "recorded reviews" as factual projections (26 Dec ruling). The assessor's text is authored evidence that readers want (#455 names reviews). |
| Acceptance and issue matrices | COORD ACCEPTANCE_MATRIX and ISSUE_MATRIX | **Shared custody candidate (Coordination role)**; any dispositions they reflect are facts | They are evidence documents. The acceptance is the holder's fact. |
| Checklists (`checklists/**`) | PRIMARY CHECKLIST | **Shared custody candidate** | Authored. |
| Analysis report, research outputs, goals, release record | PRIMARY ANALYSIS_REPORT, RESEARCH_OUTPUT, MISSION_GOALS, RELEASE_RECORD | **Shared custody candidate** | Definition-declared deliverables of non-software Missions. This is a reason to take eligibility from the recorded definition rather than a software-development kind list. |
| `meta.json` identity | PRIMARY PRIMARY_METADATA; the source of `mission_id`, slug, `target_branch`, topology and `coordination_branch` (`_read_path_resolver.py:77-173`) | Split. **Identity (`mission_id`): custody** (holds and resolves). **Placement binding: work context / coordination arrangement state.** Display fields: custody. | Events may not read it (Decided 25 Dec). Custody is the natural answerer of "which undertaking is this, and where is its material". The placement binding is arrangement state ("never local to one working copy", `information-ownership.md:58`). |
| Recorded definition (`<m>/mission-type/`, `provenance.yaml`) | `mission_definition.py:130, 178, 771` | **Charter-owned content; custody holds the recorded copy** | The meaning is Charter's. The record of *which* definition this undertaking executed under is the undertaking's, fingerprinted (Afterimage Q4). Listing it is harmless; interpreting it is Core's. |
| Op records (`kitty-ops/*.jsonl`, `kitty-ops/lifecycle.jsonl`) | Repo root: `src/specify_cli/invocation/writer.py:25`, `lifecycle.py:60-62` | **Events-owned fact (target)**; today native files | Attempt records and outcome reports are operational facts (`information-ownership.md` attempt rows). They are not undertaking artefacts, and Ops are not Missions. Not in the first slice. |
| Status log (`status.events.jsonl`, `status.json`) | COORD STATUS_STATE | **Events-owned fact** | Decided: Events owns their persistence and layout; Core reads through the client (S1b). Excluded from any artefact listing, as Events itself did at `c4ae9879`. |
| Tracer files (`traces/`) | COORD TRACER_FILE | **Workspace-local and disposable, or custody evidence (uncertain)** | They are performer evidence while work runs. Whether anyone depends on them afterwards is not established. A need that was never established is not protected (Clear Deck 2.4). |
| Retrospective (`retrospective.yaml`) | PRIMARY RETROSPECTIVE, with its own home authority (`retrospective/writer.py:40`) | **Shared custody candidate** | Authored after the work. It outlives the arrangement ("Things that end separately"). |
| `baseline-tests.json` | PRIMARY WORK_PACKAGE_TASK (`artifacts.py:310-315`) | **Derived and disposable** (regenerable evidence) | A computed baseline, not authored material. Listing it is harmless; preserving it is not owed. |
| Guidance and charter material (`.kittify/charter/`, doctrine, packs) | Project-level, outside `kitty-specs/` | **Charter-owned** | "Governing content lives in its own source. Only the reference is in the one place / Coordination" (`information-ownership.md` answer row). Undertaking custody holds only references. |
| Workspace-local state (`.worktrees/*` lane and coordination worktrees, owned checkouts, locks, `.kittify/lint-report.json`, session presence) | Various; owned checkouts are "never persisted" (`owned_checkout.py:1-10`) | **Workspace-local and disposable** | Places to perform. "Anything that must outlive the environment" is excluded from *Providing places to work*. |
| Target product files (`src/…`, docs) | The Target's tree | **Native files in the Target** (custody of contributions and results, *not* undertaking custody) | The candidate direction keeps them distinct. They are not listed by the first slice. |

[I] The pattern: shared custody is wanted for **authored, human- or agent-read documents whose content and revision others rely on**. Facts go to Events, definitions to Charter, and places are disposable. Two kinds straddle custody and the record of facts, decisions and reviews. Both should be split into *document* (custody) and *fact* (holder's statement, kept by Events or still open).

---

## 6. First consumer slice: contract sketch (illustrative, not a design commitment)

### 6.1 Shape

```text
GET /undertakings/{undertakingId}/artefacts
    ?revision=<opaque revision>        optional; default = the arrangement's current published state
→ 200 ArtefactListing {
    undertakingId, source: {kind: "ref"|"working-tree"|"store", ref?, revision},
    entries: [{ ref, kind, definitionKey?, sizeBytes, revision, readable, refusal? }],   // capped, sorted
    truncated
  }

GET /undertakings/{undertakingId}/artefacts/content?ref=<artefact ref>[&revision=<rev>]
→ 200 ArtefactContent { undertakingId, ref, kind, mediaType, encoding: "utf-8",
                        sizeBytes, revision, source, redacted, content }

CLI (same domain call, same refusal "type"):
  spec-kitty artefacts list  --undertaking <id> [--revision R] --json
  spec-kitty artefacts show  --undertaking <id> --ref <ref> [--revision R] --json
```

[I] Names are illustrative. "undertakings" and "artefacts" follow the brief's vocabulary. The published contract recovers existing vocabulary first ("Recover existing vocabulary and tooling first", `logical-architecture.md:1178-1181`); Events' `missions/{missionId}/artifacts` wording is a candidate for that.

### 6.2 Addressing and eligibility

- **Identity:** `undertakingId` is the ULID `mission_id` used by both Events contracts since 13.0.0 (`open-decisions.md:516-521`). Custody resolves it through its storage adapter. In the Git arrangement that is the walk of `kitty-specs/*/meta.json` plus branch-only refs (`mission_resolver.py:643`; `_read_path_resolver.py:2112`). No slug, mid8 or path is accepted at the API boundary. The CLI may resolve a human handle to the ULID first, through the same resolver port (`mission_resolver_port.py:66-107`, fail-closed on ambiguity).
- **Artefact ref:** a relative, forward-slash reference *within the undertaking's material*, issued by the listing. It is never a host path, and no host path ever appears in a response (the Events contract redacted host paths to `[path]`, `ArtifactContent.yaml` at `c4ae9879`).
- **Eligibility** is an intersection of three tests, judged in the domain:
  1. **Held:** the storage adapter reports it as the undertaking's material, excluding Events' records (status log, decision log) and workspace-local state.
  2. **Safe:** deny-by-default name rule (text extensions, no dot segments, no credential names), no symlinks on the way, per Events `c4ae9879` (`ArtifactAllowlist.java`, `ArtifactNameRule.java`).
  3. **Kind:** taken from the recorded definition's declared `artifact_key` and `path_pattern` where one matches (`mission_definition.py:331-349`), else `other`.

  [I] This avoids Events' fixed twelve-class software-development enum (`ArtifactKind.yaml`, marked `x-provisional`). It honours "no mandatory documents per methodology": the definition names kinds; it does not make a file required for listing.
- **Scope enforcement:** the domain service receives `(undertakingId, ref, revision)` and asks the storage adapter for *that undertaking's* material. The adapter alone turns refs into storage locations, and it refuses any ref that leaves the undertaking's scope. Adapters cannot pass a path. [Rec] Scope is a domain refusal, not an HTTP-layer filter. That is what makes the CLI and HTTP answers identical.

### 6.3 Refusal taxonomy

| Commission category | Domain refusal (illustrative `type`) | HTTP | #455 refusal | Events `c4ae9879` code | Core source today [R] |
|---|---|---|---|---|---|
| Absent | `undertaking-not-found` | 404 | not found | `not_found` (also used for an ill-formed id) | `MissionResolver.resolve` not-found (`mission_resolver_port.py:72-76`) |
| Absent | `artefact-not-found` (also for a non-eligible name, deliberately; see below) | 404 | not found / secret name | `not_found` | n/a |
| Absent | `revision-not-found` | 404 | (none) | (none) | git ref or blob missing |
| Inaccessible: the place cannot be reached | `custody-unavailable` (coordination branch deleted, worktree not materialised, remote not fetched, shared custodian down) | 503 | (none) | (none) | `CoordinationBranchDeleted`, `CoordinationWorktreeUnmaterialized` (`resolution.py:4021-4044`) |
| Inaccessible: an I/O fault | `artefact-unreadable`, `listing-unreadable` | 500 | (none) | `artifact_unreadable`, `artifact_listing_unreadable` | OSError paths |
| Inaccessible: not permitted for this caller | `access-denied` | 403 | (none) | (none; loopback plus token only) | (none) |
| Inaccessible by policy | `artefact-withheld` (content holds a credential) | 422 | secret | `artifact_secret` | (none) |
| Unsupported format | `not-text` (NUL byte, not strict UTF-8, or an extension outside the text set) | 415 | not text | `artifact_not_text` | (none) |
| Too large | `too-large` (decided from size, never opened) | 413 | too large | `artifact_too_large` (262,144 bytes) | (none) |
| Invalid scope | `invalid-ref` (missing, repeated, absolute, `..`, backslash, dot segment, double-decoded) | 400 | refused path | `invalid_artifact_path` | (none) |
| Invalid scope | `out-of-scope` (a ref naming another undertaking's material, or Events' records) | 404 or 422; open | refused path | `not_found` (status records) | `_artifact_kind_for_path` returns `None` for another Mission (`artifacts.py:536-537`) |
| (ambiguous handle, CLI only) | `undertaking-ambiguous` | 409 (CLI exit code) | (none) | (none) | `MissionSelectorAmbiguous` |
| Revision not offered by the arrangement | `revision-unsupported` | 422 or 501; open | (none) | (none) | n/a (Git offers revisions; a plain directory may not) |

Notes:
- [I] **Not eligible is absent by design.** Events answered a credential-named or non-eligible file with 404, never opened (`missions_missionId_artifacts_content.yaml`), so the API is no oracle for which secrets exist. The commission asks to *distinguish* absent from inaccessible. My reading is that this means *place* inaccessibility (503) and I/O faults (500), not "a file you may not see exists". Keep that conflation and state it in the contract. Whether the Architect means the same is an open question (§10).
- [I] **Unreachable is not empty.** `custody-unavailable` must never be answered as an empty listing. That is Wayfinder Decided text, and the D7 shape.
- [Rec] Fix a decision order, as Events did (400 → 404 → 413 → 500 → 415 → 422 → 200), so both adapters refuse alike. Make the listing's `readable` flag reuse the content decision (`ArtifactQueryService.java` at `c4ae9879`).
- [Rec] Use problem+json for standalone errors (`logical-architecture.md:1160-1167`). The CLI emits the same `type`, `title` and `status` in its JSON envelope, plus an exit code.

### 6.4 Reading at a revision

- [I] Every 200 carries `revision`, a content identity the arrangement can answer again:
  - in the Git arrangement, `(commit, path)` or the blob id from git objects, read without a checkout as `branch_only_mission_metas` already does;
  - elsewhere, a SHA-256 of the bytes (`dossier/hasher.py:29`).
- [I] `source` says which state was read: a ref at a commit, the working tree (uncommitted), or a store. A working-tree read is labelled, never presented as the published state. This is how "a local binding must not bypass a shared authority" shows up for reads in the Git arrangement.
- [I] A decision or disposition that cites an artefact records `(undertakingId, ref, revision)`. Presence questions later ("changed since acceptance") compare revisions. That is custody answering presence, which Wayfinder places in custody (`placement-and-lifetimes.md:440-452`).
- [I] "Where the arrangement promises it": the arrangement statement declares whether revisions are retained. If it says no, `revision-unsupported` is the honest answer (D-16: say what an arrangement cannot detect or protect).

### 6.5 Responsibility boundary (candidate)

```mermaid
flowchart TB
    subgraph CH["Charter"]
        DEF["Definitions, governance<br/>(artefact patterns, kinds)"]
    end
    subgraph PROD["Spec Kitty product composition"]
        COORD["Operational coordination<br/>interpret lifecycle, guards, progression"]
        EXEC["Execution capabilities<br/>invoke actions, record attempt results"]
        HAR["Harness adaptation"]
        CUS["Undertaking custody<br/>identity · eligible material · content at revision<br/>scope + refusals in the domain"]
        SA["Storage adapter<br/>(Git arrangement: kitty-specs, refs)"]
        WS["Workspace infrastructure<br/>execution locations · scoped FS · Git/isolation primitives"]
    end
    subgraph EV["Events"]
        LED["Durable facts + factual projections<br/>(status, claims, recorded reviews, Op facts)"]
    end
    UI["Consumers: #455 app, agents, CLI users"]

    DEF -- "recorded definition: what kinds exist" --> CUS
    DEF -- "definitions, what applies" --> COORD
    COORD -- "which undertaking, which material it needs" --> CUS
    EXEC -- "hands in authored material" --> CUS
    COORD -- "decided facts" --> LED
    EXEC -- "attempt facts" --> LED
    CUS --> SA --> WS
    EXEC --> WS
    HAR -. "delivers material to performer" .-> EXEC
    UI -- "list/read artefacts by identity" --> CUS
    UI -- "status, history" --> LED
    LED -. "no artefact routes; no meta.json, no Git" .-x CUS
```

*[I] Custody answers what material is held and provides it. It decides no progression, holds no facts, and interprets no definition. Workspace infrastructure provides places and Git primitives, and no identity. Events never reads custody's storage, and custody never serves Events' records. The crossed edge marks the excluded relation.*

---

## 7. The strongest arguments against a separate custody capability

1. [I] **Git already is custody in the reference arrangement.** It gives identity of content, revisions, distribution, history and access control. A custody capability over Git risks becoming a second index of what Git already answers: the "second set of records" Wayfinder excludes. Its true value is narrower: identity→material resolution, eligibility, safe reads, and the refusal vocabulary.
2. [R] **Core already has a single home authority for artefacts** (`artifacts.py:380-412`, `resolution.py:3998`, the retrospective home at `writer.py:40`). [I] Calling that "a capability" may be a rename that adds a boundary with no new guarantee. Wayfinder: "Responsibilities must earn their existence through the work they perform."
3. [I] **One consumer is weak evidence.** #455 is one desktop app that runs locally and could read the checkout itself. Wayfinder (Decided) prescribes no dedicated UI backend and no compulsory mediation through Core. A published read contract is justified only if more than one consumer needs the same refusals. Agents, the CLI and other UIs plausibly do, but that is not yet demonstrated.
4. [R] **The history is a security record.** The dashboard's artefact routes had traversal (#4249), a token leak (#4768) and served `.env` files (#6422, `CHANGELOG.md:753`). [I] Every new HTTP surface over host files reopens that ground; a CLI-only slice reopens far less.
5. [I] **Seating risk.** Wayfinder decided custody sits in work context with "No domain is added". A named "undertaking custody" capability next to coordination invites a new domain, a new bounded context and eventually a new service, ahead of the open decision on who keeps coordination records.
6. [I] **The identity coupling cuts both ways.** If custody mints and resolves undertaking identity, coordination and Events clients depend on it for every operation, which makes custody a hub. Keeping identity minting with the creator (Core at create) and letting custody merely *hold and resolve* it avoids that.
7. [I] **Composition B's cost falls on the most common case.** Local, ungoverned and offline is the default user. The Events precedent shows that service-only access makes every read depend on a running service.

[I] On balance these argue for a **narrow** capability: a domain module with a CLI verb and a loopback HTTP adapter, no new store and no new service. They do not argue for no capability at all. #455, the Events cut and the Architect's "likely an undertaking storage domain" together show a real gap: no supported, identity-addressed, safe read of authored material exists today.

---

## 8. Recommendations

1. [Rec] In the Wayfinder PR, state C1: custody holds authored documents, and coordination's facts are drawn from them, not held by custody. Add "undertaking identity: held and resolved by custody; the authority for the Undertaking stays with the accountable party".
2. [Rec] Record against the "who keeps coordination records" entry that the 25 Dec Events rulings and the candidate direction take the three-way split *for event facts*. Leave authored Coordination-role material (review narratives, matrices) open.
3. [Rec] Record the Events precedent as two constraints (one implementation per authority; client-only access to another component's storage) that do **not** by themselves choose B.
4. [Rec] Prefer composition A for the first slice. Choose the binding per undertaking arrangement, with D7-shaped handling of a declared shared custodian. Defer B to a hosted shared-custodian need, designed with Events #417's registration questions.
5. [Rec] Take eligibility and kind from the recorded definition plus a deny-by-default safety rule, not from a software-development kind enum.
6. [Rec] Keep Events' records, Op records and workspace-local state out of the listing. Split decisions and reviews into document (custody) and fact (Events, or open).
7. [Rec] Every answer carries `revision` and `source`. No host path leaves the boundary.

---

## 9. Limitations

- I could not read Events #455 or its Lab comment (no repository access); the consumer's needs come from the commission's summary. Wayfinder #180 was read.
- I ran nothing; every finding is [R] or [I]. I did not exercise Core's resolver on a fresh clone, a lane worktree or a branch-only Mission. The failure modes in §4.2 are read from docstrings and code.
- I did not find S1b's scope document at the pin. `git ls-remote` showed no S1b-named ref, and the umbrella's slice table (`kitty-specs/definition-driven-work-package-execution-01MAMCBB/slices/README.md`) lists S1, S3, S2b, S4, S5 and S6 only. My statements about what S1b or S2b supersede are therefore inferences from the commission's brief.
- I did not verify which fields WP frontmatter carries at the pin, or whether `decisions.events.jsonl` and `kitty-ops` are within S2b's scope.
- I did not read Events' current main for any replacement artefact work after `8e3000d9`. I did not read the Events ADR-0011 text myself; Wayfinder's record of it is my source.
- The `kitty-specs` reference count uses a method that may differ from Switchyard's.
- I did not read `domain/collaboration-catalogue.md` or `arrangement-statements.md` beyond what the cited pages quote.

## 10. Open questions

1. Is "undertaking custody" a realisation grouping inside work context (Decided seat), or is a new domain intended? (C2)
2. Is custody a module of the composed product (A natural), or an independent component (B natural, by the Events precedent)?
3. Who **mints** undertaking identity: Core at create, custody, or the accountable party's act recorded by either? And does custody only hold and resolve it?
4. Does "distinguish absent from inaccessible" require telling a caller that a withheld file exists, or is the deny-by-default conflation (not eligible = absent) acceptable?
5. For shared workspaces (iii): is the Git remote the shared authority until a hosted custodian is commissioned? And where does an arrangement *declare* its custodian, so that the local binding can refuse to bypass it?
6. Decisions and reviews: which part is custody material and which is a fact? Is the decision ledger (`decisions/`, PRIMARY) to stay a document set, or become Events facts?
7. Does a working-tree (uncommitted) read belong in the first slice at all, or only committed refs, given "never means untracked local files"?
8. Is the Charter addressing guarantee ("no universal artefact-body DTO; a raw representation for an actual transfer/export journey") to be read as an ecosystem convention that a generic content route must justify? (C5)
