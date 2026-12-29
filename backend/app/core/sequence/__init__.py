"""M5 - Sequence Analyzer."""
from .analyzer import MAX_ORDER, SequenceAnalysis, analyze_sequence, first_mismatch
from .berlekamp_massey import berlekamp_massey
from .validation import MAX_TERMS, SequenceInputError, parse_terms

__all__ = [
    "MAX_ORDER",
    "MAX_TERMS",
    "SequenceAnalysis",
    "SequenceInputError",
    "analyze_sequence",
    "berlekamp_massey",
    "first_mismatch",
    "parse_terms",
]
