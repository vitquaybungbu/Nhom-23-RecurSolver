import Mathlib
import Recursolver.LinearUniqueness

namespace Case001

def candidate (t : Nat) : ℚ := ((1 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 1) = (-4 : ℚ) * a n + forcing (n + 1)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 1) = (-4 : ℚ) * candidate n + forcing (n + 1)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (1 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  apply RecurSolver.window_unique (k := 1) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    rw [ha n, candidate_step n, h0]

end Case001

namespace Case002

def candidate (t : Nat) : ℚ := ((7 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 1) = (4 : ℚ) * a n + forcing (n + 1)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 1) = (4 : ℚ) * candidate n + forcing (n + 1)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (7 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (7 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  apply RecurSolver.window_unique (k := 1) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    rw [ha n, candidate_step n, h0]

end Case002

namespace Case003

def candidate (t : Nat) : ℚ := ((-2 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 1) = (-4 : ℚ) * a n + forcing (n + 1)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 1) = (-4 : ℚ) * candidate n + forcing (n + 1)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-2 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  apply RecurSolver.window_unique (k := 1) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    rw [ha n, candidate_step n, h0]

end Case003

namespace Case004

def candidate (t : Nat) : ℚ := ((8 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 1) = (5 : ℚ) * a n + forcing (n + 1)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 1) = (5 : ℚ) * candidate n + forcing (n + 1)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (8 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (8 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  apply RecurSolver.window_unique (k := 1) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    rw [ha n, candidate_step n, h0]

end Case004

namespace Case005

def candidate (t : Nat) : ℚ := ((9 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 1) = (2 : ℚ) * a n + forcing (n + 1)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 1) = (2 : ℚ) * candidate n + forcing (n + 1)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (9 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (9 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  apply RecurSolver.window_unique (k := 1) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    rw [ha n, candidate_step n, h0]

end Case005

namespace Case006

def candidate (t : Nat) : ℚ := ((6 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 1) = (4 : ℚ) * a n + forcing (n + 1)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 1) = (4 : ℚ) * candidate n + forcing (n + 1)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (6 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (6 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  apply RecurSolver.window_unique (k := 1) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    rw [ha n, candidate_step n, h0]

end Case006

namespace Case007

def candidate (t : Nat) : ℚ := ((5 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 1) = (5 : ℚ) * a n + forcing (n + 1)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 1) = (5 : ℚ) * candidate n + forcing (n + 1)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (5 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (5 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  apply RecurSolver.window_unique (k := 1) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    rw [ha n, candidate_step n, h0]

end Case007

namespace Case008

def candidate (t : Nat) : ℚ := ((-9 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 1) = (-2 : ℚ) * a n + forcing (n + 1)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 1) = (-2 : ℚ) * candidate n + forcing (n + 1)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-9 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-9 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  apply RecurSolver.window_unique (k := 1) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    rw [ha n, candidate_step n, h0]

end Case008

namespace Case009

def candidate (t : Nat) : ℚ := ((-7 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 1) = (5 : ℚ) * a n + forcing (n + 1)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 1) = (5 : ℚ) * candidate n + forcing (n + 1)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-7 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-7 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  apply RecurSolver.window_unique (k := 1) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    rw [ha n, candidate_step n, h0]

end Case009

namespace Case010

def candidate (t : Nat) : ℚ := ((5 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 1) = (-4 : ℚ) * a n + forcing (n + 1)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 1) = (-4 : ℚ) * candidate n + forcing (n + 1)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (5 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (5 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  apply RecurSolver.window_unique (k := 1) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    rw [ha n, candidate_step n, h0]

end Case010

namespace Case011

def candidate (t : Nat) : ℚ := (((1 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((3 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (-2 : ℚ) * a (n + 1) + (15 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (-2 : ℚ) * candidate (n + 1) + (15 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-3 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (1 : ℚ))
    (b1 : a 1 = (-3 : ℚ))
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

end Case011

namespace Case012

def candidate (t : Nat) : ℚ := (((4 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((2 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (1 : ℚ) * a (n + 1) + (2 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (1 : ℚ) * candidate (n + 1) + (2 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (2 : ℚ))
    (b1 : a 1 = (2 : ℚ))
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

end Case012

namespace Case013

def candidate (t : Nat) : ℚ := (((15 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-29 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (6 : ℚ) * a (n + 1) + (-8 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (6 : ℚ) * candidate (n + 1) + (-8 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-7 : ℚ))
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

end Case013

namespace Case014

def candidate (t : Nat) : ℚ := ((4 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + ((4 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (0 : ℚ) * a (n + 1) + (16 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (0 : ℚ) * candidate (n + 1) + (16 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (0 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (8 : ℚ))
    (b1 : a 1 = (0 : ℚ))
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

end Case014

namespace Case015

def candidate (t : Nat) : ℚ := ((1 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + ((-6 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (2 : ℚ) * a (n + 1) + (3 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (2 : ℚ) * candidate (n + 1) + (3 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (9 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-5 : ℚ))
    (b1 : a 1 = (9 : ℚ))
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

end Case015

namespace Case016

def candidate (t : Nat) : ℚ := ((3 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + ((-1 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (-6 : ℚ) * a (n + 1) + (-5 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (-6 : ℚ) * candidate (n + 1) + (-5 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (2 : ℚ))
    (b1 : a 1 = (2 : ℚ))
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

end Case016

namespace Case017

def candidate (t : Nat) : ℚ := ((17 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + ((-24 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (5 : ℚ) * a (n + 1) + (-6 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (5 : ℚ) * candidate (n + 1) + (-6 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (3 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-7 : ℚ))
    (b1 : a 1 = (3 : ℚ))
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

end Case017

namespace Case018

def candidate (t : Nat) : ℚ := ((-30 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + ((36 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (9 : ℚ) * a (n + 1) + (-20 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (9 : ℚ) * candidate (n + 1) + (-20 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-6 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (6 : ℚ))
    (b1 : a 1 = (-6 : ℚ))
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

end Case018

namespace Case019

def candidate (t : Nat) : ℚ := (((-9 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((21 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (6 : ℚ) * a (n + 1) + (-8 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (6 : ℚ) * candidate (n + 1) + (-8 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (3 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (6 : ℚ))
    (b1 : a 1 = (3 : ℚ))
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

end Case019

namespace Case020

def candidate (t : Nat) : ℚ := (((13 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((7 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (3 : ℚ) * a (n + 1) + (4 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (3 : ℚ) * candidate (n + 1) + (4 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (9 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (4 : ℚ))
    (b1 : a 1 = (9 : ℚ))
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

end Case020

namespace Case021

def candidate (t : Nat) : ℚ := ((-30 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + ((37 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (7 : ℚ) * a (n + 1) + (-12 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (7 : ℚ) * candidate (n + 1) + (-12 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-9 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (7 : ℚ))
    (b1 : a 1 = (-9 : ℚ))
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

end Case021

namespace Case022

def candidate (t : Nat) : ℚ := (((-18 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-17 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (3 : ℚ) * a (n + 1) + (10 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (3 : ℚ) * candidate (n + 1) + (10 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-8 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-5 : ℚ))
    (b1 : a 1 = (-8 : ℚ))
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

end Case022

namespace Case023

def candidate (t : Nat) : ℚ := (((11 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((5 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (0 : ℚ) * a (n + 1) + (16 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (0 : ℚ) * candidate (n + 1) + (16 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (6 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (4 : ℚ))
    (b1 : a 1 = (6 : ℚ))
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

end Case023

namespace Case024

def candidate (t : Nat) : ℚ := ((-2 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (0 : ℚ) * a (n + 1) + (9 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (0 : ℚ) * candidate (n + 1) + (9 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-6 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-2 : ℚ))
    (b1 : a 1 = (-6 : ℚ))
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

end Case024

namespace Case025

def candidate (t : Nat) : ℚ := (((-25 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((41 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (8 : ℚ) * a (n + 1) + (-15 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (8 : ℚ) * candidate (n + 1) + (-15 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (8 : ℚ))
    (b1 : a 1 = (-1 : ℚ))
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

end Case025

namespace Case026

def candidate (t : Nat) : ℚ := ((4 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + ((-4 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (6 : ℚ) * a (n + 1) + (-8 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (6 : ℚ) * candidate (n + 1) + (-8 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (0 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (8 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (0 : ℚ))
    (b1 : a 1 = (8 : ℚ))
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

end Case026

namespace Case027

def candidate (t : Nat) : ℚ := ((-5 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + ((8 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (7 : ℚ) * a (n + 1) + (-12 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (7 : ℚ) * candidate (n + 1) + (-12 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (3 : ℚ))
    (b1 : a 1 = (4 : ℚ))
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

end Case027

namespace Case028

def candidate (t : Nat) : ℚ := ((-11 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + ((10 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (-3 : ℚ) * a (n + 1) + (-2 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (-3 : ℚ) * candidate (n + 1) + (-2 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-9 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-1 : ℚ))
    (b1 : a 1 = (-9 : ℚ))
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

end Case028

namespace Case029

def candidate (t : Nat) : ℚ := ((16 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0))) + ((-11 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (-8 : ℚ) * a (n + 1) + (-15 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (-8 : ℚ) * candidate (n + 1) + (-15 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (7 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (5 : ℚ))
    (b1 : a 1 = (7 : ℚ))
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

end Case029

namespace Case030

def candidate (t : Nat) : ℚ := ((1 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + ((-4 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (4 : ℚ) * a (n + 1) + (-3 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (4 : ℚ) * candidate (n + 1) + (-3 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-3 : ℚ))
    (b1 : a 1 = (-1 : ℚ))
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

end Case030

namespace Case031

def candidate (t : Nat) : ℚ := (((-15 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((29 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (8 : ℚ) * a (n + 1) + (-15 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (8 : ℚ) * candidate (n + 1) + (-15 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (6 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (7 : ℚ))
    (b1 : a 1 = (6 : ℚ))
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

end Case031

namespace Case032

def candidate (t : Nat) : ℚ := ((8 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + ((-16 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (6 : ℚ) * a (n + 1) + (-8 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (6 : ℚ) * candidate (n + 1) + (-8 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (0 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-8 : ℚ))
    (b1 : a 1 = (0 : ℚ))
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

end Case032

namespace Case033

def candidate (t : Nat) : ℚ := (((11 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((-23 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (4 : ℚ) * a (n + 1) + (-3 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (4 : ℚ) * candidate (n + 1) + (-3 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (5 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-6 : ℚ))
    (b1 : a 1 = (5 : ℚ))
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

end Case033

namespace Case034

def candidate (t : Nat) : ℚ := (((1 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((24 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (3 : ℚ) * a (n + 1) + (4 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (3 : ℚ) * candidate (n + 1) + (4 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (5 : ℚ))
    (b1 : a 1 = (-4 : ℚ))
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

end Case034

namespace Case035

def candidate (t : Nat) : ℚ := ((13 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + ((-20 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (5 : ℚ) * a (n + 1) + (-6 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (5 : ℚ) * candidate (n + 1) + (-6 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-7 : ℚ))
    (b1 : a 1 = (-1 : ℚ))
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

end Case035

namespace Case036

def candidate (t : Nat) : ℚ := (((3 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((-15 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (4 : ℚ) * a (n + 1) + (-3 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (4 : ℚ) * candidate (n + 1) + (-3 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-3 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-6 : ℚ))
    (b1 : a 1 = (-3 : ℚ))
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

end Case036

namespace Case037

def candidate (t : Nat) : ℚ := (((6 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((19 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (-1 : ℚ) * a (n + 1) + (6 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (-1 : ℚ) * candidate (n + 1) + (6 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-9 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (5 : ℚ))
    (b1 : a 1 = (-9 : ℚ))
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

end Case037

namespace Case038

def candidate (t : Nat) : ℚ := ((34 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0))) + ((-29 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (-9 : ℚ) * a (n + 1) + (-20 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (-9 : ℚ) * candidate (n + 1) + (-20 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (9 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (5 : ℚ))
    (b1 : a 1 = (9 : ℚ))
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

end Case038

namespace Case039

def candidate (t : Nat) : ℚ := (((-7 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-5 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (0 : ℚ) * a (n + 1) + (16 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (0 : ℚ) * candidate (n + 1) + (16 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-3 : ℚ))
    (b1 : a 1 = (-2 : ℚ))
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

end Case039

namespace Case040

def candidate (t : Nat) : ℚ := ((39 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0))) + ((-31 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (-9 : ℚ) * a (n + 1) + (-20 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (-9 : ℚ) * candidate (n + 1) + (-20 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (8 : ℚ))
    (b1 : a 1 = (-1 : ℚ))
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

end Case040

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

namespace Case042

def candidate (t : Nat) : ℚ := (((23 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-33 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (8 : ℚ) * a (n + 1) + (-15 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (8 : ℚ) * candidate (n + 1) + (-15 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (8 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-5 : ℚ))
    (b1 : a 1 = (8 : ℚ))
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

end Case042

namespace Case043

def candidate (t : Nat) : ℚ := (((13 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((32 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (1 : ℚ) * a (n + 1) + (6 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (1 : ℚ) * candidate (n + 1) + (6 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-5 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (9 : ℚ))
    (b1 : a 1 = (-5 : ℚ))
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

end Case043

namespace Case044

def candidate (t : Nat) : ℚ := ((-7 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + ((7 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (9 : ℚ) * a (n + 1) + (-20 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (9 : ℚ) * candidate (n + 1) + (-20 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (0 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-7 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (0 : ℚ))
    (b1 : a 1 = (-7 : ℚ))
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

end Case044

namespace Case045

def candidate (t : Nat) : ℚ := (((-6 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((-19 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (-1 : ℚ) * a (n + 1) + (6 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (-1 : ℚ) * candidate (n + 1) + (6 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (9 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-5 : ℚ))
    (b1 : a 1 = (9 : ℚ))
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

end Case045

namespace Case046

def candidate (t : Nat) : ℚ := (((7 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((13 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (3 : ℚ) * a (n + 1) + (4 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (3 : ℚ) * candidate (n + 1) + (4 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (3 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (4 : ℚ))
    (b1 : a 1 = (3 : ℚ))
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

end Case046

namespace Case047

def candidate (t : Nat) : ℚ := (((-6 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-15 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (1 : ℚ) * a (n + 1) + (12 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (1 : ℚ) * candidate (n + 1) + (12 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (3 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-3 : ℚ))
    (b1 : a 1 = (3 : ℚ))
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

end Case047

namespace Case048

def candidate (t : Nat) : ℚ := ((8 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0))) + ((-5 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (-9 : ℚ) * a (n + 1) + (-20 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (-9 : ℚ) * candidate (n + 1) + (-20 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-7 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (3 : ℚ))
    (b1 : a 1 = (-7 : ℚ))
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

end Case048

namespace Case049

def candidate (t : Nat) : ℚ := (((1 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((11 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (-4 : ℚ) * a (n + 1) + (5 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (-4 : ℚ) * candidate (n + 1) + (5 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-9 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (2 : ℚ))
    (b1 : a 1 = (-9 : ℚ))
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

end Case049

namespace Case050

def candidate (t : Nat) : ℚ := (((31 : ℚ) / 9) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((23 : ℚ) / 9) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (-1 : ℚ) * a (n + 1) + (20 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (-1 : ℚ) * candidate (n + 1) + (20 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (6 : ℚ))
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

end Case050

namespace Case051

def candidate (t : Nat) : ℚ := (((-5 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((9 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (2 : ℚ) * a (n + 1) + (3 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (2 : ℚ) * candidate (n + 1) + (3 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-6 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (1 : ℚ))
    (b1 : a 1 = (-6 : ℚ))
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

end Case051

namespace Case052

def candidate (t : Nat) : ℚ := (((-31 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((49 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (8 : ℚ) * a (n + 1) + (-15 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (8 : ℚ) * candidate (n + 1) + (-15 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (9 : ℚ))
    (b1 : a 1 = (-4 : ℚ))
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

end Case052

namespace Case053

def candidate (t : Nat) : ℚ := (((-5 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-16 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (1 : ℚ) * a (n + 1) + (12 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (1 : ℚ) * candidate (n + 1) + (12 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-3 : ℚ))
    (b1 : a 1 = (4 : ℚ))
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

end Case053

namespace Case054

def candidate (t : Nat) : ℚ := (((-7 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((27 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (6 : ℚ) * a (n + 1) + (-5 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (6 : ℚ) * candidate (n + 1) + (-5 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (5 : ℚ))
    (b1 : a 1 = (-2 : ℚ))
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

end Case054

namespace Case055

def candidate (t : Nat) : ℚ := (((1 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((5 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 2) = (0 : ℚ) * a (n + 1) + (16 : ℚ) * a n + forcing (n + 2)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 2) = (0 : ℚ) * candidate (n + 1) + (16 : ℚ) * candidate n + forcing (n + 2)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-8 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (3 : ℚ))
    (b1 : a 1 = (-8 : ℚ))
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

end Case055

namespace Case056

def candidate (t : Nat) : ℚ := (((61 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0))) + (((-29 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0))) + (((13 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-10 : ℚ) * a (n + 2) + (-31 : ℚ) * a (n + 1) + (-30 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-10 : ℚ) * candidate (n + 2) + (-31 : ℚ) * candidate (n + 1) + (-30 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (5 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (8 : ℚ))
    (b1 : a 1 = (-8 : ℚ))
    (b2 : a 2 = (5 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case056

namespace Case057

def candidate (t : Nat) : ℚ := (((-1 : ℚ) / 10) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((-86 : ℚ) / 15) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0))) + (((5 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-4 : ℚ) * a (n + 2) + (11 : ℚ) * a (n + 1) + (30 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-4 : ℚ) * candidate (n + 2) + (11 : ℚ) * candidate (n + 1) + (30 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-3 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-5 : ℚ))
    (b1 : a 1 = (7 : ℚ))
    (b2 : a 2 = (-3 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case057

namespace Case058

def candidate (t : Nat) : ℚ := (((11 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-53 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-27 : ℚ) / 14) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (6 : ℚ) * a (n + 2) + (7 : ℚ) * a (n + 1) + (-60 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (6 : ℚ) * candidate (n + 2) + (7 : ℚ) * candidate (n + 1) + (-60 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-4 : ℚ))
    (b1 : a 1 = (3 : ℚ))
    (b2 : a 2 = (-1 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case058

namespace Case059

def candidate (t : Nat) : ℚ := (((-74 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((91 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-167 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (11 : ℚ) * a (n + 2) + (-38 : ℚ) * a (n + 1) + (40 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (11 : ℚ) * candidate (n + 2) + (-38 : ℚ) * candidate (n + 1) + (40 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (0 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-7 : ℚ))
    (b1 : a 1 = (3 : ℚ))
    (b2 : a 2 = (0 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case059

namespace Case060

def candidate (t : Nat) : ℚ := (((19 : ℚ) / 32) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-11 : ℚ) / 16) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-29 : ℚ) / 32) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (3 : ℚ) * a (n + 2) + (13 : ℚ) * a (n + 1) + (-15 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (3 : ℚ) * candidate (n + 2) + (13 : ℚ) * candidate (n + 1) + (-15 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (6 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-1 : ℚ))
    (b1 : a 1 = (5 : ℚ))
    (b2 : a 2 = (6 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case060

namespace Case061

def candidate (t : Nat) : ℚ := (((7 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((-17 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((-11 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (4 : ℚ) * a (n + 2) + (-1 : ℚ) * a (n + 1) + (-6 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (4 : ℚ) * candidate (n + 2) + (-1 : ℚ) * candidate (n + 1) + (-6 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (7 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-4 : ℚ))
    (b1 : a 1 = (1 : ℚ))
    (b2 : a 2 = (7 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case061

namespace Case062

def candidate (t : Nat) : ℚ := (((-13 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((74 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((16 : ℚ) / 21) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (4 : ℚ) * a (n + 2) + (17 : ℚ) * a (n + 1) + (-60 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (4 : ℚ) * candidate (n + 2) + (17 : ℚ) * candidate (n + 1) + (-60 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (7 : ℚ))
    (b1 : a 1 = (7 : ℚ))
    (b2 : a 2 = (-1 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case062

namespace Case063

def candidate (t : Nat) : ℚ := (((-109 : ℚ) / 48) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-149 : ℚ) / 12) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0))) + (((91 : ℚ) / 16) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-2 : ℚ) * a (n + 2) + (16 : ℚ) * a (n + 1) + (32 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-2 : ℚ) * candidate (n + 2) + (16 : ℚ) * candidate (n + 1) + (32 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (5 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-9 : ℚ))
    (b1 : a 1 = (-7 : ℚ))
    (b2 : a 2 = (5 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case063

namespace Case064

def candidate (t : Nat) : ℚ := (((27 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + ((-13 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-7 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (0 : ℚ) * a (n + 2) + (7 : ℚ) * a (n + 1) + (-6 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (0 : ℚ) * candidate (n + 2) + (7 : ℚ) * candidate (n + 1) + (-6 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-9 : ℚ))
    (b1 : a 1 = (2 : ℚ))
    (b2 : a 2 = (-4 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case064

namespace Case065

def candidate (t : Nat) : ℚ := (((19 : ℚ) / 18) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-58 : ℚ) / 9) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-11 : ℚ) / 18) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (3 : ℚ) * a (n + 2) + (6 : ℚ) * a (n + 1) + (-8 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (3 : ℚ) * candidate (n + 2) + (6 : ℚ) * candidate (n + 1) + (-8 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (8 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-6 : ℚ))
    (b1 : a 1 = (-1 : ℚ))
    (b2 : a 2 = (8 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case065

namespace Case066

def candidate (t : Nat) : ℚ := (((23 : ℚ) / 42) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((79 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((-33 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (2 : ℚ) * a (n + 2) + (13 : ℚ) * a (n + 1) + (10 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (2 : ℚ) * candidate (n + 2) + (13 : ℚ) * candidate (n + 1) + (10 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (8 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (9 : ℚ))
    (b1 : a 1 = (-1 : ℚ))
    (b2 : a 2 = (8 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case066

namespace Case067

def candidate (t : Nat) : ℚ := ((-8 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + ((4 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0))) + ((-2 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-8 : ℚ) * a (n + 2) + (-19 : ℚ) * a (n + 1) + (-12 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-8 : ℚ) * candidate (n + 2) + (-19 : ℚ) * candidate (n + 1) + (-12 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-6 : ℚ))
    (b1 : a 1 = (4 : ℚ))
    (b2 : a 2 = (-4 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case067

namespace Case068

def candidate (t : Nat) : ℚ := (((-127 : ℚ) / 30) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-3 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0))) + (((5 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-8 : ℚ) * a (n + 2) + (-11 : ℚ) * a (n + 1) + (20 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-8 : ℚ) * candidate (n + 2) + (-11 : ℚ) * candidate (n + 1) + (20 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (7 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-4 : ℚ))
    (b1 : a 1 = (-6 : ℚ))
    (b2 : a 2 = (7 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case068

namespace Case069

def candidate (t : Nat) : ℚ := (((1 : ℚ) / 10) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((1 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((-4 : ℚ) / 15) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-4 : ℚ) * a (n + 2) + (1 : ℚ) * a (n + 1) + (4 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-4 : ℚ) * candidate (n + 2) + (1 : ℚ) * candidate (n + 1) + (4 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (0 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (0 : ℚ))
    (b1 : a 1 = (1 : ℚ))
    (b2 : a 2 = (-4 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case069

namespace Case070

def candidate (t : Nat) : ℚ := (((-17 : ℚ) / 54) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-175 : ℚ) / 18) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((28 : ℚ) / 27) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (0 : ℚ) * a (n + 2) + (21 : ℚ) * a (n + 1) + (20 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (0 : ℚ) * candidate (n + 2) + (21 : ℚ) * candidate (n + 1) + (20 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-9 : ℚ))
    (b1 : a 1 = (4 : ℚ))
    (b2 : a 2 = (-1 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case070

namespace Case071

def candidate (t : Nat) : ℚ := (((5 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-109 : ℚ) / 14) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((-5 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (1 : ℚ) * a (n + 2) + (22 : ℚ) * a (n + 1) + (-40 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (1 : ℚ) * candidate (n + 2) + (22 : ℚ) * candidate (n + 1) + (-40 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-9 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-6 : ℚ))
    (b1 : a 1 = (-2 : ℚ))
    (b2 : a 2 = (-9 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case071

namespace Case072

def candidate (t : Nat) : ℚ := (((79 : ℚ) / 40) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((42 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((-19 : ℚ) / 8) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-1 : ℚ) * a (n + 2) + (16 : ℚ) * a (n + 1) + (16 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-1 : ℚ) * candidate (n + 2) + (16 : ℚ) * candidate (n + 1) + (16 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (8 : ℚ))
    (b1 : a 1 = (9 : ℚ))
    (b2 : a 2 = (2 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case072

namespace Case073

def candidate (t : Nat) : ℚ := (((-7 : ℚ) / 8) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((23 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((1 : ℚ) / 24) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-1 : ℚ) * a (n + 2) + (17 : ℚ) * a (n + 1) + (-15 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-1 : ℚ) * candidate (n + 2) + (17 : ℚ) * candidate (n + 1) + (-15 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-3 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (3 : ℚ))
    (b1 : a 1 = (1 : ℚ))
    (b2 : a 2 = (-3 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case073

namespace Case074

def candidate (t : Nat) : ℚ := (((-13 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((67 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + ((-33 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (10 : ℚ) * a (n + 2) + (-31 : ℚ) * a (n + 1) + (30 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (10 : ℚ) * candidate (n + 2) + (-31 : ℚ) * candidate (n + 1) + (30 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (7 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-6 : ℚ))
    (b1 : a 1 = (2 : ℚ))
    (b2 : a 2 = (7 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case074

namespace Case075

def candidate (t : Nat) : ℚ := (((4 : ℚ) / 9) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-26 : ℚ) / 9) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((40 : ℚ) / 9) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (6 : ℚ) * a (n + 2) + (-3 : ℚ) * a (n + 1) + (-10 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (6 : ℚ) * candidate (n + 2) + (-3 : ℚ) * candidate (n + 1) + (-10 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (2 : ℚ))
    (b1 : a 1 = (-8 : ℚ))
    (b2 : a 2 = (4 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case075

namespace Case076

def candidate (t : Nat) : ℚ := ((-3 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + ((3 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-5 : ℚ) * a (n + 2) + (1 : ℚ) * a (n + 1) + (5 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-5 : ℚ) * candidate (n + 2) + (1 : ℚ) * candidate (n + 1) + (5 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (0 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (0 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (0 : ℚ))
    (b1 : a 1 = (-6 : ℚ))
    (b2 : a 2 = (0 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case076

namespace Case077

def candidate (t : Nat) : ℚ := (((-39 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((40 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((5 : ℚ) / 21) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-2 : ℚ) * a (n + 2) + (13 : ℚ) * a (n + 1) + (-10 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-2 : ℚ) * candidate (n + 2) + (13 : ℚ) * candidate (n + 1) + (-10 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-3 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (8 : ℚ))
    (b1 : a 1 = (1 : ℚ))
    (b2 : a 2 = (-3 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case077

namespace Case078

def candidate (t : Nat) : ℚ := (((-35 : ℚ) / 18) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-17 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0))) + (((58 : ℚ) / 9) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-5 : ℚ) * a (n + 2) + (16 : ℚ) * a (n + 1) + (80 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-5 : ℚ) * candidate (n + 2) + (16 : ℚ) * candidate (n + 1) + (80 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-6 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-4 : ℚ))
    (b1 : a 1 = (-6 : ℚ))
    (b2 : a 2 = (-6 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case078

namespace Case079

def candidate (t : Nat) : ℚ := (((-17 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + ((4 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0))) + (((-7 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-7 : ℚ) * a (n + 2) + (-7 : ℚ) * a (n + 1) + (15 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-7 : ℚ) * candidate (n + 2) + (-7 : ℚ) * candidate (n + 1) + (15 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (0 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (0 : ℚ))
    (b1 : a 1 = (-9 : ℚ))
    (b2 : a 2 = (4 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case079

namespace Case080

def candidate (t : Nat) : ℚ := (((-3 : ℚ) / 32) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((63 : ℚ) / 16) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((5 : ℚ) / 32) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (3 : ℚ) * a (n + 2) + (13 : ℚ) * a (n + 1) + (-15 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (3 : ℚ) * candidate (n + 2) + (13 : ℚ) * candidate (n + 1) + (-15 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (3 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (4 : ℚ))
    (b1 : a 1 = (3 : ℚ))
    (b2 : a 2 = (3 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case080

namespace Case081

def candidate (t : Nat) : ℚ := (((4 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-35 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((-1 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (5 : ℚ) * a (n + 2) + (4 : ℚ) * a (n + 1) + (-20 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (5 : ℚ) * candidate (n + 2) + (4 : ℚ) * candidate (n + 1) + (-20 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (8 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-5 : ℚ))
    (b1 : a 1 = (-4 : ℚ))
    (b2 : a 2 = (8 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case081

namespace Case082

def candidate (t : Nat) : ℚ := (((-7 : ℚ) / 18) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-13 : ℚ) / 14) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((20 : ℚ) / 63) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (1 : ℚ) * a (n + 2) + (22 : ℚ) * a (n + 1) + (-40 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (1 : ℚ) * candidate (n + 2) + (22 : ℚ) * candidate (n + 1) + (-40 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-1 : ℚ))
    (b1 : a 1 = (-5 : ℚ))
    (b2 : a 2 = (-2 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case082

namespace Case083

def candidate (t : Nat) : ℚ := (((4 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((49 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((-3 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-1 : ℚ) * a (n + 2) + (25 : ℚ) * a (n + 1) + (25 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-1 : ℚ) * candidate (n + 2) + (25 : ℚ) * candidate (n + 1) + (25 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (8 : ℚ))
    (b1 : a 1 = (6 : ℚ))
    (b2 : a 2 = (4 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case083

namespace Case084

def candidate (t : Nat) : ℚ := (((-5 : ℚ) / 8) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((45 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((-13 : ℚ) / 8) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-3 : ℚ) * a (n + 2) + (1 : ℚ) * a (n + 1) + (3 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-3 : ℚ) * candidate (n + 2) + (1 : ℚ) * candidate (n + 1) + (3 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (9 : ℚ))
    (b1 : a 1 = (-7 : ℚ))
    (b2 : a 2 = (-4 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case084

namespace Case085

def candidate (t : Nat) : ℚ := (((16 : ℚ) / 15) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((3 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((-2 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-2 : ℚ) * a (n + 2) + (19 : ℚ) * a (n + 1) + (20 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-2 : ℚ) * candidate (n + 2) + (19 : ℚ) * candidate (n + 1) + (20 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (1 : ℚ))
    (b1 : a 1 = (7 : ℚ))
    (b2 : a 2 = (1 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case085

namespace Case086

def candidate (t : Nat) : ℚ := (((1 : ℚ) / 35) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((152 : ℚ) / 21) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0))) + (((-19 : ℚ) / 15) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-2 : ℚ) * a (n + 2) + (25 : ℚ) * a (n + 1) + (50 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-2 : ℚ) * candidate (n + 2) + (25 : ℚ) * candidate (n + 1) + (50 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (6 : ℚ))
    (b1 : a 1 = (-8 : ℚ))
    (b2 : a 2 = (-2 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case086

namespace Case087

def candidate (t : Nat) : ℚ := (((-3 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((7 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((36 : ℚ) / 35) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (3 : ℚ) * a (n + 2) + (10 : ℚ) * a (n + 1) + (-24 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (3 : ℚ) * candidate (n + 2) + (10 : ℚ) * candidate (n + 1) + (-24 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (8 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (2 : ℚ))
    (b1 : a 1 = (-2 : ℚ))
    (b2 : a 2 = (8 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case087

namespace Case088

def candidate (t : Nat) : ℚ := (((5 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-3 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + ((1 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (-2 : ℚ) * a (n + 2) + (1 : ℚ) * a (n + 1) + (2 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (-2 : ℚ) * candidate (n + 2) + (1 : ℚ) * candidate (n + 1) + (2 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (5 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (2 : ℚ))
    (b1 : a 1 = (2 : ℚ))
    (b2 : a 2 = (5 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case088

namespace Case089

def candidate (t : Nat) : ℚ := (((105 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + ((-132 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((177 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (12 : ℚ) * a (n + 2) + (-47 : ℚ) * a (n + 1) + (60 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (12 : ℚ) * candidate (n + 2) + (-47 : ℚ) * candidate (n + 1) + (60 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (0 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-3 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (9 : ℚ))
    (b1 : a 1 = (0 : ℚ))
    (b2 : a 2 = (-3 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case089

namespace Case090

def candidate (t : Nat) : ℚ := (((-43 : ℚ) / 24) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((14 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((25 : ℚ) / 8) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 3) = (4 : ℚ) * a (n + 2) + (11 : ℚ) * a (n + 1) + (-30 : ℚ) * a n + forcing (n + 3)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 3) = (4 : ℚ) * candidate (n + 2) + (11 : ℚ) * candidate (n + 1) + (-30 : ℚ) * candidate n + forcing (n + 3)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (6 : ℚ))
    (b1 : a 1 = (-9 : ℚ))
    (b2 : a 2 = (2 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  apply RecurSolver.window_unique (k := 3) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2]

end Case090

namespace Case091

def candidate (t : Nat) : ℚ := (((53 : ℚ) / 54) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-69 : ℚ) / 14) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((-2 : ℚ) / 9) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((32 : ℚ) / 189) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (2 : ℚ) * a (n + 3) + (21 : ℚ) * a (n + 2) + (-62 : ℚ) * a (n + 1) + (40 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (2 : ℚ) * candidate (n + 3) + (21 : ℚ) * candidate (n + 2) + (-62 : ℚ) * candidate (n + 1) + (40 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (0 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-4 : ℚ))
    (b1 : a 1 = (-7 : ℚ))
    (b2 : a 2 = (0 : ℚ))
    (b3 : a 3 = (2 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case091

namespace Case092

def candidate (t : Nat) : ℚ := (((16 : ℚ) / 35) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-31 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((2 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((25 : ℚ) / 28) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (1 : ℚ) * a (n + 3) + (13 : ℚ) * a (n + 2) + (-1 : ℚ) * a (n + 1) + (-12 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (1 : ℚ) * candidate (n + 3) + (13 : ℚ) * candidate (n + 2) + (-1 : ℚ) * candidate (n + 1) + (-12 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-3 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-6 : ℚ))
    (b1 : a 1 = (-9 : ℚ))
    (b2 : a 2 = (8 : ℚ))
    (b3 : a 3 = (-3 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case092

namespace Case093

def candidate (t : Nat) : ℚ := (((109 : ℚ) / 210) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((85 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((-272 : ℚ) / 21) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0))) + (((19 : ℚ) / 15) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (-3 : ℚ) * a (n + 3) + (23 : ℚ) * a (n + 2) + (75 : ℚ) * a (n + 1) + (50 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (-3 : ℚ) * candidate (n + 3) + (23 : ℚ) * candidate (n + 2) + (75 : ℚ) * candidate (n + 1) + (50 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (3 : ℚ))
    (b1 : a 1 = (8 : ℚ))
    (b2 : a 2 = (7 : ℚ))
    (b3 : a 3 = (-4 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case093

namespace Case094

def candidate (t : Nat) : ℚ := (((103 : ℚ) / 18) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-65 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((183 : ℚ) / 14) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((115 : ℚ) / 252) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (8 : ℚ) * a (n + 3) + (1 : ℚ) * a (n + 2) + (-128 : ℚ) * a (n + 1) + (240 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (8 : ℚ) * candidate (n + 3) + (1 : ℚ) * candidate (n + 2) + (-128 : ℚ) * candidate (n + 1) + (240 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (3 : ℚ))
    (b1 : a 1 = (1 : ℚ))
    (b2 : a 2 = (8 : ℚ))
    (b3 : a 3 = (-1 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case094

namespace Case095

def candidate (t : Nat) : ℚ := (((22 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((-40 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0))) + (((32 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0))) + (((-14 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (-12 : ℚ) * a (n + 3) + (-49 : ℚ) * a (n + 2) + (-78 : ℚ) * a (n + 1) + (-40 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (-12 : ℚ) * candidate (n + 3) + (-49 : ℚ) * candidate (n + 2) + (-78 : ℚ) * candidate (n + 1) + (-40 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (0 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (0 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (0 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (0 : ℚ))
    (b1 : a 1 = (0 : ℚ))
    (b2 : a 2 = (8 : ℚ))
    (b3 : a 3 = (0 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case095

namespace Case096

def candidate (t : Nat) : ℚ := (((82 : ℚ) / 15) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((-113 : ℚ) / 10) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-63 : ℚ) / 10) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0))) + (((47 : ℚ) / 15) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (-4 : ℚ) * a (n + 3) + (7 : ℚ) * a (n + 2) + (22 : ℚ) * a (n + 1) + (-24 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (-4 : ℚ) * candidate (n + 3) + (7 : ℚ) * candidate (n + 2) + (22 : ℚ) * candidate (n + 1) + (-24 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-9 : ℚ))
    (b1 : a 1 = (6 : ℚ))
    (b2 : a 2 = (4 : ℚ))
    (b3 : a 3 = (2 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case096

namespace Case097

def candidate (t : Nat) : ℚ := (((31 : ℚ) / 42) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((237 : ℚ) / 14) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0))) + (((-55 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0))) + (((65 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (-8 : ℚ) * a (n + 3) + (1 : ℚ) * a (n + 2) + (128 : ℚ) * a (n + 1) + (240 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (-8 : ℚ) * candidate (n + 3) + (1 : ℚ) * candidate (n + 2) + (128 : ℚ) * candidate (n + 1) + (240 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (1 : ℚ))
    (b1 : a 1 = (8 : ℚ))
    (b2 : a 2 = (-5 : ℚ))
    (b3 : a 3 = (-4 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case097

namespace Case098

def candidate (t : Nat) : ℚ := (((-8 : ℚ) / 27) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((17 : ℚ) / 126) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((271 : ℚ) / 54) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0))) + (((-20 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (-2 : ℚ) * a (n + 3) + (33 : ℚ) * a (n + 2) + (50 : ℚ) * a (n + 1) + (-200 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (-2 : ℚ) * candidate (n + 3) + (33 : ℚ) * candidate (n + 2) + (50 : ℚ) * candidate (n + 1) + (-200 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (0 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (2 : ℚ))
    (b1 : a 1 = (-7 : ℚ))
    (b2 : a 2 = (2 : ℚ))
    (b3 : a 3 = (0 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case098

namespace Case099

def candidate (t : Nat) : ℚ := (((-17 : ℚ) / 35) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-113 : ℚ) / 10) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + ((15 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0))) + (((-73 : ℚ) / 14) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (-2 : ℚ) * a (n + 3) + (13 : ℚ) * a (n + 2) + (38 : ℚ) * a (n + 1) + (24 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (-2 : ℚ) * candidate (n + 3) + (13 : ℚ) * candidate (n + 2) + (38 : ℚ) * candidate (n + 1) + (24 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-2 : ℚ))
    (b1 : a 1 = (-5 : ℚ))
    (b2 : a 2 = (-6 : ℚ))
    (b3 : a 3 = (1 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case099

namespace Case100

def candidate (t : Nat) : ℚ := (((1 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-22 : ℚ) / 35) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((-7 : ℚ) / 15) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0))) + (((-1 : ℚ) / 14) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (1 : ℚ) * a (n + 3) + (22 : ℚ) * a (n + 2) + (-16 : ℚ) * a (n + 1) + (-96 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (1 : ℚ) * candidate (n + 3) + (22 : ℚ) * candidate (n + 2) + (-16 : ℚ) * candidate (n + 1) + (-96 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (0 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-1 : ℚ))
    (b1 : a 1 = (0 : ℚ))
    (b2 : a 2 = (-6 : ℚ))
    (b3 : a 3 = (2 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case100

namespace Case101

def candidate (t : Nat) : ℚ := (((-53 : ℚ) / 108) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((93 : ℚ) / 56) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((451 : ℚ) / 72) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((-82 : ℚ) / 189) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (3 : ℚ) * a (n + 3) + (21 : ℚ) * a (n + 2) + (-43 : ℚ) * a (n + 1) + (-60 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (3 : ℚ) * candidate (n + 3) + (21 : ℚ) * candidate (n + 2) + (-43 : ℚ) * candidate (n + 1) + (-60 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (5 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (7 : ℚ))
    (b1 : a 1 = (-2 : ℚ))
    (b2 : a 2 = (2 : ℚ))
    (b3 : a 3 = (5 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case101

namespace Case102

def candidate (t : Nat) : ℚ := (((41 : ℚ) / 72) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-183 : ℚ) / 40) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-326 : ℚ) / 45) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0))) + (((17 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (-3 : ℚ) * a (n + 3) + (29 : ℚ) * a (n + 2) + (75 : ℚ) * a (n + 1) + (-100 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (-3 : ℚ) * candidate (n + 3) + (29 : ℚ) * candidate (n + 2) + (75 : ℚ) * candidate (n + 1) + (-100 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (0 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-7 : ℚ))
    (b1 : a 1 = (6 : ℚ))
    (b2 : a 2 = (0 : ℚ))
    (b3 : a 3 = (-1 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case102

namespace Case103

def candidate (t : Nat) : ℚ := (((-29 : ℚ) / 224) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((361 : ℚ) / 48) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-1 : ℚ) / 21) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0))) + (((-11 : ℚ) / 32) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (1 : ℚ) * a (n + 3) + (19 : ℚ) * a (n + 2) + (11 : ℚ) * a (n + 1) + (-30 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (1 : ℚ) * candidate (n + 3) + (19 : ℚ) * candidate (n + 2) + (11 : ℚ) * candidate (n + 1) + (-30 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (7 : ℚ))
    (b1 : a 1 = (8 : ℚ))
    (b2 : a 2 = (1 : ℚ))
    (b3 : a 3 = (1 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case103

namespace Case104

def candidate (t : Nat) : ℚ := (((-37 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((33 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((-69 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-29 : ℚ) / 70) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (2 : ℚ) * a (n + 3) + (13 : ℚ) * a (n + 2) + (-38 : ℚ) * a (n + 1) + (24 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (2 : ℚ) * candidate (n + 3) + (13 : ℚ) * candidate (n + 2) + (-38 : ℚ) * candidate (n + 1) + (24 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (2 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-3 : ℚ))
    (b1 : a 1 = (5 : ℚ))
    (b2 : a 2 = (-2 : ℚ))
    (b3 : a 3 = (2 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case104

namespace Case105

def candidate (t : Nat) : ℚ := (((-43 : ℚ) / 24) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((29 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((-263 : ℚ) / 15) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-7 : ℚ) / 40) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (3 : ℚ) * a (n + 3) + (14 : ℚ) * a (n + 2) + (-48 : ℚ) * a (n + 1) + (32 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (3 : ℚ) * candidate (n + 3) + (14 : ℚ) * candidate (n + 2) + (-48 : ℚ) * candidate (n + 1) + (32 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-5 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-5 : ℚ))
    (b1 : a 1 = (5 : ℚ))
    (b2 : a 2 = (9 : ℚ))
    (b3 : a 3 = (-5 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case105

namespace Case106

def candidate (t : Nat) : ℚ := (((-1 : ℚ) / 12) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((7 : ℚ) / 3) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((-23 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-5 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (7 : ℚ) * a (n + 3) + (-9 : ℚ) * a (n + 2) + (-7 : ℚ) * a (n + 1) + (10 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (7 : ℚ) * candidate (n + 3) + (-9 : ℚ) * candidate (n + 2) + (-7 : ℚ) * candidate (n + 1) + (10 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (5 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-6 : ℚ))
    (b1 : a 1 = (1 : ℚ))
    (b2 : a 2 = (-1 : ℚ))
    (b3 : a 3 = (5 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case106

namespace Case107

def candidate (t : Nat) : ℚ := (((-25 : ℚ) / 432) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-65 : ℚ) / 36) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((79 : ℚ) / 16) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0))) + (((-56 : ℚ) / 27) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (-3 : ℚ) * a (n + 3) + (21 : ℚ) * a (n + 2) + (83 : ℚ) * a (n + 1) + (60 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (-3 : ℚ) * candidate (n + 3) + (21 : ℚ) * candidate (n + 2) + (83 : ℚ) * candidate (n + 1) + (60 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-6 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (1 : ℚ))
    (b1 : a 1 = (-5 : ℚ))
    (b2 : a 2 = (8 : ℚ))
    (b3 : a 3 = (-6 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case107

namespace Case108

def candidate (t : Nat) : ℚ := (((41 : ℚ) / 48) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-65 : ℚ) / 16) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((137 : ℚ) / 16) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-113 : ℚ) / 48) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (8 : ℚ) * a (n + 3) + (-14 : ℚ) * a (n + 2) + (-8 : ℚ) * a (n + 1) + (15 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (8 : ℚ) * candidate (n + 3) + (-14 : ℚ) * candidate (n + 2) + (-8 : ℚ) * candidate (n + 1) + (15 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (8 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (3 : ℚ))
    (b1 : a 1 = (3 : ℚ))
    (b2 : a 2 = (-9 : ℚ))
    (b3 : a 3 = (8 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case108

namespace Case109

def candidate (t : Nat) : ℚ := (((-11 : ℚ) / 40) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((20 : ℚ) / 7) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((83 : ℚ) / 24) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-17 : ℚ) / 420) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (3 : ℚ) * a (n + 3) + (23 : ℚ) * a (n + 2) + (-75 : ℚ) * a (n + 1) + (50 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (3 : ℚ) * candidate (n + 3) + (23 : ℚ) * candidate (n + 2) + (-75 : ℚ) * candidate (n + 1) + (50 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-3 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (6 : ℚ))
    (b1 : a 1 = (8 : ℚ))
    (b2 : a 2 = (7 : ℚ))
    (b3 : a 3 = (-3 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case109

namespace Case110

def candidate (t : Nat) : ℚ := (((7 : ℚ) / 6) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-143 : ℚ) / 14) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + ((12 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((1 : ℚ) / 21) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 4) = (2 : ℚ) * a (n + 3) + (21 : ℚ) * a (n + 2) + (-62 : ℚ) * a (n + 1) + (40 : ℚ) * a n + forcing (n + 4)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 4) = (2 : ℚ) * candidate (n + 3) + (21 : ℚ) * candidate (n + 2) + (-62 : ℚ) * candidate (n + 1) + (40 : ℚ) * candidate n + forcing (n + 4)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (3 : ℚ))
    (b1 : a 1 = (-4 : ℚ))
    (b2 : a 2 = (-9 : ℚ))
    (b3 : a 3 = (-1 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  apply RecurSolver.window_unique (k := 4) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3]

end Case110

namespace Case111

def candidate (t : Nat) : ℚ := (((9 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-299 : ℚ) / 35) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((233 : ℚ) / 24) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((31 : ℚ) / 40) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((-4 : ℚ) / 21) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 5) = (8 : ℚ) * a (n + 4) + (-2 : ℚ) * a (n + 3) + (-92 : ℚ) * a (n + 2) + (99 : ℚ) * a (n + 1) + (180 : ℚ) * a n + forcing (n + 5)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 5) = (8 : ℚ) * candidate (n + 4) + (-2 : ℚ) * candidate (n + 3) + (-92 : ℚ) * candidate (n + 2) + (99 : ℚ) * candidate (n + 1) + (180 : ℚ) * candidate n + forcing (n + 5)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_4 : candidate 4 = (-9 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (4 : ℚ))
    (b1 : a 1 = (6 : ℚ))
    (b2 : a 2 = (6 : ℚ))
    (b3 : a 3 = (1 : ℚ))
    (b4 : a 4 = (-9 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  have e4 : a 4 = candidate 4 := b4.trans candidate_initial_4.symm
  apply RecurSolver.window_unique (k := 5) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    have h4 : a (n + 4) = candidate (n + 4) := h 4 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3, h4]

end Case111

namespace Case112

def candidate (t : Nat) : ℚ := (((-701 : ℚ) / 180) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((110 : ℚ) / 9) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0))) + (((-41 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0))) + (((16 : ℚ) / 5) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0))) + (((-5 : ℚ) / 18) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 5) = (-13 : ℚ) * a (n + 4) + (-57 : ℚ) * a (n + 3) + (-83 : ℚ) * a (n + 2) + (34 : ℚ) * a (n + 1) + (120 : ℚ) * a n + forcing (n + 5)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 5) = (-13 : ℚ) * candidate (n + 4) + (-57 : ℚ) * candidate (n + 3) + (-83 : ℚ) * candidate (n + 2) + (34 : ℚ) * candidate (n + 1) + (120 : ℚ) * candidate n + forcing (n + 5)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (-9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_4 : candidate 4 = (7 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (1 : ℚ))
    (b1 : a 1 = (-9 : ℚ))
    (b2 : a 2 = (-3 : ℚ))
    (b3 : a 3 = (5 : ℚ))
    (b4 : a 4 = (7 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  have e4 : a 4 = candidate 4 := b4.trans candidate_initial_4.symm
  apply RecurSolver.window_unique (k := 5) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    have h4 : a (n + 4) = candidate (n + 4) := h 4 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3, h4]

end Case112

namespace Case113

def candidate (t : Nat) : ℚ := (((25 : ℚ) / 54) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-23 : ℚ) / 20) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + ((4 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-569 : ℚ) / 90) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((1 : ℚ) / 108) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 5) = (5 : ℚ) * a (n + 4) + (17 : ℚ) * a (n + 3) + (-85 : ℚ) * a (n + 2) + (-16 : ℚ) * a (n + 1) + (80 : ℚ) * a n + forcing (n + 5)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 5) = (5 : ℚ) * candidate (n + 4) + (17 : ℚ) * candidate (n + 3) + (-85 : ℚ) * candidate (n + 2) + (-16 : ℚ) * candidate (n + 1) + (80 : ℚ) * candidate n + forcing (n + 5)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_4 : candidate 4 = (-5 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-3 : ℚ))
    (b1 : a 1 = (8 : ℚ))
    (b2 : a 2 = (-9 : ℚ))
    (b3 : a 3 = (-6 : ℚ))
    (b4 : a 4 = (-5 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  have e4 : a 4 = candidate 4 := b4.trans candidate_initial_4.symm
  apply RecurSolver.window_unique (k := 5) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    have h4 : a (n + 4) = candidate (n + 4) := h 4 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3, h4]

end Case113

namespace Case114

def candidate (t : Nat) : ℚ := (((41 : ℚ) / 280) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((-37 : ℚ) / 12) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((17 : ℚ) / 24) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((-28 : ℚ) / 15) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0))) + (((2 : ℚ) / 21) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 5) = (-3 : ℚ) * a (n + 4) + (11 : ℚ) * a (n + 3) + (27 : ℚ) * a (n + 2) + (-10 : ℚ) * a (n + 1) + (-24 : ℚ) * a n + forcing (n + 5)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 5) = (-3 : ℚ) * candidate (n + 4) + (11 : ℚ) * candidate (n + 3) + (27 : ℚ) * candidate (n + 2) + (-10 : ℚ) * candidate (n + 1) + (-24 : ℚ) * candidate n + forcing (n + 5)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (0 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_4 : candidate 4 = (4 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-4 : ℚ))
    (b1 : a 1 = (0 : ℚ))
    (b2 : a 2 = (-7 : ℚ))
    (b3 : a 3 = (9 : ℚ))
    (b4 : a 4 = (4 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  have e4 : a 4 = candidate 4 := b4.trans candidate_initial_4.symm
  apply RecurSolver.window_unique (k := 5) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    have h4 : a (n + 4) = candidate (n + 4) := h 4 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3, h4]

end Case114

namespace Case115

def candidate (t : Nat) : ℚ := (((-1 : ℚ) / 10) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-1 : ℚ) / 63) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((18 : ℚ) / 35) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((-121 : ℚ) / 70) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0))) + (((104 : ℚ) / 315) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 5) = (3 : ℚ) * a (n + 4) + (35 : ℚ) * a (n + 3) + (-99 : ℚ) * a (n + 2) + (-250 : ℚ) * a (n + 1) + (600 : ℚ) * a n + forcing (n + 5)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 5) = (3 : ℚ) * candidate (n + 4) + (35 : ℚ) * candidate (n + 3) + (-99 : ℚ) * candidate (n + 2) + (-250 : ℚ) * candidate (n + 1) + (600 : ℚ) * candidate n + forcing (n + 5)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-4 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_4 : candidate 4 = (8 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-1 : ℚ))
    (b1 : a 1 = (4 : ℚ))
    (b2 : a 2 = (-8 : ℚ))
    (b3 : a 3 = (-4 : ℚ))
    (b4 : a 4 = (8 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  have e4 : a 4 = candidate 4 := b4.trans candidate_initial_4.symm
  apply RecurSolver.window_unique (k := 5) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    have h4 : a (n + 4) = candidate (n + 4) := h 4 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3, h4]

end Case115

namespace Case116

def candidate (t : Nat) : ℚ := (((1 : ℚ) / 9) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-1 : ℚ) / 2) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + ((1 : ℚ) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((5 : ℚ) / 18) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((1 : ℚ) / 9) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 5) = (8 : ℚ) * a (n + 4) + (-15 : ℚ) * a (n + 3) + (-20 : ℚ) * a (n + 2) + (76 : ℚ) * a (n + 1) + (-48 : ℚ) * a n + forcing (n + 5)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 5) = (8 : ℚ) * candidate (n + 4) + (-15 : ℚ) * candidate (n + 3) + (-20 : ℚ) * candidate (n + 2) + (76 : ℚ) * candidate (n + 1) + (-48 : ℚ) * candidate n + forcing (n + 5)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (2 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_4 : candidate 4 = (6 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (1 : ℚ))
    (b1 : a 1 = (1 : ℚ))
    (b2 : a 2 = (2 : ℚ))
    (b3 : a 3 = (1 : ℚ))
    (b4 : a 4 = (6 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  have e4 : a 4 = candidate 4 := b4.trans candidate_initial_4.symm
  apply RecurSolver.window_unique (k := 5) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    have h4 : a (n + 4) = candidate (n + 4) := h 4 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3, h4]

end Case116

namespace Case117

def candidate (t : Nat) : ℚ := (((-11 : ℚ) / 24) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((16 : ℚ) / 15) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((-5 : ℚ) / 4) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-187 : ℚ) / 24) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((13 : ℚ) / 30) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 5) = (2 : ℚ) * a (n + 4) + (10 : ℚ) * a (n + 3) + (-20 : ℚ) * a (n + 2) + (-9 : ℚ) * a (n + 1) + (18 : ℚ) * a n + forcing (n + 5)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 5) = (2 : ℚ) * candidate (n + 4) + (10 : ℚ) * candidate (n + 3) + (-20 : ℚ) * candidate (n + 2) + (-9 : ℚ) * candidate (n + 1) + (18 : ℚ) * candidate n + forcing (n + 5)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (-8 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (-5 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_4 : candidate 4 = (6 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (-8 : ℚ))
    (b1 : a 1 = (6 : ℚ))
    (b2 : a 2 = (-5 : ℚ))
    (b3 : a 3 = (-9 : ℚ))
    (b4 : a 4 = (6 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  have e4 : a 4 = candidate 4 := b4.trans candidate_initial_4.symm
  apply RecurSolver.window_unique (k := 5) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    have h4 : a (n + 4) = candidate (n + 4) := h 4 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3, h4]

end Case117

namespace Case118

def candidate (t : Nat) : ℚ := (((337 : ℚ) / 3456) * (((t + 0) : Nat) : ℚ)^0 * (5 : ℚ)^((t + 0))) + (((-571 : ℚ) / 672) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((1909 : ℚ) / 320) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((689 : ℚ) / 288) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((-359 : ℚ) / 384) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0))) + (((311 : ℚ) / 945) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 6) = (1 : ℚ) * a (n + 5) + (30 : ℚ) * a (n + 4) + (-10 : ℚ) * a (n + 3) + (-209 : ℚ) * a (n + 2) + (9 : ℚ) * a (n + 1) + (180 : ℚ) * a n + forcing (n + 6)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 6) = (1 : ℚ) * candidate (n + 5) + (30 : ℚ) * candidate (n + 4) + (-10 : ℚ) * candidate (n + 3) + (-209 : ℚ) * candidate (n + 2) + (9 : ℚ) * candidate (n + 1) + (180 : ℚ) * candidate n + forcing (n + 6)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (0 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_4 : candidate 4 = (9 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_5 : candidate 5 = (-8 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (7 : ℚ))
    (b1 : a 1 = (3 : ℚ))
    (b2 : a 2 = (0 : ℚ))
    (b3 : a 3 = (-3 : ℚ))
    (b4 : a 4 = (9 : ℚ))
    (b5 : a 5 = (-8 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  have e4 : a 4 = candidate 4 := b4.trans candidate_initial_4.symm
  have e5 : a 5 = candidate 5 := b5.trans candidate_initial_5.symm
  apply RecurSolver.window_unique (k := 6) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    have h4 : a (n + 4) = candidate (n + 4) := h 4 (by omega)
    have h5 : a (n + 5) = candidate (n + 5) := h 5 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3, h4, h5]

end Case118

namespace Case119

def candidate (t : Nat) : ℚ := (((-1231 : ℚ) / 1120) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((2179 : ℚ) / 504) * (((t + 0) : Nat) : ℚ)^0 * (2 : ℚ)^((t + 0))) + (((1733 : ℚ) / 144) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((-403 : ℚ) / 40) * (((t + 0) : Nat) : ℚ)^0 * (-2 : ℚ)^((t + 0))) + (((659 : ℚ) / 252) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0))) + (((-179 : ℚ) / 224) * (((t + 0) : Nat) : ℚ)^0 * (-5 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 6) = (-7 : ℚ) * a (n + 5) + (5 : ℚ) * a (n + 4) + (95 : ℚ) * a (n + 3) + (56 : ℚ) * a (n + 2) + (-268 : ℚ) * a (n + 1) + (-240 : ℚ) * a n + forcing (n + 6)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 6) = (-7 : ℚ) * candidate (n + 5) + (5 : ℚ) * candidate (n + 4) + (95 : ℚ) * candidate (n + 3) + (56 : ℚ) * candidate (n + 2) + (-268 : ℚ) * candidate (n + 1) + (-240 : ℚ) * candidate n + forcing (n + 6)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_4 : candidate 4 = (1 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_5 : candidate 5 = (1 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (7 : ℚ))
    (b1 : a 1 = (7 : ℚ))
    (b2 : a 2 = (1 : ℚ))
    (b3 : a 3 = (6 : ℚ))
    (b4 : a 4 = (1 : ℚ))
    (b5 : a 5 = (1 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  have e4 : a 4 = candidate 4 := b4.trans candidate_initial_4.symm
  have e5 : a 5 = candidate 5 := b5.trans candidate_initial_5.symm
  apply RecurSolver.window_unique (k := 6) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    have h4 : a (n + 4) = candidate (n + 4) := h 4 (by omega)
    have h5 : a (n + 5) = candidate (n + 5) := h 5 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3, h4, h5]

end Case119

namespace Case120

def candidate (t : Nat) : ℚ := (((39 : ℚ) / 140) * (((t + 0) : Nat) : ℚ)^0 * (4 : ℚ)^((t + 0))) + (((-379 : ℚ) / 336) * (((t + 0) : Nat) : ℚ)^0 * (3 : ℚ)^((t + 0))) + (((693 : ℚ) / 80) * (((t + 0) : Nat) : ℚ)^0 * (1 : ℚ)^((t + 0))) + (((-73 : ℚ) / 80) * (((t + 0) : Nat) : ℚ)^0 * (-1 : ℚ)^((t + 0))) + (((31 : ℚ) / 336) * (((t + 0) : Nat) : ℚ)^0 * (-3 : ℚ)^((t + 0))) + (((1 : ℚ) / 140) * (((t + 0) : Nat) : ℚ)^0 * (-4 : ℚ)^((t + 0)))
def forcing (t : Nat) : ℚ := (0 : ℚ)

def Sat (a : Nat → ℚ) : Prop := ∀ n : Nat, a (n + 6) = (0 : ℚ) * a (n + 5) + (26 : ℚ) * a (n + 4) + (0 : ℚ) * a (n + 3) + (-169 : ℚ) * a (n + 2) + (0 : ℚ) * a (n + 1) + (144 : ℚ) * a n + forcing (n + 6)

theorem candidate_step : Sat candidate := by
  intro n
  change candidate (n + 6) = (0 : ℚ) * candidate (n + 5) + (26 : ℚ) * candidate (n + 4) + (0 : ℚ) * candidate (n + 3) + (-169 : ℚ) * candidate (n + 2) + (0 : ℚ) * candidate (n + 1) + (144 : ℚ) * candidate n + forcing (n + 6)
  simp only [candidate, forcing, Nat.cast_add, pow_add] <;> norm_num <;> ring

theorem candidate_initial_0 : candidate 0 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_1 : candidate 1 = (7 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_2 : candidate 2 = (3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_3 : candidate 3 = (-6 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_4 : candidate 4 = (-3 : ℚ) := by
  norm_num [candidate]

theorem candidate_initial_5 : candidate 5 = (-9 : ℚ) := by
  norm_num [candidate]

theorem closed_form (a : Nat → ℚ) (ha : Sat a)
    (b0 : a 0 = (7 : ℚ))
    (b1 : a 1 = (7 : ℚ))
    (b2 : a 2 = (3 : ℚ))
    (b3 : a 3 = (-6 : ℚ))
    (b4 : a 4 = (-3 : ℚ))
    (b5 : a 5 = (-9 : ℚ))
    : ∀ n : Nat, a n = candidate n := by
  have e0 : a 0 = candidate 0 := b0.trans candidate_initial_0.symm
  have e1 : a 1 = candidate 1 := b1.trans candidate_initial_1.symm
  have e2 : a 2 = candidate 2 := b2.trans candidate_initial_2.symm
  have e3 : a 3 = candidate 3 := b3.trans candidate_initial_3.symm
  have e4 : a 4 = candidate 4 := b4.trans candidate_initial_4.symm
  have e5 : a 5 = candidate 5 := b5.trans candidate_initial_5.symm
  apply RecurSolver.window_unique (k := 6) (a := a) (b := candidate) (by omega)
  · intro j hj
    interval_cases j <;> assumption
  · intro n h
    have h0 : a n = candidate n := by
      simpa only [Nat.add_zero] using h 0 (by omega)
    have h1 : a (n + 1) = candidate (n + 1) := h 1 (by omega)
    have h2 : a (n + 2) = candidate (n + 2) := h 2 (by omega)
    have h3 : a (n + 3) = candidate (n + 3) := h 3 (by omega)
    have h4 : a (n + 4) = candidate (n + 4) := h 4 (by omega)
    have h5 : a (n + 5) = candidate (n + 5) := h 5 (by omega)
    rw [ha n, candidate_step n, h0, h1, h2, h3, h4, h5]

end Case120
