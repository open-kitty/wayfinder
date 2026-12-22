#!/usr/bin/env bash
# J7: orchestrator-api as an external driver would use it. Usage: [SK=...] ./j7-machine-interface.sh <label>
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j7 "${1:?label}"
sk "orchestrator-api --help" -- orchestrator-api --help
sk "contract-version" -- orchestrator-api contract-version
bootstrap_mission software-dev
snapshot 01-planned
sk "mission-state" -- orchestrator-api mission-state --mission "$M"
sk "list-ready (WP01 only: WP02 depends on WP01)" -- orchestrator-api list-ready --mission "$M"
sk "resolve-workspace WP01" -- orchestrator-api resolve-workspace --mission "$M" --wp WP01
sk "start-implementation without --policy (expect refusal)" -- orchestrator-api start-implementation --mission "$M" --wp WP01 --actor "$IMPL"
sk "start-implementation with a banned dangerous flag (expect refusal)" -- orchestrator-api start-implementation --mission "$M" --wp WP01 --actor "$IMPL" --policy '{"orchestrator_id":"x","orchestrator_version":"0","agent_family":"x","approval_mode":"x","sandbox_mode":"x","network_mode":"none","dangerous_flags":["--yolo"]}'
sk "start-implementation with a secret-like policy value (expect refusal)" -- orchestrator-api start-implementation --mission "$M" --wp WP01 --actor "$IMPL" --policy '{"orchestrator_id":"my-token","orchestrator_version":"0","agent_family":"x","approval_mode":"x","sandbox_mode":"x","network_mode":"none","dangerous_flags":[]}'
sk "start-implementation WP02 (dependency not satisfied)" -- orchestrator-api start-implementation --mission "$M" --wp WP02 --actor "$IMPL" --policy "$POLICY"
sk "start-implementation WP01" -- orchestrator-api start-implementation --mission "$M" --wp WP01 --actor "$IMPL" --policy "$POLICY"
sk "start-implementation WP01 again (idempotent?)" -- orchestrator-api start-implementation --mission "$M" --wp WP01 --actor "$IMPL" --policy "$POLICY"
sk "append-history" -- orchestrator-api append-history --mission "$M" --wp WP01 --actor "$IMPL" --note "driver note"
printf 'def greet(name):\n    return f"Hello, {name}!"\n' > greet.py
sk "safe-commit" -- safe-commit greet.py -m "feat(WP01): greet" --to-branch "kitty/mission-$M"
sk "mark-status via host CLI" -- agent tasks mark-status T001 --wp WP01 --status done --mission "$M" --agent "$IMPL"
sk "transition WP01 -> for_review" -- orchestrator-api transition --mission "$M" --wp WP01 --to for_review --actor "$IMPL" --policy "$POLICY"
sk "start-review WP01 (reviewer identity)" -- orchestrator-api start-review --mission "$M" --wp WP01 --actor "$REV" --policy "$POLICY" --review-ref "driver-review-1"
sk "transition WP01 -> approved without review_result (expect refusal)" -- orchestrator-api transition --mission "$M" --wp WP01 --to approved --actor "$REV" --policy "$POLICY"
sk "transition WP01 -> approved with review-result-json" -- orchestrator-api transition --mission "$M" --wp WP01 --to approved --actor "$REV" --policy "$POLICY" --review-result-json '{"reviewer":"codex:gpt:reviewer-renata","verdict":"approved","reference":"driver-review-1"}' 
sk "transition WP01 planned->done style illegal: WP02 -> done" -- orchestrator-api transition --mission "$M" --wp WP02 --to done --actor "$REV" --policy "$POLICY"
sk "transition with unknown lane" -- orchestrator-api transition --mission "$M" --wp WP02 --to flying --actor "$REV" --policy "$POLICY"
sk "mission-state after" -- orchestrator-api mission-state --mission "$M"
sk "list-ready after WP01 approved" -- orchestrator-api list-ready --mission "$M"
sk "next (native authority) via the API, query" -- orchestrator-api next --mission "$M"
sk "accept-mission (labelled experimental)" -- orchestrator-api accept-mission --mission "$M" --actor "$REV"
sk "consolidate-mission (refused unless opted in)" -- orchestrator-api consolidate-mission --mission "$M"
sk "unknown mission" -- orchestrator-api mission-state --mission no-such-mission
snapshot 02-after-api
jend
