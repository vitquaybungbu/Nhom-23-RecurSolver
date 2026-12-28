-- Sinh tự động bởi RecurSolver (M7). Chỉ dùng Lean 4 lõi.
namespace Case001

def a : Nat → Int
  | 0 => 1
  | n+1 => (-4) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+1) = (-4) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+1) = (-4) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+1) + g (n+1) = (-4) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^1 = (-4)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+1) = (-4) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n := by
    intro n
    induction n with
    | zero => exact b0
    | succ n ih =>
      have e0 := ih
      have hk : f (n+1) = g (n+1) := by
        rw [hf n, hg n, e0]
      exact hk
  intro n
  exact block n

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 1 * ((-4) : Int)^n) :=
  sat_geo 1 (-4) (by decide)

theorem closed_form (n : Nat) : 1 * a n = 1 * ((-4) : Int)^n := by
  have h := uniq (sat_scale sat_a) sat_0 (by decide)
  exact h n

end Case001

namespace Case002

def a : Nat → Int
  | 0 => 7
  | n+1 => 4 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+1) = 4 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+1) = 4 * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+1) + g (n+1) = 4 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^1 = 4) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+1) = 4 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n := by
    intro n
    induction n with
    | zero => exact b0
    | succ n ih =>
      have e0 := ih
      have hk : f (n+1) = g (n+1) := by
        rw [hf n, hg n, e0]
      exact hk
  intro n
  exact block n

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 7 * (4 : Int)^n) :=
  sat_geo 7 4 (by decide)

theorem closed_form (n : Nat) : 1 * a n = 7 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) sat_0 (by decide)
  exact h n

end Case002

namespace Case003

def a : Nat → Int
  | 0 => -2
  | n+1 => (-4) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+1) = (-4) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+1) = (-4) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+1) + g (n+1) = (-4) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^1 = (-4)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+1) = (-4) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n := by
    intro n
    induction n with
    | zero => exact b0
    | succ n ih =>
      have e0 := ih
      have hk : f (n+1) = g (n+1) := by
        rw [hf n, hg n, e0]
      exact hk
  intro n
  exact block n

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-2) * ((-4) : Int)^n) :=
  sat_geo (-2) (-4) (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-2) * ((-4) : Int)^n := by
  have h := uniq (sat_scale sat_a) sat_0 (by decide)
  exact h n

end Case003

namespace Case004

def a : Nat → Int
  | 0 => 8
  | n+1 => 5 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+1) = 5 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+1) = 5 * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+1) + g (n+1) = 5 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^1 = 5) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+1) = 5 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n := by
    intro n
    induction n with
    | zero => exact b0
    | succ n ih =>
      have e0 := ih
      have hk : f (n+1) = g (n+1) := by
        rw [hf n, hg n, e0]
      exact hk
  intro n
  exact block n

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 8 * (5 : Int)^n) :=
  sat_geo 8 5 (by decide)

theorem closed_form (n : Nat) : 1 * a n = 8 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) sat_0 (by decide)
  exact h n

end Case004

namespace Case005

def a : Nat → Int
  | 0 => 9
  | n+1 => 2 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+1) = 2 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+1) = 2 * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+1) + g (n+1) = 2 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^1 = 2) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+1) = 2 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n := by
    intro n
    induction n with
    | zero => exact b0
    | succ n ih =>
      have e0 := ih
      have hk : f (n+1) = g (n+1) := by
        rw [hf n, hg n, e0]
      exact hk
  intro n
  exact block n

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 9 * (2 : Int)^n) :=
  sat_geo 9 2 (by decide)

theorem closed_form (n : Nat) : 1 * a n = 9 * (2 : Int)^n := by
  have h := uniq (sat_scale sat_a) sat_0 (by decide)
  exact h n

end Case005

namespace Case006

def a : Nat → Int
  | 0 => 6
  | n+1 => 4 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+1) = 4 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+1) = 4 * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+1) + g (n+1) = 4 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^1 = 4) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+1) = 4 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n := by
    intro n
    induction n with
    | zero => exact b0
    | succ n ih =>
      have e0 := ih
      have hk : f (n+1) = g (n+1) := by
        rw [hf n, hg n, e0]
      exact hk
  intro n
  exact block n

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 6 * (4 : Int)^n) :=
  sat_geo 6 4 (by decide)

theorem closed_form (n : Nat) : 1 * a n = 6 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) sat_0 (by decide)
  exact h n

end Case006

namespace Case007

def a : Nat → Int
  | 0 => 5
  | n+1 => 5 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+1) = 5 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+1) = 5 * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+1) + g (n+1) = 5 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^1 = 5) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+1) = 5 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n := by
    intro n
    induction n with
    | zero => exact b0
    | succ n ih =>
      have e0 := ih
      have hk : f (n+1) = g (n+1) := by
        rw [hf n, hg n, e0]
      exact hk
  intro n
  exact block n

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 5 * (5 : Int)^n) :=
  sat_geo 5 5 (by decide)

theorem closed_form (n : Nat) : 1 * a n = 5 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) sat_0 (by decide)
  exact h n

end Case007

namespace Case008

def a : Nat → Int
  | 0 => -9
  | n+1 => (-2) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+1) = (-2) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+1) = (-2) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+1) + g (n+1) = (-2) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^1 = (-2)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+1) = (-2) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n := by
    intro n
    induction n with
    | zero => exact b0
    | succ n ih =>
      have e0 := ih
      have hk : f (n+1) = g (n+1) := by
        rw [hf n, hg n, e0]
      exact hk
  intro n
  exact block n

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-9) * ((-2) : Int)^n) :=
  sat_geo (-9) (-2) (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-9) * ((-2) : Int)^n := by
  have h := uniq (sat_scale sat_a) sat_0 (by decide)
  exact h n

end Case008

namespace Case009

def a : Nat → Int
  | 0 => -7
  | n+1 => 5 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+1) = 5 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+1) = 5 * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+1) + g (n+1) = 5 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^1 = 5) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+1) = 5 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n := by
    intro n
    induction n with
    | zero => exact b0
    | succ n ih =>
      have e0 := ih
      have hk : f (n+1) = g (n+1) := by
        rw [hf n, hg n, e0]
      exact hk
  intro n
  exact block n

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-7) * (5 : Int)^n) :=
  sat_geo (-7) 5 (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-7) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) sat_0 (by decide)
  exact h n

end Case009

namespace Case010

def a : Nat → Int
  | 0 => 5
  | n+1 => (-4) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+1) = (-4) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+1) = (-4) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+1) + g (n+1) = (-4) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^1 = (-4)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+1) = (-4) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n := by
    intro n
    induction n with
    | zero => exact b0
    | succ n ih =>
      have e0 := ih
      have hk : f (n+1) = g (n+1) := by
        rw [hf n, hg n, e0]
      exact hk
  intro n
  exact block n

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 5 * ((-4) : Int)^n) :=
  sat_geo 5 (-4) (by decide)

theorem closed_form (n : Nat) : 1 * a n = 5 * ((-4) : Int)^n := by
  have h := uniq (sat_scale sat_a) sat_0 (by decide)
  exact h n

end Case010

namespace Case011

def a : Nat → Int
  | 0 => 1
  | 1 => -3
  | n+2 => (-2) * a (n+1) + 15 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = (-2) * f (n+1) + 15 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 4 * f n) := by
  intro n
  show 4 * f (n+2) = (-2) * (4 * f (n+1)) + 15 * (4 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = (-2) * (f (n+1) + g (n+1)) + 15 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = (-2) * r^1 + 15) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = (-2) * (m * r^(n+1)) + 15 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 3 * ((-5) : Int)^n) :=
  sat_geo 3 (-5) (by decide)

theorem sat_1 : Sat (fun n => 1 * (3 : Int)^n) :=
  sat_geo 1 3 (by decide)

theorem closed_form (n : Nat) : 4 * a n = 3 * ((-5) : Int)^n + 1 * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case011

namespace Case012

def a : Nat → Int
  | 0 => 2
  | 1 => 2
  | n+2 => 1 * a (n+1) + 2 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 1 * f (n+1) + 2 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 3 * f n) := by
  intro n
  show 3 * f (n+2) = 1 * (3 * f (n+1)) + 2 * (3 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 1 * (f (n+1) + g (n+1)) + 2 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 1 * r^1 + 2) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 1 * (m * r^(n+1)) + 2 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 2 * ((-1) : Int)^n) :=
  sat_geo 2 (-1) (by decide)

theorem sat_1 : Sat (fun n => 4 * (2 : Int)^n) :=
  sat_geo 4 2 (by decide)

theorem closed_form (n : Nat) : 3 * a n = 2 * ((-1) : Int)^n + 4 * (2 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case012

namespace Case013

def a : Nat → Int
  | 0 => -7
  | 1 => 1
  | n+2 => 6 * a (n+1) + (-8) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 6 * f (n+1) + (-8) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 2 * f n) := by
  intro n
  show 2 * f (n+2) = 6 * (2 * f (n+1)) + (-8) * (2 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 6 * (f (n+1) + g (n+1)) + (-8) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 6 * r^1 + (-8)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 6 * (m * r^(n+1)) + (-8) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-29) * (2 : Int)^n) :=
  sat_geo (-29) 2 (by decide)

theorem sat_1 : Sat (fun n => 15 * (4 : Int)^n) :=
  sat_geo 15 4 (by decide)

theorem closed_form (n : Nat) : 2 * a n = (-29) * (2 : Int)^n + 15 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case013

namespace Case014

def a : Nat → Int
  | 0 => 8
  | 1 => 0
  | n+2 => 0 * a (n+1) + 16 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 0 * f (n+1) + 16 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = 0 * (1 * f (n+1)) + 16 * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 0 * (f (n+1) + g (n+1)) + 16 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 0 * r^1 + 16) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 0 * (m * r^(n+1)) + 16 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 4 * ((-4) : Int)^n) :=
  sat_geo 4 (-4) (by decide)

theorem sat_1 : Sat (fun n => 4 * (4 : Int)^n) :=
  sat_geo 4 4 (by decide)

theorem closed_form (n : Nat) : 1 * a n = 4 * ((-4) : Int)^n + 4 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case014

namespace Case015

def a : Nat → Int
  | 0 => -5
  | 1 => 9
  | n+2 => 2 * a (n+1) + 3 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 2 * f (n+1) + 3 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = 2 * (1 * f (n+1)) + 3 * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 2 * (f (n+1) + g (n+1)) + 3 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 2 * r^1 + 3) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 2 * (m * r^(n+1)) + 3 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-6) * ((-1) : Int)^n) :=
  sat_geo (-6) (-1) (by decide)

theorem sat_1 : Sat (fun n => 1 * (3 : Int)^n) :=
  sat_geo 1 3 (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-6) * ((-1) : Int)^n + 1 * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case015

namespace Case016

def a : Nat → Int
  | 0 => 2
  | 1 => 2
  | n+2 => (-6) * a (n+1) + (-5) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = (-6) * f (n+1) + (-5) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = (-6) * (1 * f (n+1)) + (-5) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = (-6) * (f (n+1) + g (n+1)) + (-5) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = (-6) * r^1 + (-5)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = (-6) * (m * r^(n+1)) + (-5) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-1) * ((-5) : Int)^n) :=
  sat_geo (-1) (-5) (by decide)

theorem sat_1 : Sat (fun n => 3 * ((-1) : Int)^n) :=
  sat_geo 3 (-1) (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-1) * ((-5) : Int)^n + 3 * ((-1) : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case016

namespace Case017

def a : Nat → Int
  | 0 => -7
  | 1 => 3
  | n+2 => 5 * a (n+1) + (-6) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 5 * f (n+1) + (-6) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = 5 * (1 * f (n+1)) + (-6) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 5 * (f (n+1) + g (n+1)) + (-6) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 5 * r^1 + (-6)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 5 * (m * r^(n+1)) + (-6) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-24) * (2 : Int)^n) :=
  sat_geo (-24) 2 (by decide)

theorem sat_1 : Sat (fun n => 17 * (3 : Int)^n) :=
  sat_geo 17 3 (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-24) * (2 : Int)^n + 17 * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case017

namespace Case018

def a : Nat → Int
  | 0 => 6
  | 1 => -6
  | n+2 => 9 * a (n+1) + (-20) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 9 * f (n+1) + (-20) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = 9 * (1 * f (n+1)) + (-20) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 9 * (f (n+1) + g (n+1)) + (-20) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 9 * r^1 + (-20)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 9 * (m * r^(n+1)) + (-20) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 36 * (4 : Int)^n) :=
  sat_geo 36 4 (by decide)

theorem sat_1 : Sat (fun n => (-30) * (5 : Int)^n) :=
  sat_geo (-30) 5 (by decide)

theorem closed_form (n : Nat) : 1 * a n = 36 * (4 : Int)^n + (-30) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case018

namespace Case019

def a : Nat → Int
  | 0 => 6
  | 1 => 3
  | n+2 => 6 * a (n+1) + (-8) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 6 * f (n+1) + (-8) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 2 * f n) := by
  intro n
  show 2 * f (n+2) = 6 * (2 * f (n+1)) + (-8) * (2 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 6 * (f (n+1) + g (n+1)) + (-8) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 6 * r^1 + (-8)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 6 * (m * r^(n+1)) + (-8) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 21 * (2 : Int)^n) :=
  sat_geo 21 2 (by decide)

theorem sat_1 : Sat (fun n => (-9) * (4 : Int)^n) :=
  sat_geo (-9) 4 (by decide)

theorem closed_form (n : Nat) : 2 * a n = 21 * (2 : Int)^n + (-9) * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case019

namespace Case020

def a : Nat → Int
  | 0 => 4
  | 1 => 9
  | n+2 => 3 * a (n+1) + 4 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 3 * f (n+1) + 4 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 5 * f n) := by
  intro n
  show 5 * f (n+2) = 3 * (5 * f (n+1)) + 4 * (5 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 3 * (f (n+1) + g (n+1)) + 4 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 3 * r^1 + 4) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 3 * (m * r^(n+1)) + 4 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 7 * ((-1) : Int)^n) :=
  sat_geo 7 (-1) (by decide)

theorem sat_1 : Sat (fun n => 13 * (4 : Int)^n) :=
  sat_geo 13 4 (by decide)

theorem closed_form (n : Nat) : 5 * a n = 7 * ((-1) : Int)^n + 13 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case020

namespace Case021

def a : Nat → Int
  | 0 => 7
  | 1 => -9
  | n+2 => 7 * a (n+1) + (-12) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 7 * f (n+1) + (-12) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = 7 * (1 * f (n+1)) + (-12) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 7 * (f (n+1) + g (n+1)) + (-12) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 7 * r^1 + (-12)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 7 * (m * r^(n+1)) + (-12) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 37 * (3 : Int)^n) :=
  sat_geo 37 3 (by decide)

theorem sat_1 : Sat (fun n => (-30) * (4 : Int)^n) :=
  sat_geo (-30) 4 (by decide)

theorem closed_form (n : Nat) : 1 * a n = 37 * (3 : Int)^n + (-30) * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case021

namespace Case022

def a : Nat → Int
  | 0 => -5
  | 1 => -8
  | n+2 => 3 * a (n+1) + 10 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 3 * f (n+1) + 10 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 7 * f n) := by
  intro n
  show 7 * f (n+2) = 3 * (7 * f (n+1)) + 10 * (7 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 3 * (f (n+1) + g (n+1)) + 10 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 3 * r^1 + 10) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 3 * (m * r^(n+1)) + 10 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-17) * ((-2) : Int)^n) :=
  sat_geo (-17) (-2) (by decide)

theorem sat_1 : Sat (fun n => (-18) * (5 : Int)^n) :=
  sat_geo (-18) 5 (by decide)

theorem closed_form (n : Nat) : 7 * a n = (-17) * ((-2) : Int)^n + (-18) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case022

namespace Case023

def a : Nat → Int
  | 0 => 4
  | 1 => 6
  | n+2 => 0 * a (n+1) + 16 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 0 * f (n+1) + 16 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 4 * f n) := by
  intro n
  show 4 * f (n+2) = 0 * (4 * f (n+1)) + 16 * (4 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 0 * (f (n+1) + g (n+1)) + 16 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 0 * r^1 + 16) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 0 * (m * r^(n+1)) + 16 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 5 * ((-4) : Int)^n) :=
  sat_geo 5 (-4) (by decide)

theorem sat_1 : Sat (fun n => 11 * (4 : Int)^n) :=
  sat_geo 11 4 (by decide)

theorem closed_form (n : Nat) : 4 * a n = 5 * ((-4) : Int)^n + 11 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case023

namespace Case024

def a : Nat → Int
  | 0 => -2
  | 1 => -6
  | n+2 => 0 * a (n+1) + 9 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 0 * f (n+1) + 9 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = 0 * (1 * f (n+1)) + 9 * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 0 * (f (n+1) + g (n+1)) + 9 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 0 * r^1 + 9) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 0 * (m * r^(n+1)) + 9 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 0 * ((-3) : Int)^n) :=
  sat_geo 0 (-3) (by decide)

theorem sat_1 : Sat (fun n => (-2) * (3 : Int)^n) :=
  sat_geo (-2) 3 (by decide)

theorem closed_form (n : Nat) : 1 * a n = 0 * ((-3) : Int)^n + (-2) * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case024

namespace Case025

