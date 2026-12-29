# FIX-07 integration resolution

Parents: integration `d479d87e5b2920fe3bdf27a3c4c2a59141019e62` and main `48ffab5fcbe3d69dbb6b35021be44e647dcac44a`.
The integrated `backend/app` raw-step contract remains authoritative. This merge resolves
the diverged histories, not final acceptance. Run all CI jobs on the resulting commit.

## Remaining main-only paths and disposition

| Path on main | Resolution |
| --- | --- |
| .github/workflows/m7-lean.yml | Superseded by CI lean4 job and expanded check_m7_lean gate (120 generated benchmark cases and mandatory real-Lean pytest groups). Do not restore the incompatible duplicate workflow. |
| backend/app/core/solvers/dispatch.py | Superseded by services/dispatch_solver.py and asymptotic_solver.py; root-sum and generating evaluator restored in FIX-04/06. |
| backend/app/core/solvers/linear_symbolic.py | Superseded in the application by exact rational/quadratic arithmetic and the bounded exact root-sum fallback; the old standalone SymPy interface is not maintained. Original remains in the main parent. |
| backend/app/services/linear_solver.py | Superseded by DispatchSolver, which returns current raw solver steps. |
| backend/app/services/linear_steps.py | Step construction now lives in DispatchSolver and algebraic_report. |
| backend/tests/test_linear_extended (1).py | Restored under test_linear_extended.py. |
| backend/tests/test_linear_solver_api.py | Ported to DispatchSolver and current parser/error/formula contracts, including 300 randomized exact recurrence checks. |
| backend/tests/test_linear_symbolic.py | Ported to exact structured quadratic data and current parser contract. |
| backend/tests/test_m4_dispatch.py | Ported to current HTTP contract; old core dispatch and symbolic entry points are retired. Existing test_int06_07 covers offset support and Master/Akra-Bazzi routing. |
| backend/tests/test_m7_uniqueness.py | Ported generation and adapter selection tests; existing test_m7_request_bound retains real shared and standalone compilation including rejection of invalid candidates. |
| backend/tests/test_request_proof.py | Superseded by test_m7_request_bound.py (16 mandatory real-Lean cases). |
| frontend/src/lib/api.ts | Stale frontend adapter removed in prior CI fix; frontend/src/services/api.ts is authoritative. |

## Shared paths

Keep the integrated parser, classifier, algebra, M4 exact solver and explanation contracts,
M5 holdout logic, M6 optimized fast computation, M7 request-bound verification, M8/M9/M10 API
and frontend. Main-only algebraic solver/particular solver, rational generating construction,
Fiduccia coefficient evaluator, proof validation, static Lean examples and associated
regressions have been selectively restored or adapted in preceding FIX commits.
No changes to coverage thresholds, toolchain pins or existing test requirements are made here.
This is an explicit integration resolution, not a blanket restoration of old interfaces.

Local regression checks: 42 adapted linear/API/dispatch tests, 16 uniqueness tests and
3 benchmark tests passed against the earlier integration snapshot. New test blobs were
checked against the local Git blob hashes before publishing. Full merged-tree CI, real Lean
compilation and remaining acceptance evidence are required separately.
