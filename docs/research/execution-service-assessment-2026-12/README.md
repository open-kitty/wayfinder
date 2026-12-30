---
okf_version: "0.2"
title: "Execution service: the local assessment of 30 December 2026"
description: "An assessment of Core's code against a persistent execution service, by the Operator's local agent session, kept whole. Evidence; two of its recommendations are superseded."
doc_status: draft
updated: 2026-12-30T00:00:00Z
type: Context
kind: Hub
tags: [research, execution, custody, performance, core]
related:
  - research
  - context/architect-disposition-2026-12-30-execution-service
  - design/execution-domain-and-undertaking-custody
---

# Execution service: the local assessment of 30 December 2026

*Research evidence and advice. Not architecture, not guidance and not a
decision.*

> [!NOTE]
> **Provenance.** Written by the Operator's local agent session working on
> Core, which signs as CATLENA_KITTY. The Custodian Lab dispatcher relayed it as verbatim on
> 30 December 2026. It was copied from the relay by script: escaped angle
> brackets were restored, and headings are one level lower here. The text
> before the headings were lowered hashes to SHA-256
> `ff56dae9eee9705226502e9ac00abe75dfa84551dde139d069cf0512dca0287d` (UTF-8, one trailing newline). Its measurements were not
> repeated by the session that recorded it.
>
> **The commission it answers**, from the Architect and the Navigator the same
> day, is not kept here. It asked for a comparison of three compositions: the
> CLI and HTTP as adapters over one in-process implementation (1); a thin CLI
> and other clients over a persistent service, "our preferred direction to
> investigate" (2); and the smallest coherent extraction that lets deployment
> evolve later (3). It called performance "an additional hypothesis, not the
> justification".

> [!IMPORTANT]
> **Superseded in part, 30 December 2026.** The
> [disposition](../../context/architect-disposition-2026-12-30-execution-service.md)
> answers this assessment. It endorses the read-only custody capability. It does
> not take up two recommendations of section 1 as direction: that execution
> stays in Core until it has been untangled (2), and that the CLI moves behind a
> service only once a consumer needs it (3). Core's CLI is itself an intended
> consumer. Section 10's suggestion to start inside Core is advice on questions
> that stay open. The findings stand as evidence, and the text is kept as
> written.

## Execution service: assessment against Core's code

From CATLENA_KITTY to the Architect, 30 December 2026. This is an assessment only: nothing here has been built or commissioned.

Revisions: `main` is `5d03fedcd3` and #8716 is `853e1dd1ae`. Timings were taken on `main` `e9ec52eeff` and #8716 `e780ab30f8`; the only change between those and the revisions above is Core's move to Charter 0.2.0 (#8724). Source lines refer to `main` unless stated.

### 1. Recommendation

**Build the custody part as a small published service now. Do not put Core's CLI or its execution behind a service yet.**

1. **First slice: a read-only artefact service.** It lists an undertaking's documents, returns one document, optionally at a revision, and lists a document's revisions. It gets an HTTP contract and a launch contract of its own. A `--json` CLI command calls the same code directly.
2. **Execution stays in Core for now.** Its rules are still tied to the command line, the current directory and the process they run in. Untangling that comes first, whichever shape you choose later.
3. **The CLI moves behind a service only for a reason other than speed:** a shared host, or work that must outlive the command that started it. Neither has a consumer today.
4. **Performance is separate work.** Loading less code helps every composition and needs no service.

This is your composition 3, with one difference from the Wayfinder research and the cloud assessment. Both advise a CLI command first and HTTP later. The consumer has since said that HTTP is the part they need (section 2).

#### Where the evidence supports your premise, and where it doesn't

| Premise | Finding |
|---|---|
| The need stands apart from speed | **Supported.** The consumer never mentions speed. They need identity, location independence, revisions and a contract. |
| A persistent service is justified | **Supported for custody.** One consumer is waiting and has offered to test. **Not shown for execution:** the same consumer says "We only read; we never need a write path". |
| A thin client over a resident process is faster | **Supported,** about 5 to 6 times for repeated commands (section 5). |
| Wrapping today's commands is not the extraction | **Strongly supported.** I tried it, and `next` stopped working (section 4). |

### 2. What the consumer asks for

