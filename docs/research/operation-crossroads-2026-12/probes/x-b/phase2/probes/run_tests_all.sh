#!/bin/sh
# Full phase-1/1b test suite (39 tests) on the unchanged consumer, once per adapter.
cd /tmp/claude-0/s/766853066813/scratchpad/crossroads/x-b/phase2/consumer
for a in definition_freeze dependency_graph workspace status_store; do
  start=$(date +%s)
  XB_MISSION_TYPES=/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-b/phase2/out/definition_freeze/mission-types XB_ADAPTER=$a PYTHONPATH=/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-b/phase2/site:/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-b/phase2:/tmp/claude-0/s/766853066813/scratchpad/crossroads/x-b/phase2/consumer \
    /tmp/claude-0/s/766853066813/scratchpad/crossroads/x-b/phase2/venv/bin/python -m unittest discover -s tests > /tmp/claude-0/s/766853066813/scratchpad/crossroads/x-b/phase2/out/tests-$a.txt 2>&1
  echo "$a: exit $? in $(( $(date +%s) - start ))s: $(grep -E '^Ran|^OK|^FAILED' /tmp/claude-0/s/766853066813/scratchpad/crossroads/x-b/phase2/out/tests-$a.txt | tr '\n' ' ')"
done
