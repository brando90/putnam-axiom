import Mathlib

namespace P28

abbrev V (p n : ℕ) := Fin n → ZMod p

def valid (q : ℕ × ℕ) : Prop :=
  let p := q.1
  let n := q.2
  Nat.Prime p ∧ 0 < n ∧
    ∃ (v : V p n) (M : Matrix (Fin n) (Fin n) (ZMod p)),
      Function.Injective fun k : Fin (p^n) =>
        (fun x : V p n => v + M.mulVec x)^[k.val+1] 0

def weight (q : ℕ × ℕ) := q.1 + q.2

-- Full affine-orbit criterion, four distinct pairs with least weights,
-- and the sum. The contradiction needs no assumption on the classification.
def Spec (s : ℕ) : Prop :=
  ∃ a b c d : ℕ × ℕ, valid a ∧ valid b ∧ valid c ∧ valid d ∧
    a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
    weight a ≤ weight b ∧ weight b ≤ weight c ∧ weight c ≤ weight d ∧
    (∀ q, valid q → q ≠ a → q ≠ b → q ≠ c → weight d ≤ weight q) ∧
    s = weight a + weight b + weight c + weight d

def gold : ℕ := 13
def wrong : ℕ := 14

theorem lower (s : ℕ) (h : Spec s) : 15 ≤ s := by
  obtain ⟨a, b, c, d, ha, hb, _, _, hne, _, _, _, _, _, h1, h2, h3, _, he⟩ := h
  have ap := ha.1.two_le
  have an : 0 < a.2 := ha.2.1
  have bp := hb.1.two_le
  have bn : 0 < b.2 := hb.2.1
  unfold weight at *
  have h : 4 ≤ b.1 + b.2 := by
    by_contra hh
    apply hne
    exact Prod.ext (by omega) (by omega)
  omega

theorem witness : valid (2, 1) := by
  refine ⟨by decide, by decide, fun _ => 1, 1, ?_⟩
  intro i j hij
  have he := congrFun hij 0
  fin_cases i <;> fin_cases j <;> norm_num [Function.iterate_succ_apply'] at he ⊢ <;> revert he <;> decide

theorem refutes : ¬ Spec gold := fun h => (by decide : ¬ 15 ≤ gold) (lower _ h)
theorem negative : ¬ Spec wrong := fun h => (by decide : ¬ 15 ≤ wrong) (lower _ h)

end P28
