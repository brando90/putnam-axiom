import Mathlib
open Filter

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := (3 + Real.sqrt 5) / 2

def candidates (n : ℕ) : Set ℤ :=
  {m | Ring.choose (m - 1) n < Ring.choose m (n - 1)}

noncomputable def M (n : ℕ) : ℤ := sSup (candidates n)

theorem statement :
    (∀ n : ℕ, 0 < n → IsGreatest (candidates n) (M n)) ∧
    Tendsto (fun n : ℕ => (M n : ℝ) / (n : ℝ)) atTop (nhds answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
