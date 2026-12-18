import Mathlib

namespace PA

-- @@core
/-- Area of triangle XYZ in the Euclidean plane (coordinates). -/
noncomputable def triArea (X Y Z : ℝ × ℝ) : ℝ :=
  |(Y.1 - X.1) * (Z.2 - X.2) - (Z.1 - X.1) * (Y.2 - X.2)| / 2

noncomputable abbrev answer : ℝ → ℝ := fun k => (k - 1) ^ 2 / (k ^ 2 + k + 1)

theorem statement (k : ℝ) (hk : 0 < k) (A B C A' B' C' P Q R : ℝ × ℝ)
    (hABC : triArea A B C ≠ 0)
    (hA' : A' = (k / (k + 1)) • B + (1 / (k + 1)) • C)
    (hB' : B' = (k / (k + 1)) • C + (1 / (k + 1)) • A)
    (hC' : C' = (k / (k + 1)) • A + (1 / (k + 1)) • B)
    (hP : P ∈ segment ℝ A A' ∧ P ∈ segment ℝ B B')
    (hQ : Q ∈ segment ℝ B B' ∧ Q ∈ segment ℝ C C')
    (hR : R ∈ segment ℝ C C' ∧ R ∈ segment ℝ A A') :
    triArea P Q R / triArea A B C = answer k := by sorry

-- @@nonvac
theorem nonvacuity : ∃ (k : ℝ) (A B C A' B' C' P Q R : ℝ × ℝ),
    0 < k ∧ triArea A B C ≠ 0 ∧
    A' = (k / (k + 1)) • B + (1 / (k + 1)) • C ∧
    B' = (k / (k + 1)) • C + (1 / (k + 1)) • A ∧
    C' = (k / (k + 1)) • A + (1 / (k + 1)) • B ∧
    (P ∈ segment ℝ A A' ∧ P ∈ segment ℝ B B') ∧
    (Q ∈ segment ℝ B B' ∧ Q ∈ segment ℝ C C') ∧
    (R ∈ segment ℝ C C' ∧ R ∈ segment ℝ A A') := by
  have hs : ∀ X Y : ℝ × ℝ, ((1:ℝ)/3) • X + ((2:ℝ)/3) • Y ∈ segment ℝ X Y := fun X Y =>
    ⟨1/3, 2/3, by norm_num, by norm_num, by norm_num, rfl⟩
  have key : ∀ X Y Z : ℝ × ℝ, ((1:ℝ)/3) • X + ((2:ℝ)/3) • ((1 / (1 + 1) : ℝ) • Y + (1 / (1 + 1) : ℝ) • Z)
      = ((1:ℝ)/3, (1:ℝ)/3) * (X + Y + Z) := by
    intro X Y Z
    ext <;> simp <;> ring
  refine ⟨1, (0, 0), (1, 0), (0, 1), _, _, _, ((1:ℝ)/3, (1:ℝ)/3) * ((0,0) + (1,0) + (0,1)),
    ((1:ℝ)/3, (1:ℝ)/3) * ((0,0) + (1,0) + (0,1)), ((1:ℝ)/3, (1:ℝ)/3) * ((0,0) + (1,0) + (0,1)),
    by norm_num, ?_, rfl, rfl, rfl, ?_, ?_, ?_⟩
  · simp [triArea]
  · constructor
    · have := hs (0,0) ((1 / (1 + 1) : ℝ) • ((1:ℝ),(0:ℝ)) + (1 / (1 + 1) : ℝ) • ((0:ℝ),(1:ℝ)))
      rw [key] at this; simpa using this
    · have := hs (1,0) ((1 / (1 + 1) : ℝ) • ((0:ℝ),(1:ℝ)) + (1 / (1 + 1) : ℝ) • ((0:ℝ),(0:ℝ)))
      rw [key] at this; convert this using 1; ext <;> simp
  · constructor
    · have := hs (1,0) ((1 / (1 + 1) : ℝ) • ((0:ℝ),(1:ℝ)) + (1 / (1 + 1) : ℝ) • ((0:ℝ),(0:ℝ)))
      rw [key] at this; convert this using 1; ext <;> simp
    · have := hs (0,1) ((1 / (1 + 1) : ℝ) • ((0:ℝ),(0:ℝ)) + (1 / (1 + 1) : ℝ) • ((1:ℝ),(0:ℝ)))
      rw [key] at this; convert this using 1; ext <;> simp
  · constructor
    · have := hs (0,1) ((1 / (1 + 1) : ℝ) • ((0:ℝ),(0:ℝ)) + (1 / (1 + 1) : ℝ) • ((1:ℝ),(0:ℝ)))
      rw [key] at this; convert this using 1; ext <;> simp
    · have := hs (0,0) ((1 / (1 + 1) : ℝ) • ((1:ℝ),(0:ℝ)) + (1 / (1 + 1) : ℝ) • ((0:ℝ),(1:ℝ)))
      rw [key] at this; simpa using this

end PA
