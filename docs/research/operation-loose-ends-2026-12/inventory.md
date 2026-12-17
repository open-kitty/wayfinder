---
okf_version: "0.2"
title: "Operation Loose Ends: capability and guarantee inventory of the tracker integration"
description: "What the inherited tracker integration does today and what it only intends: the Core command group, its persisted data, and the semantics recoverable from the spec-kitty-tracker 0.5.2 package. Evidence, with inference marked."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, tracker, inventory, guarantees, loose-ends]
related:
  - research
  - research/operation-loose-ends-2026-12
  - research/operation-loose-ends-2026-12/history-and-uncertainties
  - research/operation-loose-ends-2026-12/preserved-artifact
---

# Capability and guarantee inventory

*Research evidence, 17 December 2026. Not architecture and not a
decision. Core was read at [`7e57587`][core]; paths below are in Core
unless marked "package", which means the extracted
[0.5.2 artefact](./preserved-artifact.md). **Realised** means reachable
from the command line *and* asserted by a test. **Intended** means stated
in a docstring, comment or decision record without both.*

How it was read: two sub-readers, separate from this session but started
by it (same dispatcher, same model family), so not independent. One read
Core and ran its tracker tests (306 passed, 3 skipped as Windows-only) and
a manual smoke run against a stub `bd`; the other read the package
without installing or running it.

## What Core offers

The `spec-kitty tracker` group is always registered
(`cli/commands/__init__.py:405-408`). Only two providers work: Beads and
FP (`tracker/config.py:19`); Jira, Linear, GitHub, GitLab and Azure
DevOps are refused as removed (`:25-27`).

| Command | What it does | Standing |
|---|---|---|
| `providers` | Lists local and removed providers | Realised |
| `bind` | Writes the `tracker:` block and a credential entry | Realised |
| `status` | Counts cached issues and mappings | Realised |
| `map add` / `map list` | Upserts or lists Work Package ↔ external item mappings | Realised |
| `sync pull` / `push` / `run` | Egress gate, then the package's `SyncEngine` | Gate realised; **the engine is always mocked in Core's tests**. A smoke run against a stub `bd` succeeded |
| `unbind` | Clears the credential entry and the block, keeping a recorded egress decision | Realised |

```mermaid
flowchart LR
    CLI["spec-kitty tracker sync ..."] --> G{"Egress verdict<br/>tracker.egress"}
    G -- "refused / absent" --> X["Refusal"]
    G -- "permitted" --> E["SyncEngine (package)"]
    E --> B["Beads connector<br/>via gateway runner"]
    E --> F["FP connector<br/>ungated"]
    E <--> S[("SQLite cache,<br/>checkpoints, mappings")]
    B --> BD["bd CLI"]
    F --> FP["fp CLI"]
```

*The path a sync takes in Core today. A box is a code unit, not an
architectural component.*

## Guarantees

| Guarantee | Where | Standing |
|---|---|---|
| **Egress consent.** Every sync refuses unless `tracker.egress: permitted` is recorded in the project's `.kittify/config.yaml`; absent, refused, illegal or unreadable all refuse | `tracker/egress_verdict.py:210-254`; `local_service.py:223-270` | Realised; pinned by `tests/tracker/test_egress_verdict.py`, `test_tracker_egress_config_3108.py` and the architectural guard `tests/architectural/test_tracker_egress_guards_3108.py` (G1 to G8: one connector call site, three gated callers) |
| **Beads lifecycle protection.** `bd` calls are denied unless on an allow-list (`list`, `show`, `create`, `update`, `dep add`, `comments add`); assignment, status and claim flags are banned | `tracker/gateway.py:145-289,432-463`; package `connectors/beads.py:43-45,169-216` (A5 guard) | Realised: 33 gateway tests, and wiring tests against the installed package |
| Gateway authority and conflict reporting (`authority_report`, `record_conflicts`) | `gateway.py:487-517` | **Intended only**: the runner is discarded after the connector is built (`local_service.py:368`) |
| Gateway token freshness and scope | `gateway.py`; `local_service.py:397-417` | Realised but vacuous: a broad token minted per command, 300 s life |
| FP protection | none | **None**: FP uses the ungated factory connector (`local_service.py:374-379`) |
| **Credential file safety.** TOML, mode 0600, exclusive create, no-follow, atomic replace, under a lock | `tracker/credentials.py:53-175` | Realised (`tests/tracker/test_credentials.py`, `tests/unit/test_credential_write_safety.py`) |
| **Field ownership.** `external_authoritative`, `spec_kitty_authoritative` or per-field `split` | `local_service.py:381-392` → package `policy.py` | Reachable, **unverified**: no test asserts the mapping; an unknown owner value is dropped silently |
| **Conflict resolution** | entirely in the package | Not exercised by Core |
| **Resumable pull.** Checkpoints keyed `provider:workspace` | `local_service.py:235-281` | Realised for pull and run; **push keeps no checkpoint**. Core sets the engine's private `_checkpoint` |
| Idempotent cache writes | `tracker/store.py:313-468` | Realised (`tests/tracker/test_store.py`) |

