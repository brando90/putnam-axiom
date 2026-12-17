import Mathlib
namespace P04
def Hyp (f : ℝ → ℝ) := Continuous f ∧
  ∀ x y : ℝ, f (Real.sqrt (x^2+y^2)) = f x * f y
noncomputable def gold (c v x : ℝ) := v ^ ((x/c)^2)
def Spec (c : ℝ) (ans : ℝ → ℝ → ℝ) :=
  ∀ f, Hyp f → ∀ x, f x = ans (f c) x
theorem witness : Hyp (fun _ => 0) := ⟨continuous_const,by simp⟩
theorem refutes (c : ℝ) : ¬ Spec c (gold c) := by
  intro h
  have := h _ witness 0
  norm_num [gold] at this
theorem negative (c : ℝ) : ¬ Spec c (fun _ _ => 2) := by
  intro h
  have := h _ witness 1
  norm_num at this

-- Classify by anchor without assuming strict positivity.
theorem even_nonneg {f : ℝ → ℝ} (h : Hyp f) (x : ℝ) :
    f |x| = f x ∧ 0 ≤ f x := by
  have e : ∀ t, f |t| = f t := by
    intro t
    have b := h.2 t 0
    rw [show t^2+(0:ℝ)^2=t^2 by ring,Real.sqrt_sq_eq_abs] at b
    by_cases h0 : f 0 = 0
    · have z (u : ℝ) : f (Real.sqrt (u^2+u^2))=0 := by
        have q := h.2 (Real.sqrt (u^2+u^2)) 0
        rw [h0,mul_zero,zero_pow (by decide : 2 ≠ 0),add_zero,
          Real.sqrt_sq (Real.sqrt_nonneg _)] at q
        exact q
      have eq := (h.2 t t).symm.trans (z t)
      rw [b,h0,mul_zero]
      exact (mul_self_eq_zero.mp eq).symm
    · have v := h.2 0 0
      norm_num at v
      have ho : f 0 = 1 := by
        apply mul_left_cancel₀ h0
        rw [mul_one]; exact v.symm
      rw [b,ho,mul_one]
  refine ⟨e x, ?_⟩
  let u := x / Real.sqrt 2
  have hu : u^2+u^2=x^2 := by
    unfold u
    rw [div_pow, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
    ring
  have he := h.2 u u
  rw [hu,Real.sqrt_sq_eq_abs,e] at he
  rw [he]; exact mul_self_nonneg _

theorem scale {f : ℝ → ℝ} (h : Hyp f) (x : ℝ) (n : ℕ) (hn : n ≠ 0) :
    f (Real.sqrt (n*x^2)) = f x ^ n := by
  induction n with
  | zero => contradiction
  | succ n ih =>
    by_cases z : n = 0
    · subst n; simpa [Real.sqrt_sq_eq_abs] using (even_nonneg h x).1
    have he := h.2 (Real.sqrt (n*x^2)) x
    rw [Real.sq_sqrt (by positivity),ih z] at he
    rw [Nat.cast_succ,add_mul,one_mul,he,pow_succ (f x)]

theorem unique (c : ℝ) (hc : c ≠ 0) (f g : ℝ → ℝ) (hf : Hyp f) (hg : Hyp g)
    (he : f c = g c) : f = g := by
  have rat (q : ℚ) (hq : q ≠ 0) : f (c*q) = g (c*q) := by
    have hd : q.den^2 ≠ 0 := pow_ne_zero _ q.den_ne_zero
    have hn : q.num.natAbs^2 ≠ 0 := pow_ne_zero _ (Int.natAbs_ne_zero.mpr (Rat.num_ne_zero.mpr hq))
    have eq : (↑(q.den^2 : ℕ) : ℝ)*(c*q)^2 = (↑(q.num.natAbs^2 : ℕ) : ℝ)*c^2 := by
      push_cast
      have den : (q.den : ℝ) ≠ 0 := by exact_mod_cast q.den_ne_zero
      rw [Int.cast_natAbs, Int.cast_abs, sq_abs, Rat.cast_def]
      field_simp
      <;> ring
    apply (pow_left_inj₀ (even_nonneg hf _).2 (even_nonneg hg _).2 hd).mp
    rw [← scale hf _ _ hd,← scale hg _ _ hd,eq,scale hf _ _ hn,scale hg _ _ hn,he]
  have d : DenseRange (fun q : {q : ℚ // q ≠ 0} => (q.val : ℝ)) := by
    apply dense_of_exists_between
    intro a b hab
    obtain ⟨q,ha,hb⟩ := exists_rat_btwn hab
    by_cases e : q=0
    · subst q
      obtain ⟨r,h1,h2⟩ := exists_rat_btwn hb
      exact ⟨r,⟨⟨r,by intro h; subst r; exact lt_irrefl _ h1⟩,rfl⟩,ha.trans h1,h2⟩
    · exact ⟨q,⟨⟨q,e⟩,rfl⟩,ha,hb⟩
  have eq : (fun t : ℝ => f (c*t)) = (fun t : ℝ => g (c*t)) :=
    d.equalizer (hf.1.comp (continuous_const.mul continuous_id))
      (hg.1.comp (continuous_const.mul continuous_id)) (funext fun q => rat q.val q.property)
  funext x
  simpa [mul_div_cancel₀ _ hc] using congrFun eq (x/c)
noncomputable def corrected (c v x : ℝ) := if v=0 then 0 else gold c v x
theorem complete (c : ℝ) (hc : c ≠ 0) : Spec c (corrected c) := by
  intro f h x
  unfold corrected
  split_ifs with hz
  · exact congrFun (unique c hc f _ h witness hz) x
  have hp := lt_of_le_of_ne (even_nonneg h c).2 (Ne.symm hz)
  have sol : Hyp (gold c (f c)) := by
    constructor
    · unfold gold; fun_prop (disch := positivity)
    · intro u v
      unfold gold
      rw [div_pow, Real.sq_sqrt (by positivity),add_div,← div_pow,← div_pow,Real.rpow_add hp]
  exact congrFun (unique c hc f _ h sol (by simp [gold,div_self hc])) x
end P04
