---
title: "Execution-service direction: the Architect's approval of 30 December 2026"
description: "The Architect approves the six active pages changed for the execution-service direction, and rules that the service is Core's own executor made persistent."
doc_status: active
updated: 2026-12-30T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Context
kind: Reference
tags: [source-record, approval, execution, custody]
authors:
  - The Operator, as the Architect, first-hand
related:
  - context/founding-sources
  - context/architect-disposition-2026-12-30-execution-service
  - design/execution-domain-and-undertaking-custody
  - plans/open-decisions
---

# Execution-service direction: the Architect's approval of 30 December 2026

> [!NOTE]
> **Source record.** The Operator, who also holds the Architect role, gave
> these answers first-hand on 30 December 2026 in the question dialog of the
> session that aligned Wayfinder with the direction
> (`session_01E5wJU9wptFrPfaihugVtHN`, Spec Kitty Op
> `01MB325184CFKRBTR6WPY7AMC5`), which wrote this record. The questions are
> quoted as the session put them, and the answers as chosen. The session
> received the first two at 2026-12-30T09:12:41Z and the third at 2026-12-30T09:13:49Z; the `verified`
> stamps carry the later time.
>
> The text inside the block hashes to SHA-256
> `e23cfbea75c60361d04ca4f383d8aec325067d3b7cdd91ad5b781517b6ac7681` (UTF-8, one trailing newline).
>
> **Standing.** The Architect's approval of the six pages below, by the act of
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2, and one ruling. The markers were entered on his explicit instruction
> (`AGENTS.md`). This record approves nothing further and is not edited to
> track later decisions.

```text
Question (Architect): Do you, as Architect, approve the six already-approved Wayfinder pages as changed in pull request 195 (commit 82b23f6), so that I may renew their approval stamps?

The pages: the design article on the execution domain and undertaking custody (the main change), the System Design hub, operational coordination, candidate realisations, and one added row each on the Context hub and the changelog.

The article now says: a persistent execution service is the preferred direction, Core's CLI is one of its consumers, extraction is remediation, and read-only custody is a proposed first increment that nobody has commissioned. The CLI-first advice is kept as history. Two passes by a reviewer I started and briefed are handled.

Read it at https://github.com/open-kitty/wayfinder/pull/195/files
Option chosen: Approve all six (Recommended): I renew the six stamps and record that you approved them here, in this session. This does not merge the pull request.
Answer: Approve all six (Recommended)

Question (Architect): Is the persistent execution service Core's own executor made persistent, or a separate component beside Core?

Today's accepted architecture (ADR-0007 and Keystone decision D8) gives Core the execution of work and the decision on transitions. Your disposition of 30 December does not say which reading you mean. It is recorded as open question ES-9.
Option chosen: Core made persistent (Recommended): Core keeps execution and transition decisions, now offered as a service, and the CLI becomes a client of it. ADR-0007 stands. A later split stays possible.
Answer: Core made persistent (Recommended)

Question (Architect): Does your approval also cover the wording that records your answer on the execution service? It changes two of the six pages after the version you approved, so I ask before renewing the stamps.

Design article, replacing the paragraph marked Open: "Decided by the Architect on 30 December 2026: the service is Core's own executor made persistent, not a component beside Core. Core keeps the execution of work and the operational decision on transitions, now offered as a service, and its CLI becomes a client of it. A later split stays possible. Whether undertaking custody is offered by the same service is not settled by this: it falls under deployment topology (ES-3)." The article's list of open questions no longer names this one.

Context hub, one more row, listing the record of these answers: "six changed pages approved as active, Candidate marks kept; the execution service is Core's own executor made persistent".
Option chosen: Yes, covers it (Recommended): I renew all six stamps on the pages with this wording and record both answers.
Answer: Yes, covers it (Recommended)
```

The first two questions were put on the pages as committed at `82b23f6`, on
the branch of pull request 195. The third covered the wording that records the
answer to the second.

## What was decided

- **Approved as `active`, Candidate marks kept,** as they stand in pull
  request 195:
  - `design/execution-domain-and-undertaking-custody.md`
  - `design/README.md`
  - `architecture/domain/operational-coordination.md`
  - `architecture/candidate-realisations.md`
  - `context/README.md`
  - `changelog/README.md`
- **ES-9 answered:** the persistent execution service is Core's own executor
  made persistent, not a component beside Core.
  [ADR-0007](../adr/0007-core-executes-work-and-consumes-established-governance.md)
  stands.

The approval covers the statement of the design's standing, not the design,
which stays a candidate. No implementation is commissioned.
