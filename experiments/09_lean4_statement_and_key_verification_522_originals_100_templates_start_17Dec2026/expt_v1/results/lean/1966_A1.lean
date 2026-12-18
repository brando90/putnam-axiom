import Mathlib

namespace PA

-- @@core

/-- The n-th term of the sequence 0, 1, 1, 2, 2, 3, 3, ... (1-indexed), as defined in the problem. -/
def a (n : ℕ) : ℕ := if Even n then n / 2 else (n - 1) / 2

/-- f(n) is the sum of the first n terms a_1 + ... + a_n. -/
def f (n : ℕ) : ℕ := ∑ i ∈ Finset.Icc 1 n, a i

/-- Reference key: x*y. -/
noncomputable abbrev answer : ℕ → ℕ → ℤ := fun x y => (x : ℤ) * (y : ℤ)

theorem statement :
    ∀ x y : ℕ, 0 < x → 0 < y → y < x →
      ((f (x + y) : ℤ) - (f (x - y) : ℤ)) = answer x y := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ y < x :=
  ⟨2, 1, by norm_num, by norm_num, by norm_num⟩

end PA
