#!/usr/bin/env python3
"""Variation guard: refuse a Putnam-AXIOM variation set in which a "variation" is a near-copy of its original.

Why: on 2026-12-05 the published Variations_v4 set was found to contain 3 variations byte-identical to their original (which is in the
fine-tuning data) and 152/500 rows >= 95% character-similar to it. See docs/reproduction/VARIATION_LEAKAGE_AUDIT.md and
docs/lessons/variation_near_copies.md.

A row FAILS if
  (1) its problem text is >= --threshold similar to the original problem (difflib.SequenceMatcher ratio on the raw text, default 0.95), or
  (2) per --answer-rule: its final \\boxed answer equals the original's AND it is >= --answer-near similar (default 0.90) ["near"],
      or its answer equals the original's whatever the similarity ["all"], or the rule is off ["off"].
      Scope of the answer rule: rows whose `type` is in --answer-types (default: variable,constant).

CLI:   python3 src/variation_guard.py --variations data/Putnam-AXIOM_Variations_v5/test.json --originals data/Putnam-AXIOM_Variations_v5/original.json
       exit code 0 = pass, 1 = fail (rows listed), 2 = usage/data error.
Eval hook: `from variation_guard import require_clean; require_clean(path_to_test_json, path_to_original_json, override=args.allow_near_copies)`.
An override is allowed only explicitly and is logged to stderr and to $VARIATION_GUARD_LOG (default ./variation_guard_overrides.log).
"""
import argparse, datetime, difflib, json, os, re, sys

def _ws(s):
    return re.sub(r"\s+", " ", s).strip()

def boxed_answer(sol):
    i = sol.rfind("\\boxed{")
    if i < 0:
        return None
    j, d = i + 7, 1
    while j < len(sol) and d:
        d += (sol[j] == "{") - (sol[j] == "}")
        j += 1
    if d:
        return None
    a = _ws(sol[i + 7:j - 1]).replace("\\dfrac", "\\frac").replace("\\tfrac", "\\frac").replace("\\left", "").replace("\\right", "")
    return re.sub(r"\s+", "", a)

def check(variations, originals, threshold=0.95, answer_rule="near", answer_near=0.90, answer_types=("variable", "constant")):
    """Return a list of failing rows (dicts). `variations`/`originals`: lists of dicts with year,id,problem,solution[,type,variation]."""
    orig = {(str(o["year"]), str(o["id"])): o for o in originals}
    bad = []
    for r in variations:
        key = (str(r["year"]), str(r["id"]))
        if key not in orig:
            raise KeyError(f"variation {key} has no original")
        o = orig[key]
        ratio = difflib.SequenceMatcher(None, o["problem"], r["problem"]).ratio()
        a_new, a_old = boxed_answer(r["solution"]), boxed_answer(o["solution"])
        same_ans = a_new is not None and a_new == a_old
        reasons = []
        if ratio >= threshold:
            reasons.append(f"similarity {ratio:.3f} >= {threshold}")
        in_scope = r.get("type", "variable") in answer_types
        if same_ans and in_scope and ((answer_rule == "all") or (answer_rule == "near" and ratio >= answer_near)):
            reasons.append(f"same final answer and similarity {ratio:.3f} >= {answer_near if answer_rule == 'near' else 0}")
        if reasons:
            bad.append(dict(item=f"{key[0]}_{key[1]}", set=str(r.get("variation", "?")), type=r.get("type"), ratio=round(ratio, 4), same_answer=same_ans, reasons=reasons))
    return bad

def _load(p):
    with open(p) as f:
        return json.load(f)

def require_clean(variations_path, originals_path, override=False, **kw):
    """Raise SystemExit(1) unless the set passes. With override=True: log loudly and continue."""
    bad = check(_load(variations_path), _load(originals_path), **kw)
    if not bad:
        return []
    msg = f"[variation_guard] {variations_path}: {len(bad)} near-copy rows (e.g. {', '.join(b['item'] + ' set ' + b['set'] for b in bad[:5])})"
    if override:
        line = f"{datetime.datetime.now().isoformat(timespec='seconds')} OVERRIDE {msg}\n"
        sys.stderr.write(line)
        with open(os.environ.get("VARIATION_GUARD_LOG", "variation_guard_overrides.log"), "a") as f:
            f.write(line)
        return bad
    sys.stderr.write(msg + "\nRefusing to run. Use a set that passes (data/Putnam-AXIOM_Variations_v5) or pass the explicit override flag (logged).\n")
    raise SystemExit(1)

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--variations", required=True); ap.add_argument("--originals", required=True)
    ap.add_argument("--threshold", type=float, default=0.95); ap.add_argument("--answer-rule", choices=["off", "near", "all"], default="near")
    ap.add_argument("--answer-near", type=float, default=0.90); ap.add_argument("--answer-types", default="variable,constant")
    ap.add_argument("--json", action="store_true", help="print failing rows as JSON")
    a = ap.parse_args(argv)
    try:
        bad = check(_load(a.variations), _load(a.originals), a.threshold, a.answer_rule, a.answer_near, tuple(a.answer_types.split(",")))
    except (OSError, KeyError, ValueError) as e:
        sys.stderr.write(f"error: {e}\n"); return 2
    if a.json:
        print(json.dumps(bad, indent=1))
    print(f"{'FAIL' if bad else 'PASS'}: {len(bad)} failing rows; by set: " + ", ".join(f"{s}={sum(1 for b in bad if b['set'] == s)}" for s in sorted({b['set'] for b in bad})))
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
