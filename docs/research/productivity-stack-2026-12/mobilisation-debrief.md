---
title: "Productivity stack mobilisation debrief"
description: "The dispatching session's debrief of 2026-12-12 on the productivity stack's mobilisation: sessions, baselines, findings and referred decisions. Kept as written."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, productivity-stack, charter, open-packs, historical-record]
related:
  - research
  - research/productivity-stack-2026-12
  - research/productivity-stack-2026-12/executive-debrief
---

# Wayfinder productivity stack — mobilisation debrief

> [!WARNING]
> **Historical research record, kept as written. Not guidance and not a
> decision.** The dispatching session's debrief to [the Architect's
> delegate], for the Architect, on the mobilisation of the productivity
> stack, 12 December 2026. Its findings are the sessions' observations,
> interpretations and recommendations, labelled as such; every finding
> comes from a session the dispatcher started, and their agreement is not
> independent corroboration (its own caveat). Statements about
> repositories are reports as of that date. Copied from the dispatching
> session's working branch (wayfinder `claude/confident-sagan-5q30br` at
> `bfcd55e`, `dispatch/debrief-[designation]-2026-12-12.md`); designations of
> agents, sessions and roles are replaced by neutral phrases in square
> brackets, and model names and session identifiers are withheld the same
> way; file names in cited paths are treated the same way, as for earlier records ([pull
> request #8](https://github.com/spec-kitty/wayfinder/pull/8#issuecomment-7492597079)).
> The text is otherwise unchanged.

**To:** [the Architect's delegate], for the Architect
**From:** [the dispatching session] ([a session identifier])
**Date:** 2026-12-12
**Status:** mobilisation complete (4 of 4 specialist sessions finished); follow-on engineering under way.

## How to read this debrief

This debrief keeps five kinds of statement apart, and labels each one:

- **Observed:** a fact a session established.
- **Interpretation:** a session's reading of a fact.
- **Recommendation:** a session's or the dispatcher's advice.
- **Steer:** an instruction from the Architect.
- **Decision:** a ruling by the Architect.

Nothing here has been approved unless it is under *Decisions and steers by the Architect*.

**Independence caveat:**
- All specialist sessions were started by the dispatcher, from briefs the dispatcher wrote.
- Their agreement with each other is **not** independent corroboration.
- Several findings were relayed between sessions. Relayed material is cited as such and was not verified again.

---

## 1. Decisions and steers by the Architect

| # | Kind | Content | Where given |
|---|---|---|---|
| A1 | Steer | Mobilise the productivity stack. Start four specialist sessions: [the design session] ([a model], effort medium), Doc Kitty triage, Charter service triage, Open-Packs content review. Commission research, triage and design preparation only. Production changes and consequential architectural decisions need their own authorisation. Use the landed Wayfinder reference as the baseline. Do not interfere with the Legacy and Decalcification work. | Mobilisation brief, "Architect, via [the Architect's delegate]", 2026-12-12 |
| A2 | **Decision** | **Doc Kitty is a general-purpose documentation toolkit.** This settles Doc Kitty triage decision (c), and it scopes about 30 portal-style issues. | Architect, in the dispatcher session, 2026-12-12 |
| A3 | Steer (authorisation) | Dispatch a landing session for doc-kitty PR #462. | Same |
| A4 | Steer (authorisation) | Check whether the Wayfinder doc-site's needs are already tracked in doc-kitty. Where they are not, have the triage session create the issues and report back. Then launch semi-automatic sessions to implement the missing features. | Same |
| A5 | Steer | These features are part of the **doc-kitty 0.8.0 release set**. The release waits for them. | Same |

## 2. Sessions

| Session | ID | Model / effort | State |
|---|---|---|---|
| [the design session] | [a session identifier] | [a model] / medium | Complete |
| TRIAGE::Doc Kitty | [a session identifier] | [a model] / default | Complete; now on the A4 issue check |
| TRIAGE::Charter service | [a session identifier] | [a model] / default | Complete |
| REVIEW::Open-Packs content | [a session identifier] | [a model] / default | Complete |
| LANDER::doc-kitty PR #462 | [a session identifier] | [a model] / default | Running (A3) |

**Baselines:**

| Repository | Commit |
|---|---|
| wayfinder | `5722e8f` (includes First Assembly) |
| spec-kitty-charter | `914d0e6` |
| spec-kitty-open-packs | `f3349a7` |
| doc-kitty | `1acc49f` |
| spec-kitty (core) | `c38b45f` |
| released Charter service | `v0.1.0-rc.3` |

**Records.** Each was pushed to its own branch, with no PR and no merge.

| Record | Branch @ commit | Path |
|---|---|---|
| [the design session] design preparation | wayfinder `claude/wayfarer-charter-openpacks` @ `5fd285d`, plus page 4 | `docs/research/wayfarer-charter-open-packs/` (pages 1–4) |
| Charter service triage | charter `claude/charter-service-triage` @ `afec6f7` | `docs/plans/engineering-notes/charter-service-triage-2026-12-12.md` |
| Open-Packs content review | open-packs `claude/open-packs-content-review` @ `901c5c3` | `docs/research/open-packs-content-review-2026-12.md` |
| Doc Kitty triage | doc-kitty `claude/doc-kitty-triage` @ `e9e10fa` | `research/2026-12-12-doc-kitty-triage/README.md` |

**Access limits:**
- [the design session] and the Doc Kitty triage had read-only clones of the other repositories and no access to their issue trackers.
- The Doc Kitty triage could not run its tests locally, so it relied on CI results.
- [the design session] did not read most of Charter's ADRs, its Java sources or either issue tracker.

**Guidance conflicts:** no session found a material conflict between [the design session] guidance and repository guidance. Two points were noted, and neither was resolved:
- core and open-packs `AGENTS.md` require `spec-kitty dispatch` for certain triggers, while OCDD says "no prescribed workflow". These are different repositories and different triggers, so no choice was needed in practice.
- Charter `AGENTS.md` says "no 'core first' ordering". [the design session] reads this as being about data shapes inside Charter, not about operational authority.

---

## 3. Findings

### 3.1 Charter service (triage)

**Observed:**
- The rc.3 build runs on its own: it uses a loopback address and a bearer token, and returns errors as `problem+json`.
- All 79 operations are built, according to the First Light research. The offering is empty until Open-Packs supplies content.
- Tests at `914d0e6`: 4,753 tests in `:kernel`, `:activations` and `:pack-validation`, with no failures and one skipped. Not run: `verifyAll`, the other modules, the scenarios, the round trip and macOS.
- Delivery has stalled. No service code has changed since 2026-11-28. Milestones M1 and M2 have not started. Planning decisions O1, O4 and O6 have no ruling, and the fallback date for the rc.4 gate (O2, 12-08) has passed.
- Core does not use the service (`CHARTER_SERVICE launchable=False`). Core's roadmap of 12-10 moves the integration to 5.0.
  - Core's Python activation ledger is the only owner of activation in practice.
  - Charter ADR-0084's authority is therefore intended, not operational. This is consistent with Wayfinder ADR-0006 §3.
- Pins are not honoured: they are silently dropped into `droppedPins`. The outdated notice has not been built. A fingerprint cannot be resolved back to its content.
- **Force:** `enforcement` exists only in the Directive body. It is not part of the answer the service returns and has no effect on resolution.
  - `required` means "must be in force" and `locked` means "cannot be relaxed". Neither tells the user whether an item binds or advises.
- **Applicability:** the only structured filter is `applies_to_languages`. The `when` and `reason` fields on edges are free text that the service never evaluates.
- **Resolution:**
  - A required item is in force even when the allow list omits it.
  - A cascade turns a `suggests` link into a binding `selected`.
  - An unmet `requires` is silent.
  - An activation that names no packs includes every configured pack.

**Priorities set by the triage:**

| Priority | Items |
|---|---|
| P1 | T1, rule O1 and O4, then dispatch M1. T2, #701: the Gradle wrapper has no `distributionSha256Sum` and the `npx` tools are unpinned, against PROJECT_002; HIGH, and the Gradle half is a one-line fix. T3, possible defect: two org packs whose ids collide make reads answer 500 with an empty body; reproduce before filing. T4/T5, out-of-date docs: the glossary "Active charter", journeys 01 and 09 and open question 35 contradict ADR-0084 and ADR-0085, and the README still says "bootstrap". |
| P2 | Rulings: revision uptake, the relation-semantics policy OP-1 (needed before M5), per-person deployment (O6), combination rules and the "nothing selected" default, and the rc.4 gate (O2). |
| P3 | Consumer gaps found by First Light A1. Batch text (G12) comes first. |
| P4 | Hygiene: milestones and labels that predate the deferral to 5.0, core issues #332–#343 filed in this repository, #702 (the core CLI rejects Charter's canonical pack schema), small bugs and stale branches. |

### 3.2 Open-Packs content (review)

**Observed** (evidence at `f3349a7`):

- **Force is over-declared.**
  - 47 of 63 directives are `required`, by the reviewer's count. [the design session] counted 50 independently; the difference is not reconciled and is probably a matter of scope.
  - 24 of the 25 required foundation directives list no `explicit_allowances`.
  - Preferences and personas ship as obligations: DIRECTIVE_039 "Lynn Cole", CAVE_001 (a voice preference), 046 (rebase) and 033 (which bans a mechanism rather than protecting a guarantee).
  - DIRECTIVE_032 (stop and confirm every domain term) and DIRECTIVE_028 (requires a compliance file) run against DIRECTIVE_056.
  - DIRECTIVE_052 is labelled advisory but calls deviations "non-compliant" twice.
- **Activation is treated as applicability.**
  - The `default` preset puts every built-in artefact in force, including the persona-scoped DIRECTIVE_039 and the product-family DIRECTIVE_055.
  - `minimal` activates 028 but not 056 (which claims to prevail), 050 or 051.
- **The most important contradiction:** `foundation/missions/software-dev/steps/tasks.prompt.md:342` and its template say tests are optional. That contradicts DIRECTIVE_034, which is required at implement and review. Review guidelines also send rejected work to `planned`, while the prompt and the lifecycle send it to `in_progress`.
- **Residue that DIRECTIVE_056 rules out:**
  - coverage treated as a target (80%, 85%, "full");
  - mutation kills required as "must";
  - test-driven development stated as dogma;
  - assertions on mock interactions classed `breaking`, which contradicts DIRECTIVE_054.
- **Ceremony used as a proxy for quality:**
  - the review step uses a pass/fail table of about 15 items for each work package;
  - "if any WP is over 700 lines: STOP";
  - QA_001 cites a step that does not exist.
- **One rule, many copies:** DIRECTIVE_051 is paraphrased about 40 times across 9 profiles and 7 mission files. Change scope is covered by 7 artefacts plus a directive that reconciles them. Overlapping groups: 040/043/052 and 001/031.
- **Context:** 71 of the 279 foundation files are specific to the Spec Kitty workflow. Doctrine for a minutes pipeline sits in the general writing pack.
- **Worth keeping:** DIRECTIVE_056, 054, 050, 051, 018/048, 041, 053 and DISCIPLINED_REFACTORING.

**Interpretation, about the format rather than the content.** The probable root cause is that the pack format has no carrier for several things:

- **Force:** only directives can carry it, so advisory text hardens into gates through its wording.
- **Preference:** there is no way to mark one, which matches the gap in Wayfinder's `terms-and-boundaries`.
- **Applicability:** there is no field for it, so "select when…" conditions are never applied.
- **Allowances:** a `required` directive does not have to list any.
- **Remedy:** anti-patterns have no field for one; 131 of 265 have no `good_example`.

DIRECTIVE_056's "prevails" clause bridges the contradictions but leaves the contradicting text in place.

### 3.3 Doc Kitty (triage)

**Observed:**

- **State of the repository**
  - `main` is healthy (nightly CI green) but stalled: nothing has merged since 11-24.
  - Three draft feature PRs total about 27,000 lines.
  - #459 and the work for #403 are blocked by core `consolidate` defects #7854 and #7881. Those belong to the Legacy environment and were left alone.
- **Release:** the last release is 0.7.1 (11-11), and its consumers are still on it. Thirteen changelog fragments are unreleased.
- **The backlog of 144 open issues is inflated:**
  - about 19 are covered by open PRs;
  - #421 is already done;
  - #296 and #460 are duplicates, and part of #449 shares their cause;
  - #442–#444 are questions for legal counsel;
  - #104, #148 and #384 are parked by their own terms;
  - about 35 are small review follow-ups.
- **Defects that affect authors:**
  - #295: a consumer's `starlight.head` drops the toolkit's head entries;
  - #299: `AGENTS.md` lists sections that do not exist;
  - #369/#370: Mermaid in dark mode; a fix reportedly exists on a mission branch but has no PR;
  - #407: the roadmap is out of date.
- **Wayfinder needs with no Doc Kitty issue at the time of triage:**
  - an ADR-index command (Wayfinder currently calls the script by its path);
  - a check that a page marked `active` also carries `verified` (a gap recorded in Wayfinder ADR-0001);
  - a recorded decision on package visibility;
  - a pack that encodes the Doc Kitty convention (charter-trial gap G-3).

**Tensions raised:**

| Item | Content | Status |
|---|---|---|
| (a) | Doc Kitty's `_meta/charter.yaml` "documentation charter" collides with Wayfinder's Charter capability (ADR-0006). [the design session] notes it is a fifth sense of "charter". | Open; terminology drift for the curator |
| (b) | The Missions and Ops epic (ADR-0082, #345) builds on legacy core mission semantics. The triage recommends holding the build slices, which are all P3. | Open |
| (c) | — | **Decided, A2** |

Further smaller decisions (D4–D9) are in §7 of the triage record. They include landing without `consolidate` and the navigation groups in #463.

### 3.4 [the design session]: Charter and Open-Packs against the Wayfinder reference

**Observed:** Charter and Open-Packs already realise much of "establishing what applies":
- an answer that does not depend on the performer;
- source, level and reason recorded for each item;
- a revision and fingerprint;
- tensions surfaced;
- the rendered prompt kept apart from the neutral answer.

**Four requirements of the reference have no carrier:**
1. The question has to name a recipe: the read is keyed on activation, mission type and action. The reference says a mission type is not a prerequisite.
2. Force does not reach the answer.
3. "Selected" and "in force" are written in one step, with no actor or basis recorded.
4. The revision the reference names cannot be retrieved after an update.

**Interpretation:** none of these needs replacing. Each is an addition to the 0.x contract or a recalibration of content.

**Alternatives.** Ten design questions, combined into three routes:

| Route | Name |
|---|---|
| A | Sharpen in place |
| B | Answer-first: the neutral answer is the semantic contract that both components serve |
| C | Catalogue-first |

**Recommendation (advice only):** take B as the direction, taking first the cheap A and C steps that B would not undo.

**Effect of the other sessions' findings:**
- Both reviews independently found no carrier for applicability or for preference. That favours the fuller options Q-1b and Q-7b over their cheaper neighbours.
- The count of 71 workflow-specific foundation files weakens [the design session]'s judgement that dividing the foundation pack is premature. The judgement is not withdrawn, and the count was not checked again.

**Interpretation for the Architect to confirm.** Two of the conflicts the Charter triage reported may be narrower than first reported:

- **Revision uptake.**
  - Charter ADR-0085 ("live by default, pin as operator choice") and Wayfinder's candidate agree on paper.
  - The real gap is that the service as built drops pins silently.
  - Neither side yet has uptake "at a boundary".
- **Combination.**
  - Layering with locks is one valid realisation.
  - The only real difference is "nothing selected ⇒ everything applies". That is an open policy point already on Wayfinder's list of open decisions, not a conflict.

---

## 4. Decisions referred to the Architect

This is the consolidated list: [the design session]'s decisions merged with the Charter triage's §5. It is ordered by what each decision blocks. Full decision support (question, evidence, alternatives, recommendation) is on [the design session]'s pages 3 and 4.

| # | Decision | Ref | Blocks |
|---|---|---|---|
| 1 | What the "intended Charter contract" is (technical or semantic, per ADR-0006), and who settles Charter's meanings | D-A / triage 5.7 | First integration; what 1.0 commits to. Also decides who owns the other questions |
| 2 | Whether standalone use is an intended arrangement: ADR-0011 (a per-worktree daemon started by core) against "usable on its own" | D-J / 5.5 / O6 | Charter M1 and M2 |
| 3 | The first Charter content outside software (undertaking pack, A2) and the first consumer (A1, D-14). [the design session] recommends providing A2 as a deliberate first non-software case | D-G | M4 and M6 |
| 4 | Where force comes from (the author's intent or the adopter's force), and that a suggestion is not a selection | D-C / 5.4 | Carrying force in answers; the direction of the Open-Packs recalibration |
| 5 | Whether a recipe may be the required address for "what applies" | D-B | A first consumer that is not a mission |
| 6 | Selected against in force, and whose decision each is | D-F / 5.9 | Not blocking for a single user |
| 7 | Revision uptake (see the narrowed reading in §3.4) | D-I / 5.2 | Not blocking |
| 8 | Which contexts Charter combines, and what applies when nothing is selected | D-E / 5.3 | Not blocking |
| 9 | Whether an item may declare its own precedence, as DIRECTIVE_056's "prevails" does | D-D | Not blocking |
| 10 | Which is the centre: the service, the answer or the catalogue | D-H | Orders the rest |
| 11 | Charter delivery gates O1, O2 (rc.4, past its fallback date) and O4 | triage T1/T10 | Charter delivery (M1) |
| 12 | Doc Kitty (a) the "charter" name collision; (b) hold the Missions and Ops build | Doc Kitty triage | Not blocking |

**Not for decision now:**
- the reconstruction mechanism (the Architect has said not to choose it prematurely);
- the delivery boundary (left to experiment).

---

## 5. Bounded engineering work awaiting authorisation

Each item below is independent of the decisions in §4.

| # | Work | Status |
|---|---|---|
| E1 | Land doc-kitty #462, then cut 0.8.0 | **Authorised (A3, A5).** Landing is under way; the release waits for the A4 features |
| E2 | Charter #701: Gradle `distributionSha256Sum` and pinned `npx` tools | Awaiting authorisation |
| E3 | Charter docs drift (T4/T5) | Awaiting authorisation |
| E4 | Reproduce Charter T3 (colliding pack ids give 500) and file it | Awaiting authorisation |
| E5 | Open-Packs: resolve the contradiction between "tests optional" and DIRECTIVE_034 | Awaiting authorisation |
| E6 | Wayfinder: `strategic-direction.md` and `charter-integration-dependencies.md` still describe Charter ADR-0033 | Referred to the Wayfinder curator |
| E7 | Charter and Open-Packs pin each other at untagged commits behind both heads (open-packs → charter `acb4b140`; charter → open-packs `1692a3b1`). Agree a released pair | Awaiting authorisation |

## 6. Work in flight

- **Lander #462** ([a session identifier])
  - Observed: head `b1f31eb`, 0 commits behind `main`, mergeable, all 10 checks green. 38 commits, 119 files, +8,250 lines. Already reviewed four times by [a reviewer agent].
  - Plan: land as it is, with a fresh second-opinion review, the docs and fragment gates checked, the PR body refreshed, and the PR marked ready. **It will not merge or release; the operator merges.**
  - Caveat: the second-opinion reviewer is an agent of the same model family as the author and earlier reviewers. Its independence will be stated when it reports.
- **Doc Kitty triage, under A4:** checking which of the four Wayfinder needs are already tracked, creating issues tagged for 0.8.0 for those that are not, and preparing implementation briefs. It may create issues and edit nothing else. It will also judge whether the convention pack belongs in doc-kitty or Open-Packs.
- **Next (A4):** semi-automatic implementation sessions, one for each missing feature. They will open draft PRs, and the operator merges. Package visibility is a decision, not a feature, so it will be referred rather than implemented.

## 7. Requests to [the Architect's delegate]

1. Review the consolidated decision list (§4) independently. This is the main gap in assurance, because every finding comes from sessions the dispatcher started.
2. Challenge, in particular, [the design session]'s narrowed readings of revision uptake and combination (§3.4), and its recommendation of route B.
3. Advise the Architect on E2–E7.
