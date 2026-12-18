import Mathlib

namespace PA

-- @@core
def applyWord (f : Fin 10 → Equiv.Perm ℤ) : List (Fin 10) → ℤ → ℤ
  | [], x => x
  | i :: w, x => f i (applyWord f w x)

def ReachesAll (f : Fin 10 → Equiv.Perm ℤ) : Prop :=
  ∀ n : ℤ, ∃ w : List (Fin 10), w ≠ [] ∧ applyWord f w 0 = n

def subcomposition (f : Fin 10 → Equiv.Perm ℤ)
    (e : Fin 10 → Bool) : Equiv.Perm ℤ :=
  ((List.finRange 10).map (fun i => if e i then f i else 1)).prod

noncomputable def preservingCount (f : Fin 10 → Equiv.Perm ℤ)
    (A : Finset ℤ) : ℕ := by
  classical
  exact (((Finset.univ : Finset (Fin 10 → Bool)).image (subcomposition f)).filter
    (fun g => A.image (fun x => g x) = A)).card

noncomputable abbrev answer : ℕ := 512

theorem statement (A : Finset ℤ) (hA : A.Nonempty) :
    IsGreatest {c : ℕ | ∃ f : Fin 10 → Equiv.Perm ℤ,
      ReachesAll f ∧ preservingCount f A = c} answer := by
  sorry

-- @@nonvac
def witnessGenerators (i : Fin 10) : Equiv.Perm ℤ :=
  Equiv.addRight (if i = 0 then (1 : ℤ) else -1)

lemma witness_reaches : ReachesAll witnessGenerators := by
  intro n
  induction n using Int.induction_on with
  | zero =>
      refine ⟨[0, 1], by simp, ?_⟩
      norm_num [applyWord, witnessGenerators, Equiv.addRight]
  | succ n ih =>
      obtain ⟨w, hw, he⟩ := ih
      refine ⟨0 :: w, by simp, ?_⟩
      simp [applyWord, witnessGenerators, Equiv.addRight, he]
  | pred n ih =>
      obtain ⟨w, hw, he⟩ := ih
      refine ⟨1 :: w, by simp, ?_⟩
      simp [applyWord, witnessGenerators, Equiv.addRight, he, sub_eq_add_neg]

theorem nonvacuity : ∃ (A : Finset ℤ) (f : Fin 10 → Equiv.Perm ℤ),
    A.Nonempty ∧ ReachesAll f := by
  exact ⟨{0}, witnessGenerators, by simp, witness_reaches⟩

end PA
