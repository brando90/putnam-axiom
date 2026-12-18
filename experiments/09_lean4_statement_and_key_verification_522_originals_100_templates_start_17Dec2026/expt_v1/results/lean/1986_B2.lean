import Mathlib

namespace PA

-- @@core
def Satisfies (x y z : ℂ) : Prop :=
  x * (x - 1) + 2 * y * z = y * (y - 1) + 2 * z * x ∧
  y * (y - 1) + 2 * z * x = z * (z - 1) + 2 * x * y

def triples : Set (ℂ × ℂ × ℂ) :=
  {t | ∃ x y z : ℂ, Satisfies x y z ∧ t = (x - y, y - z, z - x)}

def coordinateValues (f : ℂ × ℂ × ℂ → ℂ) : Set ℝ :=
  {r | ∃ t ∈ triples, f t = (r : ℂ)}

noncomputable abbrev answer : ℝ := 3

theorem statement :
    triples = {(0, 0, 0), (0, -1, 1), (1, 0, -1), (-1, 1, 0)} ∧
    ∃ a b c : ℝ,
      IsGreatest (coordinateValues (fun t => t.1)) a ∧
      IsGreatest (coordinateValues (fun t => t.2.1)) b ∧
      IsGreatest (coordinateValues (fun t => t.2.2)) c ∧
      a + b + c = answer := by
  sorry

-- @@nonvac
example : True := trivial

theorem nonvacuity : ∃ x y z : ℂ, Satisfies x y z := by
  refine ⟨0, 0, 1, ?_⟩
  norm_num [Satisfies]

end PA
