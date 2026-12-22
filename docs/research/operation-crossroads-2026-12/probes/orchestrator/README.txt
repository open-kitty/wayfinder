[Added on publication] Paths under /tmp/claude-0/... and /home/user/... are the research session's
scratch space and read-only checkouts. They are not kept. Files this text names that are not beside
it (source worktrees, virtual environments, work directories, large raw outputs) were not kept
either. See the README.txt at the top of probes/.

Landing probe: can a Mission that the Orchestrator drove to `done` be accepted?

What: spec-kitty-orchestrator 0.1.3 (open-kitty/spec-kitty-orchestrator at 55df93b1) was run
with its own end-to-end test harness against the released spec-kitty CLI 4.0.0rc9, in scratch.
Its end-to-end suite uses fake `claude`, `codex` and `opencode` binaries and the real CLI as
host: 9 of 10 tests passed (the one failure asserts contract version "1.3.0"; RC9 serves
"1.40.0"). The Orchestrator drives a one-work-package software-dev Mission to `done`.

Then, in a copy of one finished test project (implementer claude-code, reviewer codex), with
the status file committed and a stub plan.md added, the released CLI was asked to accept it.

Files
- accept-probe.txt       the three commands and their output, as run by the research session's
                         lead on 21 December 2026 at 18:26 UTC. A delegate ran the same probe
                         earlier that day with the same result.
- status.events.jsonl    that Mission's status log, as the Orchestrator and the CLI wrote it.

What it shows
- `spec-kitty accept --lenient` refuses with REVIEW_NOT_INDEPENDENT.
- The log shows why: every move carries the actor tool "spec-kitty-orchestrator" with no
  profile and no model, for the implementer role and the reviewer role alike, and the work
  package goes for_review -> in_review -> done with no move into `approved`.
  CORRECTED 21 December 2026. This line used to end: "Core takes the approving actor from the
  move into `approved`", giving the missing move as a cause. That was wrong. Core counts an
  unforced in_review -> done as entering `approved` (consolidation/preflight.py,
  `_enters_lane`, identical at RC9 and at the merged Core e7ad884e). The one identity recorded
  for both roles is the cause. The controls below show it.
- Every move's policy metadata says `dangerous_flags: []` and `agent_family: "claude"`,
  including where `codex` did the work.

What it does not show
- Real agents were not used. One project, one work package.
- The cause is read from the log and from source (Core `consolidation/preflight.py`,
  the Orchestrator's `loop.py`); no fix was tried. (Superseded in part: the controls below
  now test the cause.)
- This is released RC9. Whether the merged post-Saving Grace Core behaves the same is to be
  re-checked. (Done, 21 December 2026: it does. See ../../orchestration.md, section 6.)

Controls, added 21 December 2026 after Saving Grace merged
Each control issues Core's own commands in a fresh test project, in place of the Orchestrator,
and then runs `spec-kitty accept --lenient`. "B1" is a build of Core e7ad884e (4.0.0rc10).
- probe.py                          the script. It expects a checkout of the Orchestrator beside its
                                    parent directory as `repo`, and a local copy of the Open Packs
                                    `software-dev` definition; both paths are at the top.
- ctl-same-approved-deffirst.txt    one identity, move to `approved`, B1: REFUSED for independence.
- ctl-same-done-lead.txt            one identity, move to `done`, B1: REFUSED. Run by the lead.
- ctl-distinct-approved-deffirst.txt  two identities, `approved`, B1: not refused for independence.
- ctl-distinct-approved-rc9.txt     the same on RC9: not refused for independence.
- ctl-distinct-done-deffirst.txt    two identities, `done`, B1: not refused for independence.
- ctl-distinct-done-rc9.txt         the same on RC9: not refused for independence.
- ctl-distinct-done-lead.txt        two identities, `done`, B1, no recorded definition: not refused
                                    for independence, then MISSION_DEFINITION_NOT_FOUND. Run by the lead.
"deffirst" means the Mission Type definition was recorded first. In the "not refused" cases
`accept` still exits 1: the test project's acceptance matrix is pending. The transcripts cut
long output short.

Restart probe, added the same day
- probe-orphan.py                   leaves a work package in `in_review` under the Orchestrator's own
                                    actor, then starts the Orchestrator.
- orphan-rc9.txt, orphan-b1.txt     `mission-state` answers `last_actor: null`, and the run stops with
                                    "Orchestration stalled". The Orchestrator's recovery of its own
                                    interrupted reviews does not work against either host.

Fuller record: ../../evidence/orchestration.md ("What was run"), and ../../orchestration.md.
