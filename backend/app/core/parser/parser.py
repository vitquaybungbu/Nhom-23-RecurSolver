"""M1.3 - Parser de quy xuong (recursive descent).

    program  := equation (SEP equation)* END
    equation := expr '=' expr
    expr     := term (('+' | '-') term)*            ket hop trai
    term     := unary (('*' | '/') unary | power)*  ket hop trai; 'power' = nhan an
    unary    := ('+' | '-') unary | power
    power    := atom ('^' unary)?                   ket hop phai
    atom     := NUMBER | IDENT | IDENT '(' expr ')' | '(' expr ')'

=> -2^n = -(2^n);  2^3^2 = 2^(3^2);  2^-n hop le.

Nhan an: thua so sau phai bat dau bang ten hoac '(' (nen '2 3', 'n 2' la loi).
Nhan an ngay sau phep chia ('1/2n') bi tu choi vi nhap nhang.
Bien chi so (mac dinh 'n') khong bao gio la ten ham: 'n(n+1)' = n*(n+1).

Tinh dung han: moi vong lap an it nhat 1 token; de quy bi chan boi MAX_DEPTH.
Do phuc tap O(so token).
"""
from __future__ import annotations

from .ast import BinOp, Call, Equation, Expr, Neg, Num, Var
from .errors import ParseError
from .tokenizer import Token, tokenize
from .tokenizer import TokenKind as K

MAX_DEPTH = 100


def parse(source: str, variable: str = "n") -> list[Equation]:
    """Tra ve danh sach phuong trinh theo thu tu nhap (it nhat 1)."""
    return _Parser(tokenize(source), variable).program()


class _Parser:
    def __init__(self, tokens: list[Token], variable: str) -> None:
        self.tokens = tokens
        self.variable = variable
        self.i = 0
        self.nesting = 0

    @property
    def cur(self) -> Token:
        return self.tokens[self.i]

    def take(self) -> Token:
        t = self.cur
        if t.kind is not K.END:
            self.i += 1
        return t

    def expect(self, kind: K, message: str) -> Token:
        if self.cur.kind is not kind:
            raise ParseError(message, self.cur.pos)
        return self.take()

    def checked(self, node: Expr) -> Expr:
        if node.height > MAX_DEPTH:
            raise ParseError("bieu thuc qua phuc tap", node.pos)
        return node

    def program(self) -> list[Equation]:
        first_kind = self.cur.kind
        if first_kind is K.END:
            raise ParseError("chua nhap gi", 0)
        equations = [self.equation()]
        while self.cur.kind is K.SEP:
            self.take()
            equations.append(self.equation())
        if self.cur.kind is not K.END:
            raise ParseError(f"khong hieu {self.cur.text!r} o day", self.cur.pos)
        return equations

    def equation(self) -> Equation:
        lhs = self.expr()
        eq = self.expect(K.EQUALS, "thieu dau '='")
        return Equation(lhs, self.expr(), eq.pos)

    def expr(self) -> Expr:
        node = self.term()
        while self.cur.kind in (K.PLUS, K.MINUS):
            op = self.take()
            node = self.checked(BinOp(op.kind.value, node, self.term(), op.pos))
        return node

    def term(self) -> Expr:
        node = self.unary()
        divided = False
        while True:
            t = self.cur
            if t.kind in (K.STAR, K.SLASH):
                self.take()
                node = self.checked(BinOp(t.kind.value, node, self.unary(), t.pos))
                divided = divided or t.kind is K.SLASH
            elif t.kind in (K.IDENT, K.LPAREN):
                if divided:
                    raise ParseError("nhap nhang sau phep chia, hay them '*' hoac ngoac", t.pos)
                node = self.checked(BinOp("*", node, self.power(), t.pos))
            elif t.kind is K.NUMBER:
                raise ParseError("thieu toan tu truoc so", t.pos)
            else:
                return node

    def unary(self) -> Expr:
        # Moi duong de quy (ngoac, so mu, dau mot ngoi) deu di qua day.
        self.nesting += 1
        if self.nesting > MAX_DEPTH:
            raise ParseError("bieu thuc long nhau qua sau", self.cur.pos)
        node: Expr
        if self.cur.kind is K.MINUS:
            t = self.take()
            node = self.checked(Neg(self.unary(), t.pos))
        elif self.cur.kind is K.PLUS:
            self.take()
            node = self.unary()
        else:
            node = self.power()
        self.nesting -= 1
        return node

    def power(self) -> Expr:
        base = self.atom()
        if self.cur.kind is K.CARET:
            t = self.take()
            return self.checked(BinOp("^", base, self.unary(), t.pos))
        return base

    def atom(self) -> Expr:
        t = self.cur
        if t.kind is K.NUMBER:
            self.take()
            assert t.value is not None
            return Num(t.value, t.pos)
        if t.kind is K.IDENT:
            self.take()
            if t.text != self.variable and self.cur.kind is K.LPAREN:
                return self.checked(Call(t.text, self.group(), t.pos))
            return Var(t.text, t.pos)
        if t.kind is K.LPAREN:
            return self.group()
        found = "het chuoi" if t.kind is K.END else repr(t.text)
        raise ParseError(f"can mot so, ten hoac '(' nhung gap {found}", t.pos)

    def group(self) -> Expr:
        self.take()
        node = self.expr()
        self.expect(K.RPAREN, "thieu dau ')'")
        return node
