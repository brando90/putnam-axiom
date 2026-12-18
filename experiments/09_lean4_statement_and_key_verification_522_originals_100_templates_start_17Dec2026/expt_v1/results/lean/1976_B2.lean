import Mathlib

namespace PA

-- @@core
/-- Answer: (a) the number of squares, 8; (b) the set of squares {1, A², B, …, B⁶}.
The stored key `9 + A^2 + B + ... + B^6` is 8 + (1 + A^2 + B + ... + B^6). -/
noncomputable abbrev answer {G : Type} [Group G] [DecidableEq G] (A B : G) : ℕ × Finset G :=
  (8, {1, A ^ 2, B, B ^ 2, B ^ 3, B ^ 4, B ^ 5, B ^ 6})

theorem statement (G : Type) [Group G] [DecidableEq G] (A B : G)
    (hgen : Subgroup.closure ({A, B} : Set G) = ⊤)
    (hA4 : A ^ 4 = 1) (hB7 : B ^ 7 = 1) (hrel : A * B * A⁻¹ * B = 1)
    (hA2 : A ^ 2 ≠ 1) (hB : B ≠ 1) :
    Set.ncard {x : G | ∃ C : G, x = C ^ 2} = (answer A B).1 ∧
    {x : G | ∃ C : G, x = C ^ 2} = ↑(answer A B).2 := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (G : Type) (_ : Group G) (_ : DecidableEq G) (A B : G),
    Subgroup.closure ({A, B} : Set G) = ⊤ ∧
    A ^ 4 = 1 ∧ B ^ 7 = 1 ∧ A * B * A⁻¹ * B = 1 ∧ A ^ 2 ≠ 1 ∧ B ≠ 1 := by
  refine ⟨QuaternionGroup 7, inferInstance, inferInstance,
    QuaternionGroup.xa 0, QuaternionGroup.a 2, ?_, by decide, by decide, by decide,
    by decide, by decide⟩
  rw [eq_top_iff]
  intro g _
  have hA : QuaternionGroup.xa (0 : ZMod (2 * 7)) ∈
      Subgroup.closure ({QuaternionGroup.xa 0, QuaternionGroup.a 2} : Set (QuaternionGroup 7)) :=
    Subgroup.subset_closure (by simp)
  have hB : QuaternionGroup.a (2 : ZMod (2 * 7)) ∈
      Subgroup.closure ({QuaternionGroup.xa 0, QuaternionGroup.a 2} : Set (QuaternionGroup 7)) :=
    Subgroup.subset_closure (by simp)
  have ha : ∀ i : ZMod (2 * 7), QuaternionGroup.a i ∈
      Subgroup.closure ({QuaternionGroup.xa 0, QuaternionGroup.a 2} : Set (QuaternionGroup 7)) := by
    intro i
    have h1 := Subgroup.pow_mem _ hB (4 * i.val)
    have h2 := Subgroup.pow_mem _ (Subgroup.pow_mem _ hA 2) i.val
    have h3 := Subgroup.mul_mem _ h1 h2
    have e : (QuaternionGroup.a (2 : ZMod (2 * 7))) ^ (4 * i.val) *
        ((QuaternionGroup.xa (0 : ZMod (2 * 7))) ^ 2) ^ i.val = QuaternionGroup.a i := by
      have key : ∀ j : ZMod (2 * 7), (QuaternionGroup.a (2 : ZMod (2 * 7))) ^ (4 * j.val) *
          ((QuaternionGroup.xa (0 : ZMod (2 * 7))) ^ 2) ^ j.val = QuaternionGroup.a j := by
        decide
      exact key i
    rwa [e] at h3
  cases g with
  | a i => exact ha i
  | xa i =>
    have h := Subgroup.mul_mem _ hA (ha i)
    simpa using h
end PA
