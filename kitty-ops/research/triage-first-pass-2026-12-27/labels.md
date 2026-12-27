# Cross-repo label and type consistency: proposal, 27 Dec 2026 (read-only)

Prepared by planner-priti, Wayfinder Op `01MAV5Q3G7166B698032EGYHTC`. I changed nothing on GitHub. This is a proposal only.

**Sources.** Live label sets in `data/<repo>.labels.tsv` and open issues in `data/<repo>.issues.jsonl`, both read on 27 Dec. Canonical texts:
- Core guide `docs/development/how-to/manage-issue-tracker.md` at spec-kitty `0544370f`.
- Charter `docs/development/issue-tracker.md` and `docs/plans/milestones.md` at charter `60e364e`.
- Open Packs styleguide `packs/spec-kitty-internal/styleguides/spec-kitty-tracker-labels.styleguide.yaml` at open-packs `17607db`.
- Wayfinder `docs/operations/repository-governance.md#labels` and the source record `docs/context/operator-answers-2026-12-22-wayfinder-labels.md` at wayfinder `0510168`.

## 0. A scope point to settle first

Core's guide says that **"Core, Charter, Open Packs, Events and Wayfinder share one label taxonomy; `from:*` labels are Core-only"** (Operator ruling of 22 Dec, on #8404). Wayfinder's source record reports the same ruling as covering "all five repositories". **Doc Kitty is not one of the five.** Everything proposed for doc-kitty below therefore assumes the Operator extends the taxonomy to it. **Operator decision needed.**

The guide also says "The taxonomy covers labels only: Charter keeps its own milestone model". Milestone discipline is therefore not shared by ruling either.

## 1. Label families × repositories (live, 27 Dec)

Key: ✔ present and matching · ≈ present but with a different description or meaning · ✘ absent · R retired (deleted) · L legacy, present, do not apply · — not applicable or a local choice

| Family | Core | Charter | Open Packs | Doc Kitty | Events | Wayfinder |
|---|---|---|---|---|---|---|
| Kind labels (`bug`, `enhancement`, `chore`, `type:*`) | R | R (Rule 7) | R | **live**: `bug`, `enhancement`, `chore` | R | R |
| `documentation` | R (use `domain:docs`) | **live** (4 open) | R | **live** (2 open) | **live** (0 open) | R |
| `priority:P0..P3` | ✔ | ✔ | ✔ | ≈ different meanings | ✔ | ✔ |
| `status:triage` / `ready` | ✔ | ✔ | ✔ | ≈ (names a person and the fleet) | ✔ | ✔ |
| `status:blocked` | ✔ | ≈ "Depends on: #n line" | ✔ | ≈ "Needs a decision or a dependency" | ✔ | ✔ |
| `status:deferred` | ✔ body "Reopen when:" | ≈ "a comment names the trigger" | ✔ | ✔ (worded differently) | ✔ | ✔ |
| `status:claimed` | ✘ (banned) | ✘ | **live** | **live** | ✘ | ✘ |
| `triage:*` (6) | ✔ all six | ✔ all six | ≈ all six, shorter text; `needs-revision` = "guessed priority" | **✘ none** | ✔ all six | ✔ four (trimmed by ruling) |
| `home:*` | ✔ 5 | ≈ 3 (no `home:events`) | ≈ 5 (`home:open-packs` for itself) | **✘ none** | ✔ 5 | ✔ 5 |
| `home:doc-kitty` | ✘ | ✘ | ✘ | ✘ | ✘ | ✘ |
| `follow-up` | ✔ | ≈ adds a 21-day expiry | ≈ | **✘** | ✔ | ✔ |
| `duplicate` | ✔ (stock text) | ✔ | ✔ | ✔ | ✔ | R (by ruling) |
| `question`, `help wanted`, `invalid`, `wontfix` | R | R | **live**: `help wanted`, `invalid`, `wontfix` | **live**: all four | **live**: all four | R |
| `good first issue` | ✔ "entry point" | ✘ | ≈ "Good for newcomers" | ≈ stock | ≈ stock | ✘ |
| `feedback-welcome` | ✔ | ✘ | ✔ | ✘ | ✘ | ✘ |
| `epic` / `meta-tracker` | L (63 and 1 open) | ✘ | L `epic` | L `epic` | ✘ | ✘ |
| `domain:*` | ✔ Core code domains | own 4 (`contract`, `service`, `testing`, `values`) | own 7 | **✘** | `domain:events` only (32 open) | — `area:*` instead (by ruling) |
| `legacy:*` | ✔ 3 | ✘ | ✘ | ✘ | ✘ | ✘ |
| Concern (`reliability`, `usability`, `workflow`, `windows`) | ✔ | ✘ | ✘ | ✘ | ✘ | ✘ |
| Classification (`catfooding`, `tidy-up`, `tech-debt`, `design-spike`, `research`) | ✔ | `tidy-up` | ✘ | ✘ | ✘ | ✘ |
| `from:*` (Core-only by ruling) | ✔ 4 | ✘ | ✘ | **live** 10 (`from:ci`, `controller`, `groom`, `implementer`, `merge`, `qa`, `review`, `squad`) | **live**: `from:groom`, `from:squad` (4 open) | ✘ |
| `pr:*` | ✔ 7 | `p0-repro`, `pause-ci` | `p0-repro`, `pause-ci` | `pause-ci` (used by `ci.yml`) | `p0-repro`, `pause-ci` (no description) | ✘ (Wayfinder has no CI gating by label) |
| `release` | ✔ | ✘ | `domain:release` | ✘ | ✘ | — |
| Retired fleet labels (`squad:*`, `ci:green`/`red`, `ready-for-squad`, `needs:implementer`, `stage:*`, `taken-by-human`) | R | R | R | **live** (plus `needs:merger`, `qa:hold`, `severity:*`) | **live** (plus `hold:review`, `base:stale`) | R |
| Repo-local families | — | `slice:A..G`, `mutation-testing` | `charter:head`, `charter:main-red`, `domain:compound-pack` | `track:convergence`, `nightly-smoke` | `p1-decision:*`, `p1:verified`, `mvp`, `goal:live-work-now`, `status:frozen-event-horizon`, `__groom_probe__` | `area:*`, `needs:*` (4), `impact:*` |

