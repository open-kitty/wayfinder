---
title: "Withdrawing Core's orchestrator-api: the Operator's decisions of 25 December 2026, as relayed"
description: "Core withdraws its machine interface orchestrator-api; the Orchestrator and spec-kitty-mcp are archived; design authoring goes with it. Approved by the Architect first-hand."
doc_status: active
updated: 2026-12-26T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, operator, orchestrator, machine-interface, core, retirement]
authors:
  - The Operator, as relayed
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-22-crossroads
  - plans/open-decisions
---

# Withdrawing Core's orchestrator-api: the Operator's decisions of 25 December 2026, as relayed

> [!NOTE]
> **Source record.** These are the Operator's decisions D1 to D5 on Operation Ghost Protocol, the retirement of Core's machine interface `spec-kitty orchestrator-api`. The Operator gave them on 25 December 2026 in the question dialog of the research session that wrote the Ghost Protocol inventory, Op `01MAP2DFDZN159Z5KFM6MQHD63`.
>
> None of them reached the session that made this record (`session_019C2Tk4aKCj4Zpt1ESFcc7B`) from the Operator directly. They came in two ways, kept below in literal blocks:
>
> 1. **The inventory.** The research session recorded the answers in the inventory itself (evidence: open-kitty/spec-kitty, `kitty-ops/research/01MAP2DFDZN159Z5KFM6MQHD63/ghost-protocol-inventory.md` at commit `07494008`, branch `op/ghost-protocol-research`).
> 2. **The commission.** The Root Dispatcher (`session_019C2Tk4FVcpEaNNTZmcgAVV`) relayed the decisions in the brief that commissioned the Core Mission. The relay's wording differs from the inventory's.
>
> **What did not come through.** The wording of the question dialog. No hash of any original exists. The SHA-256 of each block as recorded is stated with the block (UTF-8, one trailing newline).
>
> **Standing.**
> - These are the Operator's decisions. They are not an approval of any page, and they accept no decision record ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> - Decision D1 gives the Architect the recording of the withdrawal here. The entry they bear on, [how higher-level coordination is realised, and the Orchestrator](../plans/open-decisions.md#how-higher-level-coordination-is-realised-and-the-orchestrator), first carried only a *proposed* closure.
> - **Approved, 26 December 2026.** The Architect approved the proposed closure first-hand in the landing session (`session_019C2Tk2cpxGRZRmyxXTGNoq`); [the approval](#the-architects-approval-first-hand) is quoted at the end. The entry records the closure as decided. How higher-level coordination is realised stays Deferred.
> - **What the approval covers.** The question asked about the closure, and the approval is recorded as an approval of the closure. The option the Operator chose also said "and D1–D5 as confirmed"; D1–D5 are therefore read as confirmed in so far as the closure rests on them. Their texts below stay as relayed.
>
> **What it bears on.**
> - The deferred entry above, and its Q9 row.
> - Crossroads' list of what is kept whichever option is chosen (evidence: [`research/operation-crossroads-2026-12/orchestration.md`](https://github.com/open-kitty/wayfinder/blob/b913e73b6d4e22e0d3d1c858a707a9c9c9208bdc/docs/research/operation-crossroads-2026-12/orchestration.md), "a programmatic surface for external drivers and agents that versions honestly"). Under these decisions that item is dropped, not kept.
> - Core's own record: a Core ADR that supersedes Core ADR 4.x `2026-10-07-2` (evidence: open-kitty/spec-kitty issue 8569, Mission `orchestrator-api-retirement-01MAP9KQ`).

## 1. The answers, as the inventory records them

Recorded text SHA-256 `b608e5c75f2f9f72d48ec6e192265a18603f749562ae9edc3b7efc22068b5aa2`.

```text
### Operator answers (asked with AskUserQuestion in this session, 2026-12-25)

- **D1:** record the withdrawal in both places. The Architect closes the Wayfinder entry, and a Core ADR records the withdrawal and supersedes ADR 4.x `2026-10-07-2`.
- **D2:** archive `spec-kitty-mcp` together with the Orchestrator. Retirement breaking it is accepted.
- **D3:** retire the design-authoring capability **and** the receipt gates in one go. API-authored Missions lose that provenance check. Slice C removes `api_authoring_completion_gate` and `native_finalization_scope` along with the write side.
  - **Design-context Charter check** (`test_governed_mission_type_surfaces.py:260-417`): it moves to `agent mission create` (Operator answer, 2026-12-25). Slice C re-homes the guarantee that the design context reads the definition `create` would record, and its test, onto `agent mission create` before removing `build_design_context`.
- **D4/D5:** slice A follows S1's merge and precedes S1b and S4. "Orchestrator 2" is treated as not a live client.

```

## 2. The decisions, as the Root Dispatcher relayed them

From the brief commissioning Operation Ghost Protocol, received on 25 December 2026.

Recorded text SHA-256 `c4a8b082d556d98ff5b74cba46826fbc2765fa2be53b21b5b3fbddafbc1bc1ba`.

```text
**Operator decisions**
- **D1:** The Architect records the withdrawal in Wayfinder. You write a Core ADR that supersedes 2026-10-07-2. Propose the Wayfinder record as a PR for the Architect's approval, and don't mark it active.
- **D2:** spec-kitty-mcp is archived together with the Orchestrator. Breaking it is accepted.
- **D3:** Retire the design-authoring capability, together with its receipt gates in `next` and `finalize-tasks`, in one slice. The design-context Charter served-id check **moves to `agent mission create`**, so every Mission's Charter context is checked. Keep that check.
- **D4/D5:** "Orchestrator 2" is not a live client.
- **Sequencing:** slice A starts after the Core rebuild's S1 merges (PR #8565), and before S1b and S4. Then B–E.
```

## 3. What the decisions say, in Wayfinder's terms

- **Core's machine interface is not a commitment of the 4.x line.** Core withdraws `orchestrator-api`. It provides no replacement write interface and no compatibility layer. Every capability the interface reached stays on Core's ordinary commands.
- **The Orchestrator and `spec-kitty-mcp` are archived.** Breaking them is accepted (D2). "Orchestrator 2" is not treated as a live client (D4).
- **Design authoring through that interface goes with it** (D3). The check that a governed Mission's Charter-supplied definition is the one asked for stays at Mission creation, where every Mission starts.
- **The successor for programmatic readers.** If a consumer asks, the successor is the Mission Status Read API and machine-readable output from ordinary commands. This is the inventory's proposal. The decisions do not settle it, so it is not a decision here.
- **Not decided here.** How higher-level coordination is realised. That part of the deferred entry stays open.

## The Architect's approval, first-hand

The landing session's question and the Operator's answer, given as Architect
in that session on 26 December 2026:

```text
Question: Wayfinder #150 (head b19f2ac7) proposes closing the worklist entry on the Orchestrator: Core's machine interface (orchestrator-api) is not a 4.x commitment; the Orchestrator is archived; Crossroads' kept item 'a programmatic surface … that versions honestly' is dropped; realisation of higher-level coordination stays Deferred. Its decisions D1–D5 are recorded only as relayed. As Architect, do you approve this closure?
Answer: Approve as proposed
Option as offered: I record your approval first-hand (and D1–D5 as confirmed), fix its failing description and merge conflicts, and ask you again to merge at the new head.
```
