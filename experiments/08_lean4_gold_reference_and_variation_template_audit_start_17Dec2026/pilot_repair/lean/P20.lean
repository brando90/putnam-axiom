import Mathlib.Tactic

namespace P20

-- A walk to (x,y) consists of a first integral displacement of length 5
-- and a walk from there to the target, expressed in translated coordinates.
def Hop (a b : ℤ) : Prop := a^2 + b^2 = 25

def Walk : ℕ → ℤ → ℤ → Prop
  | 0, x, y => x = 0 ∧ y = 0
  | k+1, x, y => ∃ a b : ℤ, Hop a b ∧ Walk k (x-a) (y-b)

def Spec (n k : ℕ) : Prop :=
  Walk k n n ∧ ∀ j, Walk j n n → k ≤ j

def answer (n : ℕ) : ℕ := 2 * ((n+6)/7)

lemma hopLimit {a b : ℤ} (h : Hop a b) : a+b ≤ 7 ∧ (a+b)%2 = 1 := by
  unfold Hop at h
  constructor
  · have hsq : (a+b)^2 ≤ 50 := by nlinarith [sq_nonneg (a-b)]
    by_contra bad
    have : a+b ≥ 8 := by omega
    nlinarith
  · by_contra hp
    obtain ⟨k,hk⟩ := Int.dvd_of_emod_eq_zero (show (a+b)%2 = 0 by omega)
    have heq : 25 = 2*(2*k^2-a*b) := by
      have hs := congrArg (fun z : ℤ => z^2) hk
      dsimp at hs
      nlinarith
    omega

lemma bounds (k : ℕ) (x y : ℤ) (h : Walk k x y) :
    x+y ≤ 7*k ∧ (x+y-k)%2 = 0 := by
  induction k generalizing x y with
  | zero =>
    rw [Walk] at h
    omega
  | succ k ih =>
    rw [Walk] at h
    obtain ⟨a,b,hh,rest⟩ := h
    obtain ⟨hu,hp⟩ := hopLimit hh
    obtain ⟨hv,hq⟩ := ih _ _ rest
    omega

theorem lower (n k : ℕ) (h : Walk k n n) : answer n ≤ k := by
  obtain ⟨hu,hp⟩ := bounds _ _ _ h
  unfold answer
  omega

set_option maxHeartbeats 1000000 in
theorem base (n : ℕ) (lo : 19 ≤ n) (hn : n ≤ 25) : Walk (answer n) n n := by
  interval_cases n
  · refine ⟨0,5,?_, 3,4,?_, 3,4,?_, 4,3,?_, 4,3,?_, 5,0,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · refine ⟨0,5,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · refine ⟨3,4,?_, 3,4,?_, 3,4,?_, 4,3,?_, 4,3,?_, 4,3,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · refine ⟨-5,0,?_, 3,4,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · refine ⟨-4,3,?_, 3,4,?_, 3,4,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, 5,0,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · refine ⟨-4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · refine ⟨-3,4,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, ?_⟩ <;> norm_num [Walk, Hop]

theorem attain (n : ℕ) (lo : 19 ≤ n) : Walk (answer n) n n := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases hn : n ≤ 25
    · exact base n lo hn
    have ht := ih (n-7) (by omega) (by omega)
    have eq : answer n = answer (n-7) + 2 := by
      unfold answer
      omega
    rw [eq, Walk]
    refine ⟨3,4,by norm_num [Hop],?_⟩
    rw [Walk]
    refine ⟨4,3,by norm_num [Hop],?_⟩
    rw [show (n:ℤ)-3-4 = ((n-7:ℕ):ℤ) by omega, show (n:ℤ)-4-3 = ((n-7:ℕ):ℤ) by omega]
    exact ht

theorem solves (n : ℕ) (lo : 19 ≤ n) : Spec n (answer n) := ⟨attain n lo, lower n⟩

theorem unique (n k : ℕ) (lo : 19 ≤ n) : Spec n k ↔ k = answer n := by
  constructor
  · intro h
    exact le_antisymm (h.2 _ (attain n lo)) (lower _ _ h.1)
  · rintro rfl
    exact solves n lo

def gold : ℕ := 9906
theorem witness : Spec 34663 9904 := (unique _ _ (by decide)).2 (by decide)
theorem negative : ¬ Spec 34663 gold := fun h => (by decide : gold ≠ answer 34663) ((unique _ _ (by decide)).1 h)
theorem other_wrong : ¬ Spec 70329 20096 := fun h => (by decide : 20096 ≠ answer 70329) ((unique _ _ (by decide)).1 h)
theorem frozen : Spec 1824 522 ∧ Spec 70329 20094 ∧ Spec 16199 4630 ∧ Spec 59609 17032 :=
  ⟨(unique _ _ (by decide)).2 (by decide), (unique _ _ (by decide)).2 (by decide), (unique _ _ (by decide)).2 (by decide), (unique _ _ (by decide)).2 (by decide)⟩


