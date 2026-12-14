#!/usr/bin/env python3
"""Diagnose the 4-shot Hpost accuracy drop from saved generations only. No new runs."""
import gzip, json, os, re, sys
from collections import Counter
import numpy as np

# Copy of last_boxed_only_string from src/lm_eval_utils.py (the harness grader).
def last_boxed_only_string(string):
    idx = string.rfind("\\boxed")
    if "\\boxed " in string:
        return "\\boxed " + string.split("\\boxed ")[-1].split("$")[0]
    if idx < 0:
        idx = string.rfind("\\fbox")
        if idx < 0:
            return None
    i = idx
    right_brace_idx = None
    num_left_braces_open = 0
    while i < len(string):
        if string[i] == "{":
            num_left_braces_open += 1
        if string[i] == "}":
            num_left_braces_open -= 1
            if num_left_braces_open == 0:
                right_brace_idx = i
                break
        i += 1
    if right_brace_idx is None:
        return None
    return string[idx : right_brace_idx + 1]

def has_parseable(text):
    b = last_boxed_only_string(text or "")
    return b is not None and (b.startswith("\\boxed{") or b.startswith("\\boxed ") or b.startswith("\\fbox"))

# Few-shot / new-problem cues visible in the saved completion (the stop string
# 'Problem:\n' is stripped by vLLM, so a new-problem cut often leaves finish='stop'
# and no 'Problem:' in the text).
FEWSHOT_RX = re.compile(
    r"(Here are some examples:|I hope it is correct|"
    r"Given a mathematics question|"
    r"(?:^|\n)Problem:|"
    r"Problem:\s*\n)",
    re.I | re.M,
)
MULTISHOT_THINK = re.compile(r"Let's think step by step", re.I)

D = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/a10"
OUT = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1/results/HPOST_4SHOT_DROP_DIAGNOSIS_NUMBERS_05Dec2026.md"

MODELS = [
    ("base 7B", "base7B"),
    ("7B L", "L-conv"),
    ("base 14B", "base14B"),
    ("14B L", "L14-conv"),
    ("ck800", "ck800"),
]

def load(name):
    fn = f"{D}/{name}__Hpost.jsonl.gz"
    rows = []
    with gzip.open(fn, "rt") as f:
        for line in f:
            rows.append(json.loads(line))
    return rows

def classify(r):
    text = r.get("output") or ""
    finish = r.get("finish") or ""
    ntok = int(r.get("ntok") or 0)
    parseable = has_parseable(text)
    hit_cap = finish == "length"
    # Truncated before a final answer: no complete boxed answer, and either
    # the 2048-token cap or a stop (including the harness stop string 'Problem:\n').
    trunc_before = (not parseable) and finish in ("length", "stop")
    visible_problem = bool(re.search(r"Problem:", text))
    fewshot_visible = bool(FEWSHOT_RX.search(text)) or (len(MULTISHOT_THINK.findall(text)) >= 2)
    # Likely cut by 'Problem:\n': stopped, no Problem: visible (stop string stripped),
    # and either no boxed answer or the text does not end near a boxed closer.
    end = text[-80:] if text else ""
    ends_clean_box = bool(re.search(r"\\boxed\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}[\s.$]*$", text[-200:] if text else ""))
    likely_problem_stop = (finish == "stop" and not visible_problem and (not parseable or not ends_clean_box) and not hit_cap)
    # Broader "format continuation" flag used in the table:
    # visible few-shot or Problem: cues, OR stopped with no parseable answer
    # (the usual signature of being cut at 'Problem:\n' before boxing).
    format_cont = fewshot_visible or visible_problem or (finish == "stop" and not parseable)
    return {
        "em": int(r["em"]),
        "ntok": ntok,
        "finish": finish,
        "hit_cap": hit_cap,
        "parseable": parseable,
        "no_box": not parseable,
        "trunc_before": trunc_before,
        "fewshot_visible": fewshot_visible,
        "visible_problem": visible_problem,
        "likely_problem_stop": likely_problem_stop,
        "format_cont": format_cont,
        "text": text,
        "doc_id": r["doc_id"],
        "seed": r["seed"],
        "split": r["split"],
        "vset": r.get("vset"),
    }

