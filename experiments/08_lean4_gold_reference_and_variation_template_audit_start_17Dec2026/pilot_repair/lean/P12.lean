import Mathlib

namespace P12
noncomputable section
abbrev Point := ℝ × ℝ

def sq (p q : Point) := (p.1-q.1)^2 + (p.2-q.2)^2
def cross (p q o : Point) := (q.1-p.1)*(o.2-p.2) - (q.2-p.2)*(o.1-p.1)

-- Vertices in counterclockwise order, with every nonincident vertex
-- strictly on the interior side of each oriented edge.
def polygon (L : ℝ) (n : ℕ) [NeZero n] (p : Fin n → Point) : Prop :=
  3 ≤ n ∧
  (∀ i, 0 ≤ (p i).1 ∧ (p i).1 ≤ L ∧ 0 ≤ (p i).2 ∧ (p i).2 ≤ L) ∧
  ∀ i j, j ≠ i → j ≠ i+1 → 0 < cross (p i) (p (i+1)) (p j)

def total {n : ℕ} [NeZero n] (p : Fin n → Point) :=
  ∑ i : Fin n, sq (p i) (p (i+1))

def Spec (L bound : ℝ) := ∀ (n : ℕ) [NeZero n] (p : Fin n → Point),
  polygon L n p → total p ≤ bound

def gold (L : ℝ) := 4*L
def wrong (L : ℝ) := 4*L + 1
def inset (L : ℝ) : Fin 4 → Point := ![(1,1), (L-1,1), (L-1,L-1), (1,L-1)]

set_option maxHeartbeats 1400000 in
theorem witness (L : ℝ) (h : 5 ≤ L) : polygon L 4 (inset L) := by
  have four : ∀ i : Fin 4, i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 := by decide
  have h1 : (1 : Fin 4) + 1 = 2 := by decide
  have h2 : (2 : Fin 4) + 1 = 3 := by decide
  have h3 : (3 : Fin 4) + 1 = 0 := by decide
  have a0 : inset L 0 = (1,1) := rfl
  have a1 : inset L 1 = (L-1,1) := rfl
  have a2 : inset L 2 = (L-1,L-1) := rfl
  have a3 : inset L 3 = (1,L-1) := rfl
  refine ⟨by decide, ?_, ?_⟩
  · intro i
    rcases four i with rfl|rfl|rfl|rfl <;> simp only [a0,a1,a2,a3] <;> exact ⟨by linarith, by linarith, by linarith, by linarith⟩
  · intro i j
    rcases four i with rfl|rfl|rfl|rfl <;> rcases four j with rfl|rfl|rfl|rfl <;>
      simp only [zero_add, h1, h2, h3] <;> intro hi hj <;> first
      | exact False.elim (hi rfl)
      | exact False.elim (hj rfl)
      | simp only [a0,a1,a2,a3,cross] <;> linarith only [sq_pos_of_ne_zero (show L-2 ≠ 0 by linarith)]

theorem computed (L : ℝ) : total (inset L) = 4*(L-2)^2 := by
  rw [total, Fin.sum_univ_four]
  change sq (1,1) (L-1,1) + sq (L-1,1) (L-1,L-1) +
      sq (L-1,L-1) (1,L-1) + sq (1,L-1) (1,1) = _
  simp only [sq]
  ring

theorem refutes (L : ℝ) (h : 5 ≤ L) : ¬ Spec L (gold L) := by
  intro hf
  have he := hf 4 (inset L) (witness L h)
  rw [computed, gold] at he
  nlinarith

theorem negative (L : ℝ) (h : 5 ≤ L) : ¬ Spec L (wrong L) := by
  intro hf
  have he := hf 4 (inset L) (witness L h)
  rw [computed, wrong] at he
  nlinarith

end
end P12
