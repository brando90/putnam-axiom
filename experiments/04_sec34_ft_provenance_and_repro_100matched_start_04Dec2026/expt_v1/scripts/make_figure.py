#!/usr/bin/env python3
"""Bar chart of the published Section 3.4 accuracies.

The bars are the numbers written in the ICML rebuttal and the paper.
They are not a reproduction. The y-axis is accuracy on the named 100-item set.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parents[1] / "figures" / "published_sec34_accuracies.png"


def main() -> None:
    labels = ["100 originals", "100 variations"]
    before = [23, 12]
    after = [80, 33]
    x = range(len(labels))
    width = 0.36
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    bars_b = ax.bar([i - width / 2 for i in x], before, width, label="Before fine-tuning", color="#4C78A8")
    bars_a = ax.bar([i + width / 2 for i in x], after, width, label="After fine-tuning", color="#F58518")
    ax.set_ylabel("Reported accuracy on the 100-item set (percent, higher is better)")
    ax.set_xticks(list(x), labels)
    ax.set_ylim(0, 100)
    ax.set_title("Published Putnam-AXIOM Section 3.4 numbers (not a new run)")
    ax.grid(True, which="major", axis="y", alpha=0.4)
    ax.legend(frameon=False)
    for bars in (bars_b, bars_a):
        for bar in bars:
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 1.5,
                f"{int(bar.get_height())}",
                ha="center",
                va="bottom",
                fontsize=10,
            )
    fig.tight_layout()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=160)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
