---
okf_version: "0.2"
title: Operation Front Door II, December 2026
description: "How can people and agents administer Charter conveniently, can Pack Composer be revived as a Charter frontend, and what frontend foundations permit a later Kitty Studio? Research, 24 December 2026. Evidence and advice."
doc_status: draft
updated: 2026-12-24T00:00:00Z
type: Context
kind: Hub
tags: [research, front-door-ii, charter, pack-composer, kitty-studio, frontend, mcp, agent-skills]
related:
  - research
  - research/operation-front-door-ii-2026-12/debrief
  - research/operation-front-door-ii-2026-12/frontend-architecture
  - research/operation-front-door-ii-2026-12/commission
  - research/operation-front-door-ii-2026-12/evidence
  - research/operation-front-door-2026-12
  - research/operation-rosetta/r5-ecosystem-boundaries
  - architecture/logical-architecture
  - plans/open-decisions
audience:
  - profile: architect
    guidance_text: Whether Charter can be administered through a revived Pack Composer and through agent guidance, the browser constraint that shapes every option, a proposed frontend architecture, and eleven questions, resolved on 24 December 2026 by the Operator, acting as Architect, with the Navigator.
  - profile: kitty-maintainer
    guidance_text: What of Pack Composer survives, what Charter's contract covers, a demonstrated consumer interaction at pre-release, and seven slices. It authorises no implementation.
---

# Operation Front Door II, December 2026

*Research evidence and advice, 24 December 2026. Not architecture, not
guidance and not a decision. One research session in Cloud Kitty did the
work, as a governed Op (`01MAKJNFYW2AAZ5DFTK6ZFRYXP`) on the released Spec
Kitty 4.0.0rc9, with four profile-loaded delegates, one of them opposed. The
Operator commissioned it, as relayed by the Root Dispatcher, and the Navigator
coordinates the architecture. Charter evidence comes from a local build of
the unreleased rc.10 head and is marked as pre-release. No other repository
was changed, and nothing was published or deployed.*

**The question.** How can human users and agent harnesses administer Charter
conveniently? Can Pack Composer be revived as a consumer of Charter's public
API? Which frontend foundations (Atomic Design, reactive state, composable
modules) would let independently useful instruments compose later into an
optional Kitty Studio? Mission Status is to come from Events once it is
integrated. The full text is in the [commission](./commission.md).

**Short answer.** It is feasible, though not as a revival of Pack Composer as
it stands.

- **Charter's contract already covers the journey.** A disposable
  pre-release instance was administered end to end over it: register,
  browse, activate, and read the effective set with provenance. A fresh agent
  given only an endpoint and a token did the same, in nine requests.
- **Pack Composer's server is a second governance system and retires.** Part
  of its Angular presentation layer is worth carrying into a small, fresh
  frontend.
- **Charter refuses every browser request by an Accepted decision.** A web
  frontend therefore needs a stateless same-origin host, or a native shell,
  or a change Charter would have to make.
- **For agents: guidance over the REST contract, and no MCP adapter now.**
  Charter's own gate already says so.
- **Kitty Studio is best reached by a ladder.** One Angular app now. A
  shared package when a second module exists. Web Components and federation
  only on a stated trigger.
- **Mission Status is blocked on Events' contract.** It closes over Core's
  lanes and names no definition.

The details are in [the debrief](./debrief.md).

**Dispositions, 24 December 2026.** The Operator, acting as Architect, and
K4::Navigator endorsed the principal recommendations and resolved all eleven
questions: "Operator and K4::Navigator disposition, 24 Dec 2026, relayed by the Root Dispatcher" ([disposition](../../context/architect-disposition-2026-12-24-front-door-ii.md)). They are summarised in
[the debrief](./debrief.md#dispositions-24-december-2026). The research
pages themselves stay research evidence.

| Page | Holds |
|---|---|
| [The debrief](./debrief.md) | Pack Composer's capabilities and obsolete dependencies; reusable components and boundaries; Charter's actual API coverage; human and agent journeys; the browser constraint; rehabilitation against reconstruction; slices S0 to S7; agent skills, toolguides and MCP; eleven questions; contrary findings and limits |
| [A proposed frontend architecture](./frontend-architecture.md) | Direction and proposal kept apart; component layers on Atomic Design; transport-free service ports; reactive state compared; the composition ladder with triggers; Mission Status against Events |
| [The commission, as relayed](./commission.md) | The Operator's three dispatches, the direction diagram as transcribed, and the Dispatcher's practicalities |
| [Evidence](./evidence/README.md) | The pre-release Charter walk; the proof of concept; an unguided agent trial; the four lenses' reports as returned; the coordinator's verification |

**What this pull request also proposes.**
- A *Candidate* subsection in the
  [logical architecture](../../architecture/logical-architecture.md#administering-charter-through-an-interface),
  on administering Charter through an interface, with a diagram. It records
  the Operator's direction as relayed and does not ratify it.
- The eleven questions, in the
  [worklist](../../plans/open-decisions.md#questions-left-by-operation-front-door-ii).

**Related records.**
- [Operation Front Door](../operation-front-door-2026-12/README.md) and draft
  pull request #97, Open Reach, both found the ecosystem lacks reach, not
  interfaces. The agent trial here is a further instance.
- [Rosetta R5](../operation-rosetta/r5-ecosystem-boundaries.md) §F8 found
  Pack Composer stale. This research confirms that, and goes on to say what
  survives.
