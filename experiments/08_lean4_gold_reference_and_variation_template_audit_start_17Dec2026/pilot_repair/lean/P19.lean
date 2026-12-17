import Mathlib

namespace P19

-- Nat.digits lists the units digit first. Positivity excludes an empty block of ones.
def valid (D L E : ℕ) : Prop :=
  0 < E ∧ D ∣ E ∧ (Nat.digits 10 E).length ≤ L ∧
  ∃ a b : ℕ, Nat.digits 10 E = List.replicate b 0 ++ List.replicate a 1

def Spec (D L answer : ℕ) : Prop :=
  ∃ S : Finset ℕ, (∀ E, E ∈ S ↔ valid D L E) ∧ S.card = answer

def rep : ℕ → ℕ
  | 0 => 0
  | a+1 => 1 + 10 * rep a

theorem rep_pos {a : ℕ} (ha : 0 < a) : 0 < rep a := by
  cases a with
  | zero => omega
  | succ a => rw [rep]; omega

theorem rep_digits (a : ℕ) : Nat.digits 10 (rep a) = List.replicate a 1 := by
  induction a with
  | zero => simp [rep]
  | succ a ih =>
    rw [rep, Nat.digits_add 10 (by decide) 1 _ (by decide) (Or.inl (by decide)),
        ih, List.replicate_succ]

def number (a b : ℕ) := 10^b * rep a

theorem decimal (a b : ℕ) (ha : 0 < a) :
    Nat.digits 10 (number a b) = List.replicate b 0 ++ List.replicate a 1 := by
  rw [number, Nat.digits_base_pow_mul (by decide) (rep_pos ha), rep_digits]

theorem cycle (a : ℕ) : 101 ∣ rep a ↔ 4 ∣ a := by
  induction a using Nat.strong_induction_on with
  | h a ih =>
    by_cases h : a < 4
    · interval_cases a <;> decide
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' (by omega : 4 ≤ a)
    have ht : 101 ∣ rep (k+4) ↔ 101 ∣ rep k := by
      rw [rep, rep, rep, rep]
      omega
    rw [ht, ih k (by omega)]
    omega

theorem separate {m n t : ℕ} (h : m.Coprime n) : m*n ∣ t ↔ m ∣ t ∧ n ∣ t :=
  ⟨fun ht => ⟨(dvd_mul_right _ _).trans ht, (dvd_mul_left _ _).trans ht⟩,
   fun ht => h.mul_dvd_of_dvd_of_dvd ht.1 ht.2⟩

def divisor (x y : ℕ) := 2^x * 5^y * 101

theorem divisible (a b x y : ℕ) (ha : 0 < a) :
    divisor x y ∣ number a b ↔ max x y ≤ b ∧ 4 ∣ a := by
  have hr : Nat.Coprime 10 (rep a) := by
    cases a with
    | zero => omega
    | succ k => rw [rep, Nat.coprime_add_mul_left_right]; decide
  have h2 : Nat.Coprime 2 (rep a) := hr.coprime_dvd_left (by decide)
  have h5 : Nat.Coprime 5 (rep a) := hr.coprime_dvd_left (by decide)
  have h25 : Nat.Coprime (2^x) (5^y) :=
    ((by decide : Nat.Coprime 2 5).pow_left x).pow_right y
  have h101 : Nat.Coprime (2^x * 5^y) 101 :=
    ((by decide : Nat.Coprime 2 101).pow_left x).mul_left
      ((by decide : Nat.Coprime 5 101).pow_left y)
  have ht : Nat.Coprime 101 (10^b) := (by decide : Nat.Coprime 101 10).pow_right b
  have hf : Nat.Coprime (2^x) (5^b) := ((by decide : Nat.Coprime 2 5).pow_left x).pow_right b
  have hg : Nat.Coprime (5^y) (2^b) := ((by decide : Nat.Coprime 5 2).pow_left y).pow_right b
  rw [divisor, number, separate h101, separate h25, ht.dvd_mul_left,
      (h2.pow_left x).dvd_mul_right, (h5.pow_left y).dvd_mul_right,
      show 10^b = 2^b * 5^b by rw [← mul_pow]; norm_num,
      hf.dvd_mul_right, hg.dvd_mul_left, Nat.pow_dvd_pow_iff_le_right (by decide : 1 < 2),
      Nat.pow_dvd_pow_iff_le_right (by decide : 1 < 5), max_le_iff, cycle]

-- Index by u = L minus the trailing zeros and j = number of ones divided by 4.
abbrev Index := Σ _ : ℕ, ℕ
def indices (L z : ℕ) : Finset Index :=
  (Finset.Icc 1 (L-z)).sigma fun u => Finset.Icc 1 (u/4)

def encode (L : ℕ) (p : Index) := number (4*p.2) (L-p.1)

theorem member (L z u j : ℕ) :
    (⟨u,j⟩ : Index) ∈ indices L z ↔ (1 ≤ u ∧ u ≤ L-z) ∧ 1 ≤ j ∧ j ≤ u/4 := by
  simp only [indices, Finset.mem_sigma, Finset.mem_Icc]

theorem injective (L z : ℕ) : Set.InjOn (encode L) (indices L z) := by
  rintro ⟨u,i⟩ hu ⟨v,j⟩ hv h
  have h1 := (member L z u i).mp hu
  have h2 := (member L z v j).mp hv
  have he := congrArg (Nat.digits 10) h
  change Nat.digits 10 (number (4*i) (L-u)) = Nat.digits 10 (number (4*j) (L-v)) at he
  rw [decimal _ _ (by omega), decimal _ _ (by omega)] at he
  have hl := congrArg List.length he
  have ho := congrArg (List.count (1 : ℕ)) he
  simp only [List.length_append, List.length_replicate] at hl
  simp [List.count_replicate] at ho
  have hij : i = j := by omega
  have huv : u = v := by omega
  subst i u
  rfl

