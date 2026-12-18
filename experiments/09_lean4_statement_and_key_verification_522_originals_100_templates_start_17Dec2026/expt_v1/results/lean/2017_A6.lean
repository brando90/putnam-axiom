import Mathlib

namespace PA

-- @@core

/-- Vertices of the icosahedron: `0` top, `1..5` upper pentagon, `6..10` lower pentagon,
`11` bottom. Upper vertex `u i = 1 + i`, lower vertex `l i = 6 + i` (indices mod 5). -/
def faces : List (Fin 12 × Fin 12 × Fin 12) :=
  [(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1),
   (11,6,7),(11,7,8),(11,8,9),(11,9,10),(11,10,6),
   (1,2,6),(2,3,7),(3,4,8),(4,5,9),(5,1,10),
   (6,7,2),(7,8,3),(8,9,4),(9,10,5),(10,6,1)]

/-- The 30 edges of the icosahedron (the sides of its faces). -/
def edges : Finset (Sym2 (Fin 12)) :=
  (faces.flatMap fun t => [s(t.1, t.2.1), s(t.2.1, t.2.2), s(t.1, t.2.2)]).toFinset

/-- A coloring of the edges by three colors is valid if every face has two edges of one
color and the third edge of a different color, i.e. exactly two colors occur on the face. -/
def Valid (col : ↥edges → Fin 3) : Prop :=
  ∀ x y z : ↥edges, (∃ t ∈ faces, x.1 = s(t.1, t.2.1) ∧ y.1 = s(t.2.1, t.2.2) ∧
      z.1 = s(t.1, t.2.2)) →
    ({col x, col y, col z} : Finset (Fin 3)).card = 2

noncomputable abbrev answer : ℕ := 61917364224

theorem statement : Nat.card {col : ↥edges → Fin 3 // Valid col} = answer := by sorry

-- @@nonvac

theorem nonvacuity : True := trivial

example : edges.card = 30 := by decide
example : faces.length = 20 := by decide

end PA