def a : Nat → Int
  | 0 => 8
  | 1 => -1
  | n+2 => 8 * a (n+1) + (-15) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 8 * f (n+1) + (-15) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 2 * f n) := by
  intro n
  show 2 * f (n+2) = 8 * (2 * f (n+1)) + (-15) * (2 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 8 * (f (n+1) + g (n+1)) + (-15) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 8 * r^1 + (-15)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 8 * (m * r^(n+1)) + (-15) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 41 * (3 : Int)^n) :=
  sat_geo 41 3 (by decide)

theorem sat_1 : Sat (fun n => (-25) * (5 : Int)^n) :=
  sat_geo (-25) 5 (by decide)

theorem closed_form (n : Nat) : 2 * a n = 41 * (3 : Int)^n + (-25) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case025

namespace Case026

def a : Nat → Int
  | 0 => 0
  | 1 => 8
  | n+2 => 6 * a (n+1) + (-8) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 6 * f (n+1) + (-8) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = 6 * (1 * f (n+1)) + (-8) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 6 * (f (n+1) + g (n+1)) + (-8) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 6 * r^1 + (-8)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 6 * (m * r^(n+1)) + (-8) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-4) * (2 : Int)^n) :=
  sat_geo (-4) 2 (by decide)

theorem sat_1 : Sat (fun n => 4 * (4 : Int)^n) :=
  sat_geo 4 4 (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-4) * (2 : Int)^n + 4 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case026

namespace Case027

def a : Nat → Int
  | 0 => 3
  | 1 => 4
  | n+2 => 7 * a (n+1) + (-12) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 7 * f (n+1) + (-12) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = 7 * (1 * f (n+1)) + (-12) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 7 * (f (n+1) + g (n+1)) + (-12) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 7 * r^1 + (-12)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 7 * (m * r^(n+1)) + (-12) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 8 * (3 : Int)^n) :=
  sat_geo 8 3 (by decide)

theorem sat_1 : Sat (fun n => (-5) * (4 : Int)^n) :=
  sat_geo (-5) 4 (by decide)

theorem closed_form (n : Nat) : 1 * a n = 8 * (3 : Int)^n + (-5) * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case027

namespace Case028

def a : Nat → Int
  | 0 => -1
  | 1 => -9
  | n+2 => (-3) * a (n+1) + (-2) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = (-3) * f (n+1) + (-2) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = (-3) * (1 * f (n+1)) + (-2) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = (-3) * (f (n+1) + g (n+1)) + (-2) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = (-3) * r^1 + (-2)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = (-3) * (m * r^(n+1)) + (-2) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 10 * ((-2) : Int)^n) :=
  sat_geo 10 (-2) (by decide)

theorem sat_1 : Sat (fun n => (-11) * ((-1) : Int)^n) :=
  sat_geo (-11) (-1) (by decide)

theorem closed_form (n : Nat) : 1 * a n = 10 * ((-2) : Int)^n + (-11) * ((-1) : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case028

namespace Case029

def a : Nat → Int
  | 0 => 5
  | 1 => 7
  | n+2 => (-8) * a (n+1) + (-15) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = (-8) * f (n+1) + (-15) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = (-8) * (1 * f (n+1)) + (-15) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = (-8) * (f (n+1) + g (n+1)) + (-15) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = (-8) * r^1 + (-15)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = (-8) * (m * r^(n+1)) + (-15) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-11) * ((-5) : Int)^n) :=
  sat_geo (-11) (-5) (by decide)

theorem sat_1 : Sat (fun n => 16 * ((-3) : Int)^n) :=
  sat_geo 16 (-3) (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-11) * ((-5) : Int)^n + 16 * ((-3) : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case029

namespace Case030

def a : Nat → Int
  | 0 => -3
  | 1 => -1
  | n+2 => 4 * a (n+1) + (-3) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 4 * f (n+1) + (-3) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = 4 * (1 * f (n+1)) + (-3) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 4 * (f (n+1) + g (n+1)) + (-3) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 4 * r^1 + (-3)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 4 * (m * r^(n+1)) + (-3) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-4) * (1 : Int)^n) :=
  sat_geo (-4) 1 (by decide)

theorem sat_1 : Sat (fun n => 1 * (3 : Int)^n) :=
  sat_geo 1 3 (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-4) * (1 : Int)^n + 1 * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case030

namespace Case031

def a : Nat → Int
  | 0 => 7
  | 1 => 6
  | n+2 => 8 * a (n+1) + (-15) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 8 * f (n+1) + (-15) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 2 * f n) := by
  intro n
  show 2 * f (n+2) = 8 * (2 * f (n+1)) + (-15) * (2 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 8 * (f (n+1) + g (n+1)) + (-15) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 8 * r^1 + (-15)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 8 * (m * r^(n+1)) + (-15) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 29 * (3 : Int)^n) :=
  sat_geo 29 3 (by decide)

theorem sat_1 : Sat (fun n => (-15) * (5 : Int)^n) :=
  sat_geo (-15) 5 (by decide)

theorem closed_form (n : Nat) : 2 * a n = 29 * (3 : Int)^n + (-15) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case031

namespace Case032

def a : Nat → Int
  | 0 => -8
  | 1 => 0
  | n+2 => 6 * a (n+1) + (-8) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 6 * f (n+1) + (-8) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = 6 * (1 * f (n+1)) + (-8) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 6 * (f (n+1) + g (n+1)) + (-8) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 6 * r^1 + (-8)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 6 * (m * r^(n+1)) + (-8) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-16) * (2 : Int)^n) :=
  sat_geo (-16) 2 (by decide)

theorem sat_1 : Sat (fun n => 8 * (4 : Int)^n) :=
  sat_geo 8 4 (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-16) * (2 : Int)^n + 8 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case032

namespace Case033

def a : Nat → Int
  | 0 => -6
  | 1 => 5
  | n+2 => 4 * a (n+1) + (-3) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 4 * f (n+1) + (-3) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 2 * f n) := by
  intro n
  show 2 * f (n+2) = 4 * (2 * f (n+1)) + (-3) * (2 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 4 * (f (n+1) + g (n+1)) + (-3) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 4 * r^1 + (-3)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 4 * (m * r^(n+1)) + (-3) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-23) * (1 : Int)^n) :=
  sat_geo (-23) 1 (by decide)

theorem sat_1 : Sat (fun n => 11 * (3 : Int)^n) :=
  sat_geo 11 3 (by decide)

theorem closed_form (n : Nat) : 2 * a n = (-23) * (1 : Int)^n + 11 * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case033

namespace Case034

def a : Nat → Int
  | 0 => 5
  | 1 => -4
  | n+2 => 3 * a (n+1) + 4 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 3 * f (n+1) + 4 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 5 * f n) := by
  intro n
  show 5 * f (n+2) = 3 * (5 * f (n+1)) + 4 * (5 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 3 * (f (n+1) + g (n+1)) + 4 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 3 * r^1 + 4) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 3 * (m * r^(n+1)) + 4 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 24 * ((-1) : Int)^n) :=
  sat_geo 24 (-1) (by decide)

theorem sat_1 : Sat (fun n => 1 * (4 : Int)^n) :=
  sat_geo 1 4 (by decide)

theorem closed_form (n : Nat) : 5 * a n = 24 * ((-1) : Int)^n + 1 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case034

namespace Case035

def a : Nat → Int
  | 0 => -7
  | 1 => -1
  | n+2 => 5 * a (n+1) + (-6) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 5 * f (n+1) + (-6) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = 5 * (1 * f (n+1)) + (-6) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 5 * (f (n+1) + g (n+1)) + (-6) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 5 * r^1 + (-6)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 5 * (m * r^(n+1)) + (-6) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-20) * (2 : Int)^n) :=
  sat_geo (-20) 2 (by decide)

theorem sat_1 : Sat (fun n => 13 * (3 : Int)^n) :=
  sat_geo 13 3 (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-20) * (2 : Int)^n + 13 * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case035

namespace Case036

def a : Nat → Int
  | 0 => -6
  | 1 => -3
  | n+2 => 4 * a (n+1) + (-3) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 4 * f (n+1) + (-3) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 2 * f n) := by
  intro n
  show 2 * f (n+2) = 4 * (2 * f (n+1)) + (-3) * (2 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 4 * (f (n+1) + g (n+1)) + (-3) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 4 * r^1 + (-3)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 4 * (m * r^(n+1)) + (-3) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-15) * (1 : Int)^n) :=
  sat_geo (-15) 1 (by decide)

theorem sat_1 : Sat (fun n => 3 * (3 : Int)^n) :=
  sat_geo 3 3 (by decide)

theorem closed_form (n : Nat) : 2 * a n = (-15) * (1 : Int)^n + 3 * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case036

namespace Case037

def a : Nat → Int
  | 0 => 5
  | 1 => -9
  | n+2 => (-1) * a (n+1) + 6 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = (-1) * f (n+1) + 6 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 5 * f n) := by
  intro n
  show 5 * f (n+2) = (-1) * (5 * f (n+1)) + 6 * (5 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = (-1) * (f (n+1) + g (n+1)) + 6 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = (-1) * r^1 + 6) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = (-1) * (m * r^(n+1)) + 6 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 19 * ((-3) : Int)^n) :=
  sat_geo 19 (-3) (by decide)

theorem sat_1 : Sat (fun n => 6 * (2 : Int)^n) :=
  sat_geo 6 2 (by decide)

theorem closed_form (n : Nat) : 5 * a n = 19 * ((-3) : Int)^n + 6 * (2 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case037

namespace Case038

def a : Nat → Int
  | 0 => 5
  | 1 => 9
  | n+2 => (-9) * a (n+1) + (-20) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = (-9) * f (n+1) + (-20) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = (-9) * (1 * f (n+1)) + (-20) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = (-9) * (f (n+1) + g (n+1)) + (-20) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = (-9) * r^1 + (-20)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = (-9) * (m * r^(n+1)) + (-20) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-29) * ((-5) : Int)^n) :=
  sat_geo (-29) (-5) (by decide)

theorem sat_1 : Sat (fun n => 34 * ((-4) : Int)^n) :=
  sat_geo 34 (-4) (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-29) * ((-5) : Int)^n + 34 * ((-4) : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case038

namespace Case039

def a : Nat → Int
  | 0 => -3
  | 1 => -2
  | n+2 => 0 * a (n+1) + 16 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 0 * f (n+1) + 16 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 4 * f n) := by
  intro n
  show 4 * f (n+2) = 0 * (4 * f (n+1)) + 16 * (4 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 0 * (f (n+1) + g (n+1)) + 16 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 0 * r^1 + 16) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 0 * (m * r^(n+1)) + 16 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-5) * ((-4) : Int)^n) :=
  sat_geo (-5) (-4) (by decide)

theorem sat_1 : Sat (fun n => (-7) * (4 : Int)^n) :=
  sat_geo (-7) 4 (by decide)

theorem closed_form (n : Nat) : 4 * a n = (-5) * ((-4) : Int)^n + (-7) * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case039

namespace Case040

def a : Nat → Int
  | 0 => 8
  | 1 => -1
  | n+2 => (-9) * a (n+1) + (-20) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = (-9) * f (n+1) + (-20) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = (-9) * (1 * f (n+1)) + (-20) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = (-9) * (f (n+1) + g (n+1)) + (-20) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = (-9) * r^1 + (-20)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = (-9) * (m * r^(n+1)) + (-20) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-31) * ((-5) : Int)^n) :=
  sat_geo (-31) (-5) (by decide)

theorem sat_1 : Sat (fun n => 39 * ((-4) : Int)^n) :=
  sat_geo 39 (-4) (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-31) * ((-5) : Int)^n + 39 * ((-4) : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case040

namespace Case041

def a : Nat → Int
  | 0 => -9
  | 1 => 1
  | n+2 => (-2) * a (n+1) + 3 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = (-2) * f (n+1) + 3 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 2 * f n) := by
  intro n
  show 2 * f (n+2) = (-2) * (2 * f (n+1)) + 3 * (2 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = (-2) * (f (n+1) + g (n+1)) + 3 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = (-2) * r^1 + 3) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = (-2) * (m * r^(n+1)) + 3 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-5) * ((-3) : Int)^n) :=
  sat_geo (-5) (-3) (by decide)

theorem sat_1 : Sat (fun n => (-13) * (1 : Int)^n) :=
  sat_geo (-13) 1 (by decide)

theorem closed_form (n : Nat) : 2 * a n = (-5) * ((-3) : Int)^n + (-13) * (1 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case041

namespace Case042

def a : Nat → Int
  | 0 => -5
  | 1 => 8
  | n+2 => 8 * a (n+1) + (-15) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 8 * f (n+1) + (-15) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 2 * f n) := by
  intro n
  show 2 * f (n+2) = 8 * (2 * f (n+1)) + (-15) * (2 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 8 * (f (n+1) + g (n+1)) + (-15) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 8 * r^1 + (-15)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 8 * (m * r^(n+1)) + (-15) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-33) * (3 : Int)^n) :=
  sat_geo (-33) 3 (by decide)

theorem sat_1 : Sat (fun n => 23 * (5 : Int)^n) :=
  sat_geo 23 5 (by decide)

theorem closed_form (n : Nat) : 2 * a n = (-33) * (3 : Int)^n + 23 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case042

namespace Case043

def a : Nat → Int
  | 0 => 9
  | 1 => -5
  | n+2 => 1 * a (n+1) + 6 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 1 * f (n+1) + 6 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 5 * f n) := by
  intro n
  show 5 * f (n+2) = 1 * (5 * f (n+1)) + 6 * (5 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 1 * (f (n+1) + g (n+1)) + 6 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 1 * r^1 + 6) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 1 * (m * r^(n+1)) + 6 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 32 * ((-2) : Int)^n) :=
  sat_geo 32 (-2) (by decide)

theorem sat_1 : Sat (fun n => 13 * (3 : Int)^n) :=
  sat_geo 13 3 (by decide)

theorem closed_form (n : Nat) : 5 * a n = 32 * ((-2) : Int)^n + 13 * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case043

namespace Case044

def a : Nat → Int
  | 0 => 0
  | 1 => -7
  | n+2 => 9 * a (n+1) + (-20) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 9 * f (n+1) + (-20) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = 9 * (1 * f (n+1)) + (-20) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 9 * (f (n+1) + g (n+1)) + (-20) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 9 * r^1 + (-20)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 9 * (m * r^(n+1)) + (-20) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 7 * (4 : Int)^n) :=
  sat_geo 7 4 (by decide)

theorem sat_1 : Sat (fun n => (-7) * (5 : Int)^n) :=
  sat_geo (-7) 5 (by decide)

theorem closed_form (n : Nat) : 1 * a n = 7 * (4 : Int)^n + (-7) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case044

namespace Case045

def a : Nat → Int
  | 0 => -5
  | 1 => 9
  | n+2 => (-1) * a (n+1) + 6 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = (-1) * f (n+1) + 6 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 5 * f n) := by
  intro n
  show 5 * f (n+2) = (-1) * (5 * f (n+1)) + 6 * (5 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = (-1) * (f (n+1) + g (n+1)) + 6 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = (-1) * r^1 + 6) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = (-1) * (m * r^(n+1)) + 6 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-19) * ((-3) : Int)^n) :=
  sat_geo (-19) (-3) (by decide)

theorem sat_1 : Sat (fun n => (-6) * (2 : Int)^n) :=
  sat_geo (-6) 2 (by decide)

theorem closed_form (n : Nat) : 5 * a n = (-19) * ((-3) : Int)^n + (-6) * (2 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case045

namespace Case046

def a : Nat → Int
  | 0 => 4
  | 1 => 3
  | n+2 => 3 * a (n+1) + 4 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 3 * f (n+1) + 4 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 5 * f n) := by
  intro n
  show 5 * f (n+2) = 3 * (5 * f (n+1)) + 4 * (5 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 3 * (f (n+1) + g (n+1)) + 4 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 3 * r^1 + 4) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 3 * (m * r^(n+1)) + 4 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 13 * ((-1) : Int)^n) :=
  sat_geo 13 (-1) (by decide)

theorem sat_1 : Sat (fun n => 7 * (4 : Int)^n) :=
  sat_geo 7 4 (by decide)

theorem closed_form (n : Nat) : 5 * a n = 13 * ((-1) : Int)^n + 7 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case046

namespace Case047

def a : Nat → Int
  | 0 => -3
  | 1 => 3
  | n+2 => 1 * a (n+1) + 12 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 1 * f (n+1) + 12 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 7 * f n) := by
  intro n
  show 7 * f (n+2) = 1 * (7 * f (n+1)) + 12 * (7 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 1 * (f (n+1) + g (n+1)) + 12 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 1 * r^1 + 12) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 1 * (m * r^(n+1)) + 12 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-15) * ((-3) : Int)^n) :=
  sat_geo (-15) (-3) (by decide)

theorem sat_1 : Sat (fun n => (-6) * (4 : Int)^n) :=
  sat_geo (-6) 4 (by decide)

theorem closed_form (n : Nat) : 7 * a n = (-15) * ((-3) : Int)^n + (-6) * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case047

namespace Case048

def a : Nat → Int
  | 0 => 3
  | 1 => -7
  | n+2 => (-9) * a (n+1) + (-20) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = (-9) * f (n+1) + (-20) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+2) = (-9) * (1 * f (n+1)) + (-20) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = (-9) * (f (n+1) + g (n+1)) + (-20) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = (-9) * r^1 + (-20)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = (-9) * (m * r^(n+1)) + (-20) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-5) * ((-5) : Int)^n) :=
  sat_geo (-5) (-5) (by decide)

