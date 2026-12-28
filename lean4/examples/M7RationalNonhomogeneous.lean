import Mathlib

namespace RecurSolverRequest

def candidate (t : Nat) : ℚ := ((-2 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * ((1 : ℚ) / 2)^((t + 0))) + ((2 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := ((1 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0)))

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 1) = ((1 : ℚ) / 2) * a n + forcing (n + 1)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 1) = ((1 : ℚ) / 2) * candidate n + forcing (n + 1)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (0 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (0 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have block : ∀ n : Nat, a n = candidate n := by
    intro n
    induction n with
    | zero => exact e0
    | succ n ih =>
      have h0 := ih
      have hk : a (n + 1) = candidate (n + 1) := by
        rw [ha n, candidate_step n, h0]
      exact hk
  intro n
  exact block n

end RecurSolverRequest
