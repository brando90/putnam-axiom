import Mathlib

namespace P23

-- Monday = 0, Wednesday = 2. The proleptic Gregorian epoch is Monday 01-01-0001.
-- There are 334 days before December in a common year, plus a leap increment.
def weekday (day y : ℕ) : ℕ :=
  (365 * (y - 1) + y / 4 + y / 400 - y / 100 + 333 + day) % 7

def hits (day start n : ℕ) : ℕ :=
  ∑ i ∈ Finset.range n, if weekday day (start + i) = 2 then 1 else 0

def frequency (day start n : ℕ) : ℚ := (hits day start n : ℚ) / n

-- N counts sampled years in the question. The solution reuses N for hits.
def Spec (day : ℕ) (a : ℕ → ℕ → ℚ) : Prop :=
  ∀ start n : ℕ, 0 < start → 0 < n → frequency day start n = a start n

def gold (_ n : ℕ) : ℚ := n / 400
def wrong (_ _ : ℕ) : ℚ := 1 / 7

theorem single (day start : ℕ) : hits day start 1 = if weekday day start = 2 then 1 else 0 := by
  unfold hits
  rw [Finset.sum_range_one, add_zero]

theorem witness : frequency 25 2000 1 = 0 ∧ frequency 25 2024 1 = 1 := by
  norm_num [frequency, single, weekday]

theorem refutes (day : ℕ) : ¬ Spec day gold := by
  intro h
  have hz := h 2000 1 (by decide) (by decide)
  by_cases w : weekday day 2000 = 2 <;> norm_num [gold, frequency, single, w] at hz

theorem negative (day : ℕ) : ¬ Spec day wrong := by
  intro h
  have hz := h 2000 1 (by decide) (by decide)
  by_cases w : weekday day 2000 = 2 <;> norm_num [wrong, frequency, single, w] at hz

theorem periodic (day y : ℕ) (hy : 0 < y) : weekday day (y + 400) = weekday day y := by
  have h4 : (y + 400) / 4 = y / 4 + 100 := Nat.add_mul_div_right y 100 (by decide : 0 < 4)
  have h100 : (y + 400) / 100 = y / 100 + 4 := Nat.add_mul_div_right y 4 (by decide : 0 < 100)
  have h400 : (y + 400) / 400 = y / 400 + 1 := Nat.add_mul_div_right y 1 (by decide : 0 < 400)
  unfold weekday
  rw [h4, h100, h400]
  have he : 365 * (y + 400 - 1) + (y / 4 + 100) + (y / 400 + 1) - (y / 100 + 4) + 333 + day =
      365 * (y - 1) + y / 4 + y / 400 - y / 100 + 333 + day + 20871 * 7 := by
    have : y / 100 ≤ y / 4 := Nat.div_le_div_left (by decide : 4 ≤ 100) (by decide : 0 < 4)
    omega
  rw [he, Nat.add_mul_mod_self_right]

theorem split (day start n : ℕ) (hs : 0 < start) :
    hits day start (400+n) = hits day start 400 + hits day start n := by
  unfold hits
  rw [Finset.sum_range_add]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  rw [show start + (400 + i) = start + i + 400 by omega, periodic day (start+i) (by omega)]

theorem cycles (day start q r : ℕ) (hs : 0 < start) :
    hits day start (400*q+r) = q * hits day start 400 + hits day start r := by
  induction q with
  | zero => simp
  | succ q ih =>
    rw [show 400*(q+1)+r = 400+(400*q+r) by omega, split day start _ hs, ih]
    ring

def corrected (day start n : ℕ) : ℚ :=
  (((n / 400 * hits day start 400 + hits day start (n % 400) : ℕ) : ℚ) / n)

theorem template (day : ℕ) : Spec day (corrected day) := by
  intro start n hs _
  have he := cycles day start (n / 400) (n % 400) hs
  rw [show 400 * (n / 400) + n % 400 = n by omega] at he
  unfold frequency corrected
  rw [he]

end P23
