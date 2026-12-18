import Mathlib

open Filter

namespace PA

-- @@core
abbrev Dom : Prop := True

noncomputable def binom (m : ℤ) (k : ℕ) : ℚ :=
  ((Finset.range k).prod (fun i : ℕ => ((m - (i : ℤ)) : ℚ))) / (Nat.factorial k : ℚ)

noncomputable def M (n : ℕ) : ℤ :=
  sSup {m : ℤ | binom m (n - 1) > binom (m - 1) n}

noncomputable abbrev answer : ℝ :=
  (3 + Real.sqrt 5) / 2

theorem statement (h : Dom) :
    (∀ n : ℕ, 0 < n → IsGreatest {m : ℤ | binom m (n - 1) > binom (m - 1) n} (M n)) ∧
    Tendsto (fun n : ℕ => (M n : ℝ) / (n : ℝ)) atTop (nhds answer) := by
  sorry

-- @@nonvac
theorem nonvacuity : Dom := trivial

end PA
