#!/usr/bin/env bash
# G7 extension (continues the G7 repo + transcript): advancing `next` through the API, then WP02 to approved through the API only,
# accept-mission, consolidate-mission (opt-in). Records whether any orchestrator-api call consults Charter.
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jresume g7 "${1:?label}"
M="$(ls kitty-specs | head -1)"; D="kitty-specs/$M"
sk "api next advancing WITHOUT --policy (expect refusal?)" -- orchestrator-api next --mission "$M" --agent "$IMPL" --result success
sk "api next advancing with --policy" -- orchestrator-api next --mission "$M" --agent "$IMPL" --result success --policy "$POLICY"
sk "api start-implementation WP02" -- orchestrator-api start-implementation --mission "$M" --wp WP02 --actor "$IMPL" --policy "$POLICY"
printf 'import sys\nfrom greet import greet\nprint(greet(sys.argv[1]))\n' > cli.py
sk "safe-commit (host CLI)" -- safe-commit cli.py -m "feat(WP02): cli" --to-branch "kitty/mission-$M"
sk "mark-status (host CLI)" -- agent tasks mark-status T002 --wp WP02 --status done --mission "$M" --agent "$IMPL"
sk "api transition WP02 -> for_review" -- orchestrator-api transition --mission "$M" --wp WP02 --to for_review --actor "$IMPL" --policy "$POLICY"
sk "api start-review WP02 by the IMPLEMENTER identity (independence?)" -- orchestrator-api start-review --mission "$M" --wp WP02 --actor "$IMPL" --policy "$POLICY" --review-ref "self-review-probe"
sk "api start-review WP02 by the reviewer" -- orchestrator-api start-review --mission "$M" --wp WP02 --actor "$REV" --policy "$POLICY" --review-ref "driver-review-2"
sk "api transition WP02 -> approved" -- orchestrator-api transition --mission "$M" --wp WP02 --to approved --actor "$REV" --policy "$POLICY" --review-result-json '{"reviewer":"codex:gpt:reviewer-renata","verdict":"approved","reference":"driver-review-2"}'
sk "api mission-state" -- orchestrator-api mission-state --mission "$M"
sk "api accept-mission (no verdicts recorded)" -- orchestrator-api accept-mission --mission "$M" --actor "$REV"
sk "verdict FR-001 (host CLI)" -- agent mission acceptance-verdict --mission "$M" --criterion FR-001 --result pass --verification-method manual --actor "$REV" --evidence reviewed
sk "verdict FR-002 (host CLI)" -- agent mission acceptance-verdict --mission "$M" --criterion FR-002 --result pass --verification-method manual --actor "$REV" --evidence reviewed
contracts_none
sk "api accept-mission" -- orchestrator-api accept-mission --mission "$M" --actor "$REV"
snapshot 03-after-api-accept
sk "api consolidate-mission (not opted in)" -- orchestrator-api consolidate-mission --mission "$M"
run "api consolidate-mission with SPEC_KITTY_ORCHESTRATOR_EXPERIMENTAL=1" -- env SPEC_KITTY_ORCHESTRATOR_EXPERIMENTAL=1 "$SK" orchestrator-api consolidate-mission --mission "$M"
sk "api mission-state at the end" -- orchestrator-api mission-state --mission "$M"
sk "api next (query) at the end" -- orchestrator-api next --mission "$M"
snapshot 04-after-api-consolidate
sh_ "charter access log for the whole G7 journey (paths only)" "sed -E 's/^[^ ]+ //' '$ACCESS' | sort | uniq -c | sort -rn | head -30"
jend
