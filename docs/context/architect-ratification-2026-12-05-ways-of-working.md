---
title: Architect's ratification of the ways of working
description: The Architect's decision of 2026-12-05 ratifying Wayfinder's ways of working at revision 9408114, settling four operational choices and reviewing the personas.
doc_status: active
updated: 2026-12-05T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, ratification, ways-of-working]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-interview-2026-12-04-wayfinder-charter
  - operations/ways-of-working
  - adr/0001-architectural-authority-and-knowledge-lifecycle
---

# Architect's ratification of the ways of working

> [!NOTE]
> **Source record.** The Architect's message of 5 December 2026, given to the
> agent session that conducted the
> [charter interview](./architect-interview-2026-12-04-wayfinder-charter.md),
> in reply to the presentation of the complete
> [ways of working](../operations/ways-of-working.md) for explicit
> ratification. The message is unchanged; lines that stand alone as titles are
> headings. This page is not edited to track later decisions.
>
> **How it was applied.** Under
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2, the ways-of-working page carries `doc_status: active` and a `verified`
> stamp naming the Architect (`human:stijn-dejongh`, the holder listed in
> CODEOWNERS). The stamp's time, 2026-12-05T11:18:43Z, is when the recording
> session received this message.
>
> ADR-0001 requires the Architect to author or confirm the markers in the pull
> request that introduces them. They were presented for that confirmation in
> pull request [#7](https://github.com/open-kitty/wayfinder/pull/7), and the
> Architect confirmed them there on 5 December 2026
> ([confirmation](./architect-confirmation-2026-12-05-markers-and-personas.md)).
> The approval takes effect when that confirmed change is on `main`.
>
> The ratification concerns the practices. It is not the adoption or
> activation of any technical Charter configuration.

## Architect's decision — 5 December 2026

I ratify the Wayfinder ways-of-working document at revision "9408114".

Proceed with recording the ratification in accordance with ADR-0001, including the approval marker, provenance and corresponding changes to the repository's contributor guidance.

Present the approval markers in PR #7 for my confirmation, as required by the existing governance.

### Remaining operational choices

1. Authorised maintainers: maintain the explicit allocation of authority in repository governance. No additional appointments by assumption. I will allocate these responsibilities when appropriate.
2. Evidence significance: leave this to proportionate judgement and review. Introduce examples later if actual difficulties warrant them.
3. CONTRIBUTING.md: accept the proposed consolidation. Further consolidation should be driven by demonstrated duplication or confusion.
4. AGENTS.md: retain the two concise approval and evidence guardrails alongside the pointer to the ways-of-working page. Identify them as summaries of applicable governance, not independent sources of authority.

### Persona review

The four personas form a useful, complementary collection. They describe different information needs and reading contexts, not mutually exclusive categories of people. One person may read Wayfinder from several of these perspectives.

I approve their substance, subject to the following minor refinements:

- Reader personas do not confer responsibilities, obligations or authority. Review the interpretation of the "responsibilities" metadata field. Distinguish anticipated reading behaviour from legitimate obligations. Preserve schema compatibility where necessary; do not initiate a tooling change.
- The Innocent Bystander is under no obligation to continue reading or consult further material. Preserve the persona's quirkiness.
- The Software Engineer should be able to identify deficiencies in intended architecture as well as implementation deviations. Constructive challenges to architectural intent are valuable contributions.
- The Architect reader persona is distinct from the governance role. Preserve this distinction.
- The Kitty Maintainer's component-local stewardship does not imply unrestricted individual decision authority. Qualify statements concerning ownership and authority accordingly.

Retain the persona collection as a small set of useful reading perspectives. Do not expand it speculatively.

These refinements do not delay or reopen the ratification of the ways-of-working document.

### Completion

Apply the ratification changes, record the decision and its provenance, complete the persona refinements, and validate the resulting pull request.

Once the approval markers have been confirmed and the pull request is ready, report its status.

The ratified ways-of-working document is our authoritative reference for subsequent Charter composition and assessment.

Ratification of these practices does not constitute adoption or activation of a technical Charter configuration, nor authorisation to introduce new tooling, implementation work or additional governance.

Keep those concerns separate.
