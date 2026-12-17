import Mathlib.Tactic

namespace P31

def cubicForm (A B C : ℤ) : ℤ := A ^ 3 + B ^ 3 + C ^ 3 - 3 * A * B * C
def validTargetSet : Finset ℕ := (Finset.range 50).filter (fun m => m % 9 != 3 && m % 9 != 6)
def gold_sum : ℕ := ∑ m ∈ validTargetSet, m

theorem cubic_nonneg (A B C : ℕ) : 0 ≤ cubicForm A B C := by
  unfold cubicForm
  have hid : 2 * ((A : ℤ) ^ 3 + (B : ℤ) ^ 3 + (C : ℤ) ^ 3 - 3 * (A : ℤ) * (B : ℤ) * (C : ℤ)) =
      ((A : ℤ) + (B : ℤ) + (C : ℤ)) * (((A : ℤ) - (B : ℤ)) ^ 2 + ((B : ℤ) - (C : ℤ)) ^ 2 + ((C : ℤ) - (A : ℤ)) ^ 2) := by
    ring
  have hnn : 0 ≤ ((A : ℤ) + (B : ℤ) + (C : ℤ)) *
      (((A : ℤ) - (B : ℤ)) ^ 2 + ((B : ℤ) - (C : ℤ)) ^ 2 + ((C : ℤ) - (A : ℤ)) ^ 2) := by positivity
  linarith

def witnessTriple (m : ℕ) : ℕ × ℕ × ℕ :=
  if m == 0 then (0, 0, 0)
  else if m % 3 == 1 then (m / 3 + 1, m / 3, m / 3)
  else if m % 3 == 2 then (m / 3 + 1, m / 3 + 1, m / 3)
  else (m / 9 + 1, m / 9, m / 9 - 1)

theorem all_valid_below_50_attained :
    ∀ m ∈ validTargetSet,
      let t := witnessTriple m
      cubicForm t.1 t.2.1 t.2.2 = (m : ℤ) := by
  decide

-- Extend the expt_v1 witnesses to an equivalence for all integer values below 50.
theorem obstruction (a b c : ℤ) (h : (3 : ℤ) ∣ cubicForm a b c) :
    (9 : ℤ) ∣ cubicForm a b c := by
  let s := a + b + c
  let t := a*b + a*c + b*c
  have he : cubicForm a b c = s ^ 3 - 3 * (s * t) := by unfold cubicForm s t; ring
  have hc : (3 : ℤ) ∣ s ^ 3 := by
    rw [he] at h
    simpa using dvd_add h (dvd_mul_right (3 : ℤ) (s * t))
  have hd : (3 : ℤ) ∣ s := (by norm_num : Prime (3 : ℤ)).dvd_of_dvd_pow hc
  obtain ⟨u, hu⟩ := hd
  rw [he, hu]
  exact ⟨3 * u ^ 3 - u * t, by ring⟩

def possible (z : ℤ) : Prop :=
  z < 50 ∧ ∃ a b c : ℕ, cubicForm a b c = z

def Spec (a : ℕ) : Prop :=
  ∃ S : Finset ℕ, (∀ z : ℤ, possible z ↔ ∃ m ∈ S, (m : ℤ) = z) ∧ (∑ m ∈ S, m) = a

def gold : ℕ := 952
def wrong : ℕ := 1225

theorem coverage (z : ℤ) : possible z ↔ ∃ m ∈ validTargetSet, (m : ℤ) = z := by
  constructor
  · rintro ⟨hlt, a, b, c, rfl⟩
    have hnn := cubic_nonneg a b c
    have h := obstruction a b c
    refine ⟨(cubicForm a b c).toNat, ?_, by omega⟩
    simp only [validTargetSet, Finset.mem_filter, Finset.mem_range, Bool.and_eq_true,
      bne_iff_ne]
    omega
  · rintro ⟨m, hm, rfl⟩
    have hlt := Finset.mem_range.mp (Finset.mem_filter.mp hm).1
    exact ⟨by omega, _, _, _, all_valid_below_50_attained m hm⟩

theorem solves : Spec gold := ⟨validTargetSet, coverage, by decide⟩

theorem unique (a : ℕ) (h : Spec a) : a = gold := by
  obtain ⟨S, hs, ha⟩ := h
  have he : S = validTargetSet := by
    ext m
    simpa using (hs (m : ℤ)).symm.trans (coverage (m : ℤ))
  rw [← ha, he]
  decide

theorem witness : possible 9 := ⟨by decide, 2, 1, 0, by decide⟩
theorem negative : ¬ Spec wrong := fun h => (by decide : wrong ≠ gold) (unique _ h)

end P31
