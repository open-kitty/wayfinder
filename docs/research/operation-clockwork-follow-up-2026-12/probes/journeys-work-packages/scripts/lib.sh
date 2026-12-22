#!/usr/bin/env bash
# Shared helpers for the Crossroads journey scripts. Source, do not run.
# Usage in a journey:  source "$(dirname "$0")/lib.sh"; jinit <journey-id> <label>
#
# SK   = the spec-kitty CLI under test (default: spec-kitty on PATH)
# Every journey runs in a fresh git repo at journeys/work/<journey>-<label>/
# and writes journeys/out/<journey>/<label>/transcript.txt and state/*.txt
# --- CLOCKWORK GOVERNED ADAPTATION (trial wp) ---------------------------------------------------
# Scripts live in wp/scripts; work repos and outputs live in wp/work and wp/out (JROOT).
TRIALS=/tmp/claude-0/s/948274972839/scratchpad/trials
JROOT="${JROOT_OVERRIDE:-$TRIALS/wp}"
SCRIPTS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export HOME="$TRIALS/home-wp"
export SK="${SK:-$TRIALS/venv-core/bin/spec-kitty}"
CHARTER_UPSTREAM=127.0.0.1:18080
ACTIVATION="${ACTIVATION:-clockwork-u1}"
export SPEC_KITTY_CHARTER_TOKEN_FILE="$TRIALS/composition/token"
# proxy_start <port>: a pass-through logging proxy in front of Charter, so each command's Charter requests are observable.
proxy_start() { PPORT="$1"; ACCESS="$OUT/charter-access.log"; : > "$ACCESS"
  python3 "$SCRIPTS/charter-proxy.py" "$PPORT" "$CHARTER_UPSTREAM" "$ACCESS" >/dev/null 2>&1 & PROXY_PID=$!
  export SPEC_KITTY_CHARTER_URL="http://127.0.0.1:$PPORT"; sleep 1
  note "charter: SPEC_KITTY_CHARTER_URL=$SPEC_KITTY_CHARTER_URL (logging pass-through proxy pid $PROXY_PID -> $CHARTER_UPSTREAM), token file $SPEC_KITTY_CHARTER_TOKEN_FILE, activation $ACTIVATION"; }
proxy_stop() { [ -n "${PROXY_PID:-}" ] && kill "$PROXY_PID" 2>/dev/null; PROXY_PID=""; }
# charter_delta <line-count-before>: append the Charter requests the last command made to the transcript.
charter_delta() { [ -n "${ACCESS:-}" ] && [ -f "$ACCESS" ] || return 0
  local n; n=$(wc -l < "$ACCESS"); if [ "$n" -gt "$1" ]; then { printf '[charter: %s request(s)]\n' $((n-$1)); tail -n +$(( $1 + 1 )) "$ACCESS" | sed 's/^/[charter] /'; } >> "$T"; else printf '[charter: 0 requests]\n' >> "$T"; fi; }
access_n() { [ -n "${ACCESS:-}" ] && [ -f "$ACCESS" ] && wc -l < "$ACCESS" || echo 0; }
# govern [on_unavailable]: connect the project to the Charter activation (replaces b1_supply) and commit the pointer.
govern() { local ou="${1:-refuse}"
  sh_ "GOVERNED ADAPTATION: connect the project to Charter activation $ACTIVATION (on_unavailable: $ou)" "mkdir -p .kittify/charter && printf '{\n  \"activation_id\": \"$ACTIVATION\",\n  \"revision\": \"adopted\",\n  \"on_unavailable\": \"$ou\"\n}\n' > .kittify/charter/charter-service.json && cat .kittify/charter/charter-service.json && git add .kittify/charter/charter-service.json && git commit -qm 'connect to charter' && git log --oneline -1"; }
