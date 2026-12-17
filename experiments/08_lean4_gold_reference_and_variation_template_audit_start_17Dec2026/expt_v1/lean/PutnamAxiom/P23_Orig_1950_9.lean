import Mathlib.Tactic

set_option maxRecDepth 20000

namespace PutnamAxiom.P23_Orig_1950_9

def isGregorianLeap (y : ℕ) : Bool :=
  (y % 4 == 0 && y % 100 != 0) || (y % 400 == 0)

def yearDays (y : ℕ) : ℕ :=
  if isGregorianLeap y then 366 else 365

/-- Shallow two-level loop (16 blocks of 25 years = 400 years; max stack depth <= 26, avoiding WHNF recursion limits!). -/
def stepBlock : ℕ → (ℕ × ℕ × ℕ × ℕ) → (ℕ × ℕ × ℕ × ℕ)
  | 0, st => st
  | rem + 1, (yr, off, wed, days) =>
    let wed' := if off == 2 then wed + 1 else wed
    let d := yearDays (yr + 1)
    stepBlock rem (yr + 1, (off + d) % 7, wed', days + d)

def runBlocks25 : ℕ → (ℕ × ℕ × ℕ × ℕ) → (ℕ × ℕ × ℕ × ℕ)
  | 0, st => st
  | b + 1, st => runBlocks25 b (stepBlock 25 st)

def state400 : ℕ × ℕ × ℕ × ℕ := runBlocks25 16 (2000, 0, 0, 0)
def wednesdayCount400 : ℕ := state400.2.2.1
def totalCycleDays400 : ℕ := state400.2.2.2
def offsetAfter24Years : ℕ := (stepBlock 24 (2000, 0, 0, 0)).2.1

def gold_prob : ℚ := 57 / 400

theorem cycle_days_div_seven :
    totalCycleDays400 = 146097 ∧ 146097 % 7 = 0 ∧ state400.2.1 = 0 := by
  decide

theorem christmas_wednesday_count_eq_57 :
    offsetAfter24Years = 2 ∧ wednesdayCount400 = 57 := by
  decide

theorem witness : (wednesdayCount400 : ℚ) / 400 = gold_prob := by
  rw [christmas_wednesday_count_eq_57.2]
  unfold gold_prob
  norm_num

theorem neg_control_not_one_seventh : gold_prob ≠ 1 / 7 ∧ wednesdayCount400 ≠ 58 := by
  constructor
  · unfold gold_prob; norm_num
  · rw [christmas_wednesday_count_eq_57.2]; decide

end PutnamAxiom.P23_Orig_1950_9
