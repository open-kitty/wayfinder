---
okf_version: "0.2"
title: "Operation Front Door: the practical experience"
description: "What the ecosystem's instruments, guidance and records did for this research, where they got in the way, and what was compensated for. Evidence from one session."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, front-door, catfooding, evidence]
related:
  - research/operation-front-door-2026-12
---

# Operation Front Door: the practical experience

*Research evidence, 17 December 2026. The coordinating session's own account
of doing this work with the ecosystem's instruments, written at the end of
it. One session, one undertaking. It reports what happened; it does not
equate commands run or records made with effectiveness.*

## The unit of work

**Ad hoc, under Wayfinder's own contribution practice.** The work is
Mission-shaped (several sittings, a reviewable deliverable, a hand-over),
and its home is Wayfinder, which has no `.kittify`. A governed Op or Mission
there would mean creating `.kittify/` and `kitty-ops/` in Wayfinder. The
commission reserves that to the Operator, and the Lab reports that
`dispatch` does it as a side effect. The alternative, opening an Op in doc-kitty (the one
RC9-ready checkout) for work that lands in Wayfinder, would have produced a
record in the wrong repository. So no Op or Mission was opened. This was
decided from the Lab's relayed observation and the commission's boundary;
`dispatch` was not tried, even in a scratch clone.

Later the same day the Operator's direction made Undertaking II's
continuation conditional on a demonstrated governed Op journey. The
Dispatcher reports that a separate qualification session ran a full Op on
RC9 in doc-kitty. That journey's observations are
[evidence](./evidence/consumer-evidence-undertaking-i.md). It does not
change how this research was done.

The released instrument was still used, from doc-kitty, for everything
that did not need a governed unit: loading the squad procedure, and the
delegates' profiles and charter context.

## What materially helped

- **The squad procedure, loaded with the instrument.**
  `charter context --include procedure:adversarial-squad-deployment`
  resolved in doc-kitty and gave the casting rule (distinct lenses over
  headcount), the structured output, the second-opinion rule and, most
  usefully, the findings-disposition contract. The disposition table on the
  [findings page](./README.md#5-disposition-of-the-squads-findings) exists
  because the contract asked for it, and it made the deferred findings
  visible as deferred rather than silently left out.
- **The opposed lens.** It found the single most consequential fact, that
  RC9 already ships an unused orientation skill, and it forced the design
  question that shaped everything after: why would a second skill reach
  sessions when the first did not.
- **Profiles, partly.** Each delegate reports applying its profile's
  boundary and two or three built-in directives (decision documentation,
  boundaries, scope creep, terminology). The boundaries visibly held: the
  curator did not design and the architect did not implement.
- **Wayfinder's records.** The Native Kitty disposition (D1 to D4), ADR-0007
  and the Open Door commission did most of the architectural work: they
  answered in advance whether pointers are legitimate, how provisioning
  differs from adaptation, and how absence differs from unavailability.
  Without them the design would have been invented here.
- **The standing orientation.** It told this session which instrument to
  use, to choose a unit first, to research with a squad before designing,
  and to consult Wayfinder; it did all four. Whether it would have done so
  from the commission alone cannot be told, because the commission said the
  same things.
- **The hold.** The Dispatcher held this work until Undertaking I's
  qualification completed, then the Operator released it. The six consumer
  observations relayed during the hold became evidence on the findings page.

## Where the system got in the way

- **The starting folder.** This session, like Undertaking I's, started in
  `/home/user`. There `session-start` printed nothing, and `profiles list`
  and `charter context` failed. Every instrument call had to be made from
  inside a repository.
- **Borrowed governance.** The only Kitty-ready repository was doc-kitty,
  so every delegate's `charter context` returned doc-kitty's docs-site
  charter, which reported itself incomplete. All four delegates said it did
  not help. Only the built-in directives the profiles cite were useful. The
  instrument resolves governance for the project you stand in, not for the
  undertaking you hold.
- **Doctrine out of reach.** `cloud-session-dispatch` is not resolvable
  outside its pack, and the pack's repository is refused by RC9. It was read
  by path.
- **No governed unit where the work lives**, as above.
- **The procedure's own wording.** It tells each delegate to run
  `charter context --action <action>`; the actions are mission steps
  (specify, plan, implement, review, …), and research is not one.
  Delegates used `plan` and `review`.

## Where this session compensated, and why

- It used doc-kitty as a host for the instrument, because nothing else
  would answer from `/home/user`. That is why the charter context was the
  wrong one.
- It wrote one shared context note for the delegates, holding the
  commission, both source documents in summary and the Dispatcher's
  observations, because nothing in the ecosystem carries a commission to
  delegates. It was a summary written by the coordinator, which is itself a
  channel for the coordinator's framing to reach every lens.
- It checked the consequential claims itself
  ([findings, section 6](./README.md#6-what-the-coordinating-session-checked-itself)),
  because four delegates briefed by one session are not independent.

## Mechanisms: useful, unnecessary, unavailable

| Useful | Unnecessary here | Unavailable |
|---|---|---|
| `adversarial-squad-deployment` and its disposition contract; `agent profile show`; the profiles' boundaries and directives; Wayfinder's dispositions and ADRs; the Dispatcher's hold and relayed observations; Doc Kitty's validation and the site build, which caught a published page referring to unpublished research | The project policy in `charter context` (the host's, not this work's) | A governed Op or Mission in Wayfinder; `session-start` output; `cloud-session-dispatch` by selector; `spk-start-here` in any Claude skill root |

## The amendments

Two amendments arrived after the first proposal. The first, the
commissioning disposition, asked for an architecture review, an
independent review and an editorial pass. The two reviews ran, and their
findings were folded in before the second amendment arrived. The second
asked for one review and editorial pass covering both amendments. The
editorial pass had already started; it was stopped before it changed
anything. After the toolguide work, one further combined review and the
editorial pass were run. So the first amendment's material was reviewed
twice; that is said rather than hidden.

The commissioning principle was applied to this session's own later
briefs: each named the objective, authority and sources and told the
delegate to load its profile and guidance itself. Whether that changed the
delegates' behaviour cannot be told from one round.

## What this does not show

That the squad produced better findings than one careful session would
have: there was no control. That the delegates applied their profiles
rather than reporting that they had: only their stated boundaries can be
compared with what they did. That orientation helped: this session was
oriented by its commission as much as by anything installed.
