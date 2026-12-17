import Mathlib

namespace P30

-- Pairs are ordered. Both coordinates are positive, so denominators are nonzero.
def valid (a b : ℕ) : Prop :=
  a > 0 ∧ b > 0 ∧ 1 / (a : ℚ) + 1 / (b : ℚ) = 3 / 2018

def pairs : Finset (ℕ × ℕ) :=
  {(673, 1358114), (674, 340033), (1009, 2018), (2018, 1009), (340033, 674), (1358114, 673)}

def ratio (s : Finset (ℕ × ℕ)) : ℚ := (∑ p ∈ s, p.1 : ℕ) / (↑(∑ p ∈ s, p.2 : ℕ) : ℚ)
def Spec (q : ℚ) : Prop :=
  ∃ s : Finset (ℕ × ℕ), (∀ p, p ∈ s ↔ valid p.1 p.2) ∧ ratio s = q
def gold : ℚ := 344407 / 1705848
def wrong : ℚ := 1705848 / 344407

theorem cleared (a b : ℕ) : valid a b ↔ a > 0 ∧ b > 0 ∧ 2018 * (a+b) = 3*a*b := by
  unfold valid
  refine and_congr_right fun ha => and_congr_right fun hb => ?_
  have h1 : (a : ℚ) ≠ 0 := by positivity
  have h2 : (b : ℚ) ≠ 0 := by positivity
  rw [one_div, one_div, inv_add_inv h1 h2, div_eq_div_iff (mul_ne_zero h1 h2) (by norm_num)]
  rw [mul_comm _ (2018 : ℚ), ← mul_assoc]
  norm_cast

def candidates : Finset ℕ := {673, 674, 1009, 2018, 340033, 1358114}

theorem candidate (a b : ℕ) (ha : a > 0) (hb : b > 0) (he : 2018 * (a+b) = 3*a*b) :
    a ∈ candidates := by
  have h1 : 2018 < 3*a := by nlinarith
  have h2 : 2018 < 3*b := by nlinarith
  have hf : (3*a - 2018)*(3*b - 2018) = 2^2 * 1009^2 := by
    zify [h1.le, h2.le] at he ⊢
    nlinarith
  have hd : (3*a - 2018) ∣ 2^2 * 1009^2 := ⟨3*b - 2018, hf.symm⟩
  obtain ⟨u, v, hu, hv, huv⟩ := exists_dvd_and_dvd_of_dvd_mul hd
  obtain ⟨i, hi, rfl⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp hu
  obtain ⟨j, hj, rfl⟩ := (Nat.dvd_prime_pow (by norm_num : Nat.Prime 1009)).mp hv
  have htest : ∀ i ≤ 2, ∀ j ≤ 2, (2^i * 1009^j + 2018) % 3 = 0 →
      (2^i * 1009^j + 2018) / 3 ∈ candidates := by decide
  have h := htest i hi j hj
  rw [← huv, Nat.sub_add_cancel h1.le] at h
  rw [show 3*a / 3 = a by omega] at h
  exact h (by omega)

theorem cover (a b : ℕ) (ha : a > 0) (hb : b > 0) (he : 2018 * (a+b) = 3*a*b) :
    (a,b) ∈ pairs := by
  have htest : ∀ x ∈ candidates, ∀ y ∈ candidates, 2018*(x+y) = 3*x*y → (x,y) ∈ pairs := by decide
  exact htest a (candidate a b ha hb he) b (candidate b a hb ha (by nlinarith)) he

theorem coverage (p : ℕ × ℕ) : p ∈ pairs ↔ valid p.1 p.2 := by
  rw [cleared]
  constructor
  · exact (by decide : ∀ q ∈ pairs, q.1 > 0 ∧ q.2 > 0 ∧ 2018 * (q.1+q.2) = 3*q.1*q.2) p
  · exact fun h => cover _ _ h.1 h.2.1 h.2.2

theorem sums : (∑ p ∈ pairs, p.1) = 1702521 ∧ (∑ p ∈ pairs, p.2) = 1702521 := by decide
theorem witness : valid 1358114 673 := (cleared _ _).mpr (by decide)

theorem exact_ratio : ratio pairs = 1 := by
  unfold ratio
  rw [sums.1, sums.2]
  norm_num

theorem unique (q : ℚ) (h : Spec q) : q = 1 := by
  obtain ⟨s, hs, hq⟩ := h
  have he : s = pairs := Finset.ext fun p => (hs p).trans (coverage p).symm
  rw [← hq, he, exact_ratio]

-- Only the names of the ordered coordinates vary in this generator.
def answer (_ _ : String) : ℚ := 1
theorem template (u v : String) : Spec (answer u v) := ⟨pairs, coverage, exact_ratio⟩

theorem refutes : ¬ Spec gold := fun h => (by norm_num [gold] : gold ≠ 1) (unique _ h)
theorem negative : ¬ Spec wrong := fun h => (by norm_num [wrong] : wrong ≠ 1) (unique _ h)

end P30
