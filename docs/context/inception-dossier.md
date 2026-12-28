---
title: Architectural inception dossier
description: Markdown transcription of the Wayfinder architectural inception dossier of 2026-11-29, the founding design baseline selected by the owner.
doc_status: draft
updated: 2026-12-28T00:00:00Z
type: Context
kind: Reference
tags: [founding-baseline, source-record]
related:
  - ref: context/vision
    note: The vision and scope, elaborated from sections 02 and 09.
  - ref: architecture/logical-architecture
    note: Sections 03 and 06 elaborated as the logical architecture.
  - ref: adr/0002-founding-logical-architecture
    note: The proposal to ratify this baseline.
---

# Architectural inception dossier

> [!NOTE]
> **Source record.** A Markdown transcription of the PDF *Spec Kitty / Wayfinder —
> Architectural inception dossier* of 29 November 2026, supplied by the operator
> with the inception brief. The text follows the PDF section by section; only
> layout is changed. The PDF itself is not committed. This page is kept as the
> founding source and is not edited to track later decisions; the pages that
> elaborate it are listed in its `related` metadata.
> On the Architect's instruction of 7 December 2026 ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)),
> advisers' designations are replaced by neutral phrases in square brackets.

> [!NOTE]
> **Repointed on 16 December 2026** (this note added on 28 December 2026).
> When the repositories moved to the `open-kitty` organisation, references to
> the `spec-kitty` organisation inside the quoted text were changed to
> `open-kitty`, in commit `73e3063`
> ([changelog](../changelog/2026-12-16-open-kitty-org-move.md)). Where the text
> now reads `open-kitty` in a repository reference or address, it read
> `spec-kitty` before. That commit changed nothing else in the quoted text.

Dated 29 November 2026. Founding design baseline and productivity-stack hand-off.

*A compass for architectural evolution. Coordinate through contracts. Collaborate
through events. Specialise through configuration.*

**Purpose and status.** Consolidated from the architectural discussions and
repository inception brief. The owner has approved Wayfinder as the design-time
architectural authority and selected this collaboratively developed description
as its founding baseline. Detailed designs, candidate guarantees and governance
procedures remain subject to explicit approval. This is not a claim that the
existing implementation conforms.

## 02 Vision and design principles

Spec Kitty is a domain-agnostic system for effective work coordination and
execution, enabling humans and artificial intelligence to collaborate towards
shared objectives under explicit governance. Software development is one
application, not the defining domain. Writing, research, cooking, board games and
organisational work should be expressible without changing fundamental
coordination mechanics.

### Founding principles

- Intent precedes implementation. Derive decisions from purpose, quality
  attributes and deliberate trade-offs, not historical implementation choices.
- Preserve guarantees, not mechanisms. Replace, consolidate or retire mechanisms
  when appropriate assurance survives.
- Independent evolution. Components remain independently buildable, operable and
  evolvable within their responsibilities and contracts.
- Human in Charge. Humans retain authority over objectives, delegation,
  governance and architectural decisions; human participation in every operation
  is not mandatory.
- Operator experience matters. Expose the complexity of the problem, not the
  complexity of its implementation. Remove friction from expressing intent;
  preserve friction where judgement matters.
- Architectural affordances for serendipity: protect freedom to explore, disagree
  and experiment without mandating or measuring spontaneous creativity.

**Scope.** Wayfinder is the ecosystem architectural knowledge repository, not a
runtime coordination service, operational ledger, central implementation
repository, duplicate issue tracker or catalogue of historical constraints. It
allocates expectations across bounded contexts without taking ownership of
component-local contracts.

## 03 Logical architecture

| Responsibility | Purpose |
|---|---|
| Mission Engine | Generic work coordination, configured lifecycle interpretation, progression and fulfilment. |
| Charter | Applicable governance, doctrine, mission types, lifecycle definitions, guards and executable assets. |
| Events | Authoritative event history, communication contracts, projections and state readouts. |
| Workspace Infrastructure | Configurable persistence, isolation, versioning and integration mechanics. |
| Harness Adaptation | Translate applicable guidance into supported harness-native instructions and capabilities. |
| Execution Providers | Perform authorised delegated work and report outcomes. |
| Presentation | Expose context, intent, progress and decisions without competing domain state. |

**Logical relationships.** Presentation submits intent to the Mission Engine and
consumes readouts. Charter supplies applicable definitions; the engine interprets
them. Events records authoritative progression and mediates requests and
outcomes. Execution providers perform work; harness adaptation materialises
applicable instructions. Workspace infrastructure provides persistence and
integration capabilities. Wayfinder supplies design-time expectations to each
responsibility, not runtime calls.

These are logical boundaries, not prescribed packages, repositories, processes or
deployment units. Distribution unity does not require implementation unity.

