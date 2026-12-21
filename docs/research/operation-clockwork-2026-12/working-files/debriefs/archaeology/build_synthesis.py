#!/usr/bin/env python3
"""Stage B for this debrief: map the markdown debrief onto the one-pager's slots.
Every figure in a tile or a section header is read from facts.json. Text is HTML-escaped; no markup is injected."""
import json, html
f = json.load(open("facts.json")); m, meta = f["metrics"], f["meta"]
e = html.escape
pr = f"#{meta['pull_request']}"
def item(text, refs=""): return {"pill": "", "text": e(text), "refs": refs}
synth = {
  "eyebrow": "SPEC KITTY · EXECUTIVE OVERVIEW",
  "title": "WTF happened with the Clockwork archaeology",
  "meta_line": e(f"Scope: implementation archaeology of Core and the Orchestrator on {meta['repo']} · {meta['branch']} at {meta['commit'][:7]} · pull request {pr}, merged {meta['merged_at'][:10]} · for the Operator and the navigator"),
  "lede": e("The second part of Operation Clockwork asked whether the existing Core and Orchestrator implementations are a suitable foundation for definition-driven undertaking execution and higher-level operational coordination. For the first: in part, and less on the Saving Grace lane than in the released RC9. For the second: no, and it is not shown that software is what is missing. Nothing here is decided, and nothing is proposed for building."),
  "tiles": [
    {"n": str(m["core_states"]), "label": "states of Core read at pinned commits, plus the Orchestrator", "class": ""},
    {"n": str(m["questions_new"]), "label": "new questions for the Architect, none before Core 4.0.0", "class": ""},
    {"n": str(m["review_findings"]), "label": f"opposed-review findings, {m['review_blocking']} blocking, all upheld and fixed", "class": ""},
    {"n": str(m["reproduced"]), "label": "observations reproduced with RC9, one filed", "class": "alert"},
  ],
  "highlights_heading": "The bottom line",
  "highlights": [
    {"pill": "WATCH", "pill_class": "watch", "text": e("The work-package lifecycle is fixed in code and is identical at all three states. No definition supplies its states, its moves or its guards.")},
    {"pill": "WATCH", "pill_class": "watch", "text": e("RC9 had several partial definition-driven layers around that lifecycle. The Saving Grace lane removes most of them with the governance engine, and calls its replacements interim.")},
    {"pill": "WATCH", "pill_class": "watch", "text": e("A dependency check can be walked around with no override on record. Reproduced with the released RC9 and filed as #8382 at the Operator's instruction, as relayed. It stops at the next gate, so no work reaches review unrecorded.")},
    {"pill": "SHIPPED", "pill_class": "shipped", "text": e(f"The assessment and its evidence page are on Wayfinder main as pull request {pr}, every page a draft. No other repository was changed.")},
    {"pill": "WATCH", "pill_class": "watch", "text": e("Higher-level coordination has no software foundation today. From a research undertaking onwards, what carries the work is an actor with guidance. Whether that should change was not tested.")},
  ],
  "body_heading": "What was found, by theme",
  "sections": [
    {"title": "1. Core as it is", "count": f"{m['core_states']} states · RC9, main, the Saving Grace lane",
     "intro": e("Core is a software-development tool with a general sequencer in it."),
     "items": [
       item("One state machine decides every work-package move, with a second copy of its table in the Events package. Open Packs ships a lifecycle file that nothing reads."),
       item("RC9 had an authored step graph, step contracts as data, a workflow a Mission could select, one gate bound to its move by pack data, and a run template frozen and hashed per Mission."),
       item("At its pin the lane runs steps as a strict sequence and binds the gate by a constant. In return, a definition recorded in the Mission is the only source, with a content digest."),
       item("The responsibilities sit where the direction puts them. What differs is the source of the decision: the direction has coordination decide from a supplied definition, and Core decides from its own code."),
     ]},
    {"title": "2. The Orchestrator", "count": f"{m['orchestrator_source_lines']} source lines · not a 4.x commitment yet",
     "intro": e("It does what it says: it drives the work-package loop of one software-development Mission through Core's programmatic interface. The Operator, as relayed: \"It is not a 4.x commitment yet.\" What follows is held as findings against it."),
     "items": [
       item("It declares no dangerous flags to Core and launches seven of its eleven tools with the flags Core bans. Core checks only what is declared. Read in code and its own tests; not run."),
       item("A review passes on an agent's exit code, under one actor for implementer and reviewer."),
       item("Core's released documentation calls the external orchestrator \"the supported automation model\". Held as a discrepancy with that standing."),
     ]},
    {"title": "3. Coordination at other scales", "count": f"{m['scenarios']} scenarios",
     "intro": e("The model is restated from the reference. The research found nothing to add."),
     "items": [
       item("The existing software carries a feature implementation well, and the smallest scenario simply, as a governed Op: correcting stale statements on one page."),
       item("A research undertaking, an operation across repositories and a work package fulfilled by a further Mission are carried by people and agents, not by software."),
       item("The evidence is consistent with shared semantics across scales. It is silent on whether one orchestration model across scales is desirable."),
     ]},
    {"title": "4. Review", "count": f"{m['review_findings']} findings · {m['quotations_exact']} of {m['quotations_checked']} quotations exact · {m['landing_citations_checked']} citations at landing",
     "intro": e("Three reads: an opposed reviewer and a verifier, both delegates of the research session, and a landing review by a delegate of the landing session with no part in the work."),
     "items": [
       item(f"The opposed review made {m['review_findings']} findings: {m['review_blocking']} blocking, {m['review_bordering']} bordering on blocking, {m['review_substantive']} more substantive, {m['review_dissent']} as dissent and {m['review_minor']} minor. All blocking findings were right, and the assessment was rewritten."),
       item("The draft said Saving Grace leaves execution almost untouched, found no evidence against hard-coding, and said no revision of a definition is recorded. All three were wrong at the pins."),
       item(f"The landing review checked {m['landing_citations_checked']} citations at the pinned commits and found them sound. Its {m['landing_should_fix']} findings are applied."),
       item("Dissent that stands: the commission's premises were used as yardsticks without being tested, and \"reusable\" was read from coupling and not from any attempt at reuse."),
     ]},
  ],
  "decisions_heading": "What is asked, and of whom",
  "decisions": [
    {"item": e(f"Q1. Which definition-driven capabilities do we require? {m['q1_capabilities']} are listed, with RC9 and the lane as evidence and not as a list to restore."), "status": "OPEN", "owner": "Architect"},
    {"item": e("Q2. The Orchestrator repository: keep it as a driver for one Mission, keep it as a reference, or retire it?"), "status": "OPEN", "owner": "Architect"},
    {"item": e("Q3. Should an Op and a Mission's work be recorded by the same means? Today they are two stores."), "status": "OPEN", "owner": "Architect"},
    {"item": e("The dependency check that can be walked around through the blocked lane (#8382)."), "status": "FILED", "owner": "Core's maintainers"},
    {"item": e("Discrepancies and candidate limitations, with the findings for Keystone: assessed together against Keystone and the intended domain allocation."), "status": "HELD", "owner": "Operator"},
  ],
  "authors_line": e("One coordinating session under four Ops, with delegates it started, which are not independent of it. Commissioned and relayed by the Custodian Lab dispatcher."),
  "method": e(f"Not a window or milestone report, and the pack's collector was not run. Counts were taken by script from the two archaeology pages on {meta['repo']} {meta['branch']} at {meta['commit'][:7]}, the opposed review's working file and the landing review's comment on {pr}. Core and the Orchestrator were read, not run, apart from one reproduction with the released RC9 in a scratch project. #8382 is cited as relayed: the research session did not file or read it."),
}
assert sum(1 for d in synth["decisions"] if d["item"].startswith("Q")) == m["questions_new"]
json.dump(synth, open("synthesis.json", "w"), indent=2, ensure_ascii=False)