theorem sat_1 : Sat (fun n => 8 * ((-4) : Int)^n) :=
  sat_geo 8 (-4) (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-5) * ((-5) : Int)^n + 8 * ((-4) : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case048

namespace Case049

def a : Nat → Int
  | 0 => 2
  | 1 => -9
  | n+2 => (-4) * a (n+1) + 5 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = (-4) * f (n+1) + 5 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 6 * f n) := by
  intro n
  show 6 * f (n+2) = (-4) * (6 * f (n+1)) + 5 * (6 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = (-4) * (f (n+1) + g (n+1)) + 5 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = (-4) * r^1 + 5) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = (-4) * (m * r^(n+1)) + 5 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 11 * ((-5) : Int)^n) :=
  sat_geo 11 (-5) (by decide)

theorem sat_1 : Sat (fun n => 1 * (1 : Int)^n) :=
  sat_geo 1 1 (by decide)

theorem closed_form (n : Nat) : 6 * a n = 11 * ((-5) : Int)^n + 1 * (1 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case049

namespace Case050

def a : Nat → Int
  | 0 => 6
  | 1 => 1
  | n+2 => (-1) * a (n+1) + 20 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = (-1) * f (n+1) + 20 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 9 * f n) := by
  intro n
  show 9 * f (n+2) = (-1) * (9 * f (n+1)) + 20 * (9 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = (-1) * (f (n+1) + g (n+1)) + 20 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = (-1) * r^1 + 20) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = (-1) * (m * r^(n+1)) + 20 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 23 * ((-5) : Int)^n) :=
  sat_geo 23 (-5) (by decide)

theorem sat_1 : Sat (fun n => 31 * (4 : Int)^n) :=
  sat_geo 31 4 (by decide)

theorem closed_form (n : Nat) : 9 * a n = 23 * ((-5) : Int)^n + 31 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case050

namespace Case051

def a : Nat → Int
  | 0 => 1
  | 1 => -6
  | n+2 => 2 * a (n+1) + 3 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 2 * f (n+1) + 3 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 4 * f n) := by
  intro n
  show 4 * f (n+2) = 2 * (4 * f (n+1)) + 3 * (4 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 2 * (f (n+1) + g (n+1)) + 3 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 2 * r^1 + 3) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 2 * (m * r^(n+1)) + 3 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 9 * ((-1) : Int)^n) :=
  sat_geo 9 (-1) (by decide)

theorem sat_1 : Sat (fun n => (-5) * (3 : Int)^n) :=
  sat_geo (-5) 3 (by decide)

theorem closed_form (n : Nat) : 4 * a n = 9 * ((-1) : Int)^n + (-5) * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case051

namespace Case052

def a : Nat → Int
  | 0 => 9
  | 1 => -4
  | n+2 => 8 * a (n+1) + (-15) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 8 * f (n+1) + (-15) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 2 * f n) := by
  intro n
  show 2 * f (n+2) = 8 * (2 * f (n+1)) + (-15) * (2 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 8 * (f (n+1) + g (n+1)) + (-15) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 8 * r^1 + (-15)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 8 * (m * r^(n+1)) + (-15) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 49 * (3 : Int)^n) :=
  sat_geo 49 3 (by decide)

theorem sat_1 : Sat (fun n => (-31) * (5 : Int)^n) :=
  sat_geo (-31) 5 (by decide)

theorem closed_form (n : Nat) : 2 * a n = 49 * (3 : Int)^n + (-31) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case052

namespace Case053

def a : Nat → Int
  | 0 => -3
  | 1 => 4
  | n+2 => 1 * a (n+1) + 12 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 1 * f (n+1) + 12 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 7 * f n) := by
  intro n
  show 7 * f (n+2) = 1 * (7 * f (n+1)) + 12 * (7 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 1 * (f (n+1) + g (n+1)) + 12 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 1 * r^1 + 12) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 1 * (m * r^(n+1)) + 12 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-16) * ((-3) : Int)^n) :=
  sat_geo (-16) (-3) (by decide)

theorem sat_1 : Sat (fun n => (-5) * (4 : Int)^n) :=
  sat_geo (-5) 4 (by decide)

theorem closed_form (n : Nat) : 7 * a n = (-16) * ((-3) : Int)^n + (-5) * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case053

namespace Case054

def a : Nat → Int
  | 0 => 5
  | 1 => -2
  | n+2 => 6 * a (n+1) + (-5) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 6 * f (n+1) + (-5) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 4 * f n) := by
  intro n
  show 4 * f (n+2) = 6 * (4 * f (n+1)) + (-5) * (4 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 6 * (f (n+1) + g (n+1)) + (-5) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 6 * r^1 + (-5)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 6 * (m * r^(n+1)) + (-5) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 27 * (1 : Int)^n) :=
  sat_geo 27 1 (by decide)

theorem sat_1 : Sat (fun n => (-7) * (5 : Int)^n) :=
  sat_geo (-7) 5 (by decide)

theorem closed_form (n : Nat) : 4 * a n = 27 * (1 : Int)^n + (-7) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case054

namespace Case055

def a : Nat → Int
  | 0 => 3
  | 1 => -8
  | n+2 => 0 * a (n+1) + 16 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+2) = 0 * f (n+1) + 16 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 2 * f n) := by
  intro n
  show 2 * f (n+2) = 0 * (2 * f (n+1)) + 16 * (2 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+2) + g (n+2) = 0 * (f (n+1) + g (n+1)) + 16 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^2 = 0 * r^1 + 16) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+2) = 0 * (m * r^(n+1)) + 16 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 5 * ((-4) : Int)^n) :=
  sat_geo 5 (-4) (by decide)

theorem sat_1 : Sat (fun n => 1 * (4 : Int)^n) :=
  sat_geo 1 4 (by decide)

theorem closed_form (n : Nat) : 2 * a n = 5 * ((-4) : Int)^n + 1 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add sat_0 sat_1) (by decide) (by decide)
  exact h n

end Case055

namespace Case056

def a : Nat → Int
  | 0 => 8
  | 1 => -8
  | 2 => 5
  | n+3 => (-10) * a (n+2) + (-31) * a (n+1) + (-30) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-10) * f (n+2) + (-31) * f (n+1) + (-30) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 6 * f n) := by
  intro n
  show 6 * f (n+3) = (-10) * (6 * f (n+2)) + (-31) * (6 * f (n+1)) + (-30) * (6 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-10) * (f (n+2) + g (n+2)) + (-31) * (f (n+1) + g (n+1)) + (-30) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-10) * r^2 + (-31) * r^1 + (-30)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-10) * (m * r^(n+2)) + (-31) * (m * r^(n+1)) + (-30) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 13 * ((-5) : Int)^n) :=
  sat_geo 13 (-5) (by decide)

theorem sat_1 : Sat (fun n => (-87) * ((-3) : Int)^n) :=
  sat_geo (-87) (-3) (by decide)

theorem sat_2 : Sat (fun n => 122 * ((-2) : Int)^n) :=
  sat_geo 122 (-2) (by decide)

theorem closed_form (n : Nat) : 6 * a n = 13 * ((-5) : Int)^n + (-87) * ((-3) : Int)^n + 122 * ((-2) : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case056

namespace Case057

def a : Nat → Int
  | 0 => -5
  | 1 => 7
  | 2 => -3
  | n+3 => (-4) * a (n+2) + 11 * a (n+1) + 30 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-4) * f (n+2) + 11 * f (n+1) + 30 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 30 * f n) := by
  intro n
  show 30 * f (n+3) = (-4) * (30 * f (n+2)) + 11 * (30 * f (n+1)) + 30 * (30 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-4) * (f (n+2) + g (n+2)) + 11 * (f (n+1) + g (n+1)) + 30 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-4) * r^2 + 11 * r^1 + 30) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-4) * (m * r^(n+2)) + 11 * (m * r^(n+1)) + 30 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 25 * ((-5) : Int)^n) :=
  sat_geo 25 (-5) (by decide)

theorem sat_1 : Sat (fun n => (-172) * ((-2) : Int)^n) :=
  sat_geo (-172) (-2) (by decide)

theorem sat_2 : Sat (fun n => (-3) * (3 : Int)^n) :=
  sat_geo (-3) 3 (by decide)

theorem closed_form (n : Nat) : 30 * a n = 25 * ((-5) : Int)^n + (-172) * ((-2) : Int)^n + (-3) * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case057

namespace Case058

def a : Nat → Int
  | 0 => -4
  | 1 => 3
  | 2 => -1
  | n+3 => 6 * a (n+2) + 7 * a (n+1) + (-60) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 6 * f (n+2) + 7 * f (n+1) + (-60) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 14 * f n) := by
  intro n
  show 14 * f (n+3) = 6 * (14 * f (n+2)) + 7 * (14 * f (n+1)) + (-60) * (14 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 6 * (f (n+2) + g (n+2)) + 7 * (f (n+1) + g (n+1)) + (-60) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 6 * r^2 + 7 * r^1 + (-60)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 6 * (m * r^(n+2)) + 7 * (m * r^(n+1)) + (-60) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-27) * ((-3) : Int)^n) :=
  sat_geo (-27) (-3) (by decide)

theorem sat_1 : Sat (fun n => (-106) * (4 : Int)^n) :=
  sat_geo (-106) 4 (by decide)

theorem sat_2 : Sat (fun n => 77 * (5 : Int)^n) :=
  sat_geo 77 5 (by decide)

theorem closed_form (n : Nat) : 14 * a n = (-27) * ((-3) : Int)^n + (-106) * (4 : Int)^n + 77 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case058

namespace Case059

def a : Nat → Int
  | 0 => -7
  | 1 => 3
  | 2 => 0
  | n+3 => 11 * a (n+2) + (-38) * a (n+1) + 40 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 11 * f (n+2) + (-38) * f (n+1) + 40 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 6 * f n) := by
  intro n
  show 6 * f (n+3) = 11 * (6 * f (n+2)) + (-38) * (6 * f (n+1)) + 40 * (6 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 11 * (f (n+2) + g (n+2)) + (-38) * (f (n+1) + g (n+1)) + 40 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 11 * r^2 + (-38) * r^1 + 40) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 11 * (m * r^(n+2)) + (-38) * (m * r^(n+1)) + 40 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-167) * (2 : Int)^n) :=
  sat_geo (-167) 2 (by decide)

theorem sat_1 : Sat (fun n => 273 * (4 : Int)^n) :=
  sat_geo 273 4 (by decide)

theorem sat_2 : Sat (fun n => (-148) * (5 : Int)^n) :=
  sat_geo (-148) 5 (by decide)

theorem closed_form (n : Nat) : 6 * a n = (-167) * (2 : Int)^n + 273 * (4 : Int)^n + (-148) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case059

namespace Case060

def a : Nat → Int
  | 0 => -1
  | 1 => 5
  | 2 => 6
  | n+3 => 3 * a (n+2) + 13 * a (n+1) + (-15) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 3 * f (n+2) + 13 * f (n+1) + (-15) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 32 * f n) := by
  intro n
  show 32 * f (n+3) = 3 * (32 * f (n+2)) + 13 * (32 * f (n+1)) + (-15) * (32 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 3 * (f (n+2) + g (n+2)) + 13 * (f (n+1) + g (n+1)) + (-15) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 3 * r^2 + 13 * r^1 + (-15)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 3 * (m * r^(n+2)) + 13 * (m * r^(n+1)) + (-15) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-29) * ((-3) : Int)^n) :=
  sat_geo (-29) (-3) (by decide)

theorem sat_1 : Sat (fun n => (-22) * (1 : Int)^n) :=
  sat_geo (-22) 1 (by decide)

theorem sat_2 : Sat (fun n => 19 * (5 : Int)^n) :=
  sat_geo 19 5 (by decide)

theorem closed_form (n : Nat) : 32 * a n = (-29) * ((-3) : Int)^n + (-22) * (1 : Int)^n + 19 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case060

namespace Case061

def a : Nat → Int
  | 0 => -4
  | 1 => 1
  | 2 => 7
  | n+3 => 4 * a (n+2) + (-1) * a (n+1) + (-6) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 4 * f (n+2) + (-1) * f (n+1) + (-6) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 6 * f n) := by
  intro n
  show 6 * f (n+3) = 4 * (6 * f (n+2)) + (-1) * (6 * f (n+1)) + (-6) * (6 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 4 * (f (n+2) + g (n+2)) + (-1) * (f (n+1) + g (n+1)) + (-6) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 4 * r^2 + (-1) * r^1 + (-6)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 4 * (m * r^(n+2)) + (-1) * (m * r^(n+1)) + (-6) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-11) * ((-1) : Int)^n) :=
  sat_geo (-11) (-1) (by decide)

theorem sat_1 : Sat (fun n => (-34) * (2 : Int)^n) :=
  sat_geo (-34) 2 (by decide)

theorem sat_2 : Sat (fun n => 21 * (3 : Int)^n) :=
  sat_geo 21 3 (by decide)

theorem closed_form (n : Nat) : 6 * a n = (-11) * ((-1) : Int)^n + (-34) * (2 : Int)^n + 21 * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case061

namespace Case062

def a : Nat → Int
  | 0 => 7
  | 1 => 7
  | 2 => -1
  | n+3 => 4 * a (n+2) + 17 * a (n+1) + (-60) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 4 * f (n+2) + 17 * f (n+1) + (-60) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 21 * f n) := by
  intro n
  show 21 * f (n+3) = 4 * (21 * f (n+2)) + 17 * (21 * f (n+1)) + (-60) * (21 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 4 * (f (n+2) + g (n+2)) + 17 * (f (n+1) + g (n+1)) + (-60) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 4 * r^2 + 17 * r^1 + (-60)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 4 * (m * r^(n+2)) + 17 * (m * r^(n+1)) + (-60) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 16 * ((-4) : Int)^n) :=
  sat_geo 16 (-4) (by decide)

theorem sat_1 : Sat (fun n => 222 * (3 : Int)^n) :=
  sat_geo 222 3 (by decide)

theorem sat_2 : Sat (fun n => (-91) * (5 : Int)^n) :=
  sat_geo (-91) 5 (by decide)

theorem closed_form (n : Nat) : 21 * a n = 16 * ((-4) : Int)^n + 222 * (3 : Int)^n + (-91) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case062

namespace Case063

def a : Nat → Int
  | 0 => -9
  | 1 => -7
  | 2 => 5
  | n+3 => (-2) * a (n+2) + 16 * a (n+1) + 32 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-2) * f (n+2) + 16 * f (n+1) + 32 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 48 * f n) := by
  intro n
  show 48 * f (n+3) = (-2) * (48 * f (n+2)) + 16 * (48 * f (n+1)) + 32 * (48 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-2) * (f (n+2) + g (n+2)) + 16 * (f (n+1) + g (n+1)) + 32 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-2) * r^2 + 16 * r^1 + 32) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-2) * (m * r^(n+2)) + 16 * (m * r^(n+1)) + 32 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 273 * ((-4) : Int)^n) :=
  sat_geo 273 (-4) (by decide)

theorem sat_1 : Sat (fun n => (-596) * ((-2) : Int)^n) :=
  sat_geo (-596) (-2) (by decide)

theorem sat_2 : Sat (fun n => (-109) * (4 : Int)^n) :=
  sat_geo (-109) 4 (by decide)

theorem closed_form (n : Nat) : 48 * a n = 273 * ((-4) : Int)^n + (-596) * ((-2) : Int)^n + (-109) * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case063

namespace Case064

def a : Nat → Int
  | 0 => -9
  | 1 => 2
  | 2 => -4
  | n+3 => 0 * a (n+2) + 7 * a (n+1) + (-6) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 0 * f (n+2) + 7 * f (n+1) + (-6) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 5 * f n) := by
  intro n
  show 5 * f (n+3) = 0 * (5 * f (n+2)) + 7 * (5 * f (n+1)) + (-6) * (5 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 0 * (f (n+2) + g (n+2)) + 7 * (f (n+1) + g (n+1)) + (-6) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 0 * r^2 + 7 * r^1 + (-6)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 0 * (m * r^(n+2)) + 7 * (m * r^(n+1)) + (-6) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-7) * ((-3) : Int)^n) :=
  sat_geo (-7) (-3) (by decide)

theorem sat_1 : Sat (fun n => (-65) * (1 : Int)^n) :=
  sat_geo (-65) 1 (by decide)

theorem sat_2 : Sat (fun n => 27 * (2 : Int)^n) :=
  sat_geo 27 2 (by decide)

theorem closed_form (n : Nat) : 5 * a n = (-7) * ((-3) : Int)^n + (-65) * (1 : Int)^n + 27 * (2 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case064

namespace Case065

def a : Nat → Int
  | 0 => -6
  | 1 => -1
  | 2 => 8
  | n+3 => 3 * a (n+2) + 6 * a (n+1) + (-8) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 3 * f (n+2) + 6 * f (n+1) + (-8) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 18 * f n) := by
  intro n
  show 18 * f (n+3) = 3 * (18 * f (n+2)) + 6 * (18 * f (n+1)) + (-8) * (18 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 3 * (f (n+2) + g (n+2)) + 6 * (f (n+1) + g (n+1)) + (-8) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 3 * r^2 + 6 * r^1 + (-8)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 3 * (m * r^(n+2)) + 6 * (m * r^(n+1)) + (-8) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-11) * ((-2) : Int)^n) :=
  sat_geo (-11) (-2) (by decide)

