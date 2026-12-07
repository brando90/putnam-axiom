"""PREREG_AMENDMENT_15 (A15, requested as "A14"): shared helpers for the CoT-preserving fine-tune.
Prompt builders for the chat (R1 native) format and the 4-shot harness training format, grading, the A13/A14 validation slice,
and the AMENDMENT 14 per-request seed. Imports the existing builders so bytes match the other experiments exactly."""
from __future__ import annotations
import hashlib, importlib.util, json, random, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import eval_generate as eg  # noqa: E402
import eval_run_snap as ers  # noqa: E402
REPO = HERE.parents[3]
DATA = REPO / "data"
TRAIN_FILE = DATA / "Putnam_AXIOM_Original_v3.json"
MATCHED = DATA / "Putnam-AXIOM_Variations_v4" / "original.json"
VARS = DATA / "Putnam-AXIOM_Variations_v4" / "test.json"
R1_SUFFIX = "\nPlease reason step by step, and put your final answer within \\boxed{}."  # DeepSeek-R1 recommended; same as math500_probe.py
_U = None


def utils():
    global _U
    if _U is None:
        import types  # the harness utils import datasets only for its Dataset type; stub it as eval_generate.load_fewshot does
        try:
            import datasets  # noqa: F401
        except Exception:
            m = types.ModuleType("datasets"); m.Dataset = object; sys.modules["datasets"] = m
        _U = ers.load_utils()
    return _U


def gold(solution: str) -> str:
    U = utils()
    return U.normalize_final_answer(U.remove_boxed(U.last_boxed_only_string(solution)))


def correct(text: str, gold_answer: str) -> int:
    return int(utils().process_results({"answer": gold_answer}, [text])["exact_match"])


def chat_prompt(tok, problem: str, hint: str | None = None) -> str:
    """R1 native chat template; generation prompt ends with '<|Assistant|><think>\\n'. BOS stripped (vLLM / the trainer add it)."""
    content = problem + R1_SUFFIX + (hint or "")
    q = tok.apply_chat_template([{"role": "user", "content": content}], tokenize=False, add_generation_prompt=True)
    return q[len(tok.bos_token):] if tok.bos_token and q.startswith(tok.bos_token) else q


_SAMPLES = None


def harness_prompt(problem: str) -> str:
    """Exactly eval_generate.build_prompt (the 4-shot harness reconstruction scored as 'harness')."""
    global _SAMPLES
    if _SAMPLES is None:
        _SAMPLES = eg.load_fewshot()
    return eg.build_prompt(problem, _SAMPLES)


def val_ids(rows: list, frac: float = 0.1, seed: int = 0) -> list:
    """Same rule as train_sft.py --val-frac 0.1 --val-seed 0 (A13): seeded sample of originals that are NOT matched eval problems."""
    matched = json.loads(MATCHED.read_text())
    mids = {f"{r['year']}_{r['id']}" if "year" in r else r["id"] for r in matched}
    cand = [i for i, r in enumerate(rows) if r["id"] not in mids]
    n_val = round(frac * len(rows))
    return [rows[i]["id"] for i in sorted(random.Random(seed).sample(cand, n_val))]


def rseed(eval_seed: int, split: str, item_id: str, snap: str) -> int:
    """AMENDMENT 14 per-request seed (identical formula to eval_run_snap.py)."""
    return int(hashlib.sha256(f"{eval_seed}|{split}|{item_id}|{snap}".encode()).hexdigest()[:8], 16)
