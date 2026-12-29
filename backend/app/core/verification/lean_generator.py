"""M7 phần 1: sinh tệp Lean 4 chứng minh công thức tường minh.

Phạm vi: truy hồi tuyến tính thuần nhất a_n = c_1 a_{n-1} + ... + c_k a_{n-k},
c_i và điều kiện đầu NGUYÊN, đa thức đặc trưng có k nghiệm nguyên phân biệt.
(Đa thức hệ số đầu 1, hệ số nguyên: nghiệm hữu tỷ luôn là nghiệm nguyên.)
Hằng số có thể hữu tỷ, nên định lý viết dạng D*a(n) = tổng N_i*r_i^n.

Tệp sinh ra chỉ dùng Lean 4 lõi (không Mathlib). Chứng minh: (1) a thỏa truy hồi, (2) mỗi số hạng m*r^n thỏa truy hồi, (3) tổng của
chúng cũng vậy, (4) hai dãy thỏa truy hồi và trùng k giá trị đầu thì bằng nhau.
"""
from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from fractions import Fraction

from ..fast_compute import validate_input

MAX_ORDER = 6
MAX_VALUE = 10**6


class LeanNotSupported(ValueError):
    """Ngoài phạm vi sinh chứng minh.

    reason: "order" | "not_integer" | "too_large" | "zero_last_coeff" | "roots"
    """

    def __init__(self, reason: str, message: str):
        super().__init__(message)
        self.reason = reason
        self.message = message


@dataclass(frozen=True)
class ClosedForm:
    roots: tuple[int, ...]
    constants: tuple[Fraction, ...]
    powers: tuple[int, ...] = ()      # rỗng = toàn 0
    # a_n = tổng constants[i] * n^powers[i] * roots[i]^n  (nghiệm bội thì root lặp lại)


def _integers(values: Sequence[int | Fraction], name: str) -> list[int]:
    result = []
    for v in values:
        if Fraction(v).denominator != 1:
            raise LeanNotSupported("not_integer", f"{name} phải nguyên.")
        if abs(int(v)) > MAX_VALUE:
            raise LeanNotSupported("too_large", f"{name} vượt quá {MAX_VALUE}.")
        result.append(int(v))
    return result


def _check(coeffs: Sequence[int | Fraction], init: Sequence[int | Fraction]) -> tuple[list[int], list[int]]:
    validate_input(coeffs, init, n=0)     # dùng chung quy tắc với M6
    if len(coeffs) > MAX_ORDER:
        raise LeanNotSupported("order", f"Chỉ hỗ trợ cấp <= {MAX_ORDER}.")
    c, a0 = _integers(coeffs, "Hệ số"), _integers(init, "Điều kiện đầu")
    if c[-1] == 0:
        raise LeanNotSupported("zero_last_coeff", "Hệ số c_k phải khác 0.")
    return c, a0


def _char_poly(c: list[int], x: int) -> int:
    value = 1
    for ci in c:
        value = value * x - ci
    return value


