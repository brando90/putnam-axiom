import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (n : ℕ) : ℕ := n ^ 2

def Admissible (n : ℕ) (M : Set (Matrix (Fin n) (Fin n) ℝ)) : Prop :=
  (1 : Matrix (Fin n) (Fin n) ℝ) ∈ M ∧
  (∀ A ∈ M, ∀ B ∈ M,
    (A * B ∈ M ∧ -(A * B) ∉ M) ∨
    (-(A * B) ∈ M ∧ A * B ∉ M)) ∧
  (∀ A ∈ M, ∀ B ∈ M, A * B = B * A ∨ A * B = -(B * A)) ∧
  (∀ A ∈ M, A ≠ 1 → ∃ B ∈ M, A * B = -(B * A))

theorem statement (n : ℕ) (hn : ∃ k : ℕ, n = 2 ^ k) :
    (∀ M : Set (Matrix (Fin n) (Fin n) ℝ), Admissible n M → M.Finite) ∧
    IsGreatest
      {m : ℕ | ∃ M : Set (Matrix (Fin n) (Fin n) ℝ),
        Admissible n M ∧ M.Finite ∧ M.ncard = m}
      (answer n) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (n : ℕ) (M : Set (Matrix (Fin n) (Fin n) ℝ)),
      (∃ k : ℕ, n = 2 ^ k) ∧ Admissible n M := by
  have hneg : -(1 : Matrix (Fin 1) (Fin 1) ℝ) ≠ 1 := by
    intro h
    have h00 := congrArg (fun A : Matrix (Fin 1) (Fin 1) ℝ => A 0 0) h
    norm_num at h00
  refine ⟨1, {1}, ⟨0, by norm_num⟩, ?_⟩
  refine ⟨by simp, ?_, ?_, ?_⟩
  · intro A hA B hB
    have hA' : A = 1 := Set.mem_singleton_iff.mp hA
    have hB' : B = 1 := Set.mem_singleton_iff.mp hB
    subst A
    subst B
    exact Or.inl ⟨by simp, by simpa using hneg⟩
  · intro A hA B hB
    have hA' : A = 1 := Set.mem_singleton_iff.mp hA
    have hB' : B = 1 := Set.mem_singleton_iff.mp hB
    subst A
    subst B
    exact Or.inl rfl
  · intro A hA hne
    exact (hne (Set.mem_singleton_iff.mp hA)).elim

end PA
