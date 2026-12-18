import Mathlib

open Filter Topology
open scoped ENNReal

namespace PA

-- @@core
def A : Matrix (Fin 2) (Fin 2) ℤ := !![3, 2; 4, 3]

def d (n : ℕ) : ℕ :=
  let M := A ^ n - 1
  Nat.gcd (Int.gcd (M 0 0) (M 0 1))
    (Int.gcd (M 1 0) (M 1 1))

noncomputable abbrev answer : ℝ≥0∞ := ⊤

theorem statement :
    Tendsto (fun n : ℕ => (d (n + 1) : ℝ≥0∞)) atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