def integer_roots(c: list[int]) -> list[int]:
    """Các nghiệm nguyên khác nhau: phải là ước của c_k."""
    last = abs(c[-1])
    divisors: set[int] = set()
    for d in range(1, math.isqrt(last) + 1):
        if last % d == 0:
            divisors.update((d, last // d))
    candidates = sorted(divisors | {-d for d in divisors})
    return [r for r in candidates if _char_poly(c, r) == 0]


def root_multiplicities(c: list[int]) -> list[tuple[int, int]]:
    """[(nghiệm nguyên, bội)], đếm bội bằng chia Horner liên tiếp."""
    poly = [1] + [-ci for ci in c]                 # bậc cao đến thấp
    result = []
    for r in integer_roots(c):
        count = 0
        while len(poly) > 1:
            row = [poly[0]]
            for coefficient in poly[1:]:
                row.append(coefficient + r * row[-1])
            if row[-1] != 0:                       # số dư khác 0
                break
            poly, count = row[:-1], count + 1
        result.append((r, count))
    return result


def _solve_constants(basis: list[tuple[int, int]], init: list[int]) -> list[Fraction]:
    """Giải tổng x_i * n^j_i * r_i^n = a_n, n = 0..k-1 (Gauss-Jordan, ma trận khả nghịch)."""
    k = len(basis)
    m = [[Fraction(n ** j * r ** n) for r, j in basis] + [Fraction(init[n])] for n in range(k)]
    for col in range(k):
        pivot = next(i for i in range(col, k) if m[i][col] != 0)
        m[col], m[pivot] = m[pivot], m[col]
        m[col] = [v / m[col][col] for v in m[col]]
        for i in range(k):
            if i != col and m[i][col] != 0:
                m[i] = [x - m[i][col] * y for x, y in zip(m[i], m[col])]
    return [row[k] for row in m]


def closed_form(coeffs: Sequence[int | Fraction], init: Sequence[int | Fraction]) -> ClosedForm:
    """Tạm dùng cho đến khi M4 tuyến tính xong; khi đó M4 cung cấp ClosedForm."""
    c, a0 = _check(coeffs, init)
    basis = [(r, j) for r, count in root_multiplicities(c) for j in range(count)]
    if len(basis) != len(c):
        raise LeanNotSupported("roots", "Chỉ nhận nghiệm nguyên (chưa nhận vô tỷ, phức).")
    roots, powers = zip(*basis)
    return ClosedForm(roots, tuple(_solve_constants(basis, a0)), powers)


def _lit(v: int) -> str:
    return str(v) if v >= 0 else f"({v})"


def generate_lean(coeffs: Sequence[int | Fraction], init: Sequence[int | Fraction], form: ClosedForm | None = None,
                  namespace: str = "RecurSolver") -> str:
    """Trả về nội dung tệp .lean. `form` sai thì Lean sẽ từ chối, không phải Python."""
    c, a0 = _check(coeffs, init)
    form = form or closed_form(c, a0)
    k = len(c)
    d = math.lcm(*(q.denominator for q in form.constants))
    # Gom theo nghiệm: {r: [(j, D*hằng số)]} cho các số hạng n^j * r^n.
    groups: dict[int, list[tuple[int, int]]] = {}
    for r, j, q in zip(form.roots, form.powers or (0,) * len(form.roots), form.constants):
        groups.setdefault(r, []).append((j, int(q * d)))
    rhs = " + ".join(_term(r, parts, "n", "n") for r, parts in groups.items()) or "0"
    body = _combine(c, lambda j: f"a {_at(j)}")

    lines = ["-- Sinh tự động bởi RecurSolver (M7). Chỉ dùng Lean 4 lõi.",
             f"namespace {namespace}", "",
             "def a : Nat → Int"]
    lines += [f"  | {n} => {v}" for n, v in enumerate(a0)]
    lines += [f"  | n+{k} => {body}", ""]
    lines += _general_lemmas(c, d)

    # Phần riêng của bài: dãy a thỏa truy hồi, từng nghiệm thỏa truy hồi, k giá trị đầu.
    lines += ["theorem sat_a : Sat a := by",
              "  intro n",
              "  simp only [a]", ""]
    for i, (r, parts) in enumerate(groups.items()):
        term = _term(r, parts, "n", "n")
        lines += [f"theorem sat_{i} : Sat (fun n => {term}) :="]
        if all(j == 0 for j, _ in parts):
            lines += [f"  sat_geo {_lit(parts[0][1])} {_lit(r)} (by decide)", ""]
        else:                                   # nghiệm bội: đẳng thức đa thức theo n
            def shifted(j: int, r: int=r, parts: list[tuple[int, int]]=parts) -> str:
                return _term(r, parts, f"(n+{j} : Nat)" if j else "n", _at(j))

            def wrapped_shift(j: int, shift: Callable[[int], str] = shifted) -> str:
                return f"({shift(j)})"

            lines[-1] += " by"
            lines += ["  intro n",
                      f"  show {shifted(k)} = {_combine(c, wrapped_shift)}",
                      "  simp only [Int.pow_add, Int.natCast_add]",
                      f"  generalize ({_lit(r)} : Int)^n = p",
                      "  generalize (n : Int) = x",
                      "  grind", ""]
    if not groups:
        zero = _combine(c, lambda j: "(0 : Int)")
        lines += ["theorem sat_0 : Sat (fun _ => (0 : Int)) := by",
                  "  intro n",
                  f"  show (0 : Int) = {zero}",
                  "  decide", ""]
    total = "sat_0"
    for i in range(1, len(groups)):
        total = f"(sat_add {total} sat_{i})"

    bases = " ".join("(by decide)" for _ in range(k))
    lines += [f"theorem closed_form (n : Nat) : {d} * a n = {rhs} := by",
              f"  have h := uniq (sat_scale sat_a) {total} {bases}",
              "  exact h n", "",
              f"end {namespace}", ""]
    return "\n".join(lines)


def _term(r: int, parts: list[tuple[int, int]], index: str, exponent: str) -> str:
    """(m0 + m1*n + m2*n^2 ...) * r^n; chỉ có m0 thì viết m0 * r^n."""
    power = f"({_lit(r)} : Int)^{exponent}"
    if all(j == 0 for j, _ in parts):
        return f"{_lit(parts[0][1])} * {power}"
    cast = f"({index} : Int)"
    poly = " + ".join(_lit(m) if j == 0 else
                      f"{_lit(m)} * {cast}" + (f"^{j}" if j > 1 else "")
                      for j, m in parts)
    return f"({poly}) * {power}"


def _at(j: int) -> str:
    return f"(n+{j})" if j else "n"


def _combine(c: list[int], term: Callable[[int], str]) -> str:
    """c_1*term(k-1) + ... + c_k*term(0)."""
    k = len(c)
    return " + ".join(f"{_lit(ci)} * {term(k - i)}" for i, ci in enumerate(c, 1))


def _general_lemmas(c: list[int], d: int) -> list[str]:
    """Bổ đề chung, f và r là BIẾN nên Lean không phải tính số lớn hay khai triển a.

    Không dùng omega: chỉ viết lại và so khớp giao hoán, kết hợp (ac_rfl).
    """
    k = len(c)
    def of(name: str) -> str:
        return _combine(c, lambda j: f"{name} {_at(j)}")
    scaled = _combine(c, lambda j: f"({d} * f {_at(j)})")
    summed = _combine(c, lambda j: f"(f {_at(j)} + g {_at(j)})")
    geo = _combine(c, lambda j: f"(m * r^{_at(j)})")
    # Phương trình đặc trưng; số hạng tự do viết là c_k (không có r^0).
    char = " + ".join(f"{_lit(ci)} * r^{k - i}" if i < k else _lit(ci)
                      for i, ci in enumerate(c, 1))

    lines = [f"def Sat (f : Nat → Int) : Prop := ∀ n : Nat, f (n+{k}) = {of('f')}", "",
             ("theorem sat_scale {f : Nat → Int} (hf : Sat f) : "
             f"Sat (fun n => {d} * f n) := by"),
             "  intro n",
             f"  show {d} * f (n+{k}) = {scaled}",
             "  rw [hf n]",
             "  try simp only [Int.mul_add]",
             "  try ac_rfl", "",
             ("theorem sat_add {f g : Nat → Int} (hf : Sat f) (hg : Sat g) : "
             "Sat (fun n => f n + g n) := by"),
             "  intro n",
             f"  show f (n+{k}) + g (n+{k}) = {summed}",
             "  rw [hf n, hg n]",
             "  try simp only [Int.mul_add]",
             "  try ac_rfl", "",
             (f"theorem sat_geo (m r : Int) (h : r^{k} = {char}) : "
             "Sat (fun n => m * r^n) := by"),
             "  intro n",
             f"  show m * r^(n+{k}) = {geo}",
             "  simp only [Int.pow_add]",
             "  rw [h]",
             "  try simp only [Int.mul_add]",
             "  try ac_rfl", ""]

    # Hai dãy cùng thỏa truy hồi và trùng k giá trị đầu thì trùng nhau.
    def same(j: int) -> str:
        return f"f {_at(j)} = g {_at(j)}"
    block = " ∧ ".join(same(j) for j in range(k))
    hyps = " ".join(f"(b{j} : f {j} = g {j})" for j in range(k))
    es = [f"e{j}" for j in range(k)]
    bs = [f"b{j}" for j in range(k)]
    base = bs[0] if k == 1 else "⟨" + ", ".join(bs) + "⟩"
    lines += ["theorem uniq {f g : Nat → Int} (hf : Sat f) (hg : Sat g)",
              f"    {hyps} : ∀ n : Nat, f n = g n := by",
              f"  have block : ∀ n : Nat, {block} := by",
              "    intro n",
              "    induction n with",
              f"    | zero => exact {base}",
              "    | succ n ih =>"]
    if k > 1:
        lines += [f"      obtain ⟨{', '.join(es)}⟩ := ih"]
    else:
        lines += ["      have e0 := ih"]
    lines += [f"      have hk : f (n+{k}) = g (n+{k}) := by",
              f"        rw [hf n, hg n, {', '.join(es)}]",
              "      exact " + ("hk" if k == 1 else "⟨" + ", ".join(es[1:] + ["hk"]) + "⟩"),
              "  intro n",
              "  exact " + ("block n" if k == 1 else "(block n).1"), ""]
    return lines