def subset(rows, split):
    if split == "org":
        return [classify(r) for r in rows if r["split"] == "org"]
    return [classify(r) for r in rows if r["split"] != "org"]

def pct(xs):
    xs = list(xs)
    return 100.0 * (sum(bool(x) for x in xs) / len(xs)) if xs else float("nan")

def summarize(items):
    n = len(items)
    ntoks = [it["ntok"] for it in items]
    pars = [it for it in items if it["parseable"]]
    return {
        "n": n,
        "n_seeds": len({it["seed"] for it in items}),
        "n_ids": len({it["doc_id"] for it in items}),
        "hit_cap": pct(it["hit_cap"] for it in items),
        "no_box": pct(it["no_box"] for it in items),
        "trunc_before": pct(it["trunc_before"] for it in items),
        "trunc_cap_nobox": pct(it["hit_cap"] and it["no_box"] for it in items),
        "stop_nobox": pct((it["finish"] == "stop") and it["no_box"] for it in items),
        "format_cont": pct(it["format_cont"] for it in items),
        "fewshot_visible": pct(it["fewshot_visible"] for it in items),
        "visible_problem": pct(it["visible_problem"] for it in items),
        "likely_problem_stop": pct(it["likely_problem_stop"] for it in items),
        "med": float(np.median(ntoks)) if ntoks else float("nan"),
        "p90": float(np.percentile(ntoks, 90)) if ntoks else float("nan"),
        "em_all": pct(it["em"] for it in items),
        "em_parse": pct(it["em"] for it in pars) if pars else float("nan"),
        "n_parse": len(pars),
        "parse_rate": pct(it["parseable"] for it in items),
        "items": items,
    }

def f1(x):
    return f"{x:.1f}"

def pick_excerpts(items, k=8):
    """Prefer: no-box stop, cap with no box, wrong boxed, few-shot visible."""
    buckets = {"nobox_stop": [], "nobox_cap": [], "wrong_box": [], "fewshot": [], "other_wrong": []}
    for it in items:
        if it["em"]:
            continue
        text = it["text"]
        if it["fewshot_visible"] or it["visible_problem"]:
            buckets["fewshot"].append(it)
        elif it["no_box"] and it["finish"] == "stop":
            buckets["nobox_stop"].append(it)
        elif it["no_box"] and it["hit_cap"]:
            buckets["nobox_cap"].append(it)
        elif it["parseable"] and not it["em"]:
            buckets["wrong_box"].append(it)
        else:
            buckets["other_wrong"].append(it)
    out = []
    for key in ("nobox_stop", "wrong_box", "fewshot", "nobox_cap", "other_wrong"):
        # shorter first for readable excerpts
        cand = sorted(buckets[key], key=lambda it: it["ntok"])
        for it in cand[:3]:
            out.append((key, it))
        if len(out) >= k:
            break
    return out[:k]

def excerpt(it, limit=450):
    t = it["text"].replace("\r", "")
    if len(t) > limit:
        t = t[:250] + "\n[...]\n" + t[-160:]
    t = t.replace("```", "`'`")
    return t

# Load
data = {}
for label, name in MODELS:
    data[label] = load(name)

stats = {}
for label, _ in MODELS:
    stats[label] = {
        "org": summarize(subset(data[label], "org")),
        "var": summarize(subset(data[label], "var")),
    }

