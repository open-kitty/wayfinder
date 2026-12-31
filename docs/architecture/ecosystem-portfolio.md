---
title: Ecosystem portfolio and stewardship
description: What Open Kitty maintains, incubates, archives or restricts; five stewardship decisions; deferred capital; the design identity and distribution transparency.
doc_status: active
updated: 2026-12-31T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-31T10:17:46Z
type: Architecture
kind: Explanation
tags: [portfolio, stewardship, ecosystem, design-identity, licensing, intended-architecture]
related:
  - context/operator-evaluation-2026-12-25-ecosystem-curation
  - context/architect-disposition-2026-12-26-ghost-town
  - architecture/logical-architecture
  - context/architect-disposition-2026-12-24-front-door-ii
  - context/architect-rulings-2026-12-20-outstanding-decisions
  - plans/open-decisions
sidebar:
  order: 9
---

# Ecosystem portfolio and stewardship

*View: the ecosystem portfolio, above the logical architecture.*

This page says what Open Kitty means to keep as a maintained capability and
what it keeps only as history or for preservation. The
[logical architecture](./logical-architecture.md#who-owns-what-in-the-ecosystem)
says what each component is for. This page decides nothing about that, and
it adds no release prerequisite.

**Where it comes from.** The page carries the
[evaluation of 25 December 2026](../context/operator-evaluation-2026-12-25-ecosystem-curation.md)
into the architecture. The Operator endorsed the evaluation and confirmed it
first-hand. Each statement below carries one of four markings:

| Marking | Meaning |
|---|---|
| **Endorsed** | Operator-endorsed direction, in the evaluation's words or close to them |
| *Research, as reported* | A finding of the investigation the evaluation draws on. It was not read or verified here |
| **Awaiting authorisation** | An action that needs an owner's approval, consent or verified rights. None is done |
| **Demonstrated** | Shown working. As of 31 December 2026 one item is: this site builds on the published Open Kitty Design package ([below](#what-operation-new-colours-prepared)) |

On the Operator's instruction, rights questions are named here only as
"pending rights clarification". The detail stays in restricted records.

## Five decisions, made independently

**Endorsed.** Five decisions about any repository are made independently
of each other:

1. **Control and rights.** Who administers the repository, and what rights
   or permissions apply to its contents?
2. **Preservation.** What code, history, decisions, documentation and
   research should survive?
3. **Visibility.** What may appropriately be public, and what must stay
   restricted?
4. **Ecosystem membership and support.** Which capabilities Open Kitty
   actively maintains or incubates.
5. **Architectural dependency.** Which consumers genuinely need the
   capability, and through which boundary?

"Repository administration is not a determination of copyright ownership",
and "ecosystem membership does not automatically imply a runtime
dependency". A maintained framework, an architectural reference or a design
system can be useful on its own. This matches the
[logical architecture](./logical-architecture.md#who-owns-what-in-the-ecosystem):
the ecosystem is "independently useful capabilities". Capital-preserving
remediation applies to the portfolio as well as to code: "Preserve useful
knowledge and historical evidence without committing to maintain every
implementation that embodies them."

## The intended portfolio

**Endorsed**, as intended stewardship. It is "not a claim that every
operational component is already released, integrated, qualified or
stable".

| Collection | Capability | Responsibility, as endorsed | Reconciled with |
|---|---|---|---|
| Operational ecosystem | Spec Kitty Core | "Execute authored undertakings and evaluate their applicable requirements." | Core [executes work on supplied definitions](./logical-architecture.md#who-owns-what-in-the-ecosystem) |
| Operational ecosystem | Charter | "Provide applicable governance, definitions, composition and authorisation semantics." | Charter establishes and supplies governance and executable definitions |
| Operational ecosystem | Events | "Durably record and retrieve attributable operational facts; do not judge methodology." | Events records facts, not legality |
| Operational ecosystem | Open Packs | "Author and distribute composable methodology, profiles and other resources." | Open Packs and other authors write reusable material |
| Maintained, independently useful | Doc Kitty | Generic documentation and publishing framework, with a neutral default theme | [The design identity](#an-independent-design-identity), below |
| Maintained knowledge | Wayfinder | Architectural direction, evidence, decisions and open questions | [Wayfinder's scope](../context/vision.md) |
| Maintained community infrastructure | Organisation site and `.github` | Public identity, community information and reusable organisation practices | |
| Active incubation | Pack Composer | Human-facing Charter administration, with no governance backend of its own | [Administering Charter through an interface](./logical-architecture.md#administering-charter-through-an-interface); its Front Door commission stays its delivery vehicle |
| Proposed incubation | Open Kitty Design | Independent visual identity and reusable design resources | [The design identity](#an-independent-design-identity), below |
| Future possibility | Kitty Studio | An optional composition host, when actual consumer needs justify it. "Kitty Studio is not commissioned by this record" | Front Door II ([disposition](../context/architect-disposition-2026-12-24-front-door-ii.md)) |

Two collections lie outside the maintained portfolio (**Endorsed**):

- **Historical.** Archived public material, which "should clearly describe
  its status and preserve contributor credit".
- **Restricted.** Private experiments, material pending rights
  clarification, and former-company material held for authorised
  preservation. They "are not an official product catalogue".

A public catalogue "should state current support and maturity honestly, not
treat future possibilities as shipped capability".

**Retired from the Events ecosystem** (**Decided**,
[Operation Ghost Town, 26 December 2026](../context/architect-disposition-2026-12-26-ghost-town.md), confirmed
first-hand). The hosted SaaS product, Team Kitty and Zeitgeist-specific
infrastructure leave the maintained Events ecosystem before Events 13.0.0.
Events keeps no obligations to discontinued hosted products. It remains a
recorder and a durable provider of attributable operational facts. Its
persistence remains service-owned and configurable, and `project_uuid` is
retained.

*Landed* (the commit on `main` read first-hand; the rest as reported). The
removal landed in
[spec-kitty-events#426](https://github.com/open-kitty/spec-kitty-events/pull/426),
which the implementer reports closes issue 421. Commit `09d98e5c`, reported as
#426's last, is on Events' `main`. The pull request and Events'
`COMPATIBILITY.md` hold the itemised list. The implementer reports that the
Operator accepted the loss of the strict checks ("Accept and document"), and
that `COMPATIBILITY.md` lists what is no longer enforced.
- **Retired, as reported:** the hosted and Zeitgeist-specific modules, event
  types, schemas and fixtures, the tests only the hosted product needed, and
  the hosted documentation. Events' ADR-0001 is amended, with its history
  kept.
- **Retained, as reported:**
  - `project_uuid`;
  - the services' runtime code, unchanged;
  - a few neutral models and helpers that historical Core rows or Core's
    consumer contract still need.
- **Historical rows** of removed types pass through unchanged and are no
  longer validated.
- **Reported in
  [spec-kitty-events#428](https://github.com/open-kitty/spec-kitty-events/pull/428),
  merged on 26 December 2026:**
  legacy decision rows without a `definition` are to be refused. Core is to
  handle them for Missions from before its rebuild
  ([spec-kitty#8581](https://github.com/open-kitty/spec-kitty/issues/8581)).
- **Unverified, as the implementer says:** live journals were not
  inspected, and neither Charter's consumption nor that of
  `spec-kitty-tracker` was checked.
- **Model-run review only:** the Events lander reports two review rounds by
  agents, with no human review.

## The inherited repositories

**Endorsed** dispositions. Every action in the last column is **awaiting
authorisation**, and none is done. The assessment uses findings "at the
inspected revisions, not a fresh audit of current repository settings"
(*research, as reported*).
*Since:* the three proposed for public archival are archived
([below](#what-operation-curator-observed)); the rest was not rechecked.

| Repository | Capital worth keeping | Disposition | Dependency |
|---|---|---|---|
| spec-kitty-analyzer | Forensic failure-mode understanding, reporting and redaction lessons; a previously functioning tool | Preserve. Restrict new distribution, and consider restricted visibility, pending rights clarification. No incorporation or new licensing declaration meanwhile | None |
| spec-kitty-orchestrator | Historical orchestration practice and integration lessons | Public archival, subject to owner approval. Clarify unsupported status and remove references that suggest it is maintained | None |
| spec-kitty-mcp | Earlier client design and contract integration lessons | Public archival, subject to owner approval. Reconsider MCP only if actual usage establishes the need | None |
| pack-doctor | Diagnosis and classification lessons | Public archival, subject to owner approval. Explain Charter's current pack diagnosis without claiming feature parity | None |
| model-atlas | Observed model capability facts, provenance and explainability | Seek agreed preservation or transfer. Defer adoption and development. Do not adopt its selector | Research capital only |
| gapdb | Durable coordination, acknowledgements, leases, conditional updates and recovery lessons | Preserve with the relevant parties' agreement; prefer author-led stewardship. No adoption of the daemon and no commitment to maintain it | Research capital only |
| spec-kitty-design | Component contracts, accessibility, design decisions and development lessons | Keep a restricted preservation copy where authorised. No incorporation pending rights clarification. Establish an independent Open Kitty identity instead | None |

The column headings are this page's; the evaluation's table has none.

**Preservation is not transfer.** "Preservation is not authorisation to
transfer, republish or incorporate material." The investigation reports
local mirrors of three inherited repositories and their issue and pull
request exports (*research, as reported*). Their recoverability is
**unverified** "until a representative restoration and coverage check are
performed".

### What Operation Curator observed

*Evidence*, observed on 25 December 2026 at about 19:15 UTC through
GitHub's REST API and shallow clones, and reported by Operation Curator
(`session_019C2Tk45BzkfmfTMmZropxb`). It was not checked again here. It is
not intended architecture, and rights detail is withheld.

- **Visibility.** In `open-kitty`, spec-kitty-orchestrator, spec-kitty-mcp,
  pack-doctor, spec-kitty-analyzer and pack-composer are public, and none
  is archived. *Since:* spec-kitty-orchestrator, spec-kitty-mcp and
  pack-doctor are archived (read on 29 December 2026); the rest of this item
  is as of 25 December. model-atlas, gapdb
  and spec-kitty-design are public in the
  `spec-kitty` organisation. Who administers that organisation is not
  established.
- **A name, not a successor.** Charter ships its own `pack-doctor` command
  for whole-pack validation and remediation, with no upstream-staleness
  comparison. It is therefore not at parity with the Python Pack Doctor,
  which is why the disposition says "without claiming feature parity".
- **A withdrawn dependency.** spec-kitty-orchestrator and spec-kitty-mcp
  both depend on Core's `orchestrator-api`. That interface is being
  withdrawn (spec-kitty#8569; the proposal is in
  [pull request 150](https://github.com/open-kitty/wayfinder/pull/150), not
  yet decided when observed; the Architect approved the closure on
  26 December 2026,
  [record](../context/operator-decisions-2026-12-25-orchestrator-api-withdrawal.md#the-architects-approval-first-hand)).
- **References that still present the Orchestrator as live:**
  - Core's README ("Start here") and its `SECURITY-POSITION.md`;
  - a passage of Core's implement-review skill;
  - Events' `SECURITY-POSITION.md`, a verbatim copy of Core's.

  Core's guides have called it experimental and unqualified since 21
  December 2026. Removing the four Core references is in hand under Core
  issue 8569. Its Core ADR, "the orchestrator-api interface is withdrawn",
  is Proposed.
- **Mirrors not checked.** The research places local mirrors and exports
  of model-atlas, spec-kitty-design and gapdb, and none of the `open-kitty`
  repositories. Operation Curator has not located them, and their
  recoverability remains unverified until access is given. A restoration
  and coverage procedure is prepared, and was dry-run on a fresh mirror of
  spec-kitty-mcp.
- **Font and brand issues.** open-packs#509, doc-kitty#533,
  spec-kitty#8575, charter#887 and `.github`#7 are all open. No duplicates
  were opened.

**Authorised, not done**, as Operation Curator reports. Curator reports
that the Operator authorised the following on 25 December 2026. This page
has not seen that authorisation first-hand. Draft pull requests are open
for:
- archival notices: spec-kitty-orchestrator#43, spec-kitty-mcp#17 and
  pack-doctor#1;
- the catalogue and organisation page, marking capabilities as incubating
  or unmaintained: `.github`#8 and open-kitty.github.io#10;
- the Events reference to the Orchestrator: spec-kitty-events#415, for
  issue 414.

The Operator is to archive the three repositories once their notices merge,
and to make a precautionary visibility change to one repository of the
restricted collection. Both are settings changes the Operator makes. None of
this is done until it is shown.

## Deferred intellectual capital

**Endorsed** as capital worth keeping. Nothing is commissioned: "Neither
repository requires an integration experiment or a new release at
present." The question is kept on the
[worklist](../plans/open-decisions.md#model-atlas-and-gapdb-deferred-intellectual-capital).

**Model Atlas: descriptive evidence informing contextual judgement.** This
is a *candidate relationship*. It is "not an accepted integration design, a
prerequisite for Charter, or a commissioning of a new selection service".

| What | Who might hold it |
|---|---|
| Observed capabilities and constraints, with source, time and provenance | Model Atlas, or a future evidence capability |
| Behaviour observed in particular experiments | Muster, or other experimental instruments |
| Applicable expectations and authority | Charter |
| Choosing a suitable performer for an actual undertaking | The responsible consumer or coordination arrangement |

The evidence should keep a model apart from its provider, harness,
configuration, operating context and observation conditions. Advertised
capability and observed behaviour need not agree. Freshness, missing
evidence and limits stay visible. Model Atlas's existing selection mechanism
is not adopted by default.

Muster already stands as an architectural reference, and its behavioural
research capabilities are kept apart from its Spec Kitty adapter
(**Decided**,
[rulings of 20 December 2026](../context/architect-rulings-2026-12-20-outstanding-decisions.md#109--external-systems)).
The relationship above uses the first and needs no supported integration.

**GapDB: coordination beyond Git.** Its lessons on acknowledgement,
resource ownership, recovery and conditional changes bear on possible
coordination arrangements beyond Git. They "are not reasons to extend
Charter or Events into a coordination engine". Actual demand and trade-offs
are to be assessed before any implementation. Related, and open:
[where an undertaking's records are kept](../plans/open-decisions.md#where-an-undertakings-records-are-kept).

## An independent design identity

**Endorsed** as direction. Open Kitty Design is a **proposed incubation**,
and nothing of it is **demonstrated**. It is "a deliberately small,
independent open-kitty-design capability":

- original Open Kitty brand guidance, and appropriately cleared marks and
  assets;
- DINish and JetBrains Mono from their upstream distributions, with their
  notices, the chosen versions and asset permissions verified;
- shared design tokens, typography, colour, spacing and accessibility
  guidance;
- a Doc Kitty theme overlay, through Doc Kitty's published extension
  mechanism;
- atomic presentation components, as real consumer work shows a need.

**The composition boundary.** Doc Kitty stays usable on its own. Open
Kitty's documentation sites compose Doc Kitty with Open Kitty Design. Doc
Kitty "does not acquire a mandatory dependency on Open Kitty Design merely
because the latter supplies an official theme". A theme adapter depends on
Doc Kitty's public theme contract, and each documentation site selects the
theme. The direction rules out three things:

- a circular dependency;
- reliance on a sibling checkout;
- brand assets copied into each consumer "without an explicit distribution
  rationale".

```mermaid
flowchart LR
  DK["Doc Kitty<br/>framework, neutral default theme,<br/>public theme contract"]
  OKD["Open Kitty Design<br/>tokens, guidance, assets,<br/>theme adapter"]
  SITE["An Open Kitty<br/>documentation site"]
  PC["Pack Composer<br/>(first interactive consumer)"]
  OKD -->|"depends on the public theme contract"| DK
  SITE -->|"composes"| DK
  SITE -->|"selects the theme"| OKD
  PC -->|"shares tokens and guidance"| OKD
```

The arrows are dependencies. Doc Kitty has none on Open Kitty Design.

**Interactive consumers.** Pack Composer is the first intended interactive
consumer. Front Door's direction stands: Angular, Atomic Design and
feature-local reactive state (**Decided** by the Front Door II disposition,
Q-10). Neutral tokens and presentation guidance are shared first. A reusable
UI library, Storybook, Web Components or frontend federation come only "when
the corresponding consumer demand justifies them". Kitty Studio "remains a
future potential composition host, not a reason to build a frontend
platform now".

**The first delivery** is to show two things:
- one actual documentation site rendering with the Open Kitty theme;
- neutral Doc Kitty still operating without the branding package.

A brand guidance site may itself be the first consumer. No former-company
branding, design-system implementation or asset of uncertain provenance is
copied.

### What Operation New Colours prepared

*Evidence*, reported by Operation New Colours from the Doc Kitty session
(`session_019C2Tk48n3eGkiYYiB5xCeW`) on 25 December 2026. It was not checked
here. *Since, the same evening:* the repository
[open-kitty/open-kitty-design](https://github.com/open-kitty/open-kitty-design)
is public, with `main` at `65dd6a1`, read first-hand. Its CI run 51845390129
is reported green, which was not checked here. As reported, the run covers:
- the licensing check;
- the token, contrast and inventory checks;
- the branded and neutral site builds, with their assertions.

Its licensing is layered per the Operator, as reported. Its Proposed ADR is
`docs/adr/0001-ship-the-identity-as-an-overlay-package.md`.

So the package is **demonstrated in its own CI, as reported**, and nothing
beyond. Three things are not demonstrated:
- publication to GitHub Packages;
- any site deploy;
- any consumer other than its own site.

*Since:* the first and third are shown for one consumer. This site installs
`@open-kitty/design` from GitHub Packages and extends its theme
([entry of 26 December 2026](../changelog/2026-12-26-doc-kitty-0-9-1-open-kitty-theme.md);
[`site/package.json`](https://github.com/open-kitty/wayfinder/blob/main/site/package.json),
at 0.2.0 on 31 December).

The points below were first reported from a local commit (`36f9df4`).

- **A package**, `@open-kitty/design` 0.1.0, at a local commit `36f9df4`,
  not pushed.
  - Neutral `--ok-*` tokens, light and dark, generated from one source.
    68 of 68 contrast pairs pass WCAG 2.2 AA, checked by script.
  - DINish v4.007 and JetBrains Mono v2.304 from their upstream
    distributions, unmodified, with their licence notices.
  - The Open Kitty shield from the `.github` repository, under terms the
    Operator declared in that session, with a trademark note.
- **The composition boundary held.** A Doc Kitty overlay uses only the
  published theme contract, and Doc Kitty does not depend on the package. A
  guidance site was built two ways:
  - branded, with fonts, tokens, shield and favicon present;
  - neutral, with all of them absent.

  The neutral build still passed with the package removed altogether. This
  is the first delivery's two-sided check, shown locally.
- **Pack Composer.** The guide shows Pack Composer mapping its own style
  properties to the `--ok-*` tokens in one file: tokens first, as Front
  Door II directs.

**Gaps in Doc Kitty's theme contract**, as found there. They are Doc Kitty's
to decide, in its own records:
- Doc Kitty 0.9 resolves a theme's favicon from its own package, not from
  the consumer's, so an external brand package has to work around it.
- The theme type is not exported by name.
- Composing an external brand reverses the "derived, not imported" stance of
  Doc Kitty's ADR-0011 for brand themes. That needs a Doc Kitty decision
  (doc-kitty#533, item 4); the package records its own side as a Proposed
  ADR.

The first two are addressed in an open Doc Kitty pull request,
[doc-kitty#534](https://github.com/open-kitty/doc-kitty/pull/534) (head
`1ac0bed`, not merged). It exports the theme type and resolves a theme's
favicon from the consumer's root. The third stays with Doc Kitty.

**Issue status**, as reported on 25 December 2026. doc-kitty#533,
open-packs#509, spec-kitty#8575 and `.github`#7 are open, each with an
Operator-approved status comment pointing to the prepared package.
charter#887 is open and has not been commented on. Its follow-up is recorded
in the package's plan.

## Distribution transparency

**Endorsed** requirement:

> Every maintained component should transparently identify what it
> distributes, where that material originates, and the applicable terms.

- **Proportionate.** Keep dependency composition apart from bundled
  assets: fonts, images, vendored code and data.
  - Distributed software: useful SBOMs and human-readable third-party
    notices, using existing build and release facilities where practical.
  - A documentation or assets-only repository: an inventory proportionate to
    what it actually distributes may be enough.
- **Notices travel with the material** they cover.
- **No machinery without need.** CycloneDX, SPDX, REUSE and comparable
  tooling are options, not requirements. There is no blanket licence
  allowlist, per-file census gate or permanent supervisory CI "without
  demonstrated need".
- **Not a legal determination.** An engineering inventory is not presented
  as one. Wayfinder publishes no private company material, contributor
  correspondence or allegations; those stay in restricted records.
  Permissions and professional legal review are sought where warranted.

The font and brand findings are tracked in open-packs#509, doc-kitty#533,
spec-kitty#8575, charter#887 and `.github`#7. All five were open on 25
December 2026, and no duplicate was opened
([what Operation Curator observed](#what-operation-curator-observed)).

## Sequence and limits

**Endorsed**, as the order of work. Each step's actions are **awaiting
authorisation** where they need an owner:

1. **Contain** unresolved distribution concerns: prepare the rights and
   permission questions, and any precautionary visibility recommendation,
   for the Operator. Nothing unresolved is newly distributed in public.
2. **Clarify** the portfolio: the catalogue and references, historical
   notices and archival actions. Contributors are told, and owners approve.
3. **Preserve** capital: check the mirrors and exports, record their
   provenance and recoverability, and prepare preservation or transfer
   options, without claiming ownership.
4. **Establish** the design identity: the smallest usable theme and assets,
   exercised in a real consumer. Then branding references move through
   normal mainline work.

This work runs alongside the operational ecosystem's. It adds no blanket
Core release prerequisite and interrupts none of Departure, Events
integration or lifecycle reconstruction. Only a demonstrated distribution or consumer
dependency is escalated to the Operator.

**Limits.** The evaluation records "no new repository audit, ownership
agreements, legal determination, integration experiment or repository
administration action". Its research (an ecosystem review of 24 December
2026 with addenda, and an investigation of the inherited repositories) was
not read here.
