---
title: A verified stamp on every active page
description: The docs checks now fail when an active page has no verified entry; the five accepted ADRs carry one, recording their acceptance.
doc_status: active
updated: 2026-12-13T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [governance, approval, ci, tooling]
related:
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - operations/repository-governance
---

# 2026-12-13 — A verified stamp on every active page

On the Architect's instruction, given in the dispatching session ([recorded on the pull request](https://github.com/open-kitty/wayfinder/pull/43#issuecomment-7671475589)) on 2026-12-13, in the Architect's words:
"enforce verified on active pages through that follow-up PR".

## Added

- **The docs charter,
  [`docs/_meta/charter.yaml`](https://github.com/open-kitty/wayfinder/blob/main/docs/_meta/charter.yaml).**
  It requires `verified` on every page whose `doc_status` is `active`, with
  Doc Kitty's `required_fields.when_status` (from 0.8.0). The `docs-validate`
  frontmatter check and the site build both fail without it. The check is for
  presence only; it does not check that the entry names the Architect.

## Changed

- **The five accepted ADRs carry a `verified` stamp:** ADR-0001 and ADR-0003
  (2026-11-29), ADR-0004 (2026-12-01), ADR-0005 and ADR-0006 (2026-12-11).
  Each records the acceptance already stated under the record's Status, by
  the Architect (`human:stijn-dejongh`), on the date given there. No
  acceptance time was recorded, so each stamp reads midnight UTC of that date.
  No new approval is given. Each stamp is logged as an editorial correction in
  its record, as the Architect's
  [rulings of 2026-11-29](../context/architect-rulings-2026-11-29.md),
  section 1, require. ADR-0005 and ADR-0006 gain a corrections table to hold
  the entry.
- **ADR-0001 gains a dated pointer note** under Status: the check its
  Consequences said was missing now exists, for presence. No decision text
  changed.
- **[Repository governance](../operations/repository-governance.md#continuous-validation)**
  describes the rule.

## Not changed

- No page changes status. Every `active` page except the ADRs already carried
  `verified`.

## Landing

- Rebased on `main` after pull requests #41 and #42; the three commits
  are one.
- At landing, a reviewer checked each stamp against its ADR's Status
  (actor and date match for all five), the stamp's shape against the
  existing ones, and that Doc Kitty 0.8.0 reads `docs/_meta/charter.yaml`
  in both the frontmatter check and the site build. No findings on the
  change itself.
- The instruction was cited only by a session identifier, which a reader
  of the repository cannot open. It is now
  [recorded on the pull request](https://github.com/open-kitty/wayfinder/pull/43#issuecomment-7671475589),
  and the correction logs and this entry cite that record.
