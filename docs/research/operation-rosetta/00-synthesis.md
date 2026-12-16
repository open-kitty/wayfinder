---
title: "Operation Rosetta: consolidated synthesis"
description: Historical research evidence - the consolidated synthesis of the nine Operation Rosetta reports, with verification corrections and the full catalogue of 50 questions.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 1
  label: "Consolidated synthesis"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** The consolidated synthesis of Operation Rosetta, after the independent verification was applied.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.

# Operation Rosetta: consolidated synthesis

Synthesis of the nine researcher reports R1 to R9. Research evidence only.

## 0. Reading guide

**What this is.** A summary of what nine read-only reports found about the Charter ecosystem, for the Architect's design work on Spec Kitty 5.0 in Wayfinder. Most statements carry a tag and a pointer such as (R3 §2 F1) to the report section that supports them; the bold headline sentences in section 1 are the synthesiser's summaries [INFERENCE].

**What this is not.** It is not architecture. It is not a remediation backlog. It introduces no architectural decision and no design. Apart from those headline summaries it is meant to carry only what the reports carry. One source check was made while writing it: a grep of ADR-0050 to settle a field name on which two reports differed (section 3, item L10). It was then checked by an independent verifier against primary sources, and the corrections are folded in (see the notes below the box).

**Tags.** [INTENT] design document, not a decision record. [DECISION] accepted ADR or recorded ruling. [CONTRACT] published schema, OpenAPI or fixture. [IMPL] observed implementation (the report says which). [CONSUMER] Core CLI, pack composer or events. [INFERENCE] a researcher's inference. [UNCERTAIN] unresolved.

**Inspected revisions** (from the common brief):

| Repo | Role | Revision |
|---|---|---|
| open-kitty/spec-kitty-charter | Charter service: Java service, contracts, design docs | acb4b140b |
| open-kitty/open-packs | pack sources | f608be11b |
| spec-kitty/spec-kitty-pack-composer | pack composer | d40a8bac2 |
| open-kitty/wayfinder | intended architecture knowledge base | 0c1b32965 |
| open-kitty/spec-kitty | Core CLI; consumer; holds the Python charter | 5b8f2318c |
| open-kitty/spec-kitty-events | consumer contracts | 1774473df |
| sddevelopment-be/quickstart_agent-augmented-development | historical origins | 141d273c7 |

**Authority order (Amendment 1).** The Charter service's design documents are the primary source of intended semantics, each subject to its own status (proposed, accepted, superseded, draft). Historical Core documents and the original stack give provenance only. An implementation limitation is not evidence against the intended model. Conflicting documents are reported as ambiguity; no winner is picked.

> **What was and was not exercised**
>
> 1. **The Java Charter service was never run by anyone.** Every statement about the service comes from its documents, contracts, feature files and source. "Built" labels are the documents' own claims. (R1 §7, R2 §7, R3 §7, R4 §7, R5 §7, R6 §1, R7 §7, R8 §7, R9 §7)
> 2. **Every live probe used Core's Python charter** through the installed CLI 4.0.0rc9. That CLI is an editable install of Core at `f6b0050689`. It is **not** the pinned `5b8f2318c`; the pinned commit is not an ancestor and 85 files differ (R6 §1). R6 re-checked its line references at the pin. This affects the live probes of R1 (descriptor load, D5), R3 (lane edge comparison, F3), R4 (P1 to P4), R5 (pack validation and composer command probes, F4, F8), R6 (the whole probe) and R7 (context probe, F6). R2, R8 and R9 ran no CLI.
> 3. **Core pins an older open-packs commit than the HEAD inspected.** Core pins `a79c36318` (2026-10-31) for built-in and `ecda7b00c` for internal; the inspected HEAD is 50 commits later (R5 §2 F4). Pack content statements are about HEAD unless a report says "at the pin".
> 4. **open-packs CI was read, not run**, and it pins charter `f6f21e4c0`, not the inspected `acb4b140b` (R5 F4). Statements that the Java side accepts open-packs HEAD rest on that CI configuration.
> 5. Three of the most cited Charter design pages (`logical-model`, `composition-and-activation-rules`, `resolution-model`) are `doc_status: draft`; the ADRs cited are Accepted unless stated (R2 §4). The contract is `0.2.0-SNAPSHOT` (R4 §4).

**Partial supersession.** A dagger (†) after an ADR number means "Accepted and superseded in part", wherever it is cited below: ADR-0011† in part by 0034 and 0038; ADR-0012† in part by 0030 and 0031; ADR-0013† and ADR-0020† in part by 0033; ADR-0014† in part by 0028 (D-2 only); ADR-0017†, ADR-0025† and ADR-0027† in part by 0028.

**The probe result is stated more narrowly here than in R6's own summary.** R6's summary says a Mission reached `done` with its "mandatory libel gate" skipped. The synthesis says less, because the gate was a free-text `requires_inputs` value on a project-layer step written for the probe, nothing linked it to the required directive, and `done` is only the runtime's terminal state; work packages, review, accept and consolidate were not exercised (R6 F1, §7).

**Independently re-checked against primary sources by the verifier:** the service is not in Core's run-time path; the three-value pack level; the mission-type schema against ADR-0050; Core's lanes are code; `BOOTSTRAP_ACTIONS` at Core `context.py:119`; no value, impact, creed or ethos in any schema, Java source or pack; ADR-0049's status and d12; no charter revision on Core records, and both digest fields in the contract; the pack composer's staleness; the counts (relations 14 and 15, 1,834 edges, kinds 17 and 13, 33 of 56 files); the installed CLI commit is not an ancestor of the pinned one (85 files differ); Core's pack pin is 50 commits behind open-packs HEAD. Not re-counted: "six relations with computed semantics".

## 1. The picture in one page

