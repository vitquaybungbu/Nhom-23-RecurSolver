"""Request-bound verification adapter for the real M4 solver."""
from dataclasses import replace
import os
from pathlib import Path
import shutil

from app.core.algebra.rational import Rational
from app.core.classifier.classifier import classify
from app.core.parser.validator import process
from app.core.verification import LeanVerifier, LeanNotSupported, run_lean, find_lean
from app.core.verification.request_proof import proof_problem, generate_request_lean, generate_core_lean
from app.schemas import LeanCheck, VerificationStatus
from .solver import SolverOutput


def _mathlib_project():
    project = Path(os.environ.get('RECURSOLVER_LEAN_PROJECT') or Path(__file__).resolve().parents[3] / 'lean4').resolve()
    lake = shutil.which('lake')
    # Do not fetch or compile Mathlib implicitly during an HTTP request.
    built = project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean'
    return (project, [lake, 'env', 'lean']) if lake and built.is_file() else (None, None)


def _shared_library_built(project: Path | None) -> bool:
    return project is not None and (project / '.lake/build/lib/lean/Recursolver/LinearUniqueness.olean').is_file()


class RequestLeanVerifier(LeanVerifier):
    """Keep the legacy protocol for callers, but bind API proofs to the request."""
    def verify_request(self, request, output: SolverOutput) -> LeanCheck:
        try:
            given = {int(i): Rational.from_str(v) for i,v in request.initial_conditions.items()}
            c = classify(replace(process(request.recurrence, request.variable), initial_conditions=given))
            p = proof_problem(c, output.method, output.steps)
        except (ValueError, TypeError, KeyError, AttributeError, ArithmeticError):
            return LeanCheck(status=VerificationStatus.UNAVAILABLE, log='Unsupported or inconsistent proof input.')
        project, command = _mathlib_project()
        if self.command is not None:
            # Explicit test/custom command uses the Mathlib certificate.
            command = self.command
        if command is not None:
            source = generate_request_lean(p, use_shared_library=_shared_library_built(project))
        else:
            if find_lean() is None:
                return LeanCheck(status=VerificationStatus.UNAVAILABLE, log='Lean 4 is not installed or not in PATH.')
            try:
                source = generate_core_lean(p)
            except (LeanNotSupported, ValueError, TypeError, ArithmeticError):
                return LeanCheck(status=VerificationStatus.UNAVAILABLE, log='Build the Mathlib project to verify this recurrence.')
        result = run_lean(source, command, self.timeout, cwd=project)
        if result is None:
            return LeanCheck(status=VerificationStatus.NOT_VERIFIED, log='Lean could not run or exhausted its resource limit.')
        if not result['compiled']:
            return LeanCheck(status=VerificationStatus.FAILED, has_sorry=result['has_sorry'], log='Lean rejected the certificate; this alone does not establish that the formula is false.')
        if result['has_sorry']:
            return LeanCheck(status=VerificationStatus.NOT_VERIFIED, has_sorry=True)
        return LeanCheck(status=VerificationStatus.PASSED, has_sorry=False)
