"""M6 - Fast Computation Engine."""
from .fiduccia import nth_term_fiduccia, x_pow_mod
from .matrix import companion_matrix, mat_mul, mat_pow, nth_term_matrix
from .polymod import poly_mul, poly_mulmod, poly_reduce
from .sequential import first_terms, nth_term_sequential
from .validation import RecurrenceInputError, validate_input

__all__ = [
    "RecurrenceInputError",
    "companion_matrix",
    "first_terms",
    "mat_mul",
    "mat_pow",
    "nth_term_fiduccia",
    "nth_term_matrix",
    "nth_term_sequential",
    "poly_mul",
    "poly_mulmod",
    "poly_reduce",
    "validate_input",
    "x_pow_mod",
]
