import Mathlib.Tactic
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Data.Nat.Prime.Basic

namespace P15

-- k is the number of zeros. The word starts with 1 and appends 01 k times.
def digits (b k : ℕ) := ∑ i ∈ Finset.range (k + 1), (b ^ 2) ^ i

theorem first (b : ℕ) : digits b 0 = 1 := geom_sum_one _

theorem append01 (b k : ℕ) : digits b (k+1) = b^2 * digits b k + 1 :=
  geom_sum_succ

-- Count distinct positive values, without truncating the word length.
def Spec (b n : ℕ) : Prop :=
  ∃ S : Finset ℕ, (∀ x, x ∈ S ↔ Nat.Prime x ∧ ∃ k : ℕ, x = digits b k) ∧ S.card = n

def gold (_b : ℕ) := 1
def template_ans (b : ℕ) := if Nat.Prime (b^2 + 1) then 1 else 0

-- One argument covers both parities of k. A prime would divide one of
-- two strictly smaller positive factors of the geometric sum times b²−1.
theorem composite (b k : ℕ) (hb : 2 ≤ b) (hk : 2 ≤ k) :
    ¬ Nat.Prime (digits b k) := by
  have hb' : 0 < b := by omega
  have hbase : 1 ≤ b ^ 2 := by nlinarith
  have hdiv : digits b k ∣ (b^(k+1)+1)*(b^(k+1)-1) := by
    refine ⟨b^2-1, ?_⟩
    unfold digits
    rw [geom_sum_mul_of_one_le hbase, ← pow_mul, Nat.mul_comm 2 (k+1), pow_mul]
    simpa only [one_pow] using (Nat.sq_sub_sq (b^(k+1)) 1).symm
  have hpow : 2 ≤ b^(k+1) := by
    calc
      2 ≤ b := hb
      _ = b^1 := (pow_one b).symm
      _ ≤ b^(k+1) := Nat.pow_le_pow_right hb' (by omega)
  have hbig : b^(k+1)+1 < digits b k := by
    calc
      b^(k+1)+1 < b^(k+1)*b := by nlinarith
      _ = b^(k+1+1) := (pow_succ b _).symm
      _ ≤ b^(2*k) := Nat.pow_le_pow_right hb' (by omega)
      _ = (b^2)^k := pow_mul b 2 k
      _ ≤ digits b k := by
        unfold digits
        rw [Finset.sum_range_succ]
        exact Nat.le_add_left _ _
  intro hp
  rcases hp.dvd_mul.mp hdiv with h | h
  · exact (not_le.mpr hbig) (Nat.le_of_dvd (by omega) h)
  · have hle := Nat.le_of_dvd (by omega : 0 < b^(k+1)-1) h
    omega

theorem classify (b x : ℕ) (hb : 2 ≤ b) :
    (Nat.Prime x ∧ ∃ k : ℕ, x = digits b k) ↔ x = b^2+1 ∧ Nat.Prime (b^2+1) := by
  have h1 : digits b 1 = b^2+1 := geom_sum_two
  constructor
  · rintro ⟨hp, k, rfl⟩
    rcases (show k = 0 ∨ k = 1 ∨ 2 ≤ k by omega) with rfl | rfl | hk
    · rw [first] at hp
      exact (Nat.not_prime_one hp).elim
    · rw [h1] at hp ⊢
      exact ⟨rfl, hp⟩
    · exact (composite b k hb hk hp).elim
  · rintro ⟨rfl, hp⟩
    exact ⟨hp, 1, h1.symm⟩

theorem solves (b n : ℕ) (hb : 2 ≤ b) : Spec b n ↔ n = template_ans b := by
  classical
  let T : Finset ℕ := if Nat.Prime (b^2+1) then {b^2+1} else ∅
  have mem : ∀ x, x ∈ T ↔ Nat.Prime x ∧ ∃ k : ℕ, x = digits b k := by
    intro x
    rw [classify b x hb]
    by_cases h : Nat.Prime (b^2+1) <;> simp [T, h]
  have card : T.card = template_ans b := by
    by_cases h : Nat.Prime (b^2+1) <;> simp [T, template_ans, h]
  constructor
  · rintro ⟨S, hs, rfl⟩
    have heq : S = T := Finset.ext fun x => (hs x).trans (mem x).symm
    rw [heq, card]
  · intro h
    exact ⟨T, mem, card.trans h.symm⟩

theorem witness : 2 ≤ (10 : ℕ) ∧ Spec 10 1 := by
  refine ⟨by decide, (solves 10 1 (by decide)).mpr ?_⟩
  unfold template_ans
  decide

theorem frozen (b : ℕ) (h : b ∈ ([64,15,57,48,83] : List ℕ)) :
    Spec b 0 ∧ ¬ Spec b (gold b) := by
  have hb : 2 ≤ b := by simp at h; omega
  have hn : ¬ Nat.Prime (b^2+1) := by
    simp at h
    rcases h with rfl | rfl | rfl | rfl | rfl
    · exact Nat.not_prime_mul (a := 17) (b := 241) (by decide) (by decide)
    · exact Nat.not_prime_mul (a := 2) (b := 113) (by decide) (by decide)
    · exact Nat.not_prime_mul (a := 2) (b := 1625) (by decide) (by decide)
    · exact Nat.not_prime_mul (a := 5) (b := 461) (by decide) (by decide)
    · exact Nat.not_prime_mul (a := 2) (b := 3445) (by decide) (by decide)
  rw [solves b _ hb, solves b _ hb]
  simp [gold, template_ans, hn]

theorem negative : ¬ Spec 10 0 := by
  intro h
  have a := (solves 10 0 witness.1).mp h
  have b := (solves 10 1 witness.1).mp witness.2
  omega

end P15
