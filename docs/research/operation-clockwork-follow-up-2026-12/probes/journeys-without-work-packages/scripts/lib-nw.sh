#!/usr/bin/env bash
# Shared helpers for the Clockwork follow-up "nw" journeys. Source, do not run.
# Adapted from Operation Crossroads probes/journeys/lib.sh (transcript format, snapshot, drive_next).
# Every journey: fresh scratch repo(s) under nw/work/, transcript under nw/out/<journey>/transcript.txt,
# Charter API exchanges under nw/out/<journey>/charter/NN-<name>.{req,hdr,body}.
TR=/tmp/claude-0/s/948274972839/scratchpad/trials
NW="$TR/nw"
export HOME="${NW_HOME:-$TR/home-nw}"
export SK="$TR/venv-core/bin/spec-kitty"
export SPEC_KITTY_NO_UPGRADE_CHECK=1 SPEC_KITTY_NON_INTERACTIVE=1 GIT_TERMINAL_PROMPT=0
export NO_COLOR=1 TERM=dumb COLUMNS=200
CH_BASE="${CH_BASE:-http://127.0.0.1:18080}"
CH_TOKEN_FILE="${CH_TOKEN_FILE:-$TR/composition/token}"
export SPEC_KITTY_CHARTER_URL="$CH_BASE"
export SPEC_KITTY_CHARTER_TOKEN_FILE="$CH_TOKEN_FILE"
API="$CH_BASE/api/v1"
IMPL="claude:opus:python-pedro"
REV="codex:gpt:reviewer-renata"

jinit() {  # jinit <journey>
  J="$1"
  OUT="$NW/out/$J"; rm -rf "$OUT"; mkdir -p "$OUT/state" "$OUT/charter"
  T="$OUT/transcript.txt"; : > "$T"; CN=0
  note "journey=$J SK=$SK HOME=$HOME"
  note "cli version: $($SK --version 2>&1 | head -1)"
  note "charter: $CH_BASE token-file=$CH_TOKEN_FILE"
}
newrepo() {  # newrepo <name>: fresh git repo nw/work/<name>, cd into it
  WORK="$NW/work/$1"; rm -rf "$WORK"; mkdir -p "$WORK"; cd "$WORK" || exit 99
  git init -q -b main
  git config user.email "journey@example.invalid"; git config user.name "Journey Runner"
  echo "# journey $J $1" > README.md; git add README.md; git commit -qm "initial commit"
  note "fresh repo: $WORK"
}
note() { printf '\n##### %s\n' "$*" >> "$T"; }
run() {
  local desc="$1"; shift; [ "$1" = "--" ] && shift
  { printf '\n$ %s\n# %s\n' "$*" "$desc"; } >> "$T"
  local o n=0; o="$(timeout 180 "$@" 2>&1)"; LAST_RC=$?
  while [ $n -lt 3 ] && [[ "$o" == *"Global asset inventory changed"* ]]; do n=$((n+1)); printf '[environment: concurrent global-asset refusal, retry %s]\n' $n >> "$T"; sleep 5; o="$(timeout 180 "$@" 2>&1)"; LAST_RC=$?; done
  LAST_OUT="$o"
  { printf '%s\n' "$o"; printf '[exit=%s]\n' "$LAST_RC"; } >> "$T"
  return 0
}
sk() { local desc="$1"; shift; [ "$1" = "--" ] && shift; run "$desc" -- $SK "$@"; }
sh_() { local desc="$1"; shift; { printf '\n$ %s\n# %s\n' "$*" "$desc"; } >> "$T"
  local o; o="$(bash -c "$*" 2>&1)"; LAST_RC=$?; LAST_OUT="$o"
  { printf '%s\n' "$o"; printf '[exit=%s]\n' "$LAST_RC"; } >> "$T"; }

