import Mathlib

open Classical

namespace PA

-- @@core
/-- Number of unordered pairs of points of `S` at distance exactly `1`
(ordered off-diagonal pairs counted, then halved; the count is even since `dist` is symmetric). -/
noncomputable def unitPairs (S : Finset (EuclideanSpace ℝ (Fin 2))) : ℕ :=
  (S.offDiag.filter (fun x => dist x.1 x.2 = 1)).card / 2

noncomputable abbrev answer : ℕ → ℕ := fun n => n

theorem statement (n : ℕ) (hn : 3 ≤ n) :
    IsGreatest
      {k : ℕ | ∃ S : Finset (EuclideanSpace ℝ (Fin 2)),
        S.card = n ∧
        (∀ p ∈ S, ∀ q ∈ S, dist p q ≤ 1) ∧
        (∃ p ∈ S, ∃ q ∈ S, dist p q = 1) ∧
        k = unitPairs S}
      (answer n) := by sorry

-- @@nonvac
/-- The statement's only hypothesis is `3 ≤ n`; additionally we exhibit an admissible
configuration (three collinear points `0, 1/2, 1` on the x-axis) so the set in the
statement is nonempty for `n = 3`. -/
theorem nonvacuity : ∃ n : ℕ, 3 ≤ n ∧
    ∃ S : Finset (EuclideanSpace ℝ (Fin 2)), S.card = n ∧
      (∀ p ∈ S, ∀ q ∈ S, dist p q ≤ 1) ∧ (∃ p ∈ S, ∃ q ∈ S, dist p q = 1) := by
  let f : ℝ → EuclideanSpace ℝ (Fin 2) := fun a => (EuclideanSpace.equiv (Fin 2) ℝ).symm ![a, 0]
  have hd : ∀ a b : ℝ, dist (f a) (f b) = |a - b| := by
    intro a b
    rw [EuclideanSpace.dist_eq]
    simp [f, Fin.sum_univ_two, Real.dist_eq]
    exact Real.sqrt_sq_eq_abs _
  have hinj : ∀ a b : ℝ, f a = f b → a = b := by
    intro a b h
    have := hd a b
    rw [h, dist_self] at this
    linarith [abs_eq_zero.mp this.symm, sub_eq_zero.mp (abs_eq_zero.mp this.symm)]
  refine ⟨3, le_refl 3, {f 0, f (1/2), f 1}, ?_, ?_, ⟨f 0, by simp, f 1, by simp, ?_⟩⟩
  · rw [Finset.card_insert_of_notMem, Finset.card_pair]
    · intro h; have := hinj _ _ h; norm_num at this
    · simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
      constructor
      · intro h; have := hinj _ _ h; norm_num at this
      · intro h; have := hinj _ _ h; norm_num at this
  · intro p hp q hq
    simp only [Finset.mem_insert, Finset.mem_singleton] at hp hq
    rcases hp with rfl | rfl | rfl <;> rcases hq with rfl | rfl | rfl <;>
      rw [hd] <;> norm_num [abs_le]
  · rw [hd]; norm_num

end PA
