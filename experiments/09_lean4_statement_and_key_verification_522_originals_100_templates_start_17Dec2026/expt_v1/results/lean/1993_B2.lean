import Mathlib

open Classical

namespace PA

-- @@core

/-- `AForce m a b s`: with `A` to move, `A` holding the cards `a`, `B` holding the cards `b`,
and the running total of discarded numbers equal to `s`, player `A` can force a win
(the game ends when the total is divisible by `m = 2n+1`; the last discarder wins). -/
inductive AForce (m : ℕ) : Finset ℕ → Finset ℕ → ℕ → Prop
  | winNow {a b : Finset ℕ} {s x : ℕ} (hx : x ∈ a) (hdiv : (s + x) % m = 0) :
      AForce m a b s
  | move {a b : Finset ℕ} {s x : ℕ} (hx : x ∈ a) (hnd : (s + x) % m ≠ 0) (hb : b.Nonempty)
      (hsafe : ∀ y ∈ b, (s + x + y) % m ≠ 0)
      (hcont : ∀ y ∈ b, AForce m (a.erase x) (b.erase y) (s + x + y)) :
      AForce m a b s

noncomputable abbrev answer : ℚ := 0

/-- Deals are the `n`-element subsets `a` of `{1,…,2n}` (A's hand), all equally likely;
B gets the complement. The probability that A wins under optimal play is the fraction
of deals in which A has a winning strategy. -/
theorem statement (n : ℕ) (hn : 0 < n) :
    ((((Finset.Icc 1 (2 * n)).powersetCard n).filter
        (fun a => AForce (2 * n + 1) a (Finset.Icc 1 (2 * n) \ a) 0)).card : ℚ) /
      ((2 * n).choose n : ℚ) = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := ⟨1, by norm_num⟩

end PA
