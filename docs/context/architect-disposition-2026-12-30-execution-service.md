---
title: "Execution service, custody and extraction as remediation: the disposition of 30 December 2026"
description: "The Architect, Navigator and Custodian on two investigations: a persistent execution service stays the direction, Core's CLI is a consumer of it, and extraction is remediation."
doc_status: active
updated: 2026-12-30T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [source-record, disposition, execution, custody, extraction, performance]
authors:
  - The Architect, with the Navigator and the Custodian, as relayed
audience:
  - profile: architect
    guidance_text: The words the execution-service design is read against, and what they leave to design.
  - profile: kitty-maintainer
    guidance_text: What is endorsed for Core now, what is only direction, and what is expressly not commissioned.
related:
  - context/founding-sources
  - design/execution-domain-and-undertaking-custody
  - context/architect-answers-2026-12-28-left-luggage
  - context/architect-clarifications-2026-12-29-retirement-compatibility-reachability
  - plans/open-decisions
---

# Execution service, custody and extraction as remediation: the disposition of 30 December 2026

> [!NOTE]
> **Source record.** The Operator gave this text to the Custodian Lab
> dispatcher on 30 December 2026. The dispatcher relayed it, as the full and
> unedited original, to the session that wrote this record. An earlier relay
> had condensed sections 4 and 5, paraphrased section 6 and left out
> section 7; it is not used here. The text was copied from the relay by
> script, not retyped.
>
> The text inside the block hashes to SHA-256
> `51ed4b4b2bc40a67733a8c9ab7ebf659fb1c3fe1e5e63a5d3b35b7b7d4b58020` (UTF-8, one trailing newline).
>
> **Standing.** Direction. It approves no page, accepts no decision record,
> commissions no implementation of the execution service and adds no release
> prerequisite
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> This page is not edited to track later decisions.

## The disposition, as relayed