theorem sat_1 : Sat (fun n => (-116) * (1 : Int)^n) :=
  sat_geo (-116) 1 (by decide)

theorem sat_2 : Sat (fun n => 19 * (4 : Int)^n) :=
  sat_geo 19 4 (by decide)

theorem closed_form (n : Nat) : 18 * a n = (-11) * ((-2) : Int)^n + (-116) * (1 : Int)^n + 19 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case065

namespace Case066

def a : Nat → Int
  | 0 => 9
  | 1 => -1
  | 2 => 8
  | n+3 => 2 * a (n+2) + 13 * a (n+1) + 10 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 2 * f (n+2) + 13 * f (n+1) + 10 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 42 * f n) := by
  intro n
  show 42 * f (n+3) = 2 * (42 * f (n+2)) + 13 * (42 * f (n+1)) + 10 * (42 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 2 * (f (n+2) + g (n+2)) + 13 * (f (n+1) + g (n+1)) + 10 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 2 * r^2 + 13 * r^1 + 10) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 2 * (m * r^(n+2)) + 13 * (m * r^(n+1)) + 10 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-198) * ((-2) : Int)^n) :=
  sat_geo (-198) (-2) (by decide)

theorem sat_1 : Sat (fun n => 553 * ((-1) : Int)^n) :=
  sat_geo 553 (-1) (by decide)

theorem sat_2 : Sat (fun n => 23 * (5 : Int)^n) :=
  sat_geo 23 5 (by decide)

theorem closed_form (n : Nat) : 42 * a n = (-198) * ((-2) : Int)^n + 553 * ((-1) : Int)^n + 23 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case066

namespace Case067

def a : Nat → Int
  | 0 => -6
  | 1 => 4
  | 2 => -4
  | n+3 => (-8) * a (n+2) + (-19) * a (n+1) + (-12) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-8) * f (n+2) + (-19) * f (n+1) + (-12) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+3) = (-8) * (1 * f (n+2)) + (-19) * (1 * f (n+1)) + (-12) * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-8) * (f (n+2) + g (n+2)) + (-19) * (f (n+1) + g (n+1)) + (-12) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-8) * r^2 + (-19) * r^1 + (-12)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-8) * (m * r^(n+2)) + (-19) * (m * r^(n+1)) + (-12) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-2) * ((-4) : Int)^n) :=
  sat_geo (-2) (-4) (by decide)

theorem sat_1 : Sat (fun n => 4 * ((-3) : Int)^n) :=
  sat_geo 4 (-3) (by decide)

theorem sat_2 : Sat (fun n => (-8) * ((-1) : Int)^n) :=
  sat_geo (-8) (-1) (by decide)

theorem closed_form (n : Nat) : 1 * a n = (-2) * ((-4) : Int)^n + 4 * ((-3) : Int)^n + (-8) * ((-1) : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case067

namespace Case068

def a : Nat → Int
  | 0 => -4
  | 1 => -6
  | 2 => 7
  | n+3 => (-8) * a (n+2) + (-11) * a (n+1) + 20 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-8) * f (n+2) + (-11) * f (n+1) + 20 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 30 * f n) := by
  intro n
  show 30 * f (n+3) = (-8) * (30 * f (n+2)) + (-11) * (30 * f (n+1)) + 20 * (30 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-8) * (f (n+2) + g (n+2)) + (-11) * (f (n+1) + g (n+1)) + 20 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-8) * r^2 + (-11) * r^1 + 20) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-8) * (m * r^(n+2)) + (-11) * (m * r^(n+1)) + 20 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 25 * ((-5) : Int)^n) :=
  sat_geo 25 (-5) (by decide)

theorem sat_1 : Sat (fun n => (-18) * ((-4) : Int)^n) :=
  sat_geo (-18) (-4) (by decide)

theorem sat_2 : Sat (fun n => (-127) * (1 : Int)^n) :=
  sat_geo (-127) 1 (by decide)

theorem closed_form (n : Nat) : 30 * a n = 25 * ((-5) : Int)^n + (-18) * ((-4) : Int)^n + (-127) * (1 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case068

namespace Case069

def a : Nat → Int
  | 0 => 0
  | 1 => 1
  | 2 => -4
  | n+3 => (-4) * a (n+2) + 1 * a (n+1) + 4 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-4) * f (n+2) + 1 * f (n+1) + 4 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 30 * f n) := by
  intro n
  show 30 * f (n+3) = (-4) * (30 * f (n+2)) + 1 * (30 * f (n+1)) + 4 * (30 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-4) * (f (n+2) + g (n+2)) + 1 * (f (n+1) + g (n+1)) + 4 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-4) * r^2 + 1 * r^1 + 4) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-4) * (m * r^(n+2)) + 1 * (m * r^(n+1)) + 4 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-8) * ((-4) : Int)^n) :=
  sat_geo (-8) (-4) (by decide)

theorem sat_1 : Sat (fun n => 5 * ((-1) : Int)^n) :=
  sat_geo 5 (-1) (by decide)

theorem sat_2 : Sat (fun n => 3 * (1 : Int)^n) :=
  sat_geo 3 1 (by decide)

theorem closed_form (n : Nat) : 30 * a n = (-8) * ((-4) : Int)^n + 5 * ((-1) : Int)^n + 3 * (1 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case069

namespace Case070

def a : Nat → Int
  | 0 => -9
  | 1 => 4
  | 2 => -1
  | n+3 => 0 * a (n+2) + 21 * a (n+1) + 20 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 0 * f (n+2) + 21 * f (n+1) + 20 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 54 * f n) := by
  intro n
  show 54 * f (n+3) = 0 * (54 * f (n+2)) + 21 * (54 * f (n+1)) + 20 * (54 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 0 * (f (n+2) + g (n+2)) + 21 * (f (n+1) + g (n+1)) + 20 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 0 * r^2 + 21 * r^1 + 20) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 0 * (m * r^(n+2)) + 21 * (m * r^(n+1)) + 20 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 56 * ((-4) : Int)^n) :=
  sat_geo 56 (-4) (by decide)

theorem sat_1 : Sat (fun n => (-525) * ((-1) : Int)^n) :=
  sat_geo (-525) (-1) (by decide)

theorem sat_2 : Sat (fun n => (-17) * (5 : Int)^n) :=
  sat_geo (-17) 5 (by decide)

theorem closed_form (n : Nat) : 54 * a n = 56 * ((-4) : Int)^n + (-525) * ((-1) : Int)^n + (-17) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case070

namespace Case071

def a : Nat → Int
  | 0 => -6
  | 1 => -2
  | 2 => -9
  | n+3 => 1 * a (n+2) + 22 * a (n+1) + (-40) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 1 * f (n+2) + 22 * f (n+1) + (-40) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 14 * f n) := by
  intro n
  show 14 * f (n+3) = 1 * (14 * f (n+2)) + 22 * (14 * f (n+1)) + (-40) * (14 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 1 * (f (n+2) + g (n+2)) + 22 * (f (n+1) + g (n+1)) + (-40) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 1 * r^2 + 22 * r^1 + (-40)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 1 * (m * r^(n+2)) + 22 * (m * r^(n+1)) + (-40) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-10) * ((-5) : Int)^n) :=
  sat_geo (-10) (-5) (by decide)

theorem sat_1 : Sat (fun n => (-109) * (2 : Int)^n) :=
  sat_geo (-109) 2 (by decide)

theorem sat_2 : Sat (fun n => 35 * (4 : Int)^n) :=
  sat_geo 35 4 (by decide)

theorem closed_form (n : Nat) : 14 * a n = (-10) * ((-5) : Int)^n + (-109) * (2 : Int)^n + 35 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case071

namespace Case072

def a : Nat → Int
  | 0 => 8
  | 1 => 9
  | 2 => 2
  | n+3 => (-1) * a (n+2) + 16 * a (n+1) + 16 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-1) * f (n+2) + 16 * f (n+1) + 16 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 40 * f n) := by
  intro n
  show 40 * f (n+3) = (-1) * (40 * f (n+2)) + 16 * (40 * f (n+1)) + 16 * (40 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-1) * (f (n+2) + g (n+2)) + 16 * (f (n+1) + g (n+1)) + 16 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-1) * r^2 + 16 * r^1 + 16) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-1) * (m * r^(n+2)) + 16 * (m * r^(n+1)) + 16 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-95) * ((-4) : Int)^n) :=
  sat_geo (-95) (-4) (by decide)

theorem sat_1 : Sat (fun n => 336 * ((-1) : Int)^n) :=
  sat_geo 336 (-1) (by decide)

theorem sat_2 : Sat (fun n => 79 * (4 : Int)^n) :=
  sat_geo 79 4 (by decide)

theorem closed_form (n : Nat) : 40 * a n = (-95) * ((-4) : Int)^n + 336 * ((-1) : Int)^n + 79 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case072

namespace Case073

def a : Nat → Int
  | 0 => 3
  | 1 => 1
  | 2 => -3
  | n+3 => (-1) * a (n+2) + 17 * a (n+1) + (-15) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-1) * f (n+2) + 17 * f (n+1) + (-15) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 24 * f n) := by
  intro n
  show 24 * f (n+3) = (-1) * (24 * f (n+2)) + 17 * (24 * f (n+1)) + (-15) * (24 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-1) * (f (n+2) + g (n+2)) + 17 * (f (n+1) + g (n+1)) + (-15) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-1) * r^2 + 17 * r^1 + (-15)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-1) * (m * r^(n+2)) + 17 * (m * r^(n+1)) + (-15) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 1 * ((-5) : Int)^n) :=
  sat_geo 1 (-5) (by decide)

theorem sat_1 : Sat (fun n => 92 * (1 : Int)^n) :=
  sat_geo 92 1 (by decide)

theorem sat_2 : Sat (fun n => (-21) * (3 : Int)^n) :=
  sat_geo (-21) 3 (by decide)

theorem closed_form (n : Nat) : 24 * a n = 1 * ((-5) : Int)^n + 92 * (1 : Int)^n + (-21) * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case073

namespace Case074

def a : Nat → Int
  | 0 => -6
  | 1 => 2
  | 2 => 7
  | n+3 => 10 * a (n+2) + (-31) * a (n+1) + 30 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 10 * f (n+2) + (-31) * f (n+1) + 30 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 2 * f n) := by
  intro n
  show 2 * f (n+3) = 10 * (2 * f (n+2)) + (-31) * (2 * f (n+1)) + 30 * (2 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 10 * (f (n+2) + g (n+2)) + (-31) * (f (n+1) + g (n+1)) + 30 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 10 * r^2 + (-31) * r^1 + 30) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 10 * (m * r^(n+2)) + (-31) * (m * r^(n+1)) + 30 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-66) * (2 : Int)^n) :=
  sat_geo (-66) 2 (by decide)

theorem sat_1 : Sat (fun n => 67 * (3 : Int)^n) :=
  sat_geo 67 3 (by decide)

theorem sat_2 : Sat (fun n => (-13) * (5 : Int)^n) :=
  sat_geo (-13) 5 (by decide)

theorem closed_form (n : Nat) : 2 * a n = (-66) * (2 : Int)^n + 67 * (3 : Int)^n + (-13) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case074

namespace Case075

def a : Nat → Int
  | 0 => 2
  | 1 => -8
  | 2 => 4
  | n+3 => 6 * a (n+2) + (-3) * a (n+1) + (-10) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 6 * f (n+2) + (-3) * f (n+1) + (-10) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 9 * f n) := by
  intro n
  show 9 * f (n+3) = 6 * (9 * f (n+2)) + (-3) * (9 * f (n+1)) + (-10) * (9 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 6 * (f (n+2) + g (n+2)) + (-3) * (f (n+1) + g (n+1)) + (-10) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 6 * r^2 + (-3) * r^1 + (-10)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 6 * (m * r^(n+2)) + (-3) * (m * r^(n+1)) + (-10) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 40 * ((-1) : Int)^n) :=
  sat_geo 40 (-1) (by decide)

theorem sat_1 : Sat (fun n => (-26) * (2 : Int)^n) :=
  sat_geo (-26) 2 (by decide)

theorem sat_2 : Sat (fun n => 4 * (5 : Int)^n) :=
  sat_geo 4 5 (by decide)

theorem closed_form (n : Nat) : 9 * a n = 40 * ((-1) : Int)^n + (-26) * (2 : Int)^n + 4 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case075

namespace Case076

def a : Nat → Int
  | 0 => 0
  | 1 => -6
  | 2 => 0
  | n+3 => (-5) * a (n+2) + 1 * a (n+1) + 5 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-5) * f (n+2) + 1 * f (n+1) + 5 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1 * f n) := by
  intro n
  show 1 * f (n+3) = (-5) * (1 * f (n+2)) + 1 * (1 * f (n+1)) + 5 * (1 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-5) * (f (n+2) + g (n+2)) + 1 * (f (n+1) + g (n+1)) + 5 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-5) * r^2 + 1 * r^1 + 5) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-5) * (m * r^(n+2)) + 1 * (m * r^(n+1)) + 5 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 0 * ((-5) : Int)^n) :=
  sat_geo 0 (-5) (by decide)

theorem sat_1 : Sat (fun n => 3 * ((-1) : Int)^n) :=
  sat_geo 3 (-1) (by decide)

theorem sat_2 : Sat (fun n => (-3) * (1 : Int)^n) :=
  sat_geo (-3) 1 (by decide)

theorem closed_form (n : Nat) : 1 * a n = 0 * ((-5) : Int)^n + 3 * ((-1) : Int)^n + (-3) * (1 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case076

namespace Case077

def a : Nat → Int
  | 0 => 8
  | 1 => 1
  | 2 => -3
  | n+3 => (-2) * a (n+2) + 13 * a (n+1) + (-10) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-2) * f (n+2) + 13 * f (n+1) + (-10) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 21 * f n) := by
  intro n
  show 21 * f (n+3) = (-2) * (21 * f (n+2)) + 13 * (21 * f (n+1)) + (-10) * (21 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-2) * (f (n+2) + g (n+2)) + 13 * (f (n+1) + g (n+1)) + (-10) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-2) * r^2 + 13 * r^1 + (-10)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-2) * (m * r^(n+2)) + 13 * (m * r^(n+1)) + (-10) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 5 * ((-5) : Int)^n) :=
  sat_geo 5 (-5) (by decide)

theorem sat_1 : Sat (fun n => 280 * (1 : Int)^n) :=
  sat_geo 280 1 (by decide)

theorem sat_2 : Sat (fun n => (-117) * (2 : Int)^n) :=
  sat_geo (-117) 2 (by decide)

theorem closed_form (n : Nat) : 21 * a n = 5 * ((-5) : Int)^n + 280 * (1 : Int)^n + (-117) * (2 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case077

namespace Case078

def a : Nat → Int
  | 0 => -4
  | 1 => -6
  | 2 => -6
  | n+3 => (-5) * a (n+2) + 16 * a (n+1) + 80 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-5) * f (n+2) + 16 * f (n+1) + 80 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 18 * f n) := by
  intro n
  show 18 * f (n+3) = (-5) * (18 * f (n+2)) + 16 * (18 * f (n+1)) + 80 * (18 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-5) * (f (n+2) + g (n+2)) + 16 * (f (n+1) + g (n+1)) + 80 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-5) * r^2 + 16 * r^1 + 80) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-5) * (m * r^(n+2)) + 16 * (m * r^(n+1)) + 80 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 116 * ((-5) : Int)^n) :=
  sat_geo 116 (-5) (by decide)

theorem sat_1 : Sat (fun n => (-153) * ((-4) : Int)^n) :=
  sat_geo (-153) (-4) (by decide)

theorem sat_2 : Sat (fun n => (-35) * (4 : Int)^n) :=
  sat_geo (-35) 4 (by decide)

theorem closed_form (n : Nat) : 18 * a n = 116 * ((-5) : Int)^n + (-153) * ((-4) : Int)^n + (-35) * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case078

namespace Case079

def a : Nat → Int
  | 0 => 0
  | 1 => -9
  | 2 => 4
  | n+3 => (-7) * a (n+2) + (-7) * a (n+1) + 15 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-7) * f (n+2) + (-7) * f (n+1) + 15 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 6 * f n) := by
  intro n
  show 6 * f (n+3) = (-7) * (6 * f (n+2)) + (-7) * (6 * f (n+1)) + 15 * (6 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-7) * (f (n+2) + g (n+2)) + (-7) * (f (n+1) + g (n+1)) + 15 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-7) * r^2 + (-7) * r^1 + 15) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-7) * (m * r^(n+2)) + (-7) * (m * r^(n+1)) + 15 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-7) * ((-5) : Int)^n) :=
  sat_geo (-7) (-5) (by decide)

theorem sat_1 : Sat (fun n => 24 * ((-3) : Int)^n) :=
  sat_geo 24 (-3) (by decide)

theorem sat_2 : Sat (fun n => (-17) * (1 : Int)^n) :=
  sat_geo (-17) 1 (by decide)

