---
title: "Standing guidance for implementing sessions: the Operator's runbook of 19 December 2026"
description: "The Operator's runbook for implementing sessions of 2026-12-19, given to the Cloud Kitty Root Dispatcher and relayed to the Lab, kept verbatim with the request to reconcile it."
doc_status: active
updated: 2026-12-19T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [direction, source-record, delegation, commissioning, landing, authority, cloud-kitty]
authors:
  - The Operator, as relayed
related:
  - context/founding-sources
  - handbook/delegating-to-specialists
  - architecture/domain/organisational-domain
  - operations/ways-of-working
---

# Standing guidance for implementing sessions: the Operator's runbook of 19 December 2026

> [!NOTE]
> **Source record, relayed; the runbook confirmed by the Operator.** This
> page keeps two texts of the Operator,
> the Architect, from 19 December 2026, as they reached the session that
> wrote it:
>
> 1. **The runbook** "For Kira: standing guidance for implementing
>    sessions". The Operator gave it to the Root Dispatcher of Operation
>    Cloud Kitty on 19 December 2026. The Operator then relayed it to the
>    dispatcher of the Custodian Lab, which passed it, as a file, to the
>    Lab session that prepared this page. The file is 3,061 bytes with
>    sha256
>    `b25ff1642e8254c03528f592580552304505dbb9ac0cf8405d6b521b55c21415`.
>    It is reproduced [below](#the-runbook) byte for byte: the lines between
>    the fence lines, each ended by a newline, give that digest.
> 2. **The Operator's request** that came with it, on preserving and
>    reconciling this practice, and the note on applying it. The Lab's
>    dispatcher quoted both as verbatim in its commission to that session.
>
> **Its standing.** The Operator later confirmed the runbook first-hand,
> in the dispatcher's session, not in the session that wrote this page
> ([Confirmation](#confirmation)). The text is unchanged by that; only its
> standing is. Under Wayfinder's conventions a direction that reaches the
> recording session by relay is recorded as relayed, and so is this
> confirmation
> ([acceptance of ADR-0007](./architect-acceptance-2026-12-16-adr-0007.md);
> [Event Horizon disposition](./architect-disposition-2026-12-17-event-horizon.md)).
>
> **What this record is not.** It documents the Operator's practice. It
> ratifies no page, accepts no decision record and grants no clearance to
> any session: the runbook itself says that clearance relayed through
> another session is information, not consent. Where its rules should live,
> and how they reconcile with existing guidance, is the subject of the
> [research on standing practice](https://github.com/open-kitty/wayfinder/blob/main/docs/research/standing-practice-2026-12/README.md),
> which proposes and decides nothing. Apart from the confirmation below,
> this page is not edited to track later decisions.

## The Operator's request

As relayed, verbatim, in the knowledge-preservation part of the request:

> Recover the existing dispatcher, implementation, commissioning and
> onboarding guidance. Identify where this standing practice should be
> recorded or reconciled so future sessions can discover it without
> requiring the Operator to repeat it. Preserve the supplied runbook as
> source material. Prefer improving existing applicable guidance over
> adding another overlapping directive. Coordinate the findings with Cloud
> Kitty and Front Door, so subsequent environment initialisation and
> bootstrap qualification can benefit from this knowledge. Do not make the
> Receptionist responsible for granting authority or administering
> permissions. Environment-level consent requirements remain applicable.
> Relayed clearance must not be used to circumvent them.

And, on applying it, as relayed (the ellipsis is the relay's):

> distinguish: Authorisation to undertake commissioned work. Discretion
> within that authorised undertaking. Consultation on consequential
> decisions, uncertainties and inconsistencies. Actions requiring separate
> authorisation. … This does not supersede the Operator's preference for
> erring on the side of consultation. It clarifies what has already been
> authorised.

## Confirmation

As relayed by the Custodian Lab's dispatcher to the session that wrote
this page, on 19 December 2026: at about 10:10 UTC, in the dispatcher's
session, the dispatcher asked the Operator "Do you confirm the relayed
implementer runbook first-hand?", and the Operator replied "yes". The
Operator did not give the confirmation in the session that wrote this
page, and this page records it as the dispatcher relayed it. The
confirmation is of the runbook below as the Operator's standing practice
for implementing sessions. It grants no clearance by itself to any
session: a session still obtains its clearance from the Operator as its
environment requires, as the runbook's section 4 says.

## The runbook

```markdown
# For Kira: standing guidance for implementing sessions

**From:** the Operator (the Architect), given to the Root Dispatcher of Operation Cloud Kitty on 2026-12-19.
**Purpose:** a standing instruction that Kira can format and pass on to any engineering environment that commissions implementation work, now or later.
**Applies to:** sessions commissioned to carry out a Mission (spec, plan, work packages). It does not apply to read-only Ops, triage or research.

## 1. Permission to start

- An implementing session asks the Operator **once** for permission to start a Mission run.
- After that it needs no separate approval to start any commissioned work package or to run a review subagent.
- A blanket clearance ("the entire Mission may run") covers every work package in that Mission.

## 2. Pushing

- An implementing session may push to **its own topic branches** whenever it needs to.
- It does not have to ask for each push. The Operator's confirmation should not slow this work down.

## 3. Sequence after the commissioned work packages are done

1. **Consolidate.** Run the Mission's consolidation phase.
2. **Clean the branch history.**
   - Keep functional changes and bookkeeping commits in separate commits.
   - Squash the bookkeeping commits together so the history reads cleanly.
3. **Rebase onto the main line, then push.**
4. **Pre-PR review.** Launch a lightweight review squad.
5. **Remediate.**
   - Fold each finding in as a remediation commit.
   - Dispatch that work through subagents that are profile-loaded, charter-aligned and model-disciplined.
6. **Changelog.** Update it if the repository has one, in the form the repository requires (for example, fragments), then push.
7. **Draft PR.** Open a draft pull request, and watch it until CI is green.
8. **Ready.** Once it is green, mark the PR ready for review and tell the dispatching session, or the Operator if there is none.

## 4. What stays outside this clearance

- Merging, releasing, and changing repository settings or protections.
  - These remain with the Operator and the appointed Landers, under the existing landing rules: rebase merge, claim before landing, defer to anyone else who pushes.
- Releases go to GitHub, never to PyPI.
- Pushing to `main` or to branches other than the session's own.
- Clearance relayed through another session is information, not consent. An environment whose safeguards require consent given in the acting session may still ask the Operator directly, for example with a question card.

## 5. Notes on interpretation

- **"Model disciplined":** each subagent runs on a model suited to its task, following the model-routing guidance of the repository's charter.
- **"Lightweight" review squad:** a small number of reviewers with distinct lenses, including an opposed lens, in proportion to the change's risk. It does not replace any review the repository's charter makes mandatory.
- **Bookkeeping commits:** status events, Op and Mission records, and other tool-written files, kept apart from commits that change behaviour or content.
```
