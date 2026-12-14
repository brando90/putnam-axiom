#!/usr/bin/env python3
"""Optimizer-step arithmetic for the historical fine-tuning scripts.

The step count follows Hugging Face transformers 4.51.3 Trainer.set_initial_training_values:
num_update_steps_per_epoch = max(len(dataloader) // gradient_accumulation_steps, 1).
len(dataloader) is the number of micro-batches on one process. With the default
DistributedSampler (drop_last False), each process sees ceil(N / world_size) examples.
This is the formula in the May 2025 transformers release, not a measured trainer_state.json.
"""

from __future__ import annotations

import json
import math
from pathlib import Path


def dataloader_length(n_examples: int, per_device_batch: int, world_size: int, drop_last: bool = False) -> int:
    if world_size < 1:
        raise ValueError("world_size must be >= 1")
    if drop_last and n_examples % world_size != 0:
        num_samples = math.ceil((n_examples - world_size) / world_size)
    else:
        num_samples = math.ceil(n_examples / world_size)
    if drop_last:
        return num_samples // per_device_batch
    return math.ceil(num_samples / per_device_batch)


def steps_per_epoch(n_examples: int, per_device_batch: int, grad_accum: int, world_size: int) -> int:
    length = dataloader_length(n_examples, per_device_batch, world_size)
    return max(length // grad_accum, 1)


def effective_batch(per_device_batch: int, grad_accum: int, world_size: int) -> int:
    return per_device_batch * grad_accum * world_size


def scenario(name: str, n: int, bs: int, accum: int, world: int, epochs: int, save_steps: int) -> dict:
    spe = steps_per_epoch(n, bs, accum, world)
    total = math.ceil(epochs * spe)
    # Last checkpoint name that still exists if save_total_limit keeps rolling
    # 100-step saves and training stops at `total` (the next save has not happened).
    last_save = (total // save_steps) * save_steps
    return {
        "name": name,
        "n_examples": n,
        "per_device_batch_size": bs,
        "gradient_accumulation_steps": accum,
        "world_size": world,
        "effective_batch": effective_batch(bs, accum, world),
        "dataloader_length_per_process": dataloader_length(n, bs, world),
        "optimizer_steps_per_epoch": spe,
        "configured_epochs": epochs,
        "optimizer_steps_at_configured_epochs": total,
        "epochs_represented_by_300_steps": round(300 / spe, 4),
        "epochs_represented_by_65_steps": round(65 / spe, 4),
        "last_save_steps_100_if_stopped_at_configured_epochs": last_save,
        "checkpoint_300_still_on_disk_if_save_total_limit_2": last_save <= 300 or (total < 400),
    }


def main() -> None:
    n = 522
    rows = [
        scenario("march30_lora_7b_single_process_10ep", n, 2, 4, 1, 10, 100),
        scenario("march31_14b_visible_gpus_4_10ep", n, 1, 8, 4, 10, 100),
        scenario("march31_14b_if_launched_as_one_process", n, 1, 8, 1, 10, 100),
        scenario("may27_7b_torchrun_2gpu_20ep", n, 2, 4, 2, 20, 100),
        scenario("may27_hparams_but_world_size_1_20ep", n, 2, 4, 1, 20, 100),
        scenario("rebuttal_5ep_world_size_1_bs2_accum4", n, 2, 4, 1, 5, 100),
        scenario("rebuttal_5ep_world_size_2_bs2_accum4", n, 2, 4, 2, 5, 100),
        scenario("rebuttal_5ep_world_size_4_bs2_accum4", n, 2, 4, 4, 5, 100),
    ]
    # Locked expectations from the transformers 4.51.3 floor-division formula.
    by_name = {r["name"]: r for r in rows}
    assert by_name["rebuttal_5ep_world_size_1_bs2_accum4"]["optimizer_steps_per_epoch"] == 65
    assert by_name["rebuttal_5ep_world_size_1_bs2_accum4"]["optimizer_steps_at_configured_epochs"] == 325
    assert by_name["rebuttal_5ep_world_size_2_bs2_accum4"]["optimizer_steps_per_epoch"] == 32
    assert by_name["rebuttal_5ep_world_size_2_bs2_accum4"]["optimizer_steps_at_configured_epochs"] == 160
    assert by_name["may27_7b_torchrun_2gpu_20ep"]["optimizer_steps_at_configured_epochs"] == 640
    assert by_name["march31_14b_visible_gpus_4_10ep"]["optimizer_steps_per_epoch"] == 16
    # 300 is not an integer epoch boundary under any of these world sizes.
    for r in rows:
        spe = r["optimizer_steps_per_epoch"]
        assert 300 % spe != 0, r["name"]

    out = {
        "formula": "transformers 4.51.3: steps_per_epoch = max(len(dataloader) // grad_accum, 1); len(dataloader) = ceil(ceil(N / world_size) / per_device_batch) with DistributedSampler drop_last=False",
        "dataset_length_assumed": n,
        "note": "No trainer_state.json was recovered. These rows are arithmetic, not a measured run.",
        "rows": rows,
        "reading": {
            "checkpoint_65": "Under world size 1, batch 2, accumulation 4, one epoch is 65 optimizer steps. The commented checkpoint-65 path matches exactly one epoch of that shape.",
            "checkpoint_300_vs_5_epochs": "Five epochs at that shape is 325 steps. save_steps=100 writes checkpoint-300 and does not write checkpoint-400 until step 400. A run configured for 5 epochs and stopped at step 325 would still have checkpoint-300 as its newest 100-step save (25 steps, 0.38 epoch, before the nominal end). That is a hypothesis, not a recovered log.",
            "checkpoint_300_vs_may27_launch": "commands.md launches torchrun --nproc_per_node=2. At world size 2 the same batch and accumulation give 32 steps per epoch, so 300 steps is 9.375 epochs, and 5 epochs is 160 steps. checkpoint-300 does not sit on the 5-epoch boundary of the committed two-GPU launch.",
        },
    }
    dest = Path(__file__).resolve().parents[1] / "results" / "step_arithmetic.json"
    dest.write_text(json.dumps(out, indent=2) + "\n")
    print(f"wrote {dest}")
    for r in rows:
        print(
            f"{r['name']}: {r['optimizer_steps_per_epoch']} steps/epoch, "
            f"{r['configured_epochs']} ep -> {r['optimizer_steps_at_configured_epochs']} steps, "
            f"300 steps = {r['epochs_represented_by_300_steps']} ep"
        )


if __name__ == "__main__":
    main()
