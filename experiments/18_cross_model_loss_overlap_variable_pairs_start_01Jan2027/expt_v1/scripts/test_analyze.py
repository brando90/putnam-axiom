"""Synthetic fixtures for the paired statistic, source validation, and reporting."""

import csv
from fractions import Fraction
import io
from itertools import product
from math import sqrt
import unittest

from analyze import (
    MODELS,
    SCORE_FIELDS,
    direction_interval,
    exact_sign_flip,
    pair_scores,
    render,
    score_report,
)

FIELDS = ["model", "thinking_effort", "pair_id", *SCORE_FIELDS]
OPUS, ASTRA = MODELS
ROWS = [
    [OPUS, "high", "synthetic-first", "1", "0", "1", "1"],
    [OPUS, "high", "synthetic-second", "0", "1", "1", "0"],
    [ASTRA, "high", "synthetic-second", "1", "0", "0", "1"],
    [ASTRA, "high", "synthetic-first", "1", "0", "0", "0"],
]


def csv_text(rows=ROWS, header=FIELDS):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream)
    writer.writerow(header)
    writer.writerows(rows)
    return stream.getvalue()


class ScoreTableTests(unittest.TestCase):
    def test_match_by_pair_id_and_keep_both_columns(self):
        panel = pair_scores(csv_text(), expected_pairs=2)
        self.assertEqual(panel["mv"], [("10", "10"), ("01", "10")])
        self.assertEqual(panel["em"], [("11", "00"), ("10", "01")])

    def test_missing_required_header(self):
        with self.assertRaisesRegex(ValueError, "columns"):
            pair_scores(csv_text(header=FIELDS[:-1]), expected_pairs=2)

    def test_duplicate_header(self):
        with self.assertRaisesRegex(ValueError, "columns"):
            pair_scores(csv_text(header=[*FIELDS, FIELDS[-1]]), expected_pairs=2)

    def test_duplicate_model_pair(self):
        with self.assertRaisesRegex(ValueError, "duplicate model-pair"):
            pair_scores(csv_text([*ROWS, ROWS[0]]), expected_pairs=2)

    def test_mismatched_pair_sets_with_equal_model_counts(self):
        different = ROWS[-1].copy()
        different[2] = "synthetic-other"
        with self.assertRaisesRegex(ValueError, "2 complete shared pairs"):
            pair_scores(csv_text([*ROWS[:-1], different]), expected_pairs=2)

    def test_missing_on_one_side(self):
        with self.assertRaisesRegex(ValueError, "2 complete shared pairs"):
            pair_scores(csv_text(ROWS[:-1]), expected_pairs=2)

    def test_missing_whole_pair(self):
        with self.assertRaisesRegex(ValueError, "2 complete shared pairs"):
            pair_scores(csv_text([ROWS[0], ROWS[3]]), expected_pairs=2)

    def test_extra_complete_pair(self):
        with self.assertRaisesRegex(ValueError, "1 complete shared pairs"):
            pair_scores(csv_text(), expected_pairs=1)

    def test_empty_or_nonbinary_score(self):
        for bad_value in ("", "2", "True"):
            with self.subTest(bad_value=bad_value):
                invalid = [*ROWS[0][:-1], bad_value]
                with self.assertRaisesRegex(ValueError, "binary"):
                    pair_scores(csv_text([invalid, *ROWS[1:]]), expected_pairs=2)

    def test_wrong_number_of_fields(self):
        for invalid in (ROWS[0][:-1], [*ROWS[0], "extra"]):
            with self.subTest(width=len(invalid)):
                with self.assertRaisesRegex(ValueError, "number of fields"):
                    pair_scores(csv_text([invalid, *ROWS[1:]]), expected_pairs=2)

    def test_unexpected_model(self):
        invalid = ["synthetic-other-model", *ROWS[0][1:]]
        with self.assertRaisesRegex(ValueError, "unexpected model"):
            pair_scores(csv_text([invalid, *ROWS[1:]]), expected_pairs=2)

    def test_unexpected_effort(self):
        invalid = [OPUS, "low", *ROWS[0][2:]]
        with self.assertRaisesRegex(ValueError, "thinking effort"):
            pair_scores(csv_text([invalid, *ROWS[1:]]), expected_pairs=2)

    def test_blank_pair_identifier(self):
        invalid = [OPUS, "high", "", *ROWS[0][3:]]
        with self.assertRaisesRegex(ValueError, "pair identifier"):
            pair_scores(csv_text([invalid, *ROWS[1:]]), expected_pairs=2)

    def test_bad_csv(self):
        with self.assertRaises(csv.Error):
            pair_scores(csv_text() + '"unclosed', expected_pairs=2)


