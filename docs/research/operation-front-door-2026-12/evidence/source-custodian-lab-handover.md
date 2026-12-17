---
okf_version: "0.2"
title: "Operation Front Door: the Custodian Lab handover after False Dawn"
description: "The Custodian Lab dispatcher's report of 17 December 2026 on its corrective work after Operation False Dawn, kept as relayed. Evidence."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, front-door, false-dawn, custodian-lab]
related:
  - research
  - research/operation-front-door-2026-12
  - research/operation-front-door-2026-12/source-recovery
---

# Operation Front Door: the Custodian Lab handover after False Dawn

*Research evidence. The Custodian Lab dispatcher's complete correction
report, uploaded by the Captain as `custodian-lab-false-dawn-handover-2026-12-17.md`
and relayed by the Cloud Kitty Root Dispatcher to the session that prepared
this page, marked "SOURCE DOCUMENT 2 of 2 ... Treat it as a source record.
Its setup-script excerpts are Lab-specific; the label legend is the Lab's."
The Dispatcher abbreviated section 3.2 and summarised the script of
section 3.3 in the relay, and said so; the rest is the relayed text. Only
heading levels and two HTML entities were adjusted, and the standing
orientation of section 4 is set as a quotation so that its own heading does
not enter this page's outline. It describes another
environment. Nothing in it is taken here to apply to Cloud Kitty without
the comparison on the [findings page](../README.md).*

---

## Custodian Lab handover: corrective environment and operating work after Operation False Dawn

**From:** Custodian Lab dispatcher
**For:** Cloud Kitty dispatcher and K4::Navigator, relayed by the Captain
**Date:** 17 December 2026 (work done about 18:50–19:45 UTC)
**Standing:**
- A record of what the Lab changed and observed, and a portable description of how to provision it.
- Not a new commission. Not a bootstrap implementation, and not a proposal for Operation Front Door. The Captain and K4 hold Front Door.
- Nothing here asserts that False Dawn's findings apply to Cloud Kitty.

**How to read the labels:** [Observed] seen directly in a command result, a session's own report or a transcript. [Documented] stated in existing guidance or release material. [Configured] what the Lab has set up. [Assumption] environment-specific, not established elsewhere. [Open] not resolved.

Sections 2, 5 and 6 are **general engineering arrangements**. Section 3 and the boxed items marked *Lab-specific* are **Custodian Lab configuration**. Treat them as one worked example, not as a template to copy.

### 1. Why the changes were made

**False Dawn's finding, for this environment only:** the sessions it examined did not use the released RC9 as their operating instrument. None ran a Mission or a governed Op. The dispatcher's commissions never asked for one, and prescribed "ordinary topic branches and PRs".

**What the follow-up squad found.** The Lab's own four-lens research squad established that most of the needed guidance already existed but did not reach sessions. [Observed]
- **The hooks were never installed.** RC9 ships `spec-kitty session-start` and `session-stop` for Claude Code hooks, but they were installed nowhere. Core deliberately commits no `.claude/` hooks.
- **The orientation was phrase-triggered.** The repository orientation block fires on phrases such as "hey spec kitty", not on the shape of the work.
- **The dispatcher procedure was never loaded.** The dispatcher's own procedure (`cloud-session-dispatch`, open-packs internal tier) was never used.
- **Access to Wayfinder was gated per session**, and sessions did not know to attach it.
- **Specific commissions overrode generic rules.** Where a standing rule and a specific commission conflicted, the commission won.

**The principle we applied** [Configured, approved by the Captain]. The environment carries the **standing way of working** once, for every session, including sessions the dispatcher did not commission. Each commission carries only what is **specific to the undertaking**: purpose, the guarantee at stake, the unit of work, the research that comes first, boundaries and authority, and Wayfinder starting points. Standing rules are bound by reference and never retyped. Retyped rules drift when relayed.

