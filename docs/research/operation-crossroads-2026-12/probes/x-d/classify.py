"""Hand classification of the 100 sampled tests -> table.md + counts. One reader, so no second-rater check.
fields: id | entry | asserts | guarantee | transfer | thin? | knowledge
entry: CLI / API (orchestrator-api command) / FILE (one call over an on-disk project format) / INT internal symbol / MOCK internal symbol with patched internals or call assertion / REPO this repository's own source, CI or test tooling
transfer: F fixture changes only; R same assertion, act or arrangement rewritten; N not at all"""
import json,math,collections
C='''
S1|INT|structure: two lock helpers give the same lock path|-|N||legacy bare-directory coordination Missions have two names, so two locks
S2|MOCK|call not made (spy raises)|-|N||
S3|INT|outcome: event list reduces to the expected standing per package|-|R||
S4|INT|outcome: a missing part of `--agent a:b:c:d` stays absent, not invented|R2 (who made the attempt)|R||#2861: a made-up default was recorded as fact
S5|INT|structure: placement seam raises its typed error|-|N||
S6|INT|structure: private name composer|-|N||
S7|INT|outcome: a claim with no window is reported "not recorded", not guessed|R3, R4|R||
S8|FILE|outcome: a bare slug naming one Mission resolves|-|R|thin|#4723: ambiguity collapsed into "not found"
S9|FILE|outcome: the planned performer is never shown as the actual one|R2, R3|R|thin|
S10|INT|outcome: seven status readers agree from every directory and checkout state|-|R||readers diverged by current directory
L1|INT|outcome: a diamond of dependencies keeps the middle two parallel|R8|R||
L2|MOCK|call not made (spy) and no private ref|-|N||a broad except hid the call
L3|MOCK|structure: private parser over faked git output|-|N||#1860: modern branches silently excluded
L4|INT|outcome: a landing is refused when a checkout hides files|R4|R||sparse checkout hides files from a landing
L5|MOCK|outcome: if the record cannot be written, the merge is undone|R1|R||POSIX post-commit hook has already moved the ref
L6|INT|structure: helper edge case|-|N||
L7|INT|structure: private branch-name composer|-|N||
L8|INT|structure: dictionary keys of an internal class|-|N||
L9|CLI|outcome: the commit handed to review is recorded|R4|R||a foreign git hook occupies the slot
L10|INT|structure: golden branch name|-|N||#1949
C1|MOCK|outcome: acceptance blocks when the target branch differs|R4|R||
C2|INT|structure: list from a private helper is unchanged|-|N||
C3|FILE|outcome: an explicit target wins over the recorded one|-|R|thin|merge once landed on the wrong branch
C4|INT|structure: private field reader|-|N||
C5|INT|structure: private window base|-|N||#7300
C6|INT|outcome: findings keep their grade label when printed|-|R||Rich silently drops `[high]` as markup
C7|CLI|outcome: a refused bookkeeping commit stops the landing with its cause and files|R1|F||#5651: a user's commit-msg hook refuses the tool's own commit
C8|INT|structure: every internal ref move was reported to an internal gate|-|N||
C9|INT|structure: private restore-target map|-|N||an operator commits between two attempts
C10|INT|outcome: which commit opened the work an approval covers|R4|R||migration seeds must not count as a claim
N1|REPO|structure: scanner self-test on imports|-|N||
N2|FILE|outcome: a run in flight keeps the definition it started with|E8, R1|R|thin|
N3|FILE|outcome: a project supplies a definition only from its own directory|R10|R|thin|
N4|MOCK|outcome: health check reports nothing missing after commands went global|-|R||#1794: the empty directory stays behind
N5|MOCK|structure: placement seam with a faked state|-|N||
N6|INT|structure: two engine functions agree|-|N||
N7|MOCK|structure: number of constructor calls|-|N||
N8|INT|structure: a constant is re-exported by identity|-|N||
N9|INT|structure: exact snapshot of remedy text|-|N||
N10|INT|none useful: "no network" in the name, only `kind in (...)` asserted|(names R12, does not assert it)|N||
U1|INT|structure: helper edge case|-|N||
U2|INT|outcome: a failed upgrade puts the version stamp back|E9|R||#4275: a failed upgrade looked done
U3|CLI|outcome: repair records the base before the work, not the live tip|R4, E9|F||#7210: the live tip empties the evidence window
U4|MOCK|outcome: no commit on a detached HEAD|-|R||`git branch --show-current` prints an empty line
U5|MOCK|outcome: a source install is recognised|-|R||
U6|MOCK|structure: field equals sys.executable|-|N||
U7|CLI|outcome: unknown worktree refused, exit 2, nothing written in four checkouts|E9|F||
U8|INT|outcome: a base commit no longer reachable is refused, with the way out|R4|R||present-but-unreachable git object
U9|CLI|outcome: upgrade refused where no review would cover its commit; nothing written; recovery named|R4, review of record|F||approvals staled by an upgrade commit
U10|INT|outcome: only the migration's own deletions are committed, not the operator's|E9|R||#5443
X1|INT|structure: private signal|-|N||
X2|CLI|outcome (weak): `--force` is still accepted|-|F||
X3|CLI|outcome: two read commands create nothing|-|F||#5113
X4|CLI|outcome: refuses to prune without proof; the printed commands work when run, and keep the tip|R3|R||paths with a space; no /proc
X5|MOCK|call not made (four internals patched)|R1 (claimed)|R||
X6|INT|structure: private cleanup helper|-|N||
X7|MOCK|outcome: guard error reaches the user as exit 1|-|R||
X8|MOCK|outcome: implementer cannot approve own work|review of record, R3|R||
X9|CLI|outcome: error envelope on stdout, empty stderr|-|F||#160
X10|INT|outcome: printed verdict commands carry the reviewer's identity|review of record|R||#4670: agent verdicts recorded as the human's
O1|API|outcome: an error after the write is reported as done, since it was|R1, R3|R||SK-93 swallowed exception but written
O2|INT|outcome: the workspace reported is the target branch|-|R||
O3|API|outcome: consolidation lands the file on the target|-|F||
O4|API|outcome: a lock timeout becomes an envelope with a code|-|R||#5642
O5|INT|outcome: bad package metadata becomes an envelope|-|R||
O6|INT|outcome: a destroyed branch refuses and is not silently recreated|R1|R||#4889 (P0): lost work restarted empty; second caller bypassed the guard
O7|INT|outcome: landing that changes another Mission's records is refused|R1|R||#7930
O8|API|outcome: consolidation refuses on out-of-date review evidence|R5|F||a teammate's rejection was already on the remote
O9|API|outcome: empty body gives its own error code|-|F||
O10|API|outcome: response names the Mission|-|F||
E1|MOCK|structure: lock held at each internal step|-|N||announced events that were rolled back
E2|INT|outcome: personal data and session times never reach the log|(none in the yardstick)|R||machine name, home path
E3|FILE|outcome: a damaged lane event is refused, not skipped|E9|R|thin|two writers share one log; skipping by missing field would hide damage
E4|INT|structure: retired mirror switch|-|N||
E5|INT|outcome: merging two logs loses no line and changes no byte|R1|R||
E6|MOCK|call made on a mock|-|N||
E7|INT|structure: re-entrant lock and internal enum|-|N||
E8|INT|outcome: work cannot be sent back without a reason|R5, S9|R||
E9|REPO|structure: named functions still call a named helper|-|N||#5513
E10|INT|structure: private role classifier|-|N||
A1|REPO|structure: exemption list of a term scanner|-|N||
A2|REPO|structure: dead-code scanner self-test|-|N||
A3|REPO|structure: cache of the test collection|-|N||
A4|REPO|structure: two allow lists are disjoint|-|N||#3030: 1,322 events of five projects sent without consent
A5|REPO|structure: kernel names no upper layer|-|N||
A6|REPO|structure: CI routing|-|N||
A7|REPO|structure: CI routing|-|N||
A8|REPO|structure: loader of an allow list|-|N||
A9|REPO|structure: Makefile expression|-|N||
A10|INT|structure: four internal write paths give the same ref|-|N||
Z1|FILE|outcome: a malformed setting is refused by name|-|R|thin|
Z2|REPO|structure: docs spelling tool|-|N||
Z3|FILE|outcome: an approved package whose last verdict is "changes requested" is flagged|R3, R4|R|thin|
Z4|INT|structure: git read cache|-|N||travels with the module `kernel.git`
Z5|INT|structure: parser of git output|-|N||bytes captured from git 2.43; travels with `kernel.git`
Z6|REPO|structure: release workflow order|-|N||
Z7|INT|structure: tracking-branch helper|-|N||travels with `kernel.git`
Z8|INT|outcome: discard does not claim success while a registration is left|R3|R||directory gone, git registration left
Z9|REPO|structure: CI gate script|-|N||
Z10|REPO|structure: marker text of an issue|-|N||
'''
rows=[l.split('|') for l in C.strip().splitlines()]; assert len(rows)==100 and all(len(r)==7 for r in rows),[r for r in rows if len(r)!=7]
S=json.load(open('sample.json'))['strata']; name={k[0]:k[2:] for k in S}; T={k[0]+str(i):t for k,v in S.items() for i,t in enumerate(v['sample'],1)}
def w(k,n,z=1.96):
    p=k/n;d=1+z*z/n;c=p+z*z/(2*n);h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n));return f"{100*(c-h)/d:.0f}-{100*(c+h)/d:.0f}%"
