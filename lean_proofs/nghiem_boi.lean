-- Sinh tự động bởi RecurSolver (M7). Chỉ dùng Lean 4 lõi.
namespace Boi1

def a : Nat → Int
  | 0 => 1
  | 1 => 4
  | n+2 => 4 * a (n+1) + (-4) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 4 * f (n+1) + (-4) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = 4 * (1 * f (n+1)) + (-4) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 4 * (f (n+1) + g (n+1)) + (-4) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 4 * r^1 + (-4)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 4 * (m * r^(n+1)) + (-4) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1⟩
    | succ n ih =>
      obtain ⟨e0, e1⟩ := ih
      have hk : f (n+2) = g (n+2) := by
        rw [hf n, hg n, e0, e1]
      exact ⟨e1, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (1 + 1 * (n : Int)) * (2 : Int)^n) := by
  intro n
  show (1 + 1 * ((n+2 : Nat) : Int)) * (2 : Int)^(n+2) = 4 * ((1 + 1 * ((n+1 : Nat) : Int)) * (2 : Int)^(n+1)) + (-4) * ((1 + 1 * (n : Int)) * (2 : Int)^n)
  simp only [Int.pow_add, Int.natCast_add]
  generalize (2 : Int)^n = p
  generalize (n : Int) = x
  grind

theorem closed_form (n : Nat) : 1 * a n = (1 + 1 * (n : Int)) * (2 : Int)^n := by
  have h := uniq (sat_scale sat_a) sat_0 (by decide) (by decide)
  exact h n

end Boi1

namespace Boi2

def a : Nat → Int
  | 0 => 2
  | 1 => 3
  | n+2 => (-2) * a (n+1) + (-1) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = (-2) * f (n+1) + (-1) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = (-2) * (1 * f (n+1)) + (-1) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = (-2) * (f (n+1) + g (n+1)) + (-1) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = (-2) * r^1 + (-1)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = (-2) * (m * r^(n+1)) + (-1) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1⟩
    | succ n ih =>
      obtain ⟨e0, e1⟩ := ih
      have hk : f (n+2) = g (n+2) := by
        rw [hf n, hg n, e0, e1]
      exact ⟨e1, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (2 + (-5) * (n : Int)) * ((-1) : Int)^n) := by
  intro n
  show (2 + (-5) * ((n+2 : Nat) : Int)) * ((-1) : Int)^(n+2) = (-2) * ((2 + (-5) * ((n+1 : Nat) : Int)) * ((-1) : Int)^(n+1)) + (-1) * ((2 + (-5) * (n : Int)) * ((-1) : Int)^n)
  simp only [Int.pow_add, Int.natCast_add]
  generalize ((-1) : Int)^n = p
  generalize (n : Int) = x
  grind

theorem closed_form (n : Nat) : 1 * a n = (2 + (-5) * (n : Int)) * ((-1) : Int)^n := by
  have h := uniq (sat_scale sat_a) sat_0 (by decide) (by decide)
  exact h n

end Boi2

namespace Boi3

def a : Nat → Int
  | 0 => 1
  | 1 => 2
  | 2 => 3
  | n+3 => 6 * a (n+2) + (-12) * a (n+1) + 8 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 6 * f (n+2) + (-12) * f (n+1) + 8 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 8 * f n) := by
  intro n
  show 8 * f (n+3) = 6 * (8 * f (n+2)) + (-12) * (8 * f (n+1)) + 8 * (8 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 6 * (f (n+2) + g (n+2)) + (-12) * (f (n+1) + g (n+1)) + 8 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 6 * r^2 + (-12) * r^1 + 8) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 6 * (m * r^(n+2)) + (-12) * (m * r^(n+1)) + 8 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2⟩ := ih
      have hk : f (n+3) = g (n+3) := by
        rw [hf n, hg n, e0, e1, e2]
      exact ⟨e1, e2, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (8 + 1 * (n : Int) + (-1) * (n : Int)^2) * (2 : Int)^n) := by
  intro n
  show (8 + 1 * ((n+3 : Nat) : Int) + (-1) * ((n+3 : Nat) : Int)^2) * (2 : Int)^(n+3) = 6 * ((8 + 1 * ((n+2 : Nat) : Int) + (-1) * ((n+2 : Nat) : Int)^2) * (2 : Int)^(n+2)) + (-12) * ((8 + 1 * ((n+1 : Nat) : Int) + (-1) * ((n+1 : Nat) : Int)^2) * (2 : Int)^(n+1)) + 8 * ((8 + 1 * (n : Int) + (-1) * (n : Int)^2) * (2 : Int)^n)
  simp only [Int.pow_add, Int.natCast_add]
  generalize (2 : Int)^n = p
  generalize (n : Int) = x
  grind

