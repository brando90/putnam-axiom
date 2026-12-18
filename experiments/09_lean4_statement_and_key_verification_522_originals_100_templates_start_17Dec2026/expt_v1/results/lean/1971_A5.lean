import Mathlib

namespace PA
-- @@core
def Attainable (a b n : ℕ) : Prop :=
  ∃ x y : ℕ, n = a * x + b * y

def Gaps (a b : ℕ) : Set ℕ :=
  {n | ¬ Attainable a b n}

noncomputable abbrev answer : ℕ := 19

theorem statement :
    {s : ℕ | ∃ a b : ℕ, 0 < b ∧ b < a ∧ (Gaps a b).Finite ∧
      (Gaps a b).ncard = 35 ∧ 58 ∈ Gaps a b ∧ s = a + b} = {answer} := by
  sorry

-- @@nonvac
private def gapsWitness : Finset ℕ :=
  {1, 2, 3, 4, 5, 6, 7, 9, 10, 12, 13, 14, 15, 17, 18, 20, 21,
   23, 25, 26, 28, 29, 31, 34, 36, 37, 39, 42, 45, 47, 50, 53, 58, 61, 69}

private theorem large_attainable (n : ℕ) (hn : 70 ≤ n) :
    Attainable 11 8 n := by
  refine ⟨(3 * n) % 8, (n - 11 * ((3 * n) % 8)) / 8, ?_⟩
  have hmod := Nat.mod_lt (3 * n) (by decide : 0 < 8)
  omega

private theorem small_attainable (n : ℕ) (hn : n < 70) :
    Attainable 11 8 n ↔ ∃ x : Fin 7, ∃ y : Fin 9,
      n = 11 * (x : ℕ) + 8 * (y : ℕ) := by
  constructor
  · rintro ⟨x, y, h⟩
    exact ⟨⟨x, by omega⟩, ⟨y, by omega⟩, h⟩
  · rintro ⟨x, y, h⟩
    exact ⟨x, y, h⟩

set_option maxRecDepth 10000 in
set_option maxHeartbeats 2000000 in
private theorem gaps_eq : Gaps 11 8 = (gapsWitness : Set ℕ) := by
  have hcheck : ∀ n : Fin 70,
      (¬ ∃ x : Fin 7, ∃ y : Fin 9,
        (n : ℕ) = 11 * (x : ℕ) + 8 * (y : ℕ)) ↔
      (n : ℕ) ∈ gapsWitness := by decide
  ext n
  by_cases hn : n < 70
  · exact (not_congr (small_attainable n hn)).trans (hcheck ⟨n, hn⟩)
  · have ha := large_attainable n (by omega)
    have hg : n ∉ gapsWitness := by
      simp only [gapsWitness, Finset.mem_insert, Finset.mem_singleton]
      omega
    simp only [Gaps, Set.mem_setOf_eq, Finset.mem_coe]
    exact iff_of_false (fun h => h ha) hg

theorem nonvacuity : ∃ a b : ℕ, 0 < b ∧ b < a ∧ (Gaps a b).Finite ∧
    (Gaps a b).ncard = 35 ∧ 58 ∈ Gaps a b := by
  refine ⟨11, 8, by decide, by decide, ?_, ?_, ?_⟩
  · rw [gaps_eq]
    exact Finset.finite_toSet gapsWitness
  · rw [gaps_eq, Set.ncard_coe_finset]
    decide
  · rw [gaps_eq]
    decide

end PA
