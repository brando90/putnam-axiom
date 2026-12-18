import Mathlib
open Set Polynomial

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 1

def HasZeros (g : ℝ → ℝ) (a b : ℝ) (m : ℕ) : Prop :=
  ∃ s : Finset ℝ, s.card = m ∧ ∀ x ∈ s, x ∈ Icc a b ∧ g x = 0

def Admissible (n : ℕ) (a b : ℝ) (p : Polynomial ℝ)
    (f : ℝ → ℝ) : Prop :=
  a ≤ b ∧ p.Monic ∧ p.natDegree = n ∧ p.Splits (RingHom.id ℝ) ∧
  (∀ k : ℕ, k < n → ∀ x ∈ Icc a b,
    DifferentiableAt ℝ (iteratedDeriv k f) x) ∧
  HasZeros f a b (n + 1)

noncomputable def differentialOperator (n : ℕ) (p : Polynomial ℝ)
    (f : ℝ → ℝ) (x : ℝ) : ℝ :=
  ∑ k ∈ Finset.range (n + 1), p.coeff k * iteratedDeriv k f x

theorem statement (n : ℕ) :
    IsGreatest {m : ℕ | ∀ (a b : ℝ) (p : Polynomial ℝ) (f : ℝ → ℝ),
      Admissible n a b p f →
      HasZeros (differentialOperator n p f) a b m} answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (n : ℕ) (a b : ℝ) (p : Polynomial ℝ) (f : ℝ → ℝ),
      Admissible n a b p f := by
  refine ⟨1, 0, 1, Polynomial.X, (fun _ => 0), ?_⟩
  refine ⟨by norm_num, Polynomial.monic_X, Polynomial.natDegree_X,
    Polynomial.splits_X (RingHom.id ℝ), ?_, ?_⟩
  · intro k hk x hx
    have hk0 : k = 0 := by omega
    subst k
    exact (differentiableAt_const (c := (0 : ℝ)) (x := x))
  · refine ⟨{0, 1}, by norm_num, ?_⟩
    intro x hx
    simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl <;> norm_num

end PA
