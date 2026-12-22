"""Usage: probe.py CASE HOSTBIN. Fresh project per case; Orchestrator source unedited."""
import sys,os,json,subprocess,shutil
from pathlib import Path
R=Path(__file__).resolve().parent.parent/'repo'; sys.path[:0]=[str(R),str(R/'src')]
case,host=sys.argv[1:3]; os.environ['SK_ORCH_E2E_SPEC_KITTY_BIN']=host
from tests.e2e import harness as H
D='/home/user/open-kitty/open-packs/packs/foundation/missions/software-dev'
T=Path(__file__).resolve().parent/'probe'/case; shutil.rmtree(T,ignore_errors=True); T.mkdir(parents=True)
b,x=H.create_spec_kitty_wrapper(T); env=H.make_base_env(b,x); H.install_fake_agents(b)
p=H.seed_minimal_spec_kitty_project(T,bin_dir=b,env=env); M=p.mission_slug
def run(*a,cwd=None,n=700,show=True):
    r=subprocess.run(a,cwd=cwd or p.root,env=env,capture_output=True,text=True)
    if show: print('$',' '.join(a)[:170],'\n  rc',r.returncode,(r.stdout.strip() or r.stderr.strip())[:n].replace('\n',' '),flush=True)
    return r
def git(*a): return run('git',*a,show=False)
def record(): run('spec-kitty','mission-type','record',M,D,'--json'); git('add','-A'); git('commit','-qm','record definition')
POL=json.dumps(dict(orchestrator_id='probe',orchestrator_version='0',agent_family='claude',approval_mode='supervised',sandbox_mode='workspace_write',network_mode='none',dangerous_flags=[]))
def api(v,*a,actor='claude:m1:implementer-ivan'): return run('spec-kitty','orchestrator-api',v,'--mission',M,'--wp','WP01','--actor',actor,'--policy',POL,*a,n=420)
if 'deffirst' in case: record()
if case.startswith('orch'):
    r=run(sys.executable,'-m','spec_kitty_orchestrator.cli.main','orchestrate','--mission',M,'--impl-agent','claude-code','--review-agent','codex','--max-concurrent','1','--repo-root',str(p.root),n=100)
    print('  tail:',(r.stdout+r.stderr)[-350:].replace('\n',' '))
else:   # control: same Core verbs, driven here instead of by the Orchestrator
    rev='codex:m2:reviewer-renata' if 'distinct' in case else 'claude:m1:implementer-ivan'
    d=json.loads(api('start-implementation').stdout)['data']; w=Path(d['workspace_path'])
    (w/'src').mkdir(exist_ok=True); (w/'src/wp01_impl.py').write_text("def status() -> str:\n    return 'x'\n")
    run('git','add','src/wp01_impl.py',cwd=w,show=False); run('git','commit','-qm','feat(WP01): x',cwd=w,show=False)
    run('spec-kitty','agent','tasks','mark-status','T001','--status','done','--mission',M,'--json',cwd=w,n=120)
    api('transition','--to','for_review')
    api('start-review','--review-ref','r1',actor=rev)
    rr=json.dumps(dict(reviewer=rev,verdict='approved',reference='r1')); ev=json.dumps(dict(review=json.loads(rr)))
    api('transition','--to','approved' if 'approved' in case else 'done','--review-ref','r1','--review-result-json',rr,'--evidence-json',ev,actor=rev)
print('LANE',H.final_wp_lane(p.mission_dir))
(p.mission_dir/'plan.md').write_text('# Plan\n\nScratch plan.\n'); git('add','-A'); git('commit','-qm','plan')
A=('spec-kitty','accept','--mission',M,'--lenient','--json')
def accept(tag):
    r=run(*A,show=False)
    try: j=json.loads(r.stdout)
    except Exception: j={'raw':(r.stdout+r.stderr)[-500:]}
    print('ACCEPT',tag,'rc',r.returncode,j.get('error_code'),'|',str(j.get('error') or j)[:600],flush=True)
accept('as-is')
if 'deflater' in case: record(); accept('after recording the definition')
