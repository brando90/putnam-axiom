import Mathlib

open MeasureTheory
open scoped Function

namespace PA

-- @@core
noncomputable def median (a b c : ℝ) : ℝ :=
  max (min a b) (min (max a b) c)

noncomputable def trim : List ℝ → List ℝ
  | a :: b :: c :: xs => median a b c :: trim xs
  | _ => []

noncomputable def X (n : ℕ) (samples : Fin (3 ^ n) → ℝ) : ℝ :=
  ((trim^[n]) (List.ofFn samples)).headD 0

noncomputable def sampleMeasure (n : ℕ) : Measure (Fin (3 ^ n) → ℝ) :=
  Measure.pi (fun _ => volume.restrict (Set.Icc (0 : ℝ) 1))

noncomputable def mu (n : ℕ) : ℝ :=
  ∫ samples, |X n samples - (1 / 2 : ℝ)| ∂(sampleMeasure n)

noncomputable abbrev answer : ℝ := 1 / 4

theorem statement :
    IsGreatest {C : ℝ | ∀ n : ℕ, n ≤ 2021 →
      C * (2 / 3 : ℝ) ^ n ≤ mu n} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
