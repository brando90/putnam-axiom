import Mathlib

open Filter Topology

namespace PA

-- @@core

/-- The n×n matrix whose entries, read left to right and then top to bottom,
are cos 1, cos 2, …, cos n². Entry (i, j) (0-indexed) is cos (i*n + j + 1). -/
noncomputable def cosMatrix (n : ℕ) : Matrix (Fin n) (Fin n) ℝ :=
  fun i j => Real.cos (((i : ℕ) * n + (j : ℕ) + 1 : ℕ) : ℝ)

/-- d_n = det of `cosMatrix n`. -/
noncomputable def d (n : ℕ) : ℝ := (cosMatrix n).det

noncomputable abbrev answer : ℝ := 0

theorem statement : Tendsto (fun n : ℕ => d n) atTop (𝓝 answer) := by sorry

-- @@nonvac

-- The statement has no hypotheses, so a trivial non-vacuity witness is enough.
example : True := trivial

end PA
