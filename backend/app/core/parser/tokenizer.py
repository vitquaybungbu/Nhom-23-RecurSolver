"""M1 - Tokenizer: tach chuoi nhap thanh day token.

Chi tach tu, KHONG kiem tra ngu phap. Viec cua Parser:
    - phep nhan an ('5a(n-1)' cho ra NUMBER, IDENT, ...)
    - dau tru mot ngoi, phan so ('1/2' cho ra NUMBER, SLASH, NUMBER)
    - phan biet a(n) voi n*(..)

Tinh dung han: moi vong lap tang i it nhat 1. Do phuc tap O(L) voi L = do dai
chuoi (L <= MAX_LENGTH), chua tinh chi phi doi chuoi chu so thanh int.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from ..algebra.rational import Rational
from .errors import ParseError

MAX_LENGTH = 2000


class TokenKind(Enum):
    NUMBER = "number"
    IDENT = "ident"
    PLUS = "+"
    MINUS = "-"
    STAR = "*"
    SLASH = "/"
    CARET = "^"
    LPAREN = "("
    RPAREN = ")"
    EQUALS = "="
    SEP = "separator"  # ',', ';' hoac xuong dong: ngan cach cac phuong trinh
    END = "end"


@dataclass(frozen=True)
class Token:
    kind: TokenKind
    text: str  # doan goc trong chuoi nhap
    pos: int
    value: Rational | None = None  # chi co voi NUMBER


_DIGITS = frozenset("0123456789")
_LETTERS = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
_IDENT_TAIL = _LETTERS | _DIGITS | {"_"}

_SINGLE = {
    "+": TokenKind.PLUS,
    "-": TokenKind.MINUS,
    "\u2212": TokenKind.MINUS,  # dau tru toan hoc (hay gap khi copy tu PDF)
    "\u2010": TokenKind.MINUS,
    "\u2011": TokenKind.MINUS,
    "\u2013": TokenKind.MINUS,
    "*": TokenKind.STAR,
    "\u00b7": TokenKind.STAR,
    "\u00d7": TokenKind.STAR,
    "/": TokenKind.SLASH,
    "^": TokenKind.CARET,
    "(": TokenKind.LPAREN,
    ")": TokenKind.RPAREN,
    "=": TokenKind.EQUALS,
}
_SEPARATORS = frozenset(",;\n")


def tokenize(source: str) -> list[Token]:
    """Luon ket thuc bang END. SEP thua (dau, cuoi, lien tiep) bi bo."""
    if not isinstance(source, str):
        raise TypeError("source phai la str")
    if len(source) > MAX_LENGTH:
        raise ParseError(f"chuoi dai qua {MAX_LENGTH} ky tu", MAX_LENGTH)

    tokens: list[Token] = []
    i, n = 0, len(source)
    while i < n:
        ch = source[i]
        start = i
        if ch in _SEPARATORS:
            if tokens and tokens[-1].kind is not TokenKind.SEP:
                tokens.append(Token(TokenKind.SEP, ch, start))
            i += 1
        elif ch.isspace():
            i += 1
        elif ch in _DIGITS:
            i = _skip(source, i, _DIGITS)
            if i < n and source[i] == ".":
                j = _skip(source, i + 1, _DIGITS)
                if j == i + 1:
                    raise ParseError("thieu chu so sau dau cham", i)
                i = j
            text = source[start:i]
            tokens.append(Token(TokenKind.NUMBER, text, start, Rational.from_str(text)))
        elif ch in _LETTERS:
            i = _skip(source, i, _IDENT_TAIL)
            tokens.append(Token(TokenKind.IDENT, source[start:i], start))
        elif source.startswith("**", i):
            tokens.append(Token(TokenKind.CARET, "**", start))
            i += 2
        elif ch in _SINGLE:
            tokens.append(Token(_SINGLE[ch], ch, start))
            i += 1
        else:
            raise ParseError(f"ky tu khong hop le {ch!r}", start)

    if tokens and tokens[-1].kind is TokenKind.SEP:
        tokens.pop()
    tokens.append(Token(TokenKind.END, "", n))
    return tokens


def _skip(source: str, i: int, allowed: frozenset[str]) -> int:
    while i < len(source) and source[i] in allowed:
        i += 1
    return i
