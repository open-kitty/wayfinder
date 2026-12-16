"""Full Mission lifecycle through the CLI, as an agent would drive it. usage: lifecycle.py <src-dir> <tomb:0|1> <workdir> [topology]"""
import json, os, subprocess, sys, shutil
from pathlib import Path
S = Path(__file__).resolve().parents[1]
src, tomb, work = Path(sys.argv[1]), sys.argv[2] == "1", Path(sys.argv[3])
topology = sys.argv[4] if len(sys.argv) > 4 else "single_branch"
shutil.rmtree(work, ignore_errors=True); work.mkdir(parents=True)
env = dict(os.environ, HOME=str(work/"home"), XDG_CONFIG_HOME=str(work/"xc"), XDG_CACHE_HOME=str(work/"xcache"), XDG_DATA_HOME=str(work/"xd"),
           SPEC_KITTY_NO_UPGRADE_CHECK="1", SPEC_KITTY_NON_INTERACTIVE="1", SPEC_KITTY_NO_NAG="1", SPEC_KITTY_WORKTREE_REMOVAL_DELAY="0", NO_COLOR="1",
           PYTHONPATH=(f"{S}/tomb:" if tomb else "") + str(src) + (":" + os.environ["BDTH_EXTRA_PATH"] if os.environ.get("BDTH_EXTRA_PATH") else ""), TOMB_SRC=str(src), TOMB_LOG=str(work/"tomb.log"), TOMB_NEUTRAL=os.environ.get("BDTH_NEUTRAL", str(S/"neutral.py")))
for k in ("home","xc","xcache","xd"): (work/k).mkdir()
PY = "<core-venv>/bin/python"
repo = work/"repo"; repo.mkdir(); out = work/"out"; out.mkdir()
results = []
def git(*a, cwd=None): return subprocess.run(["git",*a], cwd=cwd or repo, check=True, capture_output=True, text=True, env=env).stdout.strip()
n = [0]
def sk(label, *a, cwd=None, ok=(0,)):
    n[0] += 1
    p = subprocess.run([PY,"-m","specify_cli",*a], cwd=cwd or repo, env=env, capture_output=True, text=True, timeout=600)
    (out/f"{n[0]:02d}-{label}.txt").write_text(f"$ spec-kitty {' '.join(a)}\nrc={p.returncode}\n--- stdout\n{p.stdout}\n--- stderr\n{p.stderr}")
    good = p.returncode in ok
    last = [l for l in (p.stdout+p.stderr).splitlines() if l.strip() and not l.lstrip().startswith(("File ","│","╭","╰","^"))][-3:]
    results.append((label, p.returncode, good))
    print(f"{'PASS' if good else 'FAIL'} rc={p.returncode} {label}" + ("" if good else "\n    " + "\n    ".join(x[:220] for x in last)), flush=True)
    return p
def js(p):
    t = p.stdout; return json.JSONDecoder().raw_decode(t[t.index("{"):])[0]
for a in (("init","-q","-b","trunk"),("config","user.name","QA"),("config","user.email","qa@example.invalid"),("config","commit.gpgsign","false"),("commit","-q","--allow-empty","-m","root")): git(*a)
sk("init","init","--ai","claude,codex","--non-interactive")
if os.environ.get("BDTH_POINTER"):
    (repo/".kittify"/"charter").mkdir(parents=True, exist_ok=True); (repo/".kittify"/"charter"/"charter-service.json").write_text(os.environ["BDTH_POINTER"] + chr(10))
if git("status","--porcelain"): git("add","-A"); git("commit","-qm","init")
print("   init committed files:", len(git("ls-files").splitlines()))
git("checkout","-qb","dev")
for d in ("tests","docs"):
    (repo/d).mkdir(exist_ok=True); (repo/d/".gitkeep").write_text("")