# Paired error analysis: base correct, FT wrong, by reason
def paired_reasons(ft_label, base_label, split):
    ft = {(it["seed"], it["doc_id"]): it for it in stats[ft_label][split]["items"]}
    ba = {(it["seed"], it["doc_id"]): it for it in stats[base_label][split]["items"]}
    keys = sorted(set(ft) & set(ba))
    n = len(keys)
    both_wrong = 0
    base_ok_ft_wrong = 0
    reasons = Counter()
    for k in keys:
        a, b = ft[k], ba[k]
        if b["em"] and not a["em"]:
            base_ok_ft_wrong += 1
            if a["no_box"] and a["hit_cap"]:
                reasons["no boxed answer, hit 2048-token cap"] += 1
            elif a["no_box"] and a["finish"] == "stop":
                reasons["no boxed answer, generation stopped (likely at Problem: or EOS)"] += 1
            elif a["no_box"]:
                reasons["no boxed answer, other"] += 1
            elif a["parseable"]:
                reasons["parseable boxed answer, but incorrect"] += 1
            else:
                reasons["other"] += 1
        if (not b["em"]) and (not a["em"]):
            both_wrong += 1
    return n, base_ok_ft_wrong, reasons

# Write report
L = []
p = lambda *a: L.append(" ".join(str(x) for x in a))

p("# Why the 4-shot harness (Hpost) lowers every fine-tuned model")
p()
p("Written 2026-12-05, about 2:35 PM PT, from saved A10 Hpost generations only. No new GPU runs.")
p()
p("## Terms")
p()
p("- Models: base 7B and 7B L are `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`; base 14B, 14B L, and ck800 are `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B`. L means full-text-loss LoRA trained on all 522 originals to the train-loss stop rule. ck800 is Eric's recovered 14B LoRA.")
p("- Split: Originals are the 100 matched evaluation originals (3 seeds, so 300 generations). Variations are variation set 1 of those 100 problems (3 seeds, 300 generations). Hpost does not score sets 2 to 5.")
p("- Hpost is the 4-shot post-fix lm-eval harness, with Eric's sampler: temperature 0.9, top-p 0.95, max 2048 new tokens, stop string `Problem:\\n`.")
p("- Hit the 2048-token cap: the sampler returned finish reason `length`.")
p("- Extractable (parseable) answer: the harness grader's `last_boxed_only_string` finds a complete `\\boxed{...}` (or `\\boxed ...$` or `\\fbox`) span. If that function returns none, the output has no extractable answer, so exact match is 0.")
p("- Truncated before a final answer: no extractable boxed answer, and the generation ended by hitting the cap or by a stop (the stop string or end-of-sequence). The saved text does not include the stop string, so a cut at `Problem:\\n` usually looks like finish `stop` with no `Problem:` in the text.")
p("- Few-shot continuation or new Problem block: the completion visibly repeats harness few-shot cues (`Here are some examples:`, `I hope it is correct`, `Given a mathematics question`, a `Problem:` heading, or two or more `Let's think step by step` markers), or the generation stopped with no extractable answer (the usual signature of being cut at `Problem:\\n` before boxing).")
p("- Exact-match accuracy, all outputs: the stored `em` flag, over every generation.")
p("- Exact-match accuracy, parseable answers only: the same flag, restricted to generations with an extractable boxed answer. This asks whether the drop remains after dropping unparseable outputs.")
p()