```text
# Execution-service investigations — Architectural disposition and follow-up commission

**To:** Custodian Lab — Cloud Dispatcher  
**From:** The Architect, Navigator and Custodian  
**Date:** 30 December 2026

Excellent work. We appreciate both the cloud performance investigation and CATLENA_KITTY's execution-service assessment, particularly their empirical approach, contrary findings and explicit acknowledgement of limitations.

The findings provide sufficient evidence to refine our architectural direction.

## 1. Accepted findings

We accept the distinction between:

- Cold process startup.
- Unnecessary dependencies and imports.
- Repeated work within individual operations.
- Repeated reconstruction of execution context.
- Actual service communication overhead.
- Production behaviour versus test-fixture expenditure.

The Catlena resident-process experiment provides particularly useful evidence. Repeated commands became approximately five to six times faster, with local HTTP transport accounting for approximately one millisecond.

However, `next` failed because Core's command registration depends on the first invocation encountered by the process.

This demonstrates why wrapping the present CLI in HTTP would not constitute a meaningful architectural extraction.

The experiment does not establish production readiness or concurrent execution correctness.

## 2. Architectural direction

The intended direction remains a persistent operational execution service, with clearly distinguished execution and undertaking custody responsibilities.

We endorse the proposed read-only custody capability as a sensible first increment, addressing the concrete interoperability needs already expressed by Ocelle Studio.

We do not, however, accept either:

- A requirement to embed this capability within the incumbent CLI architecture first.
- A requirement to demonstrate an additional external execution consumer before pursuing the established execution-domain direction.

**Core's CLI is itself an intended consumer of the execution service.**

Our existing human, agent and harness interactions already establish a need for operational execution capabilities. Ocelle Studio supplies additional consumer requirements rather than the sole justification for the architectural direction.

Implementation language, repository placement, deployment topology, revision semantics and authoritative undertaking identity remain design concerns.

## 3. Extraction as remediation

We distinguish two approaches:

- Comprehensively untangling the incumbent architecture before extracting capabilities.
- Untangling the architecture through the incremental extraction of coherent capabilities.

We favour the latter where practical.

Extract responsibilities, establish explicit execution context and contracts, migrate their consumers, and retire displaced implementation paths.

Do not reproduce incumbent implementation assumptions inside a service, nor undertake an extensive preliminary renovation of machinery we intend to retire.

Preserve necessary integrity checks, freshness guarantees, concurrency semantics and legitimate responsibilities.

Standalone operation must not become a justification for retaining competing authoritative implementations.

**Extract responsibilities, not merely code.**

## 4. Direct performance remediation

We endorse the independent improvements identified in Core [#8725](https://github.com/open-kitty/spec-kitty/issues/8725), subject to normal engineering judgement.

These improvements remain valuable irrespective of the service architecture.

Treat the broad lazy-import experiment as evidence of potential improvement, not as a ready-to-land mechanical refactoring.

Address unnecessary work at its cause, particularly:

- Repeated worktree enumeration.
- Repeated service discovery and client construction.
- Redundant definition reads.
- Repeated retrieval of identical operational history.
- Unnecessary import dependencies between operational capabilities.

Distinguish these from legitimate revalidation, concurrency and integrity requirements.

Do not establish additional numerical gates around incidental implementation behaviour.

## 5. Assurance relevance

The `setup-plan` performance ratio deserves explicit examination.

A faster `--version` can cause the ratio to deteriorate even when `setup-plan` itself becomes faster.

Please challenge the relevance of the protected guarantee and the suitability of its witness.

If a meaningful performance requirement exists, preserve it through representative evidence. If the requirement itself is obsolete or the proxy provides misleading assurance, retire the machinery accordingly.

Do not automatically replace it with another arbitrary threshold.

## 6. Dispatcher action — Commission a Wayfinder alignment session

Start a dedicated Wayfinder session to reconcile the existing architectural design and research material with the direction established above.

Provide the session with both investigators' latest assessments and this disposition.

The session should:

- Identify existing architectural pages, diagrams, research findings and open issues affected by the clarification.
- Preserve the historical investigations as historical evidence, while clearly marking superseded recommendations.
- Replace the earlier CLI-first sequencing recommendation with the current preferred direction.
- Incorporate extraction as a means of architectural remediation.
- Record the CLI as an intended consumer of the execution capability.
- Preserve the distinction between operational execution, undertaking custody, workspace infrastructure, Charter and Events.
- Incorporate the identified Ocelle Studio consumer requirements and its offer to evaluate a candidate contract.
- Distinguish intended architecture, preferred direction, proposed first increment, remaining design choices and empirical evidence.
- Use relevant Charter-provided architectural and documentation guidance.

Build upon the existing execution-boundary and custody research, including Wayfinder #164, #165 and related work.

The deliverable is a reviewed Wayfinder PR, with any necessary reconciliation of associated issues.

This is an alignment commission, not a new general research undertaking or implementation commission. Do not make it a prerequisite for the current Core cutover.

## 7. Dispatcher action — Inform the consolidation session

Relay both the cloud investigator's findings and CATLENA_KITTY's local assessment to the existing Core consolidation session.

The findings are particularly relevant to its work because consolidation and related operational commands account for substantial Git expenditure, repeated context resolution and expensive test execution.

Draw its attention to:

- Approximately 308 `git worktree list` invocations observed during a single `move-task` operation in the cloud investigation.
- Repeated Events service discovery triggering additional Git operations.
- Repeated retrieval of the same Mission overview and operational history.
- Repeated reads of recorded Mission definitions.
- Existing Git read-caching mechanisms that are not consistently used.
- The distinction between unnecessary repeated observations and necessary revalidation immediately before mutation.
- The ongoing retirement of incumbent mechanisms through the Events authority cutover.
- Core #8725 and the existing performance remediation work.

Ask the consolidation performer to consider these findings against its current code and implementation scope.

Where they reveal unnecessary machinery, duplicated resolution or avoidable expenditure directly relevant to its undertaking, it should exercise ordinary engineering judgement to simplify or remediate them.

Do not commission speculative caching infrastructure, a new performance-assurance subsystem or additional compatibility machinery.

Coordinate with CATLENA_KITTY and the existing performance investigator where appropriate to avoid duplicate work.

The architectural direction should inform its engineering decisions, particularly by discouraging further entanglement of operational capabilities with CLI mechanics. It does not authorise implementing the execution service within the consolidation undertaking.

## 8. Engineering judgement

We particularly commend the willingness to revise earlier conclusions, disclose failed experiments, correct findings against newer code and preserve contrary evidence.

The objective of these investigations was not to confirm our preferred solution. It was to improve the quality of our engineering decisions.

Both investigations have contributed to that objective.

Continue the current delivery focus. The Wayfinder alignment and knowledge transfer to the consolidation session should proceed alongside ordinary engineering work.

No comprehensive rewrite, compulsory preliminary refactoring programme, additional release candidate or new release prerequisite is commissioned.

**We need not finish repairing the old architecture before we can begin realising the new one. Responsible extraction is itself remediation.**

— The Architect, Navigator and Custodian

**IN COHESION WE TRUST.**

**HONK. PEW.**
```

## What it settles, and what it does not

The recording session's reading, not a ruling.

- **Settled in direction.** A persistent operational execution service, with
  execution and undertaking custody as distinguished responsibilities; a
  read-only custody capability as the first increment; Core's CLI as a
  consumer of the service; incremental extraction favoured, where practical,
  over untangling the incumbent first.
- **Not accepted.** Two requirements that earlier advice had set or implied:
  embedding custody in the incumbent CLI first, and showing a further external
  execution consumer first.
- **Left to design.** Implementation language, repository placement,
  deployment topology, revision semantics and authoritative undertaking
  identity.
- **Core's own.** Sections 4, 5 and 7 are addressed to work in Core
  (evidence: [Core issue 8725](https://github.com/open-kitty/spec-kitty/issues/8725)).
  Wayfinder records them and tracks nothing for them.

"CATLENA_KITTY" is the designation of the Operator's local agent session
working on Core. Its assessment is kept as
[research evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/execution-service-assessment-2026-12/README.md);
the cloud assessment is cited from the design article.

The design it bears on is
[execution domain decomposition and undertaking custody](../design/execution-domain-and-undertaking-custody.md);
what it leaves open is on the
[worklist](../plans/open-decisions.md#the-execution-service-what-the-direction-leaves-to-design).
