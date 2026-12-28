"""M4 - Recurrence Solver."""
from .akra_bazzi import AkraBazziResult, solve_akra_bazzi
from .akra_exponent import AkraBazziInputError, AkraBazziNotApplicable, find_exponent
from .master import MasterInputError, MasterNotApplicable, MasterResult, solve_master

__all__ = [
    "solve_akra_bazzi", "AkraBazziResult", "AkraBazziInputError", "AkraBazziNotApplicable",
    "find_exponent",
    "solve_master", "MasterResult", "MasterInputError", "MasterNotApplicable"]

from .dispatch import DispatchResult, dispatch
from .generating_function import GeneratingFunctionResult, solve_generating_function
from .generating_coefficients import GeneratingCoefficients, compile_generating_coefficients
from .linear_algebraic import AlgebraicLinearSolution, solve_algebraic_linear
from .nonhomogeneous import NonhomogeneousSolution, solve_nonhomogeneous

__all__ += ["DispatchResult", "dispatch", "GeneratingFunctionResult", "solve_generating_function",
            "GeneratingCoefficients", "compile_generating_coefficients", "AlgebraicLinearSolution",
            "solve_algebraic_linear", "NonhomogeneousSolution", "solve_nonhomogeneous"]