theorem closed_form (n : Nat) : 6 * a n = (-7) * ((-5) : Int)^n + 24 * ((-3) : Int)^n + (-17) * (1 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case079

namespace Case080

def a : Nat → Int
  | 0 => 4
  | 1 => 3
  | 2 => 3
  | n+3 => 3 * a (n+2) + 13 * a (n+1) + (-15) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 3 * f (n+2) + 13 * f (n+1) + (-15) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 32 * f n) := by
  intro n
  show 32 * f (n+3) = 3 * (32 * f (n+2)) + 13 * (32 * f (n+1)) + (-15) * (32 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 3 * (f (n+2) + g (n+2)) + 13 * (f (n+1) + g (n+1)) + (-15) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 3 * r^2 + 13 * r^1 + (-15)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 3 * (m * r^(n+2)) + 13 * (m * r^(n+1)) + (-15) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 5 * ((-3) : Int)^n) :=
  sat_geo 5 (-3) (by decide)

theorem sat_1 : Sat (fun n => 126 * (1 : Int)^n) :=
  sat_geo 126 1 (by decide)

theorem sat_2 : Sat (fun n => (-3) * (5 : Int)^n) :=
  sat_geo (-3) 5 (by decide)

theorem closed_form (n : Nat) : 32 * a n = 5 * ((-3) : Int)^n + 126 * (1 : Int)^n + (-3) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case080

namespace Case081

def a : Nat → Int
  | 0 => -5
  | 1 => -4
  | 2 => 8
  | n+3 => 5 * a (n+2) + 4 * a (n+1) + (-20) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 5 * f (n+2) + 4 * f (n+1) + (-20) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 6 * f n) := by
  intro n
  show 6 * f (n+3) = 5 * (6 * f (n+2)) + 4 * (6 * f (n+1)) + (-20) * (6 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 5 * (f (n+2) + g (n+2)) + 4 * (f (n+1) + g (n+1)) + (-20) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 5 * r^2 + 4 * r^1 + (-20)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 5 * (m * r^(n+2)) + 4 * (m * r^(n+1)) + (-20) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-3) * ((-2) : Int)^n) :=
  sat_geo (-3) (-2) (by decide)

theorem sat_1 : Sat (fun n => (-35) * (2 : Int)^n) :=
  sat_geo (-35) 2 (by decide)

theorem sat_2 : Sat (fun n => 8 * (5 : Int)^n) :=
  sat_geo 8 5 (by decide)

theorem closed_form (n : Nat) : 6 * a n = (-3) * ((-2) : Int)^n + (-35) * (2 : Int)^n + 8 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case081

namespace Case082

def a : Nat → Int
  | 0 => -1
  | 1 => -5
  | 2 => -2
  | n+3 => 1 * a (n+2) + 22 * a (n+1) + (-40) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 1 * f (n+2) + 22 * f (n+1) + (-40) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 126 * f n) := by
  intro n
  show 126 * f (n+3) = 1 * (126 * f (n+2)) + 22 * (126 * f (n+1)) + (-40) * (126 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 1 * (f (n+2) + g (n+2)) + 22 * (f (n+1) + g (n+1)) + (-40) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 1 * r^2 + 22 * r^1 + (-40)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 1 * (m * r^(n+2)) + 22 * (m * r^(n+1)) + (-40) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 40 * ((-5) : Int)^n) :=
  sat_geo 40 (-5) (by decide)

theorem sat_1 : Sat (fun n => (-117) * (2 : Int)^n) :=
  sat_geo (-117) 2 (by decide)

theorem sat_2 : Sat (fun n => (-49) * (4 : Int)^n) :=
  sat_geo (-49) 4 (by decide)

theorem closed_form (n : Nat) : 126 * a n = 40 * ((-5) : Int)^n + (-117) * (2 : Int)^n + (-49) * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case082

namespace Case083

def a : Nat → Int
  | 0 => 8
  | 1 => 6
  | 2 => 4
  | n+3 => (-1) * a (n+2) + 25 * a (n+1) + 25 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-1) * f (n+2) + 25 * f (n+1) + 25 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 6 * f n) := by
  intro n
  show 6 * f (n+3) = (-1) * (6 * f (n+2)) + 25 * (6 * f (n+1)) + 25 * (6 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-1) * (f (n+2) + g (n+2)) + 25 * (f (n+1) + g (n+1)) + 25 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-1) * r^2 + 25 * r^1 + 25) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-1) * (m * r^(n+2)) + 25 * (m * r^(n+1)) + 25 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-9) * ((-5) : Int)^n) :=
  sat_geo (-9) (-5) (by decide)

theorem sat_1 : Sat (fun n => 49 * ((-1) : Int)^n) :=
  sat_geo 49 (-1) (by decide)

theorem sat_2 : Sat (fun n => 8 * (5 : Int)^n) :=
  sat_geo 8 5 (by decide)

theorem closed_form (n : Nat) : 6 * a n = (-9) * ((-5) : Int)^n + 49 * ((-1) : Int)^n + 8 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case083

namespace Case084

def a : Nat → Int
  | 0 => 9
  | 1 => -7
  | 2 => -4
  | n+3 => (-3) * a (n+2) + 1 * a (n+1) + 3 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-3) * f (n+2) + 1 * f (n+1) + 3 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 8 * f n) := by
  intro n
  show 8 * f (n+3) = (-3) * (8 * f (n+2)) + 1 * (8 * f (n+1)) + 3 * (8 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-3) * (f (n+2) + g (n+2)) + 1 * (f (n+1) + g (n+1)) + 3 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-3) * r^2 + 1 * r^1 + 3) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-3) * (m * r^(n+2)) + 1 * (m * r^(n+1)) + 3 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-13) * ((-3) : Int)^n) :=
  sat_geo (-13) (-3) (by decide)

theorem sat_1 : Sat (fun n => 90 * ((-1) : Int)^n) :=
  sat_geo 90 (-1) (by decide)

theorem sat_2 : Sat (fun n => (-5) * (1 : Int)^n) :=
  sat_geo (-5) 1 (by decide)

theorem closed_form (n : Nat) : 8 * a n = (-13) * ((-3) : Int)^n + 90 * ((-1) : Int)^n + (-5) * (1 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case084

namespace Case085

def a : Nat → Int
  | 0 => 1
  | 1 => 7
  | 2 => 1
  | n+3 => (-2) * a (n+2) + 19 * a (n+1) + 20 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-2) * f (n+2) + 19 * f (n+1) + 20 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 15 * f n) := by
  intro n
  show 15 * f (n+3) = (-2) * (15 * f (n+2)) + 19 * (15 * f (n+1)) + 20 * (15 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-2) * (f (n+2) + g (n+2)) + 19 * (f (n+1) + g (n+1)) + 20 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-2) * r^2 + 19 * r^1 + 20) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-2) * (m * r^(n+2)) + 19 * (m * r^(n+1)) + 20 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-10) * ((-5) : Int)^n) :=
  sat_geo (-10) (-5) (by decide)

theorem sat_1 : Sat (fun n => 9 * ((-1) : Int)^n) :=
  sat_geo 9 (-1) (by decide)

theorem sat_2 : Sat (fun n => 16 * (4 : Int)^n) :=
  sat_geo 16 4 (by decide)

theorem closed_form (n : Nat) : 15 * a n = (-10) * ((-5) : Int)^n + 9 * ((-1) : Int)^n + 16 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case085

namespace Case086

def a : Nat → Int
  | 0 => 6
  | 1 => -8
  | 2 => -2
  | n+3 => (-2) * a (n+2) + 25 * a (n+1) + 50 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-2) * f (n+2) + 25 * f (n+1) + 50 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 105 * f n) := by
  intro n
  show 105 * f (n+3) = (-2) * (105 * f (n+2)) + 25 * (105 * f (n+1)) + 50 * (105 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-2) * (f (n+2) + g (n+2)) + 25 * (f (n+1) + g (n+1)) + 50 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-2) * r^2 + 25 * r^1 + 50) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-2) * (m * r^(n+2)) + 25 * (m * r^(n+1)) + 50 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-133) * ((-5) : Int)^n) :=
  sat_geo (-133) (-5) (by decide)

theorem sat_1 : Sat (fun n => 760 * ((-2) : Int)^n) :=
  sat_geo 760 (-2) (by decide)

theorem sat_2 : Sat (fun n => 3 * (5 : Int)^n) :=
  sat_geo 3 5 (by decide)

theorem closed_form (n : Nat) : 105 * a n = (-133) * ((-5) : Int)^n + 760 * ((-2) : Int)^n + 3 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case086

namespace Case087

def a : Nat → Int
  | 0 => 2
  | 1 => -2
  | 2 => 8
  | n+3 => 3 * a (n+2) + 10 * a (n+1) + (-24) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 3 * f (n+2) + 10 * f (n+1) + (-24) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 35 * f n) := by
  intro n
  show 35 * f (n+3) = 3 * (35 * f (n+2)) + 10 * (35 * f (n+1)) + (-24) * (35 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 3 * (f (n+2) + g (n+2)) + 10 * (f (n+1) + g (n+1)) + (-24) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 3 * r^2 + 10 * r^1 + (-24)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 3 * (m * r^(n+2)) + 10 * (m * r^(n+1)) + (-24) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 36 * ((-3) : Int)^n) :=
  sat_geo 36 (-3) (by decide)

theorem sat_1 : Sat (fun n => 49 * (2 : Int)^n) :=
  sat_geo 49 2 (by decide)

theorem sat_2 : Sat (fun n => (-15) * (4 : Int)^n) :=
  sat_geo (-15) 4 (by decide)

theorem closed_form (n : Nat) : 35 * a n = 36 * ((-3) : Int)^n + 49 * (2 : Int)^n + (-15) * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case087

namespace Case088

def a : Nat → Int
  | 0 => 2
  | 1 => 2
  | 2 => 5
  | n+3 => (-2) * a (n+2) + 1 * a (n+1) + 2 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = (-2) * f (n+2) + 1 * f (n+1) + 2 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 2 * f n) := by
  intro n
  show 2 * f (n+3) = (-2) * (2 * f (n+2)) + 1 * (2 * f (n+1)) + 2 * (2 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = (-2) * (f (n+2) + g (n+2)) + 1 * (f (n+1) + g (n+1)) + 2 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = (-2) * r^2 + 1 * r^1 + 2) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = (-2) * (m * r^(n+2)) + 1 * (m * r^(n+1)) + 2 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 2 * ((-2) : Int)^n) :=
  sat_geo 2 (-2) (by decide)

theorem sat_1 : Sat (fun n => (-3) * ((-1) : Int)^n) :=
  sat_geo (-3) (-1) (by decide)

theorem sat_2 : Sat (fun n => 5 * (1 : Int)^n) :=
  sat_geo 5 1 (by decide)

theorem closed_form (n : Nat) : 2 * a n = 2 * ((-2) : Int)^n + (-3) * ((-1) : Int)^n + 5 * (1 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case088

namespace Case089

def a : Nat → Int
  | 0 => 9
  | 1 => 0
  | 2 => -3
  | n+3 => 12 * a (n+2) + (-47) * a (n+1) + 60 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 12 * f (n+2) + (-47) * f (n+1) + 60 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 2 * f n) := by
  intro n
  show 2 * f (n+3) = 12 * (2 * f (n+2)) + (-47) * (2 * f (n+1)) + 60 * (2 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 12 * (f (n+2) + g (n+2)) + (-47) * (f (n+1) + g (n+1)) + 60 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 12 * r^2 + (-47) * r^1 + 60) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 12 * (m * r^(n+2)) + (-47) * (m * r^(n+1)) + 60 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 177 * (3 : Int)^n) :=
  sat_geo 177 3 (by decide)

theorem sat_1 : Sat (fun n => (-264) * (4 : Int)^n) :=
  sat_geo (-264) 4 (by decide)

theorem sat_2 : Sat (fun n => 105 * (5 : Int)^n) :=
  sat_geo 105 5 (by decide)

theorem closed_form (n : Nat) : 2 * a n = 177 * (3 : Int)^n + (-264) * (4 : Int)^n + 105 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case089

namespace Case090

def a : Nat → Int
  | 0 => 6
  | 1 => -9
  | 2 => 2
  | n+3 => 4 * a (n+2) + 11 * a (n+1) + (-30) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+3) = 4 * f (n+2) + 11 * f (n+1) + (-30) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 24 * f n) := by
  intro n
  show 24 * f (n+3) = 4 * (24 * f (n+2)) + 11 * (24 * f (n+1)) + (-30) * (24 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+3) + g (n+3) = 4 * (f (n+2) + g (n+2)) + 11 * (f (n+1) + g (n+1)) + (-30) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^3 = 4 * r^2 + 11 * r^1 + (-30)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+3) = 4 * (m * r^(n+2)) + 11 * (m * r^(n+1)) + (-30) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 75 * ((-3) : Int)^n) :=
  sat_geo 75 (-3) (by decide)

theorem sat_1 : Sat (fun n => 112 * (2 : Int)^n) :=
  sat_geo 112 2 (by decide)

theorem sat_2 : Sat (fun n => (-43) * (5 : Int)^n) :=
  sat_geo (-43) 5 (by decide)

theorem closed_form (n : Nat) : 24 * a n = 75 * ((-3) : Int)^n + 112 * (2 : Int)^n + (-43) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add sat_0 sat_1) sat_2) (by decide) (by decide) (by decide)
  exact h n

end Case090

namespace Case091

def a : Nat → Int
  | 0 => -4
  | 1 => -7
  | 2 => 0
  | 3 => 2
  | n+4 => 2 * a (n+3) + 21 * a (n+2) + (-62) * a (n+1) + 40 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = 2 * f (n+3) + 21 * f (n+2) + (-62) * f (n+1) + 40 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 378 * f n) := by
  intro n
  show 378 * f (n+4) = 2 * (378 * f (n+3)) + 21 * (378 * f (n+2)) + (-62) * (378 * f (n+1)) + 40 * (378 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = 2 * (f (n+3) + g (n+3)) + 21 * (f (n+2) + g (n+2)) + (-62) * (f (n+1) + g (n+1)) + 40 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = 2 * r^3 + 21 * r^2 + (-62) * r^1 + 40) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = 2 * (m * r^(n+3)) + 21 * (m * r^(n+2)) + (-62) * (m * r^(n+1)) + 40 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 64 * ((-5) : Int)^n) :=
  sat_geo 64 (-5) (by decide)

theorem sat_1 : Sat (fun n => (-84) * (1 : Int)^n) :=
  sat_geo (-84) 1 (by decide)

theorem sat_2 : Sat (fun n => (-1863) * (2 : Int)^n) :=
  sat_geo (-1863) 2 (by decide)

theorem sat_3 : Sat (fun n => 371 * (4 : Int)^n) :=
  sat_geo 371 4 (by decide)

theorem closed_form (n : Nat) : 378 * a n = 64 * ((-5) : Int)^n + (-84) * (1 : Int)^n + (-1863) * (2 : Int)^n + 371 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case091

namespace Case092

def a : Nat → Int
  | 0 => -6
  | 1 => -9
  | 2 => 8
  | 3 => -3
  | n+4 => 1 * a (n+3) + 13 * a (n+2) + (-1) * a (n+1) + (-12) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = 1 * f (n+3) + 13 * f (n+2) + (-1) * f (n+1) + (-12) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 140 * f n) := by
  intro n
  show 140 * f (n+4) = 1 * (140 * f (n+3)) + 13 * (140 * f (n+2)) + (-1) * (140 * f (n+1)) + (-12) * (140 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = 1 * (f (n+3) + g (n+3)) + 13 * (f (n+2) + g (n+2)) + (-1) * (f (n+1) + g (n+1)) + (-12) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = 1 * r^3 + 13 * r^2 + (-1) * r^1 + (-12)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = 1 * (m * r^(n+3)) + 13 * (m * r^(n+2)) + (-1) * (m * r^(n+1)) + (-12) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 125 * ((-3) : Int)^n) :=
  sat_geo 125 (-3) (by decide)

theorem sat_1 : Sat (fun n => 56 * ((-1) : Int)^n) :=
  sat_geo 56 (-1) (by decide)

theorem sat_2 : Sat (fun n => (-1085) * (1 : Int)^n) :=
  sat_geo (-1085) 1 (by decide)

theorem sat_3 : Sat (fun n => 64 * (4 : Int)^n) :=
  sat_geo 64 4 (by decide)

theorem closed_form (n : Nat) : 140 * a n = 125 * ((-3) : Int)^n + 56 * ((-1) : Int)^n + (-1085) * (1 : Int)^n + 64 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case092

namespace Case093

def a : Nat → Int
  | 0 => 3
  | 1 => 8
  | 2 => 7
  | 3 => -4
  | n+4 => (-3) * a (n+3) + 23 * a (n+2) + 75 * a (n+1) + 50 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = (-3) * f (n+3) + 23 * f (n+2) + 75 * f (n+1) + 50 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 210 * f n) := by
  intro n
  show 210 * f (n+4) = (-3) * (210 * f (n+3)) + 23 * (210 * f (n+2)) + 75 * (210 * f (n+1)) + 50 * (210 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = (-3) * (f (n+3) + g (n+3)) + 23 * (f (n+2) + g (n+2)) + 75 * (f (n+1) + g (n+1)) + 50 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = (-3) * r^3 + 23 * r^2 + 75 * r^1 + 50) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = (-3) * (m * r^(n+3)) + 23 * (m * r^(n+2)) + 75 * (m * r^(n+1)) + 50 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 266 * ((-5) : Int)^n) :=
  sat_geo 266 (-5) (by decide)

theorem sat_1 : Sat (fun n => (-2720) * ((-2) : Int)^n) :=
  sat_geo (-2720) (-2) (by decide)

