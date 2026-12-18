import Mathlib
open Filter MeasureTheory

namespace PA

-- @@core
abbrev Point := ℝ × ℝ

def sideCount (n : ℕ) : ℕ := 3 * 2 ^ n

noncomputable def interpolate (a b : Point) (t : ℝ) : Point :=
  ((1 - t) * a.1 + t * b.1, (1 - t) * a.2 + t * b.2)

-- Vertices are listed counterclockwise, with cyclic indexing.
noncomputable def vertex : ℕ → ℕ → Point
  | 0, i =>
      if i % 3 = 0 then (0, 0)
      else if i % 3 = 1 then (1, 0)
      else (1 / 2, Real.sqrt 3 / 2)
  | n + 1, i =>
      let j := (i / 2) % sideCount n
      interpolate (vertex n j) (vertex n ((j + 1) % sideCount n))
        (if i % 2 = 0 then 1 / 3 else 2 / 3)

noncomputable def polygon (n : ℕ) : Set Point :=
  convexHull ℝ (Set.range (fun i : Fin (sideCount n) => vertex n i.val))

noncomputable def area (n : ℕ) : ℝ :=
  (volume (polygon n)).toReal

noncomputable abbrev answer : ℝ := Real.sqrt 3 / 7

theorem statement : Tendsto area atTop (nhds answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
