"""M6 - Fast Computation Engine."""
from .sequential import first_terms, nth_term_sequential
from .matrix import companion_matrix, mat_mul, mat_pow, nth_term_matrix
from .fiduccia import nth_term_fiduccia, x_pow_mod
from .polymod import poly_mul, poly_mulmod, poly_reduce
from .validation import RecurrenceInputError, validate_input

__all__ = [
    "first_terms", "nth_term_sequential",
    "companion_matrix", "mat_mul", "mat_pow", "nth_term_matrix",
    "poly_mul", "poly_reduce", "poly_mulmod",
    "x_pow_mod", "nth_term_fiduccia",
    "RecurrenceInputError", "validate_input",
]
