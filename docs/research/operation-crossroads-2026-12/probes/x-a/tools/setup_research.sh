#!/usr/bin/env bash
# X-A: make a project with the research definition (+ work-unit/ lifecycle) supplied, one Mission, two units.
# usage: setup_research.sh <spec-kitty binary> <project dir>   -> prints the mission slug
set -u
SK=$1; PROJ=$2
XA=/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-a
rm -rf "$PROJ"; mkdir -p "$PROJ"; cd "$PROJ"
git init -q -b main . && git -c user.name=x -c user.email=x@example.invalid commit -q --allow-empty -m init
git config user.name xa; git config user.email xa@example.invalid
$SK init --ai claude --non-interactive --mission-type $XA/supplied/architectural-research >/dev/null 2>&1 || { echo "init failed" >&2; exit 1; }
OUT=$($SK agent mission create "inquiry" --mission-type architectural-research --friendly-name "Inquiry" --purpose-tldr "t" --purpose-context "c" --json 2>&1 | tail -1)
M=$(echo "$OUT" | python3 -c "import sys,json;print(json.load(sys.stdin)['mission_slug'])") || { echo "$OUT" >&2; exit 1; }
D=kitty-specs/$M
# Files the incumbent's finalize-tasks demands whatever the Mission Type (recorded in RECORD.md, step 1):
printf '# Spec\n\n## Functional Requirements\n\n- **FR-001**: The question is answered.\n' > $D/spec.md
printf '# Tasks\n\n## WP01 Line 1\n\n- [ ] T001 look (WP01)\n\n## WP02 Line 2\n\n- [ ] T002 look (WP02)\n' > $D/tasks.md
for n in 1 2; do cat > $D/tasks/WP0$n-line-$n.md <<EOT
---
work_package_id: "WP0$n"
title: "Line of inquiry $n"
dependencies: []
subtasks: []
authoritative_surface: "research/evidence/L$n/"
owned_files: ["research/evidence/L$n/**"]
execution_mode: planning_artifact
requirement_refs: ["FR-001"]
---

# Line of inquiry $n
EOT
done
git add -A >/dev/null; git commit -qm "units"
echo "$M"