class ExactUncertaintyTests(unittest.TestCase):
    def test_exact_mcnemar_and_no_discordance(self):
        self.assertEqual(exact_sign_flip([1, 1, 1, 1, 0, 0]), Fraction(1, 8))
        self.assertEqual(exact_sign_flip([1, 1, 1, -1, 0]), Fraction(5, 8))
        self.assertEqual(exact_sign_flip([0, 0]), 1)

    def test_magnitude_sensitive_null_matches_direct_enumeration(self):
        for changes in product(range(-2, 3), repeat=4):
            signed_sums = [
                sum(change * sign for change, sign in zip(changes, signs))
                for signs in product((-1, 1), repeat=len(changes))
            ]
            more_extreme = sum(abs(total) >= abs(sum(changes)) for total in signed_sums)
            self.assertEqual(exact_sign_flip(changes), Fraction(more_extreme, len(signed_sums)))
        self.assertEqual(exact_sign_flip([2, 2, -1]), Fraction(1, 2))

    def test_direction_interval_endpoints(self):
        self.assertIsNone(direction_interval(0, 0))
        for total in (1, 4, 24):
            with self.subTest(total=total):
                bound = 0.025 ** (1 / total)
                low, high = direction_interval(total, 0)
                self.assertAlmostEqual(low, bound)
                self.assertEqual(high, 1)
                low, high = direction_interval(0, total)
                self.assertEqual(low, 0)
                self.assertAlmostEqual(high, 1 - bound)

    def test_direction_interval_interior(self):
        low, high = direction_interval(1, 1)
        self.assertAlmostEqual(low, 1 - sqrt(0.975))
        self.assertAlmostEqual(high, sqrt(0.975))


class ReportTests(unittest.TestCase):
    def test_joint_table_and_deletion_ranges(self):
        pairs = [("10", "10"), ("10", "01"), ("11", "11"), ("00", "01")]
        report = score_report("Synthetic", pairs)
        self.assertIn("| 10 | 0 | 1 | 1 | 0 |", report)
        self.assertIn("| Loss | 1 | 0 | 1 | 2 | 1/2 (50.00%) |", report)
        self.assertIn("| Recovery | 0 | 2 | 0 | 2 | 0/2 (0.00%) |", report)
        self.assertIn("| Loss | 0 to 1 | 1 to 2 | 0.00% to 100.00% | 0 |", report)
        self.assertIn("Opus loss with Astra recovery occurred on 1/4 pairs.", report)
        self.assertIn("| Opus minus Astra | +75.00 | +33.33 to +100.00 | 0.5 |", report)
        self.assertIn("| Pairs | 0 | 0 | 2 | 1 | 1 |", report)

    def test_singleton_event_has_an_undefined_deletion(self):
        report = score_report("Synthetic", [("10", "10"), ("11", "11"), ("00", "00")])
        self.assertIn("| Loss | 0 to 1 | 0 to 1 | 100.00% to 100.00% | 1 |", report)
        self.assertIn("| Recovery | 0 to 0 | 0 to 0 | undefined | 3 |", report)
        self.assertIn("undefined (no nonzero changes)", report)

    def test_aggregate_only_and_column_agreement(self):
        report = render(pair_scores(csv_text(), expected_pairs=2))
        self.assertNotIn("synthetic-", report)
        self.assertIn("6/8 score slots, 4/4 model-pair loss indicators", report)
        self.assertIn("2/4 model-pair recovery indicators", report)
        self.assertIn("## Math verification", report)
        self.assertIn("## Exact match", report)


if __name__ == "__main__":
    unittest.main()