Native type coverage of open issues:

| Repo | Untyped |
|---|---|
| Core | 25 / 662 |
| Charter | 12 / 98 |
| Open Packs | 11 / 83 |
| Doc Kitty | 3 / 107 |
| Events | **72 / 85** |
| Wayfinder | 4 / 21 |

Open issues with no milestone:

| Repo | Without a milestone |
|---|---|
| Charter | 17 |
| Open Packs | 17 |
| Doc Kitty | 3 |
| Events | **85 / 85** |
| Wayfinder | 21 / 21 |

## 2. The native-type mapping rule (all repositories)

- **Bug.** The tool or artefact does something wrong against its stated contract or guarantee: a defect, a regression, a false green, a wrong result.
- **Feature.** A new capability or outcome, however it is titled. A capability request worded as a bug is a Feature. Every epic, meaning an issue with native sub-issues, is a Feature.
- **Task.** Everything else: maintenance, chores, docs, release work, research, investigations, questions, and decisions.
  - A pending decision is a Task plus `triage:needs-decision`.
- **Wayfinder's kinds**, by the 22 Dec ruling:
  - proposal and guarantee become Feature;
  - decision, question, maintenance and deviation become Task;
  - the kind stays in the title prefix.
- **Converting a retired kind label:**

  | Retired label | Native type |
  |---|---|
  | `bug` | Bug |
  | `enhancement` | Feature |
  | `chore` | Task |
  | `documentation` | Task (in Core-shaped repos, plus `domain:docs` where it exists) |
  | `question` | Task (plus `triage:needs-decision` if it asks for a call) |

- **Order.** Set the type first, then remove the label. Never leave an issue untyped after its label is removed.

## 3. Proposed changes per target repository

### 3a. Doc Kitty (conditional on §0)

**Retire.** Set the native type first where a kind label is removed.

| Label | Open issues carrying it | Action |
|---|---|---|
| `enhancement` | 12: #486 #483 #482 #481 #478 #477 #476 #475 #461 #458 #447 #409 | Set Feature, remove, delete |
| `bug` | 1: #457 | Set Bug, remove, delete |
| `chore` | 2: #466 #456 | Set Task, remove, delete |
| `documentation` | 2: #466 #407 | Set Task, remove, delete. Doc Kitty has no `domain:docs`; it is a docs toolkit, so a docs label carries no routing |
| `question`, `help wanted`, `invalid`, `wontfix` | 0 | Delete |
| `epic` | 0 | Delete, or keep as L like Core |
| `ci:green`, `ci:red`, `ready-for-squad`, `needs:implementer`, `needs:merger`, `squad:exhausted`/`majors`/`passed`/`running`, `qa:hold`, `severity:major`/`minor`, `taken-by-human`, `status:claimed` | 0 issues. The PR data holds no label field, so check open PRs before deleting | Delete. No workflow at `e51c060` reads them; only `pr:pause-ci` and `nightly-smoke` are referenced |
| `from:controller`, `from:groom`, `from:implementer`, `from:merge`, `from:review`, `from:ci`, `from:qa`, `from:squad` | 0 | Delete (`from:*` is Core-only) |
| `track:convergence` | 0 | Delete. It names porting from Priivacy-ai, which falls under the Inc. wind-down |

