---
okf_version: "0.2"
title: "Operation Unencumbered Kitty: the commission as given"
description: "The research commission of 15 December 2026, verbatim, with the working rules the dispatching session attached to it."
doc_status: draft
updated: 2026-12-15T00:00:00Z
type: Context
kind: Reference
tags: [research, commission, core, charter, unencumbered-kitty]
related:
  - research/unencumbered-kitty
---

# Operation Unencumbered Kitty: the commission as given

Given on 15 December 2026 by the dispatching session of the Custodian Lab
(`session_01JuXv6eDSzeQRZrSUUsSdWi`), which relayed it as the Architect's
commission. The squad did not receive it from the Architect directly; the
attribution to the Architect is the dispatcher's. The text below is verbatim.

## Commission

> **Research Commission — Operation Unencumbered Kitty**
>
> **Objective**
>
> Investigate the feasibility of wholesale removal of the historical doctrine and Charter implementation from Spec Kitty Core, replacing its necessary capabilities through consumption of the independently developed Charter service.
>
> Challenge the assumption that incremental integration, historical behavioural equivalence or schema compatibility is necessary.
>
> **Research approach**
>
> **A. Destructive reconnaissance**
>
> Within the laboratory environment, investigate what happens when Core's existing governance machinery is removed.
>
> Permission is granted to perform destructive local experiments. Temporary breakage, failing tests and incomplete functionality are acceptable research conditions.
>
> Identify what actually breaks through removal and experimentation, rather than relying exclusively on static dependency analysis.
>
> Distinguish between:
>
> - Genuine operational capabilities that become unavailable.
> - Consumers coupled to obsolete implementation details.
> - Tests protecting behaviour we intend to abandon.
> - Distribution and provisioning responsibilities that belong elsewhere.
> - Historical compatibility machinery that no longer serves a meaningful purpose.
>
> Do not construct a comprehensive non-regression suite before attempting removal.
>
> **B. Independent Charter consumption**
>
> Exercise the Charter service directly, without using the Spec Kitty CLI.
>
> Use appropriate Open Packs, a running service and a capable agent with lightweight guidance.
>
> Determine whether the service already provides sufficient functionality to satisfy the intended governance responsibilities.
>
> Identify actual capability gaps through use. Differences between Core and Charter schemas are not inherently deficiencies requiring remediation.
>
> **C. Minimal replacement**
>
> Investigate the smallest coherent replacement for the removed governance machinery.
>
> Core should consume governance rather than implement its own governance domain.
>
> Explore whether existing consumers can be adapted to use Charter directly, whether some responsibilities can be delegated to agents through skills, and whether certain historical capabilities need not be replaced at all.
>
> Retain deterministic tooling where it provides demonstrable value, particularly for contributors requiring more structured operational guidance.
>
> Do not assume that every existing consumer requires the same mediation mechanism.
>
> **D. Architectural assessment**
>
> Use Wayfinder as the reference for intended responsibilities and collaboration semantics. Treat the existing Core implementation as engineering capital and historical evidence, not as the specification for its replacement.
>
> Compare the feasibility of:
>
> - Wholesale removal and minimal replacement.
> - Selective retention of genuinely useful mechanisms.
> - Incremental responsibility transfer where concrete circumstances justify it.
>
> Challenge both destructive and conservative approaches.
>
> **Explicit non-objectives**
>
> - Historical feature parity.
> - Reconciliation of Core and Charter schemas for its own sake.
> - Preservation of obsolete Python governance interfaces.
> - Continuous releasability of experimental code.
> - A permanent compatibility layer.
> - A comprehensive rewrite of unrelated Core capabilities.
> - Production integration or release.
>
> **Expected findings**
>
> Provide empirical evidence addressing:
>
> 1. How much historical governance machinery can actually be removed?
> 2. Which meaningful capabilities are lost through removal?
> 3. Which can already be fulfilled by Charter?
> 4. Which require a thin consumer integration or additional tooling?
> 5. Which apparent requirements disappear once historical implementation constraints are abandoned?
> 6. What genuine obstacles make wholesale replacement impractical, if any?
> 7. What would be the most economical next engineering intervention?
>
> Report actual experimental outcomes, relevant changes, observed failures and consequential uncertainties.
>
> Do not mistake successful preservation of historical behaviour for successful architectural transformation.
>
> **Authority**
>
> Research and destructive local experimentation within the laboratory are authorised. Publishing, merging, changing the RC9 baseline and committing to a production replacement are not.
>
> The squad is expected to investigate feasibility, not manufacture justification for the Architect's preferred outcome.
>
> Remove first. Observe. Recover what matters.

## Working rules attached by the dispatching session

Summarised, not verbatim:

- Destructive experiments only in local clones and scratch branches; nothing
  pushed to `main`, no pull request, no release, tag or change to the RC9
  baseline.
- Part B is done without the Spec Kitty CLI.
- Focused tests, not whole-repository suites, unless that is the cheapest
  way to see what breaks.
- A sibling squad (Operation Bike Shed) researches direct Charter consumption
  by agents; the two work independently and did not coordinate.
- Findings are written into Wayfinder's research section on the branch
  `claude/unencumbered-kitty-research`; no pull request (a later instruction
  from the same dispatching session, relayed as operator direction).
