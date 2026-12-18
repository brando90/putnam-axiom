import Mathlib

open Filter

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 2

theorem statement
    (T : ℕ → ℝ)
    (hrec : ∀ n : ℕ, 1 ≤ n → T n * T (n + 1) = (n : ℝ))
    (hlim : Tendsto (fun n : ℕ => T n / T (n + 1)) atTop (nhds 1)) :
    Real.pi * (T 1) ^ 2 = answer := by
  sorry

-- @@nonvac
noncomputable def wT (c : ℝ) : ℕ → ℝ
  | 0 => 0
  | 1 => c
  | (n + 2) => ((n : ℝ) + 1) / wT c (n + 1)

lemma wT_pos {c : ℝ} (hc : 0 < c) : ∀ n, 0 < wT c (n + 1)
  | 0 => by simp [wT, hc]
  | (n + 1) => by
      have := wT_pos hc n
      show 0 < ((n : ℝ) + 1) / wT c (n + 1)
      positivity

lemma wT_rec {c : ℝ} (hc : 0 < c) (n : ℕ) (hn : 1 ≤ n) :
    wT c n * wT c (n + 1) = (n : ℝ) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have h := wT_pos hc m
  show wT c (m + 1) * (((m : ℝ) + 1) / wT c (m + 1)) = ((m + 1 : ℕ) : ℝ)
  push_cast
  field_simp

noncomputable def W (k : ℕ) : ℝ :=
  ∏ i ∈ Finset.range k, (2 * (i : ℝ) + 2) / (2 * i + 1) * ((2 * i + 2) / (2 * i + 3))

lemma wT_odd {c : ℝ} (hc : 0 < c) (k : ℕ) :
    wT c (2 * k + 1) ^ 2 = c ^ 2 * W k * (2 * k + 1) := by
  induction k with
  | zero => simp [wT, W]
  | succ k ih =>
    have h1 := wT_pos hc (2 * k)
    have h2 := wT_pos hc (2 * k + 1)
    have e1 : wT c (2 * (k + 1) + 1) = (2 * (k : ℝ) + 2) / wT c (2 * k + 2) := by
      show wT c (2 * k + 1 + 2) = _
      simp only [wT]; push_cast; ring_nf
    have e2 : wT c (2 * k + 2) = (2 * (k : ℝ) + 1) / wT c (2 * k + 1) := by
      show wT c (2 * k + 2) = _
      simp only [wT]; push_cast; ring_nf
    rw [e1, e2, W, Finset.prod_range_succ, ← W]
    push_cast
    have hk : (0 : ℝ) < 2 * k + 1 := by positivity
    rw [div_div_eq_mul_div, div_pow, mul_pow, ih]
    field_simp
    ring

theorem nonvacuity : ∃ T : ℕ → ℝ,
    (∀ n : ℕ, 1 ≤ n → T n * T (n + 1) = (n : ℝ)) ∧
    Tendsto (fun n : ℕ => T n / T (n + 1)) atTop (nhds 1) := by
  set c : ℝ := Real.sqrt (2 / Real.pi) with hcdef
  have hc : 0 < c := Real.sqrt_pos.mpr (by positivity)
  have hc2 : c ^ 2 = 2 / Real.pi := Real.sq_sqrt (by positivity)
  refine ⟨wT c, fun n hn => wT_rec hc n hn, ?_⟩
  have hWpos : ∀ k, 0 < W k := fun k => by
    unfold W; apply Finset.prod_pos; intro i _; positivity
  -- odd ratios
  have rodd : ∀ k : ℕ, wT c (2 * k + 1) / wT c (2 * k + 1 + 1) = c ^ 2 * W k := by
    intro k
    have h1 := wT_pos hc (2 * k)
    have hr := wT_rec hc (2 * k + 1) (by omega)
    have hk : (0 : ℝ) < 2 * k + 1 := by positivity
    have : wT c (2 * k + 1 + 1) = (2 * (k : ℝ) + 1) / wT c (2 * k + 1) := by
      rw [eq_div_iff h1.ne', mul_comm, hr]; push_cast; ring
    rw [this, div_div_eq_mul_div, ← sq, wT_odd hc]
    field_simp
  have reven : ∀ k : ℕ, wT c (2 * k + 2) / wT c (2 * k + 2 + 1)
      = (2 * (k : ℝ) + 1) / (2 * k + 2) / (c ^ 2 * W k) := by
    intro k
    have h1 := wT_pos hc (2 * k)
    have h2 := wT_pos hc (2 * k + 1)
    have hr1 := wT_rec hc (2 * k + 1) (by omega)
    have hr2 := wT_rec hc (2 * k + 2) (by omega)
    have ho := wT_odd hc k
    have hW := hWpos k
    have hk : (0 : ℝ) < 2 * k + 1 := by positivity
    have hk2 : (0 : ℝ) < 2 * k + 2 := by positivity
    have e2 : wT c (2 * k + 2) = (2 * (k : ℝ) + 1) / wT c (2 * k + 1) := by
      rw [eq_div_iff h1.ne', mul_comm]; rw [hr1]; push_cast; ring
    have e3 : wT c (2 * k + 2 + 1) = (2 * (k : ℝ) + 2) / wT c (2 * k + 2) := by
      rw [eq_div_iff h2.ne', mul_comm]; rw [hr2]; push_cast; ring
    rw [e3, div_div_eq_mul_div, ← sq, e2, div_pow, ho]
    field_simp
    ring
  have hWl := Real.tendsto_prod_pi_div_two
  have hA : Tendsto (fun k : ℕ => c ^ 2 * W k) atTop (nhds 1) := by
    have := hWl.const_mul (c ^ 2)
    have h1 : c ^ 2 * (Real.pi / 2) = 1 := by
      rw [hc2]; field_simp
    rw [h1] at this
    exact this
  have hq : Tendsto (fun k : ℕ => (2 * (k : ℝ) + 1) / (2 * k + 2)) atTop (nhds 1) := by
    have h0 := (tendsto_one_div_add_atTop_nhds_zero_nat).const_mul (1 / 2 : ℝ)
    have h0' := h0.const_sub (1 : ℝ)
    simp only [mul_zero, sub_zero] at h0'
    refine h0'.congr' (Eventually.of_forall fun k => ?_)
    have : (0 : ℝ) < k + 1 := by positivity
    field_simp
    ring
  have hB : Tendsto (fun k : ℕ => (2 * (k : ℝ) + 1) / (2 * k + 2) / (c ^ 2 * W k))
      atTop (nhds 1) := by
    have := hq.div hA one_ne_zero
    simpa using this
  rw [Metric.tendsto_atTop] at hA hB ⊢
  intro ε hε
  obtain ⟨N1, hN1⟩ := hA ε hε
  obtain ⟨N2, hN2⟩ := hB ε hε
  refine ⟨2 * (N1 + N2) + 1, fun n hn => ?_⟩
  obtain ⟨k, rfl | rfl⟩ : ∃ k, n = 2 * k + 1 ∨ n = 2 * k + 2 := by
    rcases Nat.even_or_odd' n with ⟨k, rfl | rfl⟩
    · exact ⟨k - 1, Or.inr (by omega)⟩
    · exact ⟨k, Or.inl rfl⟩
  · rw [rodd]; exact hN1 k (by omega)
  · rw [reven]; exact hN2 k (by omega)

end PA