theorem closed_form (n : Nat) : 8 * a n = (8 + 1 * (n : Int) + (-1) * (n : Int)^2) * (2 : Int)^n := by
  have h := uniq (sat_scale sat_a) sat_0 (by decide) (by decide) (by decide)
  exact h n

end Boi3

namespace Boi4

def a : Nat → Int
  | 0 => 0
  | 1 => 1
  | 2 => 5
  | n+3 => 1 * a (n+2) + 5 * a (n+1) + 3 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 1 * f (n+2) + 5 * f (n+1) + 3 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 16 * f n) := by
  intro n
  show 16 * f (n+3) = 1 * (16 * f (n+2)) + 5 * (16 * f (n+1)) + 3 * (16 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 1 * (f (n+2) + g (n+2)) + 5 * (f (n+1) + g (n+1)) + 3 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 1 * r^2 + 5 * r^1 + 3) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 1 * (m * r^(n+2)) + 5 * (m * r^(n+1)) + 3 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2⟩ := ih
      have hk : f (n+3) = g (n+3) := by
        rw [hf n, hg n, e0, e1, e2]
      exact ⟨e1, e2, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => ((-7) + 12 * (n : Int)) * ((-1) : Int)^n) := by
  intro n
  show ((-7) + 12 * ((n+3 : Nat) : Int)) * ((-1) : Int)^(n+3) = 1 * (((-7) + 12 * ((n+2 : Nat) : Int)) * ((-1) : Int)^(n+2)) + 5 * (((-7) + 12 * ((n+1 : Nat) : Int)) * ((-1) : Int)^(n+1)) + 3 * (((-7) + 12 * (n : Int)) * ((-1) : Int)^n)
  simp only [Int.pow_add, Int.natCast_add]
  generalize ((-1) : Int)^n = p
  generalize (n : Int) = x
  grind

theorem sat_1 : Sat (fun n => 7 * (3 : Int)^n) :=
  sat_geo 7 3 (by decide)

theorem closed_form (n : Nat) : 16 * a n = ((-7) + 12 * (n : Int)) * ((-1) : Int)^n + 7 * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide) (by decide)
  exact h n

end Boi4

namespace Boi5