theorem coverage (L x y E : ℕ) :
    E ∈ (indices L (max x y)).image (encode L) ↔ valid (divisor x y) L E := by
  constructor
  · intro h
    obtain ⟨⟨u,j⟩, hi, rfl⟩ := Finset.mem_image.mp h
    rw [member] at hi
    have hp : 0 < 4*j := by omega
    have hn := decimal (4*j) (L-u) hp
    change valid (divisor x y) L (number (4*j) (L-u))
    refine ⟨Nat.mul_pos (by positivity) (rep_pos hp),
      (divisible _ _ _ _ hp).mpr ⟨by omega, dvd_mul_right _ _⟩, ?_, 4*j, L-u, hn⟩
    rw [hn, List.length_append, List.length_replicate, List.length_replicate]
    omega
  · rintro ⟨he, hd, hl, a, b, hn⟩
    have ha : 0 < a := by
      by_contra! hz
      have h := Nat.ofDigits_digits 10 E
      rw [hn, show a = 0 by omega] at h
      simp [Nat.ofDigits_replicate_zero] at h
      omega
    rw [hn, List.length_append, List.length_replicate, List.length_replicate] at hl
    have heq : E = number a b := Nat.digits.injective 10 (hn.trans (decimal a b ha).symm)
    rw [heq, divisible _ _ _ _ ha] at hd
    obtain ⟨hz, j, hj⟩ := hd
    refine Finset.mem_image.mpr ⟨⟨L-b,j⟩, (member _ _ _ _).mpr (by omega), ?_⟩
    change number (4*j) (L-(L-b)) = E
    rw [show L-(L-b) = b by omega, ← hj, ← heq]

-- The floor-sum recurrence is retained from expt_v1 P19. The bridge above
-- ties its indices to all valid decimal integers, without duplicate counts.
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

def answer (x y L : ℕ) := template_closed (L-max x y)

theorem template (x y L : ℕ) : Spec (divisor x y) L (answer x y L) := by
  refine ⟨(indices L (max x y)).image (encode L), coverage L x y, ?_⟩
  rw [Finset.card_image_of_injOn (injective L (max x y)), indices, Finset.card_sigma,
    answer, ← sum_div_four_closed_form, sumFloorQuarter]
  apply Finset.sum_congr rfl
  intro u _
  rw [Nat.card_Icc]
  omega

theorem unique (D L v w : ℕ) (hv : Spec D L v) (hw : Spec D L w) : v = w := by
  obtain ⟨s, hs, rfl⟩ := hv
  obtain ⟨t, ht, rfl⟩ := hw
  rw [show s = t from Finset.ext fun e => (hs e).trans (ht e).symm]

theorem count (x y L v : ℕ) : Spec (divisor x y) L v ↔ v = answer x y L :=
  ⟨fun h => unique _ _ _ _ h (template x y L), fun h => h.symm ▸ template x y L⟩

def gold : ℕ := 1245239249132812515
def wrong : ℕ := 1245239249921875011

theorem witness : valid (divisor 0 0) 4 1111 := by
  have hd := decimal 4 0 (by decide)
  rw [show number 4 0 = 1111 by decide] at hd
  exact ⟨by decide, by decide, by rw [hd]; decide, 4, 0, hd⟩

theorem row1 : Spec 3156250000 3156250000 1245239249921875012 :=
  (count 4 9 _ _).mpr (by decide)
theorem row2 : Spec 202000000000 202000000000 5100499999444500000015 :=
  (count 10 9 _ _).mpr (by decide)
theorem row3 : Spec 5050000 5050000 3187804925004 :=
  (count 4 5 _ _).mpr (by decide)
theorem row4 : Spec 101000000 101000000 1275124823250006 :=
  (count 6 6 _ _).mpr (by decide)
theorem row5 : Spec 315625000 315625000 12452391867968760 :=
  (count 3 8 _ _).mpr (by decide)

theorem refutes : ¬ Spec 3156250000 3156250000 gold :=
  fun h => (by decide : gold ≠ 1245239249921875012) (unique _ _ _ _ h row1)

theorem refutes3 : ¬ Spec 5050000 5050000 3187803662506 :=
  fun h => (by decide : (3187803662506 : ℕ) ≠ 3187804925004) (unique _ _ _ _ h row3)

theorem refutes5 : ¬ Spec 315625000 315625000 12452392025781256 :=
  fun h => (by decide : (12452392025781256 : ℕ) ≠ 12452391867968760) (unique _ _ _ _ h row5)

theorem negative : ¬ Spec 3156250000 3156250000 wrong :=
  fun h => (by decide : wrong ≠ 1245239249921875012) (unique _ _ _ _ h row1)

theorem negative2 : ¬ Spec 202000000000 202000000000 5100499999444500000014 :=
  fun h => (by decide : (5100499999444500000014 : ℕ) ≠ 5100499999444500000015)
    (unique _ _ _ _ h row2)

theorem negative3 : ¬ Spec 5050000 5050000 3187804925003 :=
  fun h => (by decide : (3187804925003 : ℕ) ≠ 3187804925004) (unique _ _ _ _ h row3)

theorem negative4 : ¬ Spec 101000000 101000000 1275124823250005 :=
  fun h => (by decide : (1275124823250005 : ℕ) ≠ 1275124823250006) (unique _ _ _ _ h row4)

theorem negative5 : ¬ Spec 315625000 315625000 12452391867968759 :=
  fun h => (by decide : (12452391867968759 : ℕ) ≠ 12452391867968760) (unique _ _ _ _ h row5)

end P19