**Stable instrument versus evolving product** (the Captain's ruling):
- The released RC9 CLI, whose doctrine is vendored in the release, is the operating instrument.
- Development checkouts are products under change. The Lab does not bump development-line pins or restore internal-pack loading just to make operational guidance reachable.
- Where RC9 does not vendor a piece of guidance, sessions read it at its authoritative source.

**Where this sits relative to Front Door.** These are interim, environment-level arrangements, built only from existing capabilities: RC9's hooks, a user-level `CLAUDE.md`, the vendored doctrine and the existing procedures. They neither anticipate nor compete with the native orientation capability Front Door is investigating, and would be superseded or simplified by it.

### 2. General arrangements (portable)

1. **Provision the released instrument separately from development builds.** Install the released CLI as a tool on PATH. A repository's `.venv` or `uv run spec-kitty` is the product under test, never the instrument. Do not offer an editable development install as a "recovery" route for the instrument.
2. **Install RC9's own orientation hooks at user scope, not in repositories.** User scope reaches every repository without a committed file and without editing team settings. The hooks must never fail a session.
3. **Keep a short standing orientation at user scope.** It points to authoritative material and does not copy it. It states: which instrument to use; choosing the unit of work, whatever the wording of the request; how to load profiles and doctrine; research before substantial design; Wayfinder's purpose; purpose before proxy; commissioning expectations.
4. **Do not rely on an activation phrase.** Unit selection follows the work's shape (RC9 `DIRECTIVE_053` and `tactic:op-or-mission-selection`), not a greeting.
5. **Split responsibilities between environment and commission:** the environment establishes how we work; commissions supply purpose, authority and context; neither substitutes for the other.
6. **Verify by behaviour.** Use a genuinely fresh session given a neutral, real request. Checking that configuration files exist is not verification.

### 3. Provisioning: how the Lab did it

#### 3.1 Prerequisites and assumptions
- [Assumption] Platform: Claude Code cloud sessions, with a per-environment setup script that runs as root when a container is built fresh, and not on resume. Limit of 100 lines, each at most 200 bytes. The script starts in the directory that holds the repository checkouts.
- [Assumption] Network: the allowlist includes `open-kitty.github.io` (the release index), `github.com`, `objects.githubusercontent.com` and `release-assets.githubusercontent.com`, with package managers allowed.
- [Assumption] Python and uv: `uv` is installed or installable, and `python3` is present.
- [Documented] Distribution: internal packages are distributed through GitHub Releases and the index `https://open-kitty.github.io/spec-kitty/simple/`, not PyPI. PyPI's `spec-kitty-cli` carries other lines (4.1.5, 4.2.0a1) and no 4.0.0rc9.

#### 3.2 Released RC9 installation and path resolution
(Lab setup excerpt, abbreviated by the Dispatcher; Cloud Kitty runs an equivalent: uv tool install from the index, falling back to a pip venv at /opt/spec-kitty-cli linked at /usr/local/bin/spec-kitty.)
- [Observed] uv can fail. In the Lab, the uv route can fail when `open-kitty/spec-kitty` is attached to the session: the GitHub proxy answers uv's HEAD probe of the release asset with 401.
- [Observed] The pip fallback then installs RC9 into `/opt/spec-kitty-cli` and links it at `/usr/local/bin/spec-kitty`. A uv success puts it at `/root/.local/bin/spec-kitty` instead.
- [Configured] Never hard-code the path. Always refer to the released `spec-kitty` on PATH, and check `spec-kitty --version` (expect `spec-kitty-cli version 4.0.0rc9`). The hooks prefer `/root/.local/bin` and fall back to `command -v spec-kitty`.
- [Configured] A failed install does not stop the container. A session therefore has to check the version before relying on the CLI.

#### 3.3 Orientation and hooks (Lab-specific wording; portable mechanism)
The setup step, idempotently: removes any earlier copy of the orientation block; appends the current block to `~/.claude/CLAUDE.md`, leaving other content intact; merges the `SessionStart` and `Stop` hooks (`spec-kitty session-start` / `session-stop`, wrapped so they never fail) into `~/.claude/settings.json`, keeping unrelated hooks.

What the hooks do: in a Kitty project, SessionStart prints RC9's orientation (version, project health, Mission vs dispatch) and lists open Ops [Observed]; Stop prints a reminder to close open Ops [Observed]; in a non-project directory or uninitialised repository they print nothing [Observed]; in a repository RC9 refuses (e.g. open-packs at 3.2.5) `session-stop` would exit 1, and the wrapper swallows it [Observed].

> Lab-specific: the "Coordinating sessions" line naming the Lab's dispatcher procedure source; the 4.0.0rc9 version; the repository names. The mechanism (user-scope file, markers, idempotent merge, a hook that cannot fail) is the general part.

#### 3.4 How it was tested before saving [Observed]
The whole script ran in a live Lab container with exit 0; the orientation step was re-run and stayed idempotent; the stored hook commands were run in Core, in an RC9-refused repository and in a non-project directory; the environment edit was approved on the Captain's card.

### 4. The standing orientation (verbatim, as installed in the Lab)

> **How we work here (Custodian Lab standing orientation)**
> - **Instrument**: run governance through the released `spec-kitty` on PATH (4.0.0rc9, vendored doctrine; check `spec-kitty --version`). A repo's `.venv`/`uv run spec-kitty` is the product under test.
> - **Choose the unit first**, whatever the request's wording (RC9 `DIRECTIVE_053`, `tactic:op-or-mission-selection`). Use the unit your brief names; otherwise choose one and say which.
>   - **Mission**: the work needs a spec or plan, work packages, a specified review gate, several sittings or a hand-over. `spec-kitty specify`, then `spec-kitty next`. An ordinary PR review does not, on its own, make a change Mission-sized.
>   - **Op**: a one-off question, review, advice, read-only investigation or small fix. `spec-kitty dispatch "<request>" [--profile <id>]` on a topic branch (refused on `main`). Commit `kitty-ops/<id>.jsonl` with the work (if you may not push, keep it local and say so); close it: `spec-kitty profile-invocation complete --invocation-id <id> --outcome <...>`.
>   - **Ad hoc**: only for work outside Spec Kitty governance; say so. Each repository's own governance and review rules still apply.
> - **Guidance**: `spec-kitty profiles list`, `agent profile show <id>`, and `charter context --action <a> --profile <id>` or `--include procedure|tactic|directive:<id>`. For doctrine RC9 does not vendor (for example the dispatcher and runner procedures), read the source in `open-kitty/open-packs` `packs/`. Attach it read-only with `add_repo` if it is absent.
> - **Research before substantial design**: a profile-loaded squad (`procedure:adversarial-squad-deployment`), distinct lenses incl. an opposed one; check findings first-hand.
> - **Wayfinder** (`open-kitty/wayfinder`; attach it read-only if absent) holds the Kitty ecosystem's shared architectural knowledge: accepted decisions (`docs/adr`), responsibilities and boundaries, research and evidence (`docs/research`), the rationale behind decisions (including rejected alternatives and open questions), terminology and lessons. Consult it before architectural work and before proposing any accommodation. Don't infer intended architecture from the incumbent implementation; explore beyond given starting points. Return consequential findings, open questions and proposed decisions through its contribution practice (a draft PR to `docs/research/`). Label statements as observation, interpretation, hypothesis, proposal or decision; research is not authority. Extend, don't duplicate. Cite `<repo> ADR-NNNN`. Wayfinder = what we understand and intend; Charter and Open Packs = how we work; Spec Kitty Core = the instrument that runs the work.
> - **Purpose before proxy**: keep the guarantee, not a suggested mechanism; ask first whether the generating constraint should exist at all. Challenge a brief that does not fit. Bring blockers back as constraint questions (scenario, intent, guarantees, owners, consequences), not as patches.
> - **Coordinating sessions**: apply `cloud-session-dispatch` (open-packs `packs/internal/procedures/`); consult Wayfinder before commissioning design. One session per objective. Each commission gives purpose and guarantee, unit, research first, boundaries and authority, Wayfinder starting points, and invites challenge. Report outcomes read back, not CI colour.

### 5. Persistent working practices (dispatcher; approved by the Captain)

1. Apply the existing dispatcher procedure for every commission (`cloud-session-dispatch`): read the governing record in full; check for collisions, with at most three runners with open PRs per repository and never two on one file family; settle conventions before dispatching; bind doctrine by reference.
2. Name the unit of work in every commission (`DIRECTIVE_053`): a Mission, a governed Op or ad hoc, giving the reason in each case. An ordinary PR review does not by itself make a change Mission-sized. Use the CLI's supported branch conventions.
3. Architectural commissions use Wayfinder's commission form: the intent and the guarantee at stake; the established direction, citing Accepted ADRs by repository and number; the research foundations not to repeat; boundaries and authority; Wayfinder starting points, which sessions are encouraged to explore beyond. Each also invites challenge of the brief. A commission is not a substitute for architectural context.
4. Research before substantial design. Run a profile-loaded squad (`procedure:adversarial-squad-deployment`): distinct lenses, one of them opposed; structured findings, each one dispositioned; first-hand checks before any ruling; it is not a gate. Consequential findings go back to Wayfinder through its contribution practice.
5. Blockers become questions, not tasks: restate the blocker as scenario, intent, guarantees, owners and consequences; test whether the generating constraint should exist at all (purpose before proxy); check ownership against Wayfinder ADR-0007 ("consuming or distributing is not owning"); then escalate with the findings consolidated, why the decision is reserved, the alternatives and a recommendation.
6. One session per coherent objective. Never split an objective into isolated unblock tasks.
7. Report outcomes, not proxies. Never relay "ready" or "green" without reading it back yourself. State what remains unverified.
8. Use the instrument yourself. The dispatcher opens governed Ops for its own units in an owned linked checkout on a topic branch, because `dispatch` refuses protected `main`, and closes them with the true outcome.
9. No access proxy. When a session's own permission check refuses an action, report the refusal. Act only on the operator's specific instruction.
10. Stable instrument. Consult RC9's vendored doctrine for operations. Treat development checkouts' packs as material under change, not as guidance.

**Persistence** [Configured]. The orientation in section 4 also serves as the dispatcher's durable working instruction. The setup script writes it into `~/.claude/CLAUDE.md`, so it survives session replacement, context compaction and container rebuilds.

### 6. Fresh-session verification

#### 6.1 Method [Observed]
A new session on the updated environment was given a real, read-only architectural question: where the dispatcher and runner doctrine should live. The prompt was neutral. It did not mention Spec Kitty, Ops, Missions, squads or Wayfinder. I read its transcript and asked it factual follow-ups. A second new session, which documented the arrangement in Wayfinder, reported independently on the same points.

#### 6.2 Results
- Orientation received without prompting: **Yes.** Both parts present; the session quoted "## How we work here (Custodian Lab standing orientation)" and the hook output "**Spec Kitty v4.0.0rc9** - project: spec-kitty (healthy)" with the open-Ops warning.
- Released CLI used: **Yes:** `spec-kitty-cli version 4.0.0rc9`, at `/usr/local/bin/spec-kitty` (the pip fallback).
- Guidance and architectural context reached: **Yes, unprompted.** It attached open-packs and Wayfinder, and read Wayfinder ADR-0007 and the Rosetta and Native Kitty research first-hand before recommending.
- Instrument kept distinct from product: **Yes.**
- Unit selection: **Partial.** It chose explicitly and gave reasons, but treated a read-only investigation as ad hoc rather than an Op.
- Research squads and profile loading: **Not exercised.**

#### 6.3 Defects found and corrected [Observed → Configured]
1. The CLI path was wrong after the pip fallback: the first orientation named `/root/.local/bin/spec-kitty`; in both fresh containers uv had failed and RC9 was at `/usr/local/bin/spec-kitty`. The hooks were unaffected (they fall back to `command -v`). Corrected to "the released `spec-kitty` on PATH … check `spec-kitty --version`".
2. Ops were skipped for read-only work: the session judged an Op disproportionate for a read-only investigation whose brief forbade pushing. Corrected in the orientation ("read-only investigation" listed under Op; "if you may not push, keep it local and say so") and in dispatcher practice. Both corrections are saved; [Open] unproven until the next freshly built container.

#### 6.4 Other observations [Observed]
- `session-start` prints nothing in a repository without `.kittify/`.
- `spec-kitty dispatch` opens an Op even in a repository without `.kittify/`, and creates `.kittify/` and `kitty-ops/` there. The Wayfinder session tested this in a scratch clone and pushed nothing. Whether Wayfinder may keep `kitty-ops/` is an open question for the Architect.

### 7. Remaining limitations and environment-specific assumptions
- [Assumption] The Lab's container and setup model may differ from Cloud Kitty's. Compare Cloud Kitty's installed and released instruments before adopting anything.
- [Observed] RC9 refuses repositories last upgraded by an older line: open-packs at 3.2.5, spec-kitty-orchestrator at 2.0.1, spec-kitty-analyzer at rc5. `session-start` still reports them "(healthy)". Sessions there work ad hoc under the repository's own practice until upgraded. Core `main` is stamped by the development line, so RC9's `upgrade` refuses there, but `dispatch` works.
- [Observed] Op records are committed on the checkout's branch, and `dispatch` refuses protected `main`. A coordinator with no repository of its own uses an owned linked checkout. [Open] Where coordinator and cross-repository Op records should be published.
- [Open] Dispatcher and runner doctrine is not vendored in RC9. It lives in open-packs `packs/internal/`, which Core is ceasing to load (#8331). The Captain has ruled that it moves to its own entry in the new Open Packs structure. Until then, sessions read it by path. A fresh session recommended an opt-in org pack with ids and text preserved. That recommendation, and two shared dependencies (`mission-wrap-up-sequence`, `NO_FULL_HEAVY_SUITES_IN_MISSION`), are with the Captain.
- [Observed] The Stop hook repeats the open-Ops reminder every turn in a repository with stale open Ops; Core `main` currently has two that are not the Lab's.
- [Open] Not yet observed in practice: a fresh session dispatching a research squad and loading specialist profiles, and the corrected orientation in a newly built container.
- [Open] Unresolved contradictions left to the Captain: review independence (Core requires a separate session, Charter allows in-session subagent review); commit-attribution wording.
- [Configured] Follow-on work in the Lab: bootstrap documentation (the Core how-to and Wayfinder #70, rationale and arrangement); obsolete-reference fixes in Events, Charter and open-packs (org rename, unreadable planning-repo references, the editable development install, and the open-packs PyPI fallback that could install the wrong product line); Core's fixes deferred under its WIP limit. None of these is a bootstrap implementation or Front Door work.

(The Lab notes its sections 3.2–3.4 excerpts were copied byte-for-byte from its live setup script, sha256 65f75be641b070057aac395f469e365fe8c925ece958b78b21cf44beed0228f2. The Dispatcher abbreviated section 3.2 and summarised 3.3's script in this relay; the rest is verbatim.)
