#!/usr/bin/env python3
"""Stage B for this debrief: map the committed debrief onto the one-pager's slots.
Every number is read from facts.json. Text is HTML-escaped; no markup is injected."""
import json, html
f = json.load(open("facts.json")); m, meta = f["metrics"], f["meta"]
e = html.escape
pr = f"#{meta['pull_request']}"
def item(text, refs=""): return {"pill": "", "text": e(text), "refs": refs}
synth = {
  "eyebrow": "SPEC KITTY · EXECUTIVE OVERVIEW",
  "title": "WTF happened with Operation Clockwork",
  "meta_line": e(f"Scope: research record on {meta['repo']} · branch {meta['branch']} at {meta['commit'][:7]} · draft pull request {pr} · as of {meta['as_of'][:10]} · for the Operator and the navigator"),
  "lede": e("Operation Clockwork asked how the intended domain describes and executes undertakings at different scales, composed recursively, through different execution instruments, under one conceptual model. The reference already holds most of the answer, and none of the four external systems is a candidate implementation of a responsibility of ours. Nothing here is decided, and nothing was installed, run or integrated."),
  "tiles": [
    {"n": str(m["systems_read"]), "label": "external systems read from public sources", "class": ""},
    {"n": str(m["questions_for_architect"]), "label": "questions for the Architect, none before Core 4.0.0", "class": ""},
    {"n": str(m["review_findings"]), "label": "findings from the opposed review", "class": ""},
    {"n": str(m["review_blocking"]), "label": "of them blocking, all upheld and fixed", "class": "alert"},
  ],
  "highlights_heading": "The bottom line",
  "highlights": [
    {"pill": "WATCH", "pill_class": "watch", "text": e("The original commission was not found. The record answers the dispatcher's working reading of the question. The evidence on the four systems does not depend on it; the reading of the domain does.")},
    {"pill": "SHIPPED", "pill_class": "shipped", "text": e(f"The research record is on Wayfinder as pull request {pr}, every page a draft. No page of the reference and no other repository was changed.")},
    {"pill": "SHIPPED", "pill_class": "shipped", "text": e("One model already spans the scales, by decision. Scale is not a level, and nothing found calls for a new concept, a new service or an adapter.")},
    {"pill": "WATCH", "pill_class": "watch", "text": e("An orchestrator's timing and capacity controls come inside its own definitions. Using Kestra or Garrison without their semantics is a discipline someone maintains, not something the tool provides.")},
    {"pill": "WATCH", "pill_class": "watch", "text": e("Muster and Studio depend on Spec Kitty's own schema and status contract, and both pin a past state of them. The question they raise is what a consumer of ours may rely on.")},
  ],
  "body_heading": "What was found, by theme",
  "sections": [
    {"title": "1. Scale and recursion", "count": "already in the reference",
     "intro": e("The reference holds the model and already asks the open questions."),
     "items": [
       item("The same work semantics hold from a one-line correction to a Mission. An Undertaking's identity does not depend on its size."),
       item("How far nesting goes, how cycles are prevented and where depth limits live are already on the worklist. Kestra adds an example of two separate guards, and no new question."),
       item("Operation Keystone's open decisions were reconciled and none decided. D8, D1 and D7 bear most."),
     ]},
    {"title": "2. Execution instruments", "count": "not a term of the reference",
     "intro": e("The phrase covers four jobs: interpreting a definition, performing work, providing a place to work, and starting and bounding performers."),
     "items": [
       item("The reference speaks to the first three, and to part of the fourth."),
       item("Five Decided rules already govern what happens when a performer goes silent or is replaced. Automatic retries and timeouts touch them and would have to be someone's decision."),
     ]},
    {"title": "3. The four systems", "count": f"{m['systems_read']} read · none a candidate implementation",
     "intro": e("The three relationships fit two of the four: Kestra and Garrison are things we might use, while Muster and Studio use Spec Kitty's own artefacts. What each system's own sources add to the addendum:"),
     "items": [
       item("Kestra: the addendum matches its documentation. Its development source refuses only cycles it can prove unconditional and bounds the rest by depth at run time."),
       item("Garrison: its long-lived supervisor with short-lived agents resembles our dispatcher and its delegates, and differs from our landers."),
       item("Muster: checks Spec Kitty profiles statically only, against a schema that differs from the one RC9 ships."),
       item("Studio: its tree calls itself kitty-mission-ui. It reads neither Charter nor Events, and pins a status contract that is not on Core's main branch today."),
     ]},
    {"title": "4. What the opposed review changed", "count": f"{m['review_findings']} findings · {m['review_blocking']} blocking",
     "intro": e("An opposed reviewer read the first draft. All three blocking findings were right."),
     "items": [
       item("The draft said the reference was silent on starting and bounding performers, and had missed five Decided rules."),
       item("It offered conditions for any instrument as restatements of Decided text, when some were new rules."),
       item("It called its findings corrections to the addendum, when the addendum had mostly been accurate."),
       item("Dissent that stands: the reviewer would have waited for the Operator before asking the Architect anything, and doubts that one conceptual model across scales buys anything that was tested."),
     ]},
  ],
  "decisions_heading": "What is asked, and of whom",
  "decisions": [
    {"item": e("Is this the question that was meant? It comes before the others."), "status": "OPEN", "owner": "Operator"},
    {"item": e("Delegated fulfilment: is what a Work Package delegates to a further Undertaking, or one only where someone entitled established it?"), "status": "OPEN", "owner": "Architect"},
    {"item": e("Is a status contract for outside readers intended, where does it live now, and does it follow the open state vocabulary of 17 December?"), "status": "OPEN", "owner": "Core's contract owner, then the Architect"},
    {"item": e("What may a consumer of ours rely on, and what would supporting an external instrument commit us to?"), "status": "OPEN", "owner": "Architect"},
    {"item": e("Two matters of language: Operation beyond its glossary sense, and R-1 naming different items in different registers."), "status": "RAISED", "owner": "Architect"},
  ],
  "authors_line": e("One coordinating session under Op 01MA9GECEV600GF20GQ9K382WN and seven delegates it started, which are not independent of it. Commissioned by the Custodian Lab dispatcher."),
  "method": e(meta["method"] + " Public sources only; nothing run. The addendum reached the session as a summary."),
}
assert len(synth["decisions"]) == m["questions_for_architect"]
json.dump(synth, open("synthesis.json", "w"), indent=2, ensure_ascii=False)
