#!/usr/bin/env bash
# G1n phase 2 (continues the G1n repo + transcript): `next` stopped at "No actionable work package".
# From here each NON-NEXT command is labelled; after each one `next --result success` is called again to record what it decides,
# and whether `next` itself claims / transitions anything (lanes_now after every call).
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jresume g1n "${1:?label}"
M="$(sed 's/MISSION=//' "$OUT/state/mission-slug.txt")"; D="kitty-specs/$M"; NXN=20
note "PHASE 2. Observation carried over: no guard ever asked for spec.md content; the create-time scaffold satisfied the specify step."
sh_ "what spec.md held while next advanced past specify (first 12 lines)" "git show HEAD:kitty-specs/$M/spec.md | head -12; git log --oneline | head -20"
spec_fixture; sh_ "AGENT authors spec.md now (fixture; needed by requirement_refs) and commits" "git add -A && git commit -qm 'spec: greeter' && git log --oneline -1"
sk "NON-NEXT: finalize-tasks" -- agent mission finalize-tasks --mission "$M" --json
lanes_now
nx "next advance after finalize-tasks" --agent "$IMPL" --mission "$M" --result success
lanes_now
sh_ "NON-NEXT: record analysis" "printf '# Analysis Report\n\nNo inconsistencies (fixture).\n' | $SK agent mission record-analysis --mission $M --input-file - --agent $IMPL"
nx "next advance after analysis recorded (1)" --agent "$IMPL" --mission "$M" --result success
lanes_now; snapshot p2-01-implement-issued
nx "next advance (2): same agent says success again without doing anything" --agent "$IMPL" --mission "$M" --result success
lanes_now
nx "next (query)" --mission "$M"
sk "NON-NEXT: agent action implement WP01 (claim)" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
nx "next advance with WP01 in_progress, nothing committed" --agent "$IMPL" --mission "$M" --result success
lanes_now
printf 'def greet(name):\n    return f"Hello, {name}!"\n' > greet.py
sk "NON-NEXT: safe-commit" -- safe-commit greet.py -m "feat(WP01): greet" --to-branch "kitty/mission-$M"
sk "NON-NEXT: mark T001 done" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
nx "next advance with WP01 in_progress, work committed, subtask done (does next hand it to review?)" --agent "$IMPL" --mission "$M" --result success
lanes_now
sk "NON-NEXT: WP01 -> for_review" -- agent tasks move-task WP01 --to for_review --mission "$M" --agent "$IMPL" --note Ready
nx "next advance by the IMPLEMENTER with WP01 for_review" --agent "$IMPL" --mission "$M" --result success
lanes_now
nx "next advance by the REVIEWER identity with WP01 for_review (does next claim the review?)" --agent "$REV" --mission "$M" --result success
lanes_now; snapshot p2-02-review-issued
sk "NON-NEXT: agent action review WP01 (claim review)" -- agent action review WP01 --agent "$REV" --mission "$M"
nx "next advance by REVIEWER with WP01 in_review" --agent "$REV" --mission "$M" --result success
lanes_now
sk "NON-NEXT: approve WP01" -- agent tasks move-task WP01 --to approved --mission "$M" --agent "$REV" --note "Review passed"
nx "next advance after WP01 approved (WP02 now ready?)" --agent "$IMPL" --mission "$M" --result success
lanes_now
wp_deliver WP02 T002 cli.py 'import sys\nfrom greet import greet\nprint(greet(sys.argv[1]))\n'
nx "next advance with all WPs approved (1)" --agent "$IMPL" --mission "$M" --result success
lanes_now; snapshot p2-03-all-approved
nx "next advance with all WPs approved (2)" --agent "$IMPL" --mission "$M" --result success
lanes_now
sk "NON-NEXT: verdict FR-001" -- agent mission acceptance-verdict --mission "$M" --criterion FR-001 --result pass --verification-method manual --actor "$REV" --evidence reviewed
sk "NON-NEXT: verdict FR-002" -- agent mission acceptance-verdict --mission "$M" --criterion FR-002 --result pass --verification-method manual --actor "$REV" --evidence reviewed
contracts_none
sk "NON-NEXT: accept" -- accept --mission "$M" --actor "$REV" --mode local --waive-path-conventions --waive-reason "fixture layout" --json
nx "next advance after accept" --agent "$IMPL" --mission "$M" --result success
lanes_now
sk "NON-NEXT: consolidate" -- agent mission consolidate --mission "$M"
nx "next advance after consolidate" --agent "$IMPL" --mission "$M" --result success
nx "next advance after consolidate (again)" --agent "$IMPL" --mission "$M" --result success
nx "next (query) at the end" --mission "$M"
sh_ "mission-events.jsonl (every line, cut to 400 chars) and commit list" "cat kitty-specs/$M/mission-events.jsonl 2>&1 | cut -c1-400; git log --oneline | grep -c 'next'; git log --oneline | head -70"
snapshot p2-end
jend