theorem sat_2 : Sat (fun n => 2975 * ((-1) : Int)^n) :=
  sat_geo 2975 (-1) (by decide)

theorem sat_3 : Sat (fun n => 109 * (5 : Int)^n) :=
  sat_geo 109 5 (by decide)

theorem closed_form (n : Nat) : 210 * a n = 266 * ((-5) : Int)^n + (-2720) * ((-2) : Int)^n + 2975 * ((-1) : Int)^n + 109 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case093

namespace Case094

def a : Nat → Int
  | 0 => 3
  | 1 => 1
  | 2 => 8
  | 3 => -1
  | n+4 => 8 * a (n+3) + 1 * a (n+2) + (-128) * a (n+1) + 240 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = 8 * f (n+3) + 1 * f (n+2) + (-128) * f (n+1) + 240 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 252 * f n) := by
  intro n
  show 252 * f (n+4) = 8 * (252 * f (n+3)) + 1 * (252 * f (n+2)) + (-128) * (252 * f (n+1)) + 240 * (252 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = 8 * (f (n+3) + g (n+3)) + 1 * (f (n+2) + g (n+2)) + (-128) * (f (n+1) + g (n+1)) + 240 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = 8 * r^3 + 1 * r^2 + (-128) * r^1 + 240) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = 8 * (m * r^(n+3)) + 1 * (m * r^(n+2)) + (-128) * (m * r^(n+1)) + 240 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 115 * ((-4) : Int)^n) :=
  sat_geo 115 (-4) (by decide)

theorem sat_1 : Sat (fun n => 3294 * (3 : Int)^n) :=
  sat_geo 3294 3 (by decide)

theorem sat_2 : Sat (fun n => (-4095) * (4 : Int)^n) :=
  sat_geo (-4095) 4 (by decide)

theorem sat_3 : Sat (fun n => 1442 * (5 : Int)^n) :=
  sat_geo 1442 5 (by decide)

theorem closed_form (n : Nat) : 252 * a n = 115 * ((-4) : Int)^n + 3294 * (3 : Int)^n + (-4095) * (4 : Int)^n + 1442 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case094

namespace Case095

def a : Nat → Int
  | 0 => 0
  | 1 => 0
  | 2 => 8
  | 3 => 0
  | n+4 => (-12) * a (n+3) + (-49) * a (n+2) + (-78) * a (n+1) + (-40) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = (-12) * f (n+3) + (-49) * f (n+2) + (-78) * f (n+1) + (-40) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 3 * f n) := by
  intro n
  show 3 * f (n+4) = (-12) * (3 * f (n+3)) + (-49) * (3 * f (n+2)) + (-78) * (3 * f (n+1)) + (-40) * (3 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = (-12) * (f (n+3) + g (n+3)) + (-49) * (f (n+2) + g (n+2)) + (-78) * (f (n+1) + g (n+1)) + (-40) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = (-12) * r^3 + (-49) * r^2 + (-78) * r^1 + (-40)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = (-12) * (m * r^(n+3)) + (-49) * (m * r^(n+2)) + (-78) * (m * r^(n+1)) + (-40) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-14) * ((-5) : Int)^n) :=
  sat_geo (-14) (-5) (by decide)

theorem sat_1 : Sat (fun n => 32 * ((-4) : Int)^n) :=
  sat_geo 32 (-4) (by decide)

theorem sat_2 : Sat (fun n => (-40) * ((-2) : Int)^n) :=
  sat_geo (-40) (-2) (by decide)

theorem sat_3 : Sat (fun n => 22 * ((-1) : Int)^n) :=
  sat_geo 22 (-1) (by decide)

theorem closed_form (n : Nat) : 3 * a n = (-14) * ((-5) : Int)^n + 32 * ((-4) : Int)^n + (-40) * ((-2) : Int)^n + 22 * ((-1) : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case095

namespace Case096

def a : Nat → Int
  | 0 => -9
  | 1 => 6
  | 2 => 4
  | 3 => 2
  | n+4 => (-4) * a (n+3) + 7 * a (n+2) + 22 * a (n+1) + (-24) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = (-4) * f (n+3) + 7 * f (n+2) + 22 * f (n+1) + (-24) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 30 * f n) := by
  intro n
  show 30 * f (n+4) = (-4) * (30 * f (n+3)) + 7 * (30 * f (n+2)) + 22 * (30 * f (n+1)) + (-24) * (30 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = (-4) * (f (n+3) + g (n+3)) + 7 * (f (n+2) + g (n+2)) + 22 * (f (n+1) + g (n+1)) + (-24) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = (-4) * r^3 + 7 * r^2 + 22 * r^1 + (-24)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = (-4) * (m * r^(n+3)) + 7 * (m * r^(n+2)) + 22 * (m * r^(n+1)) + (-24) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 94 * ((-4) : Int)^n) :=
  sat_geo 94 (-4) (by decide)

theorem sat_1 : Sat (fun n => (-189) * ((-3) : Int)^n) :=
  sat_geo (-189) (-3) (by decide)

theorem sat_2 : Sat (fun n => (-339) * (1 : Int)^n) :=
  sat_geo (-339) 1 (by decide)

theorem sat_3 : Sat (fun n => 164 * (2 : Int)^n) :=
  sat_geo 164 2 (by decide)

theorem closed_form (n : Nat) : 30 * a n = 94 * ((-4) : Int)^n + (-189) * ((-3) : Int)^n + (-339) * (1 : Int)^n + 164 * (2 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case096

namespace Case097

def a : Nat → Int
  | 0 => 1
  | 1 => 8
  | 2 => -5
  | 3 => -4
  | n+4 => (-8) * a (n+3) + 1 * a (n+2) + 128 * a (n+1) + 240 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = (-8) * f (n+3) + 1 * f (n+2) + 128 * f (n+1) + 240 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 42 * f n) := by
  intro n
  show 42 * f (n+4) = (-8) * (42 * f (n+3)) + 1 * (42 * f (n+2)) + 128 * (42 * f (n+1)) + 240 * (42 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = (-8) * (f (n+3) + g (n+3)) + 1 * (f (n+2) + g (n+2)) + 128 * (f (n+1) + g (n+1)) + 240 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = (-8) * r^3 + 1 * r^2 + 128 * r^1 + 240) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = (-8) * (m * r^(n+3)) + 1 * (m * r^(n+2)) + 128 * (m * r^(n+1)) + 240 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 455 * ((-5) : Int)^n) :=
  sat_geo 455 (-5) (by decide)

theorem sat_1 : Sat (fun n => (-1155) * ((-4) : Int)^n) :=
  sat_geo (-1155) (-4) (by decide)

theorem sat_2 : Sat (fun n => 711 * ((-3) : Int)^n) :=
  sat_geo 711 (-3) (by decide)

theorem sat_3 : Sat (fun n => 31 * (4 : Int)^n) :=
  sat_geo 31 4 (by decide)

theorem closed_form (n : Nat) : 42 * a n = 455 * ((-5) : Int)^n + (-1155) * ((-4) : Int)^n + 711 * ((-3) : Int)^n + 31 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case097

namespace Case098

def a : Nat → Int
  | 0 => 2
  | 1 => -7
  | 2 => 2
  | 3 => 0
  | n+4 => (-2) * a (n+3) + 33 * a (n+2) + 50 * a (n+1) + (-200) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = (-2) * f (n+3) + 33 * f (n+2) + 50 * f (n+1) + (-200) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 378 * f n) := by
  intro n
  show 378 * f (n+4) = (-2) * (378 * f (n+3)) + 33 * (378 * f (n+2)) + 50 * (378 * f (n+1)) + (-200) * (378 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = (-2) * (f (n+3) + g (n+3)) + 33 * (f (n+2) + g (n+2)) + 50 * (f (n+1) + g (n+1)) + (-200) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = (-2) * r^3 + 33 * r^2 + 50 * r^1 + (-200)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = (-2) * (m * r^(n+3)) + 33 * (m * r^(n+2)) + 50 * (m * r^(n+1)) + (-200) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-1080) * ((-5) : Int)^n) :=
  sat_geo (-1080) (-5) (by decide)

theorem sat_1 : Sat (fun n => 1897 * ((-4) : Int)^n) :=
  sat_geo 1897 (-4) (by decide)

theorem sat_2 : Sat (fun n => 51 * (2 : Int)^n) :=
  sat_geo 51 2 (by decide)

theorem sat_3 : Sat (fun n => (-112) * (5 : Int)^n) :=
  sat_geo (-112) 5 (by decide)

theorem closed_form (n : Nat) : 378 * a n = (-1080) * ((-5) : Int)^n + 1897 * ((-4) : Int)^n + 51 * (2 : Int)^n + (-112) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case098

namespace Case099

def a : Nat → Int
  | 0 => -2
  | 1 => -5
  | 2 => -6
  | 3 => 1
  | n+4 => (-2) * a (n+3) + 13 * a (n+2) + 38 * a (n+1) + 24 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = (-2) * f (n+3) + 13 * f (n+2) + 38 * f (n+1) + 24 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 70 * f n) := by
  intro n
  show 70 * f (n+4) = (-2) * (70 * f (n+3)) + 13 * (70 * f (n+2)) + 38 * (70 * f (n+1)) + 24 * (70 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = (-2) * (f (n+3) + g (n+3)) + 13 * (f (n+2) + g (n+2)) + 38 * (f (n+1) + g (n+1)) + 24 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = (-2) * r^3 + 13 * r^2 + 38 * r^1 + 24) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = (-2) * (m * r^(n+3)) + 13 * (m * r^(n+2)) + 38 * (m * r^(n+1)) + 24 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-365) * ((-3) : Int)^n) :=
  sat_geo (-365) (-3) (by decide)

theorem sat_1 : Sat (fun n => 1050 * ((-2) : Int)^n) :=
  sat_geo 1050 (-2) (by decide)

theorem sat_2 : Sat (fun n => (-791) * ((-1) : Int)^n) :=
  sat_geo (-791) (-1) (by decide)

theorem sat_3 : Sat (fun n => (-34) * (4 : Int)^n) :=
  sat_geo (-34) 4 (by decide)

theorem closed_form (n : Nat) : 70 * a n = (-365) * ((-3) : Int)^n + 1050 * ((-2) : Int)^n + (-791) * ((-1) : Int)^n + (-34) * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case099

namespace Case100

def a : Nat → Int
  | 0 => -1
  | 1 => 0
  | 2 => -6
  | 3 => 2
  | n+4 => 1 * a (n+3) + 22 * a (n+2) + (-16) * a (n+1) + (-96) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = 1 * f (n+3) + 22 * f (n+2) + (-16) * f (n+1) + (-96) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 210 * f n) := by
  intro n
  show 210 * f (n+4) = 1 * (210 * f (n+3)) + 22 * (210 * f (n+2)) + (-16) * (210 * f (n+1)) + (-96) * (210 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = 1 * (f (n+3) + g (n+3)) + 22 * (f (n+2) + g (n+2)) + (-16) * (f (n+1) + g (n+1)) + (-96) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = 1 * r^3 + 22 * r^2 + (-16) * r^1 + (-96)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = 1 * (m * r^(n+3)) + 22 * (m * r^(n+2)) + (-16) * (m * r^(n+1)) + (-96) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-15) * ((-4) : Int)^n) :=
  sat_geo (-15) (-4) (by decide)

theorem sat_1 : Sat (fun n => (-98) * ((-2) : Int)^n) :=
  sat_geo (-98) (-2) (by decide)

theorem sat_2 : Sat (fun n => (-132) * (3 : Int)^n) :=
  sat_geo (-132) 3 (by decide)

theorem sat_3 : Sat (fun n => 35 * (4 : Int)^n) :=
  sat_geo 35 4 (by decide)

theorem closed_form (n : Nat) : 210 * a n = (-15) * ((-4) : Int)^n + (-98) * ((-2) : Int)^n + (-132) * (3 : Int)^n + 35 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case100

namespace Case101

def a : Nat → Int
  | 0 => 7
  | 1 => -2
  | 2 => 2
  | 3 => 5
  | n+4 => 3 * a (n+3) + 21 * a (n+2) + (-43) * a (n+1) + (-60) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = 3 * f (n+3) + 21 * f (n+2) + (-43) * f (n+1) + (-60) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1512 * f n) := by
  intro n
  show 1512 * f (n+4) = 3 * (1512 * f (n+3)) + 21 * (1512 * f (n+2)) + (-43) * (1512 * f (n+1)) + (-60) * (1512 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = 3 * (f (n+3) + g (n+3)) + 21 * (f (n+2) + g (n+2)) + (-43) * (f (n+1) + g (n+1)) + (-60) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = 3 * r^3 + 21 * r^2 + (-43) * r^1 + (-60)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = 3 * (m * r^(n+3)) + 21 * (m * r^(n+2)) + (-43) * (m * r^(n+1)) + (-60) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-656) * ((-4) : Int)^n) :=
  sat_geo (-656) (-4) (by decide)

theorem sat_1 : Sat (fun n => 9471 * ((-1) : Int)^n) :=
  sat_geo 9471 (-1) (by decide)

theorem sat_2 : Sat (fun n => 2511 * (3 : Int)^n) :=
  sat_geo 2511 3 (by decide)

theorem sat_3 : Sat (fun n => (-742) * (5 : Int)^n) :=
  sat_geo (-742) 5 (by decide)

theorem closed_form (n : Nat) : 1512 * a n = (-656) * ((-4) : Int)^n + 9471 * ((-1) : Int)^n + 2511 * (3 : Int)^n + (-742) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case101

namespace Case102

def a : Nat → Int
  | 0 => -7
  | 1 => 6
  | 2 => 0
  | 3 => -1
  | n+4 => (-3) * a (n+3) + 29 * a (n+2) + 75 * a (n+1) + (-100) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = (-3) * f (n+3) + 29 * f (n+2) + 75 * f (n+1) + (-100) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 360 * f n) := by
  intro n
  show 360 * f (n+4) = (-3) * (360 * f (n+3)) + 29 * (360 * f (n+2)) + 75 * (360 * f (n+1)) + (-100) * (360 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = (-3) * (f (n+3) + g (n+3)) + 29 * (f (n+2) + g (n+2)) + 75 * (f (n+1) + g (n+1)) + (-100) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = (-3) * r^3 + 29 * r^2 + 75 * r^1 + (-100)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = (-3) * (m * r^(n+3)) + 29 * (m * r^(n+2)) + 75 * (m * r^(n+1)) + (-100) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 1530 * ((-5) : Int)^n) :=
  sat_geo 1530 (-5) (by decide)

theorem sat_1 : Sat (fun n => (-2608) * ((-4) : Int)^n) :=
  sat_geo (-2608) (-4) (by decide)

theorem sat_2 : Sat (fun n => (-1647) * (1 : Int)^n) :=
  sat_geo (-1647) 1 (by decide)

theorem sat_3 : Sat (fun n => 205 * (5 : Int)^n) :=
  sat_geo 205 5 (by decide)

theorem closed_form (n : Nat) : 360 * a n = 1530 * ((-5) : Int)^n + (-2608) * ((-4) : Int)^n + (-1647) * (1 : Int)^n + 205 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case102

namespace Case103

def a : Nat → Int
  | 0 => 7
  | 1 => 8
  | 2 => 1
  | 3 => 1
  | n+4 => 1 * a (n+3) + 19 * a (n+2) + 11 * a (n+1) + (-30) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = 1 * f (n+3) + 19 * f (n+2) + 11 * f (n+1) + (-30) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 672 * f n) := by
  intro n
  show 672 * f (n+4) = 1 * (672 * f (n+3)) + 19 * (672 * f (n+2)) + 11 * (672 * f (n+1)) + (-30) * (672 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = 1 * (f (n+3) + g (n+3)) + 19 * (f (n+2) + g (n+2)) + 11 * (f (n+1) + g (n+1)) + (-30) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = 1 * r^3 + 19 * r^2 + 11 * r^1 + (-30)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = 1 * (m * r^(n+3)) + 19 * (m * r^(n+2)) + 11 * (m * r^(n+1)) + (-30) * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-231) * ((-3) : Int)^n) :=
  sat_geo (-231) (-3) (by decide)

theorem sat_1 : Sat (fun n => (-32) * ((-2) : Int)^n) :=
  sat_geo (-32) (-2) (by decide)

theorem sat_2 : Sat (fun n => 5054 * (1 : Int)^n) :=
  sat_geo 5054 1 (by decide)

theorem sat_3 : Sat (fun n => (-87) * (5 : Int)^n) :=
  sat_geo (-87) 5 (by decide)

theorem closed_form (n : Nat) : 672 * a n = (-231) * ((-3) : Int)^n + (-32) * ((-2) : Int)^n + 5054 * (1 : Int)^n + (-87) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case103

namespace Case104

def a : Nat → Int
  | 0 => -3
  | 1 => 5
  | 2 => -2
  | 3 => 2
  | n+4 => 2 * a (n+3) + 13 * a (n+2) + (-38) * a (n+1) + 24 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = 2 * f (n+3) + 13 * f (n+2) + (-38) * f (n+1) + 24 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 70 * f n) := by
  intro n
  show 70 * f (n+4) = 2 * (70 * f (n+3)) + 13 * (70 * f (n+2)) + (-38) * (70 * f (n+1)) + 24 * (70 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = 2 * (f (n+3) + g (n+3)) + 13 * (f (n+2) + g (n+2)) + (-38) * (f (n+1) + g (n+1)) + 24 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = 2 * r^3 + 13 * r^2 + (-38) * r^1 + 24) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = 2 * (m * r^(n+3)) + 13 * (m * r^(n+2)) + (-38) * (m * r^(n+1)) + 24 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-29) * ((-4) : Int)^n) :=
  sat_geo (-29) (-4) (by decide)

