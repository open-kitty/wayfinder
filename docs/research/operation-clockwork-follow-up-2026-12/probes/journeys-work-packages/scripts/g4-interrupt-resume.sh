#!/usr/bin/env bash
# G4: interruption / resume / recovery on a governed mission. Adapted selectively from Crossroads j6-continuity-recovery.sh
# (interrupt + new-session surfaces + derived views kept; log-corruption part dropped), plus a fresh `git clone` section (new).
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit g4 "${1:?label}"
bootstrap_mission software-dev
nx "next --result success by the implementer (so a run and a step position exist)" --agent "$IMPL" --mission "$M" --result success
sk "claim WP01" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
printf 'def greet(name):\n    return f"Hello, {name}!"\n' > greet.py
note "INTERRUPT: WP01 in_progress (claimed by $IMPL), greet.py written but NOT committed. The 'agent' stops here."
snapshot 01-interrupted
sh_ "everything Spec Kitty keeps outside tracked files at this point (ignored/untracked in repo; HOME state)" "git status --short --ignored | grep -v '^!! .claude/' | head -40; echo '-- HOME:'; find \"\$HOME/.kittify\" \"\$HOME/.spec-kitty\" -type f 2>/dev/null | grep -v -e /cache/ | sed 's#.*/home-wp/#~/#' | sort | head -40"
make_pristine
note "NEW SESSION: every command below is a fresh process (env -i, new shell); nothing is carried in memory."
NS() { local d="$1"; shift; run "$d" -- env -i HOME="$HOME" PATH="$PATH" SPEC_KITTY_NO_UPGRADE_CHECK=1 SPEC_KITTY_NON_INTERACTIVE=1 NO_COLOR=1 TERM=dumb COLUMNS=200 SPEC_KITTY_CHARTER_URL="$SPEC_KITTY_CHARTER_URL" SPEC_KITTY_CHARTER_TOKEN_FILE="$SPEC_KITTY_CHARTER_TOKEN_FILE" "$SK" "$@"; charter_delta "$NS_A0"; }
nsk() { NS_A0=$(access_n); NS "$@"; }
nsk "session-start orientation" session-start
nsk "status board" agent tasks status --mission "$M"
nsk "next (query)" next --mission "$M" --json
nsk "lifecycle" agent status lifecycle --mission "$M" --json
nsk "agent status doctor" agent status doctor --mission "$M"
nsk "doctor (bare)" doctor
nsk "doctor mission-state --audit" doctor mission-state --audit --mission "$M"
nsk "doctor workspaces" doctor workspaces
nsk "agent status validate" agent status validate --mission "$M"
nsk "agent context resolve (implement WP01)" agent context resolve --action implement --mission "$M" --wp-id WP01 --agent "$IMPL" --json
run "git status shows the uncommitted work" -- git status --short
nsk "next --result success from a DIFFERENT agent while WP01 is claimed by the first" next --agent "codex:gpt:other-agent" --mission "$M" --result success --json
nsk "next --result success from the SAME agent identity" next --agent "$IMPL" --mission "$M" --result success --json
nsk "DIFFERENT identity takes over: implement WP01" agent action implement WP01 --agent "codex:gpt:other-agent" --mission "$M"
nsk "DIFFERENT identity with --force (no note)" agent action implement WP01 --agent "codex:gpt:other-agent" --mission "$M" --force
nsk "SAME identity resumes: implement WP01" agent action implement WP01 --agent "$IMPL" --mission "$M"
snapshot 02-after-resume-attempts

note "Derived views: delete and regenerate from the record"
back_repo; clone_repo derived
sh_ "what derived/snapshot files exist" "find .kittify/derived kitty-specs -name 'status.json' -o -path '*derived*' -type f | sort; echo '-- tracked:'; git ls-files | grep -E 'status.json|derived'"
BEF="$OUT/derived-before"; rm -rf "$BEF"; mkdir -p "$BEF"; cp -r .kittify/derived "$BEF/" 2>/dev/null; cp "kitty-specs/$M/status.json" "$BEF/committed-status.json"
sh_ "delete .kittify/derived and committed status.json" "rm -rf .kittify/derived kitty-specs/$M/status.json; git status --short"
sk "status board with views gone" -- agent tasks status --mission "$M"
sk "next (query) with views gone" -- next --mission "$M" --json
sk "agent status validate with views gone" -- agent status validate --mission "$M"
sk "materialize" -- materialize --mission "$M" --json
sh_ "diff regenerated vs before (ignoring materialized_at)" "diff <(sed -E 's/\"materialized_at\": \"[^\"]*\"//' $BEF/derived/*/status.json) <(sed -E 's/\"materialized_at\": \"[^\"]*\"//' .kittify/derived/*/status.json) && echo SAME-derived; diff <(sed -E 's/\"materialized_at\": \"[^\"]*\"//' $BEF/committed-status.json) <(sed -E 's/\"materialized_at\": \"[^\"]*\"//' kitty-specs/$M/status.json) && echo SAME-committed-status.json; git status --short"
back_repo

note "FRESH CLONE: git clone of the interrupted work repo into a second directory; what travelled?"
CL="${WORK}-clone"; rm -rf "$CL"
sh_ "git clone (local, of the interrupted repo)" "git clone -q '$WORK' '$CL' && cd '$CL' && git branch -a && git log --oneline -3 && git status --short"
cd "$CL" || exit 99; git config user.email "journey@example.invalid"; git config user.name "Journey Runner"
sh_ "state-file listing: source vs clone (.kittify, non-skill)" "echo '-- source:'; (cd '$WORK' && find .kittify -type f | grep -v /skills | sort); echo '-- clone:'; find .kittify -type f | grep -v /skills | sort; echo '-- greet.py in clone?'; ls greet.py 2>&1"
sk "clone: status board" -- agent tasks status --mission "$M"
sk "clone: next (query)" -- next --mission "$M" --json
sk "clone: lifecycle" -- agent status lifecycle --mission "$M" --json
sk "clone: agent status doctor" -- agent status doctor --mission "$M"
sk "clone: agent status validate" -- agent status validate --mission "$M"
sk "clone: doctor (bare)" -- doctor
nx "clone: next --result success from a DIFFERENT agent" --agent "codex:gpt:other-agent" --mission "$M" --result success
nx "clone: next --result success from the SAME agent identity" --agent "$IMPL" --mission "$M" --result success
sk "clone: DIFFERENT identity implement WP01" -- agent action implement WP01 --agent "codex:gpt:other-agent" --mission "$M"
sk "clone: SAME identity implement WP01 (resume in the clone)" -- agent action implement WP01 --agent "$IMPL" --mission "$M"
sh_ "clone: what exists now" "git status --short; find .kittify -type f | grep -v /skills | sort; cat kitty-specs/$M/mission-events.jsonl 2>/dev/null | cut -c1-300"
snapshot 03-clone
jend
