#!/usr/bin/env bash
# J5: a project-defined Mission Type whose steps are not software-development steps. Usage: [SK=...] ./j5-custom-mission-type.sh <label>
source "$(cd "$(dirname "$0")" && pwd)/lib.sh"; jinit j5 "${1:?label}"
sk "init project" -- init --ai claude --non-interactive
sh_ "topic branch (Ops cannot be recorded on main)" "git switch -q -c topic/custom"
note "A. field-study: frame -> investigate -> challenge -> publish -> retrospective"
sh_ "author .kittify/missions/field-study/mission.yaml" "mkdir -p .kittify/missions/field-study && cat > .kittify/missions/field-study/mission.yaml <<'X'
mission:
  key: field-study
  name: Field Study
  version: 0.1.0
  description: Frame, investigate, challenge, publish. No software steps.

steps:
  - id: frame
    title: Frame the question
    description: State the question and the scope.
    agent_profile: researcher-robbie
  - id: investigate
    title: Investigate
    description: Gather evidence.
    agent_profile: researcher-robbie
    depends_on: [frame]
  - id: challenge
    title: Challenge the findings
    description: Argue against the findings.
    agent_profile: reviewer-renata
    depends_on: [investigate]
  - id: publish
    title: Publish
    description: Write up.
    agent_profile: scribe-sally
    depends_on: [challenge]
  - id: retrospective
    title: Mission retrospective marker
    depends_on: [publish]
X
git add -A && git commit -qm 'custom mission definition'"
sk "mission-type list (is the custom type listed?)" -- mission-type list
sk "mission-type show field-study" -- mission-type show field-study
sk "agent mission create --mission-type field-study" -- agent mission create fs-create --mission-type field-study --json
sk "workflow list" -- workflow list
sk "mission-type run field-study" -- mission-type run field-study --mission fs1 --json
sk "next (query) before advancing" -- next --mission fs1 --json
for i in 1 2 3 4 5 6 7; do sk "next advance $i (no artifact written, no work done)" -- next --agent "$IMPL" --mission fs1 --result success --json; done
sh_ "prompt file the agent receives for a custom step" "f=\$(ls -t ~/.spec-kitty/spec-kitty-prompts/*/spec-kitty-step-challenge-*.md | head -1); echo \$f; cat \$f"
sk "next with --result failed (what does failure do?)" -- next --agent "$IMPL" --mission fs1 --result failed --json
sk "accept on a custom mission" -- accept --mission fs1 --actor "$REV" --mode local --json
sk "consolidate dry-run on a custom mission" -- agent mission consolidate --mission fs1 --dry-run
sk "agent status lifecycle" -- agent status lifecycle --mission fs1 --json
sh_ "what the run left on disk" "find kitty-specs/fs1 .kittify/runtime -type f | sort; cat .kittify/runtime/feature-runs.json; cat kitty-specs/fs1/meta.json"
snapshot 01-field-study
note "B. a step named implement (no WPs declared anywhere)"
sh_ "author impl-study" "mkdir -p .kittify/missions/impl-study && cat > .kittify/missions/impl-study/mission.yaml <<'X'
mission:
  key: impl-study
  name: Impl Study
  version: 0.1.0
  description: A research-like type with one step named implement.
steps:
  - id: frame
    title: Frame
    agent_profile: researcher-robbie
  - id: implement
    title: Implement (not software)
    agent_profile: researcher-robbie
    depends_on: [frame]
  - id: retrospective
    title: Retro
    depends_on: [implement]
X
git add -A && git commit -qm 'impl-study definition'"
sk "mission-type run impl-study" -- mission-type run impl-study --mission is1 --json
for i in 1 2 3 4 5; do sk "next advance $i" -- next --agent "$IMPL" --mission is1 --result success --json; done
snapshot 02-impl-study
note "C. definitions the loader should refuse"
sh_ "reserved key software-dev; missing retrospective; ambiguous binding; no binding" "
mkdir -p .kittify/missions/software-dev .kittify/missions/no-retro .kittify/missions/ambiguous .kittify/missions/unbound
printf 'mission:\n  key: software-dev\n  name: Shadow\n  version: 0.1.0\nsteps:\n  - id: frame\n    title: F\n    agent_profile: researcher-robbie\n  - id: retrospective\n    title: R\n    depends_on: [frame]\n' > .kittify/missions/software-dev/mission.yaml
printf 'mission:\n  key: no-retro\n  name: NoRetro\n  version: 0.1.0\nsteps:\n  - id: frame\n    title: F\n    agent_profile: researcher-robbie\n' > .kittify/missions/no-retro/mission.yaml
printf 'mission:\n  key: ambiguous\n  name: Amb\n  version: 0.1.0\nsteps:\n  - id: frame\n    title: F\n    agent_profile: researcher-robbie\n    contract_ref: some-contract\n  - id: retrospective\n    title: R\n    depends_on: [frame]\n' > .kittify/missions/ambiguous/mission.yaml
printf 'mission:\n  key: unbound\n  name: Unbound\n  version: 0.1.0\nsteps:\n  - id: frame\n    title: F\n  - id: retrospective\n    title: R\n    depends_on: [frame]\n' > .kittify/missions/unbound/mission.yaml
git add -A && git commit -qm 'bad definitions'"
for k in software-dev no-retro ambiguous unbound; do sk "mission-type run $k" -- mission-type run "$k" --mission "bad-$k" --json; done
note "D. a built-in id re-used with other steps (research with a 'frame' step)"
sh_ "author .kittify/overrides/missions/research/mission.yaml" "mkdir -p .kittify/overrides/missions/research && printf 'mission:\n  key: research\n  name: Research override\n  version: 0.1.0\nsteps:\n  - id: frame\n    title: F\n    agent_profile: researcher-robbie\n  - id: retrospective\n    title: R\n    depends_on: [frame]\n' > .kittify/overrides/missions/research/mission.yaml && git add -A && git commit -qm 'research override'"
sk "mission-type show research (does the override win?)" -- mission-type show research
sk "create research mission under the override" -- agent mission create ovr --mission-type research --json
OM="$(printf '%s' "$LAST_OUT" | python3 -c 'import sys,json
s=sys.stdin.read()
try: print(json.loads(s[s.index("{"):])["mission_slug"])
except Exception: print("")')"
[ -n "$OM" ] && { sk "next on overridden research" -- next --agent "$IMPL" --mission "$OM" --result success --json; sk "next 2" -- next --agent "$IMPL" --mission "$OM" --result success --json; }
note "E. the same custom run on main (Op-record protection)"
sh_ "switch to main" "git switch -q main && git merge -q --no-edit topic/custom 2>&1 | tail -1"
sk "mission-type run field-study on main" -- mission-type run field-study --mission onmain --json
sk "next on main" -- next --agent "$IMPL" --mission onmain --result success --json
sk "next on main again" -- next --agent "$IMPL" --mission onmain --result success --json
snapshot 03-final
jend
