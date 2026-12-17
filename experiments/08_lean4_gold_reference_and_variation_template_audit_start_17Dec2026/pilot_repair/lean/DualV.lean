import Mathlib

namespace D02
-- Ratio variable (y/g/t/a/f) is the candidate. Point A has x = a; the second intersection has x = d.
def Spec (candidate : ℝ) : Prop :=
  ∀ a d : ℝ, d ≠ a →
    d ^ 3 = deriv (fun x : ℝ => x ^ 3) a * (d - a) + a ^ 3 →
    deriv (fun x : ℝ => x ^ 3) d = candidate * deriv (fun x : ℝ => x ^ 3) a
def gold : ℝ := 4
def wrong : ℝ := 3
end D02

namespace D06
-- The key "a+b+c+d" is read as the sum of the four distinct integers. The root is r.
def Spec (candidate : ℤ → ℤ → ℤ → ℤ → ℤ) : Prop :=
  ∀ a b c d r : ℤ, a ≠ b → a ≠ c → a ≠ d → b ≠ c → b ≠ d → c ≠ d →
    (r - a) * (r - b) * (r - c) * (r - d) - 4 = 0 →
    4 * r = candidate a b c d
def gold : ℤ → ℤ → ℤ → ℤ → ℤ := fun a b c d => a + b + c + d
def wrong : ℤ → ℤ → ℤ → ℤ → ℤ := fun a b c d => a + b + c + d + 1
end D06

namespace D10
-- Position i holds σ i. Values 0..n-1 stand for 1..n, which preserves differences.
def Spec (candidate : ℕ → ℕ) : Prop :=
  ∀ n : ℕ, 1 ≤ n →
    candidate n = Nat.card {σ : Equiv.Perm (Fin n) //
      ∀ i : Fin n, 0 < i.val → ∃ j : Fin n, j < i ∧
        ((σ j).val + 1 = (σ i).val ∨ (σ i).val + 1 = (σ j).val)}
def gold : ℕ → ℕ := fun n => 2 ^ (n - 1)
def wrong : ℕ → ℕ := fun n => 2 ^ n
end D10

namespace D11
-- Literal reading: the least upper bound of the sum, as a function of the inradius r.
-- In variant 4, r clashes with a side name; there r is taken to be the inradius.
def IsTri (a b c : ℝ) : Prop :=
  0 < a ∧ 0 < b ∧ 0 < c ∧ a < b + c ∧ b < a + c ∧ c < a + b
noncomputable def inradius (a b c : ℝ) : ℝ :=
  let s := (a + b + c) / 2
  Real.sqrt ((s - a) * (s - b) * (s - c) / s)
noncomputable def expr (a b c : ℝ) : ℝ :=
  let s := (a + b + c) / 2
  1 / (s - a) ^ 2 + 1 / (s - b) ^ 2 + 1 / (s - c) ^ 2
