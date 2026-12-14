#!/usr/bin/env python3
"""Two label rules for the same token ids.

full_text: next-token loss on every non-pad token. This is what
DataCollatorForLanguageModeling(mlm=False) does, and it is what the March 30,
2025 LoRA script uses. The instruction, the problem, and the solution all
receive loss.

prompt_masked: tokens before the solution span are -100, so the loss is only
on the solution. That is the later objective Eric Chen described on May 29,
2025. No 2025 training script in this repository implements it.
"""

from __future__ import annotations

import json
from pathlib import Path

SOLUTION_MARK = "\nSolution: "


def split_prefix(text: str) -> str:
    idx = text.rfind(SOLUTION_MARK)
    if idx < 0:
        raise ValueError("training text has no solution marker")
    return text[: idx + len(SOLUTION_MARK)]


def full_text_labels(token_ids: list[int], pad_id: int) -> list[int]:
    return [-100 if token == pad_id else token for token in token_ids]


def prompt_masked_labels(token_ids: list[int], prefix_len: int, pad_id: int) -> list[int]:
    labels = []
    for index, token in enumerate(token_ids):
        if index < prefix_len or token == pad_id:
            labels.append(-100)
        else:
            labels.append(token)
    return labels


def training_text(problem: str, solution: str) -> str:
    return (
        "Given a mathematics question, compose a detailed solution. Simplify your answer as much as possible. "
        "Always give the final answer inside a \\boxed{answer}. Give your answer in the format: \n"
        "Final Answer: The final answer is $\\boxed{answer}$.\n"
        f"\n\nProblem: {problem}\n"
        f"Solution: {solution}\n"
    )


def main() -> None:
    text = training_text("What is 1+1?", "Add them. The answer is $\\boxed{2}$.")
    prefix = split_prefix(text)
    assert prefix.endswith(SOLUTION_MARK)
    assert "boxed{2}" not in prefix
    # A stand-in tokenizer: one id per character, pad id 0, and 0 is not a real character id.
    ids = [index + 1 for index in range(len(text))]
    prefix_len = len(prefix)
    full = full_text_labels(ids, pad_id=0)
    masked = prompt_masked_labels(ids, prefix_len, pad_id=0)
    assert full == ids
    assert masked[:prefix_len] == [-100] * prefix_len
    assert masked[prefix_len:] == ids[prefix_len:]
    assert any(token != -100 for token in masked)
    # The solution body is supervised under both rules. The problem statement is
    # supervised only under the full-text rule.
    problem_region = text.index("What is 1+1?")
    assert full[problem_region] != -100
    assert masked[problem_region] == -100
    snap = Path(__file__).resolve().parents[1] / "historical_snapshots"
    scripts = {}
    for path in sorted(snap.glob("ft_*.py")):
        tree_src = path.read_text()
        scripts[path.name] = {
            "uses_language_modeling_collator": "DataCollatorForLanguageModeling" in tree_src,
            "writes_minus_100": "-100" in tree_src,
            "live_fewshot_string": "Here are some examples" in tree_src and "# \"Here are some examples" not in tree_src.split("Here are some examples")[0][-5:],
        }
    # The March 30 file has the few-shot sentence only after Emily's edit.
    # Detect a live (not commented) few-shot line by AST string constants.
    import ast

    for path in sorted(snap.glob("ft_*.py")):
        constants = [
            node.value
            for node in ast.walk(ast.parse(path.read_text()))
            if isinstance(node, ast.Constant) and isinstance(node.value, str)
        ]
        scripts[path.name]["live_fewshot_string"] = any("Here are some examples" in value for value in constants)
        scripts[path.name]["live_solution_in_prompt"] = any("example['solution']" in value or "{example['solution']}" in value for value in constants) or "example['solution']" in path.read_text()
    report = {
        "full_text_supervised_tokens": sum(token != -100 for token in full),
        "prompt_masked_supervised_tokens": sum(token != -100 for token in masked),
        "prefix_tokens": prefix_len,
        "historical_scripts": scripts,
        "march_30_script": "DataCollatorForLanguageModeling(mlm=False) copies input ids to labels. No -100 is written for the prompt. The solution string is inside the trained text.",
    }
    assert scripts["ft_41ab6b4_2025-03-30.py"]["uses_language_modeling_collator"]
    assert scripts["ft_41ab6b4_2025-03-30.py"]["writes_minus_100"] is False
    assert scripts["ft_41ab6b4_2025-03-30.py"]["live_fewshot_string"] is False
    assert scripts["ft_e86c0f7_2025-03-30_emily.py"]["live_fewshot_string"] is True
    assert scripts["ft_e86c0f7_2025-03-30_emily.py"]["writes_minus_100"] is False
    assert scripts["ft_5d6c29f_2025-05-27.py"]["writes_minus_100"] is False
    assert scripts["ft_5d6c29f_2025-05-27.py"]["live_fewshot_string"] is False
    dest = Path(__file__).resolve().parents[1] / "results" / "loss_mask_self_test.json"
    dest.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
