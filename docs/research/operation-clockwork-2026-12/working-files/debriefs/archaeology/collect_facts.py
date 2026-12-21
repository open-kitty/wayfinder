#!/usr/bin/env python3
"""Derive the archaeology debrief's counts from the landed pages, not by hand.

Not the pack's window/scope collector (this is neither a window nor a milestone
report). It reads the two pages at a named commit on Wayfinder main, the opposed
review's working file and the landing review's comment, and confirms the pull
request through the GitHub REST API. Output: meta, metrics, valid_refs.
"""
import json, re, subprocess, sys
REPO = "/home/user/wayfinder"
COMMIT = sys.argv[1]
D = "docs/research/operation-clockwork-2026-12"
def sh(*a):
    return subprocess.run(a, capture_output=True, text=True, check=True).stdout
def show(path):
    return sh("git", "-C", REPO, "show", f"{COMMIT}:{path}")
page, ev = show(f"{D}/implementation-archaeology.md"), show(f"{D}/execution-traces.md")
def between(text, a, b):
    return text.split(a, 1)[1].split(b, 1)[0]
pins = between(page, "| What | Repository | State | Commit | Commit date |", "\n\n")
core_states = len(re.findall(r"^\| Core, (?:released|current|Saving Grace) ", pins, re.M))
questions = re.findall(r"^- \*\*(Q\d+)\.", between(page, "## 10. Questions reserved", "## 11."), re.M)
q1_rows = [l for l in between(page, "**Evidence for Q1.**", "**Evidence for decisions already open.**").splitlines()
           if l.startswith("| ") and not l.startswith("| A definition") and not l.startswith("|---")]
open_rows = [l for l in between(page, "**Evidence for decisions already open.**", "**Observations for Core's maintainers.**").splitlines()
             if l.startswith("| ") and not l.startswith("| Open decision") and not l.startswith("|---")]
scenarios = re.findall(r"^\| \*\*(\d)\. ", between(page, "## 7. Scenarios", "## 8."), re.M)
reproduced = re.findall(r"^- \*\*\[Reproduced\]\*\*", between(page, "**Observations for Core's maintainers.**", "## 11."), re.M)
m = re.search(r"of ([\d,]+)\s+source lines", page); orch_lines = m.group(1)
review = open("/tmp/claude-0/s/050426965370/scratchpad/reports/archaeology-opposed-review.md").read()
ids = re.findall(r"^### ([BSDM])\d+\.", review, re.M)
sev = {k: ids.count(k) for k in "BSDM"}
bordering = len(re.findall(r"^### B\d+\..*(?:BORDERING|bordering)", review, re.M))
quot = re.search(r"(\d+) of (\d+) quotations exact", page)
pr = json.loads(sh("gh", "api", "repos/open-kitty/wayfinder/pulls/110"))
assert pr["merged"] and pr["merge_commit_sha"].startswith(COMMIT), (pr["merged"], pr["merge_commit_sha"])
comments = json.loads(sh("gh", "api", "repos/open-kitty/wayfinder/issues/110/comments"))
landing = next(c["body"] for c in comments if c["body"].startswith("## Landing review"))
landing_cites = int(re.search(r"\*\*Citations: sound\.\*\* (\d+) were checked", landing).group(1))
landing_should = len(re.findall(r"^\d\. \*\*", between(landing, "**Should-fix:**", "**Nits:**"), re.M))
refs = sorted(set(re.findall(r"#\d+(?![0-9A-Fa-f])", page + ev)) | {f"#{pr['number']}"}, key=lambda r: int(r[1:]))
meta = {"mode": "record", "repo": "open-kitty/wayfinder", "commit": pr["merge_commit_sha"], "branch": "main",
        "pull_request": pr["number"], "merged_at": pr["merged_at"]}
metrics = {
    "core_states": core_states, "questions_new": len(questions), "q1_capabilities": len(q1_rows),
    "open_decisions_with_evidence": len(open_rows), "scenarios": len(scenarios), "reproduced": len(reproduced),
    "orchestrator_source_lines": orch_lines,
    "review_findings": sum(sev.values()), "review_b": sev["B"], "review_bordering": bordering,
    "review_blocking": sev["B"] - bordering, "review_substantive": sev["S"], "review_dissent": sev["D"], "review_minor": sev["M"],
    "quotations_exact": int(quot.group(1)), "quotations_checked": int(quot.group(2)),
    "landing_citations_checked": landing_cites, "landing_should_fix": landing_should,
}
meta["method"] = (
    f"Not a window or milestone report, and the pack's collector was not run. Counts were taken by script from the two "
    f"archaeology pages on {meta['repo']} {meta['branch']} at {meta['commit'][:7]} (pull request #{meta['pull_request']}, "
    f"merged {meta['merged_at'][:10]}), from the opposed review's working file and from the landing review's comment on "
    f"that pull request: {metrics['core_states']} states of Core, {metrics['questions_new']} new questions, "
    f"{metrics['review_findings']} opposed-review findings ({metrics['review_blocking']} blocking, "
    f"{metrics['review_bordering']} bordering on blocking, {metrics['review_substantive']} substantive, "
    f"{metrics['review_dissent']} dissent, {metrics['review_minor']} minor), {metrics['landing_citations_checked']} citations in the landing review."
)
json.dump({"meta": meta, "metrics": metrics, "valid_refs": refs}, open("facts.json", "w"), indent=2)
print(json.dumps(metrics)); print(refs); print(meta["method"])