**Keep.**
- `nightly-smoke`: `.github/workflows/nightly.yml:286,312` creates and applies it. It is Doc Kitty's own CI provenance label.
- `pr:pause-ci`: `docs/operations/ci-cd.md:83`.
- `duplicate`.
- `good first issue`: reword its description to Core's.

**Add.**
- `triage:*`: the four Wayfinder kept, or all six (Doc Kitty has code, so `repro-needed` and `needs-investigation` apply).
- `home:core`, `home:charter`, `home:open-packs`, `home:events`, `home:wayfinder`.
- `follow-up`.

**Reword to the shared meaning.**

| Label | Live description | Problem |
|---|---|---|
| `priority:P0` | "Red main / security — drop everything" | Core's P0 is a release-blocking defect on a Bug, and the Operator escalates |
| `priority:P1` | "Breaks the demo path" | A different meaning from Core's |
| `priority:P2` | "Contained defect / planned work" | A different meaning from Core's |
| `priority:P3` | "Hygiene / later" | A different meaning from Core's |
| `status:triage` | "Awaiting Robert/controller triage; the dispatcher ignores it" | Names a person and the retired fleet |
| `status:blocked` | "Needs a decision or a dependency" | A decision belongs in `triage:needs-decision` |
| `status:ready` | "Unclaimed and unblocked" | Says less than Core's "triaged, de-duplicated, no pending decision" |

**Domain routing.** Doc Kitty has no `domain:*`. Propose none until the Operator wants routing, then key it to Doc Kitty's own modules. Do not copy Core's.

**Types and milestones.** Type 3 issues. Its 12 functional milestones already fit the model. 3 issues have no milestone. The closed `0.7.0` and `0.8.0` milestones stay closed.

### 3b. Spec Kitty Events

**Retire.**