export SK
export SPEC_KITTY_NO_UPGRADE_CHECK=1
export SPEC_KITTY_NON_INTERACTIVE=1
export GIT_TERMINAL_PROMPT=0
export NO_COLOR=1 TERM=dumb COLUMNS=200
IMPL="claude:opus:python-pedro"      # implementer identity (tool:model:profile)
REV="codex:gpt:reviewer-renata"      # reviewer identity, different tool+model+profile

# --- B1 (Saving Grace) adaptation -------------------------------------------------------------
# B1 bundles no Mission Type; a CLI that has `mission-type add` needs each definition supplied.
# RC9 has no such command, so B1=0 there and every journey runs its original path.
# B1_ADAPT=0 forces the original path on any build.
OP="${OPEN_PACKS:-/home/user/open-kitty/open-packs/packs}"
# b1_supply <mission-type-id-or-directory>...: supply definitions, then commit them.
b1_supply() {
  govern; return 0   # GOVERNED ADAPTATION: no mission-type add; definitions come from Charter
  local t p
  for t in "$@"; do
    case "$t" in
      software-dev|research|plan) p="$OP/foundation/missions/$t";;
      documentation) p="$OP/writing/missions/$t";;
      *) p="$t";;
    esac
    sk "B1 ADAPTATION: supply the Mission Type definition $t" -- mission-type add "$p"
  done
  sh_ "B1 ADAPTATION: commit the supplied definitions" "git add .kittify/mission-types && git commit -qm 'supply mission type definitions'"
}
jinit() {  # jinit <journey> <label>  -> creates fresh repo, cds into it
  J="${J_OVERRIDE:-$1}"; LABEL="${2:?label required, e.g. rc9}"
  OUT="$JROOT/out/$J/$LABEL"; rm -rf "$OUT"; mkdir -p "$OUT/state"
  WORK="$JROOT/work/$J-$LABEL"; rm -rf "$WORK"; mkdir -p "$WORK"
  T="$OUT/transcript.txt"; : > "$T"
  cd "$WORK" || exit 99
  git init -q -b main
  git config user.email "journey@example.invalid"; git config user.name "Journey Runner"
  echo "# journey $J" > README.md; git add README.md; git commit -qm "initial commit"
  note "journey=$J label=$LABEL SK=$SK HOME=$HOME"
  proxy_start "${PROXY_PORT:?set PROXY_PORT}"
  note "cli version: $($SK --version 2>&1 | head -1)"
  note "work repo: $WORK"
  B1=1   # definitions are not bundled; guard reporting follows the B1 shape (kind=step + guard_failures)
  note "governed adaptation active (b1_supply -> govern)"
}
note() { printf '\n##### %s\n' "$*" >> "$T"; }
# run <description> -- <command...>: logs command, merged stdout+stderr, and exit code.
run() {
  local desc="$1"; shift; [ "$1" = "--" ] && shift
  { printf '\n$ %s\n# %s\n' "$*" "$desc"; } >> "$T"
  local o n=0 a0; a0=$(access_n); o="$(timeout 180 "$@" 2>&1)"; LAST_RC=$?
  # Concurrent CLI runs share the user-global skill directory; retry that refusal and say so.
  while [ $n -lt 3 ] && [[ "$o" == *"Global asset inventory changed"* ]]; do n=$((n+1)); printf '[environment: concurrent global-asset refusal, retry %s]\n' $n >> "$T"; sleep 5; o="$(timeout 180 "$@" 2>&1)"; LAST_RC=$?; done
  LAST_OUT="$o"
  { printf '%s\n' "$o"; printf '[exit=%s]\n' "$LAST_RC"; } >> "$T"
  case "$*" in "$SK"*) charter_delta "$a0";; esac
  return 0
}
# sk <description> -- <spec-kitty args...>
sk() { local desc="$1"; shift; [ "$1" = "--" ] && shift; run "$desc" -- $SK "$@"; }
# sh <description> <shell string>  (for redirects, pipes, heredocs)
sh_() { local desc="$1"; shift; { printf '\n$ %s\n# %s\n' "$*" "$desc"; } >> "$T"
  local o a0; a0=$(access_n); o="$(bash -c "$*" 2>&1)"; LAST_RC=$?; LAST_OUT="$o"
  { printf '%s\n' "$o"; printf '[exit=%s]\n' "$LAST_RC"; } >> "$T"; case "$*" in *"$SK"*) charter_delta "$a0";; esac; }
