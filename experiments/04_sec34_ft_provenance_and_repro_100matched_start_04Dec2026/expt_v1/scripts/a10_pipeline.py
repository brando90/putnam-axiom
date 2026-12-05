"""A10 scorer. One checkpoint (merged HF dir) -> three arms through lm_eval 0.4.8 + vLLM 0.6.6.post1 (pinned venv_a10).
 P    = Eric's Apr 1 2025 pipeline verbatim (0-shot raw prompt, MyLM from WksW.py, tasks from eric_repro_copy/tasks, v4 data).
 Hpre = 4-shot Jan 2025 harness task code (157ba840), same sampler.   Hpost = 4-shot current post-fix task code (4137e44), same sampler.
Sampler for all arms = Eric's: T0.9, top_p 0.95, max_tokens 2048, stop 'Problem:\n'. Only deviation: per-request seeds (3 seeds) for repeatability.
Must run with cwd=$W (relative data paths). Output: <out>/<name>__<arm>.jsonl.gz rows + <out>/<name>__summary.json."""
import argparse, gc, gzip, hashlib, json, os, sys, time
from typing import List, Tuple
import lm_eval
from lm_eval.api.model import LM
from vllm import LLM, SamplingParams

ap = argparse.ArgumentParser()
ap.add_argument("--name", required=True); ap.add_argument("--model", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--arms", default="P,Hpost,Hpre"); ap.add_argument("--seeds", default="0,1,2")
ap.add_argument("--util", type=float, default=0.80)
a = ap.parse_args()
W = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026"
ARMS = {
  "P":     dict(dir=f"{W}/eric_repro_copy/tasks", org="apr1_putnam_variations_org", var="apr1_putnam_variations", obj=True,  sets=[1, 2, 3, 4, 5]),
  "Hpre":  dict(dir=f"{W}/a10/tasks_pre",  org="hpre_putnam_axiom_variations_org",  var="hpre_putnam_axiom_variations",  obj=False, sets=[1, 2, 3, 4, 5]),
  "Hpost": dict(dir=f"{W}/a10/tasks_post", org="hpost_putnam_axiom_variations_org", var="hpost_putnam_axiom_variations", obj=False, sets=[1]),
}
STATE = {"seed": 0, "obj": True, "n": 0}
LOG = []

class MyLM(LM):  # Eric's MyLM (WksW.py); sampler identical; seeds added; return type per arm (his utils read RequestOutput, Jan25 utils read str)
    def __init__(self, model=None, batch_size: int = 4):
        self.model = model; super().__init__(); self.batch_size = batch_size
    def loglikelihood(self, requests): raise NotImplementedError
    def loglikelihood_rolling(self, requests): raise NotImplementedError
    def generate_until(self, requests):
        context = [r.args[0] for r in requests]
        params = [SamplingParams(temperature=0.9, top_p=0.95, max_tokens=2048, stop='Problem:\n',
                                 seed=STATE["seed"] * 1000003 + i) for i in range(len(context))]
        results = self.model.generate(context, params, use_tqdm=False)
        for c, r in zip(context, results):
            LOG.append({"prompt": c, "output": r.outputs[0].text, "finish": r.outputs[0].finish_reason, "ntok": len(r.outputs[0].token_ids)})
        return list(results) if STATE["obj"] else [r.outputs[0].text for r in results]

def run_task(lm_obj, task, tm):
    LOG.clear()
    res = lm_eval.simple_evaluate(model=lm_obj, tasks=[task], task_manager=tm, write_out=False, log_samples=True,
                                  random_seed=None, numpy_random_seed=None, torch_random_seed=None, fewshot_random_seed=None)
    samples = sorted(res["samples"][task], key=lambda s: s["doc_id"])
    assert len(samples) == len(LOG), (len(samples), len(LOG))
    rows = []
    for s, l in zip(samples, LOG):  # lm_eval keeps request order == doc order for a single task
        rows.append({"doc_id": s["doc_id"], "psha": hashlib.sha1(s["doc"]["problem"].encode()).hexdigest()[:12],
                     "em": int(s["exact_match"]), "finish": l["finish"], "ntok": l["ntok"], "output": l["output"],
                     "prompt_sha": hashlib.sha1(l["prompt"].encode()).hexdigest()[:12]})
    return res["results"][task].get("exact_match,none"), rows

if __name__ == "__main__":
    os.makedirs(a.out, exist_ok=True)
    seeds = [int(x) for x in a.seeds.split(",")]
    model = LLM(a.model, tokenizer=a.model, tensor_parallel_size=1, gpu_memory_utilization=a.util, max_model_len=8192, trust_remote_code=True)
    lm_obj = MyLM(batch_size=4, model=model)
    summary = {"name": a.name, "model": a.model, "arms": {}}
    for arm in a.arms.split(","):
        cfg = ARMS[arm]; tm = lm_eval.tasks.TaskManager(include_path=cfg["dir"]); STATE["obj"] = cfg["obj"]
        fn = f"{a.out}/{a.name}__{arm}.jsonl.gz"
        with gzip.open(fn + ".tmp", "wt") as f:  # atomic: write tmp, rename when the arm is complete
            for sd in seeds:
                STATE["seed"] = sd
                os.environ["VAR_INDEX"] = "1"
                t0 = time.time(); acc, rows = run_task(lm_obj, cfg["org"], tm)
                for r in rows: r.update(arm=arm, split="org", vset=0, seed=sd); f.write(json.dumps(r) + "\n")
                print("RESULT", a.name, arm, "org", sd, acc, round(time.time() - t0), flush=True)
                for k in cfg["sets"]:
                    os.environ["VAR_INDEX"] = str(k)
                    t0 = time.time(); acc, rows = run_task(lm_obj, cfg["var"], tm)
                    for r in rows: r.update(arm=arm, split="var", vset=k, seed=sd); f.write(json.dumps(r) + "\n")
                    print("RESULT", a.name, arm, f"var{k}", sd, acc, round(time.time() - t0), flush=True)
                f.flush()
        os.replace(fn + ".tmp", fn)
        summary["arms"][arm] = "done"
        json.dump(summary, open(f"{a.out}/{a.name}__summary.json.tmp", "w"), indent=1); os.replace(f"{a.out}/{a.name}__summary.json.tmp", f"{a.out}/{a.name}__summary.json")
    print("DONE", a.name, flush=True)
    del model, lm_obj; gc.collect()
    os._exit(0)  # vLLM exit can hang (seen in this campaign)
