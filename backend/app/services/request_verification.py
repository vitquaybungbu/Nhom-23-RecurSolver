"""M7 CP01-04: bind certificates to the normalized request, not explanation steps."""
from __future__ import annotations

import os
import shutil
from collections.abc import Sequence
from pathlib import Path
from typing import Any, cast

from app.core.classifier.classifier import Classification, classify
from app.core.parser.conditions import split_equations
from app.core.parser.parser import parse
from app.core.parser.validator import process
from app.core.verification import LeanNotSupported, find_lean, run_lean
from app.core.verification.algebraic_proof import (
    algebraic_expression,
    algebraic_problem,
    generate_algebraic_lean,
)
from app.core.verification.generating_proof import generate_generating_lean, generating_problem
from app.core.verification.request_proof import (
    ProofProblem,
    generate_core_lean,
    generate_request_lean,
    proof_problem,
)
from app.schemas.recurrence import RecurrenceRequest
from app.services.solver import SolverOutput


def _classification(request: RecurrenceRequest) -> Classification:
    """Normalize independently of the solver's reported recurrence and constants."""
    head = split_equations(parse(request.recurrence, request.variable))
    source = request.recurrence + ''.join(
        f'; {head.sequence}({i})={v}' for i, v in request.initial_conditions.items()
    )
    return classify(process(source, request.variable))


def request_problem(request: RecurrenceRequest, output: SolverOutput) -> ProofProblem:
    return proof_problem(_classification(request), output.method, output.steps)


def _one_step(output: SolverOutput, kind: str) -> dict[str, Any]:
    steps = [step["data"] for step in output.steps if step["kind"] == kind]
    if len(steps) != 1 or not isinstance(steps[0], dict):
        raise ValueError("Expected exactly one " + kind)
    return cast(dict[str, Any], steps[0])


def _candidate_source(c: Classification, final: dict[str, Any], shared: bool) -> str:
    synthetic = {"kind": "final_formula", "data": final}
    expression = final["expression"]
    if any(isinstance(t[key], dict) for t in expression for key in ("base", "coefficient")):
        empty = {**final, "expression": []}
        problem = proof_problem(c, c.kind.value, [{"kind": "final_formula", "data": empty}])
        return generate_algebraic_lean(algebraic_expression(problem, expression), use_shared_library=shared)
    return generate_request_lean(proof_problem(c, c.kind.value, [synthetic]), use_shared_library=shared)


def extended_sources(request: RecurrenceRequest, output: SolverOutput, shared: bool) -> list[str]:
    c = _classification(request)
    if output.method == "ALGEBRAIC_ROOT_SUM":
        data = _one_step(output, "algebraic_result")
        cert = algebraic_problem(c, data)
        return [generate_algebraic_lean(cert, use_shared_library=shared)]
    if output.method == "GENERATING_FUNCTION":
        final = _one_step(output, "generating_result")
        fraction = _one_step(output, "generating_fraction")
        if any(final[key] != fraction[key] for key in ("numerator", "denominator")):
            raise ValueError("Inconsistent generating fraction")
        if not shared:
            raise ValueError("Generating certificates require built uniqueness library")
        problem = proof_problem(c, c.kind.value, [{"kind": "final_formula", "data": {"start": final["start"], "exceptions": final.get("exceptions", {}), "expression": []}}])
        sources = [generate_generating_lean(generating_problem(problem, final))]
        if final["closed_form"] is True:
            sources.append(_candidate_source(c, final, shared))
        elif final["closed_form"] is not False or final["expression"]:
            raise ValueError("Invalid generating result")
        return sources
    if output.method != c.kind.value:
        raise ValueError("Mismatched method")
    return [_candidate_source(c, _one_step(output, "final_formula"), shared)]


def mathlib_project() -> tuple[Path | None, list[str] | None]:
    project = Path(os.environ.get('RECURSOLVER_LEAN_PROJECT') or
                   Path(__file__).resolve().parents[3] / 'lean4').resolve()
    lake = shutil.which('lake')
    built = project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean'
    if lake and built.is_file():
        return project, [lake, 'env', 'lean']
    return None, None


def shared_library_built(project: Path | None) -> bool:
    return project is not None and (
        project / '.lake/build/lib/lean/Recursolver/LinearUniqueness.olean'
    ).is_file()


class RequestLeanVerifier:
    """Request-bound verifier; preserves the current M9 result protocol."""

    def __init__(self, command: Sequence[str] | None = None, timeout: float = 60) -> None:
        self.command = command
        self.timeout = timeout

    def bind(self, request: RecurrenceRequest) -> BoundRequestVerifier:
        return BoundRequestVerifier(self, request)

    def verify(self, output: SolverOutput) -> dict[str, bool] | None:
        # Fail closed if invoked without the originating request.
        return None

    def verify_request(self, request: RecurrenceRequest,
                       output: SolverOutput) -> dict[str, bool] | None:
        try:
            project, lake_command = mathlib_project()
            if self.command is None and os.environ.get('RECURSOLVER_LEAN'):
                # An explicit Lean executable takes precedence over automatic Lake discovery.
                executable = find_lean()
                if executable is None:
                    return None
                return run_lean(generate_core_lean(request_problem(request, output)), [executable], self.timeout)
            command: Sequence[str] | None = self.command or lake_command
            if command is not None:
                sources = extended_sources(request, output, shared_library_built(project))
                for source in sources:
                    result = run_lean(source, command, self.timeout, cwd=project)
                    if result is None or not result["compiled"] or result["has_sorry"]:
                        return result
                return {"compiled": True, "has_sorry": False}
            else:
                if find_lean() is None:
                    return None
                source = generate_core_lean(request_problem(request, output))
            return run_lean(source, command, self.timeout, cwd=project)
        except (LeanNotSupported, ValueError, TypeError, KeyError, AttributeError,
                ArithmeticError):
            return None


class BoundRequestVerifier:
    def __init__(self, verifier: RequestLeanVerifier, request: RecurrenceRequest) -> None:
        self.verifier = verifier
        self.request = request

    def verify(self, output: SolverOutput) -> dict[str, bool] | None:
        return self.verifier.verify_request(self.request, output)