jq_get() { python3 -c 'import sys,json
d=json.loads(sys.stdin.read()); 
for k in sys.argv[1].split("."): d=d[k]
print(d)' "$1"; }
# snapshot <name>: record on-disk state under out/<journey>/<label>/state/<name>.txt
snapshot() {
  local f="$OUT/state/$1.txt"
  {
    echo "== git log --oneline --all --decorate"; git log --oneline --all --decorate 2>&1
    echo "== git branch -a"; git branch -a 2>&1
    echo "== git worktree list"; git worktree list 2>&1
    echo "== git status --short"; git status --short 2>&1
    echo "== find .kittify kitty-specs kitty-ops .worktrees (files, sorted)"
    find .kittify kitty-specs kitty-ops .worktrees -type f 2>/dev/null | grep -v '/\.git/' | sort
    for e in $(find kitty-specs -name 'status.events.jsonl' 2>/dev/null | sort); do
      echo "== $e (event_type/lanes, one line per event)"
      python3 - "$e" <<'PY'
import sys,json
for i,l in enumerate(open(sys.argv[1])):
    l=l.strip()
    if not l: continue
    try: d=json.loads(l)
    except Exception as ex: print(i,"UNPARSEABLE:",l[:120]); continue
    p=d.get("payload") or {}
    a=d.get("actor"); a=a.get("tool") if isinstance(a,dict) else (p.get("actor") if isinstance(p,dict) else a)
    print(i, d.get("event_type") or d.get("kind") or "lane-transition", d.get("wp_id") or d.get("aggregate_id",""), (d.get("from_lane") or ""), "->", (d.get("to_lane") or ""), "force=%s"%d.get("force"), "reason=%s"%str(d.get("reason") or d.get("delta") or "")[:90], "actor=%s"%a)
PY
    done
    for s in $(find kitty-specs -name 'status.json' | sort); do echo "== $s"; python3 -c 'import json,sys;d=json.load(open(sys.argv[1]));print(json.dumps({k:d[k] for k in d if k!="work_packages"},sort_keys=True)[:600]);[print(" ",k,v.get("lane"),"force_count=%s"%v.get("force_count")) for k,v in sorted((d.get("work_packages") or {}).items())]' "$s" 2>&1; done
    for f2 in .kittify/canonical-events.jsonl; do [ -f $f2 ] && { echo "== $f2 (line count, event types)"; wc -l < $f2; python3 -c 'import sys,json,collections
c=collections.Counter()
for l in open(sys.argv[1]):
    try: c[json.loads(l).get("event_type","?")]+=1
    except Exception: c["UNPARSEABLE"]+=1
print(dict(c))' $f2; }; done
    ls kitty-ops 2>/dev/null && find kitty-ops -type f | sort | head -50
    # CLOCKWORK additions: full event log, status.json, provenance, meta, run-state files
    for e in $(find kitty-specs -name 'status.events.jsonl' 2>/dev/null | sort); do echo "== $e (every line, verbatim)"; cat "$e"; done
    for e in $(find kitty-specs -name 'status.json' -o -name 'provenance.yaml' -o -name 'meta.json' -o -name 'mission-events.jsonl' -o -name 'lanes.json' 2>/dev/null | sort); do echo "== $e (verbatim)"; cat "$e"; echo; done
    echo "== run-state candidates: .kittify/runtime, .kittify/derived, .kittify/workspaces, HOME/.kittify (files)"
    find .kittify/runtime .kittify/derived .kittify/workspaces .kittify/merge-state.json "$HOME/.kittify" -type f 2>/dev/null | grep -v -e '/skills/' -e '/cache/' | sort | head -200
    for e in $(find .kittify/runtime "$HOME/.kittify/runtime" -type f \( -name '*.json' -o -name '*.jsonl' -o -name '*.yaml' \) 2>/dev/null | sort | head -30); do echo "== $e (verbatim, first 200 lines)"; head -200 "$e"; echo; done
  } > "$f" 2>&1
}
# bootstrap_mission [mission-type]: init + create + spec + plan + two WPs (WP02 depends on WP01)
# + finalize-tasks + analysis report. Sets M (slug) and D (mission dir). Same content as J1.
bootstrap_mission() {
  local mt="${1:-software-dev}"
  sk "init project" -- init --ai claude --non-interactive
  b1_supply "$mt"
  sk "create mission" -- agent mission create greeter --mission-type "$mt" --json
  M="$(printf '%s' "$LAST_OUT" | python3 -c 'import sys,json
s=sys.stdin.read(); d=json.loads(s[s.index("{"):]); print(d["mission_slug"])')"; D="kitty-specs/$M"
  cat > "$D/spec.md" <<'X'
# Mission Specification: Greeter

## User Scenarios & Testing
As a user I want a greeting function and a CLI that uses it.

## Requirements
- FR-001: provide greet(name) returning "Hello, <name>!".
- FR-002: provide a CLI wrapper that prints the greeting.

## Success Criteria
- SC-001: greet("World") returns "Hello, World!".
X
  sh_ "commit spec" "git add -A && git commit -qm 'spec: greeter'"
  sk "setup-plan" -- agent mission setup-plan --mission "$M" --json
  printf '# Implementation Plan: Greeter\n\n## Summary\nAdd greet.py then cli.py.\n\n## Technical Context\nPython 3.\n\n## Project Structure\ngreet.py, cli.py\n' > "$D/plan.md"
  mkdir -p "$D/tasks"
  printf '# Work Packages: Greeter\n\n## WP01 - greet function\n- [ ] T001 Create greet.py\nDependencies: none\n\n## WP02 - CLI wrapper\n- [ ] T002 Create cli.py\nDependencies: WP01\n' > "$D/tasks.md"
  printf -- '---\nwork_package_id: WP01\ntitle: greet function\ndependencies: []\nrequirement_refs:\n- FR-001\nsubtasks:\n- T001\nauthoritative_surface: greet.py\nexecution_mode: code_change\ncreate_intent:\n- greet.py\nowned_files:\n- greet.py\n---\n# WP01\nCreate greet.py.\n' > "$D/tasks/WP01-greet-function.md"
  printf -- '---\nwork_package_id: WP02\ntitle: CLI wrapper\ndependencies:\n- WP01\nrequirement_refs:\n- FR-002\nsubtasks:\n- T002\nauthoritative_surface: cli.py\nexecution_mode: code_change\ncreate_intent:\n- cli.py\nowned_files:\n- cli.py\n---\n# WP02\nCreate cli.py.\n' > "$D/tasks/WP02-cli-wrapper.md"
  sh_ "commit plan+tasks" "git add -A && git commit -qm 'plan and tasks'"
  sk "finalize-tasks" -- agent mission finalize-tasks --mission "$M" --json
  sh_ "record analysis" "printf '# Analysis Report\n\nNo inconsistencies (fixture).\n' | $SK agent mission record-analysis --mission $M --input-file - --agent $IMPL"
}
# clone_repo <suffix>: copy the working repo to a sibling directory for a destructive experiment and cd there
make_pristine() { rm -rf "${WORK}-pristine"; cp -a "$WORK" "${WORK}-pristine"; note "pristine copy saved (experiments clone from it)"; }
clone_repo() { local src="$WORK"; [ -d "${WORK}-pristine" ] && src="${WORK}-pristine"; local n="${WORK}-$1"; rm -rf "$n"; cp -a "$src" "$n"; cd "$n"; note "experiment copy of ${src##*/} -> $n"; }
POLICY='{"orchestrator_id":"journey-driver","orchestrator_version":"0.0.0","agent_family":"journey","approval_mode":"supervised","sandbox_mode":"none","network_mode":"none","dangerous_flags":[]}'
back_repo() { cd "$WORK"; }
jend() { note "end"; proxy_stop; echo "transcript: $T"; }

# drive_next <mission> [max-iterations]: the agent's `next` loop. Calls `next --result success`;
# when blocked on "Required artifact missing: <file>" it writes a fixed fixture file into the mission
# directory and commits it, then calls again. Logs every emission into the transcript.
# Stops at a terminal kind, at an unresolvable block, or at max iterations. Sets DRIVE_END.
drive_next() {
  PROBE_SRC=""; PROBE_PUB=""
  local m="$1" max="${2:-25}" i=0 last="" same=0
  DRIVE_END="max-iterations"
  while [ $i -lt $max ]; do
    i=$((i+1))
    sk "next iteration $i" -- next --agent "$IMPL" --mission "$m" --result success --json
    local summ; summ="$(printf '%s' "$LAST_OUT" | python3 -c '
import sys,json
s=sys.stdin.read()
try:
    d=json.loads(s[s.index("{"):])
except Exception:
    print("UNPARSEABLE||"); sys.exit()
print("%s|%s|%s" % (d.get("kind"), d.get("step_id") or d.get("action") or d.get("mission_state"), d.get("reason") or ";".join(d.get("guard_failures") or [])))')"
    local kind="${summ%%|*}"; local rest="${summ#*|}"; local step="${rest%%|*}"; local reason="${rest#*|}"
    printf '# summary: kind=%s step=%s reason=%s\n' "$kind" "$step" "$reason" >> "$T"
    case "$kind" in
      terminal|done|complete|completed) DRIVE_END="terminal:$kind"; return 0;;
      UNPARSEABLE) DRIVE_END="unparseable"; return 0;;
      error) DRIVE_END="error"; return 0;;
    esac
    # B1 reports a failed step guard as kind=step with guard_failures (RC9: kind=blocked)
    if [ "$kind" = "blocked" ] || [ "$kind" = "decision_required" ] || { [ "$B1" = 1 ] && [ "$kind" = "step" ] && [ -n "$reason" ]; }; then
      local f; f="$(printf '%s' "$reason" | python3 -c 'import sys,re