# capi <name> <METHOD> <path-or-url> [extra curl args...]
# Records request (.req), response headers (.hdr), body (.body); logs status line, ETag/Location and
# the body (first 1500 chars) into the transcript. Sets C_STATUS, C_BODY (file), C_ETAG, C_LOCATION.
capi() {
  local name="$1" method="$2" path="$3"; shift 3
  CN=$((CN+1)); local base; base="$OUT/charter/$(printf '%02d' $CN)-$name"
  local url="$path"; case "$path" in http*) ;; *) url="$API$path";; esac
  { printf 'curl -sS -X %s %q -H "Authorization: Bearer <token>"' "$method" "$url"; local a; for a in "$@"; do printf ' %q' "$a"; done; printf '\n'; } > "$base.req"
  curl -sS -X "$method" "$url" -H "Authorization: Bearer $(cat "$CH_TOKEN_FILE")" "$@" -D "$base.hdr" -o "$base.body" 2> "$base.err"; local rc=$?
  [ -s "$base.err" ] || rm -f "$base.err"
  C_STATUS="$(head -1 "$base.hdr" 2>/dev/null | tr -d '\r' | awk '{print $2}')"
  C_ETAG="$(tr -d '\r' < "$base.hdr" 2>/dev/null | awk -F': ' 'tolower($1)=="etag" {print $2}')"
  C_LOCATION="$(tr -d '\r' < "$base.hdr" 2>/dev/null | awk -F': ' 'tolower($1)=="location" {print $2}')"
  C_BODY="$base.body"
  { printf '\n$ %s\n# CHARTER API: %s  (files: %s.{req,hdr,body})\n' "$(cat "$base.req")" "$name" "${base#$NW/}"
    printf 'HTTP %s  etag=%s location=%s  body-bytes=%s\n' "$C_STATUS" "$C_ETAG" "$C_LOCATION" "$(wc -c < "$base.body" 2>/dev/null)"
    head -c 1500 "$base.body" 2>/dev/null; printf '\n[curl-exit=%s http=%s]\n' "$rc" "$C_STATUS"; } >> "$T"
}
# activation_rev <id>: sets REV_ETAG to the activation's current revision
activation_rev() { capi "get-activation-$1" GET "/activations/$1"; REV_ETAG="$C_ETAG"; }
# mk_activation <id> <packs-json-array>
mk_activation() {
  capi "delete-old-$1" DELETE "/activations/$1"   # only ever our own nw-* ids; fresh start
  capi "create-activation-$1" PUT "/activations/$1" -H 'If-None-Match: *' -H 'Content-Type: application/json' -d "{\"schemaVersion\": 2, \"packs\": $2}"
  REV_ETAG="$C_ETAG"
}
# select_art <activation> <kind> <artifactId>
select_art() {
  activation_rev "$1"
  capi "select-$2-$3" PUT "/activations/$1/selections/$2/$3" -H "If-Match: $REV_ETAG" -H 'Content-Type: application/json' -d '{}'
}
connect() {  # connect <activation-id>: write + commit the pointer
  mkdir -p .kittify/charter
  printf '{\n  "activation_id": "%s",\n  "revision": "adopted",\n  "on_unavailable": "refuse"\n}\n' "$1" > .kittify/charter/charter-service.json
  sh_ "connect project to Charter activation $1 (commit the pointer)" "cat .kittify/charter/charter-service.json; git add -A; git commit -qm 'connect to charter activation $1'; git log --oneline | head -3"
}
slug_of() { printf '%s' "$LAST_OUT" | python3 -c 'import sys,json
s=sys.stdin.read()
try: print(json.loads(s[s.index("{"):])["mission_slug"])
except Exception: print("")'; }

snapshot() {
  local f="$OUT/state/$1.txt"
  {
    echo "== pwd"; pwd
    echo "== git log --oneline --all --decorate"; git log --oneline --all --decorate 2>&1
    echo "== git branch -a"; git branch -a 2>&1
    echo "== git worktree list"; git worktree list 2>&1
    echo "== git status --short"; git status --short 2>&1
    echo "== git status --short --ignored (ignored entries only)"; git status --short --ignored 2>&1 | grep '^!!'
    echo "== find .kittify kitty-specs kitty-ops .worktrees (files, sorted; mission-type/ definition files collapsed)"
    find .kittify kitty-specs kitty-ops .worktrees -type f 2>/dev/null | grep -v '/\.git/' | sort
    for e in $(find kitty-specs -name 'status.events.jsonl' -o -name 'mission-events.jsonl' 2>/dev/null | sort); do
      echo "== $e (raw)"; cat "$e"
    done
    for s in $(find kitty-specs -name 'status.json' -o -name 'meta.json' | sort); do echo "== $s"; cat "$s"; echo; done
    for r in $(find .kittify/runtime -type f 2>/dev/null | sort); do echo "== $r"; head -c 4000 "$r"; echo; done
    echo "== HOME state ($HOME) files touching this repo or runtime"
    find "$HOME/.kittify" "$HOME/.spec-kitty" -type f 2>/dev/null | grep -v -e '/skills/' -e '/cache/' | sort | head -80
  } > "$f" 2>&1
}

# drive_next <mission> [max-iterations]: `next --result success` loop with a fixed-text performer.
# Satisfies "Required artifact missing: <file>" by writing a fixture; PROBE hand-appends are marked.
drive_next() {
  local m="$1" max="${2:-25}" i=0 last="" same=0
  DRIVE_END="max-iterations"
  while [ $i -lt $max ]; do
    i=$((i+1)); NEXT_N=$((${NEXT_N:-0}+1))
    sk "next call $NEXT_N (advance, --result success)" -- next --agent "$IMPL" --mission "$m" --result success --json
    local summ; summ="$(printf '%s' "$LAST_OUT" | python3 -c '
import sys,json
s=sys.stdin.read()
try:
    d=json.loads(s[s.index("{"):])
except Exception:
    print("UNPARSEABLE|||"); sys.exit()
gf=d.get("guard_failures") or []
print("%s|%s|%s|%s" % (d.get("kind"), d.get("step_id") or d.get("action") or d.get("mission_state"), d.get("prompt_file"), d.get("reason") or ";".join(str(x) for x in gf)))')"
    local kind="${summ%%|*}"; local rest="${summ#*|}"; local step="${rest%%|*}"; rest="${rest#*|}"; local pf="${rest%%|*}"; local reason="${rest#*|}"
    printf '# summary: call=%s rc=%s kind=%s step=%s prompt_file=%s reason=%s\n' "$NEXT_N" "$LAST_RC" "$kind" "$step" "$pf" "$reason" >> "$T"
    printf '%s|%s|%s|%s|%s|%s\n' "$NEXT_N" "$LAST_RC" "$kind" "$step" "$pf" "$reason" >> "$OUT/state/next-calls-$m.txt"
    sh_ "what that call left in the work tree" "git status --short | head -12"
    case "$kind" in
      terminal|done|complete|completed) DRIVE_END="terminal:$kind"; return 0;;
      UNPARSEABLE) DRIVE_END="unparseable"; return 0;;
      error) DRIVE_END="error:$reason"; return 0;;
    esac
    if [ -n "$reason" ]; then
      local f; f="$(printf '%s' "$reason" | python3 -c 'import sys,re
