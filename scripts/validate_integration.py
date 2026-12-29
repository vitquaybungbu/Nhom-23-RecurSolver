"""Run INT-10 integration gates on the current checkout; preserve all source files."""
import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--install-frontend', action='store_true', help='Run npm ci or npm install first')
    args = parser.parse_args()
    output = ROOT / '.int10_validation' / datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    output.mkdir(parents=True)
    results = {}
    backend, frontend = ROOT / 'backend', ROOT / 'frontend'
    py = [sys.executable, '-m']

    def run(name, command, cwd):
        logfile = output / f'{name}.log'
        print(f'[{name}] {" ".join(map(str, command))}', flush=True)
        try:
            with logfile.open('wb') as log:
                code = subprocess.run(command, cwd=cwd, stdout=log, stderr=subprocess.STDOUT, check=False).returncode
        except OSError as exc:
            logfile.write_text(str(exc), encoding='utf-8')
            code = None
        results[name] = {'status': 'passed' if code == 0 else 'unavailable' if code is None else 'failed', 'exit_code': code, 'log': logfile.name}
        print(f'  {results[name]["status"]} ({code}) - {logfile}', flush=True)
        return code

    def pending(name, reason):
        results[name] = {'status': 'pending', 'reason': reason}
        print(f'[{name}] pending: {reason}', flush=True)

    report = output / 'coverage.json'
    test_code = run('pytest_coverage', [*py, 'pytest', '-q', '--cov=app', '--cov-branch', f'--cov-report=json:{report}', '--cov-report=term-missing'], backend)
    if test_code == 0 and report.is_file():
        run('core_branch_coverage', [sys.executable, str(ROOT / 'scripts/check_core_coverage.py'), str(report)], ROOT)
    else:
        pending('core_branch_coverage', 'Full pytest and coverage report required')
    run('ruff', [*py, 'ruff', 'check', 'app', 'tests'], backend)
    run('mypy', [*py, 'mypy', 'app'], backend)
    run('http_smoke', [sys.executable, str(ROOT / 'scripts/smoke_http.py')], ROOT)
    npm = shutil.which('npm.cmd' if os.name == 'nt' else 'npm')
    if npm:
        npm_cmd = ['cmd.exe', '/d', '/c', npm] if os.name == 'nt' else [npm]
        if args.install_frontend:
            run('npm_install', [*npm_cmd, 'ci' if (frontend/'package-lock.json').is_file() else 'install'], frontend)
        run('frontend_tests', [*npm_cmd, 'test'], frontend)
        run('frontend_build', [*npm_cmd, 'run', 'build'], frontend)
    else:
        pending('frontend_tests', 'npm not found')
        pending('frontend_build', 'npm not found')
    if not (frontend / 'package-lock.json').is_file():
        pending('frontend_lockfile', 'Generate and commit package-lock.json with npm install')
    else:
        results['frontend_lockfile'] = {'status': 'passed', 'note': 'File exists; reproducibility requires npm ci'}
    summary = {'python': sys.version, 'checks': results, 'not_covered': ['browser E2E', 'GitHub Actions remote run', 'mutation testing', 'Lean/N4', 'M5 completion']}
    (output/'summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    print(f'\nResults: {output / "summary.json"}')
    passed = all(item['status'] == 'passed' for item in results.values())
    print('Local integration gates passed; not full project acceptance.' if passed else 'Local integration gates incomplete; inspect logs.')
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