1. **A layered gap runs through most findings.** The Charter design documents describe a model; the published contract carries part of it; the service source implements most of what is contracted; the running consumer (Core) uses almost none of it and runs its own Python charter [INFERENCE across R3 §2 capability table, R5 §2 F1, R6 §8, R8 §2 F2]. The gaps sit in different layers: values, creed and ethos stop before the contract (R8 F2); step transitions, actions and lifecycle binding stop between decision and contract (R3 F1, F7); lifecycles, guards, role selection, tensions in context, integrity levels and the governance fingerprint are contracted and stop at the consumer (R3 F2 to F5, R4 D4, R6 D5, D8). None of these is evidence against the intended model.
2. **The Java service is not in Core's run-time path.** Core marks the charter service `launchable=False`, pins no charter service and has no generated client [IMPL, Core] (R5 F1). The strangler is between stage 1 and stage 2 [INTENT, draft page] (R5 F2). The only live consumer of the service is open-packs CI [INFERENCE, from CI configuration] (R5 §5).
3. **Two pack languages exist and they are largely incompatible.** open-packs CI is configured to gate HEAD packs on the Java `pack-doctor` and service registration (workflow read, not run; CI pins charter f6f21e4c0, not the inspected acb4b140b) [INFERENCE]; three of 19 HEAD packs were refused by Core's validator [IMPL, probe] (R5 F4). Of the 56 files of a pack the CLI runs, 8 are valid under both sides, 12 are invalid, 33 are retired by name and 3 are payload under the service contract; this verdict comes from R6's own classifier, which approximates the service's `file-kinds.yaml`. The service-shaped rewrite fails the CLI with 8 errors [CONTRACT vs CONSUMER] (R6 F2). Core reads the pre-ADR-0044 mission layout, not the sanitized shape [CONSUMER] (R3 F9).
4. **Pack level is a closed three-value precedence class, not a model of organisations.** Contract, Java and Python all fix `built-in, org, project` [CONTRACT, IMPL, CONSUMER] (R1 F1). Derivation is a separate graph (`depends_on`, one `parent_pack`) of any depth [DECISION, ADR-0048] (R1 F1). No Charter entity names an organisation, a person or an actor [CONTRACT] (R9 F1). "Integrity is graph-shaped; replacement and requirement are ladder-shaped" [INFERENCE] (R1 F1).
5. **The relation catalogue is wider than its computed meaning.** The service has 14 relations, Core 15, and the sets differ [IMPL] (R2 F1). In the service as read, six relations change what is in force or what resolves; two are advisory; one is listing only; two behave like `requires`; three are stored and validated only [INFERENCE from a code grep] (R2 F2). About 98% of 1,834 authored edges use five relations [IMPL, pack sources] (R2 §5).
6. **A mission type is decided as a state machine and contracted as a linear list.** ADR-0050 (Accepted) decides transitions, guards, actions and a lifecycle binding and defers them to later contract work [DECISION]; the schema is closed and has none [CONTRACT] (R3 F1). A lifecycle is declarable but no step can bind it and no API reads it [CONTRACT] (R3 F2). Core's nine lanes are Python classes [CONSUMER] (R3 F3).
7. **"Required" means several things, and only one is operative in Core.** Deactivating a required item is refused [IMPL, Python charter] (R6 F1). A project file with the same id overrode fields of a required org directive (tool message: 5 fields replaced, 6 inherited), including `enforcement`; `charter org remove` removed the floor with the pack [IMPL, R6 F5; outputs quoted in R6, not captured to disk]. A publishing Mission, run from a project-layer mission definition written for the probe, reached the runtime's terminal state `done` after its required-input step `libel-clearance` (a free-text `requires_inputs` value, the only gate form available to a custom type) was answered "skipped, schedule is tight"; no libel report existed and nothing checked the answer's content or who gave it. Work packages, review, accept and consolidate were not exercised [IMPL, Core runtime, installed CLI f6b0050689] (R6 F1). No published contract was found that links a required directive to a transition [INFERENCE] (R6 §4, §8); ADR-0050 and ADR-0054 (Accepted) decide guards on transitions.
8. **What a Mission in flight sees when governance changes is not stated anywhere read.** No per-Mission charter is decided (ADR-0033 d4) and service reads are live by design (ADR-0011†); no document read states what a Mission in flight should see when governance changes [UNCERTAIN, R4 F3]. Core pins nothing per Mission [IMPL]. ADR-0033 d6 and d7 decide project-level version pins and opt-in upgrades [DECISION] (R4 F23). Core reads the repository root checkout's working tree, uncommitted edits included, also from a linked worktree [IMPL, probe] (R4 F4, F5). No Mission `meta.json` or status event carries a charter identity (by grep, not an exhaustive schema read); the only governance digest is the Op record's 16-hex hash of rendered text [CONSUMER] (R4 F13 to F16). The contract offers `revision` plus `governanceFingerprint`; Core consumes neither [CONTRACT, CONSUMER] (R4 F19, D4).
9. **Little of what Charter resolves reached the participant in the probe.** Step prompts for a custom (non-built-in) mission type were a fixed short string with no pack content [IMPL, runtime] (R6 F4); only `journal-issue` had a pack-supplied `mission-runtime.yaml`, and it was advanced two steps. Full guidance text is returned only for the four bootstrap action names (`specify, plan, implement, review`) or an action whose node is declared in the graph; the probe found no way to declare one from an org pack (refused) and did not explore the project graph layer [IMPL, Python charter] (R6 F3). Lexicons, the creed, the obligation marker and the tension did not arrive on the default path [INFERENCE] (R6 §5).
10. **The values layer is concept and decision only; tension is the one built "inform" mechanism.** Value set, value impact, creed and ethos have no schema, endpoint, service code or pack content [CONTRACT, IMPL, CONSUMER] (R8 F2). Tension is decided, contracted, implemented in service source and authored in packs, and never refuses or selects [DECISION, ADR-0045] (R8 F4).
11. **Vocabulary is modelled as bounded contexts; choosing the context for a piece of work is undecided.** Same name in two contexts is two terms and no conflict [DECISION, ADR-0049 d12] (R7 F1). `applies_to` is advisory and filters nothing [DECISION, ADR-0049 d14] (R7 F4). No decided statement says how a definition reaches an agent's prompt [INFERENCE] (R7 F6).
12. **Accountability records already live outside Charter.** Actor, review independence, attestations and decision records are in Core and Events [CONSUMER, CONTRACT] (R9 F4). Organisational rules and work rules are the same artifact kinds with no marker between them [INFERENCE] (R9 F5).

## 2. Established semantic capabilities