o=open('table.md','w'); st='SLCNUXOEAZ'
summ=[]
G=lambda r: r[3] not in('-',) and not r[3].startswith('(')
for s in st:
    R=[r for r in rows if r[0][0]==s]; k=next(x for x in S if x[0]==s)
    c=collections.Counter(r[4] for r in R); thin=sum(r[5]=='thin' for r in R)
    summ.append((s,name[s],S[k]['files'],S[k]['population'],c['F'],thin,c['R']-thin,c['N'],sum(G(r) for r in R),sum(G(r) and r[4]=='F' for r in R)))
    print(f"\n#### {s}. {name[s]} (10 of {S[k]['population']:,})\n\n| # | Test | Entry | What it asserts | Yardstick | Transfer | Knowledge written only here |\n|---|---|---|---|---|---|---|",file=o)
    for r in R:
        t=T[r[0]]; print(f"| {r[0]} | `{t['file'].removeprefix('tests/')}::{t['name']}` | {r[1]} | {r[2]} | {r[3]} | {r[4]}{' (thin)' if r[5] else ''} | {r[6] or '-'} |",file=o)
o.close()
print('| Stratum | Files / functions | F | R, thin | R, other | N | Asserts a yardstick guarantee | of those F |\n|---|---|---|---|---|---|---|---|')
for x in summ: print(f"| {x[0]}. {x[1]} | {x[2]} / {x[3]:,} | {x[4]} | {x[5]} | {x[6]} | {x[7]} | {x[8]} | {x[9]} |")
n9=[x for x in summ if x[0]!='Z']; t=[sum(x[i] for x in n9) for i in range(4,10)]; N=sum(x[3] for x in n9)
print('nine',t,'F',w(t[0],90),'F+thin',t[0]+t[1],w(t[0]+t[1],90),'F+R',sum(t[:3]),w(sum(t[:3]),90),'guar',t[4],w(t[4],90),'guarF',t[5],w(t[5],90))
print('weighted F',sum(x[3]*x[4]/10 for x in n9)/N,'F+thin',sum(x[3]*(x[4]+x[5])/10 for x in n9)/N,'F+R',sum(x[3]*(x[4]+x[5]+x[6])/10 for x in n9)/N)
print(collections.Counter(r[1] for r in rows if r[0][0]!='Z')); print('knowledge',sum(bool(r[6]) for r in rows if r[0][0]!='Z'))
print('knowledge in N',sum(bool(r[6]) and r[4]=='N' for r in rows if r[0][0]!='Z'))
