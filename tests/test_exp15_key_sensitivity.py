"""Check all registered withdrawal scenarios against the immutable source rows."""
import runpy
from pathlib import Path


def test_exp15_key_sensitivity():
    experiment = "15_matched65_key_subset_sensitivity_start_30Dec2026"
    scripts = Path(__file__).resolve().parents[1] / "experiments" / experiment / "expt_v1/scripts"
    runpy.run_path(str(scripts / "verify_numbers.py"))["check"]()