def a : Nat → Int
  | 0 => 1
  | 1 => 0
  | 2 => -2
  | 3 => 3
  | 4 => 5
  | n+5 => 0 * a (n+4) + 15 * a (n+3) + (-10) * a (n+2) + (-60) * a (n+1) + 72 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+5) = 0 * f (n+4) + 15 * f (n+3) + (-10) * f (n+2) + (-60) * f (n+1) + 72 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 15000 * f n) := by
  intro n
  show 15000 * f (n+5) = 0 * (15000 * f (n+4)) + 15 * (15000 * f (n+3)) + (-10) * (15000 * f (n+2)) + (-60) * (15000 * f (n+1)) + 72 * (15000 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+5) + g (n+5) = 0 * (f (n+4) + g (n+4)) + 15 * (f (n+3) + g (n+3)) + (-10) * (f (n+2) + g (n+2)) + (-60) * (f (n+1) + g (n+1)) + 72 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^5 = 0 * r^4 + 15 * r^3 + (-10) * r^2 + (-60) * r^1 + 72) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+5) = 0 * (m * r^(n+4)) + 15 * (m * r^(n+3)) + (-10) * (m * r^(n+2)) + (-60) * (m * r^(n+1)) + 72 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) (b4 : f 4 = g 4) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) ∧ f (n+4) = g (n+4) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3, b4⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3, e4⟩ := ih
      have hk : f (n+5) = g (n+5) := by
        rw [hf n, hg n, e0, e1, e2, e3, e4]
      exact ⟨e1, e2, e3, e4, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (312 + (-640) * (n : Int)) * ((-3) : Int)^n) := by
  intro n
  show (312 + (-640) * ((n+5 : Nat) : Int)) * ((-3) : Int)^(n+5) = 0 * ((312 + (-640) * ((n+4 : Nat) : Int)) * ((-3) : Int)^(n+4)) + 15 * ((312 + (-640) * ((n+3 : Nat) : Int)) * ((-3) : Int)^(n+3)) + (-10) * ((312 + (-640) * ((n+2 : Nat) : Int)) * ((-3) : Int)^(n+2)) + (-60) * ((312 + (-640) * ((n+1 : Nat) : Int)) * ((-3) : Int)^(n+1)) + 72 * ((312 + (-640) * (n : Int)) * ((-3) : Int)^n)
  simp only [Int.pow_add, Int.natCast_add]
  generalize ((-3) : Int)^n = p
  generalize (n : Int) = x
  grind

theorem sat_1 : Sat (fun n => (14688 + (-20355) * (n : Int) + 5175 * (n : Int)^2) * (2 : Int)^n) := by
  intro n
  show (14688 + (-20355) * ((n+5 : Nat) : Int) + 5175 * ((n+5 : Nat) : Int)^2) * (2 : Int)^(n+5) = 0 * ((14688 + (-20355) * ((n+4 : Nat) : Int) + 5175 * ((n+4 : Nat) : Int)^2) * (2 : Int)^(n+4)) + 15 * ((14688 + (-20355) * ((n+3 : Nat) : Int) + 5175 * ((n+3 : Nat) : Int)^2) * (2 : Int)^(n+3)) + (-10) * ((14688 + (-20355) * ((n+2 : Nat) : Int) + 5175 * ((n+2 : Nat) : Int)^2) * (2 : Int)^(n+2)) + (-60) * ((14688 + (-20355) * ((n+1 : Nat) : Int) + 5175 * ((n+1 : Nat) : Int)^2) * (2 : Int)^(n+1)) + 72 * ((14688 + (-20355) * (n : Int) + 5175 * (n : Int)^2) * (2 : Int)^n)
  simp only [Int.pow_add, Int.natCast_add]
  generalize (2 : Int)^n = p
  generalize (n : Int) = x
  grind

