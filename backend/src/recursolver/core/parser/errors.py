"""Loi dau vao dung chung cho M1 (Tokenizer, Parser, Validator)."""
from __future__ import annotations


class ParseError(ValueError):
    """pos la vi tri ky tu (tinh tu 0) trong chuoi nguoi dung nhap."""

    def __init__(self, message: str, pos: int) -> None:
        super().__init__(f"{message} (vi tri {pos})")
        self.message = message
        self.pos = pos