m=re.search(r"artifact missing: ([^\s;,]+)",sys.stdin.read()); print(m.group(1) if m else "")')"
      if [ -n "$f" ] && [ "$reason" != "$last" ]; then
        last="$reason"
        [ "$B1" = 1 ] && f="$(printf '%s' "$f" | sed -e 's#\*\*/##' -e 's#\*#item1#g')"
        if [ "${f##*.}" = "csv" ]; then
          sh_ "author fixture artifact $f (csv with 3 sources)" "mkdir -p \$(dirname kitty-specs/$m/$f); printf 'source_id,citation,status\nS1,Source one,cited\nS2,Source two,cited\nS3,Source three,cited\n' > kitty-specs/$m/$f; git add -A; git commit -qm 'fixture: $f'"
          continue
        fi
        sh_ "author fixture artifact $f" "mkdir -p \$(dirname kitty-specs/$m/$f); printf '# %s\n\nFixture content authored by the journey script (deterministic).\n' '$f' > kitty-specs/$m/$f; git add -A; git commit -qm 'fixture: $f'"
        continue
      fi
      case "$reason" in
        *"Insufficient sources"*) if [ "${J4_PROBE:-1}" = "1" ] && [ -z "${PROBE_SRC:-}" ]; then PROBE_SRC=1
            sh_ "PROBE (not a supported path; no CLI writes this): hand-append 3 source_documented events to mission-events.jsonl" "for n in 1 2 3; do printf '{\"type\": \"source_documented\", \"id\": \"S%s\"}\n' \$n >> kitty-specs/$m/mission-events.jsonl; done; git add -A; git commit -qm 'probe: source_documented events'"; continue; fi;;
        *"Publication approval"*) if [ "${J4_PROBE:-1}" = "1" ] && [ -z "${PROBE_PUB:-}" ]; then PROBE_PUB=1
            sh_ "PROBE (not a supported path): hand-append gate_passed publication_approved event" "printf '{\"type\": \"gate_passed\", \"name\": \"publication_approved\"}\n' >> kitty-specs/$m/mission-events.jsonl; git add -A; git commit -qm 'probe: publication_approved gate'"; continue; fi;;
      esac
      same=$((same+1)); if [ $same -ge 2 ]; then DRIVE_END="stuck:$reason"; return 0; fi
    fi
  done
}

