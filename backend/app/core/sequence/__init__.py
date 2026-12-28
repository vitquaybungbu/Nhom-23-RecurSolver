"""M5 - Sequence Analyzer."""
from .analyzer import MAX_ORDER, SequenceAnalysis, analyze_sequence, first_mismatch
from .berlekamp_massey import berlekamp_massey
from .validation import MAX_TERMS, SequenceInputError, parse_terms

__all__ = [
    "analyze_sequence", "SequenceAnalysis", "first_mismatch", "berlekamp_massey",
    "parse_terms", "SequenceInputError", "MAX_TERMS", "MAX_ORDER",
]