def Spec (candidate : ℝ → ℝ) : Prop :=
  (∀ a b c : ℝ, IsTri a b c → expr a b c ≤ candidate (inradius a b c)) ∧
  (∀ a b c : ℝ, IsTri a b c → ∀ ε > 0, ∃ a' b' c' : ℝ, IsTri a' b' c' ∧
    inradius a' b' c' = inradius a b c ∧
    candidate (inradius a b c) - ε < expr a' b' c')
noncomputable def gold : ℝ → ℝ := fun r => 1 / r ^ 2
noncomputable def wrong : ℝ → ℝ := fun r => 3 / r ^ 2
end D11

namespace D13
-- The semi-axes are renamed a > b > c > 0. The key "b" is read as the middle semi-axis.
def OnEllipsoid (a b c ρ : ℝ) (p u v : Fin 3 → ℝ) : Prop :=
  (∑ i, u i ^ 2 = 1) ∧ (∑ i, v i ^ 2 = 1) ∧ (∑ i, u i * v i = 0) ∧
  ∀ t : ℝ,
    let x : Fin 3 → ℝ := fun i => p i + ρ * (Real.cos t * u i + Real.sin t * v i)
    x 0 ^ 2 / a ^ 2 + x 1 ^ 2 / b ^ 2 + x 2 ^ 2 / c ^ 2 = 1
def Spec (candidate : ℝ → ℝ → ℝ → ℝ) : Prop :=
  ∀ a b c : ℝ, 0 < c → c < b → b < a →
    IsGreatest {ρ : ℝ | 0 < ρ ∧ ∃ p u v : Fin 3 → ℝ, OnEllipsoid a b c ρ p u v}
      (candidate a b c)
def gold : ℝ → ℝ → ℝ → ℝ := fun _ b _ => b
def wrong : ℝ → ℝ → ℝ → ℝ := fun _ _ c => c
end D13

namespace D19
-- Formalizes the first variant (modulus and digit bound 3156250000).
-- Digits are little-endian: j zeros at the low end, then k ones.
def M : ℕ := 3156250000
def Spec (candidate : ℕ) : Prop :=
  candidate = Nat.card {N : ℕ // 0 < N ∧ M ∣ N ∧ (Nat.digits 10 N).length ≤ M ∧
    ∃ k j : ℕ, Nat.digits 10 N = List.replicate j 0 ++ List.replicate k 1}
def gold : ℕ := 1245239249132812515
def wrong : ℕ := 1245239249132812514
end D19

-- Bridge checks added after the independent definitions above.
namespace D02
theorem accepts : Spec gold := by
  intro a d ne eq
  have hit : P02.Meets a d := ⟨ne, by rw [add_comm] at eq; exact eq⟩
  exact (P02.solves a d hit P02.gold).mpr rfl

theorem rejects : ¬ Spec wrong := by
  intro h
  have hyp := P02.witness
  have eq := h 1 (-2) hyp.1 (by rw [add_comm]; exact hyp.2)
  change P02.Ratio 1 (-2) wrong at eq
  have bad := (P02.solves _ _ hyp wrong).mp eq
  norm_num [wrong, P02.gold] at bad
end D02

namespace D06
theorem bridge (candidate : ℤ → ℤ → ℤ → ℤ → ℤ) : Spec candidate ↔ P06.Spec candidate := by
  constructor
  · rintro h a b c d r ⟨⟨ab,ac,ad,bc,bd,cd⟩,e⟩
    exact h a b c d r ab ac ad bc bd cd (sub_eq_zero.mpr e)
  · intro h a b c d r ab ac ad bc bd cd e
    exact h a b c d r ⟨⟨ab,ac,ad,bc,bd,cd⟩,sub_eq_zero.mp e⟩

-- Binding the four names to the displayed coefficients repairs the key.
theorem accepts_rebound : Spec gold := (bridge _).2 P06.repaired
theorem rejects_literal (a b c d : ℤ) : ¬ Spec (P06.gold a b c d) :=
  fun h => P06.negative a b c d ((bridge _).1 h)
theorem rejects : ¬ Spec wrong := by
  intro h
  have bad := (bridge _).1 h (-1) 1 (-2) 2 0 (by unfold P06.QuarticRootSpec P06.Distinct4; decide)
  norm_num [wrong] at bad
end D06

namespace D10
def linked {n : ℕ} (σ : Equiv.Perm (Fin n)) : Prop :=
  ∀ i : Fin n, 0 < i.val → ∃ j : Fin n, j < i ∧
    ((σ j).val + 1 = (σ i).val ∨ (σ i).val + 1 = (σ j).val)

theorem countTwo : Nat.card {σ : Equiv.Perm (Fin 2) // linked σ} = 2 := by
  have all : ∀ σ : Equiv.Perm (Fin 2), linked σ := by
    intro σ i hi
    have hlt : (0 : Fin 2) < i := hi
    have ne : σ 0 ≠ σ i := σ.injective.ne hlt.ne
    exact ⟨0, hlt, by omega⟩
  rw [Nat.card_congr (Equiv.subtypeUnivEquiv all), Nat.card_eq_fintype_card,
    Fintype.card_perm, Fintype.card_fin]
  decide

-- Positively and negatively test the actual adjacency condition for n=3.
theorem identityThree : linked (Equiv.refl (Fin 3)) := by
  intro i hi
  refine ⟨⟨i.val - 1, by omega⟩, ?_, Or.inl ?_⟩
  · change i.val - 1 < i.val
    omega
  · change i.val - 1 + 1 = i.val
    omega

theorem gapThree : ¬ linked (Equiv.swap (1 : Fin 3) 2) := by
  intro h
  obtain ⟨j,lt,adj⟩ := h 1 (by decide)
  have hj : j = 0 := by omega
  rw [hj] at adj
  exact (by decide : ¬ (((Equiv.swap (1 : Fin 3) 2) 0).val + 1 =
    ((Equiv.swap (1 : Fin 3) 2) 1).val ∨ ((Equiv.swap (1 : Fin 3) 2) 1).val + 1 =
    ((Equiv.swap (1 : Fin 3) 2) 0).val)) adj

theorem acceptsTwo : gold 2 = Nat.card {σ : Equiv.Perm (Fin 2) // linked σ} := countTwo.symm
theorem rejects : ¬ Spec wrong := by
  intro h
  exact (by decide : wrong 2 ≠ 2) ((h 2 (by decide)).trans countTwo)
end D10

namespace D11
theorem witness : IsTri 9 9 16 := by norm_num [IsTri]
theorem radius : (inradius 9 9 16)^2 = 64/17 := by
  unfold inradius
  dsimp only
  rw [Real.sq_sqrt (by norm_num)]
  norm_num
theorem rejects_literal : ¬ Spec gold := by
  intro h
  have bad := h.1 _ _ _ witness
  norm_num [gold, radius, expr] at bad
theorem rejects : ¬ Spec wrong := by
  intro h
  have bad := h.1 _ _ _ witness
  norm_num [wrong, radius, expr] at bad
end D11

namespace D13
theorem zeroX (u v : ℝ) : ∃ t : ℝ, Real.cos t * u + Real.sin t * v = 0 := by
  let f := fun t : ℝ => Real.cos t*u + Real.sin t*v
  have hc : ContinuousOn f (Set.Icc 0 Real.pi) := by unfold f; fun_prop
  have h : (0:ℝ) ∈ f '' Set.Icc 0 Real.pi := by
    rcases le_total u 0 with hu|hu
    · apply intermediate_value_Icc Real.pi_pos.le hc
      simp [f, hu]
    · apply intermediate_value_Icc' Real.pi_pos.le hc
      simp [f, hu]
  obtain ⟨t,_,ht⟩ := h
  exact ⟨t,ht⟩

set_option maxHeartbeats 1000000 in
theorem limit (a b c r : ℝ) (hc : 0 < c) (hbc : c < b) (p u v : Fin 3 → ℝ)
    (h : OnEllipsoid a b c r p u v) : r ≤ b := by
  obtain ⟨hu,hv,huv,hs⟩ := h
  simp only [Fin.sum_univ_three] at hu hv huv
  obtain ⟨t,ht⟩ := zeroX (u 0) (v 0)
  let w := fun i => r*(Real.cos t*u i + Real.sin t*v i)
  have hp : P13.surface a b c (p 0+w 0) (p 1+w 1) (p 2+w 2) := hs t
  have hm : P13.surface a b c (p 0-w 0) (p 1-w 1) (p 2-w 2) := by
    have e := hs (t + Real.pi)
    simp only [Real.cos_add_pi, Real.sin_add_pi] at e
    unfold P13.surface w
    convert e using 1 <;> ring
  have h1 := P13.yz _ _ _ _ _ _ hbc hc hp
  have h2 := P13.yz _ _ _ _ _ _ hbc hc hm
  have hw : w 0 ^ 2 + w 1 ^ 2 + w 2 ^ 2 = r^2 := by
    unfold w
    linear_combination r^2 * Real.cos t^2 * hu + r^2 * Real.sin t^2 * hv +
      2*r^2*Real.cos t*Real.sin t * huv + r^2 * Real.sin_sq_add_cos_sq t
  rw [show w 0 = 0 by simp [w,ht]] at hw
  nlinarith [sq_nonneg (p 1),sq_nonneg (p 2)]

-- Construct a central circle for arbitrary distinct ordered semiaxes.
set_option maxHeartbeats 1200000 in
theorem accepts_rebound : Spec gold := by
  intro a b c hc hbc hab
  have hb : 0 < b := by linarith
  have ha : 0 < a := by linarith
  have hab2 : 0 < a^2-b^2 := by nlinarith
  have hbc2 : 0 < b^2-c^2 := by nlinarith
  have hac2 : 0 < a^2-c^2 := by linarith
  let X := Real.sqrt (a^2*(b^2-c^2)/(b^2*(a^2-c^2)))
  let Z := Real.sqrt (c^2*(a^2-b^2)/(b^2*(a^2-c^2)))
  have hx : X^2 = a^2*(b^2-c^2)/(b^2*(a^2-c^2)) := Real.sq_sqrt (by positivity)
  have hz : Z^2 = c^2*(a^2-b^2)/(b^2*(a^2-c^2)) := Real.sq_sqrt (by positivity)
  have he : X^2 + Z^2 = 1 := by rw [hx,hz]; field_simp; ring
  have he' : b^2*X^2/a^2 + b^2*Z^2/c^2 = 1 := by rw [hx,hz]; field_simp; ring
  refine ⟨⟨hb, ![0,0,0], ![X,0,Z], ![0,1,0], ?_⟩, ?_⟩
  · unfold OnEllipsoid
    refine ⟨?_,?_,?_,?_⟩
    · simpa [Fin.sum_univ_succ] using he
    · simp [Fin.sum_univ_succ]
    · simp [Fin.sum_univ_succ]
    · intro t
      simp [gold, mul_pow]
      have eq : b^2*Real.sin t^2 / b^2 = Real.sin t^2 := by field_simp
      linear_combination Real.cos t^2 * he' + Real.sin_sq_add_cos_sq t + eq
  · rintro r ⟨_,p,u,v,h⟩
    exact limit a b c r hc hbc p u v h

-- In set 1 the last letter b is the shortest axis, exactly Opus's negative control.
theorem rejects_literal : ¬ Spec wrong := by
  intro h
  have bad := (h 3 2 1 (by norm_num) (by norm_num) (by norm_num)).unique
    (accepts_rebound 3 2 1 (by norm_num) (by norm_num) (by norm_num))
  norm_num [wrong, gold] at bad
end D13

namespace D19
-- Bound and witness only. The size of this finite set is still open in Lean.
theorem finiteDomain : Set.Finite {N : ℕ | 0 < N ∧ M ∣ N ∧ (Nat.digits 10 N).length ≤ M ∧
    ∃ k j : ℕ, Nat.digits 10 N = List.replicate j 0 ++ List.replicate k 1} := by
  apply (Set.finite_Iio (10^M : ℕ)).subset
  intro N h
  exact (Nat.lt_base_pow_length_digits (by decide : 1 < 10)).trans_le
    (Nat.pow_le_pow_right (by decide : 0 < 10) h.2.2.1)

theorem witness : 0 < (1111000000000:ℕ) ∧ M ∣ 1111000000000 ∧
    (Nat.digits 10 1111000000000).length ≤ M ∧
    Nat.digits 10 1111000000000 = List.replicate 9 0 ++ List.replicate 4 1 := by
  let L : List ℕ := [0,0,0,0,0,0,0,0,0,1,1,1,1]
  have hv : Nat.ofDigits (10:ℕ) L = 1111000000000 := by norm_num [L, Nat.ofDigits]
  have hd : Nat.digits 10 (Nat.ofDigits 10 L) = L := by
    apply Nat.digits_ofDigits 10 (by decide)
    · intro x h
      simp [L] at h
      omega
    · intro h
      exact (by decide : (1:ℕ) ≠ 0)
  rw [hv] at hd
  rw [hd]
  unfold L
  decide

theorem exclusive : ¬ (Spec gold ∧ Spec wrong) := by
  rintro ⟨h,g⟩
  exact (by decide : gold ≠ wrong) (h.trans g.symm)
end D19

namespace D10
-- Read the permutation from left to right. The primary predicate stores the
-- same order in reverse. Use its interval starting at zero for Fin labels.
def prior {n : ℕ} (f : Fin n → ℕ) : Prop :=
  ∀ i : Fin n, 0 < i.val → ∃ j : Fin n, j < i ∧ (f j + 1 = f i ∨ f i + 1 = f j)

theorem reverse_prior {n : ℕ} (f : Fin n → ℕ) :
    P10.links (List.ofFn f).reverse ↔ prior f := by
  induction n with
  | zero => simp [P10.links, prior]
  | succ n ih =>
    let g : Fin n → ℕ := fun i => f i.castSucc
    rw [List.ofFn_succ_last, List.reverse_append]
    change P10.links (f (Fin.last n) :: (List.ofFn g).reverse) ↔ prior f
    rw [P10.links, ih g]
    constructor
    · rintro ⟨hp,hl⟩ i hi
      by_cases he : i.val < n
      · let u : Fin n := ⟨i.val,he⟩
        obtain ⟨j,hj,ha⟩ := hp u hi
        exact ⟨j.castSucc,hj,ha⟩
      · have ei : i = Fin.last n := Fin.ext (by simp; omega)
        rw [ei]
        rcases hl with hn | ⟨z,hz,ha⟩
        · have len := congrArg List.length hn
          simp at len
          omega
        · obtain ⟨j,rfl⟩ := List.mem_ofFn.mp (List.mem_reverse.mp hz)
          exact ⟨j.castSucc,j.isLt,ha⟩
    · intro h
      constructor
      · intro i hi
        obtain ⟨j,hj,ha⟩ := h i.castSucc hi
        change j.val < i.val at hj
        exact ⟨⟨j.val,by omega⟩,hj,ha⟩
      · by_cases hn : n = 0
        · left
          apply List.eq_nil_of_length_eq_zero
          simp [hn]
        · obtain ⟨j,hj,ha⟩ := h (Fin.last n) (show 0 < n by omega)
          change j.val < n at hj
          exact .inr ⟨f j, List.mem_reverse.mpr (List.mem_ofFn.mpr ⟨⟨j.val,hj⟩,rfl⟩),ha⟩

def encode {n : ℕ} (σ : Equiv.Perm (Fin n)) : List ℕ :=
  (List.ofFn fun i => (σ i).val).reverse

theorem encoded {n : ℕ} (hn : 1 ≤ n) (σ : Equiv.Perm (Fin n)) :
    encode σ ∈ P10.orders 0 (n-1) ↔ linked σ := by
  rw [P10.exact_orders]
  unfold P10.valid encode
  rw [List.nodup_reverse, List.nodup_ofFn, reverse_prior]
  constructor
  · exact fun h => h.2.2
  · intro h
    refine ⟨fun i j e => σ.injective (Fin.ext e),?_,h⟩
    intro z
    rw [List.mem_reverse,List.mem_ofFn]
    constructor
    · rintro ⟨i,rfl⟩
      have := (σ i).isLt
      omega
    · intro hz
      let j : Fin n := ⟨z,by omega⟩
      exact ⟨σ.symm j,by rw [σ.apply_symm_apply]⟩

theorem of_length {n : ℕ} (xs : List ℕ) (hl : xs.length = n) :
    ∃ f : Fin n → ℕ, List.ofFn f = xs := by
  subst n
  exact ⟨xs.get,List.ofFn_get xs⟩

theorem recover {n : ℕ} (hn : 1 ≤ n) (xs : List ℕ) (hm : xs ∈ P10.orders 0 (n-1)) :
    ∃ σ : Equiv.Perm (Fin n), encode σ = xs := by
  obtain ⟨hd,cover,_⟩ := (P10.exact_orders _ _ _).mp hm
  have hr : xs.toFinset = Finset.range n := by
    ext z
    rw [List.mem_toFinset,Finset.mem_range,cover]
    omega
  have hl : xs.reverse.length = n := by
    rw [List.length_reverse,← List.toFinset_card_of_nodup hd,hr,Finset.card_range]
  obtain ⟨f,hf⟩ := of_length xs.reverse hl
  have hinj : Function.Injective f := List.nodup_ofFn.mp (by rw [hf,List.nodup_reverse]; exact hd)
  have bound (i : Fin n) : f i < n := by
    have h : f i ∈ List.ofFn f := List.mem_ofFn.mpr ⟨i,rfl⟩
    rw [hf,List.mem_reverse,cover] at h
    omega
  let g : Fin n → Fin n := fun i => ⟨f i,bound i⟩
  have hg : Function.Injective g := fun i j e => hinj (congrArg Fin.val e)
  refine ⟨Equiv.ofBijective g ⟨hg,Finite.surjective_of_injective hg⟩,?_⟩
  change (List.ofFn f).reverse = xs
  rw [hf,List.reverse_reverse]

theorem accepts : Spec gold := by
  intro n hn
  let map : {σ : Equiv.Perm (Fin n) // linked σ} → ↥(P10.orders 0 (n-1)) :=
    fun σ => ⟨encode σ.val,(encoded hn _).mpr σ.property⟩
  have inj : Function.Injective map := by
    intro x y h
    have e : encode x.val = encode y.val := congrArg Subtype.val h
    unfold encode at e
    rw [List.reverse_inj,List.ofFn_inj] at e
    exact Subtype.ext (Equiv.ext fun i => Fin.ext (congrFun e i))
  have surj : Function.Surjective map := by
    intro t
    obtain ⟨σ,e⟩ := recover hn t.val t.property
    exact ⟨⟨σ,(encoded hn σ).mp (e.symm ▸ t.property)⟩,Subtype.ext e⟩
  change gold n = Nat.card {σ : Equiv.Perm (Fin n) // linked σ}
  rw [Nat.card_congr (Equiv.ofBijective map ⟨inj,surj⟩), Nat.card_eq_fintype_card,
    Fintype.card_coe, P10.count]
  rfl
end D10
