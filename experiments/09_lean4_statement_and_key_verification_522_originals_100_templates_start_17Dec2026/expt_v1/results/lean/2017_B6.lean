import Mathlib
open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer : ℕ :=
  Nat.factorial 2016 / Nat.factorial 1953 - Nat.factorial 63 * 2016

-- Each coordinate y represents the integer y.val + 1 in {1, ..., 2017}.
def ValidTuple (x : Fin 64 → Fin 2017) : Prop :=
  Function.Injective x ∧
    2017 ∣ ∑ i : Fin 64,
      (if i.val = 0 then 1 else i.val) * ((x i).val + 1)

theorem statement :
    Nat.card {x : Fin 64 → Fin 2017 // ValidTuple x} = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
