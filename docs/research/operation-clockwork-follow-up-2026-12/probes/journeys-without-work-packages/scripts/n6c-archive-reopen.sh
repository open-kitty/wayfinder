#!/usr/bin/env bash
# N6c: third attempt at `archive create` / `mission reopen`, now with their required options
# (n6 used --mission, n6b omitted --by/--reason: both runner errors, exit 2, nothing written).
source "$(cd "$(dirname "$0")" && pwd)/lib-nw.sh"; jinit n6c
cd "$NW/work/n6-result"; M="$(ls kitty-specs | head -1)"; note "repo n6-result (Mission $M blocked after next --result failed; mid-flight)"
sk "archive create <mid-flight blocked mission>" -- archive create "$M" --by journey-operator --reason "trial: abandon a blocked non-WP Mission" --json
sh_ "state" "git status --short | head; git log --oneline -3; tail -1 kitty-specs/$M/status.events.jsonl | cut -c1-400; ls kitty-specs; find . -path ./.git -prune -o -iname '*archiv*' -print | head"
sk "archive list" -- archive list
sk "next (query) after archive attempt" -- next --mission "$M" --json
cd "$NW/work/n2-documentation"; M="$(ls kitty-specs | head -1)"; note "repo n2-documentation (Mission $M: next reported terminal; accept refused; tree left dirty by the terminal call)"
sk "archive create <terminal-by-next mission>" -- archive create "$M" --by journey-operator --reason "trial: archive a non-WP Mission that next calls done" --json
sh_ "state" "git status --short | head; git log --oneline -3; tail -1 kitty-specs/$M/status.events.jsonl | cut -c1-400; find . -path ./.git -prune -o -iname '*archiv*' -print | head"
sk "archive list" -- archive list
cd "$NW/work/n6-close"; M="$(ls kitty-specs | head -1)"; note "repo n6-close (Mission $M discarded)"
sk "mission reopen <discarded mission>" -- mission reopen "$M" --reason "trial: reopen a discarded non-WP Mission" --json
sh_ "state" "git status --short | head; git branch -a"
jend
