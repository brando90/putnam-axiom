import Mathlib

namespace PA

-- @@core
abbrev Dom : Prop := True

noncomputable abbrev answer : ℤ → Polynomial ℤ :=
  fun m =>
    Finset.sum (Finset.range ((m - 1).toNat / 2 + 1))
      (fun j => (Polynomial.X : Polynomial ℤ) ^ (2 * j))

theorem statement (h : Dom) :
    ∀ (n m : ℤ), n = 2 * m → 1 < m → Odd m →
      let θ : ℂ := Complex.exp (2 * (Real.pi : ℂ) * Complex.I / (n : ℂ));
      Polynomial.eval₂ (Int.castRingHom ℂ) θ (answer m) = (1 - θ)⁻¹ := by sorry

-- @@inst_D1
example := statement (by trivial)

-- @@key_D1
-- Generated key `1 + \theta^2 + \theta^4 + \cdots + \theta^{2k}` cannot be written as a closed Lean term in the problem's input `r`: `k` is an unbound solution-internal variable (`q = 4k + 2`, i.e., `2k = r - 1`) not defined in the problem statement (where `k` instead denotes the generic degree in `a_k \theta^k + ... + a_0`).

-- @@inst_D2
example := statement (by trivial)

-- @@key_D2
-- Generated key `1 + \theta^2 + \theta^4 + \cdots + \theta^{2k}` cannot be written as a closed Lean term in the problem's input `b`: `k` is an unbound solution-internal variable (`l = 4k + 2`, i.e., `2k = b - 1`) not defined in the problem statement.

-- @@inst_D3
example := statement (by trivial)

-- @@key_D3
-- Generated key `1 + \theta^2 + \theta^4 + \cdots + \theta^{2k}` cannot be written as a closed Lean term in the problem's input `v`: `k` is an unbound solution-internal variable (`d = 4k + 2`, i.e., `2k = v - 1`) not defined in the problem statement.

-- @@inst_D4
example := statement (by trivial)

-- @@key_D4
-- Generated key `1 + \theta^2 + \theta^4 + \cdots + \theta^{2k}` cannot be written as a closed Lean term in the problem's input `r`: `k` is an unbound solution-internal variable (`w = 4k + 2`, i.e., `2k = r - 1`) not defined in the problem statement.

-- @@inst_D5
example := statement (by trivial)

-- @@key_D5
-- Generated key `1 + \theta^2 + \theta^4 + \cdots + \theta^{2k}` cannot be written as a closed Lean term in the problem's input `g`: `k` is an unbound solution-internal variable (`s = 4k + 2`, i.e., `2k = g - 1`) not defined in the problem statement.

-- @@inst_D6
example := statement (by trivial)

-- @@key_D6
-- Generated key `1 + \theta^2 + \theta^4 + \cdots + \theta^{2k}` cannot be written as a closed Lean term in the problem's input `l`: `k` is an unbound solution-internal variable (`t = 4k + 2`, i.e., `2k = l - 1`) not defined in the problem statement.

-- @@nonvac
theorem nonvacuity : ∃ (n m : ℤ), Dom ∧ n = 2 * m ∧ 1 < m ∧ Odd m :=
  ⟨6, 3, trivial, by norm_num, by norm_num, ⟨1, by norm_num⟩⟩

end PA
