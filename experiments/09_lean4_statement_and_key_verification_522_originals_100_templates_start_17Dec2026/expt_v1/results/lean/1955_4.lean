import Mathlib

namespace PA

-- @@core

abbrev Point := ℝ × ℝ

abbrev Chord (n : ℕ) := {e : Fin n × Fin n // e.1 < e.2}

def onCircle {n : ℕ} (center : Point) (radius : ℝ)
    (p : Fin n → Point) : Prop :=
  ∀ i, ((p i).1 - center.1) ^ 2 +
    ((p i).2 - center.2) ^ 2 = radius ^ 2

def onChord {n : ℕ} (p : Fin n → Point)
    (e : Chord n) (q : Point) : Prop :=
  ∃ t : ℝ, 0 < t ∧ t < 1 ∧
    q.1 = (1 - t) * (p e.val.1).1 + t * (p e.val.2).1 ∧
    q.2 = (1 - t) * (p e.val.1).2 + t * (p e.val.2).2

def noTriple {n : ℕ} (p : Fin n → Point) : Prop :=
  ∀ (q : Point) (a b c : Chord n),
    onChord p a q → onChord p b q → onChord p c q →
    a = b ∨ a = c ∨ b = c

def intersections {n : ℕ} (p : Fin n → Point) : Set Point :=
  {q | ∃ a b : Chord n,
    a ≠ b ∧ onChord p a q ∧ onChord p b q}

noncomputable abbrev answer : ℕ → ℕ := fun n => n.choose 4

theorem statement
    (n : ℕ) (center : Point) (radius : ℝ) (p : Fin n → Point)
    (hr : 0 < radius)
    (hp : Function.Injective p)
    (hc : onCircle center radius p)
    (ht : noTriple p) :
    (intersections p).Finite ∧
      (intersections p).ncard = answer n := by
  sorry

-- @@nonvac

theorem nonvacuity :
    ∃ (n : ℕ) (center : Point) (radius : ℝ) (p : Fin n → Point),
      0 < radius ∧ Function.Injective p ∧
      onCircle center radius p ∧ noTriple p := by
  refine ⟨1, (0, 0), 1, (fun _ => (1, 0)), ?_, ?_, ?_, ?_⟩
  · norm_num
  · intro i j _
    exact Subsingleton.elim i j
  · intro i
    norm_num
  · intro q a b c ha hb hc
    have h : a.val.1 = a.val.2 := Subsingleton.elim _ _
    exact False.elim ((ne_of_lt a.property) h)

end PA
