import Mathlib

namespace PA

-- @@core
abbrev Mat := Matrix (Fin 2) (Fin 2) ℤ

def Admissible (A : Mat) : Prop :=
  ∀ i j, (∃ z : ℤ, A i j = z ^ 2) ∧ A i j ≤ 200

noncomputable abbrev answer : ℕ := 2

-- Interpret the question as guaranteeing a commuting family of this size.
theorem statement (S : Finset Mat)
    (hentries : ∀ A ∈ S, Admissible A) (hcard : 50387 < S.card) :
    ∃ T : Finset Mat, T ⊆ S ∧ T.card = answer ∧
      ∀ A ∈ T, ∀ B ∈ T, A * B = B * A := by
  sorry

-- @@nonvac
set_option maxRecDepth 4096 in
theorem nonvacuity : ∃ S : Finset Mat,
    (∀ A ∈ S, Admissible A) ∧ 50387 < S.card := by
  classical
  let f : (Fin 2 → Fin 2 → Fin 15) → Mat :=
    fun x i j => (x i j : ℤ) ^ 2
  have hf : Function.Injective f := by
    intro x y h
    funext i j
    have hij : (x i j : ℤ) ^ 2 = (y i j : ℤ) ^ 2 :=
      congrArg (fun A : Mat => A i j) h
    have hx : 0 ≤ (x i j : ℤ) := by positivity
    have hy : 0 ≤ (y i j : ℤ) := by positivity
    have he : (x i j : ℤ) = (y i j : ℤ) := by nlinarith
    apply Fin.ext
    exact_mod_cast he
  refine ⟨Finset.univ.image f, ?_, ?_⟩
  · intro A hA
    obtain ⟨x, _, rfl⟩ := Finset.mem_image.mp hA
    intro i j
    constructor
    · exact ⟨(x i j : ℤ), rfl⟩
    · change (x i j : ℤ) ^ 2 ≤ 200
      have hx : (x i j : ℤ) < 15 := by
        exact_mod_cast (x i j).isLt
      have hn : 0 ≤ (x i j : ℤ) := by positivity
      have hl : (x i j : ℤ) ≤ 14 := by omega
      nlinarith
  · rw [Finset.card_image_of_injective _ hf]
    norm_num [Fintype.card_fun]

end PA
