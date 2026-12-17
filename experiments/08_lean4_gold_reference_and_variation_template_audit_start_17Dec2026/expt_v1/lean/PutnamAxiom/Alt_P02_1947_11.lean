import Mathlib.Tactic

namespace PutnamAxiom.Alt_P02_1947_11

/-- Second formalization via strictly ordered 4-tuple s0 < s1 < s2 < s3 of integer shifts d_i = r - u_i multiplying to 4. -/
def OrderedQuarticSpec (s0 s1 s2 s3 : ℤ) : Prop :=
  s0 < s1 ∧ s1 < s2 ∧ s2 < s3 ∧ s0 * s1 * s2 * s3 = 4

theorem alt_accepts_gold (s0 s1 s2 s3 : ℤ) (h : OrderedQuarticSpec s0 s1 s2 s3) :
    s0 = -2 ∧ s1 = -1 ∧ s2 = 1 ∧ s3 = 2 ∧ s0 + s1 + s2 + s3 = 0 := by
  rcases h with ⟨h01, h12, h23, hprod⟩
  have hs0_le : s0 ≤ 4 := Int.le_of_dvd (by omega) ⟨s1 * s2 * s3, by linarith⟩
  have hs0_ge : -4 ≤ s0 := by
    have hd : (-s0) ∣ 4 := neg_dvd.mpr ⟨s1 * s2 * s3, by linarith⟩
    have hl := Int.le_of_dvd (by omega) hd
    omega
  have hs3_le : s3 ≤ 4 := Int.le_of_dvd (by omega) ⟨s0 * s1 * s2, by linarith⟩
  have hs3_ge : -4 ≤ s3 := by
    have hd : (-s3) ∣ 4 := neg_dvd.mpr ⟨s0 * s1 * s2, by linarith⟩
    have hl := Int.le_of_dvd (by omega) hd
    omega
  have hs1_ge : -4 ≤ s1 := by omega
  have hs1_le : s1 ≤ 4 := by omega
  have hs2_ge : -4 ≤ s2 := by omega
  have hs2_le : s2 ≤ 4 := by omega
  interval_cases s0 <;> interval_cases s1 <;> interval_cases s2 <;> interval_cases s3 <;> omega

theorem alt_witness : OrderedQuarticSpec (-2) (-1) 1 2 := by
  unfold OrderedQuarticSpec; decide

theorem alt_rejects_wrong : ¬ (∃ s0 s1 s2 s3 : ℤ, OrderedQuarticSpec s0 s1 s2 s3 ∧ s0 + s1 + s2 + s3 = 4) := by
  rintro ⟨s0, s1, s2, s3, h, hsum⟩
  have hz := (alt_accepts_gold s0 s1 s2 s3 h).2.2.2.2
  omega

end PutnamAxiom.Alt_P02_1947_11