## 04 Generic coordination and recursive composition

The Mission Engine interprets configuration-defined finite state machines. Mission
and work-package lifecycles are configurable; the existing nine-state
work-package lifecycle is a reference configuration, not a universal vocabulary.
State names, phases and transition actions are supplied by the applicable Charter
definition.

**Stable semantics versus configurable policy.** The engine needs stable
interpretation and fulfilment semantics, not hard-coded software phases.
Candidate semantic floor: initial state, terminality, fulfilled versus
unfulfilled outcome, and pending transition execution distinct from lifecycle
state. Exact dependency satisfaction, cancellation and child fulfilment semantics
remain open.

**Recursive intent.** A mission decomposes intent into work packages and tasks. A
work package may delegate its fulfilment to another mission. A campaign, epic,
product increment or chapter can be represented by recursive composition; the
engine need not introduce a special entity for each organisational level.
Hierarchy restrictions may be policy; terminology and visible depth are
presentation concerns. The mechanics remain universal.

Example: a product increment to build a rocket sofa can encompass many missions; a
personal campaign to write chapter five can use the same coordination primitives.
External tracker mappings do not define the domain model.

**Identity and evidence.** Keep mission, work package, execution attempt and
session distinct. Preserve principal and agent attribution. Determine how running
missions bind to definition revisions, how cycles are prevented, and how child
outcomes become parent evidence during architectural review.

## 05 Event-mediated execution

Charter assets may express prompts, commands or other supported executable
definitions. Separate the expressiveness of an asset contract from
execution-provider capability, permissions and deployment policy. Prompt templates
should remain thin: placeholder substitution and section aggregation, not a second
coordination engine.

### Transition interaction

- An actor requests progression under an applicable lifecycle definition.
- The engine identifies required guards, actions and evidence.
- An execution request is mediated through Events; an authorised provider
  performs the work.
- A correlated outcome is reported with origin and attribution.
- The engine evaluates the evidence and authorises or refuses progression. The
  authoritative progression is recorded in Events.

A writing mission may require spellchecking, formatting and delivery validation
before review. A failed check refuses progression rather than bothering the
reviewer. This is configuration, not a writing-specific engine branch.

**Architectural constraints.** Event mediation does not prescribe a new broker,
queue, daemon or scheduler. Participants may operate remotely, asynchronously or
on demand. Pending work must not require a blocked thread. Executor success is
evidence, not independent authority to advance state. Distinguish failed
verification from infrastructure failure; side effects do not imply automatic
rollback.

Open contract questions: correlation, duplicate delivery, concurrency, durable
requests, recovery, cancellation, evidence validity, authorisation and definition
versioning. Do not freeze closed software-specific state or topology enums
prematurely.

## 06 Persistence, harnesses and operator experience

**Workspace infrastructure.** Git is the tactical reference provider because it
supplies versioning and multi-user collaboration without constructing a
distributed state-management system. Keeping decisions and development
documentation near code is intentional. Storage arrangements should be
configurable; committed and pushed artefacts remain a desired property. Colocated
files, separate refs and separate repositories are candidates, not approved
universal layouts.

Separate artefact semantics, persistence and workspace mechanics. Mission planning
artefacts are not operational state. Authoritative mission progression derives
from Events; Markdown and projections must not become competing state
authorities. Integration and landing must preserve work and mission integrity.

**Harness adaptation.** Charter determines what guidance applies. Adaptation
determines how to express it in a harness-native form; the harness executes.
Treat this as a behavioural compiler: capability negotiation, translation,
materialisation and validation. Unsupported semantics must be explicit, not
silently weakened.

**Presentation.** Events readouts enable external presentation without requiring a
new domain model. Visible hierarchy must not limit underlying capability.
Different interaction surfaces should share operations and authority rather than
implement competing control logic. Preserve interaction continuity across
surfaces, stable references, progressive disclosure and interaction economy.

Usability, adoptability and enjoyability are distinct from raw execution
capability. Joyful Observability is an exploratory quality: witnessing capable
collaborators work together may itself be valuable. Voluntary human mediation can
be enjoyable without becoming an operational dependency.

## 07 Quality attributes and assurance philosophy

Initial candidate priorities: modularity, orthogonality, independent
evolvability, interoperability and integrity. Also consider recoverability,
observability, composability, adaptability, testability, usability, adoptability
and enjoyability. Priorities and measurable scenarios require review; this list is
not ratified.

### Three complementary assurance layers

- Product Promises: documented usage scenarios and behavioural expectations,
  expressed in Gherkin where appropriate.
- Wayfinder: ecosystem architectural invariants and acceptance criteria, allocated
  to responsible bounded contexts.
- Component assurance: contracts, implementation tests and other verification
  mechanisms appropriate to local design.

