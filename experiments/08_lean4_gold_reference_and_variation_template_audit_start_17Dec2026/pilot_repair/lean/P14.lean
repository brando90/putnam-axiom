import Mathlib
namespace P14
noncomputable section
def gold (a b c : ℝ) := a^2*b*c/2 - a^3*(b+c)/6 + a^4/12
-- Expectation under the joint uniform density, with no ordering assumed.
def mean (a b c : ℝ) := (∫ x in (0:ℝ)..a, ∫ y in (0:ℝ)..b, ∫ z in (0:ℝ)..c,
  min x (min y z)) / (a*b*c)
def Spec (ans : ℝ → ℝ → ℝ → ℝ) := ∀ a b c, 0 < a → 0 < b → 0 < c → mean a b c = ans a b c
-- The shortest possible upper bound from the first coordinate is enough.
theorem witness : mean 1 2 3 ≤ 1 := by
  have h : (∫ x in (0:ℝ)..1, ∫ y in (0:ℝ)..2, ∫ z in (0:ℝ)..3, min x (min y z)) ≤
      ∫ _x in (0:ℝ)..1, ∫ _y in (0:ℝ)..2, ∫ _z in (0:ℝ)..3, (1:ℝ) := by
    apply intervalIntegral.integral_mono_on (by norm_num) _ intervalIntegrable_const
    · intro x hx
      apply intervalIntegral.integral_mono_on (by norm_num) _ intervalIntegrable_const
      · intro y _
        apply intervalIntegral.integral_mono_on (by norm_num) (by apply Continuous.intervalIntegrable; fun_prop) intervalIntegrable_const
        intro z _
        exact (min_le_left _ _).trans hx.2
      · apply Continuous.intervalIntegrable
        fun_prop
    · apply Continuous.intervalIntegrable
      fun_prop
  norm_num at h
  unfold mean
  norm_num
  linarith
theorem refutes : ¬ Spec gold := by
  intro h
  have e := h 1 2 3 (by norm_num) (by norm_num) (by norm_num)
  norm_num [gold] at e
  linarith [witness]
theorem negative : ¬ Spec (fun a b c => gold b a c) := by
  intro h
  have e := h 1 2 3 (by norm_num) (by norm_num) (by norm_num)
  norm_num [gold] at e
  linarith [witness]
-- For any order, split at the smaller endpoint. The tail is constant.
theorem cutoff (f F : ℝ → ℝ) (cont : Continuous f)
    (der : ∀ x, HasDerivAt F (f x) x) (base : F 0 = 0)
    (a m : ℝ) (ha : 0 ≤ a) (hm : 0 ≤ m) :
    (∫ t in (0:ℝ)..a, f (min t m)) =
      F (min a m) + (a - min a m)*f (min a m) := by
  let d := min a m
  have hd : 0 ≤ d := le_min ha hm
  have comp : Continuous (fun t => f (min t m)) := cont.comp (continuous_id.min continuous_const)
  have start : (∫ t in (0:ℝ)..d, f (min t m)) = F d := by
    calc
      _ = ∫ t in (0:ℝ)..d, f t := by
        apply intervalIntegral.integral_congr
        intro t ht
        rw [Set.uIcc_of_le hd] at ht
        exact congrArg f (min_eq_left (ht.2.trans (min_le_right _ _)))
      _ = F d - F 0 := intervalIntegral.integral_eq_sub_of_hasDerivAt
          (fun x _ => der x) (cont.intervalIntegrable _ _)
      _ = F d := by rw [base, sub_zero]
  have tail : (∫ t in d..a, f (min t m)) = (a-d)*f d := by
    rcases le_total a m with ham | hma
    · simp [d, min_eq_left ham]
    · have de : d = m := min_eq_right hma
      rw [de]
      calc
        _ = ∫ _t in m..a, f m := by
          apply intervalIntegral.integral_congr
          intro t ht
          rw [Set.uIcc_of_le hma] at ht
          exact congrArg f (min_eq_right ht.1)
        _ = _ := by rw [intervalIntegral.integral_const, smul_eq_mul]
  rw [← intervalIntegral.integral_add_adjacent_intervals (comp.intervalIntegrable 0 d)
       (comp.intervalIntegrable d a), start, tail]

def one (c t : ℝ) := c*t - t^2/2
def two (b c t : ℝ) := b*c*t - (b+c)*t^2/2 + t^3/3
def three (a b c t : ℝ) :=
  a*b*c*t - (a*b+a*c+b*c)*t^2/2 + (a+b+c)*t^3/3 - t^4/4

