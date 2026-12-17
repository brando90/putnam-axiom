import Mathlib
namespace D19
-- Compare the independent subtype directly with the primary finite set.
theorem exact : Spec 1245239249921875012 := by
  obtain ⟨s,hs,card⟩ := P19.row1
  change 1245239249921875012 = Nat.card {n : ℕ // P19.valid M M n}
  have e : (fun n => P19.valid M M n) = (fun n => n ∈ s) := funext fun n => propext (hs n).symm
  rw [e, Nat.card_eq_fintype_card, Fintype.card_coe,card]
theorem refutes : ¬ Spec gold :=
  fun h => (by decide : gold ≠ 1245239249921875012) (h.trans exact.symm)
theorem rejects : ¬ Spec wrong :=
  fun h => (by decide : wrong ≠ 1245239249921875012) (h.trans exact.symm)
end D19
