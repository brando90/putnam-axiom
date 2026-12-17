import Mathlib
namespace P10
-- Store the order right-to-left. The tail contains exactly the earlier entries.
def links : List ℕ → Prop
  | [] => True
  | x :: xs => links xs ∧ (xs = [] ∨ ∃ y ∈ xs, y+1=x ∨ x+1=y)
def valid (a n : ℕ) (xs : List ℕ) :=
  xs.Nodup ∧ (∀ z, z ∈ xs ↔ a ≤ z ∧ z ≤ a+n) ∧ links xs
def orders (a : ℕ) : ℕ → Finset (List ℕ)
  | 0 => {[a]}
  | n+1 => ((orders (a+1) n).image (List.cons a)) ∪
           ((orders a n).image (List.cons (a+n+1)))
theorem gap (xs : List ℕ) (h : links xs) (x : ℕ) (hx : x ∉ xs) :
    (∀ y ∈ xs, y < x) ∨ (∀ y ∈ xs, x < y) := by
  induction xs with
  | nil => simp
  | cons z zs ih =>
    rw [links] at h
    simp only [List.mem_cons,not_or] at hx
    rcases h.2 with rfl | ⟨y,hy,adj⟩
    · simp; omega
    rcases ih h.1 hx.2 with l | r
    · left
      have := l y hy
      intro w hw
      rcases List.mem_cons.mp hw with rfl | hw
      · omega
      · exact l w hw
    · right
      have := r y hy
      intro w hw
      rcases List.mem_cons.mp hw with rfl | hw
      · omega
      · exact r w hw

theorem step (a n x : ℕ) (xs : List ℕ) :
    valid a (n+1) (x::xs) ↔ (x=a ∧ valid (a+1) n xs) ∨
        (x=a+n+1 ∧ valid a n xs) := by
  unfold valid
  rw [List.nodup_cons,links]
  simp only [List.mem_cons]
  constructor
  · rintro ⟨⟨hn,hd⟩,hm,hc,_⟩
    have xb := (hm x).mp (.inl rfl)
    have endpt : x=a ∨ x=a+n+1 := by
      by_contra! h
      have lo : a ∈ xs := ((hm a).mpr (by omega)).resolve_left (by omega)
      have hi : a+n+1 ∈ xs := ((hm _).mpr (by omega)).resolve_left (by omega)
      rcases gap xs hc x hn with l|r
      · have := l _ hi; omega
      · have := r _ lo; omega
    rcases endpt with he | he <;> subst x
    · left; refine ⟨rfl,hd,?_,hc⟩
      intro z
      by_cases hz : z=a
      · subst z; simp [hn]
      · specialize hm z; simp only [hz,false_or] at hm; rw [hm]; omega
    · right; refine ⟨rfl,hd,?_,hc⟩
      intro z
      by_cases hz : z=a+n+1
      · subst z; simp [hn]
      · specialize hm z; simp only [hz,false_or] at hm; rw [hm]; omega
  · rintro (⟨he,hd,hm,hc⟩|⟨he,hd,hm,hc⟩) <;> subst x
    · refine ⟨⟨by rw [hm]; omega, hd⟩,?_,hc,.inr ⟨a+1,(hm _).mpr (by omega),.inr rfl⟩⟩
      intro z; rw [hm]; omega
    · refine ⟨⟨by rw [hm]; omega, hd⟩,?_,hc,.inr ⟨a+n,(hm _).mpr (by omega),.inl rfl⟩⟩
      intro z; rw [hm]; omega

theorem exact_orders (n a : ℕ) (xs : List ℕ) : xs ∈ orders a n ↔ valid a n xs := by
  induction n generalizing a xs with
  | zero =>
    rw [orders,Finset.mem_singleton]
    constructor
    · rintro rfl
      simp [valid,links]; intro z; omega
    · rintro ⟨hd,hm,_⟩
      cases xs with
      | nil => specialize hm a; simp at hm
      | cons x xs =>
        have h := (hm x).mp (by simp)
        have eq : x=a := by omega
        subst x
        cases xs with
        | nil => rfl
        | cons y ys =>
          have hy := (hm y).mp (by simp)
          have ne := (List.nodup_cons.mp hd).1
          simp at ne
          omega
  | succ n ih =>
    rw [orders]
    cases xs with
    | nil =>
      have h : ¬ valid a (n+1) [] := by
        intro hv; have := (hv.2.1 a).mpr (by omega); simp at this
      simp [h]
    | cons x xs =>
      rw [step]
      simp [ih,eq_comm,and_comm]

theorem count (n a : ℕ) : (orders a n).card = 2^n := by
  induction n generalizing a with
  | zero => simp [orders]
  | succ n ih =>
    rw [orders,Finset.card_union_of_disjoint,Finset.card_image_of_injective,
        Finset.card_image_of_injective,ih,ih,pow_succ]
    · omega
    · intro x y h; simpa using h
    · intro x y h; simpa using h
    · rw [Finset.disjoint_left]
      rintro xs hx hy
      obtain ⟨u,_,rfl⟩ := Finset.mem_image.mp hx
      obtain ⟨v,_,h⟩ := Finset.mem_image.mp hy
      simp at h
      omega
def gold (m : ℕ) := 2^(m-1)
def Spec (m k : ℕ) := ∃ S : Finset (List ℕ), (∀ xs, xs ∈ S ↔ valid 1 (m-1) xs) ∧ S.card=k
theorem solves (m : ℕ) (_ : 0 < m) : Spec m (gold m) :=
  ⟨orders 1 (m-1),exact_orders _ _,count _ _⟩
theorem unique (m k : ℕ) (h : Spec m k) : k = gold m := by
  obtain ⟨S,hs,rfl⟩ := h
  rw [show S = orders 1 (m-1) from Finset.ext fun xs =>
    (hs xs).trans (exact_orders _ _ xs).symm]
  exact count _ _
theorem witness : valid 1 0 [1] := (exact_orders 0 1 [1]).mp (by simp [orders])
theorem negative : ¬ Spec 5 4 := fun h => (by decide : 4 ≠ gold 5) (unique _ _ h)
end P10
