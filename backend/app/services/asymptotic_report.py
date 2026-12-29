"""Validate the M4 theorem result and adapt its already-rendered steps to M8/M9."""
from pydantic import ConfigDict, ValidationError

from app.core.explanation import (
    Condition,
    ExplanationError,
    Method,
    Report,
    StepKind,
    present_verification,
)
from app.core.explanation.explain import ExplainedStep
from app.schemas import RecurrenceType, SolutionResult, SolveMethod
from app.schemas import StepKind as ResultKind

from .solver import SolverOutput

METHODS = {'MASTER_THEOREM', 'AKRA_BAZZI'}
KINDS = {ResultKind.SETUP: StepKind.ASYMPTOTIC_SETUP, ResultKind.TRANSFORM: StepKind.ASYMPTOTIC_TRANSFORM,
         ResultKind.ROOTS: StepKind.ASYMPTOTIC_ROOTS, ResultKind.CHECK: StepKind.ASYMPTOTIC_CHECK,
         ResultKind.RESULT: StepKind.ASYMPTOTIC_RESULT}


class _TheoremResult(SolutionResult):
    model_config = ConfigDict(extra='forbid')


def unpack(output: SolverOutput) -> SolutionResult:
    try:
        if len(output.steps) != 1 or set(output.steps[0]) != {'kind','data'} or output.steps[0]['kind'] != 'asymptotic_result':
            raise ValueError('missing asymptotic result')
        data = output.steps[0]['data']
        if 'verification' in data or output.verification:
            raise ValueError('asymptotic result cannot claim numeric or Lean verification')
        result = _TheoremResult.model_validate(data)
        steps = result.steps
        if (result.method.value != output.method or result.method not in (SolveMethod.MASTER_THEOREM, SolveMethod.AKRA_BAZZI)
            or result.recurrence_type not in (RecurrenceType.DIVIDE_AND_CONQUER, RecurrenceType.AKRA_BAZZI)
            or result.status != 'success' or len(steps) < 3 or steps[0].kind != ResultKind.SETUP
            or steps[-1].kind != ResultKind.RESULT or result.formula_latex != steps[-1].latex
            or not result.formula or not steps[0].meta.get('conditions')
            or any(s.index != i or s.kind not in KINDS or not s.title or not s.latex for i,s in enumerate(steps,1))):
            raise ValueError('invalid theorem steps')
        return result
    except (ValidationError, ValueError, TypeError, KeyError) as error:
        raise ExplanationError('INVALID_SOLVER_OUTPUT', str(error)) from error


def report(output: SolverOutput) -> Report:
    result = unpack(output)
    return Report(method=Method(result.method.value),
                  steps=tuple(ExplainedStep(number=s.index, kind=KINDS[s.kind], title=s.title,
                                            explanation=s.explanation, latex=(s.latex,)) for s in result.steps),
                  conditions=(Condition(text=result.steps[0].meta['conditions'], checked=False),),
                  verification=present_verification())