# subrepo <name>: start a fresh sibling git repo (own init) and cd into it; transcript stays the same.
subrepo() {
  WORK="$JROOT/work/$J-$LABEL-$1"; rm -rf "$WORK"; mkdir -p "$WORK"; cd "$WORK" || exit 99
  git init -q -b main; git config user.email "journey@example.invalid"; git config user.name "Journey Runner"
  echo "# journey $J $1" > README.md; git add README.md; git commit -qm "initial commit"
  note "fresh repo: $WORK"
}

# --- CLOCKWORK additions -----------------------------------------------------------------------
# jresume <journey> <label> [workdir-suffix]: continue an earlier journey's transcript in the same repo (no wipe).
jresume() { J="$1"; LABEL="$2"; OUT="$JROOT/out/$J/$LABEL"; WORK="$JROOT/work/$J-$LABEL${3:+-$3}"; T="$OUT/transcript.txt"; B1=1
  cd "$WORK" || exit 99; PPORT="${PROXY_PORT:?}"; ACCESS="$OUT/charter-access.log"
  python3 "$SCRIPTS/charter-proxy.py" "$PPORT" "$CHARTER_UPSTREAM" "$ACCESS" >/dev/null 2>&1 & PROXY_PID=$!
  export SPEC_KITTY_CHARTER_URL="http://127.0.0.1:$PPORT"; sleep 1; note "RESUMED transcript (script $0), proxy pid $PROXY_PID on $PPORT"; }
