#!/usr/bin/env python3
"""Build or run the historical Section 3.4 evaluation prompts.

The scored tasks are the 100 matched originals and variation snapshot 1
(100 items), which is what process_variations does after the May 13, 2025
harness change. The prompt is the harness description, four few-shot
solutions, then doc_to_text. Sampling defaults are the MyLM settings in
lm_harness_eval.py at commit 5d6c29f: temperature 0.9, top_p 0.95,
max_tokens 2048, stop at 'Problem:\\n'.

--write-prompts writes the prompts and exits. That path needs no GPU.
--run calls vLLM and writes one jsonl of generations. vLLM is not installed
on the machine that prepared this script.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

DESCRIPTION = (
    "Given a mathematics question, compose a detailed solution. Simplify your answer as much as possible. "
    "Always give the final answer inside a \\boxed{answer}. Give your answer in the format: \n"
    "Final Answer: The final answer is $\\boxed{answer}$. I hope it is correct. Here are some examples:"
)


def doc_to_text(problem: str) -> str:
    return "Problem:\n" + problem + "\n\nSolution:"


def fewshot_block(samples: list[dict]) -> str:
    parts = []
    for sample in samples:
        parts.append(doc_to_text(sample["problem"]) + "\n" + sample["solution"])
    return "\n\n".join(parts)


def build_prompt(problem: str, samples: list[dict]) -> str:
    return DESCRIPTION + "\n\n" + fewshot_block(samples) + "\n\n" + doc_to_text(problem)


def load_fewshot() -> list[dict]:
    # The four demonstrations live in the harness helper. Importing it needs a datasets stub.
    import importlib.util
    import sys
    import types

    repo = Path(__file__).resolve().parents[4]
    datasets_mod = types.ModuleType("datasets")
    datasets_mod.Dataset = object
    sys.modules.setdefault("datasets", datasets_mod)
    path = repo / "src" / "lm_evaluation_harness" / "tasks" / "putnam_axiom" / "utils.py"
    spec = importlib.util.spec_from_file_location("putnam_axiom_utils_prompts", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    samples = module.list_fewshot_samples()
    if len(samples) != 4:
        raise SystemExit(f"expected 4 few-shot samples, found {len(samples)}")
    return samples


def load_split(path: Path, snapshot: str | None) -> list[dict]:
    rows = json.loads(path.read_text())
    items = []
    for row in rows:
        if snapshot is not None and str(row.get("variation")) != snapshot:
            continue
        item_id = row["id"] if "year" not in row else f"{row['year']}_{row['id']}"
        items.append({"id": item_id, "problem": row["problem"], "solution": row["solution"]})
    return items


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--originals", type=Path, required=True)
    parser.add_argument("--variations", type=Path, required=True)
    parser.add_argument("--snapshot", default="1")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--model", default="deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")
    parser.add_argument("--temperature", type=float, default=0.9)
    parser.add_argument("--top-p", type=float, default=0.95)
    parser.add_argument("--max-tokens", type=int, default=2048)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument(
        "--tensor-parallel",
        type=int,
        default=1,
        help="May 27 lm_harness_eval.py sets tensor_parallel_size=4. 7B fits on one GPU; 1 is the default here and is a documented deviation.",
    )
    parser.add_argument("--write-prompts", action="store_true")
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    if args.write_prompts == args.run:
        raise SystemExit("Pass exactly one of --write-prompts or --run.")
    samples = load_fewshot()
    originals = load_split(args.originals, None)
    variations = load_split(args.variations, args.snapshot)
    records = []
    for split, rows in (("original", originals), ("variation", variations)):
        for row in rows:
            records.append(
                {
                    "split": split,
                    "id": row["id"],
                    "prompt": build_prompt(row["problem"], samples),
                    "solution": row["solution"],
                }
            )
    if len(records) != 200:
        raise SystemExit(f"expected 200 prompts (100 originals + 100 snapshot-{args.snapshot}), found {len(records)}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.write_prompts:
        with args.output.open("w") as handle:
            for record in records:
                handle.write(json.dumps(record) + "\n")
        print(f"wrote {len(records)} prompts to {args.output}")
        return
    try:
        from vllm import LLM, SamplingParams
    except ImportError as exc:
        raise SystemExit(
            "vLLM is not installed, so generation did not start. "
            "Install vLLM on a GPU host and re-run this command with --run. "
            f"Import error: {exc}"
        ) from exc
    llm = LLM(args.model, trust_remote_code=True, tensor_parallel_size=args.tensor_parallel)
    params = SamplingParams(
        temperature=args.temperature,
        top_p=args.top_p,
        max_tokens=args.max_tokens,
        stop="Problem:\n",
        seed=args.seed,
    )
    outputs = llm.generate([record["prompt"] for record in records], params)
    with args.output.open("w") as handle:
        for record, output in zip(records, outputs):
            handle.write(
                json.dumps(
                    {
                        "split": record["split"],
                        "id": record["id"],
                        "output": output.outputs[0].text,
                        "model": args.model,
                        "temperature": args.temperature,
                        "top_p": args.top_p,
                        "max_tokens": args.max_tokens,
                        "seed": args.seed,
                    }
                )
                + "\n"
            )
    print(f"wrote {len(records)} generations to {args.output}")


if __name__ == "__main__":
    main()
