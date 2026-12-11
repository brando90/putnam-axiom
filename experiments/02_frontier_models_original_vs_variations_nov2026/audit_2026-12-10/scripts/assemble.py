#!/usr/bin/env python3
"""Write corrected dataset into repo (branch only). usage: assemble.py VAR.json ORIG100.json ORIG522.json"""
import json,sys,shutil
repo='repo/data/'
var=json.load(open(sys.argv[1])); o100=json.load(open(sys.argv[2])); o522=json.load(open(sys.argv[3]))
tk=['year','id','problem','solution','type','answer_type','variation']
json.dump([{k:r[k] for k in tk} for r in var],open(repo+'Putnam-AXIOM_Variations_v4/test.json','w'),indent=4,ensure_ascii=False)
json.dump(o100,open(repo+'Putnam-AXIOM_Variations_v4/original.json','w'),indent=4,ensure_ascii=False)
json.dump(o522,open(repo+'Putnam_AXIOM_Original_v3.json','w'),indent=2,ensure_ascii=False)
import os
os.makedirs(repo+'Putnam-AXIOM_Variations_v4_1_corrected',exist_ok=True)
json.dump(var,open(repo+'Putnam-AXIOM_Variations_v4_1_corrected/variations_full.json','w'),indent=2,ensure_ascii=False)
try:
    import pandas as pd
    pd.DataFrame(var).to_parquet(repo+'Putnam-AXIOM_Variations_v4_1_corrected/variations-00000-of-00001.parquet')
except Exception as e: print('parquet skipped',e)
print('written')
