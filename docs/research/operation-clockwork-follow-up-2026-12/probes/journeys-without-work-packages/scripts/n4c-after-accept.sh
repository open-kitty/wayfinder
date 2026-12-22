#!/usr/bin/env bash
# N4c: what follows a successful acceptance of a Mission without work packages (repo n4b-review-art, the only
# run where `accept` answered ok). Also two supplementary Charter reads for N3 (kinds taxonomy path, mission-type listing).
source "$(cd "$(dirname "$0")" && pwd)/lib-nw.sh"; jinit n4c
use_charter http://127.0.0.1:18082 "$NW/charter2.token"
capi "offering-kinds (the taxonomy is at /offering/kinds; out/n3 asked /kinds and got 404)" GET /offering/kinds
sh_ "taxonomy rows for lifecycle, guard, asset, mission_type" "jq -c '.. | objects | select((.kind? // .id? // \"\") as \$k | [\"lifecycle\",\"guard\",\"asset\",\"mission_type\"] | index(\$k))' '$C_BODY' | cut -c1-500 | head -8"
capi "nw-probe mission types" GET "/activations/nw-probe/artifacts?kind=mission_type"
sh_ "nw-probe mission-type items" "jq -r '.items[] | \"\(.artifactId) pack=\(.packId) level=\(.level) state=\(.state) reason=\(.reason)\"' '$C_BODY'"
cd "$NW/work/n4b-review-art"; M="$(ls kitty-specs | head -1)"; note "repo n4b-review-art, Mission $M (accepted in out/n4b)"
sk "consolidate --dry-run (the command accept's instructions name)" -- consolidate --mission "$M" --dry-run --json
sk "consolidate --skip-lanes --dry-run" -- consolidate --mission "$M" --skip-lanes --dry-run --json
if [ "$LAST_RC" = 0 ]; then
  sk "consolidate --skip-lanes (real; local only, no push, origin check off: the scratch repo has no remote)" -- consolidate --mission "$M" --skip-lanes --yes --origin-check off
fi
sh_ "state after consolidate attempts" "git status --short | head; git branch -a; git log --oneline --all --decorate | head -8; grep -n 'merged\|accept_commit\|baseline' kitty-specs/$M/meta.json 2>/dev/null | head; python3 -c 'import json,sys
for l in open(sys.argv[1]):
    d=json.loads(l); print(\" \", d.get(\"event_type\") or d.get(\"kind\") or sorted(d)[:5])' kitty-specs/$M/status.events.jsonl 2>&1"
sk "mission close" -- mission close --mission "$M" --json
sk "archive create" -- archive create "$M" --by journey-operator --reason "trial: archive an accepted non-WP Mission" --json
sk "lifecycle" -- agent status lifecycle --mission "$M" --json
sk "next (query)" -- next --mission "$M" --json
sh_ "final state" "git status --short | head; git branch -a; git log --oneline --all --decorate | head -8; ls kitty-specs 2>&1"
snapshot end
jend
