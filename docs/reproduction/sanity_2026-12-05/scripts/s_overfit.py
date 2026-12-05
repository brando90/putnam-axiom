"""Karpathy S10 overfit-one-batch on the PA pipeline (12-05-2026, Grok Bot sanity pass).
Uses train_sft.prompt() (exact training text), the same tokenizer/pad=eos/full-text labels, LoRA r8/a32/q,v/dropout 0.1.
4 of the 100 scored originals (fixed, shortest token length; not chosen by any score). Constant LR, no warmup.
Then greedy-decode eval_run_snap.eric_train_prompt() and compare to the training solution."""
import json, sys, time, difflib, os, importlib.util, torch
X=sys.argv[1]; MODEL=sys.argv[2]; OUT=sys.argv[3]; LR=float(sys.argv[4]) if len(sys.argv)>4 else 1e-3
sys.path.insert(0, X+'/expt_v1/scripts')
import train_sft, eval_run_snap as ers
REPO=os.path.abspath(X+'/../..')
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import LoraConfig, get_peft_model
torch.manual_seed(0)
tok=AutoTokenizer.from_pretrained(MODEL); tok.pad_token=tok.pad_token or tok.eos_token
tr={r['id']:r for r in json.load(open(REPO+'/data/Putnam_AXIOM_Original_v3.json'))}
o=json.load(open(REPO+'/data/Putnam-AXIOM_Variations_v4/original.json'))
ids=[f"{r['year']}_{r['id']}" for r in o]
lens=sorted((len(tok(train_sft.prompt(tr[i]))['input_ids']),i) for i in ids)
pick=[i for _,i in lens[:4]]
texts=[train_sft.prompt(tr[i]) for i in pick]
dev='cuda' if torch.cuda.is_available() else 'cpu'
model=AutoModelForCausalLM.from_pretrained(MODEL, torch_dtype=torch.float32, attn_implementation="eager").to(dev)
model=get_peft_model(model, LoraConfig(r=8, lora_alpha=32, target_modules=["q_proj","v_proj"], lora_dropout=0.1, bias="none", task_type="CAUSAL_LM"))
# one example per forward (no padding), loss = mean of per-example token-mean losses
encs=[tok(t, return_tensors='pt').to(dev) for t in texts]
def batch_loss():
    return sum(model(**e, labels=e['input_ids']).loss for e in encs)/len(encs)
opt=torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=LR, weight_decay=0.0)
log=[]; t0=time.time()
model.eval()
with torch.no_grad(): init=batch_loss().item()
print(json.dumps({'init_loss':init}),flush=True)
model.train()
for step in range(1,401):
    loss=batch_loss(); opt.zero_grad(); loss.backward(); opt.step()
    log.append((step, round(loss.item(),5)))
    if step%5==0 or step<4: print(json.dumps({'step':step,'loss':loss.item(),'secs':round(time.time()-t0)}), flush=True)
    if loss.item()<0.01 or loss.item()!=loss.item(): break
model.eval()
with torch.no_grad(): final=batch_loss().item()
gens=[]
for i in pick:
    p=ers.eric_train_prompt(tr[i]['problem']); x=tok(p, return_tensors='pt').to(dev)
    with torch.no_grad(): y=model.generate(**x, max_new_tokens=len(tok(tr[i]['solution'])['input_ids'])+40, do_sample=False)
    g=tok.decode(y[0][x['input_ids'].shape[1]:], skip_special_tokens=True)
    target=' '+tr[i]['solution']+'\n'
    gens.append({'id':i,'exact_prefix_match':g.startswith(target.rstrip('\n')) or target.startswith(g), 'char_ratio':round(difflib.SequenceMatcher(None,g[:len(target)],target).ratio(),4),
                 'gen_repr':repr(g[:600]),'target_repr':repr(target[:600])})
res={'model':MODEL,'lr':LR,'picked':pick,'token_lens':[l for l,_ in lens[:4]],'init_loss_eval_mode':init,'final_loss_eval_mode':final,'steps':len(log),'loss_log':log,'generations':gens,'device':dev,'secs':round(time.time()-t0)}
json.dump(res,open(OUT,'w'),indent=1); print(json.dumps({k:res[k] for k in ['init_loss_eval_mode','final_loss_eval_mode','steps']}), [ (g['id'],g['char_ratio'],g['exact_prefix_match']) for g in gens])
