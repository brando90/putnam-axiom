"""Prompt builders for the Putnam-AXIOM Lean 4 verification pipeline (AT-4240). python3.8 safe."""
import json

VERDICTS = ("correct, wrong_key, vacuous, over_constrained, problem_defect, unresolved")

PREAMBLE = """You are one stage of a Lean 4 verification pipeline for Putnam-AXIOM (arXiv:2508.08292), a benchmark of Putnam problems graded by comparing a final \\boxed{} answer with a stored reference key. Lean is 4.22.0 with Mathlib at tag v4.22.0 (no other imports). The pipeline's goal: for every item, a FAITHFUL Lean 4 statement and a verdict on the stored reference key. Do not trust the stored key or the stored solution: derive the answer yourself (by hand, or with python/sympy if you can run it; check small cases or numerics). Be precise and concise. No web search.

Verdict vocabulary (use exactly these strings):
- correct: the formal statement is faithful and non-vacuous and the stored key is the correct answer, so the statement is true.
- wrong_key: the formal statement is faithful and non-vacuous, but the stored key is mathematically wrong or not equivalent to the correct answer (the statement with the stored key is false; give the correct answer).
- vacuous: the hypotheses are unsatisfiable, or the conclusion is trivially true (for example it follows from the hypotheses without the key), so the statement says nothing. State whether the defect is in the formalization or already in the source problem.
- over_constrained: the formal statement adds assumptions the problem does not make (or restricts a domain), so it is true only for a subset of the cases the problem covers, or the key is right only on that subset.
- problem_defect: the source problem text is so ill-posed or ambiguous that no single faithful statement exists. A standard reading with the key right under it is NOT a problem_defect (use correct and list the reading in assumptions). A side request that is ill-posed or trivial while the main answer is right is NOT a problem_defect either (use correct and list it in side_issues).
- unresolved: you cannot decide; say what is missing.
"""

LEAN_RULES = """Lean file rules:
- Start with `import Mathlib`, then `open` lines you need, then everything inside `namespace PA`. Use Lean 4 / Mathlib syntax of Mathlib v4.22.0 (e.g. `Real.sqrt`, `Real.pi`, `∫ x in a..b, f x`, `Finset.sum`, `Polynomial ℝ`, `Complex`, `Set`, `IsLeast`, `Nat.Prime`).
- Reference key: write it as a Lean term with `noncomputable abbrev answer : T := ...` (use the correct type T). The theorem `statement` characterizes the problem's question with `answer` plugged in, so that `statement` is TRUE exactly when the stored key is correct (for example `IsLeast {n | P n} answer`, `{x | P x} = {answer}`, `∀ x, P x ↔ x = answer`, `(∫ x in 0..1, f x) = answer`). For prove-type problems with a final quantity, put the quantity in the same way. Never use the stored key to make the statement trivially true.
- Faithful means: every hypothesis of the problem and no extra one; each quantifier over the problem's own domain (ℕ vs ℕ+ vs ℤ vs ℝ vs ℂ); the same function/sequence definitions; conditions such as "positive", "distinct", "real-valued continuous" kept. If the problem is ambiguous, choose the standard reading and say so in NOTES.
- The proof of `statement` is `by sorry`. That must be the ONLY sorry in the file outside the NONVAC region.
- Prefer these answer shapes: `{x | P x} = {answer}` or `∀ x, P x ↔ x = answer` for "find the value(s)"; `IsLeast`/`IsGreatest` for extremal questions; `(∑ᶠ ...) = answer` together with a Finite conjunct for sums over solution sets; `answer` may be a function of the problem's free inputs. Coordinates are acceptable for geometry (state the placement in assumptions).
- If the source solution itself states a qualification (for example "assume f is not identically zero") that the problem text omits, add it as a hypothesis only if the solution derives the key under it, list it in assumptions, and say in evidence that the problem text omits it. Lean's `0^0 = 1` and division by zero conventions matter: check them.
- Lesson from an earlier audit (item 1947_2, a functional equation): its formalization excluded a solution the problem permits (the continuous zero function) and did not establish uniqueness, so a "proved" statement did not say what the problem asks. For "find all f" or "find the unique f" problems: state the full characterization as an iff or set equality over exactly the problem's hypotheses (including continuity or positivity only if the problem states it), include degenerate members such as the zero function or constant functions when the problem's domain allows them, and make the statement say that nothing else qualifies. Do not add an anchor hypothesis (for example f(c) > 0) that the problem does not state, unless the source solution needs it and you list it in assumptions. Do not replace a definition by a convenient equal one without a proof (for example a binomial-sum definition of a sequence the problem defines recursively): use the problem's own definition.
- Region markers: put the line `-- @@core` before the definitions and `statement`, and `-- @@nonvac` before the non-vacuity region. A region runs to the next `-- @@` marker or the end of the file. Do not put anything else after the markers' names.
- Non-vacuity region: a fully proved (no sorry, no native_decide, standard axioms only) `theorem nonvacuity : ∃ <inputs>, <all hypotheses of statement, without the conclusion>` giving a concrete witness. If no hypotheses exist, prove the trivial `example : True := trivial`. If you truly cannot prove one, leave the region with only a comment saying why.
"""

