import Mathlib.Tactic

namespace PutnamAxiom.Alt_P10_2018_A1

/-- Second formalization via divisor search on d = 3*a - 2018 dividing 2018^2 = 4072324 with d ≡ 1 (mod 3):
    since 2018 = 2 * 1009 and 1009 is prime, the positive divisors of 2018^2 are {1, 2, 4, 1009, 2018, 4036, 1018081, 2036162, 4072324},
    of which those ≡ 1 (mod 3) are {1, 4, 1009, 4036, 1018081, 4072324} — exactly 6 divisors! -/
def allDivCandidates : List ℕ := [1, 2, 4, 1009, 2018, 4036, 1018081, 2036162, 4072324]

def validMod3Divs : List ℕ :=
  allDivCandidates.filter (fun d => (2018 * 2018) % d == 0 && (d + 2018) % 3 == 0)

def pairsFromDivs : List (ℕ × ℕ) :=
  validMod3Divs.map (fun d => ((d + 2018) / 3, (2018 * 2018 / d + 2018) / 3))

theorem alt_accepts_gold :
    pairsFromDivs.length = 6 ∧
    (pairsFromDivs.map Prod.fst).sum = (pairsFromDivs.map Prod.snd).sum ∧
    (pairsFromDivs.map Prod.fst).sum = 1702521 := by
  decide

theorem alt_witness : (1358114, 673) ∈ pairsFromDivs := by decide

theorem alt_rejects_wrong : (pairsFromDivs.map Prod.fst).sum ≠ 344407 := by decide

end PutnamAxiom.Alt_P10_2018_A1
