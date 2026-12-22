#!/usr/bin/env bash
# X-E journey 2: X-A's research journey on the changed copy, then the commands X-A found
# refusing or silently wrong for supplied states.
set -u
XA=/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-a; XE=$XA/x-e
PROJ=$XE/work/j2-research
$XA/tools/journey_research.sh "$SK" "$PROJ"        # includes the board and `agent status validate`
cd "$PROJ"; M=$(ls kitty-specs); git add -A >/dev/null 2>&1; git commit -qm "journey end" >/dev/null 2>&1
ex() { echo; echo "\$ $*"; timeout 170 $SK "$@" 2>&1 | tail -c 1500; echo "[exit=${PIPESTATUS[0]}]"; }
echo "##### extension: the refusing or silently wrong commands"
ex agent tasks status --mission $M
ex agent tasks status --mission $M --json
ex agent status validate --mission $M
ex orchestrator-api mission-state --mission $M
ex orchestrator-api list-ready --mission $M
ex agent mission accept --mission $M --json
ex accept --mission $M --json
ex consolidate --mission $M --dry-run
ex agent action review WP01 --agent codex:gpt:reviewer-renata --mission $M
ex review --mission $M