Trace vision and quality attributes to decisions, invariants, acceptance
scenarios, component allocations and revision-specific evidence. Verification may
include behavioural scenarios, structural fitness checks, isolated installation,
recovery experiments and fault injection. Portable intent does not require
implementation-blind verification.

**Reconstruct assurance.** Change agent testing doctrine early. Establish
higher-level guarantees before substantial test restructuring. Classify tests by
the guarantee they protect: product promise, architectural invariant, contract,
valuable implementation property, replaceable mechanism, historical workaround,
redundant or obsolete assertion.

Retain, rewrite, consolidate, relocate, sanitise or remove as appropriate. A test
may be retired while its mechanism remains if assurance implications are
understood. Do not equate green historical tests with architectural fitness, or
test deletion with success. The 41 inferred historical guarantees are evidence,
not ratified requirements.

## 08 Candidate acceptance scenarios

The following are proposed review inputs, not approved requirements or claims of
existing conformance.

- A non-software mission type can be introduced through configuration without
  engine changes.
- A lifecycle can change without changing generic interpreter semantics.
- A work package can delegate fulfilment recursively to a child mission.
- Pending progression can be recovered from authoritative events following
  interruption.
- A new presentation surface can consume state without introducing competing
  authoritative state.
- Workspace storage arrangements can change without changing coordination
  semantics.
- An ordinary mission on the reference Git provider can complete without requiring
  direct Git manipulation by the operator.
- Unsupported or unauthorised execution semantics are refused explicitly rather
  than silently degraded.
- Components remain independently buildable and operable without Wayfinder being
  available.
- A qualified release preserves work and mission integrity across supported
  coordination and integration workflows.

**Refinement.** For each accepted scenario, identify stimulus, context, expected
response, measurable criterion, responsible boundaries and verification evidence.
Avoid prescribing mechanisms unless the architectural guarantee genuinely requires
one. Distinguish fulfilment from mere terminality and explicit human authority
from mandatory manual approval at every transition.

## 09 Architectural authority and evolution

Wayfinder is the authoritative ecosystem-level architectural vision, using Doc
Kitty conventions. Translate and distribute architectural expectations to
component repositories without direct code coupling. Components retain authority
over their owned contracts and internal design.

### Knowledge perspectives

- Approved current architecture: authorised description of the present baseline,
  supported by evidence.
- Intended architecture: desired future structure and approved evolution,
  distinct from observed reality.
- Observed implementation: evidence of actual construction and behaviour.
- Proposals: candidate changes awaiting evaluation and explicit approval.

Explicit human architectural approval confers authority; distribution does not. A
merged PR, closed issue or mutable label is not sufficient by itself. Preserve
source identifiers and revision provenance in distributed guidance. Optional
design-time consistency verification may detect drift without creating a
mandatory build or runtime dependency.

**Lifecycle proposal.** Proposed knowledge may be approved, distributed and
eventually superseded. Distribution is not a decision status. Accepted ADRs are
immutable under Doc Kitty conventions; supersede rather than rewrite. Current
architecture pages are maintained; obsolete guidance is retired or explicitly
superseded. Define the approval act and accountable role during inception.

One authoritative home per knowledge item; reference rather than duplicate. Avoid
historical authority accumulation: old decisions, tests and compatibility
mechanisms must not silently retain authority after replacement.

## 10 Two independent development tracks

**Legacy release qualification.** Conclude pending work, tag a compatible release
candidate, qualify it as an independent catfooding instrument, and publish a
non-RC release on GitHub and PyPI if sufficiently stable using the existing manual
branch-selection mechanism. Exact version numbering is secondary to compatibility
and release mechanics. Consumers have reportedly gone over a month without an
update.

Keep open-packs pinned before Charter contract alignment. Do not prematurely
activate incompatible pack/event contracts or integrate Charter and Events
services into the legacy release. Distinguish Events package dependency from
service integration. The existing lander owns pending PRs.

**Successor development.** Establish Wayfinder; define higher-level invariants and
acceptance; revise assurance doctrine and reconstruct test surfaces; remediate
Core/CLI friction; finalise and integrate Charter; deliver successor pre-release;
integrate Events; reassess Core. This is provisional sequencing, not a fixed
schedule. The pinned tool is distinct from successor source ancestry.

**Release decisions still open.** [An adviser] recommends rc9 to 4.0.0 if qualified, repair
or contain reported data-loss defects, repair or explicitly withdraw incomplete
mission types, preserve consolidation and waive only understood assurance failures
with compensating evidence. These are recommendations, not owner rulings. Green
nightly alone is insufficient. No release qualification performed.

Investigation closed: reported 414 findings, 141/162 sampled exactly reproduced, 74
competing mechanisms, 77 obstructions, 1,307 issues triaged and 41 unratified
inferred guarantees. Historical reports remain reference evidence; no further
dialectics required for inception. Use qualitative evidence and owner judgement in
absence of usage figures.

