# RecurSolver EXP – handoff 29/12/2026

Baseline: RecurSolver_SNAPSHOT.zip (local corrections and Lake manifest retained). No release. User verified Ruff/mypy, frontend build and manual functions, and 49 passed/22 skipped. On sandbox: 52 passed/22 skipped including 3 gate tests before final small gate cleanup; no actual Lean compiler here. Prior local gate JSON: build and both examples passed, pytest timeout 1800s, zero benchmark cases attempted.

## Changes
- scripts/check_m7_lean.py: run 120 actual certificates before pytest groups; print each case, atomic JSON checkpoint, retain certificates, compiler output, test logs and JUnit; configurable case and per-group timeouts; gate stays fail-closed. Does not implement resume/reuse of old proofs; each invocation revalidates. Windows child process tree cleanup on pytest timeout. Not yet validated with real Lean on Windows. No change to theorem generation or production verifier.
- .github/workflows/ci.yml: upload evidence directory together with report.
- scripts/benchmark_n2.py: deterministic 3000 distinct rational-root recurrences (orders 1–6, repeated roots possible, homogeneous/nonhomogeneous polynomial-exponential forcing), actual DispatchSolver output checked against 100 terms from independent Fraction iteration. Seed 2311. 3000/3000 passed in sandbox; no claim of full N2 beyond this scope. Not a SymPy comparison; does not cover irrational/complex roots or arbitrary higher order. First exploratory run recorded 1368 passes before timeout (finite distinct sample pool exhausted); preserved separately, not combined. Expanded initial range and bounded generation retries, then reran full experiment. Data: docs/validation/n2_results.jsonl, log EXP/n2_run.log.
- scripts/check_n3_bfiles.py: offline extension to existing prefix benchmark, validates alignment and checks actual rational explicit formula on every supplied b-file row, reports missing/unsupported/mismatches without counting them as passes. Synthetic smoke checked 5 rows only; no real OEIS dataset, no N3 acceptance. Does not automatically download b-files; rational certificates only, other forms reported unsupported. Need compare sampling and acceptance to exact assignment wording.

Exact N2/N3 criteria could not be retrieved from source in this turn. The 3000/500 and b-file requirements follow user handoff. Preserve real source and access dates. No Git SHA available from ZIP; record actual SHA locally, with dirty status. Source archive hash and sandbox environment in EXP/environment.json. No new real Lean results or remote CI. Prior Ruff/mypy results are local historical evidence; backend source unchanged by this overlay.

## Local commands (CMD from root)

```
python -u scripts/check_m7_lean.py --test-timeout 3600 --case-timeout 120 --report docs/validation/m7_gate_retry.json --evidence docs/validation/m7_evidence_retry
```

Keep old report. New JSON updates after each certificate. Do not count the final gate as passed unless exit 0. If cases timeout/fail, send report and certificates/logs. Do not run parallel Lean gates.

```
python scripts/benchmark_n2.py --report docs/validation/n2_local.jsonl
python scripts/benchmark_m5_oeis.py datasets/stripped.gz --access-date 2026-12-29 --output docs/validation/m5_oeis.json
python scripts/check_n3_bfiles.py docs/validation/m5_oeis.json datasets/bfiles --access-date 2026-12-29
```

Use actual download date instead if different. Download corresponding b-files from https://oeis.org/Axxxxxx/bxxxxxx.txt, preserve them under datasets/bfiles. No substitute synthetic data for N3. N3 may report unsupported; do not filter failures out of denominator.

Next: full pytest/coverage, E2E, OEIS acquisition and coverage of nonrational formulas, verify exact N2/N3 requirements, real Lean, M6 benchmark on idle local machine, Git SHA and CI. Send N2 data and report to report writer now, marked finite scoped evidence; do not claim entire criterion satisfied.
