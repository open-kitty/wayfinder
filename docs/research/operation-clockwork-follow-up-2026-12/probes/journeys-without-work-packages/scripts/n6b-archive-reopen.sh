#!/usr/bin/env bash
# N6b: n6-cancel.sh called `archive create` and `mission reopen` with --mission; both take a positional
# argument (script error, exit 2 in out/n6). Same calls, positional, on the repos n6 and n1 left.
source "$(cd "$(dirname "$0")" && pwd)/lib-nw.sh"; jinit n6b
sk "help: archive create" -- archive create --help
sk "help: mission reopen" -- mission reopen --help
cd "$NW/work/n6-close"; M="$(ls kitty-specs | head -1)"; note "repo n6-close (Mission $M discarded by mission close --discard --force)"
sk "archive create <discarded mission>" -- archive create "$M"
sk "mission reopen <discarded mission>" -- mission reopen "$M"
sh_ "state" "git status --short | head; git branch -a; git for-each-ref refs/spec-kitty; find kitty-specs -maxdepth 3 | head"
cd "$NW/work/n6-result"; M="$(ls kitty-specs | head -1)"; note "repo n6-result (Mission $M blocked after next --result failed)"
sk "archive create <mid-flight blocked mission>" -- archive create "$M"
sh_ "state" "git status --short | head; git log --oneline -2"
cd "$NW/work/n1-research"; M="$(ls kitty-specs | head -1)"; note "repo n1-research (Mission $M: next reported terminal; accept refused)"
sk "archive create <terminal-by-next mission>" -- archive create "$M"
sh_ "state" "git status --short | head; git log --oneline -2; tail -1 kitty-specs/$M/status.events.jsonl | cut -c1-300"
jend