theorem integrate_one (c m : ℝ) (hc : 0 ≤ c) (hm : 0 ≤ m) :
    (∫ z in (0:ℝ)..c, min z m) = one c (min c m) := by
  have der (x : ℝ) : HasDerivAt (fun t => t^2/2) x x := by
    convert ((hasDerivAt_id' x).pow 2).div_const 2 using 1
    ring
  have he := cutoff (fun x => x) (fun t => t^2/2) continuous_id der (by norm_num) c m hc hm
  rw [he]
  unfold one
  ring

theorem integrate_two (b c m : ℝ) (hb : 0 ≤ b) (hm : 0 ≤ m) :
    (∫ y in (0:ℝ)..b, one c (min y m)) = two b c (min b m) := by
  let F := fun t : ℝ => c*t^2/2 - t^3/6
  have der (x : ℝ) : HasDerivAt F (one c x) x := by
    have dx := hasDerivAt_id' x
    unfold F one
    convert (((dx.pow 2).const_mul c).div_const 2).sub ((dx.pow 3).div_const 6) using 1
    ring
  rw [cutoff (one c) F (by unfold one; fun_prop) der (by simp [F]) b m hb hm]
  unfold F one two
  ring

theorem integrate_three (a b c m : ℝ) (ha : 0 ≤ a) (hm : 0 ≤ m) :
    (∫ x in (0:ℝ)..a, two b c (min x m)) = three a b c (min a m) := by
  let F := fun t : ℝ => b*c*t^2/2 - (b+c)*t^3/6 + t^4/12
  have der (x : ℝ) : HasDerivAt F (two b c x) x := by
    have dx := hasDerivAt_id' x
    unfold F two
    convert ((((dx.pow 2).const_mul (b*c)).div_const 2).sub
      (((dx.pow 3).const_mul (b+c)).div_const 6)).add ((dx.pow 4).div_const 12) using 1
    ring
  rw [cutoff (two b c) F (by unfold two; fun_prop) der (by simp [F]) a m ha hm]
  unfold F two three
  ring

-- The shortest endpoint is symmetric. A tie requires no special convention.
def answer (a b c : ℝ) := three a b c (min a (min b c))/(a*b*c)

theorem solves : Spec answer := by
  intro a b c ha hb hc
  unfold mean answer
  have inside (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
      (∫ z in (0:ℝ)..c, min x (min y z)) = one c (min y (min x c)) := by
    calc
      _ = ∫ z in (0:ℝ)..c, min z (min x y) := by
        apply intervalIntegral.integral_congr
        intro z _
        exact (min_assoc x y z).symm.trans (min_comm _ _)
      _ = one c (min c (min x y)) := integrate_one _ _ hc.le (le_min hx hy)
      _ = _ := by rw [← min_assoc, min_comm c x, min_comm (min x c) y]
  have middle (x : ℝ) (hx : 0 ≤ x) :
      (∫ y in (0:ℝ)..b, ∫ z in (0:ℝ)..c, min x (min y z)) = two b c (min x (min b c)) := by
    calc
      _ = ∫ y in (0:ℝ)..b, one c (min y (min x c)) := by
        apply intervalIntegral.integral_congr
        intro y hy
        rw [Set.uIcc_of_le hb.le] at hy
        exact inside _ _ hx hy.1
      _ = two b c (min b (min x c)) := integrate_two _ _ _ hb.le (le_min hx hc.le)
      _ = _ := by rw [min_left_comm b x c]
  congr 1
  rw [← integrate_three a b c (min b c) ha.le (le_min hb.le hc.le)]
  apply intervalIntegral.integral_congr
  intro x hx
  rw [Set.uIcc_of_le ha.le] at hx
  exact middle x hx.1

-- Equivalent normalized survival integral, now derived from the triple mean.
theorem survival (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    mean a b c = (∫ t in (0:ℝ)..min a (min b c), (a-t)*(b-t)*(c-t))/(a*b*c) := by
  have der (x : ℝ) : HasDerivAt (three a b c) ((a-x)*(b-x)*(c-x)) x := by
    have dx := hasDerivAt_id' x
    unfold three
    convert ((((dx.const_mul (a*b*c)).sub (((dx.pow 2).const_mul (a*b+a*c+b*c)).div_const 2)).add
      (((dx.pow 3).const_mul (a+b+c)).div_const 3)).sub ((dx.pow 4).div_const 4)) using 1
    ring
  rw [solves a b c ha hb hc, intervalIntegral.integral_eq_sub_of_hasDerivAt
       (f := three a b c) (fun x _ => der x) (by apply Continuous.intervalIntegrable; fun_prop)]
  simp [answer, three]

theorem unique (f : ℝ → ℝ → ℝ → ℝ) (hf : Spec f)
    (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    f a b c = answer a b c :=
  (hf a b c ha hb hc).symm.trans (solves a b c ha hb hc)

theorem corrected_value : mean 1 2 3 = 3/8 := by
  rw [solves 1 2 3 (by norm_num) (by norm_num) (by norm_num)]
  norm_num [answer, three, min_def]

end
end P14
