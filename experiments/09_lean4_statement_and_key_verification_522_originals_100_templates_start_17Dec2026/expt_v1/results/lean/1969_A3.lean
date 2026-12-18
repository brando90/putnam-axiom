import Mathlib

open Classical

namespace PA

-- @@core

/-- Number of triangles: `n + 2m - 2`. -/
noncomputable abbrev answer (n m : ℕ) : ℕ := n + 2 * m - 2

/-- The closed segment between two points of the plane. -/
def seg (x y : ℝ × ℝ) : Set (ℝ × ℝ) := segment ℝ x y

/-- A triple of non-collinear points. -/
def NondegTri (t : Finset (ℝ × ℝ)) : Prop :=
  ∃ a b c : ℝ × ℝ, t = {a, b, c} ∧
    (b.1 - a.1) * (c.2 - a.2) - (b.2 - a.2) * (c.1 - a.1) ≠ 0

theorem statement (n m : ℕ) (hn : 3 ≤ n)
    (p : Fin n → ℝ × ℝ) (q : Fin m → ℝ × ℝ)
    -- the n + m points are distinct
    (hinj : Function.Injective (Sum.elim p q))
    -- P is a non-self-intersecting closed polygon with sides [P_i, P_{i+1}] (indices mod n):
    -- two different sides meet at most in a common endpoint
    (hsimple : ∀ i j : Fin n, i ≠ j →
      seg (p i) (p (finRotate n i)) ∩ seg (p j) (p (finRotate n j)) ⊆
        ({p i, p (finRotate n i)} : Set (ℝ × ℝ)) ∩ {p j, p (finRotate n j)})
    (T : Finset (Finset (ℝ × ℝ)))
    -- (i) every member of T is a genuine triangle
    (htri : ∀ t ∈ T, NondegTri t)
    -- (ii) two different triangles meet in the hull of their common vertices,
    -- i.e. in nothing, a common vertex, or exactly a common side
    (hinter : ∀ t ∈ T, ∀ t' ∈ T, t ≠ t' →
      convexHull ℝ (t : Set (ℝ × ℝ)) ∩ convexHull ℝ (t' : Set (ℝ × ℝ)) =
        convexHull ℝ ((t ∩ t' : Finset (ℝ × ℝ)) : Set (ℝ × ℝ)))
    -- (iii) the vertex set of T is exactly {P_1, …, P_n, Q_1, …, Q_m}
    (hvert : ∀ x : ℝ × ℝ, (∃ t ∈ T, x ∈ t) ↔ x ∈ Set.range (Sum.elim p q))
    -- the triangles tile the polygon: the edges lying on exactly one triangle
    -- are exactly the sides of P (so the union of T is the region bounded by P)
    (hbdry : ∀ e : Finset (ℝ × ℝ), e.card = 2 →
      ((T.filter (fun t => e ⊆ t)).card = 1 ↔ ∃ i : Fin n, e = {p i, p (finRotate n i)}))
    -- the Q_j are interior to the polygon region (the union of the triangles)
    (hQ : ∀ j : Fin m, q j ∈ interior (⋃ t ∈ T, convexHull ℝ (t : Set (ℝ × ℝ)))) :
    T.card = answer n m := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ (n m : ℕ) (_ : 3 ≤ n) (p : Fin n → ℝ × ℝ) (q : Fin m → ℝ × ℝ)
    (_ : Function.Injective (Sum.elim p q))
    (_ : ∀ i j : Fin n, i ≠ j →
      seg (p i) (p (finRotate n i)) ∩ seg (p j) (p (finRotate n j)) ⊆
        ({p i, p (finRotate n i)} : Set (ℝ × ℝ)) ∩ {p j, p (finRotate n j)})
    (T : Finset (Finset (ℝ × ℝ)))
    (_ : ∀ t ∈ T, NondegTri t)
    (_ : ∀ t ∈ T, ∀ t' ∈ T, t ≠ t' →
      convexHull ℝ (t : Set (ℝ × ℝ)) ∩ convexHull ℝ (t' : Set (ℝ × ℝ)) =
        convexHull ℝ ((t ∩ t' : Finset (ℝ × ℝ)) : Set (ℝ × ℝ)))
    (_ : ∀ x : ℝ × ℝ, (∃ t ∈ T, x ∈ t) ↔ x ∈ Set.range (Sum.elim p q))
    (_ : ∀ e : Finset (ℝ × ℝ), e.card = 2 →
      ((T.filter (fun t => e ⊆ t)).card = 1 ↔ ∃ i : Fin n, e = {p i, p (finRotate n i)})),
    ∀ j : Fin m, q j ∈ interior (⋃ t ∈ T, convexHull ℝ (t : Set (ℝ × ℝ))) := by
  have hab : ((0:ℝ), (0:ℝ)) ≠ (1, 0) := by simp [Prod.ext_iff]
  have hbc : ((1:ℝ), (0:ℝ)) ≠ (0, 1) := by simp [Prod.ext_iff]
  have hca : ((0:ℝ), (1:ℝ)) ≠ (0, 0) := by simp [Prod.ext_iff]
  refine ⟨3, 0, le_rfl, ![(0, 0), (1, 0), (0, 1)], Fin.elim0, ?_, ?_,
    {{(0, 0), (1, 0), (0, 1)}}, ?_, ?_, ?_, ?_, fun j => Fin.elim0 j⟩
  · rintro (i | i) (j | j) h
    · fin_cases i <;> fin_cases j <;> simp_all [Prod.ext_iff]
    · exact Fin.elim0 j
    · exact Fin.elim0 i
    · exact Fin.elim0 i
  · intro i j hij x hx
    obtain ⟨⟨a1, b1, ha1, hb1, hs1, h1⟩, ⟨a2, b2, ha2, hb2, hs2, h2⟩⟩ := hx
    fin_cases i <;> fin_cases j <;> simp at hij <;>
      simp [finRotate_succ_apply, Prod.ext_iff] at h1 h2 ⊢ <;>
      obtain ⟨e1, e2⟩ := h1 <;> obtain ⟨f1, f2⟩ := h2 <;>
      refine ⟨?_, ?_⟩ <;>
      first | (left; constructor <;> linarith) | (right; constructor <;> linarith)
  · intro t ht
    simp only [Finset.mem_singleton] at ht
    subst ht
    exact ⟨(0, 0), (1, 0), (0, 1), rfl, by norm_num⟩
  · intro t ht t' ht' hne
    simp only [Finset.mem_singleton] at ht ht'
    exact absurd (ht.trans ht'.symm) hne
  · intro x
    simp [Set.Sum.elim_range]
    tauto
  · intro e he
    obtain ⟨x, y, hxy, rfl⟩ := Finset.card_eq_two.mp he
    rw [Finset.filter_singleton]
    constructor
    · intro h
      split_ifs at h with hs
      · have hx : x ∈ ({(0, 0), (1, 0), (0, 1)} : Finset (ℝ × ℝ)) := hs (by simp)
        have hy : y ∈ ({(0, 0), (1, 0), (0, 1)} : Finset (ℝ × ℝ)) := hs (by simp)
        simp only [Finset.mem_insert, Finset.mem_singleton] at hx hy
        rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
          first
          | exact absurd rfl hxy
          | (refine ⟨0, ?_⟩; simp [finRotate_succ_apply]; done)
          | (refine ⟨1, ?_⟩; simp [finRotate_succ_apply]; done)
          | (refine ⟨2, ?_⟩; simp [finRotate_succ_apply]; done)
          | (refine ⟨0, ?_⟩; simp [finRotate_succ_apply, Finset.pair_comm]; done)
          | (refine ⟨1, ?_⟩; simp [finRotate_succ_apply, Finset.pair_comm]; done)
          | (refine ⟨2, ?_⟩; simp [finRotate_succ_apply, Finset.pair_comm]; done)
      · simp at h
    · rintro ⟨i, hi⟩
      rw [if_pos]
      · simp
      · rw [hi]
        fin_cases i <;> simp [finRotate_succ_apply, Finset.insert_subset_iff]

end PA
