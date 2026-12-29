"""M4.4: Định lý thợ cho T(n) = a*T(n/b) + f(n)  (Giáo trình, Định lý 2.16).

Đầu vào đã chuẩn hóa: f(n) là tổng các số hạng c * n^k * (log n)^p,
mỗi số hạng là bộ (c, k, p) với c, k, p là int, Fraction hoặc chuỗi "p/q".
Phạm vi: chưa nhận f có thừa số mũ (2^n), giai thừa, hoặc bậc k vô tỷ.

So sánh k với c* = log_b(a) được làm CHÍNH XÁC, không dùng float:
với k = u/v (v > 0) và b > 1:  k < c*  <=>  b^u < a^v.

Định lý không áp dụng được thì ném MasterNotApplicable, không tự ép trường hợp.
"""
from __future__ import annotations

import math
import re
from collections.abc import Sequence
from dataclasses import dataclass
from fractions import Fraction
from typing import Any

_RATIONAL = re.compile(r"-?[0-9]+(/0*[1-9][0-9]*)?")
_MAX_PART = 10**6        # tử và mẫu của a, b, c, k, p
_MAX_EXPONENT = 1000     # tử và mẫu của k (số mũ dùng để so sánh chính xác)
_MAX_TERMS = 20
_MAX_DENOMINATOR = 64    # tìm c* hữu tỷ với mẫu tối đa

Term = tuple[Fraction, Fraction, Fraction]  # (c, k, p)


class MasterInputError(ValueError):
    """Dữ liệu vào sai dạng (ánh xạ sang INVALID_INPUT)."""
    code = "INVALID_INPUT"


class MasterNotApplicable(ValueError):
    """Định lý thợ không áp dụng được (ánh xạ sang MASTER_NOT_APPLICABLE).

    reason: "a_below_1" | "b_not_above_1" | "f_not_positive" | "log_gap"
    """
    code = "MASTER_NOT_APPLICABLE"

    def __init__(self, reason: str, message: str):
        super().__init__(message)
        self.reason = reason
        self.message = message


def _rational(value: int | Fraction | str, name: str) -> Fraction:
    is_number = isinstance(value, (int, Fraction)) and not isinstance(value, bool)
    is_text = (isinstance(value, str) and len(value) <= 40
               and _RATIONAL.fullmatch(value) is not None)
    if not (is_number or is_text):
        raise MasterInputError(f'{name} phải là số nguyên, Fraction hoặc chuỗi "p/q".')
    result = Fraction(value)
    if abs(result.numerator) > _MAX_PART or result.denominator > _MAX_PART:
        raise MasterInputError(f"{name} quá lớn.")
    return result


def _parse_f(f_terms: Sequence[Sequence[int | Fraction | str]]) -> list[Term]:
    """Gộp các số hạng cùng (k, p), bỏ số hạng triệt tiêu."""
    if not isinstance(f_terms, (list, tuple)) or not f_terms:
        raise MasterInputError("f(n) phải là danh sách khác rỗng các bộ (c, k, p).")
    if len(f_terms) > _MAX_TERMS:
        raise MasterInputError(f"f(n) có quá nhiều số hạng (tối đa {_MAX_TERMS}).")
    total: dict[tuple[Fraction, Fraction], Fraction] = {}
    for term in f_terms:
        if not isinstance(term, (list, tuple)) or len(term) != 3:
            raise MasterInputError("Mỗi số hạng của f(n) phải là bộ (c, k, p).")
        c, k, p = (_rational(v, name) for v, name in zip(term, ("c", "k", "p")))
        if abs(k.numerator) > _MAX_EXPONENT or k.denominator > _MAX_EXPONENT:
            raise MasterInputError("Số mũ k nằm ngoài giới hạn.")
        total[(k, p)] = total.get((k, p), 0) + c
    terms = [(c, k, p) for (k, p), c in total.items() if c != 0]
    if not terms:
        raise MasterInputError("f(n) bằng 0: định lý thợ cần f(n) dương.")
    return sorted(terms, key=lambda t: (t[1], t[2]), reverse=True)  # trội nhất đứng đầu


def _compare(k: Fraction, a: Fraction, b: Fraction) -> int:
    """Dấu của k - log_b(a): -1, 0, 1. Chính xác (b > 1, a >= 1)."""
    left, right = b ** k.numerator, a ** k.denominator
    return (left > right) - (left < right)


