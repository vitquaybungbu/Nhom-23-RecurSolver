"""Check branch-only coverage of algorithm modules M1-M7 in a coverage.py JSON report."""
import argparse
import json
from pathlib import Path, PurePosixPath

MODULES = ('parser', 'classifier', 'algebra', 'solvers', 'sequence', 'fast_compute', 'verification')


def summarize(path: Path) -> tuple[int, int, list[str]]:
    data = json.loads(path.read_text(encoding='utf-8'))
    if data.get('meta', {}).get('branch_coverage') is not True:
        raise ValueError('Report must be produced with branch coverage enabled')
    seen = set()
    covered = total = 0
    for name, report in data['files'].items():
        parts = PurePosixPath(name.replace('\\', '/')).parts
        for mod in MODULES:
            if any(parts[i:i+3] == ('app', 'core', mod) for i in range(len(parts)-2)):
                seen.add(mod)
                summary = report['summary']
                covered += summary['covered_branches']
                total += summary['num_branches']
                break
    return covered, total, sorted(set(MODULES) - seen)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('report', type=Path)
    args = parser.parse_args()
    try:
        covered, total, missing = summarize(args.report)
        if missing or not total or not 0 <= covered <= total:
            raise ValueError(f'Incomplete or invalid report; missing modules: {missing}')
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'UNAVAILABLE: {exc}')
        return 2
    print(f'M1-M7 branch coverage: {covered}/{total} = {covered/total:.2%}; target >= 85%')
    return 0 if 100 * covered >= 85 * total else 1


if __name__ == '__main__':
    raise SystemExit(main())
