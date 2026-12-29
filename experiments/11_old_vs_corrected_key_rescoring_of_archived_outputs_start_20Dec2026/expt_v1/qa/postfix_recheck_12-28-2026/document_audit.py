#!/usr/bin/env python3
"""Offline, read-only comparison of Exp 11 prose tables to its machine artifacts.

Independent arithmetic/scorer verification is performed by verify_exp11_postfix.py.
This module maps every table's scalar values to the corresponding source fields.
"""
import csv
import gzip
import json
import re
from collections import Counter
from pathlib import Path

REPO = Path('/Users/brandomiranda/putnam-axiom')
EXP = REPO / 'experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026'
RESULT = EXP / 'expt_v1/results'
OUT = Path('/tmp/pa_exp11_postfix_qa_1228')

def read_csv(name):
    return list(csv.DictReader((RESULT/name).open()))

def nums(value):
    return [float(x) for x in re.findall(r'(?<![\w])[-+]?\d+(?:\.\d+)?', value)]

ledger = []
def check(line, label, observed, expected, source):
    entry = dict(line=line, claim=label, observed=observed, expected=expected,
                 source=source, passed=observed == expected)
    ledger.append(entry)

summary = {(r['panel'], r['split'], r['model']):r for r in read_csv('model_summary.csv')}
cluster = {(r['split'],r['model'],r['key_set']):r for r in read_csv('cluster_bootstrap_full.csv')}
paired = json.loads((RESULT/'paired_drop_matched100.json').read_text())
pd = {r['model']:r for r in paired['K1_per_model']}
consensus = json.loads((RESULT/'consensus_by_keyset.json').read_text())
rank = json.loads((RESULT/'rank_stability.json').read_text())
lines = (RESULT/'RESULTS_old_vs_corrected_rescoring.md').read_text().splitlines()
section = None
for line_no, line in enumerate(lines, 1):
    if line.startswith('### Matched-100 variation'): section=('A_matched100','var')
    elif line.startswith('### Matched-100 original'): section=('A_matched100','orig')
    elif line.startswith('### Full set, variation'): section=('B_full','var')
    elif line.startswith('### Full set, original'): section=('B_full','orig')
    elif line.startswith('## Paired drop'): section='paired'
    elif line.startswith('## Which key'): section='consensus'
    if not line.startswith('| `'): continue
    cols=[v.strip() for v in line.strip('|').split('|')]
    model=cols[0].strip('`')
    if section=='paired':
        r=pd[model]
        check(line_no,model+' effort',cols[1],r['thinking_effort'],'paired_drop_matched100.json')
        check(line_no,model+' old drop/CI',nums(cols[2]),[r['drop_old_pp']]+r['drop_old_ci95'],'paired_drop_matched100.json')
        check(line_no,model+' new drop/CI',nums(cols[3]),[r['drop_new_pp']]+r['drop_new_ci95'],'paired_drop_matched100.json')
    elif isinstance(section,tuple):
        r=summary[(*section,model)]
        check(line_no,model+' effort',cols[1],r['thinking_effort'],'model_summary.csv')
        expected=[float(r['K1_'+k]) for k in ['n_comparable','n_key_changed_comparable','acc_old_on_comparable_pct','acc_new_on_comparable_pct','delta_pp','delta_ci95_lo','delta_ci95_hi']]
        actual=sum((nums(c) for c in cols[2:7]),[])
        if section[0]=='B_full':
            c=cluster[(section[1],model,'K1')]
            actual+=nums(cols[7]);expected += [float(c[k]) for k in ['delta_pp','cluster_ci95_lo','cluster_ci95_hi','n_clusters']]
        actual+=sum((nums(c) for c in cols[-2:]),[])
        expected += [float(r['K1_'+k]) for k in ['flips_fail_to_pass','flips_pass_to_fail']]
        check(line_no,model+' numeric table values',actual,expected,'model_summary.csv + cluster_bootstrap_full.csv')

for ln, panel, split in [(15,'A_matched100','orig'),(16,'A_matched100','var'),(17,'B_full','orig'),(18,'B_full','var')]:
    cols=[v.strip() for v in lines[ln-1].strip('|').split('|')]
    r=rank['rank_stability'][f'{panel}/{split}/K1']
    check(ln,'rank table '+panel+'/'+split,sum((nums(c) for c in cols[1:5]),[]),[r[k] for k in ['n_models','spearman','kendall','max_abs_delta_pp']],'rank_stability.json')
for ln, key in [(110,'A_matched100/K1'),(111,'A_matched100/K2'),(112,'B_full/K1'),(113,'B_full/K2')]:
    cols=[v.strip() for v in lines[ln-1].strip('|').split('|')]
    r=consensus[key]
    check(ln,'consensus '+key,[nums(c)[0] for c in cols[1:]],[r[k] for k in ['changed_and_comparable_items','draft_key_matched_by_more_models','ties','old_key_matched_by_more_models','originals_matched_by_no_model_under_either_key']],'consensus_by_keyset.json')

# Raw logged effort is a complete-record check, not inferred from names.
raw_effort=[]
slots=read_csv('slot_scores.csv')
for model in sorted({r['model'] for r in slots}):
    paths=list(REPO.glob('experiments/02_*/data/raw_outputs/'+model+'.jsonl.gz'))+list(REPO.glob('experiments/03_*/expt_v1/data/raw_outputs/'+model+'.jsonl.gz'))
    counts=Counter()
    for path in paths:
        with gzip.open(path,'rt') as f:
            for line in f:
                r=json.loads(line)
                counts[(r['model'],r.get('effort'))]+=1
    norm={e or ('n/a (non-reasoning)' if model in ('gpt4o','qwen2math7b') else 'default (unset)') for _,e in counts}
    reported={r['thinking_effort'] for r in slots if r['model']==model}
    raw_effort.append(dict(model=model,raw_records=sum(counts.values()),logged_values=[dict(model_id=k[0],effort=k[1],count=v) for k,v in counts.items()],reported=sorted(reported),passed=norm==reported))

# Independent aggregate reproduction against Experiment 07's archived table.
exp7=next(REPO.glob('experiments/07_*/expt_v1/results/model_panel_replay.csv'))
repro=[]
for r in csv.DictReader(exp7.open()):
    for split in ('orig','var'):
        sr=[s for s in slots if s['panel']=='A_matched100' and s['model']==r['slug'] and s['split']==split]
        measured=100*sum(int(s['mv_K0']) for s in sr)/len(sr)
        expected=float(r[f'mv_v2_{split}_pct'])
        repro.append(dict(model=r['slug'],split=split,n=len(sr),measured=measured,expected=expected,passed=measured==expected))

output=dict(table_checks=ledger,numeric_table_scalar_values=sum(len(r['observed']) for r in ledger if isinstance(r['observed'],list)),table_mismatches=[r for r in ledger if not r['passed']],raw_effort=raw_effort,exp07_reproduction=repro)
(OUT/'document_audit.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps(dict(table_entries=len(ledger),numeric_table_scalar_values=output['numeric_table_scalar_values'],table_mismatches=len(output['table_mismatches']),raw_effort_models=len(raw_effort),raw_effort_records=sum(r['raw_records'] for r in raw_effort),effort_mismatches=sum(not r['passed'] for r in raw_effort),exp07_comparisons=len(repro),exp07_mismatches=sum(not r['passed'] for r in repro)),indent=2))
