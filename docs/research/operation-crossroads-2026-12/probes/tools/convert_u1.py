import re
SRC='/tmp/claude-0/s/766853066813/scratchpad/crossroads/u1/03-needs-and-minimum-semantics.md'
OUT='/tmp/claude-0/s/766853066813/scratchpad/crossroads/draft/operation-crossroads-2026-12/needs-and-definition-semantics.md'
CH='9a1b'  # placeholder replaced below
CHARTER='e36af03d06a7ab1821002e1bf691d39cd3f0ad47'
t=open(SRC).read()
body=t.split('\n',2)[2]  # drop H1 + blank
D='../../architecture/domain/'
WP=D+'work-packages-and-execution.md'; OC=D+'operational-coordination.md'
GU=D+'guarantees.md'; DH=D+'decisions-and-operational-history.md'
C='../../context/'
HAND=C+'architect-handover-2026-12-21-keystone-consolidated.md'
ANS21=C+'architect-answers-2026-12-21-keystone-reconciliation.md#4-d8-the-executor-judges-the-definitions-conditions'
FA=C+'architect-answers-2026-12-12-first-assembly.md#2-silence-takeover-and-exclusivity'
HT=C+'architect-disposition-2026-12-11-hidden-treasure.md#decision-3--shared-work-semantics'
CD=C+'architect-disposition-2026-12-11-clear-deck.md#24-established-dependencies'
CONF=C+'architect-confirmation-2026-12-13-option-a.md'
ED=C+'architect-disposition-2026-12-17-event-horizon.md'
IA=C+'architect-disposition-2026-12-17-event-horizon-intended-architecture.md'
IA4=IA+'#3-seven-further-dispositions'
RUL=C+'architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md#1-the-six-rulings-as-relayed'
D18=C+'architect-direction-2026-12-18-event-horizon-reconciliation.md'
CLK=C+'architect-answers-2026-12-20-clockwork.md'
FB=C+'architect-disposition-2026-12-20-forward-bearings.md'
PROV=C+'architect-disposition-2026-12-19-provisioning-and-product-composition-answers.md'
KEY='../keystone-dispositions-2026-12/README.md'
A7='../../adr/0007-core-executes-work-and-consumes-established-governance.md'
OD='../../plans/open-decisions.md#whether-work-in-flight-keeps-its-definition'
ROAD='../../plans/roadmap.md#8-a-future-undertaking-definition-driven-transition-execution'
COMM='./commission.md#the-architects-dispositions-of-21-december-as-relayed'
D8=HAND+'#d8--definition-driven-undertaking-execution'
D7=HAND+'#d7--provider-discovery-and-unavailable-governance'
log=[]
def rep(old,new,scope=None,count=1):
    global body
    if scope:
        lines=body.split('\n'); hit=[i for i,l in enumerate(lines) if l.startswith(scope)]
        assert len(hit)==1,(scope,hit)
        l=lines[hit[0]]; assert old in l,(scope,old)
        lines[hit[0]]=l.replace(old,new,1); body='\n'.join(lines); return
    pat=re.compile(re.escape(old).replace('\\ ','[ \n]+'))
    n=len(pat.findall(body)); assert n==count,(old,n)
    body=pat.sub(lambda m:new,body)
