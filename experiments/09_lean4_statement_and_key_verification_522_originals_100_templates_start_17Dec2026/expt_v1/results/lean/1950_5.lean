import Mathlib
open Filter

namespace PA

-- @@core
/-- The limit of `D^m(63)` is `+∞`, encoded in `EReal` as `⊤`. -/
noncomputable abbrev answer : EReal := ⊤

theorem statement (D : ℕ → ℕ)
    (h1 : D 1 = 0)
    (hp : ∀ p : ℕ, p.Prime → D p = 1)
    (hmul : ∀ u v : ℕ, 0 < u → 0 < v → D (u * v) = u * D v + v * D u) :
    Tendsto (fun m : ℕ => ((D^[m] 63 : ℕ) : EReal)) atTop (nhds answer) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ D : ℕ → ℕ, D 1 = 0 ∧ (∀ p : ℕ, p.Prime → D p = 1) ∧
    (∀ u v : ℕ, 0 < u → 0 < v → D (u * v) = u * D v + v * D u) := by
  refine ⟨fun n => n.factorization.sum (fun p k => k * (n / p)), ?_, ?_, ?_⟩
  · simp
  · intro p hp
    simp [hp.factorization, Finsupp.sum_single_index, Nat.div_self hp.pos]
  · intro u v hu hv
    simp only
    rw [Nat.factorization_mul hu.ne' hv.ne']
    rw [Finsupp.sum_add_index' (by intro; simp) (by intro p a b; ring)]
    have e1 : (u.factorization.sum fun p k => k * (u * v / p)) =
        v * (u.factorization.sum fun p k => k * (u / p)) := by
      rw [Finsupp.mul_sum]
      apply Finsupp.sum_congr
      intro p hpm
      have hpd : p ∣ u := Nat.dvd_of_mem_primeFactors (by simpa using hpm)
      rw [mul_comm u v, Nat.mul_div_assoc v hpd]; ring
    have e2 : (v.factorization.sum fun p k => k * (u * v / p)) =
        u * (v.factorization.sum fun p k => k * (v / p)) := by
      rw [Finsupp.mul_sum]
      apply Finsupp.sum_congr
      intro p hpm
      have hpd : p ∣ v := Nat.dvd_of_mem_primeFactors (by simpa using hpm)
      rw [Nat.mul_div_assoc u hpd]; ring
    rw [e1, e2]; ring

end PA
