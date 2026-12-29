"""Start the real Uvicorn backend, exercise public routes via HTTP, then stop.
Run from the repository root: python scripts/smoke_http.py
Requires installed backend dependencies and an installed Unicode TTF font.
"""
import json
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]


def main():
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    base = f'http://127.0.0.1:{port}'

    def call(path, data=None, status=200):
        req = Request(base+path, data=None if data is None else json.dumps(data).encode(),
                      headers={'Content-Type':'application/json'})
        try:
            response = urlopen(req, timeout=20)
        except HTTPError as error:
            response = error
        with response:
            assert response.status == status, (path,response.status,response.read())
            result = response.read()
            print(f'{response.status} {path}')
            if response.headers.get_content_type() == 'application/json':
                return json.loads(result)
            return result

    with tempfile.TemporaryFile(mode='w+b') as log:
        server = subprocess.Popen([sys.executable,'-m','uvicorn','app.main:app','--host','127.0.0.1',
                                   '--port',str(port)],cwd=ROOT/'backend',stdout=log,stderr=log)
        try:
            for _ in range(80):
                if server.poll() is not None:
                    raise RuntimeError('Uvicorn stopped')
                try:
                    assert call('/api/health') == {'status':'ok'}
                    break
                except (URLError, TimeoutError, ConnectionError):
                    time.sleep(.25)
            else:
                raise RuntimeError('Uvicorn did not start')
            fib = {'recurrence':'a(n)=a(n-1)+a(n-2)','initial_conditions':{'0':'0','1':'1'}}
            result=call('/api/recurrence/solve',fib)
            assert result['verification']['numeric']['status']=='passed' and 'sqrt(5)' in result['formula']
            for fmt in ('markdown','json','pdf'):
                exported=call('/api/recurrence/export?format='+fmt,fib)
                if fmt=='pdf': assert exported.startswith(b'%PDF-')
                if fmt=='json': assert exported['request']['recurrence']==fib['recurrence']
            result=call('/api/recurrence/solve', {**fib,'method':'GENERATING_FUNCTION'})
            assert result['method']=='GENERATING_FUNCTION'
            result=call('/api/recurrence/solve',{'recurrence':'T(n)=2*T(n/2)+n/log(n)'})
            assert result['method']=='AKRA_BAZZI'
            inference=call('/api/sequence/infer',{'terms':['0','1','1','2','3','5','8','13']})
            assert inference['coefficients']==['1','1']
            result=call('/api/sequence/compute',{'coefficients':['1','1'],'initial_values':['0','1'],
                                                 'n':'20','modulus':'1000000007','method':'AUTO'})
            assert result['value']=='6765'
            result=call('/api/verification/lean',fib)
            assert result['lean']['status'] in ('unavailable', 'passed'), result
            if result['lean']['status'] == 'passed':
                assert result['lean']['has_sorry'] is False, result
            result=call('/api/recurrence/solve',{'recurrence':'a(n)=2*a(n-1)'},422)
            assert result['code']=='MISSING_INITIAL_CONDITIONS'
            print('HTTP smoke test passed (not a browser or Lean acceptance test).')
        except Exception:
            log.seek(0)
            print(log.read().decode(errors='replace'),file=sys.stderr)
            raise
        finally:
            server.terminate()
            try: server.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait()


if __name__=='__main__':
    main()
