"""Shared rational-root raw-step adapter for the M8 contract."""
from dataclasses import replace
from typing import Any
from app.core.algebra.rational import Rational
from app.core.classifier.classifier import Classification
from app.core.classifier.exppoly import ExpPoly
from app.core.solvers.linear import Solution, evaluate, solve_linear


def _expression(terms: ExpPoly) -> list[dict[str, Any]]:
    return [
        {"coefficient": str(c), "power": power, "base": str(base)}
        for base, poly in sorted(terms.items(), key=lambda item: item[0])
        for power, c in enumerate(poly.coeffs)
        if not c.is_zero()
    ]



def _steps(c: Classification, s: Solution) -> list[dict[str, Any]]:
    assert s.start is not None and c.valid_from is not None
    given = c.problem.initial_conditions
    # Phần thuần nhất = nghiệm cuối trừ nghiệm riêng; hằng số đọc theo cơ sở n^j r^n.
    basis = [(j, r) for r, m in s.roots for j in range(m)]
    names = [f"C{i}" for i in range(1, len(basis) + 1)]
    # Giải lại không điều kiện đầu thì `terms` chính là nghiệm riêng.
    bare = replace(c, problem=replace(c.problem, initial_conditions={}), valid_from=None)
    particular = solve_linear(bare).terms
    constants = {}
    for name, (j, r) in zip(names, basis):
        total = s.terms[r][j] if r in s.terms else Rational(0)
        extra = particular[r][j] if r in particular else Rational(0)
        constants[name] = total - extra

    equations = [
        {
            "coefficients": {name: str(Rational(n) ** j * r ** n) for name, (j, r) in zip(names, basis)},
            "rhs": str(given[n] - evaluate(particular, n)),
        }
        for n in range(s.start, c.valid_from)
    ]
    homogeneous, position = [], 0
    for r, multiplicity in s.roots:
        homogeneous.append({"root": str(r), "constants": names[position:position + multiplicity]})
        position += multiplicity

    data: list[tuple[str, dict[str, Any]]] = [
        ("classification", {"order": len(c.coefficients)}),
        ("characteristic_equation", {"coefficients": [str(x) for x in c.coefficients]}),
        ("roots", {"roots": [{"value": str(r), "multiplicity": m} for r, m in s.roots]}),
        ("homogeneous_solution", {"terms": homogeneous}),
    ]
    if c.forcing:
        data.append(("particular_solution", {"expression": _expression(particular)}))
    data += [
        ("initial_system", {"equations": equations}),
        ("constants", {"values": {name: str(v) for name, v in constants.items()}}),
        ("final_formula", {"expression": _expression(s.terms)}),
    ]
    return [{"kind": kind, "data": payload} for kind, payload in data]