m=re.search(r"artifact missing: ([^\s;,]+)",sys.stdin.read()); print(m.group(1) if m else "")')"
      if [ -n "$f" ] && [ "$reason" != "$last" ]; then
        last="$reason"
        f="$(printf '%s' "$f" | sed -e 's#\*\*/##' -e 's#\*#item1#g')"
        if [ "${f##*.}" = "csv" ]; then
          sh_ "PERFORMER (fixed text): author $f (csv with 3 sources)" "mkdir -p \$(dirname kitty-specs/$m/$f); printf 'source_id,citation,status\nS1,Source one,cited\nS2,Source two,cited\nS3,Source three,cited\n' > kitty-specs/$m/$f; git add -A; git commit -qm 'fixture: $f'"
          continue
        fi
        sh_ "PERFORMER (fixed text): author $f" "mkdir -p \$(dirname kitty-specs/$m/$f); printf '# %s\n\nFixture content authored by the journey script (deterministic).\n' '$f' > kitty-specs/$m/$f; git add -A; git commit -qm 'fixture: $f'"
        continue
      fi
      case "$reason" in
        *"Insufficient sources"*) if [ "${NW_PROBE:-1}" = "1" ] && [ -z "${PROBE_SRC:-}" ]; then PROBE_SRC=1
            sh_ "PROBE (not a supported path; no CLI writes this): hand-append 3 source_documented events to mission-events.jsonl" "for n in 1 2 3; do printf '{\"type\": \"source_documented\", \"id\": \"S%s\"}\n' \$n >> kitty-specs/$m/mission-events.jsonl; done; git add -A; git commit -qm 'probe: source_documented events'"; continue; fi;;
        *"Publication approval"*) if [ "${NW_PROBE:-1}" = "1" ] && [ -z "${PROBE_PUB:-}" ]; then PROBE_PUB=1
            sh_ "PROBE (not a supported path): hand-append gate_passed publication_approved event" "printf '{\"type\": \"gate_passed\", \"name\": \"publication_approved\"}\n' >> kitty-specs/$m/mission-events.jsonl; git add -A; git commit -qm 'probe: publication_approved gate'"; continue; fi;;
      esac
      same=$((same+1)); if [ $same -ge 2 ]; then DRIVE_END="stuck:$reason"; return 0; fi
    else
      sh_ "commit what the step left (performer commits its work)" "git add -A; git commit -qm 'after next call $NEXT_N' 2>&1 | tail -1; true"
    fi
  done
}
# after_drive <mission>: what the record says at the end
after_drive() {
  local m="$1"
  sk "next (query mode) after the drive" -- next --mission "$m" --json
  sk "status board" -- agent tasks status --mission "$m"
  sk "lifecycle" -- agent status lifecycle --mission "$m" --json
  sk "accept" -- accept --mission "$m" --actor "$REV" --mode local --json
  if [ "${ACCEPT_TWICE:-0}" = 1 ]; then
    sh_ "PERFORMER: commit what the terminal call left (retrospective.yaml, status.events.jsonl, kitty-ops)" "git add -A; git commit -qm 'after terminal' 2>&1 | tail -1; git status --short | head -5"
    sk "accept again, clean tree" -- accept --mission "$m" --actor "$REV" --mode local --json
    sh_ "what accept wrote" "git status --short | head -8; git log --oneline -3; tail -2 kitty-specs/$m/status.events.jsonl | cut -c1-500; grep -n 'accept' kitty-specs/$m/meta.json"
    sk "lifecycle after accept" -- agent status lifecycle --mission "$m" --json
  fi
  sk "consolidate dry-run" -- agent mission consolidate --mission "$m" --dry-run
  sk "mission close (no --discard)" -- mission close --mission "$m"
  sh_ "mission files (definition copy excluded)" "find kitty-specs/$m -type f -not -path '*/mission-type/*' | sort"
  sh_ "mission-events.jsonl" "cat kitty-specs/$m/mission-events.jsonl 2>&1 | cut -c1-600"
  sh_ "status.events.jsonl / status.json / meta.json" "for f in status.events.jsonl status.json meta.json; do echo \"== \$f\"; cat kitty-specs/$m/\$f 2>&1 | cut -c1-1500; echo; done"
  sh_ "run state outside the mission dir" "find .kittify/runtime -type f 2>/dev/null | sort; for f in \$(find .kittify/runtime -maxdepth 1 -type f 2>/dev/null); do echo \"== \$f\"; cat \$f; echo; done; git check-ignore -v .kittify/runtime 2>&1"
  sh_ "worktrees and branches" "git worktree list; git branch -a; git status --short | head"
}
jend() { note "end"; echo "transcript: $T"; }