theorem closed_form (n : Nat) : 15000 * a n = (312 + (-640) * (n : Int)) * ((-3) : Int)^n + (14688 + (-20355) * (n : Int) + 5175 * (n : Int)^2) * (2 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Boi5

namespace Boi6

def a : Nat → Int
  | 0 => 3
  | 1 => 1
  | 2 => 4
  | 3 => 1
  | 4 => 5
  | 5 => 9
  | n+6 => 4 * a (n+5) + 6 * a (n+4) + (-32) * a (n+3) + (-1) * a (n+2) + 60 * a (n+1) + (-36) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+6) = 4 * f (n+5) + 6 * f (n+4) + (-32) * f (n+3) + (-1) * f (n+2) + 60 * f (n+1) + (-36) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 540 * f n) := by
  intro n
  show 540 * f (n+6) = 4 * (540 * f (n+5)) + 6 * (540 * f (n+4)) + (-32) * (540 * f (n+3)) + (-1) * (540 * f (n+2)) + 60 * (540 * f (n+1)) + (-36) * (540 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+6) + g (n+6) = 4 * (f (n+5) + g (n+5)) + 6 * (f (n+4) + g (n+4)) + (-32) * (f (n+3) + g (n+3)) + (-1) * (f (n+2) + g (n+2)) + 60 * (f (n+1) + g (n+1)) + (-36) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^6 = 4 * r^5 + 6 * r^4 + (-32) * r^3 + (-1) * r^2 + 60 * r^1 + (-36)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+6) = 4 * (m * r^(n+5)) + 6 * (m * r^(n+4)) + (-32) * (m * r^(n+3)) + (-1) * (m * r^(n+2)) + 60 * (m * r^(n+1)) + (-36) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) (b4 : f 4 = g 4) (b5 : f 5 = g 5) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) ∧ f (n+4) = g (n+4) ∧ f (n+5) = g (n+5) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3, b4, b5⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3, e4, e5⟩ := ih
      have hk : f (n+6) = g (n+6) := by
        rw [hf n, hg n, e0, e1, e2, e3, e4, e5]
      exact ⟨e1, e2, e3, e4, e5, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (416 + (-96) * (n : Int)) * ((-2) : Int)^n) := by
  intro n
  show (416 + (-96) * ((n+6 : Nat) : Int)) * ((-2) : Int)^(n+6) = 4 * ((416 + (-96) * ((n+5 : Nat) : Int)) * ((-2) : Int)^(n+5)) + 6 * ((416 + (-96) * ((n+4 : Nat) : Int)) * ((-2) : Int)^(n+4)) + (-32) * ((416 + (-96) * ((n+3 : Nat) : Int)) * ((-2) : Int)^(n+3)) + (-1) * ((416 + (-96) * ((n+2 : Nat) : Int)) * ((-2) : Int)^(n+2)) + 60 * ((416 + (-96) * ((n+1 : Nat) : Int)) * ((-2) : Int)^(n+1)) + (-36) * ((416 + (-96) * (n : Int)) * ((-2) : Int)^n)
  simp only [Int.pow_add, Int.natCast_add]
  generalize ((-2) : Int)^n = p
  generalize (n : Int) = x
  grind

theorem sat_1 : Sat (fun n => (1150 + (-105) * (n : Int)) * (1 : Int)^n) := by
  intro n
  show (1150 + (-105) * ((n+6 : Nat) : Int)) * (1 : Int)^(n+6) = 4 * ((1150 + (-105) * ((n+5 : Nat) : Int)) * (1 : Int)^(n+5)) + 6 * ((1150 + (-105) * ((n+4 : Nat) : Int)) * (1 : Int)^(n+4)) + (-32) * ((1150 + (-105) * ((n+3 : Nat) : Int)) * (1 : Int)^(n+3)) + (-1) * ((1150 + (-105) * ((n+2 : Nat) : Int)) * (1 : Int)^(n+2)) + 60 * ((1150 + (-105) * ((n+1 : Nat) : Int)) * (1 : Int)^(n+1)) + (-36) * ((1150 + (-105) * (n : Int)) * (1 : Int)^n)
  simp only [Int.pow_add, Int.natCast_add]
  generalize (1 : Int)^n = p
  generalize (n : Int) = x
  grind

theorem sat_2 : Sat (fun n => (54 + (-9) * (n : Int)) * (3 : Int)^n) := by
  intro n
  show (54 + (-9) * ((n+6 : Nat) : Int)) * (3 : Int)^(n+6) = 4 * ((54 + (-9) * ((n+5 : Nat) : Int)) * (3 : Int)^(n+5)) + 6 * ((54 + (-9) * ((n+4 : Nat) : Int)) * (3 : Int)^(n+4)) + (-32) * ((54 + (-9) * ((n+3 : Nat) : Int)) * (3 : Int)^(n+3)) + (-1) * ((54 + (-9) * ((n+2 : Nat) : Int)) * (3 : Int)^(n+2)) + 60 * ((54 + (-9) * ((n+1 : Nat) : Int)) * (3 : Int)^(n+1)) + (-36) * ((54 + (-9) * (n : Int)) * (3 : Int)^n)
  simp only [Int.pow_add, Int.natCast_add]
  generalize (3 : Int)^n = p
  generalize (n : Int) = x
  grind

theorem closed_form (n : Nat) : 540 * a n = (416 + (-96) * (n : Int)) * ((-2) : Int)^n + (1150 + (-105) * (n : Int)) * (1 : Int)^n + (54 + (-9) * (n : Int)) * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Boi6
