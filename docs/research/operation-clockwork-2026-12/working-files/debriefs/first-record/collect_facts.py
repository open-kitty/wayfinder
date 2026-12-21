#!/usr/bin/env python3
"""Derive the debrief's counts from the committed research record, not by hand.

Not the pack's window/scope collector (this is neither a window nor a milestone
report). It reads the record at a named commit and the review working file, and
confirms the pull request through the GitHub REST API. Its output has the same
two keys the renderer needs: meta and valid_refs.
"""
import json, re, subprocess, sys
REPO = "/home/user/wayfinder"
COMMIT = sys.argv[1]
D = "docs/research/operation-clockwork-2026-12"
def show(path):
    return subprocess.run(["git", "-C", REPO, "show", f"{COMMIT}:{path}"], capture_output=True, text=True, check=True).stdout
readme, ext = show(f"{D}/README.md"), show(f"{D}/external-systems.md")
systems = [h for h in re.findall(r"^## (.+)$", ext, re.M) if h in ("Kestra", "Garrison", "Muster", "Studio")]
questions = re.findall(r"^- \*\*(Q\d+)\.", readme, re.M)
readings = re.findall(r"^- \*\*On [^*]+\.\*\*", readme.split("## 6. Candidate readings")[1].split("## 7.")[0], re.M)
review = open("/tmp/claude-0/s/050426965370/scratchpad/reports/opposed-review.md").read()
ids = re.findall(r"^### ([BSDM])\d+\.", review, re.M)
sev = {k: ids.count(k) for k in "BSDM"}
keystone = re.findall(r"\bD(\d+)\b", readme.split("## 7. Reconciliation")[1].split("## 8.")[0])
pr = json.loads(subprocess.run(["gh", "api", "repos/open-kitty/wayfinder/pulls/103"], capture_output=True, text=True, check=True).stdout)
assert pr["head"]["sha"].startswith(COMMIT), (pr["head"]["sha"], COMMIT)
meta = {
    "mode": "record",
    "repo": "open-kitty/wayfinder",
    "commit": pr["head"]["sha"],
    "branch": pr["head"]["ref"],
    "pull_request": pr["number"],
    "pull_request_draft": pr["draft"],
    "as_of": pr["updated_at"],
}
metrics = {
    "systems_read": len(systems),
    "questions_for_architect": len(questions),
    "candidate_readings": len(readings),
    "review_findings": sum(sev.values()),
    "review_blocking": sev["B"],
    "review_substantive": sev["S"],
    "review_dissent": sev["D"],
    "review_minor": sev["M"],
    "keystone_decisions_named": len(set(keystone)),
}
meta["method"] = (
    f"Not a window or milestone report, and the pack's collector was not run. Counts were taken by script from the "
    f"research record on {meta['repo']} at {meta['commit'][:7]} (branch {meta['branch']}, draft pull request "
    f"#{meta['pull_request']}, as of {meta['as_of']}) and from the opposed review's working file: "
    f"{metrics['systems_read']} systems, {metrics['questions_for_architect']} questions, "
    f"{metrics['review_findings']} review findings ({metrics['review_blocking']} blocking, "
    f"{metrics['review_substantive']} substantive, {metrics['review_dissent']} dissent, {metrics['review_minor']} minor)."
)
json.dump({"meta": meta, "metrics": metrics, "valid_refs": [f"#{pr['number']}"]}, open("facts.json", "w"), indent=2)
print(json.dumps(metrics), meta["method"], sep="\n")
