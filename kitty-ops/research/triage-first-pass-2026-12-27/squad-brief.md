# Squad brief: cross-repo issue triage, 27 Dec 2026 (READ-ONLY)

You are one member of a triage squad commissioned by the Operator (relayed by the Custodian Lab dispatcher).
Governed Op: Wayfinder Op `01MAV5Q3G7166B698032EGYHTC` (planner-priti).

## Absolute rule: READ-ONLY
Change NOTHING on GitHub: no labels, types, milestones, comments, issue state, label definitions, PRs.
Only `gh api` GET calls. No `git push`. You write ONE output file (path given in your task) and return a short summary.

## Load your profile first (canonical path, not a raw YAML read)
```
cd /home/user/wayfinder && spec-kitty agent profile show planner-priti
spec-kitty charter context --action plan --json   # may say governance unavailable; note it
```
Disclose in your summary what loaded (profile identity, boundaries, any directives/tactics applied).

## Data you have (no need to re-list)
- Your slice: a JSONL file, one issue per line: number, title, type (native), labels, milestone, created_at, updated_at, comments (count), author, sub (sub-issue summary), parent, body.
- All open issues per repo: `/tmp/claude-0/s/980483875962/scratchpad/triage/data/<repo>.issues.jsonl`
- Labels: `data/<repo>.labels.tsv`; milestones: `data/<repo>.milestones.jsonl`
- Recently merged PRs (~500 most recently updated closed): `data/<repo>.prs-merged.jsonl` (number,title,merged_at,refs) ; open PRs: `data/<repo>.prs-open.jsonl`
- Assignees: `data/<repo>.assignees.tsv`
- For comments: `gh api "repos/open-kitty/<repo>/issues/<N>/comments?per_page=100" --jq '.[]|"\(.user.login) \(.created_at): \(.body[0:1200])"'`
- For a PR: `gh api repos/open-kitty/<repo>/pulls/<N> --jq '{state,merged_at,title,body}'`
- Search merged PRs mentioning an issue: `gh api -X GET search/issues -f q='repo:open-kitty/<repo> is:pr is:merged <N>' --jq '.items[]|"\(.number) \(.title)"'` (rate-limited: a few per minute; use sparingly).

## Code baselines (current main, shallow clones; read-only)
- Core: `/home/user/open-kitty/spec-kitty` @ 0544370f (2026-12-26)
- Doc Kitty: `/home/user/open-kitty/doc-kitty` @ e51c060
- Events: `/home/user/open-kitty/spec-kitty-events` @ c17dc18
- Charter: `/home/user/open-kitty/spec-kitty-charter` @ 60e364e ; Open Packs: `/home/user/open-kitty/open-packs` @ 17607db
- Wayfinder: `/home/user/wayfinder` @ 0510168
Verify "already delivered" by POSITIVE presence on main (the fix/test/symbol is there) or a merged PR that closes/does it — never by title alone, never by mere absence. Disclose the ref you checked.

## Tracker rules (binding; Core's guide `docs/development/how-to/manage-issue-tracker.md` in the Core clone is canonical — read the "Triaging issues", "Milestones are functional" and "Label taxonomy" sections)
- Native type (Bug/Feature/Task) is the only kind carrier. A capability request wearing a bug title is a Feature. Epics are Feature. `bug`/`enhancement`/`documentation`/`chore`/`type:*` labels are retired.
- One `priority:P0..P3` per issue. P0 on a Bug = release-blocking defect (data/state corruption, silent wrong result, core workflow broken with no workaround, security exposure). Never set P0 silently: P0 proposals are flagged for the Operator.
- Every open issue gets exactly one functional milestone (a "Done when"). An issue that fits none is a close candidate or evidence of a missing milestone.
- Relationships are native (sub-issues, blocked_by); do not propose `status:*`/`squad:*`/`needs:*`/fleet labels. Deferral = `status:deferred` + "Reopen when:" line (propose only).
- Misfiled issue → `home:<repo>` (home:charter, home:open-packs, home:events, home:wayfinder, home:core).
- `epic`/`meta-tracker` labels are legacy; parents are judged by native sub-issues.
- Charter's tracker rules (`/home/user/open-kitty/spec-kitty-charter/docs/development/issue-tracker.md`): auto-filed `follow-up` issues carry P3, no milestone and expire after 21 days with no milestone/assignee (close not_planned). Note when a follow-up has outlived that.

