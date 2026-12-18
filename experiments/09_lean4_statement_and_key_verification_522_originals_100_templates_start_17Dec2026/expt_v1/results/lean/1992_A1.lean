import Mathlib

namespace PA

-- @@core
/-- Stored reference key: f(n) = 1 - n. -/
noncomputable abbrev answer : ℤ → ℤ := fun n => 1 - n

/-- A function f : ℤ → ℤ satisfies (i), (ii) and (iii) exactly when f equals the stored key.
This covers both existence and uniqueness. -/
theorem statement :
    ∀ f : ℤ → ℤ,
      ((∀ n : ℤ, f (f n) = n) ∧ (∀ n : ℤ, f (f (n + 2) + 2) = n) ∧ f 0 = 1) ↔ f = answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ f : ℤ → ℤ,
      (∀ n : ℤ, f (f n) = n) ∧ (∀ n : ℤ, f (f (n + 2) + 2) = n) ∧ f 0 = 1 := by
  refine ⟨fun n => 1 - n, ?_, ?_, ?_⟩
  · intro n
    show (1 : ℤ) - (1 - n) = n
    ring
  · intro n
    show (1 : ℤ) - ((1 - (n + 2)) + 2) = n
    ring
  · show (1 : ℤ) - 0 = 1
    norm_num

end PA