"How" is one of: **decided** (accepted ADR or recorded ruling), **contracted** (published schema or OpenAPI), **in service source** (read, never run), **live in consumer** (run through the CLI's Python charter).

| Topic | Capability | How established | Ref |
|---|---|---|---|
| Pack composition | Dependency graph with diamonds; same-level edges; no depth or count limit per level | decided (ADR-0048 d7, d8); in service source (level rule read) | R1 F1 |
| Pack composition | Fail-closed resolution: cycle, unknown dependency, range, level violation are refusals | decided (ADR-0048 d4); "Built" per rules page | R1 F4 |
| Conflict handling | Same id at two levels: later level replaces whole, if `open` | decided (ADR-0053 d6, ADR-0059 D3) | R1 F2, F7 |
| Conflict handling | Same id at one level: refused unless the derived distribution pack names the winner | decided (ADR-0048 d9, amendment 2026-11-18) | R1 F2, F7 |
| Integrity | `open / extendable / locked`; tighten never loosen; maximum over the closure | decided (ADR-0012†, ADR-0063); contracted (`policy.yaml`) | R1 F6, R6 F5 |
| Requirement | Floor derived from must-have items of governing presets; never stored | decided (ADR-0031); "Built" per rules page | R1 F5 |
| Requirement | Deactivating a required item is refused | decided (ADR-0020†, ADR-0059); live in consumer (four kinds). Core's refusal reads `org-charter.yaml` required lists, a file the service contract retires; the decided mechanism is the must-have preset floor | R8 F5, R6 F1 |
| Activation | Cascade over six relations, transitive, `suggests` depth-bounded | decided (ADR-0059 D2); in service source; live in consumer for `requires` and `suggests` | R2 F3, R6 §4 |
| Relations | `overrides` hides an `open` target and satisfies a requirement on it | decided (ADR-0059 amendment 2026-11-09); in service source; zero authored edges | R2 F2, F4 |
| Relations | `enhances`: add-only prompt fragments for steps; field replacement without loss for profiles | decided (ADR-0050 d22, ADR-0066, ADR-0078 d5); in service source; 5 authored edges, all steps | R2 F4 |
| Profiles | Lineage by `specializes_from`: activation pass-through and per-field content derivation | decided (ADR-0059 D2.4, ADR-0078); in service source; 7 authored edges | R2 F5 |
| Profiles | Steps name roles; ordered selection; ties returned; role pins; human performer; declared fallback | decided (ADR-0032, 0068, 0069, 0078); contracted; in service source (existence checked) | R3 F5, R9 F3 |
| Tension | Authored pair with `when`, `reason`, reconcilers; non-refusing finding; closed resolution vocabulary | decided (ADR-0028, ADR-0045); contracted; in service source; 6 authored pairs; warning live in consumer | R8 F4, R2 F6, R6 F7 |
| Mission type | Ordered steps, roles, substeps with delegation to six guidance kinds, expected artifacts with `blocking` | decided (ADR-0044, 0077, 0050 d13); contracted; served per contract | R3 capability table |
| Lifecycle, guard | Lifecycle with free state ids; guard as data naming an asset or a built-in; load checks | decided (ADR-0050 d17, ADR-0054); contracted (pack schemas); in service source; not served | R3 F2, F4 |
| Vocabulary | Bounded glossary contexts; structural term URN; `aliases`, `avoid`, `see_also`; activation-wide reads and projections | decided (ADR-0049, ADR-0076); contracted; in service source | R7 F1 to F3 |
| Paradigms | Adoption cascades through `requires`; ordered, unweighted principles (a `weight` member is refused) | decided (ADR-0067); contracted (scenario); 12 authored | R8 F7 |
| Identity | Activation `revision`, `governanceFingerprint`, effective `ETag`, pack `revision` | contracted; computed per a grep of service source | R4 §2.4, F19 |
| Determinism | Same inputs, same answer; order of declaration removed as an input | intent (draft page) and contract for the canonical form; Core context byte-identical across two runs (live) | R4 F30 to F32 |
| Model recommendation | Weighted sum over fit, cost, risk, latency; advisory only; ties not broken | decided (ADR-0080); contracted | R8 F8 |
| Non-software content | Directives, tactics, procedures, profiles, two mission types, two lexicons, a tension, a required floor for a publishing house | live in consumer (CLI shape); service shape validates against schemas only | R6 §4 |

## 3. Material limitations and ambiguities

### 3.1 No such concept found in the documents and contracts read (each row says which was read)

An absence here is an absence from what was read. It is not a finding that the intended model excludes the concept.

| # | What was not found, and where it was looked for | Tag | Ref |
|---|---|---|---|
| L1 | No entity for an organisation, owner, person or actor; "two orgs" and "one org with two packs" are indistinguishable. Read: the Charter OpenAPI schemas, the pack descriptor schema, the conceptual model | [CONTRACT] plus [INFERENCE] | R1 F10, R9 F1 |
| L2 | No child-Mission construct, no mission-type composition, no recursion policy in Charter records; it is Wayfinder intent only. Read: a keyword search of Charter `docs/`, the pack schemas, ADR-0050 and ADR-0077 | [INFERENCE] from a docs search | R3 F8 |
| L3 | No typed evidence of a transition (verdict, reviewer identity, test result, child outcome); evidence is file presence plus opaque guards. Read: the pack schemas, ADR-0044, ADR-0050, ADR-0054 | [CONTRACT] | R3 F6 |
| L4 | No several roles on a step, separation of duty or RACI. Read: the mission-type schema, ADR-0032, parts of ADR-0078 (R3 did not read every ADR) | [UNCERTAIN] | R3 F5, A4 |
| L6 | No typed relation between terms, no edge starting at a term, no term-level provenance or confidence (dropped by ADR-0049 d5), no kind for descriptive knowledge other than term definitions. Read: the glossary and graph-shard schemas, ADR-0049, ADR-0076, the conceptual and logical models | [CONTRACT], [DECISION], [INFERENCE] | R7 F4, F8 |
| L7 | Force and bypass rules are deliberately undeclared (ADR-0050 d20). Read: ADR-0050 | [DECISION] | R3 capability table |
| L8 | No marker separates a rule about the organisation from a rule about the work. Read: pack content (internal, foundation), the kind list, the conceptual model | [INFERENCE] | R9 F5 |
| L9 | Whole-pack deactivation does not exist ("needs its own ADR"). Read: ADR-0048 | [DECISION, ADR-0048 d18] | R1 F4 |

### 3.2 Contract (decided or intended, not in the published schema)

| # | Limitation | Tag | Ref |
|---|---|---|---|
| L10 | Step `transitions`, step guards, `on_enter / on_exit / on_transition`, `emit`, and the lifecycle binding are refused by the closed mission-type schema. The binding field is `submachine` (ADR-0053 d19); `work_package_lifecycle` was the earlier proposed name. R3 used the first name and R6 the second; ADR-0050 lines 325 to 328 carry both, in that order | [DECISION] vs [CONTRACT] | R3 F1, F7; R6 F6 |
| L11 | No API operation reads a guard or a lifecycle | [CONTRACT] | R3 F2 |
| L5 | No published contract links a required directive to evidence before a transition; the pieces (guard, blocking artifact, must-have item) exist separately [INFERENCE, R6 §4]. No role or authority on a decision input in the CLI [CONSUMER]. ADR-0050 and ADR-0054 (Accepted) decide guards on transitions | [INFERENCE], [CONSUMER], [DECISION] | R6 §4; R3 F4 |
| L12 | Value impact, creed, ethos: no property in any closed pack schema; the logical model calls the shape "candidate, undecided" | [CONTRACT], [INTENT] | R8 F2, R6 F8 |
| L13 | Removal by a derived pack (ADR-0030) has no file shape and no write path ("Ruled, not built") | [DECISION] vs [IMPL] | R1 F8 |
| L14 | The persisted lockfile of ADR-0005 d3 is absent: "there is no lockfile in this version" | [DECISION] vs [CONTRACT] | R4 D3 |
| L15 | The guard built-in list is closed at six client-side ids; a domain built-in such as `builtin:libel-cleared` is refused; the asset runtime enum is `python` only | [CONTRACT] | R3 F4, R6 F6 |
| L16 | Styleguide scope enum is `code, docs, architecture, testing, operations, glossary` on both sides | [CONTRACT] | R6 §4 |
| L17 | Edges carry no provenance field in the pack schema; Core's edge model has one | [CONTRACT] vs [IMPL] | R2 F10 |

### 3.3 Service implementation (contracted or decided, differs in the service as read)

| # | Limitation | Tag | Ref |
|---|---|---|---|
| L18 | Side-by-side pack versions are "envisioned"; a registration replaces the whole pack, so a version pin becomes a `pinNotHeld` report | [INTENT], [DECISION ADR-0081] | R4 F25 to F27 |
| L19 | `Propagation` on the relation enum (ADR-0025† d2) is deferred; consumers switch on explicit relation sets | [DECISION] vs [IMPL] | R2 F7 |
| L20 | No content merge for `enhances` outside steps and profiles, although the endpoint table admits the edge for other kinds (code search only) | [IMPL], [UNCERTAIN] | R2 F4 |
| L21 | `rejects`, `applies`, `implemented_by` have no relation-specific read site (one grep of production Java) | [IMPL], [UNCERTAIN] | R2 F2, §4 |
| L22 | Single-writer is assumed and unenforced ("Nothing") | [INTENT, draft] | R4 F38 |

### 3.4 Consumer (Core or pack composer does not use what Charter stores or serves)

| # | Limitation | Tag | Ref |
|---|---|---|---|
| L23 | Lane machine, lane guards, gate registry, step guards for four built-in types and the step-to-profile table are code in Core; gate handlers are fail-open | [CONSUMER] | R3 F3 to F5 |
| L24 | Core has no pack `depends_on` resolver and refuses the key; same-level conflict is "later-declared pack wins" | [CONSUMER] | R1 D5, D6; R5 F4 |
| L25 | Core refuses `mutability_policy`. A project file with the same id overrode fields of a required org directive (tool message: 5 fields replaced, 6 inherited), including `enforcement`; `charter org remove` removed the floor with the pack | [IMPL, R6 F5; outputs quoted in R6, not captured to disk] | R6 F5 |
| L26 | Rich context only for the four bootstrap action names or an action whose node is declared in the graph; the probe found no way to declare one from an org pack (refused) and did not explore the project graph layer | [IMPL, Python charter] | R6 F3 |
| L27 | Step prompt for a custom (non-built-in) mission type carries no pack content; only `journal-issue` had a pack-supplied `mission-runtime.yaml`, advanced two steps | [IMPL, runtime] | R6 F4 |
| L28 | Validation passes where loading fails or drops (directory name, dangling edge, template listed but not fetchable) | [IMPL, Python charter] | R6 F10 |
| L29 | Core records no charter identity on a Mission; its one digest is a 16-hex hash of rendered text that did not move when the set changed (probe in mode `missing` only) | [CONSUMER], [IMPL] | R4 F13 to F18 |
| L30 | Pack composer calls `spec-kitty doctrine pack validate` (legacy command name, absent in 4.0.0rc9) and imports a Python package named `doctrine` (legacy name, absent in Core) | [CONSUMER] | R5 F8 |
| L31 | Core's glossary pipeline scans seed files, not pack glossaries; ADR-0049 d17 labels the retirement "post-cutover core work" | [CONSUMER], [DECISION] | R7 F6, D2 |

### 3.5 Ambiguities between documents (both shown; no winner picked)

| # | Topic | Document A (status) | Document B (status) | Ref |
|---|---|---|---|---|
| A1 | Tier ladder | ADR-0012† d8 (Accepted): rule holds "over merge order ... and any tier added later"; a fixed ladder was a rejected alternative | ADR-0048 d9, ADR-0053 d1 (Accepted): same-level merge order removed; "no new pack level is added" | R1 F1, D1 |
| A2 | `parent_pack` | ADR-0048 d5 (Accepted, original text): "lineage only ... sets no load order" | ADR-0048 amendment 2026-11-06 and the built resolver: an ordering and cycle edge; rules page marks it "Unclear" | R1 F4, D2 |
| A3 | Floor monotonicity | Rules page I19 (draft): adding a preset copy never removes a requirement | Rules page C29, C31 (draft, operator ruling): a same-level replaced copy "requires nothing" | R1 F9, D10 |
| A4 | Locked and required | ADR-0012† d7: "locked implies required" | Logical model (draft): a locked artifact "is not thereby required"; rules page marks C32 "Unclear" | R1 D11 |
| A5 | Meaning of `org` | ADR-0053 d1 (Accepted): every published opt-in pack is `org` | Glossary and guides: an organisation's governance | R1 F3, §6 |
| A6 | Activation authority | ADR-0033 d1 to d3 (Accepted): local `activation.yaml` is source of truth, "local wins, visibly" | Core ADR `2026-10-16-1` and `2026-10-19-1` amendments, as cited by Core's CLAUDE.md: after the 1.0.0 cutover the service is authoritative and the local file is its mapped copy. R4 reports this as reading against ADR-0033; R5 reports it as the intended post-cutover state | R4 D8; R5 F5 |
| A7 | Citation of governance on events | `events-and-ledger.md` (draft): "artifact URNs, pack ids and versions" | Contract: the tie is `revision` plus `governanceFingerprint` (digests) | R4 F20, D6 |
| A8 | Hash recipes | ADR-0005 d3 (Accepted): "no competing hash is introduced" | Three recipes in use across Core, open-packs and the service | R4 F22, D7 |
| A9 | Meaning of `enhances` | Logical model and glossary: generic "field-merge" | ADR-0050 d22, ADR-0066: add-only for steps; ADR-0078 d5: profile fields replaced without loss | R2 D6 |
| A10 | Meaning of `applies` | Charter logical model: action to directive or tactic | Core relation description: profile to procedure or tactic; Core's class docstring agrees with Charter | R2 D2 |
| A11 | Numeric bias | ADR-0014† D-1, D-3 (Accepted, superseded in part by ADR-0028 on D-2 only): numeric bias on profiles and paradigms; "the creed feeds arithmetic" | Conceptual model (active): ethos "is not a list of weights"; never auto-decide | R8 F3, D2 |
| A12 | Vocabulary delivery | ADR-0018 (Accepted): the seam drops `vocabulary` entries from delivery (DIV-106) | Core code: delivers activated, graph-reachable glossary packs as names plus a fetch pointer | R7 D1 |
| A13 | The seam | Charter `system-context.md`, `overview.md`: callers go through `charter.offering.api`, never bypass | Core `api.py`: "not as a runtime door"; zero outer imports of it; 231 frozen reaches into activation internals | R5 F3 |
| A14 | Hosting | `product.md`: "Not hosted" | ADR-0034 (Accepted): local and hosted deployment options | R5 X4 |
| A15 | Build status | `overview.md`, `pack-registration-distribution.md` status boxes: design only | `roadmap.md` Progress: phase 1 built, about 70 contract paths | R5 X5 |
| A16 | Conformance oracle | Core CLAUDE.md: 4.0.0 leg is a frozen seam and a green conformance corpus | ADR-0055 D3 (Accepted): the corpus is no longer the acceptance oracle | R5 X9, X10 |
| A17 | Guideline precedence | Charter glossary "Guideline": "at the highest precedence" (no status line); quickstart stack ranked values first | Charter model: values never decide; obligations are a floor | R8 D9 |
| A18 | Reconciled tension | Service and Core's action walk: one artifact reaches both sides | Core consistency check and activate warning: each side reached by any reconciler. R2 reports the second for Core; R8 reports both and counts three definitions | R2 D4; R8 D4 |
| A19 | "Required" | Activation-level floor (ADR-0031) | Directive `enforcement: required` (schema enum); not reconciled in any document read | R8 F5 |
| A20 | Term links from steps | ADR-0049 d4 (Accepted): mission types and steps link through `term:` URNs | ADR-0050 d26 sits under "recommended defaults ... pending ruling" with no amendment note; whether ADR-0053 ruled on it was not checked | R7 D8 |
| A21 | Three-layer CRG | Glossary entry: org and project tiers "cannot remove or reclassify" | ADR-0030 allows removal; ADR-0059 D3 allows whole replacement | R1 D12 |

## 4. Cross-component boundary concerns

### 4.1 Allocation of concerns, actual (intended where it differs)

Condensed from R5 §2 F5. "Adaptation" is R5's own mapping, not a term the Charter documents allocate [INFERENCE].

| Concern | Actual today | Intended, where different | Tags |
|---|---|---|---|
| Authoring | open-packs is source of record; Core authors the project layer; the service registers whole packs and artifacts (per source/contract, not run); composer is a UI over files | none stated | [IMPL], [CONSUMER] |
| Validation | Four validators touch open-packs content: its own Python script, Java `pack-doctor`, registration through the service (both per CI configuration and source, not run), and Core's pydantic models | "one answer on every surface" (ADR-0083 title; ADR-0075) | [IMPL], [DECISION] |
| Composition | Service: `depends_on` resolver per level (per source/contract, not run). Core: layer merge plus `extends:` chain, no `depends_on` | Service model (ADR-0048, ADR-0055 D2) | [IMPL], [DECISION] |
| Distribution | Core: git pins, `make sync-packs`, the wheel, `charter fetch`. Service: registration and git-fetch code exists (per source/contract, not run); no consumer obtains packs from it | "The service owns pack registration and distribution" (ADR-0005) | [IMPL], [DECISION] |
| Activation | Core's `.kittify/charter/activation.yaml` is authoritative today. Service: an activation register exists (per source/contract, not run) | See ambiguity A6 | [IMPL], [DECISION] |
| Resolution | Core Python resolves; the service's effective reads (per source/contract, not run) are not consumed | Service after cutover (ADR-0010) | [IMPL], [DECISION] |
| Adaptation | All harness rendering is in `specify_cli`; the service composes a step prompt and vocabulary projections (per source/contract, not run) | none stated | [IMPL] |
| Operational enforcement | All run-time gates are code in Core; events holds the `Lane` enum. Service: none at run time by design; it checks declarations at load (per source/contract, not run) | Declared in packs, declaration checked by Charter, executed by the client (ADR-0054; ADR-0050 d2) | [IMPL], [DECISION] |

### 4.2 Duplicated semantic authorities

| Vocabulary or rule | Copies | Agree today? | Ref |
|---|---|---|---|
| Artifact kinds | Java 17; Python 13; `file-kinds.yaml`; composer 9; open-packs script | No [IMPL] | R5 F6 D1 |
| Graph node kinds | Java; Python | No [IMPL] | R5 F6 D2 |
| Relations | Java 14; Python 15; shared 12 | No [IMPL] | R2 F1; R5 F6 D3 |
| Pack and artifact schemas | Charter JSON Schemas; Core pydantic | No, by probe on 3 packs [IMPL] | R5 F4; R6 F2 |
| Pack descriptor and composition | Java; Python | No [IMPL] | R1 D5; R5 F6 D5 |
| Activation rules | Java; Python | Partly; Core keeps an 8-row divergence register [DECISION, IMPL] | R5 F6 D6 |
| Activation document shape | `ActivationConfig` JSON; `activation.yaml` | Different on purpose; no mapping layer exists yet [DECISION] | R5 F6 D7 |
| Work-package lifecycle | pack artifact; Core `wp_state.py`; events `Lane` | Declared edges match Core's except `genesis` edges (probe on installed CLI); guard equality not verified | R3 F3; R5 F6 D10 |
| Tension spelling and reconciliation rule | service `tension`; Core `in_tension_with` | No [IMPL] | R2 D1, D4; R8 D3, D4 |
| Profile selection | Charter ordered rules; Core hardcoded `(mission, action)` table for built-in steps (R3, code read) and a weighted score (R8, R9, from Charter's appendix, not re-read in code) | No; the two descriptions of Core were not reconciled | R3 F5; R8 F8; R9 D5 |
| "Role" | Charter: open, pack-defined; Core status events: closed `implementer, reviewer, system` | Different models, same word [CONSUMER] | R9 F3 |
| Authority vocabulary | Events `mission_owner, advisory, informed`; Charter `operator`, `performer`; Wayfinder Architect | No mapping found [CONTRACT] | R9 F8, D7 |
| Glossary homes | Charter Contextive file; Core `docs/context`; open-packs foundation glossary | Not verified | R5 F6 D12; R7 F9 |
| File classification, retired-id guards, bundle schema version | open-packs script mirrors; composer constant | Held by pin, review or comment; not verified | R5 F6 D8, D9, D13 |
| Digest recipes | Core, open-packs sidecar, service | Not interchangeable [CONTRACT] | R4 F22 |

R5 notes that since ADR-0055 D3 no conformance corpus holds the two sides together; only the pins bound their drift [INFERENCE] (R5 F6).

### 4.3 Dependencies the reports flagged as unnecessary (all [INFERENCE], R5 F10)

- Composer derives an interpreter from the CLI's shebang and imports a Python package to find content directories.
- Composer hard-codes Core's `selected_<kind>` keys and bundle schema version.
- Open-packs CI re-implements `file-kinds.yaml` in Python beside calling the Java `pack-doctor`.
- Open-packs tracks Core's test file names by comment to keep a vocabulary check in step.
- Core's outer packages hold 231 baseline reaches into activation internals and call `CharterOfferingService` directly.
- The service contract fixes client-internal `builtin:` guard ids to validate packs.
- Charter pins open-packs trees while open-packs pins Charter; Core and open-packs pin each other in opposite directions.
- A governance read in Core depends on a service process-lifecycle subsystem (stated design, ADR-0011†, ADR-0034).

## 5. Relevant evidence for Wayfinder design sessions

Only links the reports themselves made. No report cited C-09, D-07 or D-08.

| Wayfinder question or topic | Evidence | Report |
|---|---|---|
| Q-13 and `coordination-semantics.md`: hierarchy restrictions "may be policy ... held by Charter" | Charter has no construct for a hierarchy policy; levels govern packs, not Missions or organisational units. An absence, not a contradiction [INFERENCE] | R1 §5 |
| Session 2.1, lifecycles of a Mission | Two levels decided: the step machine of the mission type, and a lifecycle "instantiated once per work package"; only the second is a reusable artifact [DECISION, ADR-0050 d18] | R3 §5 |
| Session 2.2, terminality and cancellation | `terminal` on states; no "fulfilled vs unfulfilled" marker; cancellation is an ordinary transition; leaving a terminal state is Core's undeclared `force` [CONTRACT, DECISION] | R3 §5 |
| Session 2.3, declared vs current state | Charter declares, the client runs; Charter stores no run state [DECISION, ADR-0050 d1, d2] | R3 §5 |
| Session 2.4, definition revision binding | Core freezes the mission template per run and blocks on drift; the freeze is clone-local and gitignored; no record ties a Mission to a pack revision [IMPL, Core] | R3 §5; R4 F7 to F10 |
| Session 2.5, who notices an unworkable definition | Service load checks: a terminal state exists, states reachable, no two targets per state and event, guard references resolve [DECISION, ADR-0050 d17 amendment; service not run] | R3 §5 |
| Session 2.6, tasks and work packages | Charter has steps and one-level substeps; "work package" only as the `per:` unit; "task" is not a kind [CONTRACT] | R3 §5 |
| Sessions 3.x, guards | Verdict is pass, fail or could not evaluate; no pending transition; guards are synchronous with a timeout [DECISION, ADR-0054] | R3 §5 |
| Sessions 4.x, outcomes and evidence | Evidence is workspace-file presence plus opaque guard verdicts [CONTRACT] | R3 F6 |
| Sessions 6.1 to 6.5 and D-06, recursion and child Missions | No child-Mission construct, parent or depth policy, or cycle rule in Charter; nearest hooks are `submachine` (a lifecycle) and recursive substeps (#513, open) [CONTRACT, INFERENCE] | R3 F8 |
| INV-01, no engine-owned state names | Lane names are owned by Core and shared with events (ADR-0050 d21); six `builtin:` guard ids are client vocabulary fixed in the contract [CONSUMER, CONTRACT] | R3 §5 |
| C-08 and session 5.5, senses of "authority" | At least five carriers today: pack position, integrity and requirement levers, role pins, the operator role with a human performer, the Events decision-point authority role; no record connects them [INFERENCE] | R9 §5 |
| INV-12, Human in Charge, upheld by Charter and Mission Engine | Charter holds the operator role, the performer flag, role pins and the refusal to serve the fallback for the operator role; it holds no human identity [INTENT, CONTRACT] | R9 §5 |
| D-12, delegating or handing over approval (open) | W ADR-0001 (Accepted): authority belongs to a role held by a human, conferred by one recorded act [DECISION] | R9 F6 |
| Candidate subdomains Governance vs Collaborative execution | Participant and assignment facts are in Core and Events; authority, policy and guard facts are in Charter; delegation is in both [INFERENCE] | R9 §5 |
| Four candidate distinctions (semantic ownership, decision authority, stewardship, persistence) | The `human-in-charge` profile and Core's status actor split stewardship and persistence across two repositories for one question [INFERENCE] | R9 F6 |
| Ruling "Untraceable approval: Governance defect" | Nothing in a Mission's durable record says which charter governed a step. R4 did not read the ruling's context [CONSUMER for the absence; INFERENCE for the link] | R4 §5, F11 to F18 |
| `inception-dossier.md`: "Keep open-packs pinned before Charter contract alignment" | Wayfinder's only pin statement in this area; it says nothing on governance pinning for a Mission [INTENT] | R4 §5 |
| `domain-language.md`, "Words with more than one sense" | The same need appears in Charter and Core glossaries, met by hand in term names; "context" alone has glossary, action, activation and Wayfinder senses [INTENT, INFERENCE] | R7 §5 |
| Topics on which Wayfinder is silent at this revision | CRG relations (R2 §5), creeds, values, ethos, tension (R8 §5), the pack composer (R5 §5); greps only [INFERENCE, by absence] | R2, R5, R8 |

## 6. Amendment 1 additions

### 6.1 Conceptual distinctions the Charter model draws

Observations of what exists.

| Distinction | Where drawn | Ref |
|---|---|---|
| Followed vs used: rules are followed; resources (templates, assets, skills, glossary contexts) are used; paradigms are adopted | [INTENT] conceptual model, logical model | R7 F8 |
| Level vs derivation: a closed precedence class beside a level-independent dependency graph | [DECISION] ADR-0048, ADR-0053 | R1 F1 |
| Removal vs deactivation vs uninstall: pack-wide by a derived pack; one project's own choice; the author's or registrar's act | [DECISION] ADR-0030, ADR-0013†, ADR-0081 | R1 F8 |
| Requirement vs integrity: presence and content protection are independent levers | [INTENT] conceptual model; [DECISION] ADR-0031, ADR-0063 | R1 F5, F6 |
| Informs vs decides: values make trade-offs visible and never decide them | [DECISION] ADR-0028; [INTENT] conceptual model | R8 F1, F9 |
| Tension vs conflict: two valid rules that pull apart stay in force; a conflict (same id, same level) is refused | [DECISION] ADR-0045, ADR-0048 d9 | R8 F4; R1 F7 |
| Role vs profile vs performer: steps name roles, never profiles; performer is `agent` or `human` on the profile | [DECISION] ADR-0032, ADR-0078 d4 | R3 F5; R9 F3 |
| Declares vs runs: Charter declares a machine and checks the declaration; the client runs and enforces | [DECISION] ADR-0050 d1, d2; ADR-0054 d4 | R3 F4; R5 F5 |
| Hard vs soft dependency: `requires` against `suggests`, with separate reach rules | [DECISION] ADR-0059 D2 | R2 F3 |
| Edge vs reference-shaped field: several fields mint no edge by decision | [DECISION] ADR-0064 d11 | R2 F10 |
| `avoid` vs anti-pattern: one is about words, the other about practice | [DECISION] ADR-0049 d16 | R7 F8 |
| Same name in two contexts vs clash on one term URN | [DECISION] ADR-0049 d12, d13 | R7 F1 |
| Refuse and settle explicitly vs precedence among peers ("Explicit rulings, never accidental order") | [INTENT] rules page; [INFERENCE] | R1 F7 |
| Identification vs recovery: digests are "opaque to consumers"; they show that governance changed, not what it was | [CONTRACT]; [INFERENCE] | R4 F21, F34 |

### 6.2 Established Charter decisions that constrain ecosystem integration

All Accepted per the reports unless noted; several carry amendments. A dagger marks an ADR superseded in part (see section 0).

| ADR | Constraint | Ref |
|---|---|---|
| 0008, 0010, 0021, 0055 | Java rewrite replaces the Python charter; one switch-over for offering reads; the contract is the seam with a generated client; the design, not Python's answers, is the acceptance oracle | R5 F2 |
| 0011† | The seam fails closed; one daemon per worktree; no Python fallback; every read fingerprints its inputs | R4 F6; R5 F2 |
| 0015, 0017† | The charter repository is canonical for structure, contracts and pack schemas; "consumers, core included, adapt" | R5 F4 |
| 0005 | The service owns pack registration and distribution; Core is a generated client; the committed artifact is the pin | R4 §2.4; R5 F5 |
| 0033 | Local active charter is source of truth; one charter per project, none per Mission; upgrades opt-in; "local wins, visibly" | R4 F1, F23; R1 F5 |
| 0012†, 0063 | Integrity levels; tighten never loosen; a project loses its veto over an owner-permitted override | R1 F6 |
| 0030, 0031 | Removal vs deactivation; requirement authored as a governing preset; `org-charter.yaml` retired and refused by name | R1 F5, F8; R9 F2 |
| 0048, 0053 | `depends_on` composition; three levels, none added; sibling conflict refused; absent selection key means none | R1 F1, F2, F8 |
| 0059 | Cascade set; whole-artifact layer override; per-switch gate | R2 F3, F4; R5 X9 |
| 0025†, 0027†, 0028, 0045, 0064, 0077 | One structural edge per unordered pair plus at most one tension; edges authored only in graph documents; `impacts`, `replaces`, `delegates_to` retired as relations | R2 F1, F7, F10 |
| 0044, 0050, 0054 | Sanitized mission-type shape; declared state machine and lifecycle; guards as data, client-enforced, fail closed; Charter runs no machine | R3 F1 to F4 |
| 0032, 0068, 0069, 0078 | Steps name roles; selection order; fallback profile; `operator` reserved for a human-performed profile | R3 F5; R9 F3 |
| 0049, 0076 | Glossary contexts; pack glossary is the only authored vocabulary source; whole-context override; vocabulary reads | R7 F1 to F3 |
| 0014†, 0067, 0080 | Creed data reaches the API after the cutover; "Nothing creed-related gates the cutover" (ADR-0014† d7); unweighted paradigm principles; model recommendation advisory only | R8 F2, F7, F8 |
| 0034 | Local and hosted deployment options; cross-project views are in the commercial line | R5 X4; R9 F8 |
| Charter `system-context.md` [INTENT] | Charter DTOs never go into spec-kitty-events; the service appends nothing to the event ledger | R5 F9; R9 F4 |

### 6.3 Generality: demonstrated, asserted, and software-specific

**Demonstrated** (by the R6 probe on the CLI's Python charter, or by non-software pack content):
- A publishing house was written as an org pack plus a project-layer mission definition and two project-layer step contracts, registered, activated and run to the runtime's terminal state [IMPL, Core runtime, installed CLI f6b0050689] (R6 §0, F1, F6).
- Directives, tactics, procedures, open role tokens, profiles, two mission types with different step sequences, two lexicons, a tension with a reconciler, optional guidance and a required floor were expressed "naturally" [IMPL] (R6 §4).
- The lifecycle schema's state ids are free tokens; a manuscript lifecycle with a `legal-hold` state validates against the service schema [CONTRACT, schema only] (R3 F2; R6 F6).
- Roles are open kebab tokens in the contract [CONTRACT] (R3 F5).
- Glossary contexts admit any number of domains with overlapping names; one shipped instance (`replay`) exists [DECISION, IMPL] (R7 F1, F3).

**Only asserted** (decided or intended, with no contract, no run, or no authored instance):
- Mission types with their own transitions and guards (ADR-0050; not in the schema) [DECISION vs CONTRACT] (R3 F1).
- Creed and value weights for any project (ADR-0014†; no representation) [DECISION vs CONTRACT] (R8 F2).
- Context-dependent vocabulary at the point of work (`applies_to` advisory; one authored `vocabulary` edge in all packs) [DECISION, IMPL pack sources] (R7 F5, F6).
- Multi-tier organisations and two peer organisations: paper derivations only, no fixture composed, not stated in any document [INFERENCE] (R1 F9, F10).
- Service-side enforcement of `locked` and must-have for the publishing pack: not tested [UNCERTAIN] (R6 §10).

**Software-specific assumptions the probe showed** [IMPL, CONSUMER unless noted] (R6 §8 item 2; R6 F3, F8; R3 F4):
- Four bootstrap action names; the `spec` artifact key at Mission creation; the styleguide scope enum (both sides); the interview's seven software questions; the git-branch topology for every Mission; "apply a code change" wording in the context render; 95 built-in software tactics in a publishing context [IMPL, CONSUMER].
- The six `builtin:` guard ids in the contract [CONTRACT]: R3 says five of six are review- and implementation-specific; R6 says all are software work-package checks.
- Work-package behaviour in Core is keyed on the name `software-dev` or an `implement` step id [CONSUMER] (R3 F9).

### 6.4 Natural seams and complicating dependencies (organisational intelligence vs work governance)

Seams and dependencies only, as the reports record them. No design is implied.

**Seams that exist today**
- Actor, review independence, attestations, decision records and Op records are already in Core and Events; the link back to Charter is by id only (a profile id, a `governance_context_hash`) [INFERENCE] (R9 F4).
- The contract carries no user, principal or actor; the activation document records what was chosen, never who [CONTRACT] (R9 F1).
- Integrity is computed as a maximum over a dependency closure with an ownership scope limit and needs no levels [DECISION, rulings C22, A15] (R1 §5).
- Charter DTOs and event shapes are kept in separate contract homes [INTENT] (R5 F9).
- Cross-project views, tenancy and org reporting are already ruled outside the open-core service [DECISION, ADR-0034, ADR-0031 d5] (R1 F5; R9 F8).
- R9's reading of what resolution needs vs what Charter happens to contain: needed are the activation document, composition and level order, the required set and integrity levels, role and profile selection inputs, the graph and the activation context; not needed are who chose, the organisation's description, a profile's `collaboration` block and accountability prose [INFERENCE, whole table] (R9 F7).

**Complicating dependencies**
- The required floor is defined by where a pack sits, so activation semantics depend on the `org` level [IMPL, DECISION] (R9 F8.1).
- Role pins express organisational structure as profile lineage; "a project cannot re-pin a role its org pinned" [DECISION] (R9 F8.2).
- Human authority is expressed as a role and a profile inside packs; the human's identity is not in Charter [INTENT] (R9 F8.3).
- Core's status actor embeds a Charter profile id, and review independence is computed on it [CONSUMER] (R9 F8.4).
- Core dispatch branches on which level a profile came from [CONSUMER] (R9 F8.5).
- Two authority vocabularies exist with no mapping [CONTRACT] (R9 F8.6).
- Organisational rules are stored as the same kinds as work rules; no classification exists [IMPL] (R9 F8.7).
- `org_name`, `interview_defaults` and `governance_policies` exist only in Core's file that the service retired; no record says where they go [INFERENCE] (R9 F2).
- Layer override, floor union, sibling settlement and built-in read-only name exactly three levels in contract, Java and Python [CONTRACT, IMPL] (R1 §5).
- Borderline items R9 could not place: the routing catalog and the project creed [INFERENCE] (R9 F7).

### 6.5 The R6 publishing probe in brief

> **Architect's warning, kept visible: schema validation is not operational execution.** Column (a) is schema shape only. Column (b) is the CLI's Python charter. The Java service was not run. "svc" means the service's JSON Schemas, validated standalone with R6's own classifier, which approximates `file-kinds.yaml`. The mission definition and two step contracts sat in the project layer; work packages, review, accept and consolidate were not exercised.

| # | Expressed item | (a) Validates against schema | (b) Loads and activates in the CLI | (c) Reaches a participant | (d) Operationally enforced |
|---|---|---|---|---|---|
| 1 | Shared governance, editorial practices | CLI yes; svc yes for directives and tactics, procedures and styleguide after reshaping | yes | partial: full text only under the four software action names; ids only for `copyedit`, `legal-read` | no (guidance only) |
| 2 | Specialist profiles with differing ethos | CLI yes; svc only with `role`; `ethos` refused | yes | partial: by explicit `--include`; not in the step prompt | partial: profile recorded on the Op; no check that the role acted |
| 3 | Templates | no schema (payload) | yes | partial: `spec.md` scaffolded; the rights form listed but not fetchable | partial: scaffold executed; completion not checked |
| 4 | Optional vs required guidance | yes (both) | yes | partial: bootstrap text only | yes, for deactivation |
| 5 | Integrity restriction | svc `policy.yaml` yes; CLI refuses the key | partial | not tested | partial: deactivation refused; shadowing and pack removal allowed |
| 6 | Two mission types with own lifecycles | step sequences yes (both); svc lifecycle and guard kinds yes but not attachable; CLI has neither kind | yes | partial: step id and title only | partial: sequence and input gates executed; evidence and guards not |
| 7 | Editorial and legal lexicons | yes (both, different shapes) | yes | no, unless fetched by id | not tested |
| 8 | Project creed (competing values) | no place in either contract; as a directive, yes | as a directive, yes | partial: text under software action names; id only for publishing actions | no |
| 9 | Mandatory obligation (libel review) | yes | yes | partial (as item 1) | **no**: the runtime reached its terminal state after the free-text required-input step was answered "skipped"; nothing checked the answer's content or who gave it; nothing links that step to the required directive |
| 10 | Practices in tension | yes (both; token differs) | yes | partial: `--json` only, one side only, software action names only | partial: advisory warning; never blocks |

Source: R6 §2. Supporting detail: R6 F1 (obligation), F2 (two pack shapes), F3 and F4 (context and prompt), F5 (integrity), F7 (tension), F8 (creed), F9 (lexicons). R6 lists eight workarounds, including the creed written as an advisory directive and the first document mapped onto the `spec` key (R6 §4).

## 7. Questions requiring Architect judgement

Consolidated and merged where two reports asked the same thing. The reports raised 75 questions (R1 9, R2 11, R3 7, R4 7, R5 7, R6 7, R7 9, R8 10, R9 8); all 75 are carried below, in 50 numbered items. Each names the reports that raised it.

**Topology and organisation**
1. Is `pack_level` a closed three-value precedence class with structure expressed only through the dependency graph, or is ADR-0012† d8's "any tier added later" still a live intention? (R1 Q1)
2. Does `org` denote an organisation's governance and an accountable party, or any registered non-default pack and an ordering? (R1 Q4; R9 Q1)
3. Is the asymmetry intended whereby a same-level copy of a preset id replaces the parent's must-haves while a later level's copy adds to them, and whereby a same-level child cannot replace its parent's `open` artifact by id? (R1 Q2, Q3)
4. For two peer organisations on one project, is refusal until a joint pack settles the intended answer, or something else? (R1 Q5)
5. Does `parent_pack` keep a meaning distinct from `depends_on`, and what replaces Core's `extends:` chain once `org-charter.yaml` is gone? (R1 Q6, Q9)
6. Where is the information in `org_name`, `interview_defaults` and `governance_policies` meant to live, if anywhere? (R9 Q4)

**Obligation, integrity and enforcement**
7. Is "mandatory" a property of guidance (cannot be removed) or of work (a transition cannot be taken)? (R6 Q1)
8. What does directive `enforcement` mean operationally next to the activation-level required floor, and does "locked implies required" hold? (R8 Q6; R1 Q8)
9. Is "a value-based preference never displaces a mandatory obligation" an intended principle or a consequence of what is built? (R8 Q1)
10. Is removal by a derived pack (ADR-0030) intended to be built? (R1 Q7)

**Mission definition and lifecycle**
11. Is a Mission's own lifecycle the step list of its mission type, a declared `lifecycle` artifact, or both; and is a domain lifecycle a property of the mission type, the work package or the subject of the work? (R3 Q1; R6 Q4)
12. Does `submachine.per` stay `work_package` only, and may a submachine be a mission type? (R3 Q2)
13. Which is the authority for the work-package lifecycle: the pack artifact, Core's `wp_state.py` or events' `Lane`? (R5 Q5)
14. Is the closed `builtin:` guard list in the Charter contract intended? (R3 Q3; R5 Q6)
15. Are RACI, audit steps, `step_type` and step-level decisions meant to return as declared concepts, stay in the engine, or go; and is typed transition evidence a Charter concept or guard-internal? (R3 Q4, Q6)
16. Is a step with no `role` the intended reading for `specify`, `plan` and `tasks`? (R3 Q5)

**Resolution over time and traceability**
17. When packs or activation change while a Mission is in flight, is "seen at the next step" intended, or only a consequence of one live active charter; and does Core's per-run template freeze survive? (R4 Q1, Q2)
18. Does a Mission event or status row cite the governance that applied, and if so by version labels or by content identity? (R4 Q3)
19. Is recoverability of a past resolution a requirement, or is identification enough? (R4 Q4)
20. Do ADR-0033 d7 (side-by-side versions, opt-in upgrade) and the lockfile of ADR-0005 d3 still stand as intended? (R4 Q5, Q7)
21. Which copy of the activation is the authority for a step in a lane worktree or with uncommitted edits: the committed file, the root working tree, or the service copy? (R4 Q6)

**Ecosystem boundary**
22. Which schema authority binds open-packs content consumed by Core 4.x before the cutover, and which reader defines "expressible today"? (R5 Q1; R3 Q7)
23. Is the seam the 11-symbol `charter.offering.api`, the facade set, or the generated client of ADR-0021? (R5 Q2)
24. With ADR-0055 D3, what holds the Python and Java vocabularies together until the last switch, or is nothing meant to? (R5 Q3)
25. Is the pack composer in scope for 5.0, and which surface does it consume? (R5 Q4)

**Relations**
26. Are `refines`, `instantiates`, `rejects` and `applies` meant to have computed meaning, and which endpoints does `applies` connect? (R2 Q1 to Q3)
27. Is a generic `enhances` content merge intended for guidance kinds, and is one relation intended for both the step and the profile merge rule? (R2 Q4, Q5)
28. Which reconciliation rule is intended: one reconciler reaching both sides, or each side reached by any reconciler; and is Core's enforcement lattice part of the intended semantics? (R2 Q6; R8 Q5, Q7)
29. Is a `requires` cycle refused or tolerated, and is slot replacement across orientation and relation type intended? (R2 Q8, Q9)

**Values and judgement**
30. Is "bias" (ADR-0014†) the same concept as "ethos", and what may a ranking do if the gating experiment returns "go"? (R8 Q2, Q3)
31. Where does the creed live relative to a pack, and does its prose part ship independently of the numeric gate? (R6 Q3; R8 Q4)
32. Does a tension reach the participant in every action context that lists both sides, and is "deactivate one side" a resolution? (R6 Q2; R8 Q9)
33. May a reconciler state a fixed resolution order, as the shipped one does? (R8 Q8)

**Vocabulary and knowledge**
34. What tells a participant which of two contexts applies to a bare word, and does `applies_to` remain advisory? (R7 Q1, Q2; R6 Q6)
35. Is vocabulary meant to reach an agent's prompt, and through which read? (R7 Q3)
36. Is a glossary context the home of descriptive domain knowledge in general or of term definitions only, and is term-level provenance intended to be absent? (R7 Q5, Q6)

**Authority and organisational intelligence**
37. Are the Charter role `operator`, the CLI "operator" cited in rulings and Wayfinder's "Human in Charge" one concept or three; and do the Events and Charter authority vocabularies describe the same thing? (R9 Q2, Q6)
38. Are rules about how an organisation works meant to be distinguishable from rules about the work, and is a profile's `collaboration` block part of governance resolution? (R9 Q3, Q5)
39. Is the routing catalog governance for a piece of work or organisational policy that Charter serves? (R9 Q7)
40. Is rich context meant to be tied to action names, and are the `spec` key and git-branch topology software-pack concerns or core concerns? (R6 Q5, Q7)

**Further questions raised by single reports**
41. Is the lineage pass-through limited on purpose to an ancestor's `requires` and `scope`? (R2 Q7)
42. Do edges carry explicit provenance, or positional provenance only? (R2 Q10)
43. Is it accepted that `overrides`, `enhances`, `delegates_to` and `impacts` each name both a current or former relation and a non-edge data field? (R2 Q11)
44. `product.md` says "Not hosted" and ADR-0034 decides a hosted option: which stands? (R5 Q7)
45. Is the taboo list meant to be scoped by context? (R7 Q4)
46. Is the charter repository's own glossary (ADR-0029) meant to stay outside the pack glossary mechanism? (R7 Q7)
47. Is whole-context override the long-term composition rule for vocabulary, or is a per-term rule expected? (R7 Q8)
48. Where does Mission-local vocabulary live once Core's learning and clarification pipeline is retired? (R7 Q9)
49. Is the glossary's "Guideline" (highest precedence) a concept of the Charter model? (R8 Q10)
50. Which of the four candidate distinctions does "the artifact's author sets integrity" express? (R9 Q8)

## 8. Not verified across the whole exercise

- **The Java Charter service**: never built or run. Not verified: determinism, `stale_input`, `pinNotHeld`, the digests on a real answer, enforcement of `locked` and must-have, profile selection, lifecycle load checks, tension projection, vocabulary reads, registration and closure checks (all reports §7).
- **Pinned Core**: no probe ran against `5b8f2318c`. The installed CLI is at `f6b0050689` (R6 §1). R4 and R5 did not confirm which commit the installed CLI was.
- **Core at its pack pin**: whether Core's pinned open-packs snapshot passes the Java validators; whether all 19 HEAD packs fail Core's validator (3 probed); how Core reads the new glossary shape; whether the pinned commit predates `depends_on` (R1 §7; R5 §7; R7 §7).
- **Paper derivations**: multi-tier and two-organisation cases were derived from rules, not composed (R1 §7).
- **Grep-level claims**: "stored and validated only" for three relations; no non-step, non-profile `enhances` merge; "no event carries a charter revision"; absence of a guard/1 runner, of `selectAgentProfile` callers and of mission-type readers in Core; Wayfinder's silence on relations, values and the composer (R2 §4; R3 §7; R4 §7).
- **Core behaviour taken from Charter's own documents, not traced in Core**: the weighted profile-selection score; "later-declared pack wins" (R1 F7 and D6, citing the Charter's `divergences.yaml`); DIV-222 and DIV-617 (R2 §7; R8 §7; R9 §7).
- **Not traced**: whether any Core read already routes to the service through the seam; `WorkflowSequence` usage; Core event emission; what a human-performed review records as actor; how Core sets `authority_role` (R2 §7; R3 §7; R9 §7).
- **Probe limits**: R4's project had no compiled charter and no org pack (mode `missing`), so the digest and first-load findings are limited to that mode. R6 drove every step as one agent identity; dispatch by profile, work-package lanes, review, `accept` and `consolidate` were not exercised for the publishing types; one exit code was read through a pipe. R6's classifier approximates `file-kinds.yaml`. The deactivation-refusal, shadow and org-remove outputs were quoted in R6 but not captured to disk (the error code exists at Core `deactivate.py:366`).
- **open-packs CI**: its workflow was read, not run; it pins charter `f6f21e4c0`, not the inspected `acb4b140b` (R5 F4).
- **Equality of duplicated authorities**: guard equality between the pack lifecycle and Core's FSM; the open-packs mirror script against `file-kinds.yaml`; the three glossary homes; the composer's bundle schema version; JSON shape compatibility of the CLI commands the composer still can call (R5 §7).
- **ADRs not read in full**: many were read by status line, heading or grep only. Each report lists which (for example R1: 0037, 0042, 0065, 0068, 0076, 0083; R5: 0059, 0074, 0034, 0048; R7: 0053, 0074, 0064; R9: most bodies other than 0031). `EndpointTable.java` was not read by R7 or R8.
- **Issue trackers and PRs**: none were opened; every issue number comes from a document that cites it. Whether "I8 probe, issue #21" and "experiment #2538" are the same experiment is not confirmed (R8 F3).
- **Lightly inspected repositories**: pack composer (R5 only, server side; web UI not read), spec-kitty-events (greps and a few files), quickstart (greps), Wayfinder (greps and cited pages; draft pages are intent under discussion).
- **Rules recorded only in a draft page**: several operator rulings (C29, C31, A15, C34) are recorded in the draft rules page and mission decision files, not in an ADR body (R1 §4).