def _log(x: Fraction) -> float:
    return math.log(x.numerator) - math.log(x.denominator)


def _exact_critical(a: Fraction, b: Fraction) -> Fraction | None:
    """c* nếu là số hữu tỷ có mẫu <= 64, ngược lại None. Float chỉ để gợi ý ứng viên."""
    estimate = _log(a) / _log(b)
    for q in range(1, _MAX_DENOMINATOR + 1):
        u = round(estimate * q)
        if abs(u) <= _MAX_EXPONENT and _compare(Fraction(u, q), a, b) == 0:
            return Fraction(u, q)
    return None


# ---- Hiển thị ------------------------------------------------------------

def _exp_text(e: Fraction) -> str:
    return str(e) if e >= 0 and e.denominator == 1 else f"({e})"


def _growth(k_text: str | None, p: Fraction, latex: bool) -> str:
    """n^k * log(n)^p. k_text=None nghĩa là k = 0; "1" nghĩa là k = 1."""
    factors = []
    if k_text is not None:
        if k_text == "1":
            factors.append("n")
        else:
            factors.append(f"n^{{{k_text}}}" if latex else f"n^{k_text}")
    if p != 0:
        log = r"\log" if latex else "log"
        if p == 1:
            factors.append(rf"{log} n")
        elif latex:
            factors.append(rf"{log}^{{{p}}} n")
        else:
            factors.append(f"log(n)^{_exp_text(p)}")
    return (r"\," if latex else "*").join(factors) or "1"


def _power_text(k: Fraction, latex: bool) -> str | None:
    if k == 0:
        return None
    return str(k) if latex else _exp_text(k)


def _f_text(terms: list[Term], latex: bool) -> str:
    text = ""
    for c, k, p in terms:
        growth, size = _growth(_power_text(k, latex), p, latex), abs(c)
        if growth == "1":
            body = str(size)
        elif size == 1:
            body = growth
        else:
            body = f"{size}{' ' if latex else '*'}{growth}"
        sign = "-" if c < 0 else "+"
        text += f" {sign} {body}" if text else (f"-{body}" if c < 0 else body)
    return text


# ---- Kết quả -------------------------------------------------------------

@dataclass(frozen=True)
class MasterResult:
    case: int                          # 1, 2 hoặc 3
    a: Fraction
    b: Fraction
    f_terms: tuple[Term, ...]          # số hạng trội đứng đầu
    critical_exponent: Fraction | None  # c* nếu hữu tỷ, ngược lại None
    formula: str                       # vd "T(n) = Theta(n^2)"
    formula_latex: str
    steps: tuple[dict[str, Any], ...]

    def to_dict(self) -> dict[str, Any]:
        """Đúng hình dạng SolutionResult (Data Model bước 0)."""
        return {
            "status": "success",
            "recurrence_type": "DIVIDE_AND_CONQUER",
            "method": "MASTER_THEOREM",
            "formula": self.formula,
            "formula_latex": self.formula_latex,
            "steps": [dict(step, meta=dict(step["meta"])) for step in self.steps],
        }


