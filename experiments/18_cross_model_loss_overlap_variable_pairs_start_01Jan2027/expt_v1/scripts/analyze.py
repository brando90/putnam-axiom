"""Reproduce the aggregate paired analysis from Experiment 16's published scores."""

import argparse
from collections import Counter
import csv
from fractions import Fraction
import io
from math import comb
import os
from pathlib import Path
import subprocess

SOURCE = "1eed2f10b15b1da2cfbde5d3f1053c9dc7989add"
SOURCE_PATH = (
    "experiments/16_heldout_variable_variations_frontier_eval_start_30Dec2026/"
    "expt_v1/results/exp16_slot_scores.csv"
)
REPORT = Path(__file__).resolve().parents[1] / "results/RESULTS_paired_overlap.md"
MODELS = ("claude-opus-5-5", "gpt-6-astra")
EFFORT = "high"
EXPECTED_PAIRS = 24
COLUMNS = {"mv": "Math verification", "em": "Exact match"}
TRANSITIONS = ("00", "01", "10", "11")
EVENTS = {"10": "Loss", "01": "Recovery"}
DROP = {"00": 0, "01": -1, "10": 1, "11": 0}
SCORE_FIELDS = tuple(
    f"{side}_{column}" for column in COLUMNS for side in ("orig", "var")
)


def pair_scores(source_text, expected_pairs=EXPECTED_PAIRS):
    """Validate the complete crossed panel and retain only paired transitions."""
    reader = csv.DictReader(io.StringIO(source_text, newline=""), strict=True)
    fields = reader.fieldnames or []
    required = {"pair_id", "model", "thinking_effort", *SCORE_FIELDS}
    if len(fields) != len(set(fields)) or not required.issubset(fields):
        raise ValueError("missing or duplicate score table columns")

    by_model = {model: {} for model in MODELS}
    for row in reader:
        if None in row or None in row.values():
            raise ValueError("score table row has the wrong number of fields")
        model, pair = row["model"], row["pair_id"]
        if model not in by_model or row["thinking_effort"] != EFFORT:
            raise ValueError("unexpected model or thinking effort")
        if not pair or pair != pair.strip():
            raise ValueError("empty or malformed pair identifier")
        if pair in by_model[model]:
            raise ValueError("duplicate model-pair row")
        if any(row[field] not in ("0", "1") for field in SCORE_FIELDS):
            raise ValueError("score fields must be binary")
        by_model[model][pair] = {
            col: row[f"orig_{col}"] + row[f"var_{col}"] for col in COLUMNS
        }

    opus, astra = (by_model[model] for model in MODELS)
    if opus.keys() != astra.keys() or len(opus) != expected_pairs:
        raise ValueError(f"expected exactly {expected_pairs} complete shared pairs")

    return {
        col: [(opus[pair][col], astra[pair][col]) for pair in opus]
        for col in COLUMNS
    }


def exact_sign_flip(changes):
    """Count all within-pair sign flips, with multiplicity, for the sum statistic."""
    distribution = Counter({0: 1})
    for magnitude in (abs(value) for value in changes if value):
        next_distribution = Counter()
        for total, count in distribution.items():
            next_distribution[total + magnitude] += count
            next_distribution[total - magnitude] += count
        distribution = next_distribution
    threshold = abs(sum(changes))
    extreme = sum(count for total, count in distribution.items() if abs(total) >= threshold)
    return Fraction(extreme, sum(distribution.values()))


def binomial_upper_tail(successes, n, prob):
    return sum(
        comb(n, k) * prob**k * (1 - prob)**(n - k)
        for k in range(successes, n + 1)
    )


def binomial_lower_bound(successes, n):
    if successes == 0:
        return 0.0
    low, high = 0.0, 1.0
    for _ in range(60):
        mid = (low + high) / 2
        if binomial_upper_tail(successes, n, mid) < 0.025:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def direction_interval(positive, negative):
    """Equal-tailed Clopper–Pearson interval conditional on a nonzero change."""
    n = positive + negative
    if n == 0:
        return None
    return binomial_lower_bound(positive, n), 1 - binomial_lower_bound(negative, n)


def overlap(pairs, event):
    left = sum(opus == event for opus, _ in pairs)
    right = sum(astra == event for _, astra in pairs)
    shared = sum(opus == astra == event for opus, astra in pairs)
    either = left + right - shared
    return left, right, shared, either


