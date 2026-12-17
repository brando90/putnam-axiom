import Mathlib.Tactic

namespace PutnamAxiom.P31_Orig_2019_A1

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

def mod9Has3or6 : Bool :=
  let r := List.range 9
  r.any fun a => r.any fun b => r.any fun c =>
    let v := (a ^ 3 + b ^ 3 + c ^ 3 + 9 * 9 * 9 - 3 * a * b * c) % 9
    v == 3 || v == 6

/-- Exhaustive mod-9 verification over all 9^3 = 729 residue triples: 3 mod 9 and 6 mod 9 never occur! -/
theorem mod_nine_obstruction : mod9Has3or6 = false := by decide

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

theorem gold_solves : gold_sum = 952 := by decide

theorem witness : cubicForm 2 1 0 = 9 ∧ gold_sum = 952 := ⟨by decide, gold_solves⟩

theorem neg_control : gold_sum ≠ 1225 := by decide

end PutnamAxiom.P31_Orig_2019_A1
