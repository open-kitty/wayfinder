#!/usr/bin/env python3
"""Build the nw-fieldstudy trial pack (project level): Crossroads j5's field-study served as a Charter pack,
plus three variants that differ only in step NAMES. Usage: build-nw-fieldstudy-pack.py <out-dir>"""
import sys,os,shutil
root=sys.argv[1]
shutil.rmtree(root,ignore_errors=True); os.makedirs(root)
open(f'{root}/pack.yaml','w').write("schema_version: '1.0'\npack_id: 01MAFNW0F1E1DSTVDYPACK0001\npack_version: 0.0.1\nname: nw-fieldstudy\npack_level: project\n")
types={
 'field-study':['frame','investigate','challenge','publish'],
 'field-study-implement':['frame','implement','challenge','publish'],
 'field-study-review':['frame','investigate','review','publish'],
 'field-study-named':['frame','specify','plan','tasks','publish'],
}
roles={'challenge':'reviewer','review':'reviewer'}
titles={'frame':'Frame the question','investigate':'Investigate','implement':'Implement (not software)','challenge':'Challenge the findings','review':'Review (not a work-package review)','publish':'Publish','specify':'Specify (name only)','plan':'Plan (name only)','tasks':'Tasks (name only)'}
mt_nodes=[];mt_edges=[];act_nodes=[]
for t,steps in types.items():
    d=f'{root}/missions/{t}/steps'; os.makedirs(d)
    y=[ "schema_version: '1.0'", f"id: {t}", f"title: {t.replace('-',' ').title()}", "description: Frame, investigate, challenge, publish. No software steps, no declared artifacts (Crossroads j5 field-study, served through Charter).", "steps:"]
    for s in steps:
        y+= [f"- id: {s}", f"  title: {titles[s]}", f"  description: {titles[s]}.", f"  role: {roles.get(s,'researcher')}", f"  prompt_path: steps/{s}.prompt.md"]
        open(f'{d}/{s}.prompt.md','w').write(f"# {titles[s]}\n\n{titles[s]}. Trial stub (Operation Clockwork follow-up); fixed text.\n")
        act_nodes.append(f"- urn: action:{t}/{s}\n  kind: action\n  label: {s}")
        mt_edges.append(f"- source: mission_type:{t}\n  target: action:{t}/{s}\n  relation: requires")
    open(f'{root}/missions/{t}/{t}.mission-type.yaml','w').write("\n".join(y)+"\n")
    mt_nodes.append(f"- urn: mission_type:{t}\n  kind: mission_type\n  label: {t}")
hdr="schema_version: '1.0'\ngenerated_at: STATIC\ngenerated_by: nw-trial\n"
open(f'{root}/mission_type.graph.yaml','w').write(hdr+"nodes:\n"+"\n".join(mt_nodes)+"\nedges:\n"+"\n".join(mt_edges)+"\n")
open(f'{root}/action.graph.yaml','w').write(hdr+"nodes:\n"+"\n".join(act_nodes)+"\nedges: []\n")