theorem sat_1 : Sat (fun n => (-966) * (1 : Int)^n) :=
  sat_geo (-966) 1 (by decide)

theorem sat_2 : Sat (fun n => 1155 * (2 : Int)^n) :=
  sat_geo 1155 2 (by decide)

theorem sat_3 : Sat (fun n => (-370) * (3 : Int)^n) :=
  sat_geo (-370) 3 (by decide)

theorem closed_form (n : Nat) : 70 * a n = (-29) * ((-4) : Int)^n + (-966) * (1 : Int)^n + 1155 * (2 : Int)^n + (-370) * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case104

namespace Case105

def a : Nat → Int
  | 0 => -5
  | 1 => 5
  | 2 => 9
  | 3 => -5
  | n+4 => 3 * a (n+3) + 14 * a (n+2) + (-48) * a (n+1) + 32 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = 3 * f (n+3) + 14 * f (n+2) + (-48) * f (n+1) + 32 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 120 * f n) := by
  intro n
  show 120 * f (n+4) = 3 * (120 * f (n+3)) + 14 * (120 * f (n+2)) + (-48) * (120 * f (n+1)) + 32 * (120 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = 3 * (f (n+3) + g (n+3)) + 14 * (f (n+2) + g (n+2)) + (-48) * (f (n+1) + g (n+1)) + 32 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = 3 * r^3 + 14 * r^2 + (-48) * r^1 + 32) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = 3 * (m * r^(n+3)) + 14 * (m * r^(n+2)) + (-48) * (m * r^(n+1)) + 32 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-21) * ((-4) : Int)^n) :=
  sat_geo (-21) (-4) (by decide)

theorem sat_1 : Sat (fun n => (-2104) * (1 : Int)^n) :=
  sat_geo (-2104) 1 (by decide)

theorem sat_2 : Sat (fun n => 1740 * (2 : Int)^n) :=
  sat_geo 1740 2 (by decide)

theorem sat_3 : Sat (fun n => (-215) * (4 : Int)^n) :=
  sat_geo (-215) 4 (by decide)

theorem closed_form (n : Nat) : 120 * a n = (-21) * ((-4) : Int)^n + (-2104) * (1 : Int)^n + 1740 * (2 : Int)^n + (-215) * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case105

namespace Case106

def a : Nat → Int
  | 0 => -6
  | 1 => 1
  | 2 => -1
  | 3 => 5
  | n+4 => 7 * a (n+3) + (-9) * a (n+2) + (-7) * a (n+1) + 10 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = 7 * f (n+3) + (-9) * f (n+2) + (-7) * f (n+1) + 10 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 12 * f n) := by
  intro n
  show 12 * f (n+4) = 7 * (12 * f (n+3)) + (-9) * (12 * f (n+2)) + (-7) * (12 * f (n+1)) + 10 * (12 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = 7 * (f (n+3) + g (n+3)) + (-9) * (f (n+2) + g (n+2)) + (-7) * (f (n+1) + g (n+1)) + 10 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = 7 * r^3 + (-9) * r^2 + (-7) * r^1 + 10) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = 7 * (m * r^(n+3)) + (-9) * (m * r^(n+2)) + (-7) * (m * r^(n+1)) + 10 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-30) * ((-1) : Int)^n) :=
  sat_geo (-30) (-1) (by decide)

theorem sat_1 : Sat (fun n => (-69) * (1 : Int)^n) :=
  sat_geo (-69) 1 (by decide)

theorem sat_2 : Sat (fun n => 28 * (2 : Int)^n) :=
  sat_geo 28 2 (by decide)

theorem sat_3 : Sat (fun n => (-1) * (5 : Int)^n) :=
  sat_geo (-1) 5 (by decide)

theorem closed_form (n : Nat) : 12 * a n = (-30) * ((-1) : Int)^n + (-69) * (1 : Int)^n + 28 * (2 : Int)^n + (-1) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case106

namespace Case107

def a : Nat → Int
  | 0 => 1
  | 1 => -5
  | 2 => 8
  | 3 => -6
  | n+4 => (-3) * a (n+3) + 21 * a (n+2) + 83 * a (n+1) + 60 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = (-3) * f (n+3) + 21 * f (n+2) + 83 * f (n+1) + 60 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 432 * f n) := by
  intro n
  show 432 * f (n+4) = (-3) * (432 * f (n+3)) + 21 * (432 * f (n+2)) + 83 * (432 * f (n+1)) + 60 * (432 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = (-3) * (f (n+3) + g (n+3)) + 21 * (f (n+2) + g (n+2)) + 83 * (f (n+1) + g (n+1)) + 60 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = (-3) * r^3 + 21 * r^2 + 83 * r^1 + 60) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = (-3) * (m * r^(n+3)) + 21 * (m * r^(n+2)) + 83 * (m * r^(n+1)) + 60 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-896) * ((-4) : Int)^n) :=
  sat_geo (-896) (-4) (by decide)

theorem sat_1 : Sat (fun n => 2133 * ((-3) : Int)^n) :=
  sat_geo 2133 (-3) (by decide)

theorem sat_2 : Sat (fun n => (-780) * ((-1) : Int)^n) :=
  sat_geo (-780) (-1) (by decide)

theorem sat_3 : Sat (fun n => (-25) * (5 : Int)^n) :=
  sat_geo (-25) 5 (by decide)

theorem closed_form (n : Nat) : 432 * a n = (-896) * ((-4) : Int)^n + 2133 * ((-3) : Int)^n + (-780) * ((-1) : Int)^n + (-25) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case107

namespace Case108

def a : Nat → Int
  | 0 => 3
  | 1 => 3
  | 2 => -9
  | 3 => 8
  | n+4 => 8 * a (n+3) + (-14) * a (n+2) + (-8) * a (n+1) + 15 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = 8 * f (n+3) + (-14) * f (n+2) + (-8) * f (n+1) + 15 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 48 * f n) := by
  intro n
  show 48 * f (n+4) = 8 * (48 * f (n+3)) + (-14) * (48 * f (n+2)) + (-8) * (48 * f (n+1)) + 15 * (48 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = 8 * (f (n+3) + g (n+3)) + (-14) * (f (n+2) + g (n+2)) + (-8) * (f (n+1) + g (n+1)) + 15 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = 8 * r^3 + (-14) * r^2 + (-8) * r^1 + 15) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = 8 * (m * r^(n+3)) + (-14) * (m * r^(n+2)) + (-8) * (m * r^(n+1)) + 15 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-113) * ((-1) : Int)^n) :=
  sat_geo (-113) (-1) (by decide)

theorem sat_1 : Sat (fun n => 411 * (1 : Int)^n) :=
  sat_geo 411 1 (by decide)

theorem sat_2 : Sat (fun n => (-195) * (3 : Int)^n) :=
  sat_geo (-195) 3 (by decide)

theorem sat_3 : Sat (fun n => 41 * (5 : Int)^n) :=
  sat_geo 41 5 (by decide)

theorem closed_form (n : Nat) : 48 * a n = (-113) * ((-1) : Int)^n + 411 * (1 : Int)^n + (-195) * (3 : Int)^n + 41 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case108

namespace Case109

def a : Nat → Int
  | 0 => 6
  | 1 => 8
  | 2 => 7
  | 3 => -3
  | n+4 => 3 * a (n+3) + 23 * a (n+2) + (-75) * a (n+1) + 50 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = 3 * f (n+3) + 23 * f (n+2) + (-75) * f (n+1) + 50 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 840 * f n) := by
  intro n
  show 840 * f (n+4) = 3 * (840 * f (n+3)) + 23 * (840 * f (n+2)) + (-75) * (840 * f (n+1)) + 50 * (840 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = 3 * (f (n+3) + g (n+3)) + 23 * (f (n+2) + g (n+2)) + (-75) * (f (n+1) + g (n+1)) + 50 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = 3 * r^3 + 23 * r^2 + (-75) * r^1 + 50) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = 3 * (m * r^(n+3)) + 23 * (m * r^(n+2)) + (-75) * (m * r^(n+1)) + 50 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => (-34) * ((-5) : Int)^n) :=
  sat_geo (-34) (-5) (by decide)

theorem sat_1 : Sat (fun n => 2905 * (1 : Int)^n) :=
  sat_geo 2905 1 (by decide)

theorem sat_2 : Sat (fun n => 2400 * (2 : Int)^n) :=
  sat_geo 2400 2 (by decide)

theorem sat_3 : Sat (fun n => (-231) * (5 : Int)^n) :=
  sat_geo (-231) 5 (by decide)

theorem closed_form (n : Nat) : 840 * a n = (-34) * ((-5) : Int)^n + 2905 * (1 : Int)^n + 2400 * (2 : Int)^n + (-231) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case109

namespace Case110

def a : Nat → Int
  | 0 => 3
  | 1 => -4
  | 2 => -9
  | 3 => -1
  | n+4 => 2 * a (n+3) + 21 * a (n+2) + (-62) * a (n+1) + 40 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+4) = 2 * f (n+3) + 21 * f (n+2) + (-62) * f (n+1) + 40 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 42 * f n) := by
  intro n
  show 42 * f (n+4) = 2 * (42 * f (n+3)) + 21 * (42 * f (n+2)) + (-62) * (42 * f (n+1)) + 40 * (42 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+4) + g (n+4) = 2 * (f (n+3) + g (n+3)) + 21 * (f (n+2) + g (n+2)) + (-62) * (f (n+1) + g (n+1)) + 40 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^4 = 2 * r^3 + 21 * r^2 + (-62) * r^1 + 40) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+4) = 2 * (m * r^(n+3)) + 21 * (m * r^(n+2)) + (-62) * (m * r^(n+1)) + 40 * (m * r^n)
  simp only [Int.pow_add]
  rw [h]
  try simp only [Int.mul_add]
  try ac_rfl

theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)
    (b0 : f 0 = g 0) (b1 : f 1 = g 1) (b2 : f 2 = g 2) (b3 : f 3 = g 3) : ∀ n : Nat, f n = g n := by
  have block : ∀ n : Nat, f n = g n ∧ f (n+1) = g (n+1) ∧ f (n+2) = g (n+2) ∧ f (n+3) = g (n+3) := by
    intro n
    induction n with
    | zero => exact ⟨b0, b1, b2, b3⟩
    | succ n ih =>
      obtain ⟨e0, e1, e2, e3⟩ := ih
      have hk : f (n+4) = g (n+4) := by
        rw [hf n, hg n, e0, e1, e2, e3]
      exact ⟨e1, e2, e3, hk⟩
  intro n
  exact (block n).1

theorem sat_a : Sat a := by
  intro n
  simp only [a]

theorem sat_0 : Sat (fun n => 2 * ((-5) : Int)^n) :=
  sat_geo 2 (-5) (by decide)

theorem sat_1 : Sat (fun n => 504 * (1 : Int)^n) :=
  sat_geo 504 1 (by decide)

theorem sat_2 : Sat (fun n => (-429) * (2 : Int)^n) :=
  sat_geo (-429) 2 (by decide)

theorem sat_3 : Sat (fun n => 49 * (4 : Int)^n) :=
  sat_geo 49 4 (by decide)

theorem closed_form (n : Nat) : 42 * a n = 2 * ((-5) : Int)^n + 504 * (1 : Int)^n + (-429) * (2 : Int)^n + 49 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case110

namespace Case111

def a : Nat → Int
  | 0 => 4
  | 1 => 6
  | 2 => 6
  | 3 => 1
  | 4 => -9
  | n+5 => 8 * a (n+4) + (-2) * a (n+3) + (-92) * a (n+2) + 99 * a (n+1) + 180 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+5) = 8 * f (n+4) + (-2) * f (n+3) + (-92) * f (n+2) + 99 * f (n+1) + 180 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 840 * f n) := by
  intro n
  show 840 * f (n+5) = 8 * (840 * f (n+4)) + (-2) * (840 * f (n+3)) + (-92) * (840 * f (n+2)) + 99 * (840 * f (n+1)) + 180 * (840 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+5) + g (n+5) = 8 * (f (n+4) + g (n+4)) + (-2) * (f (n+3) + g (n+3)) + (-92) * (f (n+2) + g (n+2)) + 99 * (f (n+1) + g (n+1)) + 180 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^5 = 8 * r^4 + (-2) * r^3 + (-92) * r^2 + 99 * r^1 + 180) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+5) = 8 * (m * r^(n+4)) + (-2) * (m * r^(n+3)) + (-92) * (m * r^(n+2)) + 99 * (m * r^(n+1)) + 180 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-160) * ((-3) : Int)^n) :=
  sat_geo (-160) (-3) (by decide)

theorem sat_1 : Sat (fun n => 651 * ((-1) : Int)^n) :=
  sat_geo 651 (-1) (by decide)

theorem sat_2 : Sat (fun n => 8155 * (3 : Int)^n) :=
  sat_geo 8155 3 (by decide)

theorem sat_3 : Sat (fun n => (-7176) * (4 : Int)^n) :=
  sat_geo (-7176) 4 (by decide)

theorem sat_4 : Sat (fun n => 1890 * (5 : Int)^n) :=
  sat_geo 1890 5 (by decide)

theorem closed_form (n : Nat) : 840 * a n = (-160) * ((-3) : Int)^n + 651 * ((-1) : Int)^n + 8155 * (3 : Int)^n + (-7176) * (4 : Int)^n + 1890 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) sat_4) (by decide) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case111

namespace Case112

def a : Nat → Int
  | 0 => 1
  | 1 => -9
  | 2 => -3
  | 3 => 5
  | 4 => 7
  | n+5 => (-13) * a (n+4) + (-57) * a (n+3) + (-83) * a (n+2) + 34 * a (n+1) + 120 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+5) = (-13) * f (n+4) + (-57) * f (n+3) + (-83) * f (n+2) + 34 * f (n+1) + 120 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 180 * f n) := by
  intro n
  show 180 * f (n+5) = (-13) * (180 * f (n+4)) + (-57) * (180 * f (n+3)) + (-83) * (180 * f (n+2)) + 34 * (180 * f (n+1)) + 120 * (180 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+5) + g (n+5) = (-13) * (f (n+4) + g (n+4)) + (-57) * (f (n+3) + g (n+3)) + (-83) * (f (n+2) + g (n+2)) + 34 * (f (n+1) + g (n+1)) + 120 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^5 = (-13) * r^4 + (-57) * r^3 + (-83) * r^2 + 34 * r^1 + 120) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+5) = (-13) * (m * r^(n+4)) + (-57) * (m * r^(n+3)) + (-83) * (m * r^(n+2)) + 34 * (m * r^(n+1)) + 120 * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-50) * ((-5) : Int)^n) :=
  sat_geo (-50) (-5) (by decide)

theorem sat_1 : Sat (fun n => 576 * ((-4) : Int)^n) :=
  sat_geo 576 (-4) (by decide)

theorem sat_2 : Sat (fun n => (-1845) * ((-3) : Int)^n) :=
  sat_geo (-1845) (-3) (by decide)

theorem sat_3 : Sat (fun n => 2200 * ((-2) : Int)^n) :=
  sat_geo 2200 (-2) (by decide)

theorem sat_4 : Sat (fun n => (-701) * (1 : Int)^n) :=
  sat_geo (-701) 1 (by decide)

theorem closed_form (n : Nat) : 180 * a n = (-50) * ((-5) : Int)^n + 576 * ((-4) : Int)^n + (-1845) * ((-3) : Int)^n + 2200 * ((-2) : Int)^n + (-701) * (1 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) sat_4) (by decide) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case112

namespace Case113

def a : Nat → Int
  | 0 => -3
  | 1 => 8
  | 2 => -9
  | 3 => -6
  | 4 => -5
  | n+5 => 5 * a (n+4) + 17 * a (n+3) + (-85) * a (n+2) + (-16) * a (n+1) + 80 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+5) = 5 * f (n+4) + 17 * f (n+3) + (-85) * f (n+2) + (-16) * f (n+1) + 80 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 540 * f n) := by
  intro n
  show 540 * f (n+5) = 5 * (540 * f (n+4)) + 17 * (540 * f (n+3)) + (-85) * (540 * f (n+2)) + (-16) * (540 * f (n+1)) + 80 * (540 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+5) + g (n+5) = 5 * (f (n+4) + g (n+4)) + 17 * (f (n+3) + g (n+3)) + (-85) * (f (n+2) + g (n+2)) + (-16) * (f (n+1) + g (n+1)) + 80 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^5 = 5 * r^4 + 17 * r^3 + (-85) * r^2 + (-16) * r^1 + 80) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+5) = 5 * (m * r^(n+4)) + 17 * (m * r^(n+3)) + (-85) * (m * r^(n+2)) + (-16) * (m * r^(n+1)) + 80 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 5 * ((-4) : Int)^n) :=
  sat_geo 5 (-4) (by decide)

theorem sat_1 : Sat (fun n => (-3414) * ((-1) : Int)^n) :=
  sat_geo (-3414) (-1) (by decide)

theorem sat_2 : Sat (fun n => 2160 * (1 : Int)^n) :=
  sat_geo 2160 1 (by decide)