# use_charter <base-url> <token-file>: point both the curl helper and the CLI at another Charter instance
use_charter() { CH_BASE="$1"; CH_TOKEN_FILE="$2"; API="$CH_BASE/api/v1"; export SPEC_KITTY_CHARTER_URL="$CH_BASE" SPEC_KITTY_CHARTER_TOKEN_FILE="$CH_TOKEN_FILE"; note "charter now: $CH_BASE token-file=$CH_TOKEN_FILE"; }
# register_pack <packId> <archive.tgz>: PUT the archive, poll the registration to its end. Sets REG_STATE.
register_pack() {
  capi "register-$1" PUT "/packs/$1" -H 'Content-Type: application/gzip' --data-binary "@$2"
  REG_STATE="http-$C_STATUS"
  [ "$C_STATUS" = 202 ] || return 0
  local loc="$C_LOCATION" n=0
  while [ $n -lt 30 ]; do n=$((n+1))
    capi "registration-status-$1-poll$n" GET "$CH_BASE$loc"
    REG_STATE="$(jq -r .state "$C_BODY" 2>/dev/null)"
    case "$REG_STATE" in succeeded|refused) break;; esac; sleep 1
  done
  sh_ "registration end state (full status body)" "jq . '$C_BODY'"
}

# run_type <mission-type> <repo-name> <pack-missions-dir>: fresh repo connected to $ACT, create, drive, record.
run_type() {
  local MT="$1" PKM="$3"; NEXT_N=0; PROBE_SRC=""; PROBE_PUB=""
  note "CORE: Mission of type $MT"
  newrepo "$2"
  sk "init project" -- init --ai claude --non-interactive
  connect "$ACT"
  sk "create $MT mission" -- agent mission create "probe-$MT" --mission-type "$MT" --json
  M="$(slug_of)"
  [ -n "$M" ] || { echo "$MT: create refused" >> "$OUT/state/drive-end.txt"; return 0; }
  sh_ "what create recorded" "find kitty-specs/$M -type f | sort; echo == provenance; cat kitty-specs/$M/mission-type/provenance.yaml; echo == recorded definition; cat kitty-specs/$M/mission-type/*.mission-type.yaml"
  sh_ "field-by-field: pack source definition vs what Core recorded" "python3 - '$PKM/$MT/$MT.mission-type.yaml' kitty-specs/$M/mission-type/$MT.mission-type.yaml <<'PY'
import sys,yaml,json
a=yaml.safe_load(open(sys.argv[1])); b=yaml.safe_load(open(sys.argv[2]))
def walk(x,y,p=''):
    if isinstance(x,dict) and isinstance(y,dict):
        for k in sorted(set(x)|set(y)):
            if k not in y: print('ONLY IN PACK   ',p+'/'+k,'=',json.dumps(x[k])[:120])
            elif k not in x: print('ONLY IN RECORD ',p+'/'+k,'=',json.dumps(y[k])[:120])
            else: walk(x[k],y[k],p+'/'+k)
    elif isinstance(x,list) and isinstance(y,list) and len(x)==len(y):
        for i,(u,v) in enumerate(zip(x,y)): walk(u,v,p+'[%d]'%i)
    elif x!=y: print('DIFFERENT      ',p,':',json.dumps(x)[:100],'->',json.dumps(y)[:100])
walk(a,b); print('top-level keys pack  :',sorted(a)); print('top-level keys record:',sorted(b))
PY"
  sh_ "commit scaffold (spec.md is whatever create scaffolded; no performer text)" "wc -c kitty-specs/$M/spec.md; git add -A; git commit -qm 'scaffold: $MT'; git status --short | head"
  sk "next (query mode) at start" -- next --mission "$M" --json
  drive_next "$M" "${RUN_MAX:-14}"
  echo "$MT: DRIVE_END=$DRIVE_END" >> "$OUT/state/drive-end.txt"
  after_drive "$M"
  snapshot "end-$MT"
}
