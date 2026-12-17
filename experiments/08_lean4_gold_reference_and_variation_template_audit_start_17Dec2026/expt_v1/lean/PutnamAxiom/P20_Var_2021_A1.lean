import Mathlib.Tactic

namespace PutnamAxiom.P20_Var_2021_A1

def ValidHop (dx dy : ℤ) : Prop := dx ^ 2 + dy ^ 2 = 25

lemma valid_hop_sum_le_seven_and_odd (dx dy : ℤ) (h : ValidHop dx dy) :
    dx + dy ≤ 7 ∧ (dx + dy) % 2 ≠ 0 := by
  unfold ValidHop at h
  constructor
  · have hsq50 : (dx + dy) ^ 2 ≤ 50 := by nlinarith [sq_nonneg (dx - dy)]
    by_contra hgt
    have hge8 : dx + dy ≥ 8 := by omega
    nlinarith
  · intro heven
    have hsq_mod : (dx ^ 2 + dy ^ 2) % 2 = ((dx + dy) ^ 2 - 2 * dx * dy) % 2 := by ring_nf
    have h25 : (dx ^ 2 + dy ^ 2) % 2 = 1 := by rw [h]; norm_num
    have hrhs : ((dx + dy) ^ 2 - 2 * dx * dy) % 2 = 0 := by
      rcases Int.dvd_of_emod_eq_zero heven with ⟨k, hk⟩
      rw [hk]
      have hmul : (2 * k) ^ 2 - 2 * dx * dy = 2 * (2 * k ^ 2 - dx * dy) := by ring
      rw [hmul, Int.mul_emod_right]
    omega

/-- Every k-hop path to (N, N) requires k even AND 7 * k >= 2 * N. -/
theorem hop_lower_bound_and_even_parity (k : ℕ) (dx dy : ℕ → ℤ)
    (hvalid : ∀ i ∈ Finset.range k, ValidHop (dx i) (dy i))
    (N : ℤ) (hx : (∑ i ∈ Finset.range k, dx i) = N) (hy : (∑ i ∈ Finset.range k, dy i) = N) :
    2 * N ≤ 7 * (k : ℤ) ∧ k % 2 = 0 := by
  have hsum : (∑ i ∈ Finset.range k, (dx i + dy i)) = 2 * N := by
    rw [Finset.sum_add_distrib, hx, hy]; ring
  constructor
  · have hle : (∑ i ∈ Finset.range k, (dx i + dy i)) ≤ ∑ _i ∈ Finset.range k, (7 : ℤ) := by
      apply Finset.sum_le_sum
      intro i hi
      exact (valid_hop_sum_le_seven_and_odd (dx i) (dy i) (hvalid i hi)).1
    simp at hle
    linarith
  · have hmod : (∑ i ∈ Finset.range k, (dx i + dy i)) % 2 = (k : ℤ) % 2 := by
      have hterm : ∀ i ∈ Finset.range k, (dx i + dy i) % 2 = (1 : ℤ) % 2 := by
        intro i hi
        have ho := (valid_hop_sum_le_seven_and_odd (dx i) (dy i) (hvalid i hi)).2
        omega
      rw [Finset.sum_int_mod, Finset.sum_congr rfl hterm, ← Finset.sum_int_mod]
      simp
    rw [hsum] at hmod
    omega

/-- Row 436 (N = 34663 === 6 mod 7): 4954*(3,4) + 4949*(4,3) + 1*(5,0) = (34663, 34663) in 9904 valid hops! -/
theorem var2_34663_achieved_in_9904 :
    ValidHop 3 4 ∧ ValidHop 4 3 ∧ ValidHop 5 0 ∧
    (4954 : ℤ) + 4949 + 1 = 9904 ∧
    (4954 : ℤ) * 3 + 4949 * 4 + 1 * 5 = 34663 ∧
    (4954 : ℤ) * 4 + 4949 * 3 + 1 * 0 = 34663 ∧
    2 * (34663 : ℤ) > 7 * 9902 := by
  unfold ValidHop
  decide

/-- Row 437 (N = 70329 === 0 mod 7): 10047*(3,4) + 10047*(4,3) = (70329, 70329) in 20094 valid hops! -/
theorem var3_70329_achieved_in_20094 :
    ValidHop 3 4 ∧ ValidHop 4 3 ∧
    (10047 : ℤ) + 10047 = 20094 ∧
    (10047 : ℤ) * 3 + 10047 * 4 = 70329 ∧
    (10047 : ℤ) * 4 + 10047 * 3 = 70329 ∧
    2 * (70329 : ℤ) > 7 * 20092 := by
  unfold ValidHop
  decide

theorem witness : ∃ a b c d : ℤ, a ≥ 0 ∧ b ≥ 0 ∧ c ≥ 0 ∧ d ≥ 0 ∧
    a + b + c + d = 578 ∧
    a * 3 + b * 4 + c * 5 + d * 0 = 2021 ∧
    a * 4 + b * 3 + c * 0 + d * 5 = 2021 ∧
    2 * (2021 : ℤ) > 7 * 576 := by
  refine ⟨288, 288, 1, 1, ?_⟩
  omega

theorem neg_control_main_9906 : ¬ (∀ k : ℕ, (∃ a b c : ℕ, a + b + c = k ∧
    a * 3 + b * 4 + c * 5 = 34663 ∧ a * 4 + b * 3 = 34663) → k ≥ 9906) := by
  intro h
  have hle := h 9904 ⟨4954, 4949, 1, by omega, by omega, by omega⟩
  omega

end PutnamAxiom.P20_Var_2021_A1