# nx <desc> <next args...>: call next --json, log a one-line summary, save the governance part of any prompt file.
NXN=0
nx() { local desc="$1"; shift; NXN=$((NXN+1)); sk "$desc" -- next "$@" --json
  NX_SUM="$(printf '%s' "$LAST_OUT" | python3 -c '
import sys,json
s=sys.stdin.read()
try:
    d=json.loads(s[s.index("{"):])
except Exception:
    print("UNPARSEABLE"); sys.exit()
keys=("kind","mission_state","step_id","action","wp_id","preview_step","reason","guard_failures","error_code","run_id","prompt_file","next_command")
print(json.dumps({k:d.get(k) for k in keys if d.get(k) not in (None,[],"")}))')"
  printf '# summary: %s\n' "$NX_SUM" >> "$T"
  NX_PROMPT="$(printf '%s' "$NX_SUM" | python3 -c 'import sys,json
try: print(json.loads(sys.stdin.read()).get("prompt_file") or "")
except Exception: print("")')"
  if [ -n "$NX_PROMPT" ] && [ -f "$NX_PROMPT" ]; then mkdir -p "$OUT/prompts"; cp "$NX_PROMPT" "$OUT/prompts/$(printf '%02d' $NXN)-$(basename "$NX_PROMPT")"
    { printf '# prompt file: %s (%s lines); lines mentioning governance:\n' "$NX_PROMPT" "$(wc -l < "$NX_PROMPT")"; grep -n -i -m 12 'governance\|Charter activation\|UNAVAILABLE' "$NX_PROMPT" | cut -c1-220 | sed 's/^/#   /'; } >> "$T"; fi; }