theorem sat_3 : Sat (fun n => (-621) * (4 : Int)^n) :=
  sat_geo (-621) 4 (by decide)

theorem sat_4 : Sat (fun n => 250 * (5 : Int)^n) :=
  sat_geo 250 5 (by decide)

theorem closed_form (n : Nat) : 540 * a n = 5 * ((-4) : Int)^n + (-3414) * ((-1) : Int)^n + 2160 * (1 : Int)^n + (-621) * (4 : Int)^n + 250 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) sat_4) (by decide) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case113

namespace Case114

def a : Nat → Int
  | 0 => -4
  | 1 => 0
  | 2 => -7
  | 3 => 9
  | 4 => 4
  | n+5 => (-3) * a (n+4) + 11 * a (n+3) + 27 * a (n+2) + (-10) * a (n+1) + (-24) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+5) = (-3) * f (n+4) + 11 * f (n+3) + 27 * f (n+2) + (-10) * f (n+1) + (-24) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 840 * f n) := by
  intro n
  show 840 * f (n+5) = (-3) * (840 * f (n+4)) + 11 * (840 * f (n+3)) + 27 * (840 * f (n+2)) + (-10) * (840 * f (n+1)) + (-24) * (840 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+5) + g (n+5) = (-3) * (f (n+4) + g (n+4)) + 11 * (f (n+3) + g (n+3)) + 27 * (f (n+2) + g (n+2)) + (-10) * (f (n+1) + g (n+1)) + (-24) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^5 = (-3) * r^4 + 11 * r^3 + 27 * r^2 + (-10) * r^1 + (-24)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+5) = (-3) * (m * r^(n+4)) + 11 * (m * r^(n+3)) + 27 * (m * r^(n+2)) + (-10) * (m * r^(n+1)) + (-24) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 80 * ((-4) : Int)^n) :=
  sat_geo 80 (-4) (by decide)

theorem sat_1 : Sat (fun n => (-1568) * ((-2) : Int)^n) :=
  sat_geo (-1568) (-2) (by decide)

theorem sat_2 : Sat (fun n => 595 * ((-1) : Int)^n) :=
  sat_geo 595 (-1) (by decide)

theorem sat_3 : Sat (fun n => (-2590) * (1 : Int)^n) :=
  sat_geo (-2590) 1 (by decide)

theorem sat_4 : Sat (fun n => 123 * (3 : Int)^n) :=
  sat_geo 123 3 (by decide)

theorem closed_form (n : Nat) : 840 * a n = 80 * ((-4) : Int)^n + (-1568) * ((-2) : Int)^n + 595 * ((-1) : Int)^n + (-2590) * (1 : Int)^n + 123 * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) sat_4) (by decide) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case114

namespace Case115

def a : Nat → Int
  | 0 => -1
  | 1 => 4
  | 2 => -8
  | 3 => -4
  | 4 => 8
  | n+5 => 3 * a (n+4) + 35 * a (n+3) + (-99) * a (n+2) + (-250) * a (n+1) + 600 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+5) = 3 * f (n+4) + 35 * f (n+3) + (-99) * f (n+2) + (-250) * f (n+1) + 600 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 630 * f n) := by
  intro n
  show 630 * f (n+5) = 3 * (630 * f (n+4)) + 35 * (630 * f (n+3)) + (-99) * (630 * f (n+2)) + (-250) * (630 * f (n+1)) + 600 * (630 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+5) + g (n+5) = 3 * (f (n+4) + g (n+4)) + 35 * (f (n+3) + g (n+3)) + (-99) * (f (n+2) + g (n+2)) + (-250) * (f (n+1) + g (n+1)) + 600 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^5 = 3 * r^4 + 35 * r^3 + (-99) * r^2 + (-250) * r^1 + 600) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+5) = 3 * (m * r^(n+4)) + 35 * (m * r^(n+3)) + (-99) * (m * r^(n+2)) + (-250) * (m * r^(n+1)) + 600 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 208 * ((-5) : Int)^n) :=
  sat_geo 208 (-5) (by decide)

theorem sat_1 : Sat (fun n => (-1089) * ((-3) : Int)^n) :=
  sat_geo (-1089) (-3) (by decide)

theorem sat_2 : Sat (fun n => 324 * (2 : Int)^n) :=
  sat_geo 324 2 (by decide)

theorem sat_3 : Sat (fun n => (-10) * (4 : Int)^n) :=
  sat_geo (-10) 4 (by decide)

theorem sat_4 : Sat (fun n => (-63) * (5 : Int)^n) :=
  sat_geo (-63) 5 (by decide)

theorem closed_form (n : Nat) : 630 * a n = 208 * ((-5) : Int)^n + (-1089) * ((-3) : Int)^n + 324 * (2 : Int)^n + (-10) * (4 : Int)^n + (-63) * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) sat_4) (by decide) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case115

namespace Case116

def a : Nat → Int
  | 0 => 1
  | 1 => 1
  | 2 => 2
  | 3 => 1
  | 4 => 6
  | n+5 => 8 * a (n+4) + (-15) * a (n+3) + (-20) * a (n+2) + 76 * a (n+1) + (-48) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+5) = 8 * f (n+4) + (-15) * f (n+3) + (-20) * f (n+2) + 76 * f (n+1) + (-48) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 18 * f n) := by
  intro n
  show 18 * f (n+5) = 8 * (18 * f (n+4)) + (-15) * (18 * f (n+3)) + (-20) * (18 * f (n+2)) + 76 * (18 * f (n+1)) + (-48) * (18 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+5) + g (n+5) = 8 * (f (n+4) + g (n+4)) + (-15) * (f (n+3) + g (n+3)) + (-20) * (f (n+2) + g (n+2)) + 76 * (f (n+1) + g (n+1)) + (-48) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^5 = 8 * r^4 + (-15) * r^3 + (-20) * r^2 + 76 * r^1 + (-48)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+5) = 8 * (m * r^(n+4)) + (-15) * (m * r^(n+3)) + (-20) * (m * r^(n+2)) + 76 * (m * r^(n+1)) + (-48) * (m * r^n)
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

theorem sat_0 : Sat (fun n => 2 * ((-2) : Int)^n) :=
  sat_geo 2 (-2) (by decide)

theorem sat_1 : Sat (fun n => 5 * (1 : Int)^n) :=
  sat_geo 5 1 (by decide)

theorem sat_2 : Sat (fun n => 18 * (2 : Int)^n) :=
  sat_geo 18 2 (by decide)

theorem sat_3 : Sat (fun n => (-9) * (3 : Int)^n) :=
  sat_geo (-9) 3 (by decide)

theorem sat_4 : Sat (fun n => 2 * (4 : Int)^n) :=
  sat_geo 2 4 (by decide)

theorem closed_form (n : Nat) : 18 * a n = 2 * ((-2) : Int)^n + 5 * (1 : Int)^n + 18 * (2 : Int)^n + (-9) * (3 : Int)^n + 2 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) sat_4) (by decide) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case116

namespace Case117

def a : Nat → Int
  | 0 => -8
  | 1 => 6
  | 2 => -5
  | 3 => -9
  | 4 => 6
  | n+5 => 2 * a (n+4) + 10 * a (n+3) + (-20) * a (n+2) + (-9) * a (n+1) + 18 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+5) = 2 * f (n+4) + 10 * f (n+3) + (-20) * f (n+2) + (-9) * f (n+1) + 18 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 120 * f n) := by
  intro n
  show 120 * f (n+5) = 2 * (120 * f (n+4)) + 10 * (120 * f (n+3)) + (-20) * (120 * f (n+2)) + (-9) * (120 * f (n+1)) + 18 * (120 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+5) + g (n+5) = 2 * (f (n+4) + g (n+4)) + 10 * (f (n+3) + g (n+3)) + (-20) * (f (n+2) + g (n+2)) + (-9) * (f (n+1) + g (n+1)) + 18 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^5 = 2 * r^4 + 10 * r^3 + (-20) * r^2 + (-9) * r^1 + 18) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+5) = 2 * (m * r^(n+4)) + 10 * (m * r^(n+3)) + (-20) * (m * r^(n+2)) + (-9) * (m * r^(n+1)) + 18 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 52 * ((-3) : Int)^n) :=
  sat_geo 52 (-3) (by decide)

theorem sat_1 : Sat (fun n => (-935) * ((-1) : Int)^n) :=
  sat_geo (-935) (-1) (by decide)

theorem sat_2 : Sat (fun n => (-150) * (1 : Int)^n) :=
  sat_geo (-150) 1 (by decide)

theorem sat_3 : Sat (fun n => 128 * (2 : Int)^n) :=
  sat_geo 128 2 (by decide)

theorem sat_4 : Sat (fun n => (-55) * (3 : Int)^n) :=
  sat_geo (-55) 3 (by decide)

theorem closed_form (n : Nat) : 120 * a n = 52 * ((-3) : Int)^n + (-935) * ((-1) : Int)^n + (-150) * (1 : Int)^n + 128 * (2 : Int)^n + (-55) * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) sat_4) (by decide) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case117

namespace Case118

def a : Nat → Int
  | 0 => 7
  | 1 => 3
  | 2 => 0
  | 3 => -3
  | 4 => 9
  | 5 => -8
  | n+6 => 1 * a (n+5) + 30 * a (n+4) + (-10) * a (n+3) + (-209) * a (n+2) + 9 * a (n+1) + 180 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+6) = 1 * f (n+5) + 30 * f (n+4) + (-10) * f (n+3) + (-209) * f (n+2) + 9 * f (n+1) + 180 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 120960 * f n) := by
  intro n
  show 120960 * f (n+6) = 1 * (120960 * f (n+5)) + 30 * (120960 * f (n+4)) + (-10) * (120960 * f (n+3)) + (-209) * (120960 * f (n+2)) + 9 * (120960 * f (n+1)) + 180 * (120960 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+6) + g (n+6) = 1 * (f (n+5) + g (n+5)) + 30 * (f (n+4) + g (n+4)) + (-10) * (f (n+3) + g (n+3)) + (-209) * (f (n+2) + g (n+2)) + 9 * (f (n+1) + g (n+1)) + 180 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^6 = 1 * r^5 + 30 * r^4 + (-10) * r^3 + (-209) * r^2 + 9 * r^1 + 180) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+6) = 1 * (m * r^(n+5)) + 30 * (m * r^(n+4)) + (-10) * (m * r^(n+3)) + (-209) * (m * r^(n+2)) + 9 * (m * r^(n+1)) + 180 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 39808 * ((-4) : Int)^n) :=
  sat_geo 39808 (-4) (by decide)

theorem sat_1 : Sat (fun n => (-113085) * ((-3) : Int)^n) :=
  sat_geo (-113085) (-3) (by decide)

theorem sat_2 : Sat (fun n => 289380 * ((-1) : Int)^n) :=
  sat_geo 289380 (-1) (by decide)

theorem sat_3 : Sat (fun n => 721602 * (1 : Int)^n) :=
  sat_geo 721602 1 (by decide)

theorem sat_4 : Sat (fun n => (-102780) * (3 : Int)^n) :=
  sat_geo (-102780) 3 (by decide)

theorem sat_5 : Sat (fun n => 11795 * (5 : Int)^n) :=
  sat_geo 11795 5 (by decide)

theorem closed_form (n : Nat) : 120960 * a n = 39808 * ((-4) : Int)^n + (-113085) * ((-3) : Int)^n + 289380 * ((-1) : Int)^n + 721602 * (1 : Int)^n + (-102780) * (3 : Int)^n + 11795 * (5 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) sat_4) sat_5) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case118

namespace Case119

def a : Nat → Int
  | 0 => 7
  | 1 => 7
  | 2 => 1
  | 3 => 6
  | 4 => 1
  | 5 => 1
  | n+6 => (-7) * a (n+5) + 5 * a (n+4) + 95 * a (n+3) + 56 * a (n+2) + (-268) * a (n+1) + (-240) * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+6) = (-7) * f (n+5) + 5 * f (n+4) + 95 * f (n+3) + 56 * f (n+2) + (-268) * f (n+1) + (-240) * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 10080 * f n) := by
  intro n
  show 10080 * f (n+6) = (-7) * (10080 * f (n+5)) + 5 * (10080 * f (n+4)) + 95 * (10080 * f (n+3)) + 56 * (10080 * f (n+2)) + (-268) * (10080 * f (n+1)) + (-240) * (10080 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+6) + g (n+6) = (-7) * (f (n+5) + g (n+5)) + 5 * (f (n+4) + g (n+4)) + 95 * (f (n+3) + g (n+3)) + 56 * (f (n+2) + g (n+2)) + (-268) * (f (n+1) + g (n+1)) + (-240) * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^6 = (-7) * r^5 + 5 * r^4 + 95 * r^3 + 56 * r^2 + (-268) * r^1 + (-240)) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+6) = (-7) * (m * r^(n+5)) + 5 * (m * r^(n+4)) + 95 * (m * r^(n+3)) + 56 * (m * r^(n+2)) + (-268) * (m * r^(n+1)) + (-240) * (m * r^n)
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

theorem sat_0 : Sat (fun n => (-8055) * ((-5) : Int)^n) :=
  sat_geo (-8055) (-5) (by decide)

theorem sat_1 : Sat (fun n => 26360 * ((-4) : Int)^n) :=
  sat_geo 26360 (-4) (by decide)

theorem sat_2 : Sat (fun n => (-101556) * ((-2) : Int)^n) :=
  sat_geo (-101556) (-2) (by decide)

theorem sat_3 : Sat (fun n => 121310 * ((-1) : Int)^n) :=
  sat_geo 121310 (-1) (by decide)

theorem sat_4 : Sat (fun n => 43580 * (2 : Int)^n) :=
  sat_geo 43580 2 (by decide)

theorem sat_5 : Sat (fun n => (-11079) * (3 : Int)^n) :=
  sat_geo (-11079) 3 (by decide)

theorem closed_form (n : Nat) : 10080 * a n = (-8055) * ((-5) : Int)^n + 26360 * ((-4) : Int)^n + (-101556) * ((-2) : Int)^n + 121310 * ((-1) : Int)^n + 43580 * (2 : Int)^n + (-11079) * (3 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) sat_4) sat_5) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case119

namespace Case120

def a : Nat → Int
  | 0 => 7
  | 1 => 7
  | 2 => 3
  | 3 => -6
  | 4 => -3
  | 5 => -9
  | n+6 => 0 * a (n+5) + 26 * a (n+4) + 0 * a (n+3) + (-169) * a (n+2) + 0 * a (n+1) + 144 * a n

def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+6) = 0 * f (n+5) + 26 * f (n+4) + 0 * f (n+3) + (-169) * f (n+2) + 0 * f (n+1) + 144 * f n

theorem sat_scale {f : Nat → Int} (hf : Sat f) : Sat (fun n => 1680 * f n) := by
  intro n
  show 1680 * f (n+6) = 0 * (1680 * f (n+5)) + 26 * (1680 * f (n+4)) + 0 * (1680 * f (n+3)) + (-169) * (1680 * f (n+2)) + 0 * (1680 * f (n+1)) + 144 * (1680 * f n)
  rw [hf n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : Sat (fun n => f n + g n) := by
  intro n
  show f (n+6) + g (n+6) = 0 * (f (n+5) + g (n+5)) + 26 * (f (n+4) + g (n+4)) + 0 * (f (n+3) + g (n+3)) + (-169) * (f (n+2) + g (n+2)) + 0 * (f (n+1) + g (n+1)) + 144 * (f n + g n)
  rw [hf n, hg n]
  try simp only [Int.mul_add]
  try ac_rfl

theorem sat_geo (m r : Int) (h : r^6 = 0 * r^5 + 26 * r^4 + 0 * r^3 + (-169) * r^2 + 0 * r^1 + 144) : Sat (fun n => m * r^n) := by
  intro n
  show m * r^(n+6) = 0 * (m * r^(n+5)) + 26 * (m * r^(n+4)) + 0 * (m * r^(n+3)) + (-169) * (m * r^(n+2)) + 0 * (m * r^(n+1)) + 144 * (m * r^n)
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

theorem sat_0 : Sat (fun n => 12 * ((-4) : Int)^n) :=
  sat_geo 12 (-4) (by decide)

theorem sat_1 : Sat (fun n => 155 * ((-3) : Int)^n) :=
  sat_geo 155 (-3) (by decide)

theorem sat_2 : Sat (fun n => (-1533) * ((-1) : Int)^n) :=
  sat_geo (-1533) (-1) (by decide)

theorem sat_3 : Sat (fun n => 14553 * (1 : Int)^n) :=
  sat_geo 14553 1 (by decide)

theorem sat_4 : Sat (fun n => (-1895) * (3 : Int)^n) :=
  sat_geo (-1895) 3 (by decide)

theorem sat_5 : Sat (fun n => 468 * (4 : Int)^n) :=
  sat_geo 468 4 (by decide)

theorem closed_form (n : Nat) : 1680 * a n = 12 * ((-4) : Int)^n + 155 * ((-3) : Int)^n + (-1533) * ((-1) : Int)^n + 14553 * (1 : Int)^n + (-1895) * (3 : Int)^n + 468 * (4 : Int)^n := by
  have h := uniq (sat_scale sat_a) (sat_add (sat_add (sat_add (sat_add (sat_add sat_0 sat_1) sat_2) sat_3) sat_4) sat_5) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  exact h n

end Case120
