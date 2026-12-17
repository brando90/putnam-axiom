import Mathlib.Tactic

namespace PutnamAxiom.P19_Var_2020_A1

/-- Exact sum ∑_{u=1}^M ⌊u / 4⌋ for M = k - max(x, y): equals d * (2 * d - 1 + r) where d = M / 4, r = M % 4. -/
def sumFloorQuarter (M : ℕ) : ℕ :=
  ∑ u ∈ Finset.Icc 1 M, (u / 4)

def template_closed (M : ℕ) : ℕ :=
  let d := M / 4
  let r := M % 4
  2 * d * (d - 1) + (r + 1) * d

lemma template_step (M : ℕ) : template_closed (M + 1) = template_closed M + (M + 1) / 4 := by
  unfold template_closed
  dsimp only
  set d := M / 4
  set r := M % 4
  have hdiv : M = 4 * d + r := (Nat.div_add_mod M 4).symm
  have hr : r < 4 := Nat.mod_lt M (by omega)
  rcases (by omega : r = 0 ∨ r = 1 ∨ r = 2 ∨ r = 3) with hr0 | hr1 | hr2 | hr3
  · have hd1 : (M + 1) / 4 = d := by omega
    have hr1' : (M + 1) % 4 = 1 := by omega
    rw [hd1, hr1', hr0]; omega
  · have hd1 : (M + 1) / 4 = d := by omega
    have hr1' : (M + 1) % 4 = 2 := by omega
    rw [hd1, hr1', hr1]; omega
  · have hd1 : (M + 1) / 4 = d := by omega
    have hr1' : (M + 1) % 4 = 3 := by omega
    rw [hd1, hr1', hr2]; omega
  · have hd1 : (M + 1) / 4 = d + 1 := by omega
    have hr1' : (M + 1) % 4 = 0 := by omega
    rw [hd1, hr1', hr3]
    cases d with
    | zero => simp
    | succ d' => simp; ring

theorem sum_div_four_closed_form (M : ℕ) : sumFloorQuarter M = template_closed M := by
  induction M with
  | zero =>
    unfold sumFloorQuarter template_closed
    simp
  | succ M ih =>
    unfold sumFloorQuarter at ih ⊢
    have hsplit : Finset.Icc 1 (M + 1) = insert (M + 1) (Finset.Icc 1 M) := by
      ext u; simp; omega
    have hnot : (M + 1) ∉ Finset.Icc 1 M := by simp
    rw [hsplit, Finset.sum_insert hnot, ih, template_step, add_comm]

theorem orig_2020_check : template_closed (2020 - 2) = 508536 := by
  unfold template_closed; decide

theorem var1_3156250000_check : template_closed (3156250000 - 9) = 1245239249921875012 := by
  unfold template_closed; decide

theorem witness : ∃ M : ℕ, sumFloorQuarter M = 508536 :=
  ⟨2018, by rw [sum_div_four_closed_form]; exact orig_2020_check⟩

theorem neg_control_main_bug : template_closed (3156250000 - 9) ≠ 1245239249132812515 := by
  rw [var1_3156250000_check]; decide

end PutnamAxiom.P19_Var_2020_A1
