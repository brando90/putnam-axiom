import Mathlib.Tactic

namespace PutnamAxiom.P01_Var_1938_11

noncomputable def template_min_sq (k : ℝ) : ℝ := 27 * k ^ 2
noncomputable def chord_len_sq (k u : ℝ) : ℝ := 4 * k ^ 2 * (u + 1) ^ 3 / u

def IsMinNormalChordSq (k ans_sq : ℝ) : Prop :=
  (∀ u : ℝ, u > 0 → chord_len_sq k u ≥ ans_sq) ∧
  (∃ u0 : ℝ, u0 > 0 ∧ chord_len_sq k u0 = ans_sq)

theorem gold_solves (k : ℝ) : IsMinNormalChordSq k (template_min_sq k) := by
  constructor
  · intro u hu
    unfold chord_len_sq template_min_sq
    rw [ge_iff_le, le_div_iff₀ hu]
    have h_alg : 4 * k ^ 2 * (u + 1) ^ 3 - 27 * k ^ 2 * u = k ^ 2 * (2 * u - 1) ^ 2 * (u + 4) := by ring
    have h_nonneg : 0 ≤ k ^ 2 * (2 * u - 1) ^ 2 * (u + 4) := by positivity
    linarith
  · refine ⟨(1 : ℝ) / 2, by norm_num, ?_⟩
    unfold chord_len_sq template_min_sq
    ring

theorem witness : ∃ k : ℝ, k ≠ 0 ∧ IsMinNormalChordSq k (template_min_sq k) :=
  ⟨1, by norm_num, gold_solves 1⟩

theorem neg_control : ¬ IsMinNormalChordSq 5 (template_min_sq 1) := by
  intro h
  rcases h.2 with ⟨u0, hu0, heq⟩
  have htrue := (gold_solves 5).1 u0 hu0
  unfold template_min_sq at heq htrue
  linarith

end PutnamAxiom.P01_Var_1938_11