## Grounding for priority (Wayfinder roadmap `docs/plans/roadmap.md`, esp. §7–9; open decisions `docs/plans/open-decisions.md`)
Current direction (as relayed by the dispatcher, 27 Dec):
- **Definition-driven execution**: Core's rebuild under umbrella **spec-kitty#8538**, owned by the **Cloud Kitty** session (slices S1 landed #8565/#8564; S1b `authored-states-and-asset-guards`; S2b operational facts through Events 13; S4 consolidation/acceptance/legacy Missions; S5 authored states & write transport; S6 demonstrations). Issues touched by #8538: #4933 #5668 #5749 #7403 #8204 #8454 #8497 #8499 #8500 #8505 #8524 #8529 #8539 #8564 #8565 #8566. Rulings of 25 Dec: S1b deletes Core's built-in incumbent lifecycle and replaces implement/review step classification with generic step execution; legacy-Mission migration (C-013, WP04, WP09) superseded — pre-S1b Missions are closed and kept, nothing recorded into existing Missions.
- **Charter rc.11/rc.12** (transition actions, guard/1 input, applicable authority ADR-0097) — rc.12 published 26 Dec.
- **Events 13**: Java-only services, OpenAPI contracts, generated clients (events#436, PR #443 draft, Cloud Kitty); the authority record; Mission-level types; events #377/#378/#380/#381/#388 are in flight. Core reads/writes Events facts only through Events services' clients, addressed by Mission identity, persistence owned by Events (25 Dec ruling).
- Core 4.0.0 release gate: governed Charter integration qualification (Core #8410, milestone M2). Definition-driven execution is the destination, not a release prerequisite.
- Operator: **"operational utility before release administration"** and **"we ship when it works"** → prefer issues that make the tools actually work for real use over release paperwork, version-line bookkeeping, and process ceremony.
- **No hosted/sync surfaces**: hosted, SaaS, sync, tracker-sync, dashboards-as-service, `legacy:hosted`/`legacy:sync`/`legacy:tracker` work is not planned.
- **Saving Grace** retirements (Core #8393: Core consumes governance only; much of Core's in-tree doctrine/governance machinery retired) and **Ghost Protocol** (Core's `orchestrator-api` withdrawn, 25 Dec; Core #8569).
- **Spec Kitty Inc. wind-down**: references to private / non-MIT spec-kitty repos (Priivacy-ai/*, spec-kitty-saas, spec-kitty-planning, spec-kitty-tracker, spec-kitty-plugins/internal-plugins, spec-kitty-binary, spec-kitty-runtime(-next), spec-kitty-meta, spec-kitty-factory-ci, etc.) are being removed. Issues whose substance depends on those repos are close candidates (or narrow to the open part).
- Priority guide: P0 = release-blocking defect (flag only). P1 = blocks operational use now / the 4.0.0 gate / the in-flight rebuild's prerequisites. P2 = real defect or needed capability with a workaround. P3 = nice-to-have, deferred capability, speculative.

## Cloud Kitty / in-flight: FLAG, DON'T RE-PRIORITISE
If an issue is under #8538 or its slices, Events 13 (#436 and friends), or has an open PR / an assignee / activity in the last ~3 days by an active session, set `active` to the owner (e.g. "cloud-kitty:#8538 S4", "events13:#436") and keep its current priority/milestone (you may still note an inconsistency).

## Classify each issue (disposition)
- `keep` (live defect / live need), `close-completed` (already delivered — cite merged PR or file:line on main), `close-not-planned` (superseded by ruling, hosted/sync, private-repo dependent, obsolete, follow-up expired), `supersede-by:#N` (redundant with / duplicate of #N, name which survives), `narrow` (part delivered/obsolete; say what remains), `move-home:<repo>`, `defer` (deferred capability: propose status:deferred + Reopen when), `decide` (unresolved responsibility/authority question — needs the Operator/Architect).
Read the body (and comments when the disposition is anything but a plain keep, or when the body suggests it may be stale). Proportionate depth: a clearly live, well-homed issue needs only a quick read; every close/supersede/narrow needs evidence.

## Output: JSONL, one object per issue, to the path in your task
```
{"repo":"spec-kitty","number":123,"title":"...","type_now":"Bug","type_new":"Bug","prio_now":"P2","prio_new":"P1","ms_now":"M3 ...","ms_new":"M3 ...","disposition":"keep|close-completed|close-not-planned|supersede-by:#N|narrow|move-home:<repo>|defer|decide","labels_add":[],"labels_remove":[],"active":"","evidence":"PR #x merged 2026-12-20 closes it; or file:line on main@sha","reason":"roadmap reason for priority, one line","operator":"" }
```
`operator` = non-empty text only when a decision genuinely needs the Operator (P0 proposals, authority/responsibility questions, ambiguous close). Keep strings short (evidence/reason ≤ 300 chars). Write the file progressively (append per issue) so work isn't lost.

## Return to the orchestrator (≤ 400 words)
Profile/doctrine loaded; baseline refs used; counts per disposition; type/priority/milestone change counts; clusters and duplicates found; top items for the Operator; anything you could not verify.
