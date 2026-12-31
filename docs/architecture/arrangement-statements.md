---
title: Arrangement statements
description: "What an arrangement declares so that guarantees can be quoted with it, worked for the existing Git arrangement, with the existing guarantees as six purposes."
doc_status: draft
updated: 2026-12-31T00:00:00Z
type: Architecture
kind: Reference
tags: [arrangements, guarantees, placement, git, evidence, candidate, intended-architecture]
related:
  - architecture/domain/guarantees
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/information-ownership
  - architecture/candidate-realisations
  - architecture/observed-implementation
  - plans/open-decisions
  - context/architect-answers-2026-12-12-first-assembly
  - context/architect-disposition-2026-12-11-clear-deck
sidebar:
  order: 8
---

# Arrangement statements

*View: logical architecture (arrangements and their guarantees).*

The [four guarantees](./domain/guarantees.md#the-four-guarantees) hold
"where the arrangement provides", and a design is asked to say what an
arrangement cannot detect or protect. An **arrangement statement** gives
those phrases content: a short statement, written once for an arrangement
that a product supports, of where things are kept, what can be detected
and what is not protected. A guarantee is then quoted with its
arrangement and the path it holds on.

The form is **Candidate**. It is a worked form and a reading aid. It is
not a mandatory schema, a record per piece of work, a form per promise, a
census of guarantees, a gate or a release condition. **Decided:** no
compulsory guarantee census, new enforcement regime or additional release
gate is introduced
([disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
section 4). *Alternative to writing one per supported arrangement:* a
statement is written only when someone asks; guarantees then stay quoted
without their conditions until a failure shows them.

Statements about existing software on this page are evidence at a named
commit. They are not intended architecture, they propose no cutover, and
they move no operational authority
([ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md)).

## What an arrangement declares

Eight items. Each is there because one of the guarantees, or recovery
after partial success, cannot be stated without it.

| The arrangement says | What a builder writes | Needed by |
|---|---|---|
| **1. Places, roles, and what one act covers** | Which destination plays the Target, Contribution and Coordination roles; which changes are kept in one act, and which operations are not one act | Every guarantee; [partial success](./domain/placement-and-lifetimes.md#partial-success-reconciliation-and-recovery) |
| **2. What each destination can detect, and the window** | Prior effect, a concurrent writer, an unexplained change; what it cannot detect; any window in which a check does not hold at the act | [Protection against silent overwrite](./domain/guarantees.md#protection-against-silent-overwrite) |
| **3. Expected evidence, witnesses, and who checks them** | What record is expected for which work (possibly one line, or nothing); what each record can be checked against; whether the keeper checks, or only the reader at the time of relying | [History integrity](./domain/guarantees.md#history-integrity) |
| **4. Taking on, and replacing a holder** | The constraint on how many may hold a piece of work and where it comes from; whether a second taker can be refused; how a performer or coordinator is replaced; whether a replaced attempt's later effects can be told apart | Takeover; silent overwrite |
| **5. Where needs and expectations are stated, and when they are consulted** | Where a custodian looks for holds before it retires or deletes, and at which acts it looks; how the moment of an answer on what applies is named and whether it is kept with the work | [Continued availability](./domain/guarantees.md#continued-availability); [applicable expectations](./domain/guarantees.md#applicable-expectations) |
| **6. Where an operation's intent lives, and in which form** | For an operation that cannot be one act: an intent kept before the first effect where a successor looks, or effects that each name their work and attempt, or both | Discovery of half-done work without its performer |
| **7. Faults in scope, and what happens** | For each fault [below](#faults-in-scope): in scope or not, and the outcome | All four |
| **8. What is not protected** | Stated plainly, so that nobody relies on it | All four |

Notes on the items:

- **Item 4** rests on the **Decided** rules on
  [silence, takeover and exclusivity](./domain/work-packages-and-execution.md#silence-takeover-and-exclusivity).
  Candidate detail: the constraint comes from context, and the provision
  is the arrangement's. Where exclusivity cannot be relied on, the
  statement says "exclusive by agreement; overlap detected at
  incorporation", or "not detected".
- **Item 6** follows the
  [two classes of operation](./domain/placement-and-lifetimes.md#two-classes-of-operation);
  the alternatives are among the
  [structural choices](./candidate-realisations.md#three-structural-choices).
- **A separated arrangement** differs mainly in item 1 (nothing spans two
  destinations), item 3 (the record needs a witness of its own, since it
  no longer inherits the product's history), item 4 (all writers of
  coordination facts must see one line, or exclusivity is by agreement)
  and item 6. A separated arrangement that declares neither form of item
  6 cannot keep partial success discoverable without its performer. This
  is design: no evidence on this page exercises a separated arrangement.

## Faults in scope

A common vocabulary, so that two statements can be compared. An
arrangement says of each whether it is in scope and what then happens.

| Fault | Meaning |
|---|---|
| **The performer stops part-way** | An attempt ends without its performer reporting |
| **An operation is interrupted between destinations** | Some effects landed and others did not |
| **A second actor acts at the same time** | On the same work or the same destination |
| **A change is made directly on storage** | Outside any supported operation, and not asked for by one |
| **A destination cannot be reached** | Which is never the same answer as "empty" |
| **A store is lost** | With or without its witnesses |

Out of scope for every arrangement described here: a forged identity,
since identity is asserted, and the loss of a record together with every
witness. Lease, heartbeat and fencing are not in the vocabulary because
replacement is explicit and a returning performer asks its standing; an
arrangement may provide them as mechanisms.

## The existing Git arrangement

This section is **evidence**, not intended architecture. It fills the
form for the arrangement the existing tool supports: one Git repository
whose branches and tracked files play all three roles, with Core's `lanes`
topology on its command-line paths, and a directly invoked operation
beside it.

- *Baseline.* Core, `open-kitty/spec-kitty`, at
  `b7b31eceeb1a84342a4707726191bd95f5b69356`. Paths named below are
  relative to that repository.
- *Limits.* One topology, one clone, no remote. Each cell inherits the
  limits of the probe or reading behind it. Nothing was re-run for this
  page.
- *Where the evidence is.*
  [Guarantees and arrangements](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/4-guarantees-and-arrangements.md)
  gives each statement with its evidence label and probe;
  [operational evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/operational-evidence.md)
  holds the probes.

*Note, 31 December 2026:* Core writing and committing status records is what was
observed at that baseline, not the direction. Keeping records beside the
work stays permissible. Since 25 December 2026 Events owns the persistence of what it records, and Core does no Git work for
status
([rulings](../context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence.md#2-confirmed-reading-and-immediate-boundary)).

| The arrangement says | Git, co-located records (evidence) |
|---|---|
| **1. Places, roles, one act** | Target, working lines and Mission records are branches and tracked files of one repository. A direct operation's record is written in the checkout it ran in. One commit covers a record line and its snapshot and, with care, a contribution and its record. **Not one act:** a landing, which moves several references. |
| **2. Detection and window** | Detects prior effect, by ancestry or an absorption proof (one fail-open path was open at the baseline); a concurrent writer on a reference, by compare-and-swap; a textual conflict; an unexplained reference move; a torn record line. **Does not detect:** a truncated record once the snapshot is rebuilt; a stray change that conflicts with nothing; a replacement carried by a reviewed conflict resolution; whether a claimant is still there; another clone's unpublished references. Window stated: removal of a detached worktree, one Git call. |
| **3. Evidence and witnesses** | Expected for a coordinated Work Package: its transitions and an approval carrying the reviewed commit. For a direct operation: one opened-and-closed record. The approval against the working line is **checked** at landing. The version history of the record **exists and is not checked** by the tool. The snapshot is **not** a witness. A direct record's commit and artefact links are **not checked**. |
| **4. Taking on and replacing** | Constraint: exclusive, supplied by the one recipe. A second claim by name is refused, within one clone. Replacement is an explicit forced act with a note; recovery acts as a named system actor and never advances the work. **Not provided:** an attempt identity; an answer to "is my attempt current"; refusal of a displaced actor's later acts. A stale direct record is closed by an operator's sweep, attributed to the sweep. |
| **5. Needs and expectations** | Dependencies are stated per Work Package and per working line, inside one Mission. They are consulted at claim and at landing, **not** at cancellation or removal, with one exception. Across Missions they are stated nowhere: the protection is not available. Expectations are resolved live per action. The moment is nameable, by pack pin and digest and by a hash on a direct record; it is **not** recorded with Mission work, and force is not carried per item. |
| **6. Intent** | A contribution and its record: one commit, so no intent is needed. A direct operation: the open record, in the checkout, **untracked** where the primary branch does not already track such records, so discoverable only there. A landing: a record of every reference, written before the first move at the place of work; sufficient after a kill; found by another actor only through a lock that names no holder. Contributions name their work by convention in commit subject and branch name, not by contract. |
| **7. Faults** | *Performer stops:* the claim stands until an explicit takeover; saved and unsaved work survives in the reused worktree. *Interrupted between destinations:* a landing aborts by restoring every reference it moved and none it did not; resume does not converge, and goes back before going forward. *Second actor:* a second claim is refused; reference writes are conditional. *Direct change:* unseen by the board; caught at landing if it breaks attribution. *Unreachable:* a remote that does not answer refuses the landing unless opted out (not exercised by a probe). *Store lost:* nothing promised. |
| **8. Not protected** | Completeness of the record inside the tool. Needs across Missions. Presence of accepted work after landing: "done" does not mean present. Restoration of a Target others have fetched. The same guarantees through the second, programmatic landing executor, which has no rollback. Discovery of an interrupted direct operation from anywhere but its checkout. |

*Note, 25 December 2026:* the second, programmatic landing executor named
in row 8 is being withdrawn with Core's machine interface, by the
Operator's decision
([source record](../context/operator-decisions-2026-12-25-orchestrator-api-withdrawal.md), approved by the Architect on 26 December 2026).
The statement above stands as made at its baseline.

Two points bear on this statement, both **Decided** and stated under
[protection against silent overwrite](./domain/guarantees.md#protection-against-silent-overwrite):

- restoration after a failed landing is a guarantee of the Git
  arrangement, not of the domain, and keeps its force there;
- a supported operation includes any reconciliation it asked for, and
  reports what it replaced to whoever holds that work's disposition.

**Candidate** detail: the domain promises an honest outcome per
destination and no reversal of a foreign change, and an arrangement
promises restoration only where it can keep it. A resolution made by hand
because the operation's refusal named that remedy is inside the
operation; a change made directly on storage that no operation asked for
stays outside.

Read against the second point, items 2 and 8 record a shortfall: accepted
content replaced by a reviewed conflict resolution, with its Work Package
still reading done and no report to its disposition holder. That is for
the product's maintainers to assess under their own authority. It is not
a reason to restate the guarantee downward, and this page asks no change
of the tool.

## Existing guarantees and their purposes

What the existing ecosystem already promises, reduced to six purposes
that an arrangement of any kind can be held to, each with its Git form.
The research record analyses fourteen material guarantees in full; this
section is the one-screen reading of it.

Existing behaviour is not ratified indiscriminately, and five things are
kept apart (**Decided**;
[existing supported guarantees](./domain/guarantees.md#existing-supported-guarantees)).
The table gives three of them; observed behaviour and incidental
constraints are in the
[research record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/4-guarantees-and-arrangements.md).

| Purpose | Intended and applicable guarantee, and its path | Evidence and its limits | Candidate or unresolved |
|---|---|---|---|
| **An acceptance names what was accepted** | Only reviewed content lands: an approval names the commit reviewed and bounds what may land; a commit after approval, or a missing approval stamp, refuses before anything moves; cancelled or unreviewed work does not land with success. *Path:* the command-line landing, at claim time (`docs/adr/4.x/2026-10-04-5`, `docs/adr/3.x/2026-09-19-1`) | Refusals reproduced by execution. Identity is a caller-supplied string, so review by someone else is asserted. The range offered to a reviewer is filtered to the package's own paths, so a stamp can cover content the reviewer was not shown. A cancellation's consequence is detected at landing, not when it happens | The basis of the acceptor's authority. That accepted content is still present after landing |
| **A write is conditional on what was seen** | References move by compare-and-swap inside the landing's restore and the removal guard, on their paths. The pack bytes a build runs are the pinned bytes, or the fetch refuses. *Path:* fetch and vendor | A test that fences the raw append primitives passes. Both fetched pack trees verify; no publisher identity is checked | One writer per record is a target, not a fact: about fifteen append implementations exist |
| **An honest outcome per destination, and no reversal of a foreign change** | A failed landing restores every reference it moved and never one it did not write. *Path:* the command-line landing, including its abort, with all references in one repository (`docs/adr/3.x/2026-09-19-1`; `src/specify_cli/consolidation/rollback.py`). Restoration is this arrangement's own guarantee (Decided, above) | Six refusals left every reference at its earlier commit; an abort after a kill restored from the record. Not tried with a published Target. The lock that blocks resume names no holder. A window in which an abort could strand a foreign commit is recorded by Core as closed; the fix was not probed again. The programmatic landing executor has no rollback | The general rule "no success reported over a loss" is stated by no Core record; three incidents were each closed by their own fix. That landing one Mission never alters another's records is stated only by a fix |
| **Proof before an irreversible act, with a way back** | Eight named obligations are discharged before a worktree or branch is removed; "cannot tell" refuses. *Path:* one caller, the pruning of workspaces; other removal paths are to adopt it (`docs/adr/4.x/2026-11-06-1`) | Read, not exercised; one test per obligation. A fail-open path in the absorption proof was reported with a fix in flight. The record lists residual windows | None of the eight asks whether anyone still needs the thing. They guard content, not dependants |
| **"Could not ask" is never "no"** | Evidence gates never read a failed contact as "absent", and stale evidence refuses; an unreachable remote fails closed at landing, with an opt-out that prints the risk accepted. *Path:* landing, with a remote and the check on (`docs/adr/4.x/2026-10-06-3`) | **Not exercised:** every probe ran with the check off and no remote. The gates rely on branches the tool never publishes, so across machines they depend on manual pushes | A refusal that names a remedy that works is a convention: five of seven remedies worked when followed literally |
| **A derived view never prevails over its source** | The log prevails over the snapshot, and recorded state replays the same for every reader. *Path:* all read paths probed. The upgrade ledger is the authority for "already applied". *Path:* the upgrade runner (`docs/adr/4.x/2026-10-17-1`) | A deleted or falsified snapshot changed no read; a torn line refused. **Completeness is not protected:** a truncated tail passes once the snapshot is rebuilt, and the version history is not consulted. One relayed case of a migration recorded as settled without having run | Whether the keeper of a record checks it against a witness it already holds |

Reading the table:

- **A guarantee is quoted with its path.** "Landing rolls back" means the
  command-line landing. The commonest limit of an existing guarantee is
  that it is qualified on one entry point.
- **The purpose is what any other arrangement is held to; the Git form
  is how this arrangement keeps it.** What Git supplies without being
  asked, another arrangement replaces or declares absent: content
  identity, ancestry as "is it incorporated", cheap restoration, an
  independent version history of the record, and conditional writes.
- **Nothing in the last two columns is a promise.** Behaviour that was
  observed, such as rolling back and landing again on resume (item 7
  above), is not sanctified by being recorded.
- **Exclusive claim is not among the six.** That a second claim is
  refused is observed behaviour within one clone. The meaning is settled
  by the Decided rules that
  [item 4](#what-an-arrangement-declares) rests on: the arrangement
  declares whether it can refuse, and replacement is explicit.
- **The upgrade ledger.** That it is the authority for "already applied"
  is evidence of current operational authority. Nothing here moves it;
  intended architectural authority is distinct from current operational
  authority (**Decided**,
  [disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
  section 3; [ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md)).

That these six purposes, with the Git form in the second column on the
paths named, are the existing supported guarantees is **Candidate**; the
matter is on the
[worklist](../plans/open-decisions.md#which-existing-guarantees-are-supported).
*Alternatives:* every existing guarantee binds as worded, which would
make behaviour such as roll back and land again a promise; or the set
stays in component records, unnamed. Whichever is chosen, existing
supported guarantees are not silently weakened
([existing supported guarantees](./domain/guarantees.md#existing-supported-guarantees)).

## Sources

- [Architectural disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
  11 December 2026: section 4, the five things kept apart for an existing
  guarantee and the direction to specify the four guarantees for
  representative arrangements; section 3, operational authority.
- [Architect's answers to the First Assembly referral](../context/architect-answers-2026-12-12-first-assembly.md),
  12 December 2026: the rules on silence, takeover and exclusivity; the
  boundary of a supported operation; restoration as the Git arrangement's
  guarantee.
- Evidence, kept as written:
  [guarantees and arrangements](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/4-guarantees-and-arrangements.md),
  with the fourteen existing guarantees in full, three arrangements
  compared and the limits of the reading;
  [Hidden Treasure, operational evidence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/operational-evidence.md)
  and
  [existing capabilities of Core](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/existing-capabilities-core.md).
- Core `open-kitty/spec-kitty` at
  `b7b31eceeb1a84342a4707726191bd95f5b69356`, cited as evidence by path:
  `src/specify_cli/consolidation/rollback.py`, and the decision records
  whose file names begin `docs/adr/3.x/2026-09-19-1`,
  `docs/adr/4.x/2026-10-04-5`, `docs/adr/4.x/2026-10-06-3`,
  `docs/adr/4.x/2026-10-17-1` and `docs/adr/4.x/2026-11-06-1`. They are
  Core's records of its own guarantees and are not architecture of this
  reference.
