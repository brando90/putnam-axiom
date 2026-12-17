-- Adapted from expt_v1/lean/PutnamAxiom/P06_Var_1947_11.lean
import Mathlib.Tactic

namespace P06

def template_ans (u1 u2 u3 u4 : ℤ) : ℤ := u1 + u2 + u3 + u4

def Distinct4 (d1 d2 d3 d4 : ℤ) : Prop :=
  d1 ≠ d2 ∧ d1 ≠ d3 ∧ d1 ≠ d4 ∧ d2 ≠ d3 ∧ d2 ≠ d4 ∧ d3 ≠ d4

def QuarticRootSpec (u1 u2 u3 u4 r : ℤ) : Prop :=
  Distinct4 u1 u2 u3 u4 ∧ (r - u1) * (r - u2) * (r - u3) * (r - u4) = 4

theorem witness : ∃ u1 u2 u3 u4 r : ℤ, QuarticRootSpec u1 u2 u3 u4 r ∧ 4 * r = template_ans u1 u2 u3 u4 := by
  refine ⟨-1, 1, -2, 2, 0, ?_, ?_⟩
  · unfold QuarticRootSpec Distinct4; decide
  · unfold template_ans; omega

def divsOfFour : Finset ℤ := {-4, -2, -1, 1, 2, 4}

lemma mem_divsOfFour (x : ℤ) (h : x ∣ 4) : x ∈ divsOfFour := by
  have hle : x ≤ 4 := Int.le_of_dvd (by omega) h
  have hge : -4 ≤ x := by
    have h2 : (-x) ∣ 4 := neg_dvd.mpr h
    have h3 : -x ≤ 4 := Int.le_of_dvd (by omega) h2
    omega
  have hx0 : x ≠ 0 := by intro hz; rw [hz] at h; exact absurd h (by decide)
  have hx3 : x ≠ 3 := by intro h3; rw [h3] at h; exact absurd h (by decide)
  have hxm3 : x ≠ -3 := by intro h3; rw [h3] at h; exact absurd h (by decide)
  unfold divsOfFour
  simp
  omega

lemma four_subset_prod_four_sum_zero :
    ∀ S ∈ divsOfFour.powersetCard 4, (∏ x ∈ S, x) = 4 → (∑ x ∈ S, x) = 0 := by
  decide

theorem gold_solves (u1 u2 u3 u4 r : ℤ) (h : QuarticRootSpec u1 u2 u3 u4 r) :
    4 * r = template_ans u1 u2 u3 u4 := by
  rcases h with ⟨hdist, hprod⟩
  unfold Distinct4 at hdist
  set d1 := r - u1
  set d2 := r - u2
  set d3 := r - u3
  set d4 := r - u4
  have h12 : d1 ≠ d2 := by omega
  have h13 : d1 ≠ d3 := by omega
  have h14 : d1 ≠ d4 := by omega
  have h23 : d2 ≠ d3 := by omega
  have h24 : d2 ≠ d4 := by omega
  have h34 : d3 ≠ d4 := by omega
  let S : Finset ℤ := {d1, d2, d3, d4}
  have hsub : S ⊆ divsOfFour := by
    intro x hx
    simp [S] at hx
    rcases hx with rfl | rfl | rfl | rfl
    · exact mem_divsOfFour d1 ⟨d2 * d3 * d4, by linarith⟩
    · exact mem_divsOfFour d2 ⟨d1 * d3 * d4, by linarith⟩
    · exact mem_divsOfFour d3 ⟨d1 * d2 * d4, by linarith⟩
    · exact mem_divsOfFour d4 ⟨d1 * d2 * d3, by linarith⟩
  have hcard : S.card = 4 := by
    simp [S, h12, h13, h14, h23, h24, h34]
  have hsprod : (∏ x ∈ S, x) = 4 := by
    simp [S, h12, h13, h14, h23, h24, h34]
    linarith
  have hssum : (∑ x ∈ S, x) = 0 :=
    four_subset_prod_four_sum_zero S (Finset.mem_powersetCard.mpr ⟨hsub, hcard⟩) hsprod
  simp [S, h12, h13, h14, h23, h24, h34] at hssum
  unfold template_ans
  linarith

-- The box uses four free names, not the displayed coefficients.
def Spec (candidate : ℤ → ℤ → ℤ → ℤ → ℤ) :=
  ∀ j n p s l, QuarticRootSpec j n p s l → 4*l = candidate j n p s
def gold (a b c d : ℤ) := fun (_ _ _ _ : ℤ) => a+b+c+d
theorem negative (a b c d : ℤ) : ¬ Spec (gold a b c d) := by
  intro h
  have x := h (-1) 1 (-2) 2 0 (by unfold QuarticRootSpec Distinct4; decide)
  have y := h 9 11 8 12 10 (by unfold QuarticRootSpec Distinct4; decide)
  unfold gold at x y
  omega
theorem repaired : Spec template_ans := gold_solves
end P06