def jaccard(shared, either):
    return shared / either if either else None


def cell_range(values, formatter=str):
    defined = [value for value in values if value is not None]
    if not defined:
        return "undefined"
    return f"{formatter(min(defined))} to {formatter(max(defined))}"


def percentage(value):
    return f"{value:.2%}"


def points(value):
    return f"{100 * value:+.2f}"


def format_overlap(shared, either):
    if not either:
        return "undefined (empty union)"
    return f"{shared}/{either} ({percentage(jaccard(shared, either))})"


def direction_summary(changes):
    positive = sum(value > 0 for value in changes)
    negative = sum(value < 0 for value in changes)
    interval = direction_interval(positive, negative)
    if interval is None:
        return "undefined (no nonzero changes)"
    low, high = (percentage(value) for value in interval)
    return f"{positive}/{positive + negative} [{low}, {high}]"


def md_row(*cells):
    return "| " + " | ".join(map(str, cells)) + " |"


def score_report(title, pairs):
    n = len(pairs)
    joint = Counter(pairs)
    opus, astra = zip(*pairs)
    model_transitions = (Counter(opus), Counter(astra))
    opus_drops = [DROP[transition] for transition in opus]
    astra_drops = [DROP[transition] for transition in astra]
    contrasts = [opus - astra for opus, astra in zip(opus_drops, astra_drops)]
    score_label = f"Thinking effort for both source models is {EFFORT}."
    lines = [
        f"## {title}", "",
        f"{n} matched pairs. {score_label}", "",
        "| Model | Thinking effort | Both wrong (00) | Recovery (01) | Loss (10) | Both correct (11) | Original correct | Variation correct |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for model, counts in zip(MODELS, model_transitions):
        lines.append(md_row(
            model, EFFORT, *(counts[key] for key in TRANSITIONS),
            f"{counts['10'] + counts['11']}/{n}",
            f"{counts['01'] + counts['11']}/{n}",
        ))
    lines.extend([
        "", "Each cell in the joint table counts pairs. Opus is on rows and Astra is on columns.", "",
        "| Opus \\ Astra | 00 | 01 | 10 | 11 |",
        "|---|---:|---:|---:|---:|",
    ])
    for left in TRANSITIONS:
        lines.append(md_row(left, *(joint[left, right] for right in TRANSITIONS)))
    lines.extend([
        "",
        "| Event | Opus only | Astra only | Both | Either | Jaccard overlap |",
        "|---|---:|---:|---:|---:|---|",
    ])
    deletions = [pairs[:i] + pairs[i + 1:] for i in range(n)]
    overlap_ranges = []
    for event, label in EVENTS.items():
        left, right, shared, either = overlap(pairs, event)
        lines.append(md_row(
            label, left - shared, right - shared, shared, either, format_overlap(shared, either)
        ))
        overlap_by_deletion = [overlap(remaining, event) for remaining in deletions]
        shared_counts = [counts[2] for counts in overlap_by_deletion]
        union_counts = [counts[3] for counts in overlap_by_deletion]
        ratios = [jaccard(count, union) for count, union in zip(shared_counts, union_counts)]
        overlap_ranges.append(md_row(
            label, cell_range(shared_counts), cell_range(union_counts),
            cell_range(ratios, percentage), ratios.count(None),
        ))

    lines.extend([
        "",
        f"Opus loss with Astra recovery occurred on {joint['10', '01']}/{n} pairs. "
        f"Opus recovery with Astra loss occurred on {joint['01', '10']}/{n}.",
        "",
        "| Event | Shared count range | Union count range | Jaccard range | Undefined deletions |",
        "|---|---:|---:|---|---:|",
        *overlap_ranges,
        "",
        "| Paired change | Mean drop (points) | Leave-one-pair-out range (points) | Exact two-sided p | Positive among nonzero [95% interval] |",
        "|---|---:|---|---:|---|",
    ])
    for label, changes in zip((*MODELS, "Opus minus Astra"), (opus_drops, astra_drops, contrasts)):
        total = sum(changes)
        leave_one = [(total - value) / (n - 1) for value in changes]
        p_value = exact_sign_flip(changes)
        lines.append(md_row(
            label, points(total / n), cell_range(leave_one, points),
            f"{float(p_value):.6g}", direction_summary(changes),
        ))
    contrast_counts = Counter(contrasts)
    lines.extend([
        "", "The contrast on each pair is the Opus drop minus the Astra drop.", "",
        "| Pair contrast | −2 | −1 | 0 | +1 | +2 |",
        "|---|---:|---:|---:|---:|---:|",
        md_row("Pairs", *(contrast_counts[value] for value in range(-2, 3))),
    ])
    return "\n".join(lines)


def column_agreement(panel):
    """Describe paired agreement while retaining only aggregate counts."""
    transitions = [
        (mv, em)
        for math_verification, exact_match in zip(panel["mv"], panel["em"], strict=True)
        for mv, em in zip(math_verification, exact_match, strict=True)
    ]
    slot_differences = sum(
        left != right for mv, em in transitions for left, right in zip(mv, em, strict=True)
    )
    loss_differences = sum((mv == "10") != (em == "10") for mv, em in transitions)
    recovery_differences = sum((mv == "01") != (em == "01") for mv, em in transitions)
    return (
        f"The columns differ on {slot_differences}/{len(transitions) * 2} score slots, "
        f"{loss_differences}/{len(transitions)} model-pair loss indicators and "
        f"{recovery_differences}/{len(transitions)} model-pair recovery indicators."
    )


def render(panel):
    n = len(panel["mv"])
    sections = [
        "# Experiment 18 · Paired overlap on released scores • 01-01-2027",
        "",
        "**TLDR:** Aggregate reconstruction of the two released score columns on the same "
        "Experiment 16 pairs. The corrected verdict remains `MIXED_OR_UNDERPOWERED`.",
        "",
        f"Score source at `{SOURCE}`. "
        f"[Published score file](https://github.com/brando90/putnam-axiom/blob/{SOURCE}/{SOURCE_PATH}).",
        "",
        f"Coverage is {n} shared pairs, {n * 2} model-pair rows and {n * 4}/{n * 4} "
        "score slots per column. Each sensitivity range removes one whole pair at a time.",
        "",
        column_agreement(panel),
        "",
        *[score_report(title, panel[col]) + "\n" for col, title in COLUMNS.items()],
        "## Interpretation and assumptions",
        "",
        "Drops are original minus variation scores. Positive contrasts indicate a larger Opus drop. "
        "Jaccard overlap divides the shared count by the union. An empty union has no overlap fraction.",
        "",
        "Exact p-values are exploratory and unadjusted. Within-model tests flip the signs of the "
        "nonzero drops (exact McNemar). The between-model test flips the signs of the nonzero "
        "Opus-minus-Astra contrasts, keeping their magnitudes. These reference distributions assume "
        "joint sign symmetry with independent flips under the relevant null.",
        "",
        "The 95% Clopper–Pearson intervals describe the conditional direction share among nonzero "
        "changes, under independent signs with a common direction probability. Leave-one-pair-out "
        "ranges describe influence on this panel. Overlap and mean drops are fixed-panel descriptions.",
        "",
        "The selected public panel and one archived attempt per slot give limited evidence about new "
        "problems, unseen parameters, repeated attempts or other model configurations. The Opus "
        "instruction-context deviation reported in Experiment 16 is inherited on both sides. "
        "The relative contribution of benchmark items, scoring and solver behavior remains unmeasured. "
        "Experiment 16's Holm-adjusted decision governs its scientific conclusion. Independent Seat B "
        "verification of the proposed answer-key edits remains pending in the source receipt.",
        "",
        "[Preregistration](../../PREREG.md) · [Findings and reproduction](../../results.md)",
    ]
    return "\n".join(sections) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check the deposited report byte-for-byte")
    args = parser.parse_args()
    try:
        source = subprocess.run(
            ["git", "--no-pager", "show", f"{SOURCE}:{SOURCE_PATH}"],
            cwd=Path(__file__).resolve().parent,
            env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_NO_REPLACE_OBJECTS": "1"},
            check=True, capture_output=True, encoding="utf-8",
        )
        report = render(pair_scores(source.stdout))
        if args.check:
            if report.encode("utf-8") != REPORT.read_bytes():
                parser.exit(1, "Deposited report differs from the offline reconstruction.\n")
            print("Verified deposited report from 24 pairs and 96 score slots per column.")
        else:
            print(report, end="")
    except subprocess.CalledProcessError:
        parser.exit(1, f"The pinned published score file must be available locally at {SOURCE}.\n")
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"Offline reconstruction failed: {error}\n")


if __name__ == "__main__":
    main()