# scratch references
rep('(`04-opposed-review.md`)','([record](./evidence/yardstick-opposed-review.md))')
rep('(`05-verification.md`)','([record](./evidence/yardstick-verification.md))')
rep('`01-journeys.md` (eight journeys','[the journeys record](./evidence/journeys.md) (eight journeys')
rep('`02-recorded-use.md` (the repositories','[the recorded-use record](./evidence/recorded-use.md) (the repositories')
rep('(`01-journeys.md`; each','([the journeys record](./evidence/journeys.md); each')
rep('(`02-recorded-use.md`):','([the recorded-use record](./evidence/recorded-use.md)):')
rep('narrative in `01-journeys.md`','narrative in [the journeys record](./evidence/journeys.md)')
rep('(`prep/05-rc9-journeys.md`)','([the RC9 journeys record](./evidence/rc9-journeys.md))')
rep('the supplying-side record (G1','[the supplying-side record](./supplying-side.md) (G1')
rep('the preparation record (24','[the preparation record](./evidence/prior-art.md) (24')
rep('The scratch spike X-B:','The scratch spike [X-B](./experiments.md) ([record](./evidence/x-b-record.md)):')
rep('X-B: the software control','[X-B](./experiments.md): the software control')
rep('X-B: after an override','[X-B](./experiments.md): after an override')
rep('(experiment X-C)','([experiment X-C](./supplying-side.md))')
rep('and the scratch spike framed','and the [scratch spike](./experiments.md) framed')
rep("Wayfinder's reference at `d01c443`","Wayfinder's reference at [`d01c443`](https://github.com/open-kitty/wayfinder/tree/d01c44323451766600022304c206dc3f9f0f7644/docs)")
rep('implementation.*','implementation. It is not architecture and not a decision.*') if False else None
# relay
rep('as the dispatcher relays it:',f'as [the dispatcher relays it]({COMM}):')
rep('(the dispatcher\'s summary of the Architect\'s disposition of 21 December;',f'([the dispatcher\'s summary]({COMM}) of the Architect\'s disposition of 21 December;')
rep('("review independence not weakened", as relayed)',f'("review independence not weakened", [as relayed]({COMM}))')
rep("that is the dispatcher's summary.",f"that is [the dispatcher's summary]({COMM}).")
# S1/§1
rep("Keystone D8's candidate sequence",f"Keystone [D8's candidate sequence]({D8})")
rep("Keystone's research named that step U1",f"Keystone's [research]({KEY}#17-recommended-follow-up-undertakings-and-a-sequence) named that step U1")
rep("Keystone's candidate semantics",f"Keystone's [candidate semantics]({KEY}#144-d8-definition-driven-undertaking-execution)")
rep('the issue 8382 point','the [issue 8382](https://github.com/open-kitty/spec-kitty/issues/8382) point')
# S0
rep("Architect's answer 4 of 21 December, on `architecture/domain/operational-coordination.md`",f"[Architect's answer 4 of 21 December]({ANS21}), on [`architecture/domain/operational-coordination.md`]({OC}#definition-driven-execution)")
rep('(Keystone research §12)',f'([Keystone research §12]({KEY}#12-method-limits-and-evidence))')
# R rows
rep('D8: "Preserve operational integrity"',f'[D8]({D8}): "Preserve operational integrity"','| R1 |')
rep('`work-packages-and-execution.md`, "Three things kept apart"',f'[`work-packages-and-execution.md`]({WP}#three-things-kept-apart), "Three things kept apart"','| R2 |')
rep('Decision 3 of 11 December',f'[Decision 3 of 11 December]({HT})','| R2 |')
rep('Invariants I-01 to I-05 (`guarantees.md`;',f'Invariants [I-01 to I-05]({GU}#semantic-invariants-i-01-to-i-08) ([`guarantees.md`]({GU});','| R3 |')
rep('on the work-packages page)',f'on [the work-packages page]({WP}#contribution-and-disposition))','| R3 |')
rep('I-02 and I-03 (Decided as direction)',f'[I-02 and I-03]({GU}#semantic-invariants-i-01-to-i-08) (Decided as direction)','| R4 |')
rep('"an acceptance names the identity of the content it accepted"',f'["an acceptance names the identity of the content it accepted"]({WP}#contribution-and-disposition)','| R4 |')
rep("Architect's confirmation of 13 December",f"[Architect's confirmation of 13 December]({CONF})",'| R5 |')
rep('`decisions-and-operational-history.md`',f'[`decisions-and-operational-history.md`]({DH}#legality-and-the-consistency-of-the-record)','| R5 |')
rep('Event Horizon D-2',f'[Event Horizon D-2]({ED}#d-2--event-admissibility)','| R5 |')
rep('the direction of 18 December',f'[the direction of 18 December]({D18})','| R5 |')
rep('on the work-packages page)',f'on [the work-packages page]({WP}#endings-and-what-follows))','| R5 |')
rep('(Decided; ADR-0008 Proposed)',f'(Decided; [ADR-0008](../../adr/0008-operational-coordination-decides-transitions-and-events-records-them.md) Proposed)','| R5 |')
rep('Five rules, Decided (answers of 12 December)',f'[Five rules]({WP}#silence-takeover-and-exclusivity), Decided ([answers of 12 December]({FA}))','| R6 |')
rep('Rules 2 and 5 (Decided)',f'[Rules 2 and 5]({WP}#silence-takeover-and-exclusivity) (Decided)','| R7 |')
rep('(`operational-coordination.md`, responsibilities)',f'([`operational-coordination.md`]({OC}#responsibilities), responsibilities)','| R7 |')
rep('`work-packages-and-execution.md`, Dependencies',f'[`work-packages-and-execution.md`]({WP}#dependencies), Dependencies','| R8 |')
rep('Clear Deck 2.4',f'[Clear Deck 2.4]({CD})','| R8 |')
rep('Dependencies: each meaning',f'[Dependencies]({WP}#dependencies): each meaning','| R9 |')
rep('Execution attempt: "Work',f'[Execution attempt]({WP}#execution-attempt): "Work','| R9 |')
rep('(both on the work-packages page)',f'(both on [the work-packages page]({WP}))','| R9 |')
rep('ADR-0007 §2 (accepted)',f'[ADR-0007 §2]({A7}#2-where-a-mission-type-definition-comes-from-d-1a) (accepted)','| R10 |')
rep('The agreed design of 17 December (Decided)',f'The [agreed design of 17 December]({IA}) (Decided)','| R11 |')
rep('INV-12 (Candidate)','[INV-12](../../architecture/invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step) (Candidate)','| R11 |')
rep('Handover of 21 December §1',f'[Handover of 21 December §1]({HAND}#1-executive-direction)','| R12 |')
rep('A2 of 19 December',f'[A2 of 19 December]({PROV})','| R12 |')
rep('ADR-0007 responsibility 5 (accepted)',f'[ADR-0007 responsibility 5]({A7}#1-cores-responsibility-d-1) (accepted)','| R12 |')
rep('Roadmap §8 (Decided)',f'[Roadmap §8]({ROAD}) (Decided)','| R13 |')
rep('D8 step 5',f'[D8]({D8}) step 5','| R13 |')
# S rows
rep('**Domain** (D8: "distinguish',f'**Domain** ([D8]({D8}): "distinguish','| S2 |')
rep('"Progression" on the work-packages page',f'"Progression" on [the work-packages page]({WP}#execution-attempt)','| S4 |')
rep('ruling 4 of 17 December',f'[ruling 4 of 17 December]({RUL})','| S5 |')
rep('the agreed design of 17 December, item 4, Decided',f'[the agreed design of 17 December]({IA4}), item 4, Decided','| S8 |')
rep('Event Horizon D-1 and D-4',f'[Event Horizon D-1 and D-4]({ED}#d-1--work-package-lifecycle-definitions)','| S8 |')
rep('on the work-packages page; the Architect\'s confirmation of 13 December',f'on [the work-packages page]({WP}#endings-and-what-follows); the [Architect\'s confirmation of 13 December]({CONF})','| S9 |')
rep('the endings table on the work-packages page',f'the endings table on [the work-packages page]({WP}#endings-and-what-follows)','| S12 |')
rep('Ruling 5 of 17 December',f'[Ruling 5 of 17 December]({RUL})','| S13 |')
rep('Event Horizon D-5: an override',f'[Event Horizon D-5]({ED}#d-5--overrides): an override','| S19 |')
rep('operational intelligibility, D-13',f'operational intelligibility, [D-13]({GU}#design-qualities-d-01-to-d-27)','| S19 |')
rep('Event Horizon D-5, Decided',f'[Event Horizon D-5]({ED}#d-5--overrides), Decided','| S20 |')
rep('Representation deferred (ruling 5)',f'Representation deferred ([ruling 5]({RUL}))','| S20 |')
rep('(decisions and operational history)',f'([decisions and operational history]({DH}))','| S21 |')
rep('(`plans/open-decisions.md`, "whether work in flight keeps its definition")',f'([`plans/open-decisions.md`]({OD}), "whether work in flight keeps its definition")','| S21 |')
rep('(`operational-coordination.md`, responsibilities)',f'([`operational-coordination.md`]({OC}#responsibilities), responsibilities)','| S22 |')
rep('(Open Packs issue 433)','([Open Packs issue 433](https://github.com/open-kitty/open-packs/issues/433))','| S22 |')
rep('answer 4: the executor',f'[answer 4]({ANS21}): the executor','| S23 |')
rep('(answer 4: fulfilment',f'([answer 4]({ANS21}): fulfilment','| S25 |')
# E rows
rep('(decomposition and execution arrangement)',f'([decomposition and execution arrangement]({WP}#decomposition-and-execution-arrangement))','| E1 |')
rep('the agreed design of 17 December',f'[the agreed design of 17 December]({IA})','| E4 |')
rep('rule 1, Decided',f'[rule 1]({WP}#silence-takeover-and-exclusivity), Decided','| E5 |')
rep("Architect's answers of 20 December",f"[Architect's answers of 20 December]({CLK})",'| E7 |')
rep('Wayfinder ADR-0007 §5',f'Wayfinder [ADR-0007 §5]({A7}#5-two-principles-that-the-implementation-decisions-serve)','| E8 |')
# §7
rep('ADR-0007 §5; D8',f'[ADR-0007 §5]({A7}#5-two-principles-that-the-implementation-decisions-serve); [D8]({D8})','| Recorded-definition')
rep('Forward Bearings disposition §3',f'[Forward Bearings disposition §3]({FB})',"| A project upgrades")
rep('ADR-0007 §2 and §3; D7',f'[ADR-0007 §2]({A7}#2-where-a-mission-type-definition-comes-from-d-1a) and [§3]({A7}#3-governance-provider-availability-d-3); [D7]({D7})','| An ungoverned')
rep('`architecture/domain/guarantees.md` (Decided, 11 December)',f'[`architecture/domain/guarantees.md`]({GU}#existing-supported-guarantees) (Decided, 11 December)','| Existing supported')
# U rows
rep('`plans/open-decisions.md`',f'[`plans/open-decisions.md`]({OD})','| U-8 |')
rep('ruling 5 of 17 December',f'[ruling 5 of 17 December]({RUL})','| U-6 |')
rep('Keystone research Q10 and Charter ADR-0089 question 3','Keystone research Q10 and Charter ADR-0089 question 3','| U-5 |')
rep('roadmap §8','roadmap §8',count=0) if False else None
body=body.replace('\nimplementation.*\n','\nimplementation. It is not architecture and not a decision.*\n',1)
# generic token linking: first occurrence per block, outside existing links
LINK=re.compile(r'\[[^\]]*\]\([^)]*\)|`[^`]*`')
def gen(pattern,url_fn,body):
    out=[]
    for blk in re.split(r'(\n\s*\n)',body):
        if not blk.strip(): out.append(blk); continue
        # per line for table rows, per block for prose
        units=blk.split('\n') if blk.lstrip().startswith('|') else [blk]
        res=[]
        for u in units:
            spans=[m.span() for m in LINK.finditer(u)]
            seen=set(); pieces=[]; pos=0
            for m in re.finditer(pattern,u):
                if any(a<=m.start()<b for a,b in spans): continue
                key=m.group(0)
                if key in seen: continue
                seen.add(key); pieces.append(u[pos:m.start()]); pieces.append(f'[{key}]({url_fn(key)})'); pos=m.end()
            pieces.append(u[pos:]); res.append(''.join(pieces))
        out.append('\n'.join(res))
    return ''.join(out)
