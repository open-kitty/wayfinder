---
title: "Events persistence and checkout independence: the Architect's later rulings of 25 December 2026"
description: "Events owns persistence and ledger layout; Core addresses Missions by identity through both clients. Continuity and portability are distinct; shared storage is future design."
doc_status: active
updated: 2026-12-25T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, rulings, events, persistence, continuity, portability]
authors:
  - The Architect
audience:
  - profile: software-engineer
    guidance_text: The service boundary for the Core rebuild and what recovery must demonstrate.
  - profile: architect
    guidance_text: The later direction superseding the physical ledger placement assumptions.
related:
  - context/founding-sources
  - context/architect-rulings-2026-12-25-events-persistence-and-continuity
  - context/architect-rulings-2026-12-25-events-reads-and-storage-boundary
  - context/architect-disposition-2026-12-25-events-402-undertaking-progression
  - plans/open-decisions
  - architecture/acceptance-scenarios
---

# Events persistence and checkout independence: the Architect's later rulings of 25 December 2026

> [!NOTE]
> **Source record.** On 25 December, the Operator, who holds the Architect role,
> supplied the two questions below and their own answers directly in a
> conversation with the Navigator. The Navigator distinguished continuity
> from portability, and the Operator explicitly agreed, asking that the
> distinction be captured and relayed. The Operator then instructed that
> Wayfinder's repository be updated because it is the agents' reference.
> The questions and answers below are reproduced as supplied; the synthesis
> is labelled separately. This is the Architect's stated direction in the
> sense of [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
> §2, not ratification of a page or acceptance of any ADR.
>
> **How it reached Wayfinder.** The text above and sections 1 to 5 are a
> patch written for Wayfinder, which the Root Dispatcher
> (`session_019C2Tk4FVcpEaNNTZmcgAVV`) relayed with the Operator's and the
> Navigator's covering message (quoted at the end). The Wayfinder session
> that landed it (`session_019C2Tk2cpxGRZRmyxXTGNoq`) put the synthesis to
> the Operator, and the Operator confirmed it first-hand, as written
> ([the confirmation](#the-confirmation-first-hand)). Three changes were
> made in landing: HTML entities are written as characters; the description
> is shortened to the validator's limit; and these notes, the related list
> and the two sections at the end are added.
>
> **How it reads with the earlier record of the same evening.** The
> [rulings on persistence and continuity](./architect-rulings-2026-12-25-events-persistence-and-continuity.md)
> record the same two answers and the same distinction, from the Wayfinder
> session's own questions. The Operator chose that this record
> *complements* it: this record adds the confirmed synthesis of sections 2
> and 3. Where the two differ in wording, the worklist follows this
> record's wording.

## 1. Questions and answers as supplied by the Operator

**Question 1** (from the stack, as supplied):

> Problem: the Events write service (spec-kitty-events PR #416) accepts writes only for Mission directories inside the repository root it was started on, including .worktrees/. Anything outside is refused with 422 WRITE_LOCATION_UNVERIFIED. Core's lane and coordination worktrees are always under .worktrees/. But an owned single-branch checkout (`--owned-checkout <path>`) is a separate checkout the user places anywhere, often outside the root, and its status log lives in it. What should happen to owned checkouts outside the root once S1b-α writes through the service?

**Answer 1** (Operator's own text):

> Single directory, the current way events are written is fully superseded, including it's location. The service handled it's own file system structure. As all writes go through the service clients, and all reads through the read side client, the physical location of the events ledgers/files is no longer relevant to the core cli.

**Question 2** (from the stack, as supplied):

> Understood: the service owns where ledgers live, and Core reads and writes only through the clients. One consequence needs your call. Today Core commits each Mission's status log to git (on the coordination or Mission branch), so a fresh clone carries the history, which the direction's §3.6 and SC-004 rely on. With the service owning one directory, who makes the history travel with the project?

**Answer 2** (Operator's own text):

> Events own persistence. This enables consumers to decide where/how the filed are stored. The first option ( a single directory per repository ) is possible in this cobfiguration, by means of service configuration. Log a ticket to allow multiple projects/repositories to share a single events service ( to be designed first. Intuitively: an "activation" based system, similar to charter, where activations are registered by the existing ID - stored in .kittify/config.yml - and sent to both the events and charter api's registration api. In events' case, the registration would include the storage location. It could also select the storage type - e.g. git, database, native file ledger, fs only, ... )

## 2. Confirmed reading and immediate boundary

The Operator agreed to the Navigator's following distinction:

- **Continuity:** another checkout or performer can recover the authoritative
  undertaking history through the configured Events arrangement.
- **Portability:** the history travels with a repository clone and is usable
  without the original service or storage arrangement.

Continuity remains essential; portability depends on the selected persistence
arrangement. A Git-backed arrangement may supply both. A central database may
supply continuity without clone-local portability. A fresh clone with no
access to its authoritative history cannot claim to have recovered it.
Neither locating files in a repository nor a local commit alone demonstrates
publication or portability.

Events owns persistence and its filesystem structure. The Operator or
deployment configuration selects the persistence arrangement. Core produces
attributable operational facts, uses the intended write and read service
clients, and addresses records by Mission identity, not a physical ledger
path. A checkout is an execution location, not the identity or storage
location of the undertaking. No status-specific Git commits, file discovery,
merge driver or projection onto another branch in Core. This says nothing
against ordinary Git work needed to execute or incorporate contributions.
Events retains record integrity, attribution, durability, retrieval and
resource isolation; operational legality and authorisation remain outside
the ledger.

For the current rebuild, a single configured Events state directory per
repository arrangement suffices. Qualify through real clients: recover the
same authoritative history from a fresh clone configured to that arrangement,
including an independently located owned checkout; acknowledged durable
facts survive service restart. Assert clone-local/offline portability only
where the arrangement provides it. This clarifies §3.6 and SC-004 as named
in the session, not a new release gate or an obligation for every backend
to reproduce Git.

## 3. What is superseded, and what is not

This direction supersedes the committed-file placement and Core status Git
publication aspects of the
[23 December ruling confirmed on 25 December](./architect-rulings-2026-12-25-events-ledger-and-write-route.md)
and section C of the
[Events 402 disposition](./architect-disposition-2026-12-25-events-402-undertaking-progression.md).
It supersedes caller-supplied physical ledger location in that disposition's
section F and the corresponding earlier
[storage-boundary ruling](./architect-rulings-2026-12-25-events-reads-and-storage-boundary.md),
not the service-owned lock, authorised storage scope, identity from facts,
or explicit exception for read listing/unscoped streaming pending their
broader design. The prior source records remain historical as written.

The undertaking and its work packages retain distinct progression. Restart
does not reset either. Definitions and attribution retain their provenance.
No silent loss, fabricated history, duplicate local authority or lifecycle
adjudication by Events. The location and custody of other undertaking
artefacts, the remaining need for a coordination branch and the broader
listing/storage-domain question are not decided here. Preserve prior
histories; this is not a migration commission.

## 4. Future design and reported engineering progress

The S1b-α session reports that it recorded the direction as C-008 and two
Decision Moments (commit `1bf5f32a` as reported), with WP05 addressing by
Mission ID and making the read service launchable, and WP07 retiring the
Git-dependent status mechanisms once their guarantees transfer. WP12
reconciles the superseded service launch rule in Core's ADR 2026-10-29-1 D-6
and matching guidance. The session reports [Events PR 416](https://github.com/open-kitty/spec-kitty-events/pull/416)
requires a corresponding logical-identity boundary change. These are
**reported implementation intentions, not verified or demonstrated results**.

The session reports filing [Events issue 417](https://github.com/open-kitty/spec-kitty-events/issues/417):
design first for a service shared by multiple projects, independently registered
with Events and Charter using the existing project/activation ID in
`.kittify/config.yml`. The Events registration may specify storage location
and type. Identity scope, authorisation of registration and storage
configuration, isolation and persistence guarantees remain design questions.
The storage types in the Operator's answer are examples, not mandatory
providers or a ratified API. No new Charter dependency, generalised storage
implementation or release prerequisite is commissioned.

## 5. Where this changes the reference

- [Who owns step position](../plans/open-decisions.md#who-owns-step-position):
  recovery remains; the physical location and responsibility for persistence change.
- [The Events write port](../plans/open-decisions.md#the-events-write-port-and-cores-append-module):
  logical identity, not caller ledger paths; both clients.
- [Where an undertaking's records are kept](../plans/open-decisions.md#where-an-undertakings-records-are-kept):
  Events persistence decided in direction; other artefacts and future shared-service design remain open.
- [Acceptance scenarios AS-04 and AS-06](../architecture/acceptance-scenarios.md#scenario-notes):
  the recovery and storage-arrangement guarantees remain distinct.

This record accepts no decision record and approves no page.

## The confirmation, first-hand

The landing session's questions and the Operator's answers, given in that
session on 25 December 2026:

```text
Question: Your relay with the Navigator brings a Wayfinder patch on 'Events persistence and checkout independence', written before #156 landed. #156 (merged) already records the same two Core S1b answers and the continuity/portability distinction, confirmed by you in my session. How should the patch's new source record relate to #156's record?
Answer: Complement (Recommended)
Option as offered: Add the patch's record beside #156's: it adds the Navigator-confirmed synthesis (checkout is an execution location, owned checkouts are valid writers, qualification through real clients). Each points to the other; the worklist takes the patch's stronger wording.

Question: The patch's synthesis (section 2 and 3 of its record: continuity vs portability, 'a checkout is an execution location', owned checkouts not intrinsically invalid writers, configured root bounds the service's storage not the checkout, no compatibility layer for superseded conventions, AS-04/AS-06 clarified without a new gate) reached me relayed. Is it yours, as written, for Wayfinder to record as your direction?
Answer: Yes, as written
```

## The covering relay

The message the patch came with, from the Operator and the Navigator to the
Root Dispatcher and the Events 13 session, copied to the Core rebuild
session and the Wayfinder lander, as the Root Dispatcher relayed it:

```text
Architectural relay — Events persistence and checkout independence
From: Operator / K4::Navigator
To: Root Dispatcher, Events 13 session
CC: Core rebuild session, Wayfinder lander
Date: 25 December 2026

The latest architectural rulings have been consolidated into the accompanying Wayfinder patch, which is being relayed separately to the Wayfinder lander.

Confirmed direction
- Charter provides definitions, lifecycle graphs and applicable governance.
- Core executes those definitions, evaluates transitions and produces attributable operational facts.
- Events owns the durable recording, persistence and retrieval of those facts.

Core must interact with Events exclusively through its service clients. It must not determine ledger paths, manage status-log Git commits, project ledgers between branches or depend upon checkout topology for recording operational history.

Events owns its storage arrangement. The immediate implementation may use a configured state directory serving a single repository.

Continuity is required; portability is configuration-dependent. A fresh checkout must be able to recover authoritative history through the configured Events service. Whether that history physically accompanies a Git clone depends upon the selected persistence arrangement.

Requested coordination
- Events session: reconcile #416 and the service contracts with logical Mission identity rather than consumer-supplied filesystem paths.
- Core rebuild session: reconcile S1b-α, particularly C-008, WP05, WP07 and WP12, with this direction. Retire superseded mechanisms once their legitimate guarantees are recovered.
- Root Dispatcher: ensure both sessions operate against the same architectural direction and identify any material implementation consequences or contradictions.
- Wayfinder lander: incorporate the accompanying patch through the normal review and landing process.

Events #417 remains a future, design-first undertaking concerning shared service instances, project registration and selectable persistence arrangements. It is not a prerequisite for the current integration.

Do not introduce a compatibility layer to preserve the superseded filesystem conventions. Do not reproduce Events' responsibilities inside Core.

Continue towards a functioning ecosystem, demonstrating the actual consumer journeys through the service boundaries.

No additional research undertaking or release gate is commissioned.
```