| Label | Open issues carrying it | Action |
|---|---|---|
| `from:squad` | 4: #259 #149 #145 #72 | Remove, delete (Core-only) |
| `from:groom` | 0 | Delete |
| `status:frozen-event-horizon` | 6: #256 #167 #166 #165 #164 #163 | Convert to `status:deferred` with "Reopen when: …". Not in the shared set. **These touch Events 13 (#436, Cloud Kitty): flag, do not relabel while #443 is in draft** |
| `mvp` ("Private Teamspace MVP") | 0 | Delete. Hosted and Team Kitty were retired by Ghost Town on 26 Dec |
| `goal:live-work-now` | 0 | Delete |
| `p1-decision:close-if-stale` / `defer` / `keep` / `split`, `p1:verified` | 0 | Delete. The styleguide's "triage-snapshot reconciliation" is already met |
| `stage:*` (4), `ready-for-squad`, `needs:implementer`, `squad:majors`, `squad:running`, `ci:green`, `ci:red`, `hold:review`, `base:stale`, `__groom_probe__` | 0 | Delete. `base:stale` and `hold:review` cite planning#2427/#2164, a private planning repo under the wind-down |
| `squad:passed`, `squad:exhausted` | 0 | **Do not delete yet.** `.github/workflows/ci.yml:29-30` gates the `suite` job on them. Retire them together with a workflow change (Events 13's CI rework is the natural moment) |
| `documentation`, `question`, `help wanted`, `invalid`, `wontfix` | 0 | Delete |

**Decide.**
- `domain:events` (32 open) names the whole repository, so it routes nothing. Either delete it, or replace it with Events' own areas once the Java services settle (for example contracts, services, clients).
- Recommendation: delete it after Events 13 lands, not now.

**Reword.** `pr:pause-ci` and the `ci:*` labels have empty descriptions. Give `pr:pause-ci` one.

**Types and milestones.**
- 72 of 85 open issues are untyped. That is the largest gap in the ecosystem. Apply §2.
- No open issue has a milestone. The two open milestones, `Live Work NOW (post-launch)` and `4.0`, hold no open issue and are non-functional. Core's guide names `Live Work NOW (post-launch)` as a retired kind, so close both.
- Events needs a functional milestone set, owned by the Events 13 work.

### 3c. Wayfinder

- **Labels.** The live set (34) already equals `.github/labels.yml`, after Op `01MAFCG5`. Nothing carries a retired label.
- **Native types.** Four open issues are untyped: #162 #163 #164 #165, the [Question] items of 26 Dec. Set Task, per the ruling.
- **Descriptions.**
  - Shared labels carry Core's text verbatim. `priority:P0`'s text ("Bug: release-blocking defect …") does not apply here, and the governance page says so.
  - `triage:stale` reads "Reproduce and close", while the governance page reads it as "check against current knowledge". Consider a Wayfinder-specific description.
- **`triage:needs-decision` is not applied consistently.** By the relabel record, it went on #11 #12 #14 #15 #40 #82 #135. Open [Question]/[Decision] items that wait only on the Architect but lack it: #10 (prepared change awaiting approval), #24, #132, #133, #134. The proposals are in `out/wayfinder.jsonl`.
- **Milestones.** Recommendation is in the Wayfinder triage summary: four knowledge-outcome milestones W1 to W4. They are proposals for the Operator. The ruling of 22 Dec covered labels only.

## 4. Inconsistencies in the reference repositories, for the Operator's attention

These repositories are out of scope for change. Proposal only.

1. **Core's own descriptions contradict Core's guide.**
   - `domain:orchestrator`'s live description is "src/specify_cli/orchestrator_api/ — external orchestration API surface". The guide says "Historical: … withdrawn in 4.0.0 (#8569)". 8 open Core issues still carry it.
   - `release`'s description says "(scope lives in milestones)". The guide says release scope and timing "live in GitHub Projects … not in labels or milestones".
   - `domain:glossary` and `domain:agent-profiles` are marked "removed in 4.0.0" in the guide but not in their live descriptions.
2. **`status:triage` semantics.**
   - Core's guide calls `status:*` "workflow state set by a person", yet tells a triage pass to remove `status:triage`.
   - It never says who sets `status:triage`. Issue forms set it in Wayfinder (#162 to #165), so it is not set by a person there.
   - Doc Kitty's description ties it to a named person and the fleet dispatcher.
   - Worth one sentence in the guide: "set by the issue form or the filer; removed by triage".
3. **`triage:needs-revision` has two meanings.**
   - Core's guide: "Scope/spec needs rework before action".
   - Core's own `priority:P2` description and the Open Packs styleguide pair it with a guessed priority ("Provisional triage (e.g. guessed priority); revisit" in Open Packs' live text).
   - One label carrying both meanings makes "at most one `triage:*`" lossy.
4. **Open Packs' styleguide versus Open Packs' tracker and Core's guide.**
   - The styleguide says the stock `question`, `help wanted`, `invalid` and `wontfix` and `status:claimed` were deleted. Open Packs still has `help wanted`, `invalid`, `wontfix` and `status:claimed`.
   - Core's guide meanwhile says "Open Packs also keeps `status:claimed`".
   - The styleguide still names a plain `deferred` label as a live secondary label. Core retired it for `status:deferred`.
   - The styleguide lists `needs:*` as deleted fleet labels. Wayfinder keeps four `needs:*` by ruling, a name clash in meaning.
   - The styleguide's `quality_test` is scoped to `open-kitty/spec-kitty` alone, though the taxonomy now spans five repositories.
   - Open Packs keeps legacy `epic`, `charter:head` (no description) and `good first issue` worded as "Good for newcomers", against Core's "not a difficulty signal".
5. **Charter.**
   - Keeps a `documentation` label (4 open: #230 #222 #217 #207). Retired in Core in favour of `domain:docs`, which Charter lacks.
   - Has no `home:events`.
   - `status:blocked` ("Depends on: #n line") and `status:deferred` ("a comment names the trigger") differ from the shared meanings ("prefer `blocked_by`"; "the body's Reopen when: line").
   - `follow-up` carries a Charter-only 21-day expiry (Rule 3) in its description.
   - Milestones `Backlog` and `Infra & Enablers` are declared "Not a delivery target", and `slice:A..G` labels encode roadmap slices. All are non-functional by Core's rule, though Core's guide exempts Charter's milestone model.
   - Rule 7 says every open issue has a milestone, but 17 do not.
6. **Core** keeps 63 open `epic` and 1 `meta-tracker` (#5797) as legacy. Parents are judged by native sub-issues, so these labels now mislead. Plan their removal from open issues.
7. **No repository has `home:doc-kitty`.** If Doc Kitty joins the taxonomy, every repository needs it.
8. **`from:*` is "Core-only" by the ruling, but provenance automation exists elsewhere** (Doc Kitty's `nightly-smoke`, Open Packs' `charter:main-red`, Charter's `mutation-testing`). Either allow a repository-local CI provenance label in the guide, or name it `from:ci` everywhere and lift "Core-only" for that one label.
