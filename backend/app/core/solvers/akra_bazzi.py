"""M4.5, phần 2: kết luận Akra-Bazzi.

T(n) = Theta( n^p * (1 + tích phân từ n0 đến n của g(u)/u^(p+1) du) ),
g(n) = tổng c * n^k * (log n)^q, truyền vào dạng bộ (c, k, q) như định lý thợ.

Số hạng trội (k, q) quyết định tích phân:
    k > p               -> Theta(n^k log^q n)
    k < p               -> Theta(n^p)                 (tích phân hội tụ)
    k = p, q > -1       -> Theta(n^p log^(q+1) n)
    k = p, q = -1       -> Theta(n^p log log n)
    k = p, q < -1       -> Theta(n^p)                 (tích phân hội tụ)
Cận dưới n0 > 1 để log^q u xác định khi q âm; không ảnh hưởng cấp tiệm cận.
"""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from fractions import Fraction
from typing import Any

from .akra_exponent import (
    AkraBazziInputError,
    AkraBazziNotApplicable,
    Exponent,
    compare_with_p,
    find_exponent,
)
from .master import MasterInputError, Term, _f_text, _growth, _parse_f, _power_text


@dataclass(frozen=True)
class AkraBazziResult:
    exponent: Exponent
    g_terms: tuple[Term, ...]   # số hạng trội đứng đầu
    relation: str               # k so với p: "<", "=", ">"
    formula: str
    formula_latex: str
    steps: tuple[dict[str, Any], ...]

    def to_dict(self) -> dict[str, Any]:
        """Đúng hình dạng SolutionResult (Data Model bước 0)."""
        return {
            "status": "success",
            "recurrence_type": "AKRA_BAZZI",
            "method": "AKRA_BAZZI",
            "formula": self.formula,
            "formula_latex": self.formula_latex,
            "steps": [dict(step, meta=dict(step["meta"])) for step in self.steps],
        }


def solve_akra_bazzi(branches: Sequence[Sequence[int | Fraction | str]], g_terms: Sequence[Sequence[int | Fraction | str]]) -> AkraBazziResult:
    """Điểm vào của M4.5. branches = [(a_i, b_i)], g_terms = [(c, k, q)]."""
    try:
        terms = _parse_f(g_terms)
    except MasterInputError as error:
        raise AkraBazziInputError(str(error).replace("f(n)", "g(n)")) from error
    exponent = find_exponent(branches)
    c, k, q = terms[0]
    if c < 0:
        raise AkraBazziNotApplicable(
            "g_negative", "Không áp dụng được: số hạng trội của g(n) âm, cần g(n) >= 0.")

    exact = exponent.exact
    if exact is not None:
        p_text, p_name = str(exact), str(exact)
    else:
        p_text = p_name = f"{float((exponent.low + exponent.high) / 2):.6f}"
    g_plain, g_latex = _f_text(terms, False), _f_text(terms, True)

    steps: list[dict[str, Any]] = []

    def add(kind: str, title: str, latex: str, explanation: str, **meta: object) -> None:
        steps.append({"index": len(steps) + 1, "kind": kind, "title": title, "latex": latex,
                      "explanation": explanation,
                      "meta": {key: str(value) for key, value in meta.items()}})

    def fraction_latex(x: Fraction) -> str:
        return str(x) if x.denominator == 1 else rf"\frac{{{x.numerator}}}{{{x.denominator}}}"

    def branch_latex(a: Fraction, b: Fraction, power: str) -> str:
        head = "" if a == 1 else fraction_latex(a) + r"\cdot "
        return rf"{head}\left({fraction_latex(b)}\right)^{{{power}}}"

    recursion = " + ".join(
        ("" if a == 1 else fraction_latex(a) + r"\,")
        + rf"T\!\left({fraction_latex(b)}\,n\right)" for a, b in exponent.terms)
    add("SETUP", "Nhận dạng truy hồi Akra–Bazzi", rf"T(n) = {recursion} + {g_latex}",
        f"g(n) = {g_plain}; các nhánh (a_i, b_i): "
        + ", ".join(f"({a}, {b})" for a, b in exponent.terms) + ".",
        conditions="a_i > 0, 0 < b_i < 1, g(n) >= 0 khi n đủ lớn và tăng kiểu đa thức; "
                   "T(n) nhỏ là Theta(1); độ lệch h_i(n) (gồm phần nguyên) giả thiết là "
                   "O(n / log^2 n).")

    equation = " + ".join(branch_latex(a, b, "p") for a, b in exponent.terms)
    add("ROOTS", "Tìm số mũ p",
        equation + rf" = 1 \Rightarrow p {'=' if exact is not None else chr(92) + 'approx'} {p_name}",
        "Vế trái giảm ngặt theo p nên nghiệm là duy nhất; "
        + (f"p = {p_name} đúng." if exact is not None else
           f"chia đôi đến khoảng rộng không quá 10^-12, p ≈ {p_name}."),
        p=p_name, low=exponent.low, high=exponent.high)

    sign = compare_with_p(k, exponent.terms)
    relation = {-1: "<", 0: "=", 1: ">"}[sign]
    # Ký hiệu của n^p: số cụ thể nếu p hữu tỷ, ngược lại giữ chữ p.
    p_power = ((_power_text(exact, False), _power_text(exact, True))
               if exact is not None else ("p", "p"))

    if sign > 0:
        theta = _growth(_power_text(k, False), q, False)
        theta_latex = _growth(_power_text(k, True), q, True)
        integral = "Tích phân tăng như n^(k - p) * log^q n."
    elif sign == 0 and q == -1:
        power = _growth(p_power[0], Fraction(0), False)
        power_latex = _growth(p_power[1], Fraction(0), True)
        theta = "log(log n)" if power == "1" else f"{power}*log(log n)"
        theta_latex = (r"\log\log n" if power_latex == "1"
                       else rf"{power_latex}\,\log\log n")
        integral = "Tích phân của 1/(u log u) tăng như log(log n)."
    else:
        log_power = q + 1 if sign == 0 and q > -1 else Fraction(0)
        theta = _growth(p_power[0], log_power, False)
        theta_latex = _growth(p_power[1], log_power, True)
        integral = ("Tích phân tăng như log^(q+1) n." if log_power
                    else "Tích phân hội tụ nên 1 + tích phân là Theta(1).")

    add("TRANSFORM", "Ước lượng tích phân",
        rf"\int_{{n_0}}^{{n}} \frac{{g(u)}}{{u^{{p+1}}}}\,du, \quad k = {k} {relation} p",
        f"Số hạng trội của g có k = {k}, q = {q}; k {relation} p. {integral}",
        exponent=k, log_power=q, relation=relation)

    suffix, suffix_latex = "", ""
    if exact is None and sign <= 0:  # công thức còn chữ p
        suffix, suffix_latex = f" với p ≈ {p_text}", rf", \quad p \approx {p_text}"
    formula = f"T(n) = Theta({theta}){suffix}"
    formula_latex = rf"T(n) = \Theta\left({theta_latex}\right){suffix_latex}"
    add("RESULT", "Kết luận", formula_latex, f"Theo định lý Akra–Bazzi, {formula}.")

    return AkraBazziResult(exponent, tuple(terms), relation, formula, formula_latex, tuple(steps))
