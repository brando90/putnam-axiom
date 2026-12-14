#!/usr/bin/env python3
"""PREREG_AMENDMENT_15 step 2: build training rows (prompt, completion ids) for the four conditions.
  L  long CoT, Eric training template: prompt = eric_train_prompt(problem) (ends "Solution:"), completion = " " + base-model reasoning
     trace (chat-template generation, last box == gold under the harness is_equiv, finished, </think> present, no hint leak; "</think>"
     replaced by a blank line) + "\n" + EOS. Eligible traces: completion length 512-1800 tokens. ONE trace per problem drawn uniformly
     at random with a frozen seed (sha256 of the id). Unaided traces first; rationalized traces only for problems with no eligible
     unaided trace. Problems with neither are DROPPED (no official-solution filler).
  S  short control, same template / mask / EOS / schedule: completion = " " + official solution + "\n" + EOS.
  P  permuted control: L's prompts with L's completions permuted across problems (seeded derangement within the train split).
  C  4-shot harness format: prompt = the exact 4-shot harness context (eval_generate.build_prompt), completion = "\n" + official
     solution + EOS. Official solutions, so this tests cue match, not CoT preservation.
Validation slice (52 non-scored originals, same rule/ids as A13) is logged only. Recitation set: 30 fixed non-scored TRAIN originals."""
from __future__ import annotations
import argparse, hashlib, json, os, random, statistics, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import a15_common as C  # noqa: E402
ers = C.ers
LO, HI = 512, 1800


def eligible_base(r):
    return r["correct"] and r["finished"] and r["has_think_close"] and not r.get("leak_flag")


def transplant(text):
    return " " + text.replace("</think>", "\n\n").strip() + "\n"


def draw(pool, pid):
    if not pool:
        return None
    pool = sorted(pool, key=lambda r: (r["mode"], r["sample"]))
    k = int(hashlib.sha256(f"a15|{pid}".encode()).hexdigest()[:8], 16) % len(pool)
    return pool[k]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--gen", type=Path, nargs="*", default=[], help="a15_gen outputs (sample, top-up, rationalize); not needed for S/C")
    p.add_argument("--arms", nargs="+", default=["L", "S", "P", "C"])
    p.add_argument("--out-dir", type=Path, required=True)
    p.add_argument("--model", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
    a = p.parse_args()
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(a.model)
    eos = tok.eos_token
    rows = json.loads(C.TRAIN_FILE.read_text())
    matched = {f"{r['year']}_{r['id']}" for r in json.loads(C.MATCHED.read_text())}
    vids = set(C.val_ids(rows))
    split = {r["id"]: ("val" if r["id"] in vids else "train") for r in rows}
    nonscored_train = sorted(i for i in split if split[i] == "train" and i not in matched)
    recite = sorted(random.Random(0).sample(nonscored_train, 30))
    gens = {}
    for f in a.gen:
        for line in open(f):
            r = json.loads(line)
            gens.setdefault(r["id"], []).append(r)
    rep = {"band": [LO, HI], "recitation_ids": recite, "val_ids": sorted(vids), "n_rows": len(rows)}
    out = {k: [] for k in a.arms}
    Lsrc = {}
    for r in rows:
        pid = r["id"]
        ep = ers.eric_train_prompt(r["problem"])
        if "L" in a.arms or "P" in a.arms:
            cands = []
            for g in gens.get(pid, []):
                if not eligible_base(g):
                    continue
                txt = transplant(g["text"])
                n = len(tok(txt, add_special_tokens=False)["input_ids"])
                if LO <= n <= HI:
                    cands.append({**g, "txt": txt, "n": n})
            sel = draw([c for c in cands if c["mode"] == "sample"], pid)
            src = "unaided"
            if sel is None:
                sel = draw([c for c in cands if c["mode"] == "rationalize"], pid); src = "rationalized"
            if sel is not None:
                comp = sel["txt"] + eos
                Lsrc[pid] = src
                if "L" in a.arms:
                    out["L"].append({"id": pid, "split": split[pid], "source": src, "prompt": ep, "completion": comp,
                                     "completion_ids": tok(comp, add_special_tokens=False)["input_ids"], "gold": C.gold(r["solution"])})
        if "S" in a.arms:
            comp = " " + r["solution"] + "\n" + eos
            out["S"].append({"id": pid, "split": split[pid], "source": "official", "prompt": ep, "completion": comp,
                             "completion_ids": tok(comp, add_special_tokens=False)["input_ids"], "gold": C.gold(r["solution"])})
        if "C" in a.arms:
            comp = "\n" + r["solution"] + eos
            out["C"].append({"id": pid, "split": split[pid], "source": "official_4shot", "prompt": C.harness_prompt(r["problem"]), "completion": comp,
                             "completion_ids": tok(comp, add_special_tokens=False)["input_ids"], "gold": C.gold(r["solution"])})
    if "P" in a.arms:
        Lrows = [x for x in out.get("L", [])] if "L" in a.arms else []
        tr = [x for x in Lrows if x["split"] == "train"]
        idx = list(range(len(tr))); rng = random.Random(15)
        while True:  # derangement: no row keeps its own completion
            rng.shuffle(idx)
            if all(i != j for i, j in enumerate(idx)):
                break
        out["P"] = [{**x, "source": "permuted_from_" + tr[idx[i]]["id"], "completion": tr[idx[i]]["completion"],
                     "completion_ids": tr[idx[i]]["completion_ids"], "gold": tr[idx[i]]["gold"]} for i, x in enumerate(tr)] + \
                   [x for x in Lrows if x["split"] == "val"]
    if "L" in a.arms:
        cov = {"all_522": len(out["L"]) / len(rows), "scored_100": sum(x["id"] in matched for x in out["L"]) / 100,
               "by_source": {s: sum(1 for v in Lsrc.values() if v == s) for s in ("unaided", "rationalized")},
               "scored_by_source": {s: sum(1 for k, v in Lsrc.items() if v == s and k in matched) for s in ("unaided", "rationalized")},
               "recitation_covered": sum(i in Lsrc for i in recite)}
        cov["gate_pass"] = cov["all_522"] >= 0.8 and cov["scored_100"] >= 0.8
        rep["L_coverage"] = cov
    for k, data in out.items():
        lens = [len(x["completion_ids"]) for x in data if x["split"] == "train"]
        if lens:
            rep[f"{k}_train_completion_tokens"] = {"n": len(lens), "median": statistics.median(lens), "p10": sorted(lens)[len(lens) // 10],
                                                   "p90": sorted(lens)[int(0.9 * len(lens))], "max": max(lens)}
        a.out_dir.mkdir(parents=True, exist_ok=True)
        tmp = a.out_dir / f"arm{k}_rows.jsonl.tmp"
        with open(tmp, "w") as fh:
            for x in data:
                fh.write(json.dumps(x) + "\n")
        os.replace(tmp, a.out_dir / f"arm{k}_rows.jsonl")
    (a.out_dir / "build_report.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps({k: v for k, v in rep.items() if k not in ("val_ids",)}, indent=1))


if __name__ == "__main__":
    main()
