#!/usr/bin/env bash
# compare.sh <journey> <labelA> <labelB>  -- diff two runs' transcripts and state listings after normalisation.
# Normalises: ULIDs (26-char Crockford, incl. 8-char mid8 suffix of slugs), ISO timestamps, git SHAs (7-40 hex),
# absolute work/prompt paths, PIDs, UUID/hex run ids, process ids, "0h old" ages, box-drawing table widths.
# Usage: ./compare.sh j1 rc9 merged     (exit 0 = identical after normalisation)
set -u
J="${1:?journey id e.g. j1}"; A="${2:?label A}"; B="${3:?label B}"
R="$(cd "$(dirname "$0")" && pwd)/out/$J"
norm() {
  python3 - "$@" <<'PY'
import re,sys
t=open(sys.argv[1],errors='replace').read()
t=re.sub(r'/tmp/claude-0/[^\s"\']*?/journeys/work/[^\s"\'/]+',r'<WORK>',t)
t=re.sub(r'/root/\.spec-kitty/[^\s"\']+',r'<PROMPTFILE>',t)
t=re.sub(r'/tmp/spec-kitty-review-prompts/[^\s"\']+',r'<PROMPTFILE>',t)
t=re.sub(r'\b[0-9A-HJKMNP-TV-Z]{26}\b','<ULID>',t)
t=re.sub(r'(?<=-)[0-9A-HJKMNP-TV-Z]{8}\b','<MID8>',t)
t=re.sub(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?(Z|[+-]\d\d:\d\d)?','<TS>',t)
t=re.sub(r'\b[0-9a-f]{32}\b','<HEX32>',t)
t=re.sub(r'\b[0-9a-f]{7,40}\b',lambda m:'<SHA>' if re.search(r'\d',m.group(0)) and re.search(r'[a-f]',m.group(0)) else m.group(0),t)
t=re.sub(r'corr-<HEX32>|corr-[0-9a-f]+','corr-<ID>',t)
t=re.sub(r'(PID: |shell_pid": |shell_pid_created_at": ")\d[\d.]*',r'\1<PID>',t)
t=re.sub(r'/tmp/j2-feedback-\d+\.md','/tmp/j2-feedback-<N>.md',t)
t=re.sub(r'/tmp/j6-derived-before-\d+','/tmp/j6-derived-before-<N>',t)
t=re.sub(r'\([0-9.]+h old\)','(<AGE>)',t)
t=re.sub(r'[─━│┃┏┓┗┛┡┩└┘┌┐╭╮╰╯╇╈┳┻╋┼├┤┬┴═║]+',' ',t)
t=re.sub(r'[ \t]+',' ',t)
t=re.sub(r'\d{4}-\d\d-\d\d','<DATE>',t)
sys.stdout.write(t)
PY
}
status=0
for f in transcript.txt; do
  diff -u <(norm "$R/$A/$f") <(norm "$R/$B/$f") > "$R/diff-$A-vs-$B.transcript.diff" && echo "transcript: identical after normalisation" || { echo "transcript: DIFFERS -> $R/diff-$A-vs-$B.transcript.diff ($(grep -c '^[-+][^-+]' "$R/diff-$A-vs-$B.transcript.diff") changed lines)"; status=1; }
done
for s in "$R/$A/state/"*.txt; do n="$(basename "$s")"; [ -f "$R/$B/state/$n" ] || { echo "state/$n: missing in $B"; status=1; continue; }
  diff -u <(norm "$s") <(norm "$R/$B/state/$n") > "$R/diff-$A-vs-$B.state-$n.diff" && rm -f "$R/diff-$A-vs-$B.state-$n.diff" || { echo "state/$n: DIFFERS -> $R/diff-$A-vs-$B.state-$n.diff"; status=1; }
done
exit $status
