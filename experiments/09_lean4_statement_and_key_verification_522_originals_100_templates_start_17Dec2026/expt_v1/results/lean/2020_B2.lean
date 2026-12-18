import Mathlib

namespace PA

-- @@core
/-- Holes are numbered `0, …, n-1` (left to right); a position is the set of occupied holes.
A legal move takes a peg at hole `a` to a vacant hole `b` further right. -/
def Move (n : ℕ) (s t : Finset ℕ) : Prop :=
  ∃ a ∈ s, ∃ b, a < b ∧ b < n ∧ b ∉ s ∧ t = insert b (s.erase a)

mutual
  /-- The player to move from `s` has a winning strategy. -/
  inductive Win (n : ℕ) : Finset ℕ → Prop
    | intro (s t : Finset ℕ) : Move n s t → Lose n t → Win n s
  /-- The player to move from `s` loses against best play (every move leads to a win for the opponent;
  in particular, a player with no legal move loses). -/
  inductive Lose (n : ℕ) : Finset ℕ → Prop
    | intro (s : Finset ℕ) : (∀ t, Move n s t → Win n t) → Lose n s
end

/-- Alice (first player) wins the `(n,k)`-game starting with pegs in the `k` leftmost holes. -/
def AliceWins (n k : ℕ) : Prop := Win n (Finset.range k)

noncomputable abbrev answer : ℕ := 3

/-- The set of pairs `(n, k)` with `1 ≤ k < n` for which Alice wins has a componentwise minimum
`(n₀, k₀)`, and `n₀ + k₀ = answer`. -/
theorem statement :
    ∃ n₀ k₀ : ℕ, (1 ≤ k₀ ∧ k₀ < n₀ ∧ AliceWins n₀ k₀) ∧
      (∀ n k : ℕ, 1 ≤ k → k < n → AliceWins n k → n₀ ≤ n ∧ k₀ ≤ k) ∧
      n₀ + k₀ = answer := by
  sorry

-- @@nonvac
example : True := trivial

/-- Sanity check (not required): `(2,1)` is a winning game for Alice. -/
theorem nonvacuity : 1 ≤ 1 ∧ 1 < 2 ∧ AliceWins 2 1 := by
  refine ⟨le_rfl, by norm_num, ?_⟩
  refine Win.intro _ {1} ⟨0, by simp, 1, by norm_num, by norm_num, by simp, by decide⟩ ?_
  refine Lose.intro _ fun t ⟨a, ha, b, hab, hb, _, _⟩ => ?_
  simp at ha; omega

end PA
