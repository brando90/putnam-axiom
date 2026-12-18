import Mathlib

open MeasureTheory

namespace PA

-- @@core
def Zigzag (y : List ℝ) : Prop :=
  0 < y.length ∧
  (∀ j : ℕ, j + 1 < y.length →
    y.getD (j + 1) 0 - y.getD j 0 ≠ 0) ∧
  (∀ j : ℕ, j + 2 < y.length →
    (y.getD (j + 1) 0 - y.getD j 0) *
      (y.getD (j + 2) 0 - y.getD (j + 1) 0) < 0)

noncomputable def longestZigzag {n : ℕ} (x : Fin n → ℝ) : ℕ := by
  classical
  exact ((Finset.range (n + 1)).filter (fun k =>
    ∃ y : List ℝ, y.Sublist (List.ofFn x) ∧
      y.length = k ∧ Zigzag y)).sup id

noncomputable def sampleLaw (n : ℕ) : Measure (Fin n → ℝ) :=
  Measure.pi (fun _ : Fin n => volume.restrict (Set.Icc (0 : ℝ) 1))

noncomputable abbrev answer (n : ℕ) : ℝ :=
  (2 * (n : ℝ) + 2) / 3

theorem statement (n : ℕ) (hn : 2 ≤ n) :
    (∫ x : Fin n → ℝ, (longestZigzag x : ℝ) ∂(sampleLaw n)) =
      answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 2 ≤ n := by
  exact ⟨2, le_rfl⟩

end PA
