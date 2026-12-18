import Mathlib

open Filter Topology

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1 / 4

def Minimizes (a b : ℕ) (p : ℕ → ℤ) : Prop :=
  ∀ q : ℕ, 0 < q → ∀ k : ℤ,
    |(p q : ℝ) / (q : ℝ) - (a : ℝ) / (b : ℝ)| ≤
      |(k : ℝ) / (q : ℝ) - (a : ℝ) / (b : ℝ)|

theorem statement (a b : ℕ) (p : ℕ → ℤ)
    (ha : 0 < a) (hb : 0 < b) (hab : Nat.Coprime a b)
    (heven : Even b) (hp : Minimizes a b p) :
    Tendsto
      (fun n : ℕ => (1 / (n : ℝ)) *
        ∑ q ∈ Finset.Icc 1 n,
          (q : ℝ) * |(p q : ℝ) / (q : ℝ) - (a : ℝ) / (b : ℝ)|)
      atTop (𝓝 answer) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (a b : ℕ) (p : ℕ → ℤ),
    0 < a ∧ 0 < b ∧ Nat.Coprime a b ∧ Even b ∧ Minimizes a b p := by
  refine ⟨1, 2, (fun q => round ((q : ℝ) / 2)), by decide, by decide,
    by decide, by decide, ?_⟩
  intro q hq k
  have hq' : (0 : ℝ) < (q : ℝ) := by exact_mod_cast hq
  norm_num only [Nat.cast_one, Nat.cast_ofNat]
  change |(round ((q : ℝ) / 2) : ℝ) / (q : ℝ) - 1 / 2| ≤
    |(k : ℝ) / (q : ℝ) - 1 / 2|
  have hcalc (z : ℤ) :
      (z : ℝ) / (q : ℝ) - 1 / 2 =
        ((z : ℝ) - (q : ℝ) / 2) / (q : ℝ) := by
    field_simp [ne_of_gt hq']
    simp [mul_comm]
  simp only [hcalc, abs_div, abs_of_pos hq']
  rw [abs_sub_comm (round ((q : ℝ) / 2) : ℝ), abs_sub_comm (k : ℝ)]
  exact div_le_div_of_nonneg_right (round_le ((q : ℝ) / 2) k) hq'.le

end PA
