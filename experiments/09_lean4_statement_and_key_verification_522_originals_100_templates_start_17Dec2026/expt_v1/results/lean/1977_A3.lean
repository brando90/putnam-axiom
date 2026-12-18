import Mathlib

namespace PA

-- @@core

/-- Stored reference key: u(x) = g(x+4) - f(x+7) + f(x+5) - f(x+3) + f(x+1). -/
noncomputable abbrev answer : (ℝ → ℝ) → (ℝ → ℝ) → ℝ → ℝ :=
  fun f g x => g (x + 4) - f (x + 7) + f (x + 5) - f (x + 3) + f (x + 1)

theorem statement :
    ∀ u f g : ℝ → ℝ,
      (∀ x : ℝ, (u (x + 1) + u (x - 1)) / 2 = f x) →
      (∀ x : ℝ, (u (x + 4) + u (x - 4)) / 2 = g x) →
      ∀ x : ℝ, u x = answer f g x := by
  sorry

-- @@nonvac

theorem nonvacuity :
    ∃ u f g : ℝ → ℝ,
      (∀ x : ℝ, (u (x + 1) + u (x - 1)) / 2 = f x) ∧
      (∀ x : ℝ, (u (x + 4) + u (x - 4)) / 2 = g x) :=
  ⟨fun _ => 0, fun _ => 0, fun _ => 0, fun _ => by simp, fun _ => by simp⟩

end PA
