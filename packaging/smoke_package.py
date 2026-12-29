"""Exercise the extracted Windows package through its real Vite preview proxy."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from urllib.error import URLError
from urllib.request import Request, urlopen

ROOT = Path(sys.argv[1]).resolve()
BASE = 'http://127.0.0.1:4173'


def call(path, data=None):
    req = Request(BASE + path, data=None if data is None else json.dumps(data).encode(),
                  headers={'Content-Type': 'application/json'})
    with urlopen(req, timeout=45) as res:
        assert res.status == 200
        body = res.read()
        if 'application/json' in res.headers.get('Content-Type', ''):
            return json.loads(body)
        return body


with tempfile.TemporaryFile(mode='w+b') as log:
    servers = []
    try:
        servers.append(subprocess.Popen(
            [str(ROOT / '.venv/Scripts/python.exe'), '-m', 'uvicorn', 'app.main:app',
             '--host', '127.0.0.1', '--port', '8000'], cwd=ROOT / 'backend',
            stdout=log, stderr=log))
        servers.append(subprocess.Popen(
            ['node', str(ROOT / 'frontend/node_modules/vite/bin/vite.js'), 'preview',
             '--host', '127.0.0.1', '--port', '4173', '--strictPort'],
            cwd=ROOT / 'frontend', stdout=log, stderr=log))
        for _ in range(120):
            if any(p.poll() is not None for p in servers):
                raise RuntimeError('Server stopped')
            try:
                assert call('/api/health') == {'status': 'ok'}
                break
            except (URLError, AssertionError, OSError):
                time.sleep(.5)
        else:
            raise RuntimeError('Vite proxy not ready')
        assert b'<html' in call('/').lower()
        fib = {'recurrence': 'a(n)=a(n-1)+a(n-2)', 'initial_conditions': {'0':'0','1':'1'}}
        result = call('/api/recurrence/solve', fib)
        assert result['verification']['numeric']['status'] == 'passed'
        assert call('/api/recurrence/solve', {**fib,'method':'GENERATING_FUNCTION'})['method'] == 'GENERATING_FUNCTION'
        assert call('/api/recurrence/export?format=pdf', fib).startswith(b'%PDF-')
        assert call('/api/sequence/infer', {'terms':['0','1','1','2','3','5','8','13']})['coefficients'] == ['1','1']
        assert call('/api/sequence/compute', {'coefficients':['1','1'],'initial_values':['0','1'],
                    'n':'20','modulus':'1000000007','method':'AUTO'})['value'] == '6765'
        print('Packaged application HTTP smoke: passed')
    except Exception:
        log.seek(0)
        print(log.read().decode(errors='replace'),file=sys.stderr)
        raise
    finally:
        for p in reversed(servers):
            if p.poll() is None:
                p.terminate()
                try:
                    p.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    p.kill()
                    p.wait()
