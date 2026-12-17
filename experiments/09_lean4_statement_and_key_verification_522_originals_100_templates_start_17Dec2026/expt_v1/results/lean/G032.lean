import Mathlib

namespace PA

-- @@core
def unitSphere : Set (ℝ × ℝ × ℝ) :=
  {p | p.1 ^ 2 + p.2.1 ^ 2 + p.2.2 ^ 2 = 1}

noncomputable def euclidDist (p q : ℝ × ℝ × ℝ) : ℝ :=
  Real.sqrt ((p.1 - q.1) ^ 2 + (p.2.1 - q.2.1) ^ 2 + (p.2.2 - q.2.2) ^ 2)

noncomputable def pairSqDistSum {n : ℕ} (v : Fin n → ℝ × ℝ × ℝ) : ℝ :=
  (Finset.univ : Finset (Fin n)).sum (fun i : Fin n =>
    ((Finset.univ : Finset (Fin n)).filter (fun j : Fin n => i < j)).sum (fun j : Fin n =>
      (euclidDist (v i) (v j)) ^ 2))

abbrev Dom : Prop := True

noncomputable abbrev answer : ℕ → ℝ :=
  fun n => (n : ℝ) ^ 2

theorem statement (h : Dom) (n : ℕ) (hn : 2 ≤ n) :
    IsGreatest
      {s : ℝ | ∃ v : Fin n → ℝ × ℝ × ℝ, (∀ i, v i ∈ unitSphere) ∧ s = pairSqDistSum v}
      (answer n) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, Dom ∧ 2 ≤ n :=
  ⟨2, trivial, le_refl 2⟩

end PA
