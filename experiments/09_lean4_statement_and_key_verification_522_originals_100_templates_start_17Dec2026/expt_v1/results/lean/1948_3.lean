import Mathlib

open Filter Topology

namespace PA

-- @@core
/-- The answer `a_1` as a function of the sequence (indexed from 1; `a 0` is unused). -/
noncomputable abbrev answer (a : ℕ → ℝ) : ℝ := a 1

theorem statement (a : ℕ → ℝ)
    (hpos : ∀ n, 1 ≤ n → 0 < a n)
    (hdec : ∀ n, 1 ≤ n → a (n + 1) ≤ a n)
    (hlim : Tendsto a atTop (𝓝 0))
    (hb : ∀ n, 1 ≤ n → 0 ≤ a n - 2 * a (n + 1) + a (n + 2)) :
    HasSum (fun k : ℕ => ((k : ℝ) + 1) * (a (k + 1) - 2 * a (k + 2) + a (k + 3))) (answer a) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a : ℕ → ℝ,
    (∀ n, 1 ≤ n → 0 < a n) ∧
    (∀ n, 1 ≤ n → a (n + 1) ≤ a n) ∧
    Tendsto a atTop (𝓝 0) ∧
    (∀ n, 1 ≤ n → 0 ≤ a n - 2 * a (n + 1) + a (n + 2)) := by
  refine ⟨fun n => (1/2 : ℝ) ^ n, ?_, ?_, ?_, ?_⟩
  · intro n _; positivity
  · intro n _
    simp only [pow_succ]
    have : (0:ℝ) < (1/2)^n := by positivity
    nlinarith
  · exact tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)
  · intro n _
    simp only [pow_succ]
    have : (0:ℝ) < (1/2)^n := by positivity
    nlinarith

end PA
