---
title: "Engineering directive: Purpose before proxy"
description: The engineering directive of 2026-12-08 that practices serve their benefits, not observable adherence, and that it prevails over conflicting guidance.
doc_status: active
updated: 2026-12-08T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, engineering, verification, governance]
authors:
  - The Architect
related:
  - context/founding-sources
  - operations/repository-governance
  - operations/ways-of-working
---

# Engineering directive: Purpose before proxy

> [!NOTE]
> **Source record.** The engineering directive "Purpose before proxy", given
> as an operator instruction on 8 December 2026 and relayed to the agent
> session that made this change. In that session the instruction's giver
> confirmed it as the Architect's direction. The instruction asks for the
> directive to be adopted in Wayfinder's agent guidance and governance, and
> rules that where existing guidance conflicts, the directive prevails. The
> directive is being authored in Charter's foundation pack; until it lands
> there, this record holds the text, and it will then link to that home. The
> directive's text below is unchanged, except that its five section labels
> are headings. This page ratifies nothing, changes no status and is not
> edited to track later decisions.
>
> **Its home since 2026-12-10.** The directive landed in Charter's foundation
> pack as [`DIRECTIVE_056`](https://github.com/open-kitty/open-packs/blob/f3349a75a4c345549d981d55514cd5baa2a82f6c/packs/foundation/directives/056-purpose-before-proxy.directive.yaml),
> at open-packs commit `f3349a75`. Its wording there matches the text below;
> the pack sets each rule out with its section label as a prefix.

## Purpose before proxy

Engineering practices exist to realise benefits. Observable adherence is not a substitute for those benefits.

### Verification

- Verify meaningful behaviour, contracts, architectural boundaries and operational guarantees.
- Prefer verification that remains valid under behaviour-preserving implementation changes.
- Do not introduce tests solely to increase coverage, mutation scores, test counts or other quantitative indicators.
- Do not assert incidental implementation names, private structure or interaction sequences unless they represent an intentional guarantee.
- Preserve meaningful negative cases and evidence that verification can detect relevant failures.

### Engineering practices

- Use test-first development where it provides useful feedback, design discovery or defect reproduction.
- Do not retrospectively manufacture procedural compliance.
- Report the actual development sequence and evidence honestly.
- Treat recommendations as recommendations unless their applicable governance explicitly establishes an obligation.

### Enforcement

- Distinguish the importance of an expectation from the appropriate consequence of deviation.
- Exercise explicitly permitted discretion.
- Do not introduce additional enforcement merely because an expectation exists.
- Establish whether an existing actor, mechanism or boundary already provides the necessary protection.
- Escalate consequential ambiguity rather than inventing additional obligations.

### Complexity

- Before introducing a compensating mechanism, investigate whether the generating constraint can be removed, simplified or relocated.
- Prefer a single authoritative representation of a rule where practical.
- Consider the maintenance burden introduced by implementation and verification together.
- Do not undertake unrelated historical cleanup merely to demonstrate compliance with this directive.

### Evidence and authority

- State what verification establishes and what remains unverified.
- Do not describe delegated review as independent without explaining its actual independence.
- Technical permission does not establish delegated decision authority.
- Existing integrity protections, mandatory checks and release requirements remain in force.

The objective is improved engineering outcomes, not additional compliance artefacts.
No separate attestation, checklist, test suite or recurring report is required merely to demonstrate adherence to this directive.