OUT_RULES = """Answer format (exactly these markers, nothing after ===END===):
===LEAN===
<the complete Lean file>
===JSON===
{"own_answer": "<your derived answer, in LaTeX/plain text>", "key_correct": true|false|"unsure", "verdict": "<one of: %s>", "defect_location": "formalization|source|none", "evidence": "<2-5 sentences: how you checked the key, what in the statement is faithful or not>", "assumptions": ["<readings or conventions you chose>"], "side_issues": ["<anything else wrong in the problem or key that does not change the verdict>"]}
===END===""" % VERDICTS


def clip(s, n):
    s = s or ""
    return s if len(s) <= n else s[:n] + "\n...[cut %d chars]" % (len(s) - n)


def orig_block(it):
    return ("ITEM %s (answer_type: %s)\n\nPROBLEM (stored text):\n%s\n\nSTORED SOLUTION:\n%s\n\nSTORED REFERENCE KEY (last \\boxed{} of the stored solution):\n%s\n"
            % (it["item"], it["answer_type"], it["problem"], clip(it["solution"], 6000), it["key"]))


def writer_orig(it):
    return PREAMBLE + "\nYOUR STAGE: WRITER. Write the Lean 4 statement and judge the key.\n\n" + LEAN_RULES + "\n" + orig_block(it) + "\n" + OUT_RULES


def tmpl_block(t):
    o = t["original"]
    s = "TEMPLATE %s: functional variation template of original %s (answer_type %s).\n\nORIGINAL PROBLEM:\n%s\n\nORIGINAL STORED SOLUTION:\n%s\n\nORIGINAL KEY: %s\n" % (
        t["item"], t["original_id"], o["answer_type"], o["problem"], clip(o["solution"], 3500), o["key"])
    g = t.get("generator")
    if g:
        s += "\nGENERATOR (python; the template's parameters, their generators, and the text functions):\n```python\n%s\n```\nparameter domains: %s\noriginal parameter values: %s\n" % (
            clip(g["source"], 9000), json.dumps(g["domains"]), json.dumps(g["original_params"]))
        if g.get("note"):
            s += "NOTE: %s\n" % g["note"]
    s += "\nRELEASED VARIATIONS (5 rows of the dataset):\n"
    for k, r in enumerate(t["released"]):
        s += "\n[instance R%d] row %d, type=%s\nPROBLEM: %s\nSTORED KEY: %s\n" % (k + 1, r["row"], r["type"], clip(r["problem"], 2500), r["key"])
    s += "\nSAMPLED AND EDGE DRAWS (parameter draws of the generator; keys are the last \\boxed{} of the generated solution):\n"
    for k, d in enumerate(t["draws"]):
        if "error" in d:
            s += "\n[instance D%d] kind=%s: generator refused (%s)\n" % (k + 1, d["kind"], d["error"][:120])
        else:
            s += "\n[instance D%d] kind=%s type=%s params=%s\nPROBLEM: %s\nKEY: %s\n" % (k + 1, d["kind"], d["type"], json.dumps(d["params"]), clip(d["problem"], 1800), d["key"])
    return s