git("add","-A"); git("commit","-qm","paths")
p = sk("create","agent","mission","create","demo","--mission-type","software-dev","--topology",topology,"--target-branch","dev","--friendly-name","demo","--purpose-tldr","demo","--purpose-context","Fixture.","--json")
try: slug = str(js(p)["mission_slug"])
except Exception: print("cannot continue: no mission"); sys.exit(1)
fd = repo/"kitty-specs"/slug
sk("next-query","next","--agent","claude","--mission",slug,"--json")
(fd/"spec.md").write_text("# Spec\n\n## Requirements\n\n- **FR-001**: things work.\n")
(fd/"plan.md").write_text("# Plan\n\nModules.\n")
(fd/"tasks").mkdir(exist_ok=True)
(fd/"contracts").mkdir(exist_ok=True); (fd/"contracts"/".gitkeep").write_text("")
(fd/"tasks.md").write_text("# Tasks\n\n## Work Package WP01: WP01\n\n**Dependencies**: None\n\nRequirement refs: FR-001\n\n- [ ] T001 do\n\n")
(fd/"tasks"/"WP01-a.md").write_text("---\nwork_package_id: WP01\ntitle: WP01\ndependencies: []\nrequirement_refs: [FR-001]\nauthoritative_surface: src/demo/\nowned_files:\n  - src/demo/**\nsubtasks:\n  - T001\n---\n# WP01\n\n- [ ] T001 do\n")
git("add","-A"); git("commit","-qm","planning")
sk("finalize-tasks","agent","mission","finalize-tasks","--mission",slug,"--json")
body = work/"analysis.md"; body.write_text("---\nschema: analysis-findings/v1\nfindings: []\ncounts: {critical: 0, high: 0, medium: 0, low: 0, info: 0}\nverdict_hint: ready\n---\n# Analysis\n\nNo blocking findings.\n")
sk("record-analysis","agent","mission","record-analysis","--mission",slug,"--input-file",str(body),"--json")
if git("status","--porcelain"): git("add","-A"); git("commit","-qm","residue")
sk("status","agent","tasks","status","--mission",slug)
p = sk("implement","agent","action","implement","WP01","--mission",slug,"--agent","claude")
(out/"IMPLEMENT_PROMPT.txt").write_text(p.stdout)
ws = repo
wts = sorted((repo/".worktrees").glob("*-lane-*")) if (repo/".worktrees").exists() else []
if wts: ws = wts[0]
(ws/"src"/"demo").mkdir(parents=True, exist_ok=True); (ws/"src"/"demo"/"a.py").write_text("X = 1\n")
git("add","-A",cwd=ws); git("commit","-qm","feat(WP01): implement",cwd=ws)
sk("mark-status","agent","tasks","mark-status","T001","--wp","WP01","--status","done","--mission",slug, cwd=ws)
sk("to-for_review","agent","tasks","move-task","WP01","--to","for_review","--mission",slug,"--agent","claude", cwd=ws)
p = sk("review","agent","action","review","WP01","--mission",slug,"--agent","reviewer-bot")
(out/"REVIEW_PROMPT.txt").write_text(p.stdout)
sk("to-approved","agent","tasks","move-task","WP01","--to","approved","--mission",slug,"--agent","reviewer-bot","--note","LGTM")
sk("status2","agent","tasks","status","--mission",slug)
sk("acceptance-verdict","agent","acceptance-verdict","--mission",slug,"--criterion","FR-001","--result","pass","--actor","operator","--evidence","qa")
sk("accept","accept","--mission",slug,"--json", ok=(0,))
sk("consolidate","consolidate","--mission",slug)
print("   target has change:", (subprocess.run(["git","show","dev:src/demo/a.py"],cwd=repo,capture_output=True,text=True).returncode==0))
sk("doctor","doctor")
subprocess.run(["git","checkout","-q","dev"],cwd=repo,env=env)
sk("upgrade-dry","upgrade","--dry-run")
sk("charter-context","charter","context","--action","implement","--json")
sk("dispatch","dispatch","fix a typo","--profile","implementer-ivan")
tl = work/"tomb.log"
if tl.exists():
    import collections
    c = collections.Counter(tuple(l.split("\t")[:2]) for l in tl.read_text().splitlines() if not ("Role." in l or "ArtifactKind." in l or "migration_id" in l))
    print("--- neutral answers used:"); [print("   ",v,k[1]) for k,v in sorted(c.items()) if k[0]=="NEUTRAL"]
    print("--- governance reached (tripped):"); [print("   ",v,k[0],k[1]) for k,v in sorted(c.items()) if k[0]!="NEUTRAL"]
print("SUMMARY", sum(g for *_,g in results), "/", len(results))
