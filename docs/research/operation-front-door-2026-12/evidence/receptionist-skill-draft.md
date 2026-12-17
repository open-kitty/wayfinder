---
okf_version: "0.2"
title: "Operation Front Door: an illustrative Receptionist skill draft"
description: "A small illustrative SKILL.md for the Receptionist, kept as research material. Not a production skill, not published, not integrated, not qualified."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, front-door, harness, draft]
related:
  - research/operation-front-door-2026-12
  - research/operation-front-door-2026-12/design
---

# Operation Front Door: an illustrative Receptionist skill draft

*Research material, 17 December 2026. Illustrative only: it shows the shape
the [candidate design](../design.md) describes, so that the design can be
argued about concretely. It is not a production skill. It has not been
installed in any harness, run or qualified, and placing it anywhere is
environment provisioning, which this research does not do. Its
`references/` files are named, not written. Its name and every word are
open to the Captain's and K4::Navigator's editorial authority.*

The `SKILL.md`, as it would sit in a skill directory:

````markdown
---
name: receptionist
description: >-
  Orient yourself on entering work in the Open Kitty ecosystem: use this when
  you start a new brief, start outside any repository, or are unsure which
  repository, instrument, authority or unit of work applies. Not for resuming
  work that already has a record (handover, open Op, Mission in progress).
---

# Receptionist

Find out where you stand before you decide how to work. This skill decides
nothing for you, installs nothing and starts nothing. It helps you answer six
questions and say plainly what you could not find.

## First: entering or resuming?

If your brief continues recorded work (a handover note, an open Op under
`kitty-ops/`, a Mission in progress), you are resuming: use the rehydration
route for that undertaking, not this skill. You may still check question 2.

## The six questions

Answer each as present, absent, unavailable or undetermined. Absence is
ordinary. Unavailability is reported, never read as absence.

1. **Undertaking.** What is asked, by whom, with what authority? Does the
   brief name the unit of work? If not, the choice and its options are set
   out in DIRECTIVE_053 (see references/where-things-live.md); read it there.
   Surface the choice; make it after orienting, and say why.
2. **Instruments.** Is `spec-kitty` on PATH? Run it with `--version` and
   check nothing else shadows it. Where your environment distinguishes a
   released instrument from a development build, follow what it says. If
   none is present, say so and carry on without it; how to acquire,
   install or upgrade an instrument is in its toolguide or product
   documentation (see references/where-things-live.md), read as plain
   files, not reproduced here.
3. **Location.** Is the working directory inside a repository? Is that
   repository governed (`.kittify/`), and does the instrument accept it? Check
   by running one cheap command; do not rely on a health string. List the
   other checkouts. See references/situations.md for refusals.
4. **Authoritative material.** Wayfinder holds intended architecture and who
   decides; note each page's standing (draft, decided, accepted). A Charter,
   where established, says what applies; consult it, never infer it. Open
   Packs offers material; available is not in force.
5. **Guidance.** In a governed repository with a working instrument, consult
   it (profiles, charter context) and note whose charter answered. Otherwise
   read procedures and profiles at their source by repository and revision,
   as advice without force, and say so. Before writing your own procedure or
   script for the task, look for an existing skill or procedure for that kind
   of task, and use it through the instrument when the instrument is there.
6. **Decision boundaries.** Which decisions are yours, which are the
   Operator's, the Architect's or a repository's maintainers'? Find the
   environment's and the repository's own statements of authority (for
   example a standing orientation, `AGENTS.md`, governance pages) and follow
   them, including what they say about relayed or second-hand instructions.

## Then

Choose your unit of work and begin, or ask. If it helps you, keep a short
working note of each question's standing and what you did not check; it is
your aid, not a deliverable, and nobody should ask you for it as proof.

## Never omit

- Do not install, upgrade, attach or configure anything to make orientation
  succeed: report what is missing and who provisions it.
- Do not create `.kittify/` or open an Op as a side effect of orienting.
  Know that `spec-kitty dispatch` creates both where they are missing.
- Do not treat "nothing established here" as "nothing applies".
- Do not infer intended architecture from the incumbent code.

## References (read only what you need)

- references/situations.md: absence and unavailability, per instrument,
  location, Charter, Wayfinder and unvendored doctrine.
- references/entering-vs-resuming.md
- references/where-things-live.md: pointers, each with repository, revision
  and what to do if it cannot be followed. It says where acquisition and
  installation guidance is known to diverge.
- references/harness-notes.md: where each harness looks for skills and
  instructions.
````

What it deliberately leaves out, against the original framework: a
precedence order, mode aliases, a progress log, a minimal or full switch, a
readiness banner, and any version number or installation path.