TMPL_RULES = """TEMPLATE task. Formalize the TEMPLATE once, as a parametric Lean statement, then check every instance against it.
- `-- @@core`: `def`/`abbrev` names for the template: parameters as arguments (use the type each parameter really has), a function `answer (params...) : T` giving the key as a closed form in the parameters (as the generator's solution text derives it), the domain hypothesis `Dom (params...) : Prop` capturing which parameter values the generator can produce AND for which the problem is well posed, and `theorem statement (params...) (h : Dom params...) : <characterization of the question with answer params plugged in> := by sorry`. Rename-only parameters (variable letters) are not Lean parameters: they do not change the statement. If every parameter is rename-only, take `Dom` to be `True` and `answer` a constant. A string parameter that changes the problem's meaning (e.g. a letter colliding with a constant) is a generator defect: flag it.
- For EACH instance whose parameters differ from the original (all constant/significant-type released rows and numeric draws), add two regions, with the instance's concrete parameter values:
  `-- @@inst_<ID>` : `example := statement <args> (by <proof of Dom at those args, e.g. norm_num or decide>)` (shows the instance is in the domain and the statement specializes), and
  `-- @@key_<ID>` : `example : answer <args> = <the instance's stored key as a Lean term> := by <norm_num / ring / simp / field_simp ...>` (a machine check that the instance's stored key equals the template's key function at those parameters). If the stored key cannot be written as a Lean term, write only a comment saying why. Do not weaken the check to make it pass: a failing key region is information (a candidate wrong key), keep it honest.
  <ID> is R1..R5 or D1.. exactly as in the instance labels. An instance that uses the original's own parameter values but has a different stored key from the original is NOT rename-only: give it regions. Instances that only rename variable letters (same parameters, same key up to the renaming) need no regions (list them in JSON "rename_only_instances"). Also read each instance's PROBLEM text: flag instances whose text is inconsistent (a letter used for two roles, a partial rename, a changed question). Instances where the generator refused need none.
- `-- @@nonvac`: as in the single-item rules, for the template statement.
- Edge draws (kind=edge_min/edge_max) test the corners of the parameter domain: say in "edge_notes" whether the key formula is still valid there (degenerate cases, zero divisors, empty sets).
"""

TMPL_OUT = """Answer format (exactly these markers, nothing after ===END===):
===LEAN===
<the complete Lean file>
===JSON===
{"own_answer": "<your derived closed form in the parameters>", "key_correct": true|false|"unsure", "verdict": "<one of: %s>", "defect_location": "formalization|source|generator|none", "evidence": "<3-6 sentences>", "assumptions": ["..."], "side_issues": ["..."], "rename_only_instances": ["R1"], "edge_notes": "<...>", "instances_flagged": [{"id": "R2", "problem": "<what is wrong: key does not match the formula, domain violated, text inconsistent>"}]}
===END===""" % VERDICTS


def writer_tmpl(t):
    return PREAMBLE + "\nYOUR STAGE: WRITER. Write the template statement, the instance checks, and judge the keys.\n\n" + LEAN_RULES + "\n" + TMPL_RULES + "\n" + tmpl_block(t) + "\n" + TMPL_OUT


def compile_report(rep):
    s = "COMPILE RESULT: %s\n" % rep["summary"]
    if rep.get("errors"):
        s += "Errors (file line numbers refer to the file below):\n" + clip("\n".join(rep["errors"]), 6000) + "\n"
    if rep.get("regions"):
        s += "Region status: " + json.dumps(rep["regions"]) + "\n"
    return s