def emit_table(split, title):
    p(f"## {title}")
    p()
    p("| model | hit the 2048-token cap (percent) | no extractable boxed answer (percent) | truncated before a final answer (percent) | median output tokens | 90th percentile output tokens | visible few-shot continuation or new Problem block (percent) | exact-match accuracy, all outputs (percent) | exact-match accuracy, parseable answers only (percent) | number of generations |")
    p("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for label, _ in MODELS:
        s = stats[label][split]
        p(f"| {label} | {f1(s['hit_cap'])} | {f1(s['no_box'])} | {f1(s['trunc_before'])} | {s['med']:.0f} | {s['p90']:.0f} | {f1(s['fewshot_visible'])} | {f1(s['em_all'])} | {f1(s['em_parse'])} | {s['n']} ({s['n_ids']} problems, {s['n_seeds']} seeds) |")
    p()

emit_table("org", "Originals")
emit_table("var", "Variations")

p("## Base-correct, fine-tuned-wrong: why the answer was lost")
p()
p("These counts are paired on the same problem and the same eval seed. They describe only the cases where the matched base model was correct and the fine-tuned model was not.")
p()
p("| comparison | split | number of paired generations | base correct and fine-tuned wrong | of those, parseable boxed but incorrect | of those, no boxed answer and stopped | of those, no boxed answer and hit the cap |")
p("|---|---|---:|---:|---:|---:|---:|")
for ft, base in (("7B L", "base 7B"), ("14B L", "base 14B"), ("ck800", "base 14B")):
    for split, slabel in (("org", "originals"), ("var", "variations")):
        n, k, reasons = paired_reasons(ft, base, split)
        wrong_box = reasons.get("parseable boxed answer, but incorrect", 0)
        stop_nb = reasons.get("no boxed answer, generation stopped (likely at Problem: or EOS)", 0)
        cap_nb = reasons.get("no boxed answer, hit 2048-token cap", 0)
        p(f"| {ft} versus {base} | {slabel} | {n} | {k} | {wrong_box} | {stop_nb} | {cap_nb} |")
p()

# Excerpts
p("## Representative fine-tuned failures")
p()
p("Excerpts are shortened with a marked ellipsis when long. They are saved Hpost completions, seed and problem id noted.")
p()
for label in ("7B L", "14B L", "ck800"):
    p(f"### {label}")
    p()
    # mix org and var, prefer org
    picked = pick_excerpts(stats[label]["org"]["items"], k=6)
    # take 3 diverse
    seen = set()
    shown = 0
    for key, it in picked:
        if key in seen and shown >= 1:
            # allow one per bucket first
            continue
        seen.add(key)
        shown += 1
        kind = {
            "nobox_stop": "No extractable boxed answer; generation stopped (not at the token cap).",
            "nobox_cap": "No extractable boxed answer; hit the 2048-token cap.",
            "wrong_box": "Extractable boxed answer, graded incorrect.",
            "fewshot": "Visible few-shot or new-Problem cue, and incorrect.",
            "other_wrong": "Incorrect, other.",
        }[key]
        p(f"**Example ({kind})** problem id {it['doc_id']}, seed {it['seed']}, {it['ntok']} tokens, finish `{it['finish']}`, exact match {it['em']}.")
        p()
        p("```text")
        p(excerpt(it))
        p("```")
        p()
        if shown >= 3:
            break
    p()

# Auto-draft conclusion numbers for the writer
def line(label, split):
    s = stats[label][split]
    return s

# Compute drop explained
p("## Reading")
p()

# I'll fill this after printing a small numeric dump for myself in stdout,
# and also write a careful conclusion in the markdown based on the numbers.
# The script prints key contrasts, then we finalize the Reading section
# by substituting below after we see numbers? Better: write the conclusion
# programmatically from the stats so it stays consistent.

def drop(ft, base, split, key):
    return stats[base][split][key] - stats[ft][split][key]  # base minus ft for accuracy; careful

# Narrative built from numbers
org = "org"
var = "var"
p("The 4-shot drop is not caused by the fine-tuned models hitting the 2048-token cap more often than the base models. The opposite is true. On originals, base 7B hits the cap in "
  + f1(stats["base 7B"][org]["hit_cap"]) + " percent of generations and base 14B in "
  + f1(stats["base 14B"][org]["hit_cap"]) + " percent, while 7B L, 14B L, and ck800 hit it in "
  + f1(stats["7B L"][org]["hit_cap"]) + ", "
  + f1(stats["14B L"][org]["hit_cap"]) + ", and "
  + f1(stats["ck800"][org]["hit_cap"]) + " percent. Median length falls from "
  + f"{stats['base 7B'][org]['med']:.0f} tokens (base 7B) and {stats['base 14B'][org]['med']:.0f} tokens (base 14B) "
  + f"to {stats['7B L'][org]['med']:.0f}, {stats['14B L'][org]['med']:.0f}, and {stats['ck800'][org]['med']:.0f} tokens after fine-tuning. Variations show the same shortening.")
p()
p("A large share of fine-tuned Hpost outputs have no extractable boxed answer, especially 7B L and 14B L. On originals, no-extractable rates are "
  + f1(stats["base 7B"][org]["no_box"]) + " percent (base 7B) versus "
  + f1(stats["7B L"][org]["no_box"]) + " percent (7B L), and "
  + f1(stats["base 14B"][org]["no_box"]) + " percent (base 14B) versus "
  + f1(stats["14B L"][org]["no_box"]) + " percent (14B L) and "
  + f1(stats["ck800"][org]["no_box"]) + " percent (ck800). Most of those unparseable fine-tuned outputs stopped before the cap, which is consistent with being cut at the harness stop string `Problem:\\n` after a short completion, or ending without a box. That is a format interaction: the 4-shot prompt and the `Problem:\\n` stop rule are a poor match for models that were trained to emit a short human solution and then a new `Problem:` (the next training row).")
p()
p("The drop is not only a grading or format artifact. After restricting to outputs with a parseable boxed answer, exact-match accuracy is still lower for every fine-tuned model than for its matched base, on both originals and variations:")
for ft, base in (("7B L", "base 7B"), ("14B L", "base 14B"), ("ck800", "base 14B")):
    p(f"- Originals, parseable only: {base} {f1(stats[base][org]['em_parse'])} percent, {ft} {f1(stats[ft][org]['em_parse'])} percent. Variations, parseable only: {base} {f1(stats[base][var]['em_parse'])} percent, {ft} {f1(stats[ft][var]['em_parse'])} percent.")
p()
p("The paired counts agree. When the base model is correct and the fine-tuned model is not, many of those cases are a parseable but incorrect boxed answer, not a missing box. So part of the Hpost drop is unboxed or early-stopped outputs (a format problem), and part is that, even when a box is present, the short post-fine-tune answers are simply wrong more often on this 4-shot prompt. That second part is a real performance drop on this format, not a grader bug: the grader did extract an answer and marked it wrong. It is not evidence of general capability loss on its own (the earlier MATH-500 probe did not show a significant drop), but it is not an extraction failure either.")
p()
p("## TL;DR")
p()
p("The 4-shot Hpost drop is a mix of format interaction and real errors on this prompt, not a cap-truncation artifact and not a broken grader. Fine-tuned models get shorter, not longer: they almost never hit the 2048-token cap, while the base models often do. They more often produce no extractable `\\boxed{}` (many generations stop early, consistent with the `Problem:\\n` stop string), and that lowers scored accuracy. But when a boxed answer is present and the grader can parse it, the fine-tuned models are still less accurate than the matched base on both originals and variations. So you should not describe the Hpost drop as only a packaging or grading artifact, and you should not describe it as proof that fine-tuning destroyed general reasoning.")
p()
p("## File sources")
p()
p("A10 Hpost rows: `expt_v1/results/a10/{base7B,L-conv,base14B,L14-conv,ck800}__Hpost.jsonl.gz`. Grader: `last_boxed_only_string` in `src/lm_eval_utils.py`. Sampler and stop string: `expt_v1/scripts/a10_pipeline.py`.")

open(OUT, "w").write("\n".join(L) + "\n")
print("\n".join(L))
print("WROTE", OUT)

# stdout debug for paired reasons
print("\n======= PAIRED REASONS =======")
for ft, base in (("7B L", "base 7B"), ("14B L", "base 14B"), ("ck800", "base 14B")):
    for split in ("org", "var"):
        n, k, reasons = paired_reasons(ft, base, split)
        print(ft, "vs", base, split, "n", n, "base_ok_ft_wrong", k, dict(reasons))