**Documentation drift (evidence).**
`docs/migrations/tracker-egress-refusal.md` still describes a retired
consent channel (`sync.enabled`, `spec-kitty sync opt-in`) and a
`map list --provider` option that does not exist; the code is stricter
than the page. `docs/development/docs-retrieval-index.yaml:787` says the
group is gated by the hosted-sync flag; it is not. Several gateway
comments still call the 0.5.x types unpublished.

## External references

**Evidence (package).** An `ExternalRef` is `(system, workspace, id)`
with an optional human key and URL; its identity is
`"system:workspace:id"` (`models.py:48-66`). The cache is keyed by that
identity: the external reference *is* the local key, with no separate
identity map (`store.py:10-24`). Core adds one mapping: a Work Package id
to an external item, unique per `(system, workspace, external_id)`
(`tracker/store.py:313-324`).

**Inference.** For a future capability, the reusable idea is small: a
reference is a triple naming the system, the container and the item, with
a URL as a convenience, not as identity.

## Field ownership and conflicts

**Evidence (package).**

- The governed fields are title, body, status, issue type, priority,
  assignees, labels, parent, links and custom fields (`policy.py:20-31`).
- Three modes: everything external, everything local, or a per-field map
  with a default of *shared* (`policy.py:8-45`).
- A field owned by one side takes that side's value **silently, with no
  record**. Only *shared* fields produce a conflict record (field, both
  values, resolution, strategy) (`conflicts.py:19-98`).
- Strategies: external wins, local wins, newer timestamp (ties go to
  external), manual review (keeps local, flags it; strict mode raises).
- A push that would write a field the local side does not own is refused
  before any call (`sync.py:395-411`). Unsupported fields are stripped
  and recorded as `patch_field_denied` (`sync.py:435-472`).

**Inference.** Hosted connectors in 0.5.2 do not declare assignment or
terminal-transition capabilities, so a push through them would strip
assignee and done/canceled changes. Not run.

## Synchronisation

**Evidence (package).**

- `pull` resumes from a cursor, de-duplicates each page, merges per field
  and advances the checkpoint only after a whole page (`sync.py:136-248`).
- `push` reads the whole remote index, creates or patches, with
  idempotency keys `sync:<identity>`; per-item failures are recorded, not
  fatal (`sync.py:250-393,571-591`).
- `sync()` is pull then push (`sync.py:474-498`).
- Persisting checkpoints is the host's job, as the one tracker decision
  record still in force requires
  ([history](./history-and-uncertainties.md#decision-records)).

## Missions and external items

**Evidence (package).** `mission_sync` maps one Mission to one source
issue: it seeds a Mission from an issue and publishes Mission state back
as a status patch, a `spec_kitty_mission` custom field, blocking links
and a backlink comment (`mission_sync.py:74-284`). It has no Work Package
mapping. Core does not call it.

## Egress consent

**Evidence.** The package has no consent mechanism; consent is entirely
Core's (`egress_verdict.py`). The superseded decision record of
2026-08-04 states the principle Core kept: consent is keyed on the record
being sent, never on ambient context
([history](./history-and-uncertainties.md#decision-records)). Today it
is keyed on the project of the bound configuration.

## Hosted and local halves

**Evidence.** Core uses only the local half (Beads, FP, the runner, the
context type, the sync engine and its models). The package root imports
every module, hosted ones and `httpx` included, so any tracker command
loads the hosted half (verified by the Core sub-reader). The hosted half
(`hosted.py`, `nango.py`, `discovery/`) depends on a hosted proxy and on
`spec-kitty auth login`, both removed from Core.

[core]: https://github.com/open-kitty/spec-kitty/tree/7e5758778cf831b7a218c6a55375a527bf4a8a65
