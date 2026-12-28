import Mathlib
import Recursolver.LinearUniqueness

namespace RecurSolverRequest

def seed0 : ℚ × ℚ :=
  let s0 : ℚ := 2
  let s1 : ℚ := (1 : ℚ)
  (s0, s1)

def advance0 (v : ℚ × ℚ) : ℚ × ℚ :=
  ((v).2, (1 : ℚ) * (v).1 + (1 : ℚ) * (v).2)

def powerSums0 : Nat → ℚ × ℚ
  | 0 => seed0
  | n+1 => advance0 (powerSums0 n)

theorem powerSums0_shift_2 (n : Nat) : powerSums0 (n + 2) = advance0 (advance0 (powerSums0 n)) := rfl

theorem powerSums0_shift_1 (n : Nat) : powerSums0 (n + 1) = advance0 (powerSums0 n) := rfl

def candidate (t : Nat) : ℚ := (((-1 : ℚ) / 5) * (t : ℚ)^0 * (powerSums0 t).1) + (((2 : ℚ) / 5) * (t : ℚ)^0 * (powerSums0 t).2) + (0 : ℚ)
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (1 : ℚ) * a (n + 1) + (1 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (1 : ℚ) * candidate (n + 1) + (1 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, powerSums0_shift_2, powerSums0_shift_1, advance0, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (0 : ℚ) := by
  norm_num [candidate, seed0, advance0, powerSums0]

theorem candidate_initial_1 : candidate 1 = (1 : ℚ) := by
  norm_num [candidate, seed0, advance0, powerSums0]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (0 : ℚ))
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

end RecurSolverRequest
