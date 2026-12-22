Probe files of Operation Clockwork, follow-up (22 December 2026)

Scripts, definitions, transcripts and result files kept from the research session's scratch
space, as files and not as pages. Markdown was renamed to .txt. Nothing here is architecture.

Paths inside these files that begin /tmp/claude-0/s/948274972839/scratchpad/ are the session's
scratch space, and paths that begin /home/user/ are its read-only checkouts. Neither is kept,
so not every script runs as it stands. What was not kept: virtual environments, the Core
wheel, the Charter service jar and its configuration root, pack archives downloaded from
releases, work repositories of the journeys, and the pack validator binary. Each can be
obtained again from the releases named below.

Composition used by every run
  Core            wheel built from open-kitty/spec-kitty main fc3e52318e202c16074e7ad3d464f53d13a21107
                  (reports 4.0.0rc10; UNRELEASED)
  Events library  spec-kitty-events 12.0.0, from Core's release index
  Charter client  openkitty-charter-client 0.2.0rc7, from the same index
  Charter service spec-kitty-charter-service-0.1.0-rc.7.jar (release service-v0.1.0-rc.7),
                  SHA-256 c0bb087088462a73507c434b454df0c3fb71978a11fce8fa74d5e18975fe0f1a,
                  on Eclipse Temurin 25.0.5; contract 0.2.0-rc.7, packs contract 0.1.0-rc.4
  Packs           Open Packs v0.3.0 release archives (built-in, foundation, writing, testing,
                  refactoring, architecture, planning-analysis), each checked against its .sha256
  Platform        linux-x64 cloud container; one isolated HOME per runner
None of these runs is qualification evidence for Core issue 8410.

Folders
  composition/                      setup-charter.sh: how the service was started with the packs
                                    placed; service-info.json: its GET /api/v1/info answer
  journeys-work-packages/scripts/   adapted copies of Crossroads' journey scripts (governed path),
                                    the logging pass-through placed in front of Charter
                                    (charter-proxy.py) and the helpers that derive step and event
                                    tables. The unmodified originals are in
                                    ../../operation-crossroads-2026-12/probes/journeys/
  journeys-without-work-packages/   scripts/: journeys N1 to N4 and N6 (N5, the clone check, is
                                    inside the N1 script); packs/: the two project packs
                                    built for the named-step variants (nw-fieldstudy, nw-neutral).
                                    Crossroads' probe pack is used unmodified from
                                    ../../operation-crossroads-2026-12/probes/definitions/
  lead/                             the session lead's own probes: a Mission in flight when the
                                    live activation drops its type (script and transcript), and
                                    next under on_unavailable: report at a definition step
  events/                           library probes p1 to p4 (scripts) with their transcripts on
                                    Events 12.0.0 as Core installs it (*.events12.txt) and on a
                                    checkout of Events main 2cc55e8e, 13.0.0 unreleased
                                    (*.events13.txt); lead-rerun-p1-12.txt and lead-rerun-p4-12.txt
                                    are the research session's own re-runs of p1 and p4 on 12.0.0
  census/                           name_census.py and its output for Core e7ad884e, fc3e5231 and
                                    the tree of pull request 8446
  seam/                             l1_edge_diff.py: Open Packs' work-package lifecycle against
                                    Core's machine and the Events table

Transcripts and outputs
  transcripts-and-outputs.tar.gz holds every journey transcript, state snapshot, Charter
  exchange, issued prompt copy and derived table, with the paths the records cite
  (journeys-work-packages/<journey>/<label>/transcript.txt and so on), and the delta
  delegate's three probe transcripts (delta-probes/). transcripts-and-outputs.index.txt lists
  every member. They are archived because this repository ignores *.log files and directories
  named out, so as plain files part of them would be left out of a commit without notice.
  In the records, a path such as trials/wp/out/g6/rc10gov/transcript.txt is
  journeys-work-packages/g6/rc10gov/transcript.txt in the archive; trials/nw/out/... is
  journeys-without-work-packages/...; phase2/l2-work/probe-names/... is delta-probes/...

Secrets and names
  The service tokens of the scratch instances were generated for the session and are not in
  any file here: transcripts write them as <token>. Identities such as
  claude:opus:python-pedro, codex:gpt:reviewer-renata and operator:human:olga are strings the
  scripts assert; they name no person.

A hazard recorded for anyone who re-runs the Orchestrator (not run here): see ../orchestrator.md,
section 7.
