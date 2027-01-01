---
title: "Which documents go through custody: the ruling of 1 January 2027"
description: "The Operator on Q6: documents that govern an undertaking, such as spec.md and plan.md, are recorded through custody. Ordinary file commands stay as they are."
doc_status: draft
updated: 2027-01-01T00:00:00Z
type: Context
kind: Reference
tags: [source-record, ruling, custody, execution, undertaking]
authors:
  - The Operator
audience:
  - profile: architect
    guidance_text: The words that answer Q6, and what they leave open.
  - profile: kitty-maintainer
    guidance_text: Which documents Core is to record through the custody service, and which file operations stay as they are.
related:
  - context/founding-sources
  - context/architect-answers-2026-12-28-left-luggage
  - context/operator-disposition-2027-01-01-custody-service-lifecycle
  - design/execution-domain-and-undertaking-custody
  - plans/open-decisions
---

# Which documents go through custody: the ruling of 1 January 2027

> [!NOTE]
> **Source record.** The Operator, who holds the Architect role, answered this
> first-hand on 1 January 2027, in the question dialog of the session that lands
> Spec Kitty Core's pull requests. The same session wrote this record, on the
> Operator's answer that the ruling be added here.
>
> The text inside the block hashes to SHA-256
> `5fcf3397e475ccb58a667b0e94fecfc07b4d94d5c19142608c43dbe2398aef52` (UTF-8, one trailing newline).
>
> **Standing.** Direction. It approves no page and accepts no decision record
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> This page is not edited to track later decisions.

## The ruling

```text
Question put to the Operator, answered 1 January 2027, 18:41 UTC:

The custody service can now record a Mission's plan.md, only when a user opts in (PR #8847, landed today). For documents in general, Wayfinder leaves open how custody gets them (its question Q6). What do you want?

Offered: "Keep open for now (Recommended)", "Write through custody", "Custody picks them up".

Answer, in the Operator's own words:

For documents/artefacts pertaining to undertaking governance ( spec.md / plan.md / workpackage descriptions , .... ) -> route through custody. Regular FS commands should stay regular FS commands for now, unless there is a good reason not to do this.
```

## What it settles, and what it does not

The recording session's reading, not a ruling.

- **Q6, answered in direction.** Documents that govern an undertaking are
  recorded through custody: the specification, the plan, the descriptions of
  Work Packages, and others of that kind. The research had recommended the other
  way, that custody ingests what performers wrote.
- **Ordinary file operations stay as they are**, for now. A change to that needs
  a good reason.
- **Left open.** The full list of such documents, since the answer ends in
  "....": Q9 asks it for review narratives, matrices and tracer files. Also
  whether a performer may still draft a document in a working place before it
  is recorded.

What this bears on is on the
[worklist](../plans/open-decisions.md#questions-left-by-operation-left-luggage).

## Where things stand

Evidence from Core at commit `3f58c4d54e`, not intended architecture: a user can
opt in to record `plan.md`, and the documents of any Mission Type that
`spec-commit` records, through the custody service. Without that choice Core
commits them with Git itself. In both cases the performer first writes the file
in a checkout.
