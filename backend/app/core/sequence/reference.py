"""Independent, small-input exact linear-system oracle for M5 validation.

Not used on the production BM path. Zero final coefficients are allowed.
"""
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Fit:
    order: int
    rank: int
    coefficients: tuple[Fraction, ...]

    @property
    def unique(self) -> bool:
        return self.rank == self.order


def fit_order(terms: list[Fraction], order: int) -> Fit | None:
    if not 0 <= order <= len(terms):
        raise ValueError('Invalid order')
    rows = [[terms[n-j-1] for j in range(order)] + [terms[n]]
            for n in range(order, len(terms))]
    pivots: list[int] = []
    for col in range(order):
        rank = len(pivots)
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][col]
        rows[rank] = [x / scale for x in rows[rank]]
        for i, row in enumerate(rows):
            if i != rank and row[col]:
                factor = row[col]
                rows[i] = [x - factor*y for x, y in zip(row, rows[rank], strict=True)]
        pivots.append(col)
    if any(not any(row[:-1]) and row[-1] for row in rows):
        return None
    solution = [Fraction(0)] * order
    for i, col in enumerate(pivots):
        solution[col] = rows[i][-1]
    return Fit(order, len(pivots), tuple(solution))


def minimum_fit(terms: list[Fraction], max_order: int = 100) -> Fit | None:
    """Scan all candidate orders; free variables set to zero in witness."""
    if not terms or max_order < 0:
        raise ValueError('Invalid input')
    for order in range(min(len(terms), max_order) + 1):
        result = fit_order(terms, order)
        if result is not None:
            return result
    return None
