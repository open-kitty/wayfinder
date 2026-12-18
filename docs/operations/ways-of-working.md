---
title: Ways of working
description: How contributors work in Wayfinder - authority, proposing and merging, evidence, decisions, challenge, language, modelling, writing, traceability and attribution.
doc_status: active
updated: 2026-12-18T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-18T06:49:04Z
type: Operations
kind: Reference
tags: [ways-of-working, contributing, governance]
audience:
  - profile: software-engineer
    guidance_text: How to propose changes, cite evidence and work with Wayfinder's authority model when you contribute.
  - profile: kitty-maintainer
    guidance_text: What Wayfinder expects of contributions that touch your component, and who decides what.
  - profile: architect
    guidance_text: The working practices the knowledge base relies on, and where each is decided.
related:
  - operations
  - operations/repository-governance
  - ref: context/architect-interview-2026-12-04-wayfinder-charter
    note: The source of these practices and their rationale.
  - ref: context/architect-direction-2026-12-05-charter-undertaking
    note: The direction for completing this page.
  - ref: context/architect-ratification-2026-12-05-ways-of-working
    note: The Architect's ratification of this page.
  - adr/0001-architectural-authority-and-knowledge-lifecycle
---

# Ways of working

> [!NOTE]
> **Ratified by the Architect on 5 December 2026**, at revision `9408114`
> ([decision](../context/architect-ratification-2026-12-05-ways-of-working.md)),
> by the act of
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).
> The practices come from the Architect's answers in the
> [charter interview](../context/architect-interview-2026-12-04-wayfinder-charter.md).
> Since that revision, only this note and the section
> [Operational choices settled at ratification](#operational-choices-settled-at-ratification)
> have changed, both to record the decision, and two paragraphs of
> [Tools, coordination and traceability](#tools-coordination-and-traceability)
> were amended on the Architect's instruction of 17 December 2026, given in
> the contributing session
> ([recorded on the pull request](https://github.com/open-kitty/wayfinder/pull/73#issuecomment-7822524008)):
> "ammend page. yes, set up wayfinder". The Architect confirmed that
> instruction as theirs in the session landing the pull request on
> 18 December 2026, kept the amended wording, and had the `verified` stamp
> refreshed to that date; the operator's standing is described in the
> [glossary](../context/glossary.md#responsibility-and-authority). The amendment is the one proposed on
> the [standing orientation record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/standing-orientation-2026-12/README.md#reconciling-the-ways-of-working),
> with a sentence on where Op records are kept. The ratification concerns these
> practices. It is not the adoption or activation of any technical Charter
> configuration.

This page is how contributors work in Wayfinder: people and agents, with or
without any particular tooling. It is the repository-local home of
Wayfinder's ways of working. It is useful in its own right, not as a
stopgap. When Charter can carry these practices faithfully, and the Architect
explicitly approves the transition, this page will point to the applicable
Charter instead of keeping a second copy (see [Charter](#charter)).

`CONTRIBUTING.md` keeps the mechanics: opening an issue, branching,
frontmatter, validation. This page covers the practices: how to exercise
judgement, and who decides what.

## Authority and participation

Two kinds of authority are kept apart:

- **Architectural authority.** The **Architect** ratifies architectural
  knowledge, by the recorded act of ADR-0001. Nothing else confers it: no
  merge, review, label, CI result, agent statement, record or signature.
- **Repository maintenance authority.** Who may instruct a merge is recorded
  on [repository governance](./repository-governance.md#authority-to-instruct-merges),
  which is the one place for those names and their limits. Legitimate
  authority is recorded there. It is not inferred from technical
  permissions.

Keep apart:
- participants, the roles they fill and how roles are allocated;
- delegated responsibilities;
- decision authority;
- technical permissions;
- accountability.

Fulfilling a role is not the same as holding decision rights. Decision
rights are allocated explicitly. Human and agent participants alike may fulfil
roles, but fulfilling a role does not by itself confer every decision right in
the wider undertaking.

**In Wayfinder, ratification and the authorisation of merges are reserved to
the designated human authorities.** Agents may research, write, review,
analyse and do other entrusted work, within the scope of their assignment and
the applicable governance. This is Wayfinder's local allocation. It is not an
ecosystem-wide rule against agents filling roles or exercising explicitly
delegated decision authority.

**Participation arrangements do not, by themselves, determine who holds
authority.** Delegation may allocate decision rights. Assisted exercise of
authority need not transfer them. Keep four things apart:

- how closely the authority holder is involved;
- what decision authority has been explicitly delegated;
- how autonomously a participant operates;
- whether a participant is representing someone else's decision.

For example:

| Mode | What happens | Wayfinder example |
|---|---|---|
| Direct exercise of authority | The authority holder decides and says so personally. | The Architect ratifies an ADR. |
| Assisted exercise of authority | An agent helps the authority holder reason, formulate and communicate, under active oversight. The human keeps the decision. | The Architect's design discussions with an assisting agent. |
| Delegated preparation | A participant independently prepares recommendations or deliverables for the authority holder to judge later. | A commissioned review or research report. |
| Delegated decision-making | A participant exercises explicitly entrusted decision rights within set boundaries. | A commissioned agent choosing suitable research methods. |

Neither close supervision nor operational independence settles how much
authority someone legitimately holds; only an explicit allocation does. An agent may communicate a human's
explicitly established decision on their behalf. When it does, it keeps that
decision clearly apart from its own recommendations, interpretations and any
decisions it was independently authorised to make. None of this is a
classification to fill in, or a workflow.

**Reader personas are not roles.** The [audiences](../context/audience/README.md)
describe readers. Contributor and agent profiles describe participants and
their capabilities. Roles describe what a participant does in an undertaking.
Decision rights are what an explicit allocation entrusts to someone.

## Proposing changes and merging

- **Changes reach `main` through pull requests.** The branch ruleset enforces
  this.
- **Merges happen on explicit instruction.** An agent merges only when someone
  authorised on [repository governance](./repository-governance.md#authority-to-instruct-merges)
  explicitly instructs it, and it records where the instruction was given.
- **Permission to merge is not approval.** Content that carries an approval
  marker may be merged by an authorised maintainer, but only once the
  Architect has given and recorded the approval.
- **Understand destructive Git operations before running them.** Before
  rewriting history, force-pushing or deleting, be clear on the intent, scope
  and consequences, and preserve other contributors' work.
- **Force-pushing.** Force-push with lease is fine on your own working
  branch. Shared branches need explicit coordination and authorisation.
- **Approval markers.** Never mark a page `active` or an ADR `Accepted`, and
  never add an approval stamp, unless the Architect explicitly instructs it.
  Record where the instruction was given (`AGENTS.md`).

## Evidence and intent

Intent precedes implementation. Evidence about how something is built today
informs the design, but it never becomes intended architecture by being
recorded.

- **Everywhere:** cite evidence from other repositories by repository, path
  and commit, and mark it as evidence (`CONTRIBUTING.md`).
- **In proportion to the claims made:** apply evidence discipline according to
  the nature and significance of a claim, not only the kind of page it appears
  on. Where a page makes evidential claims about how something is, was or
  behaves, especially claims that a decision or design will rest on:
  - give every such claim a source, and label an unsourced one as a hypothesis;
  - keep what a source says apart from what you conclude from it;
  - extract the facts before you interpret them.

  Label observations, interpretations and hypotheses where the difference
  matters. Research and evidence pages make such claims throughout, and so do
  architecture pages that report observed implementation. Pages without
  evidential claims don't need this apparatus.
- **Source records** in `docs/context/` keep the giver's words unchanged. They
  are not themselves authority.

## Decisions and their reasons

Use Wayfinder's existing conventions:
- the ADR template;
- ADR-0001's rule that accepted ADRs are superseded, never edited, with
  editorial corrections logged;
- ADR-0003 §6 on partial supersession, under which a partly superseded ADR
  stays *Accepted*;
- source records for the Architect's rulings and directions.

**Exercise judgement within the authority you were given.** Make material
judgement calls, assumptions, deviations and trade-offs visible in the
artefact or the pull request, where that helps others understand, evaluate or
maintain the result. Routine decisions need no exhaustive record, and no
artefact should exist only to record them.

**Recording a decision does not confer authority to make it.**

## Challenge and independent scrutiny

Challenge assumptions, look for counterexamples, seek contradictory evidence
and use your own judgement. Pick your methods by uncertainty, consequences,
complexity and the cost of being wrong. Useful methods include:

- **dialectic research:** independent investigations for and against a claim;
- **a premortem:** assume the decision failed, and ask why;
- **intent-and-risk-first review:** understand what a change is for before
  suggesting edits;
- **an adversarial squad:** several independent reviewers, each with a
  different lens.

These are available practices, not required steps, and not a complete list.

**Independent scrutiny is expected in proportion to the stakes.** It is
particularly desirable for consequential architectural proposals,
interpretations and research conclusions. Routine editorial work does not
need it.

Keep two things apart:
- *challenging* a proposed decision;
- *verifying* that an established decision has been recorded faithfully.

**Review findings contribute to judgement; they do not ratify anything.**
Reviewers may raise concerns, challenge reasoning and suggest alternatives.
They gain no architectural decision authority from being asked to review. The
aim is rigour and constructive collaboration, not procedural completion.

## Terms and shared language

- **State your reading of consequential or ambiguous terms** visibly, in the
  artefact or the pull request, and carry on.
- **Ask before acting** only when a misreading would be costly, or the term is
  owned by another component.
- **Reference component-owned terms; don't redefine them.** For example,
  Charter's Pack and Activation.
- **Write glossary entries in the glossary style:** clear, functional and
  written for a first-time reader.
- **Raise terminology drift you find while working**, rather than fixing it
  silently.

## Domain modelling

Strategic Domain-Driven Design is Wayfinder's shared modelling vocabulary and
a source of useful techniques. It is not a prescribed method.

- **Keep ADR-0003's three views distinct:** domain decomposition, bounded
  contexts and logical architecture.
- **Keep two activities apart:** classifying subdomains, and identifying and
  designing bounded contexts.
- **Classifications are proposals.** Strategic domain classification and
  context-mapping patterns are available techniques. You may propose a
  classification where it helps understanding. Don't force the model into
  predefined categories, and don't present an unratified classification as
  established architecture.
- **Tactical DDD patterns are out of scope here.** Whether they suit a
  component is a separate design question.
- **Start from the problem.** Use the vocabulary to improve understanding, not
  to limit what can be discovered. Other modelling approaches are welcome
  where they add a useful perspective.

## Writing for readers

- **Name the intended reader before you write.** Write clearly at that
  reader's level.
- **Plain language is not oversimplification.** It doesn't mean giving up
  precision, removing necessary technical terms, or assuming every reader is a
  beginner. Keep established domain terms, and use the
  [glossary](../context/glossary.md) to support understanding.
- **Declare audiences in metadata.** A page names its intended readers in its
  `audience` metadata, using the persona ids in
  [audiences](../context/audience/README.md), each with a line of guidance.
  Add it when you create a page or substantially revise one; existing pages
  need no retrospective migration. Keep the persona collection small, and true
  to Wayfinder's actual readership.
- **Metadata is not proof.** It helps knowledge be found and used. Its
  presence doesn't show that a page serves its audience.

## One authoritative home

Each item has one authoritative home. Link to it; don't copy it. Use
Wayfinder's own templates where they apply (ADR, context canvas); no
particular tool or command is required.

When you find two competing sources of authority, resolve them, or raise them.
Duplicated authority is a different thing from legitimate representation.
None of these is inherently a duplicate:
- quotations and summaries;
- source records and indexes;
- generated projections;
- explanations written for a different audience.

**Consolidating must not destroy information,** erase decision history or
silently settle a substantive disagreement. Where consolidating needs a
decision beyond your delegated authority, raise it.

## Tools, coordination and traceability

**Wayfinder prescribes no execution harness or coordination mechanism.** Use
Spec Kitty, another tool, or ordinary manual collaboration, as suits the work
and the governance that applies to you. Wayfinder must stay usable by people
who use no agentic tooling at all. An environment may settle the choice for
you: its operator may rule that sessions there work through particular
instruments, as the operator of the `SpecKitty` cloud environment did in
December 2026
([record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/standing-orientation-2026-12/README.md)).
Where such a ruling applies, choose the unit of work before you start (a
Mission, a governed Op, or work outside that governance, said as such) and
follow the ruling. Where none applies, use an Op or a Mission when it serves
a real coordination, governance or execution need, not merely because an
agent is doing the work.

The repository is set up for Spec Kitty, so those who use it can open Ops and
Missions here. Op records are kept in `kitty-ops/` at the repository root,
outside the knowledge base; they are operational traces, not knowledge.

Keep three kinds of trace apart:

| Trace | Question | Where it lives |
|---|---|---|
| Knowledge provenance | Where did this come from, and why is it credible? | In Wayfinder: citations, source records, research evidence with its limits |
| Decision traceability | What was decided, by whom, and why? | In Wayfinder: ADRs, approval records, pull requests |
| Operational traceability | How was the work done and coordinated? | With your chosen mechanism, not in Wayfinder's knowledge base |

Trace contributions, research evidence, substantive decisions and their
rationale in proportion to their weight; pull requests, commits, source
records and ADRs serve. Operational records may be brought into Wayfinder
deliberately when they serve an architectural or research purpose, with their
provenance and limits stated. The
[proposed charter configuration](https://github.com/open-kitty/wayfinder/blob/main/docs/research/wayfinder-charter-proposal-trial-configuration/README.md)
is a worked example.

## Attributing agent contributions

Attribute agent-authored and materially agent-assisted contributions
transparently, in proportion to the contribution.

- **Identify the contributing agent** in an appropriate commit trailer.
- **Reference what commissioned the work:** the request, session, issue or
  undertaking, where it is available and appropriate to disclose. Respect
  confidentiality when you refer to source material.
- **Never present the commissioning human as the author or the approver** of
  work they did not author or approve. Do acknowledge genuine human
  authorship, co-authorship and explicitly established approval accurately,
  where they apply.
- **Signing is optional.** Agents may sign when suitable credentials are
  available and their use is authorised.

Keep apart:
- **authorship:** who wrote it;
- **attribution:** who it is credited to;
- **authentication:** which key signed it;
- **authorisation:** who allowed it.

Neither attribution nor a signature is architectural ratification.

## Charter

Wayfinder's ways of working are settled here, independently of how they are
technically represented. **Once ratified, this page is authoritative and
useful in its own right.** It is also the reference case for composing a
Charter and assessing it.

Keep four things apart:

- **Composing a Charter:** assembling guidance that represents these
  practices.
- **Approving its governance:** the Architect's explicit decision that a
  composed Charter faithfully represents them.
- **Operational activation:** putting a Charter in force for tooling that
  reads it.
- **Consuming applicable guidance:** participants reading the guidance that
  applies to their work.

Investigating whether the existing Charter model can faithfully represent
these practices does not wait for client provisioning or execution-harness
integration. Gaps found should inform Charter's development, not make
Wayfinder compromise these practices. Nothing here requires activating or
integrating any tooling.

Once a transition to a Charter is explicitly approved, this page becomes a
reference to the applicable Charter, so that there are not two independently
maintained sources of governance. Charter should be consumable without Core
or its CLI, and a participant should be able to understand the applicable
governance without adopting a particular execution harness. A hosted service
is one possible deployment arrangement, not a prerequisite.

## Settled with the review of 5 December 2026

- **Maintainer allocations** stay on
  [repository governance](./repository-governance.md#authority-to-instruct-merges).
  The Architect determines who is authorised. Nothing is inferred from
  technical permissions.
- **`AGENTS.md`** is updated, to point here, in the change that ratifies this
  page.
- **`CONTRIBUTING.md`** references this page and keeps the repository's
  contribution mechanics. Substantive practices it duplicates are
  consolidated here.
- **Audience metadata** is introduced progressively, when pages are created or
  substantially revised.
- **The personas** are reviewed separately. Approving them is not a
  prerequisite for ratifying this page.
- **Evidence discipline** follows the nature and significance of the claims,
  as set out in [Evidence and intent](#evidence-and-intent).

## Operational choices settled at ratification

The Architect settled the four remaining choices with the ratification
([decision](../context/architect-ratification-2026-12-05-ways-of-working.md)):

1. **Authorised maintainers.** The allocation stays explicit on
   [repository governance](./repository-governance.md#authority-to-instruct-merges),
   with no appointments by assumption. The Architect will allocate these
   responsibilities when appropriate.
2. **The significance of evidential claims** is left to proportionate
   judgement and review. Examples may be added later, if actual difficulties
   warrant them.
3. **`CONTRIBUTING.md`** references this page and keeps the mechanics, with
   steps 5 to 7 as short checks that link here. Further consolidation is
   driven by demonstrated duplication or confusion.
4. **`AGENTS.md`** points here, and keeps its approval and evidence guardrails
   as summaries of applicable governance, not independent sources of
   authority.

## Sources

Every practice on this page comes from the
[charter interview](../context/architect-interview-2026-12-04-wayfinder-charter.md)
or from existing governance. The interview keeps the decisions and their
rationale.

| Section | Source |
|---|---|
| Authority and participation | ADR-0001; answers 12 and 15; the clarification on participants and authority; the review of 5 December 2026 |
| Proposing changes and merging | Answer 12; the branch ruleset; `AGENTS.md` |
| Evidence and intent | Answer 5, as refined in the review of 5 December 2026; `CONTRIBUTING.md`; the research rules |
| Decisions and their reasons | Answer 6; ADR-0001; ADR-0003 §6 |
| Challenge and independent scrutiny | Answer 7 |
| Terms and shared language | Answer 8; the direction of 2026-12-01, section 6 |
| Domain modelling | Answer 9; ADR-0003 |
| Writing for readers | Answer 10 |
| One authoritative home | Answer 11; `CONTRIBUTING.md` step 5 |
| Tools, coordination and traceability | Answer 13 |
| Attributing agent contributions | Answer 14, as refined in the review of 5 December 2026 |
| Charter | Answers 2, 3 and 4; the direction on the Charter undertaking; the review of 5 December 2026 |
| Ratification and settled choices | The Architect's decision of 5 December 2026 |
