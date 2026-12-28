from fractions import Fraction

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from app.core.algebra.rational import Rational as R
from app.core.parser.ast import BinOp, Call, Equation, Neg, Num, Var
from app.core.parser.errors import ParseError
from app.core.parser.parser import MAX_DEPTH, parse

n = Var("n")


def num(k):
    return Num(R(k))


def rhs(text):
    return parse("y=" + text)[0].rhs


def a(k):
    return Call("a", BinOp("-", n, num(k)))


def test_project_example():
    eqs = parse("a(n)=5a(n-1)-6a(n-2)+2^n, a(0)=1, a(1)=4")
    body = BinOp("+",
                 BinOp("-", BinOp("*", num(5), a(1)), BinOp("*", num(6), a(2))),
                 BinOp("^", num(2), n))
    assert eqs == [Equation(Call("a", n), body),
                   Equation(Call("a", num(0)), num(1)),
                   Equation(Call("a", num(1)), num(4))]


def test_conventions():
    assert rhs("-2^n") == Neg(BinOp("^", num(2), n))
    assert rhs("2^3^2") == BinOp("^", num(2), BinOp("^", num(3), num(2)))
    assert rhs("2^-n") == BinOp("^", num(2), Neg(n))
    assert rhs("n(n+1)") == BinOp("*", n, BinOp("+", n, num(1)))
    assert rhs("2^n(n+1)") == BinOp("*", BinOp("^", num(2), n), BinOp("+", n, num(1)))
    assert rhs("2n^2") == BinOp("*", num(2), BinOp("^", n, num(2)))
    assert rhs("1/2*n") == BinOp("*", BinOp("/", num(1), num(2)), n)
    assert parse("T(x)=x(x+1)", variable="x")[0].rhs == BinOp("*", Var("x"), BinOp("+", Var("x"), num(1)))


@pytest.mark.parametrize("bad,pos", [
    ("", 0), ("a(n)", 4), ("a(n)=", 5), ("a(n)=1=2", 6), ("a(n=1", 3), ("a(n)=1)", 6),
    ("y=2 3", 4), ("y=n 2", 4), ("y=1/2n", 5), ("y=a(1,2)", 5), ("y=()", 3), ("y=2**", 5),
])
def test_errors_with_position(bad, pos):
    with pytest.raises(ParseError) as e:
        parse(bad)
    assert e.value.pos == pos


@pytest.mark.parametrize("deep", [
    "(" * 900 + "1" + ")" * 900, "-" * 1900 + "1", "2^" * 900 + "2",
    "1" + "+1" * 900, "n" * 1 + "(n)" * 600, "a(" * 600 + "n" + ")" * 600,
])
def test_too_deep_is_parse_error(deep):
    with pytest.raises(ParseError):
        parse("y=" + deep)


def test_depth_limit_allows_normal_input():
    assert rhs("1" + "+1" * (MAX_DEPTH - 1)).height == MAX_DEPTH


# Doi chieu do uu tien voi Python: cung mot chuoi, ** thay cho ^.
def evaluate(e, v):
    if isinstance(e, Num):
        return Fraction(e.value.num, e.value.den)
    if isinstance(e, Var):
        return Fraction(v)
    if isinstance(e, Neg):
        return -evaluate(e.operand, v)
    x, y = evaluate(e.left, v), evaluate(e.right, v)
    return {"+": lambda: x + y, "-": lambda: x - y, "*": lambda: x * y,
            "^": lambda: x ** int(y)}[e.op]()


atoms = st.sampled_from(["0", "1", "2", "3", "n"])
signed = st.tuples(st.sampled_from(["", "-", "--"]), atoms).map("".join)
powered = st.tuples(signed, st.sampled_from(["", "^2", "^3"])).map("".join)
chains = st.lists(st.tuples(st.sampled_from("+-*"), powered), max_size=6)


@settings(max_examples=400)
@given(powered, chains, st.integers(-4, 4))
def test_precedence_vs_python(first, rest, v):
    s = first + "".join(op + t for op, t in rest)
    expected = eval(s.replace("^", "**"), {"n": Fraction(v)})
    assert evaluate(rhs(s), v) == expected


@settings(max_examples=600)
@given(st.text("an(T)x0123456789.+-*/^=,; ", max_size=80))
def test_only_parse_error(s):
    try:
        parse(s)
    except ParseError as e:
        assert 0 <= e.pos <= len(s)