## 11 Founding documentation and publication

Repository: `https://github.com/open-kitty/wayfinder`. Public description: A compass
for architectural evolution. The authoritative architectural knowledge repository
of the Spec Kitty ecosystem, defining its vision, quality attributes, invariants,
and design direction to support coherent, independent evolution.

**Doc Kitty conventions.** Follow
`https://github.com/open-kitty/doc-kitty/blob/main/docs/context/convention.md`.
Use `docs/README.md` as root index, `context/` for purpose and terminology,
`architecture/` for evidenced present design, `plans/` for future direction,
`adr/` for decisions. Use section README indices, lowercase kebab-case filenames,
one concern per file and cross-references. Do not create empty sections merely to
complete a taxonomy.

Required metadata as applicable: title, description, doc_status, updated, type and
kind. Root index carries `okf_version: "0.2"` and `kind: Hub` instead of type. Use
draft for unapproved material. Distinguish document lifecycle from decision
status. Follow actual tooling conventions and preserve existing README, banner and
licence if present.

**Branch protection recommendation.** wayfinder-main-guard: active on main; require
PR, resolve conversations, block force pushes and deletions. One approval if
feasible; administrator PR-only bypass for sole maintainer, or temporarily zero
mandatory approvals while retaining manual PR merge. Require actual CI checks only
after they exist. No mandatory merge queue or signed commits initially.

Social preview: separate 1280 x 640 PNG under 1 MB; original README banner at
`assets/wayfinder-banner.png`. Repository creation was reported complete; ruleset
is proposed, not applied.

## 12 Issue templates and labels

| Form | Fields |
|---|---|
| Architectural proposal | Context, direction, affected boundaries, benefits, trade-offs, references. |
| Architectural decision | Decision, constraints, alternatives, quality attributes, trade-offs, optional recommendation, deferral consequences. |
| Quality attribute and guarantee | Desired quality, stakeholder, scope, scenario, acceptance, verification, responsible contexts. |
| Architectural deviation | Approved reference/revision, observed behaviour, evidence, consequences, components, optional disposition. |
| Architectural question | Question, context, why it matters, references, expected outcome. |
| Knowledge maintenance | Affected item, problem, correction, related or superseding knowledge. |

**Orthogonal labels.** type: proposal, decision, guarantee, deviation, question,
maintenance (purple #7057FF). area: mission-engine, charter, events, workspace,
harness, execution, presentation, ecosystem, wayfinder (blue #1D76DB). needs:
clarification, evidence, dialectic (yellow #FBCA04), decision, reconciliation
(orange #D93F0B). impact: local, cross-boundary, systemic (green #C2E0C6,
cream #FEF2C0, pink #F9D0C4). Standalone blocked (#B60205), deferred (#CFD3D7).

Automatically assign type labels; retain blank issues. No approved label,
per-quality labels or mandatory dialectic. Deviation is not automatically a
defect. Issues are conversations; ADRs are decisions; architecture documents are
knowledge.

## 13 Productivity stack assignment

Establish the initial navigable knowledge base on a feature branch and open a
focused PR against main. Do not self-approve or merge architectural proposals. No
component implementation, contract changes, release tooling changes or service
integrations are authorised by this assignment.

### Deliverables

- Doc Kitty-compatible curated documentation tree, logical architecture and
  Mermaid diagrams.
- Proposed quality attribute and invariant register with candidate acceptance
  scenarios.
- Explicit unapproved authority and knowledge lifecycle proposal.
- Concise list of genuine architectural decisions needed next.
- Issue forms under `.github/ISSUE_TEMPLATE/`, contribution guidance, proposed
  label manifest and simple idempotent application method. Inspect existing
  labels; do not delete active labels without approval.
- Validate links, metadata, Markdown and diagrams using available Doc Kitty
  tooling. Report actual checks and limitations.

**Open design decisions.** Approval act and role; semantic floor and recursive
fulfilment; definition revision binding; transition request/outcome contract and
recovery; ledger and artefact storage; component allocation and verification
bindings; packaging and deployment after logical design. These are review topics,
not mandatory inception gates.

**Source and scope.** Based on [the Architect]/[an adviser] architectural discussions,
founding README, inception hand-off, contribution addendum and reported closing
debrief. The investigation source and twelve dialectic papers were reportedly
pushed at 49664f99f8; consult the durable research records for evidence. This
dossier is a consolidated transcription, not a verbatim conversation log or
independent repository audit. No new implementation decisions are ratified by its
creation.

Success means a coherent architectural starting point that can be reviewed and
evolved, not an exhaustive reconstruction of the existing ecosystem.
