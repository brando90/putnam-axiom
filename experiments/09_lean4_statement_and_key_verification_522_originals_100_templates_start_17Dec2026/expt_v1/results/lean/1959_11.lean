import Mathlib

namespace PA

-- @@core
def matrix : Fin 5 → Fin 5 → ℕ :=
  ![![11, 17, 25, 19, 16],
    ![24, 10, 13, 15, 3],
    ![12, 5, 14, 2, 18],
    ![23, 4, 1, 8, 22],
    ![6, 20, 7, 21, 9]]

noncomputable abbrev answer : ℕ := 15

theorem statement :
    IsGreatest
      {m : ℕ | ∃ σ : Equiv.Perm (Fin 5),
        IsLeast (Set.range (fun i : Fin 5 => matrix i (σ i))) m}
      answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
