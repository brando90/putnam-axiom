import Mathlib.Tactic

namespace PutnamAxiom.P30_Orig_2018_A1

def ValidPair (a b : ℕ) : Prop :=
  a > 0 ∧ b > 0 ∧ 2018 * (a + b) = 3 * a * b

def allSixPairs : Finset (ℕ × ℕ) :=
  {(673, 1358114), (674, 340033), (1009, 2018), (2018, 1009), (340033, 674), (1358114, 673)}

def gold_ratio : ℚ := 1

theorem six_pairs_valid : ∀ p ∈ allSixPairs, ValidPair p.1 p.2 := by
  unfold allSixPairs ValidPair
  decide

theorem symmetry_implies_equal_sums (S : Finset (ℕ × ℕ))
    (hsym : ∀ p, p ∈ S ↔ Prod.swap p ∈ S) :
    (∑ p ∈ S, p.1) = (∑ p ∈ S, p.2) := by
  have hbij : S.image Prod.swap = S := by
    ext ⟨a, b⟩
    simp only [Finset.mem_image, Prod.exists]
    constructor
    · rintro ⟨x, y, hxy, heq⟩
      cases heq
      exact (hsym (x, y)).mp hxy
    · intro hab
      exact ⟨b, a, (hsym (a, b)).mp hab, rfl⟩
  calc
    (∑ p ∈ S, p.1) = ∑ p ∈ S.image Prod.swap, p.1 := by rw [hbij]
    _ = ∑ p ∈ S, (Prod.swap p).1 := by
      rw [Finset.sum_image]
      intro x _ y _ hxy
      exact Prod.swap_injective hxy
    _ = ∑ p ∈ S, p.2 := by rfl

theorem gold_solves :
    allSixPairs.card = 6 ∧
    (∑ p ∈ allSixPairs, p.1) = 1702521 ∧
    (∑ p ∈ allSixPairs, p.2) = 1702521 ∧
    (∑ p ∈ allSixPairs, p.1) ≠ 1705848 ∧
    ((∑ p ∈ allSixPairs, (p.1 : ℚ)) / (∑ p ∈ allSixPairs, (p.2 : ℚ))) = gold_ratio := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  have h1 : (∑ p ∈ allSixPairs, (p.1 : ℚ)) = ((∑ p ∈ allSixPairs, p.1 : ℕ) : ℚ) := by push_cast; rfl
  have h2 : (∑ p ∈ allSixPairs, (p.2 : ℚ)) = ((∑ p ∈ allSixPairs, p.2 : ℕ) : ℚ) := by push_cast; rfl
  have hs1 : (∑ p ∈ allSixPairs, p.1) = 1702521 := by decide
  have hs2 : (∑ p ∈ allSixPairs, p.2) = 1702521 := by decide
  rw [h1, h2, hs1, hs2]
  unfold gold_ratio
  norm_num

theorem witness : ValidPair 1358114 673 := by
  unfold ValidPair; decide

theorem neg_control_main_fraction : gold_ratio ≠ 344407 / 1705848 := by
  unfold gold_ratio; norm_num

end PutnamAxiom.P30_Orig_2018_A1