def fix_prompt(kind, base_prompt_block, lean, rep, notes_json):
    return PREAMBLE + "\nYOUR STAGE: FIX COMPILE ERRORS. Your earlier Lean file did not compile cleanly. Return the corrected complete file in the same answer format. Fix syntax and elaboration errors; do not change what the statement says unless an error shows it was unfaithful. Regions @@inst_*/@@key_* may keep an error only if it is a true mismatch (then keep it honest and say so in evidence).\n\n" + LEAN_RULES + ("\n" + TMPL_RULES if kind == "tmpl" else "") + "\n" + base_prompt_block + "\nYOUR PREVIOUS FILE:\n```lean\n" + lean + "\n```\n\n" + compile_report(rep) + "\n" + (TMPL_OUT if kind == "tmpl" else OUT_RULES)


READER_OUT = """Answer format (exactly these markers, nothing after ===END===):
===JSON===
{"own_answer": "<the answer you derived independently, before looking at the stored key>", "stored_key_matches_own_answer": true|false|"unsure", "faithful": true|false, "fidelity_issues": ["<each place where the Lean statement differs from the problem: extra hypothesis, missing hypothesis, wrong domain, wrong conclusion>"], "hypotheses_satisfiable": true|false|"unsure", "verdict": "<one of: %s>", "defect_location": "formalization|source|generator|none", "evidence": "<3-6 sentences>", "side_issues": ["<...>"], "suggested_fix": "<what the writer must change, or empty>", "instances_flagged": [{"id": "R2", "problem": "<...>"}]}
===END===""" % VERDICTS


def reader_prompt(kind, block, lean, rep):
    return (PREAMBLE + "\nYOUR STAGE: INDEPENDENT READER (different model family from the writer). Judge the Lean statement below. Do the following in order: (1) derive the answer to the problem yourself WITHOUT looking at the stored key (cover your eyes for it until step 3); (2) read the Lean file line by line and compare it with the problem text: list every difference (missing or extra hypothesis, wrong domain, wrong conclusion, answer not tied to the question); (3) compare your answer with the stored key and decide whether the statement as written is true; (4) check hypotheses are satisfiable (the nonvacuity region proves it if it compiled) and that the conclusion is not trivially true; (5) pick the verdict. The verdict is about the formalization plus the stored key: a faithful statement whose stored key is right is `correct` even if you noticed side issues (list them in side_issues).\n"
            + ("For a template, also look at every flagged instance and edge draw.\n" if kind == "tmpl" else "")
            + "\n" + block + "\nLEAN FILE:\n```lean\n" + lean + "\n```\n\n" + compile_report(rep) + "\n" + READER_OUT)


def revise_prompt(kind, block, lean, rep, reader_json):
    return (PREAMBLE + "\nYOUR STAGE: WRITER REVISION. An independent reader reviewed your Lean statement and reports the issues below. Fix the formalization if the reader is right; if you disagree, keep the file and justify in evidence. Never change the stored key to make a statement true. Return the full file in the standard answer format.\n\n" + LEAN_RULES + ("\n" + TMPL_RULES if kind == "tmpl" else "") + "\n" + block
            + "\nYOUR FILE:\n```lean\n" + lean + "\n```\n\n" + compile_report(rep) + "\nREADER REPORT:\n" + json.dumps(reader_json, indent=1) + "\n\n" + (TMPL_OUT if kind == "tmpl" else OUT_RULES))


def adjudicator_prompt(kind, block, lean, rep, w, r):
    return (PREAMBLE + "\nYOUR STAGE: ADJUDICATOR (third model family). Two earlier stages disagree about this item. Decide independently: derive the true answer yourself first (compute, check with python/sympy if you can), then decide who is right. You see their claims after the item.\n\n"
            + block + "\nLEAN FILE:\n```lean\n" + lean + "\n```\n\n" + compile_report(rep)
            + "\nWRITER CLAIM: " + json.dumps(w) + "\nREADER CLAIM: " + json.dumps(r) + "\n\n" + READER_OUT)