def solve_master(a: int | Fraction | str, b: int | Fraction | str, f_terms: Sequence[Sequence[int | Fraction | str]]) -> MasterResult:
    """Điểm vào của M4.4."""
    a, b = _rational(a, "a"), _rational(b, "b")
    terms = _parse_f(f_terms)
    if a < 1:
        raise MasterNotApplicable("a_below_1", f"Không áp dụng được: cần a >= 1, nhận a = {a}.")
    if b <= 1:
        raise MasterNotApplicable("b_not_above_1", f"Không áp dụng được: cần b > 1, nhận b = {b}.")
    c, k, p = terms[0]
    if c < 0:
        raise MasterNotApplicable(
            "f_not_positive",
            "Không áp dụng được: số hạng trội của f(n) âm nên f(n) không dương khi n lớn.")

    exact = _exact_critical(a, b)
    if exact is not None:
        star_text, star_latex = str(exact), str(exact)
        star_power = _power_text(exact, False), _power_text(exact, True)
    else:
        approx = f"{_log(a) / _log(b):.4f}"
        star_text = f"log_{b}({a}) ≈ {approx}"
        star_latex = rf"\log_{{{b}}} {a} \approx {approx}"
        star_power = f"(log_{b}({a}))", rf"\log_{{{b}}} {a}"

    sign = _compare(k, a, b)
    f_plain, f_latex = _f_text(terms, False), _f_text(terms, True)
    if sign == 0 and p != 0:
        raise MasterNotApplicable(
            "log_gap",
            f"Không áp dụng được: f(n) = {f_plain} có cùng bậc đa thức với n^c* "
            f"(c* = {star_text}) nhưng lệch một thừa số logarit, rơi vào khe hở giữa "
            "các trường hợp của định lý. Hãy dùng cây đệ quy hoặc Akra–Bazzi.")

    steps: list[dict[str, Any]] = []

    def add(kind: str, title: str, latex: str, explanation: str, **meta: object) -> None:
        steps.append({"index": len(steps) + 1, "kind": kind, "title": title, "latex": latex,
                      "explanation": explanation,
                      "meta": {key: str(value) for key, value in meta.items()}})

    add("SETUP", "Nhận dạng truy hồi chia để trị",
        rf"T(n) = {'' if a == 1 else str(a) + chr(92) + ','}T\!\left(\frac{{n}}{{{b}}}\right) + {f_latex}",
        f"a = {a}, b = {b}, f(n) = {f_plain}.",
        conditions="a >= 1, b > 1, f(n) dương khi n đủ lớn; T(n) nhỏ là Theta(1); "
                   "bỏ qua phần nguyên của n/b.")
    critical = (rf"c^* = \log_{{{b}}} {a} = {star_latex}" if exact is not None
                else f"c^* = {star_latex}")
    add("TRANSFORM", "Tính số mũ tới hạn", critical,
        f"c* = log_b(a) = {star_text}.", critical_exponent=star_text)

    relation = {-1: "<", 0: "=", 1: ">"}[sign]
    add("TRANSFORM", "So sánh f(n) với n^c*", rf"{k} {relation} c^*",
        f"Số hạng trội của f(n) có bậc k = {k}. So sánh chính xác b^{k.numerator} với "
        f"a^{k.denominator} cho k {relation} c*.",
        exponent=k, log_power=p, relation=relation)

    if sign < 0:
        case = 1
        k_text, latex_k, result_p = star_power[0], star_power[1], Fraction(0)
        reason = "f(n) = O(n^(c* - ε)) với ε > 0: chi phí dồn ở các lá."
    elif sign == 0:
        case = 2
        k_text, latex_k, result_p = star_power[0], star_power[1], Fraction(1)
        reason = "f(n) = Theta(n^c*): mỗi tầng của cây đệ quy đóng góp như nhau."
    else:
        case = 3
        k_text, latex_k, result_p = _power_text(k, False), _power_text(k, True), p
        reason = "f(n) = Omega(n^(c* + ε)) và thỏa điều kiện chính quy: chi phí dồn ở gốc."
        # a*f(n/b)/f(n) -> a / b^k < 1 (vì k > c*), nên tồn tại c < 1.
        ratio = f"{a}/{b}^{_exp_text(k)}"
        add("CHECK", "Kiểm tra điều kiện chính quy",
            rf"\lim_{{n\to\infty}} \frac{{a f(n/b)}}{{f(n)}} = \frac{{{a}}}{{{b}^{{{k}}}}} < 1",
            f"Giới hạn của a*f(n/b)/f(n) bằng {ratio} < 1 vì k > c*, nên với mọi c nằm giữa "
            "giới hạn này và 1 ta có a*f(n/b) <= c*f(n) khi n đủ lớn.", limit=ratio)

    # c* = 1 hay k = 1 hiển thị là "n"; bậc 0 bị lược bỏ.
    theta = _growth(k_text, result_p, False)
    theta_latex = _growth(latex_k, result_p, True)
    formula = f"T(n) = Theta({theta})"
    formula_latex = rf"T(n) = \Theta\left({theta_latex}\right)"
    add("RESULT", f"Kết luận: trường hợp {case}", formula_latex,
        f"{reason} Vậy {formula}.", case=case)

    return MasterResult(case, a, b, tuple(terms), exact, formula, formula_latex, tuple(steps))
