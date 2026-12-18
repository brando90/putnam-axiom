import Mathlib
open Set

namespace PA

-- @@core
/-- `y` solves `y y'' - 2 (y')^2 = 0` on `J` with `y(1) = 1`, `y'(1) = C`. -/
def IsSol (C : ℝ) (J : Set ℝ) (y : ℝ → ℝ) : Prop :=
  ∃ y' y'' : ℝ → ℝ,
    (∀ x ∈ J, HasDerivAt y (y' x) x ∧ HasDerivAt y' (y'' x) x ∧
      y x * y'' x - 2 * (y' x) ^ 2 = 0) ∧
    y 1 = 1 ∧ y' 1 = C

/-- Stored key: `[(-∞,∞), (-∞, 1+1/C), (1+1/C, ∞)]` for `C = 0`, `C > 0`, `C < 0`. -/
noncomputable abbrev answer : ℝ → Set ℝ := fun C =>
  if C = 0 then Set.univ
  else if 0 < C then Set.Iio (1 + 1 / C)
  else Set.Ioi (1 + 1 / C)

/-- `answer C` is the maximal interval of existence: an open interval containing 1
carrying a solution, and containing every open interval through 1 that carries one. -/
theorem statement (C : ℝ) :
    IsOpen (answer C) ∧ IsPreconnected (answer C) ∧ (1 : ℝ) ∈ answer C ∧
    (∃ y : ℝ → ℝ, IsSol C (answer C) y) ∧
    ∀ (J : Set ℝ) (y : ℝ → ℝ), IsOpen J → IsPreconnected J → (1 : ℝ) ∈ J →
      IsSol C J y → J ⊆ answer C := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (C : ℝ) (J : Set ℝ) (y : ℝ → ℝ),
    IsOpen J ∧ IsPreconnected J ∧ (1 : ℝ) ∈ J ∧ IsSol C J y := by
  refine ⟨0, Set.univ, fun _ => 1, isOpen_univ, isPreconnected_univ, Set.mem_univ _, ?_⟩
  refine ⟨fun _ => 0, fun _ => 0, ?_, rfl, rfl⟩
  intro x _
  refine ⟨hasDerivAt_const x (1 : ℝ), hasDerivAt_const x (0 : ℝ), by ring⟩

end PA
