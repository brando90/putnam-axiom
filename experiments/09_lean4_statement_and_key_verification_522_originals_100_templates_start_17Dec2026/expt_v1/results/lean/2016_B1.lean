import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := Real.exp 1 - 1

theorem statement (x : ℕ → ℝ) (h0 : x 0 = 1)
    (hrec : ∀ n : ℕ, x (n + 1) = Real.log (Real.exp (x n) - x n)) :
    HasSum x answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ x : ℕ → ℝ, x 0 = 1 ∧
    ∀ n : ℕ, x (n + 1) = Real.log (Real.exp (x n) - x n) :=
  ⟨fun n => Nat.rec (motive := fun _ => ℝ) 1 (fun _ y => Real.log (Real.exp y - y)) n,
    rfl, fun _ => rfl⟩

end PA
