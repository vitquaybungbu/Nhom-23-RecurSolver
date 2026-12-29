"""Compare actual M4 explicit rational closed forms against every row of local OEIS b-files.
Input is the JSON output of benchmark_m5_oeis.py. Missing data and unsupported
forms are recorded, never counted as successful. Finite evidence only.
"""
import argparse
import hashlib
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'backend'))
from app.schemas.recurrence import RecurrenceRequest
from app.services.dispatch_solver import DispatchSolver
from app.services.request_verification import request_problem
from app.services.solver import SolverOutput


def check(case, folder):
    aid = case['id']
    if not re.fullmatch(r'A\d+', aid):
        raise ValueError('Invalid OEIS ID')
    path = folder/f'b{aid[1:]}.txt'
    row = {'id':aid,'source':f'https://oeis.org/{aid}/{path.name}','rows_checked':0}
    if not path.is_file():
        return {**row,'status':'missing_bfile'}
    raw = path.read_bytes()
    row['sha256'] = hashlib.sha256(raw).hexdigest()
    data = []
    for line in raw.decode('utf-8-sig').splitlines():
        line = line.split('#',1)[0].strip()
        if not line:
            continue
        if not re.fullmatch(r'[+-]?\d+\s+[+-]?\d+',line):
            return {**row,'status':'invalid_bfile'}
        n,v = map(int,line.split())
        data.append((n,v))
    row['rows_total'] = len(data)
    if not data or any(b[0]<=a[0] for a,b in zip(data,data[1:])):
        return {**row,'status':'invalid_bfile'}
    offset = data[0][0]
    prefix = list(map(int,case['terms']))
    if len(data)<len(prefix) or any(data[j]!=(offset+j,v) for j,v in enumerate(prefix)):
        return {**row,'status':'prefix_alignment_failed'}
    if case['status']!='holdout_pass' or not case.get('unique_on_fit'):
        return {**row,'status':'no_unique_validated_candidate'}
    coeffs = case['coefficients']
    if not coeffs:
        return {**row,'status':'unsupported_zero_order'}
    rhs = '+'.join(f'({c})*a(n-{j})' for j,c in enumerate(coeffs,1))
    req = RecurrenceRequest(recurrence='a(n)='+rhs,initial_conditions={str(j):str(v) for j,v in enumerate(prefix[:len(coeffs)])})
    out = SolverOutput.model_validate(DispatchSolver().solve(req))
    p = request_problem(req,out)
    row['offset'] = offset
    row['formula'] = [{'coefficient':str(t.coefficient),'power':t.power,'base':str(t.base)} for t in p.candidate]
    mismatch = None
    for index,value in data:
        n = index-offset
        actual = sum(t.coefficient*n**t.power*t.base**n for t in p.candidate)
        row['rows_checked'] += 1
        if actual != Fraction(value) and mismatch is None:
            mismatch = index
    return {**row,'status':'passed' if mismatch is None else 'mismatch','first_mismatch':mismatch}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('prefix_report',type=Path)
    parser.add_argument('bfiles',type=Path)
    parser.add_argument('--access-date',required=True)
    parser.add_argument('--report',type=Path,default=ROOT/'docs/validation/n3_bfiles.jsonl')
    args=parser.parse_args()
    from datetime import date
    date.fromisoformat(args.access_date)
    source=json.loads(args.prefix_report.read_text(encoding='utf-8'))
    args.report.parent.mkdir(parents=True,exist_ok=True)
    counts={}
    with args.report.open('w',encoding='utf-8') as stream:
        stream.write(json.dumps({'kind':'metadata','access_date':args.access_date,'source':'https://oeis.org/','license':'CC BY-SA 4.0','prefix_sha256':hashlib.sha256(args.prefix_report.read_bytes()).hexdigest(),'scope':'all supplied b-file rows; exact rational closed forms only'})+'\n')
        for case in source['cases']:
            try:
                row=check(case,args.bfiles)
            except Exception as exc:
                row={'id':case['id'],'status':'unsupported_or_error','error':f'{type(exc).__name__}: {exc}'}
            counts[row['status']]=counts.get(row['status'],0)+1
            stream.write(json.dumps(row)+'\n'); stream.flush()
            print(case['id'],row['status'],flush=True)
        stream.write(json.dumps({'kind':'summary','counts':counts,'count':len(source['cases'])})+'\n')
    return 0 if counts.get('passed',0)==len(source['cases']) and len(source['cases'])>=500 else 1

if __name__=='__main__':
    raise SystemExit(main())