def exceptions : List ℕ := [2,3,4,6,11,13,18]
def allAnswer (n : ℕ) := if n ∈ exceptions then answer n + 2 else answer n
def steps : List (ℤ × ℤ) := [(0,5),(0,-5),(5,0),(-5,0),(3,4),(-3,4),(3,-4),(-3,-4),
  (4,3),(-4,3),(4,-3),(-4,-3)]
def mayReach : ℕ → ℤ → ℤ → Bool
  | 0, x, y => x == 0 && y == 0
  | k+1, x, y => decide (x+y ≤ 7*((k:ℤ)+1)) &&
    steps.any fun p => mayReach k (x-p.1) (y-p.2)

set_option maxHeartbeats 3000000 in
theorem stepList (x y : ℤ) (h : Hop x y) : (x,y) ∈ steps := by
  unfold Hop at h
  have hx : -5 ≤ x ∧ x ≤ 5 := by constructor <;> nlinarith [sq_nonneg y]
  have hy : -5 ≤ y ∧ y ≤ 5 := by constructor <;> nlinarith [sq_nonneg x]
  obtain ⟨xm,xp⟩ := hx
  obtain ⟨ym,yp⟩ := hy
  interval_cases x <;> interval_cases y <;> norm_num at h <;> decide

theorem necessary (k : ℕ) (x y : ℤ) (h : Walk k x y) : mayReach k x y = true := by
  induction k generalizing x y with
  | zero => rw [Walk] at h; simp [mayReach,h.1,h.2]
  | succ k ih =>
    have b := (bounds _ _ _ h).1
    rw [Walk] at h
    obtain ⟨u,v,hu,hv⟩ := h
    rw [mayReach,Bool.and_eq_true,decide_eq_true_eq,List.any_eq_true]
    exact ⟨by omega,(u,v),stepList _ _ hu,ih _ _ hv⟩

set_option maxHeartbeats 4000000 in
set_option maxRecDepth 4096 in
theorem obstruction (n : ℕ) (hn : n ∈ exceptions) : mayReach (answer n) n n = false := by
  simp [exceptions] at hn
  rcases hn with rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide +kernel

set_option maxHeartbeats 3000000 in
theorem small (n : ℕ) (h : n < 19) : Walk (allAnswer n) n n := by
  interval_cases n
  · exact ⟨rfl,rfl⟩
  · change Walk 2 1 1
    refine ⟨-3,4,?_, 4,-3,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 4 2 2
    refine ⟨-5,0,?_, 0,-5,?_, 3,4,?_, 4,3,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 4 3 3
    refine ⟨-4,-3,?_, 0,5,?_, 3,4,?_, 4,-3,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 4 4 4
    refine ⟨-5,0,?_, 3,-4,?_, 3,4,?_, 3,4,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 2 5 5
    refine ⟨0,5,?_, 5,0,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 4 6 6
    refine ⟨-4,3,?_, 3,-4,?_, 3,4,?_, 4,3,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 2 7 7
    refine ⟨3,4,?_, 4,3,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 4 8 8
    refine ⟨-3,4,?_, 3,4,?_, 4,-3,?_, 4,3,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 4 9 9
    refine ⟨-4,3,?_, 4,3,?_, 4,3,?_, 5,0,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 4 10 10
    refine ⟨-3,4,?_, 4,3,?_, 4,3,?_, 5,0,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 6 11 11
    refine ⟨-5,0,?_, 0,5,?_, 4,-3,?_, 4,3,?_, 4,3,?_, 4,3,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 4 12 12
    refine ⟨0,5,?_, 3,4,?_, 4,3,?_, 5,0,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 6 13 13
    refine ⟨-4,-3,?_, 3,4,?_, 3,4,?_, 3,4,?_, 3,4,?_, 5,0,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 4 14 14
    refine ⟨3,4,?_, 3,4,?_, 4,3,?_, 4,3,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 6 15 15
    refine ⟨-5,0,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 6 16 16
    refine ⟨-4,3,?_, 3,4,?_, 4,3,?_, 4,3,?_, 4,3,?_, 5,0,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 6 17 17
    refine ⟨-3,4,?_, 3,4,?_, 4,3,?_, 4,3,?_, 4,3,?_, 5,0,?_, ?_⟩ <;> norm_num [Walk, Hop]
  · change Walk 8 18 18
    refine ⟨-5,0,?_, 0,5,?_, 3,4,?_, 4,-3,?_, 4,3,?_, 4,3,?_, 4,3,?_, 4,3,?_, ?_⟩ <;> norm_num [Walk, Hop]

theorem allSizes (n : ℕ) : Spec n (allAnswer n) := by
  constructor
  · by_cases h : n < 19
    · exact small n h
    have hn : n ∉ exceptions := by simp [exceptions]; omega
    rw [allAnswer,if_neg hn]
    exact attain n (by omega)
  · intro k h
    have hl := lower n k h
    rw [allAnswer]
    split_ifs with hn
    · have hk : k ≠ answer n := by
        intro eq; subst k
        have := necessary _ _ _ h
        rw [obstruction n hn] at this
        contradiction
      have hp := (bounds _ _ _ h).2
      unfold answer at *
      omega
    · exact hl
end P20
