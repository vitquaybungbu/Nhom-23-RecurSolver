import Mathlib
import Recursolver.LinearUniqueness

namespace Case041

def candidate (t : Nat) : ℚ := (((-13 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-5 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (-2 : ℚ) * a (n + 1) + (3 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (-2 : ℚ) * candidate (n + 1) + (3 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-9 : ℚ))
    (b1 : a 1 = (1 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  apply RecurSolver.window_unique (k := 2) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    rw [ha n, candidate_step n, h0, h1]

end Case041