AS='../../architecture/acceptance-scenarios.md'
CADR=lambda n:f'https://github.com/open-kitty/spec-kitty-charter/blob/{CHARTER}/docs/adr/'+{'0050':'0050-mission-types-and-lifecycles-as-declared-state-machines.md','0089':'0089-the-mission-type-references-its-work-package-lifecycle.md','0092':'0092-a-mission-type-declares-its-requirement-kinds.md'}[n]
body=gen(r'AS-\d\d',lambda k:AS,body)
body=gen(r'Charter ADR-00(?:50|89|92)|(?<!Charter )ADR-00(?:50|89|92)',lambda k:CADR(k[-4:]),body)
body=gen(r'(?<!\[)ADR-0007',lambda k:A7,body)
body=gen(r'\bQ1[01]\b',lambda k:KEY+'#16-questions-requiring-architectural-judgement-d5-to-d9',body)
body=gen(r'\bD8\b',lambda k:D8,body)
# fix: 'Charter ADR-00xx' linked whole text -> keep wording
fm='''---
okf_version: "0.2"
title: "Operation Crossroads: needs and minimum definition semantics, recovered from journeys"
description: "Needs and minimum definition semantics for definition-driven execution, recovered from recorded journeys and counted use, as the yardstick for assessing Core. Evidence."
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, crossroads, yardstick, definition-semantics, journeys, requirements, core]
related:
  - research/operation-crossroads-2026-12
  - research/operation-crossroads-2026-12/supplying-side
  - research/operation-crossroads-2026-12/commission
  - research/keystone-dispositions-2026-12
  - architecture/domain/operational-coordination
  - architecture/domain/work-packages-and-execution
  - architecture/domain/guarantees
  - adr/0007-core-executes-work-and-consumes-established-governance
  - adr/0008-operational-coordination-decides-transitions-and-events-records-them
audience:
  - profile: architect
    guidance_text: The yardstick for assessing surviving Core and a reconstruction, with each requirement's class, source and standing, and the unresolved requirements held for the Architect.
  - profile: kitty-maintainer
    guidance_text: What recorded use shows about the incumbent's lifecycle, guards, overrides and records, with counts, and where reliance is and is not shown.
  - profile: software-engineer
    guidance_text: The minimum semantics a definition must be able to express, and the abilities that must come from whatever carries the work, without any format design.
---

# Operation Crossroads: needs and minimum definition semantics, recovered from journeys
'''
open(OUT,'w').write(fm+'\n'+body)
