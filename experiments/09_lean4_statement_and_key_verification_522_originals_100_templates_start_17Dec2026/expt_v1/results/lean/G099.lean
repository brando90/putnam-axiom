import Mathlib

open MeasureTheory

namespace PA

-- @@core
/-- Zigzag: length 1, or consecutive differences nonzero and alternating in sign. -/
def Zigzag {k : ℕ} (y : Fin k → ℝ) : Prop :=
  k = 1 ∨
    ((∀ i j : Fin k, j.val = i.val + 1 → y j - y i ≠ 0) ∧
     (∀ i j l : Fin k, j.val = i.val + 1 → l.val = j.val + 1 →
        (y j - y i) * (y l - y j) < 0))

/-- a(X_1,…,X_n): largest k with an increasing index sequence i_1<…<i_k giving a zigzag. -/
noncomputable def zz (n : ℕ) (x : Fin n → ℝ) : ℕ :=
  sSup {k : ℕ | ∃ s : Fin k → Fin n, StrictMono s ∧ Zigzag (x ∘ s)}

/-- All template parameters are rename-only (variable letters). -/
def Dom : Prop := True

/-- Key as a function of the problem's free input n. -/
noncomputable abbrev answer (n : ℕ) : ℝ := (2 * n + 2) / 3

/-- E[a(X)] for X uniform on [0,1]^n: integral over the unit cube (volume 1). -/
theorem statement (h : Dom) (n : ℕ) (hn : 2 ≤ n) :
    (∫ x in Set.univ.pi (fun _ : Fin n => Set.Icc (0:ℝ) 1), (zz n x : ℝ)) = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : Dom ∧ ∃ n : ℕ, 2 ≤ n := ⟨trivial, 2, le_refl 2⟩

end PA
