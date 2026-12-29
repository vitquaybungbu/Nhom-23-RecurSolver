"""Exact wire values: rational strings or {a,b,d} representing a+b*sqrt(d)."""
import re
from fractions import Fraction
from typing import Any

from .models import ExplanationError


def rational(value: Any) -> Fraction:
    if type(value) is int or (isinstance(value, str) and re.fullmatch(r'-?[0-9]+(/0*[1-9][0-9]*)?', value)):
        return Fraction(value)
    raise ExplanationError('INVALID_VALUE', f'Not a rational: {value!r}')


def components(value: Any) -> tuple[Fraction, Fraction, int]:
    if isinstance(value, dict):
        if set(value) != {'a', 'b', 'd'} or type(value['d']) is not int or value['d'] in (0, 1):
            raise ExplanationError('INVALID_VALUE', 'Invalid quadratic value')
        a, b = rational(value['a']), rational(value['b'])
        if not b:
            raise ExplanationError('INVALID_VALUE', 'Use a rational for zero radical coefficient')
        return a, b, value['d']
    return rational(value), Fraction(0), 1


def rat_latex(q: Fraction) -> str:
    if q.denominator == 1:
        return str(q.numerator)
    return ('-' if q < 0 else '') + rf'\frac{{{abs(q.numerator)}}}{{{q.denominator}}}'


def exact_text(value: Any, latex: bool = False) -> str:
    a, b, d = components(value)
    fmt = rat_latex if latex else str
    if not b:
        return fmt(a)
    root = (r'\mathrm{i}' if d == -1 else (rf'\sqrt{{{abs(d)}}}' + (r'\mathrm{i}' if d < 0 else ''))) if latex else f'sqrt({d})'
    term = (fmt(abs(b)) + (' ' if latex else '*') if abs(b) != 1 else '') + root
    if not a:
        return ('-' if b < 0 else '') + term
    return fmt(a) + (' - ' if b < 0 else ' + ') + term


def is_zero(value: Any) -> bool:
    a, b, _ = components(value)
    return not a and not b