# lanes_now: one line of WP lanes from the event log (via the status board JSON view status.json), into the transcript
lanes_now() { sh_ "WP lanes now (status.json) + event count + mission-events count" "python3 -c \"import json,glob
for p in glob.glob('kitty-specs/*/status.json'):
    d=json.load(open(p)); print(p, {k:v.get('lane') for k,v in sorted(d.get('work_packages',{}).items())})\"; wc -l kitty-specs/*/status.events.jsonl kitty-specs/*/mission-events.jsonl 2>/dev/null | grep -v total; git log --oneline | wc -l"; }
spec_fixture() { cat > "$D/spec.md" <<'S'
# Mission Specification: Greeter

## User Scenarios & Testing
As a user I want a greeting function and a CLI that uses it.

## Requirements
- FR-001: provide greet(name) returning "Hello, <name>!".
- FR-002: provide a CLI wrapper that prints the greeting.

## Success Criteria
- SC-001: greet("World") returns "Hello, World!".
S
}
plan_fixture() { printf '# Implementation Plan: Greeter\n\n## Summary\nAdd greet.py then cli.py.\n\n## Technical Context\nPython 3.\n\n## Project Structure\ngreet.py, cli.py\n' > "$D/plan.md"; }
tasks_fixture() { mkdir -p "$D/tasks"
  printf '# Work Packages: Greeter\n\n## WP01 - greet function\n- [ ] T001 Create greet.py\nDependencies: none\n\n## WP02 - CLI wrapper\n- [ ] T002 Create cli.py\nDependencies: WP01\n' > "$D/tasks.md"
  printf -- '---\nwork_package_id: WP01\ntitle: greet function\ndependencies: []\nrequirement_refs:\n- FR-001\nsubtasks:\n- T001\nauthoritative_surface: greet.py\nexecution_mode: code_change\ncreate_intent:\n- greet.py\nowned_files:\n- greet.py\n---\n# WP01\nCreate greet.py.\n' > "$D/tasks/WP01-greet-function.md"
  printf -- '---\nwork_package_id: WP02\ntitle: CLI wrapper\ndependencies:\n- WP01\nrequirement_refs:\n- FR-002\nsubtasks:\n- T002\nauthoritative_surface: cli.py\nexecution_mode: code_change\ncreate_intent:\n- cli.py\nowned_files:\n- cli.py\n---\n# WP02\nCreate cli.py.\n' > "$D/tasks/WP02-cli-wrapper.md"; }
# wp_deliver <WPnn> <Tnnn> <file> <content>: claim, commit, mark, for_review, review-claim, approve (the G1 sequence)
wp_deliver() { local wp="$1" t="$2" f="$3"
  sk "claim + start $wp" -- agent action implement "$wp" --agent "$IMPL" --mission "$M"
  printf '%b' "$4" > "$f"
  sk "safe-commit $wp" -- safe-commit "$f" -m "feat($wp): $f" --to-branch "kitty/mission-$M"
  sk "mark $t done" -- agent tasks mark-status "$t" --wp "$wp" --status done --mission "$M" --agent "$IMPL"
  sk "$wp -> for_review" -- agent tasks move-task "$wp" --to for_review --mission "$M" --agent "$IMPL" --note Ready
  sk "review claim $wp" -- agent action review "$wp" --agent "$REV" --mission "$M"
  sk "approve $wp" -- agent tasks move-task "$wp" --to approved --mission "$M" --agent "$REV" --note "Review passed"; }
contracts_none() { sh_ "declare contracts none in meta.json" "python3 - <<PY
import json
p='kitty-specs/$M/meta.json'; d=json.load(open(p)); d['contracts']='none'; d['contracts_rationale']='fixture defines no interfaces'
json.dump(d,open(p,'w'),indent=2,sort_keys=True)
PY
git add -A && git commit -qm 'meta: contracts none'"; }
mission_slug_from_last() { printf '%s' "$LAST_OUT" | python3 -c 'import sys,json
s=sys.stdin.read(); d=json.loads(s[s.index("{"):]); print(d["mission_slug"])'; }
