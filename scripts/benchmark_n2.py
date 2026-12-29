"""Exact finite differential experiment, stratified rational-root recurrences."""
import argparse
import json
import platform
import random
import sys
import time
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'backend'))
from app.schemas.recurrence import RecurrenceRequest
from app.services.dispatch_solver import DispatchSolver
from app.services.request_verification import request_problem
from app.services.solver import SolverOutput
from benchmarks.gen_lean_cases import coeffs_from_roots


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count', type=int, default=3000)
    parser.add_argument('--seed', type=int, default=2311)
    parser.add_argument('--terms', type=int, default=100)
    parser.add_argument('--report', type=Path, default=ROOT/'docs/validation/n2_results.jsonl')
    a = parser.parse_args()
    if a.count < 1 or a.terms < 6:
        parser.error('Invalid count or terms')
    rng = random.Random(a.seed)
    a.report.parent.mkdir(parents=True, exist_ok=True)
    passed = 0
    seen = set()
    with a.report.open('w', encoding='utf-8') as stream:
        stream.write(json.dumps({'kind':'metadata','seed':a.seed,'count':a.count,'terms':a.terms,'python':sys.version,'platform':platform.platform(),'scope':'rational integer characteristic roots; homogeneous and polynomial-exponential forcing; finite independent Fraction iteration'})+'\n')
        for i in range(a.count):
            k = i % 6 + 1
            for attempt in range(10000):
                roots = [rng.choice([-3,-2,-1,1,2,3]) for _ in range(k)]
                c = coeffs_from_roots(roots)
                init = [rng.randint(-1000,1000) for _ in range(k)]
                base = rng.choice([-2,-1,1,2])
                u,v = (0,0) if (i//6)%2 == 0 else (rng.randint(-2,2),rng.choice([-3,-1,1,3]))
                key = (tuple(c),tuple(init),base if u or v else 0,u,v)
                if key not in seen:
                    seen.add(key)
                    break
            else:
                raise RuntimeError('Distinct case generation exhausted')
            rhs = '+'.join(f'({x})*a(n-{j})' for j,x in enumerate(c,1))
            if u or v:
                rhs += f'+(({u})*n+({v}))*({base})^n'
            req = RecurrenceRequest(recurrence='a(n)='+rhs,initial_conditions={str(j):str(x) for j,x in enumerate(init)})
            row = {'id':i+1,'coefficients':c,'initial':init,'forcing':[u,v,base],'request':req.model_dump(mode='json')}
            start = time.perf_counter()
            try:
                out = SolverOutput.model_validate(DispatchSolver().solve(req))
                p = request_problem(req,out)
                expected = list(map(Fraction,init))
                for n in range(k,a.terms):
                    expected.append(sum(Fraction(x)*expected[-j] for j,x in enumerate(c,1)) + Fraction(u*n+v)*base**n)
                mismatch = next((n for n,x in enumerate(expected) if sum(t.coefficient*n**t.power*t.base**n for t in p.candidate)!=x),None)
                row.update(status='passed' if mismatch is None else 'mismatch',first_mismatch=mismatch)
            except Exception as exc:
                row.update(status='error',error=f'{type(exc).__name__}: {exc}')
            row['seconds']=time.perf_counter()-start
            passed += row['status']=='passed'
            stream.write(json.dumps(row)+'\n'); stream.flush()
            if (i+1)%100==0:
                print(f'{i+1}/{a.count}: {passed} passed',flush=True)
        stream.write(json.dumps({'kind':'summary','passed':passed,'count':a.count})+'\n')
    return 0 if passed==a.count else 1

if __name__=='__main__':
    raise SystemExit(main())
