import Mathlib

open Matrix

namespace PA

-- @@core
/-- Reference key: (-1)^{n-1} (n-1) 2^{n-2}, as an integer-valued function of n. -/
noncomputable abbrev answer : ℕ → ℤ := fun n => (-1) ^ (n - 1) * ((n : ℤ) - 1) * 2 ^ (n - 2)

/-- D_n = det of the n×n matrix whose (i,j) entry is |i - j|. The indices are 0-based
(`Fin n`), which leaves every difference i - j unchanged. -/
theorem statement :
    ∀ n : ℕ, 1 ≤ n →
      (Matrix.of fun i j : Fin n => |((i : ℕ) : ℤ) - ((j : ℕ) : ℤ)|).det = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 1 ≤ n := ⟨1, le_refl 1⟩

end PA