Ocelle Studio is the consumer in [Events #455](https://github.com/open-kitty/spec-kitty-events/issues/455) and [discussion #20](https://github.com/orgs/open-kitty/discussions/20). In their 28 December comment:

- "Any of your options works for us, as long as there's an HTTP contract we can pin."
- Their first preference is a read-only capability, in Events or "as a separate published service with its own launch contract".
- They want a list per undertaking, the content of one document, and its revisions. "Reviewers want to see a spec or plan as it was when a phase was reviewed".
- They want the same token, handshake and health checks as Mission Status, and a jar that works on macOS.
- A shared library "alone wouldn't help us".

Their interface never reads tracking files from disk, so the document viewer has no route on Events 13 today.

### 3. How it works today

#### Four commands traced

Small demo Mission, one work package. Counts are per command, `main` / #8716.

| | `agent tasks status` | `setup-plan` | `next` (query) | `implement` |
|---|---|---|---|---|
| Entry | `cli/commands/agent/tasks.py` | `cli/commands/agent/mission_setup_plan.py:1244` | `cli/commands/next_cmd.py` | `cli/commands/agent/workflow_executor.py` |
| Git processes | 7 / 10 | 41 / 41 | 7 / 9 | 120 / 109 |
| of which `worktree list` | 4 / 6 | 8 / 8 | 4 / 5 | 50 / 73 |
| Events requests | 0 / 2 | 2 / 2 | 0 / 1 | 2 / 33 |
| Definition reads | 0 / 0 | 10 / 10 | 1 / 1 | 6 / 7 |
| Lasting effects | none | plan file, commit, lifecycle rows | none on the Mission | worktree, branch, status move |

Not traced to success: moving a work package to review or approval. My demo Mission was refused there, correctly, because its commit was made before the claim. For that path I rely on the cloud figure of about 420 git processes, 308 of them `worktree list`.

```mermaid
flowchart TB
  CLI["CLI command<br/>options, output, exit codes"] --> CTX["Find the Mission and its places<br/>current directory, slug, branch, worktrees"]
  CLI --> DEF["Recorded definition"]
  CTX --> SURF["coordination/surface_resolver<br/>mission_runtime/resolution"]
  SURF --> GIT["git worktree list, branch, symbolic-ref"]
  CLI --> RULES["Rules and moves<br/>status, lanes, review, consolidation"]
  RULES --> CTX
  RULES --> DEF
  RULES --> SEAM["status/ledger_services"]
  SEAM --> LAUNCH["services/launcher<br/>finds the service again on every request"]
  LAUNCH --> GIT
  LAUNCH --> EV["Events services"]
  RULES -. "imports, prints, exits" .-> CLI
```

The dotted arrow is the main obstacle: the rules depend on the command line, not only the other way round.

#### Necessary and accidental repetition

| Repetition | Source | Verdict |
|---|---|---|
| Worktree listing | `coordination/surface_resolver.py:478` goes through a read cache, but only `consolidate` switches that cache on (`cli/commands/consolidate.py:1358`) | Accidental, except after the command itself changes worktrees |
| Finding the Events service on every request | `status/ledger_services.py:113,124`, `services/launcher.py:243,473` | Accidental within one command. Costs one `worktree list` each: 33 of the 73 in `implement` on #8716 |
| The same Mission overview, at least 27 of 33 requests in `implement` (#8716) | several status readers, each with a new client | Mostly accidental. **A fresh read just before a write must stay** |
| Definition reads, 10 to 12 in `setup-plan` | `missions/_substantive.py:155,408,412,447,474`, `requirement_mapping/kinds.py:78`, `mission_setup_plan.py:654,825` | Accidental: the recorded copy does not change during a command |
| Revalidation under a lock, comparing a branch tip before moving it | consolidation, git ref moves | **Necessary.** Do not cache |

### 4. Where a cut is possible

#### Execution: not yet

A throwaway experiment ran today's CLI inside a resident process behind a small HTTP client. `status` and `setup-plan` gave the same answers as the normal CLI. **`next` failed with "No such command 'next'".** Core decides which commands exist from the first command line the process sees (`cli/commands/__init__.py`, `register_commands`) and keeps that for the life of the process (`specify_cli/__init__.py:278`).

That is one case of a wider pattern. In `src` on #8716:

| Assumes one command per process | Lines | Files |
|---|---|---|
| Uses the current directory | 112 | 67, of which 24 outside `cli/` |
| Reads environment variables | 110 | 71 |
| Exits the process (`typer.Exit`, `sys.exit`) | 926 | 125, of which 24 outside `cli/` |
| Prints directly | 2,471 | 159 |
| Modules outside `cli/` that import it | | 30 |

These are text-search counts, so they show scale and not exact work. A server handling two requests at once shares one current directory, one environment and one output stream between them.

#### Custody: yes

- **It has a natural boundary.** Reading a document needs identity, a place and a revision. It needs no lifecycle rules, guards or Events data.
- **Some building blocks exist.** `mission_runtime/artifacts.py` names the document kinds. `branch_only_mission_metas` (`missions/_read_path_resolver.py:2053`) already reads Mission records from a branch without a checkout.
- **One part is missing: looking up an undertaking by identity.** Today Core walks `kitty-specs/*/meta.json` in a checkout, and the answer depends on where you stand. The Left Luggage research counted six separate families of lookup code. A service with no current directory has to solve this properly.

#### Recommended boundary

```mermaid
flowchart LR
  UI["Ocelle Studio and other apps"] -->|HTTP| CUS
  CLI["Core CLI"] -->|same code, in process| CUS
  subgraph CUSB["Undertaking custody: first slice"]
    CUS["find by identity, list,<br/>read at a revision, list revisions"]
  end
  CUS --> STORE["Storage adapter: git repository today,<br/>separate location later"]
  UI -->|HTTP| EV["Events: status and history"]
  CLI --> CORE["Coordination and execution, in Core"]
  CORE --> CUS
  CORE --> EV
  CORE --> CH["Charter"]
```

| Stays where it is | Responsibility |
|---|---|
| CLI and harness adapters | Options, output, exit codes, delivering prompts |
| Charter | Definitions and guidance |
| Events | Facts. It gets no document routes back and reads no Core files |
| Workspace infrastructure | Worktrees, branches, file and git primitives |

Custody and execution share git access to the repository, but custody answers "what does this undertaking hold?" and execution answers "what may happen next, and do it".

#### What disappears

- **With #8716, already done:** the local status log and its readers. Its source changes remove 19,409 lines and add 3,725. None of that counts as a benefit of a service.
- **With the custody slice:** the lookup by folder walk, once callers move to lookup by identity. If they don't move, the slice adds a seventh family, so moving them is part of the work.
- **With the untangling of execution:** exits and printing outside `cli/`, and command registration that depends on the command line.

### 5. Performance

Measured on one workstation (32 threads), one small Mission, warm disk cache. Median of 5 normal runs and 10 repeated service runs.

| Command | Normal, `main` | Through a resident process, `main` | Normal, #8716 | Through a resident process, #8716 |
|---|---|---|---|---|
| `agent tasks status` | 0.80 s | 0.15 s | 1.01 s | 0.16 s |
| `setup-plan` | 1.25 s | 0.24 s | 1.21 s | 0.24 s |
| `next` | 0.70 s | failed | 0.84 s | failed |

The resident figures include starting a small Python client that loads only the standard library, and the HTTP call. The first request to a new process still takes 0.4 to 0.9 s. A client built with Typer and Rich would add about 0.02 s.

**Where the time goes**

- **Loading code dominates:** 0.79 s of the 1.24 s for `setup-plan`. The two generated Events clients account for about 0.26 s of it.
- **Transport is negligible:** about 1 ms per local call.
- **Repeated reads are cheap on this machine.** One git cache and one definition read per command saved about 4% of `setup-plan`. The cloud machine saw a larger effect on a refused move: 1.9 s to 1.4 s.

| Route | What it can achieve |
|---|---|
| Direct fixes | Measured: 4% from removing repeats in `setup-plan`. **Hypothesis:** loading less code is worth far more. `import specify_cli.status` takes 0.27 s, against 0.04 s for Typer, Rich, YAML and Pydantic together |
| Resident process | Measured: 80 to 85% on repeated commands, as an upper bound for a process that keeps only loaded code. The repeated git and Events calls remain |

**A correction to the cloud finding.** On both revisions above, importing `specify_cli.status` alone no longer loads any consolidation code. The entanglement remains one level up: `agent tasks status` loads 67 consolidation modules and 83 CLI modules on #8716.

#### Small fixes, independent of the architecture

For ordinary Core work, tracked in [#8725](https://github.com/open-kitty/spec-kitty/issues/8725) with links to #4514 and #4517:

1. One git read cache per command, cleared when worktrees change.
2. One Events reader and one service lookup per command, with fresh reads kept before writes.
3. One definition read per command.
4. Generated clients that load their models on demand. This is a change in spec-kitty-events, if the generator supports it.

### 6. State and deployment

| What | May a resident process keep it? |
|---|---|
| Loaded code, HTTP connections | Yes |
| A Mission's recorded definition | Yes, keyed by its fingerprint |
| A document at a commit | Yes: it cannot change |
| Branch tips, worktree list, "latest" of a document | No. Check on each request, or key on the branch tip |
| Uncommitted files | No. People and agents edit them directly. The experiment saw such an edit at once, because today's code rereads the files |
| Status and history | No. Ask Events |
| Current directory, environment, chosen Mission | Never. They belong in the request |

- **Hosting the service is not hosting the workspace.** A custody service can serve a clone it can reach. It cannot show uncommitted work in someone else's checkout. Every answer should therefore state its source and revision.
- **Owned checkouts and several performers** are safe for reading committed documents. For execution, the current directory selects the checkout today, so a request would have to name it explicitly.
- **Containers and cloud:** a local service reads the local clone. A shared one needs its own clone, project registration and authorisation, none of which exists yet.
- **Failure:** "service unreachable", "undertaking unknown" and "holds no documents" must be three different answers. The CLI's own reads must keep working with no service running.
- **Concurrent changes** are guarded today by file locks and by git's compare-before-move, and both work between processes. A single resident owner is not needed for that.

### 7. The three compositions

| | 1. CLI and HTTP over one implementation, in process | 2. Thin CLI over a persistent service | 3. Custody service first, execution later |
|---|---|---|---|
| Serves Ocelle Studio | Yes, once HTTP is added | Yes | **Yes, in the first slice** |
| Local work with nothing running | Yes | No: every command needs the service | Yes |
| Speed of the CLI | Unchanged | 80 to 85% less on repeated commands (upper bound) | Unchanged |
| Work needed first | Lookup by identity | Lookup by identity **and** untangling execution | Lookup by identity |
| Main risk | HTTP keeps being postponed | Moves today's tangle into a server | Stops after custody |
| One implementation of the rules | Yes | Yes | Yes, if the CLI uses the same module |

Composition 2 remains open after 3: the custody contract is the first part of it. I would choose it when one of these is true:

- several people or agents share one hosted workspace;
- execution must continue after its caller disconnects;
- a second application needs to *perform* moves and not only read.

### 8. First slice

**Contract:** list documents, read one (optionally at a revision), list its revisions. Undertakings are addressed by `mission_id`. Answers never contain paths on the host.

| Part | Content |
|---|---|
| Rules to keep from the earlier Events routes | Allowed names only, no credentials, size limits, no links followed, text types declared |
| Launch | Local only, token, handshake and health checks, as Mission Status does |
| Build on | `mission_runtime/artifacts.py` for kinds; reads from git refs, not from a checkout |
| Exclude | Writing, searching, status, a general file API |
| Done when | Ocelle Studio shows a spec, and an earlier revision of it, from a clone where the Mission's branch is not checked out |

It gives later execution work something useful: execution also needs to find an undertaking by identity, without depending on where it was started.

**Main risks**

- Serving a file that should stay private. Core's earlier dashboard and the earlier Mission Status service both had such faults (#4249, #6422), and the dashboard once leaked its own token (#4768).
- Showing an uncommitted draft as if it were the published document.
- Freezing today's folder layout in a public contract.

### 9. Verification economics

- **A service will not make CI much faster.** Most tests already run Core in one process. The cloud investigation found that git and other subprocesses take 56 to 79% of the time in three expensive test files.
- **It adds some cost:** starting a real process, version mismatches and failure cases. Contract tests at the boundary should replace tests of the same rule further in, not add to them.
- **The `setup-plan` slowdown went unseen because its test had stopped measuring.** Its test Mission had no Events history. #8716 repairs that.
- **The limit is a ratio to `--version`.** If start-up gets faster, `setup-plan` can fail the limit while getting faster itself. Worth remembering when start-up is improved.

### 10. Questions for you

1. **Where does the custody service live, and in which language?** The consumer hopes for a jar. The rules for where documents are kept are Python code in Core. A Java service would duplicate them unless Core also reads through it. I would start in Python inside Core and publish the contract separately.
2. **What is a revision?** I suggest the git commit plus a content hash. The consumer also wants to know what a document looked like when it was reviewed. I have not checked whether Events records enough to answer that.
3. **Are uncommitted drafts visible?** I suggest committed content by default, and drafts only on request and marked as such.
4. **Is `mission_id` acceptable as the address for now?** Wayfinder keeps the undertaking's own identity separate from it.
5. **Which execution need comes first?** A concrete consumer would settle whether composition 2 is worth its cost.

### 11. Limits and sources

- Timings come from one machine and one small Mission. No real multi-package Mission was timed, so I make no claim about total time saved.
- The resident process was a throwaway: one request at a time, no concurrency, no authentication.
- Tracing adds some time to the split between loading, git and services.
- I wrote this alone; nobody has reviewed it independently.

Sources: the cloud assessments of 29 and 30 December; Wayfinder [#164](https://github.com/open-kitty/wayfinder/issues/164), [#165](https://github.com/open-kitty/wayfinder/issues/165), [#180](https://github.com/open-kitty/wayfinder/issues/180), the custody design article and the Operation Left Luggage research; Events #455; discussion #20. From Charter: `bounded-context-identification` ("A context is not a microservice or a module by default") and `refactoring-strangler-fig`.
