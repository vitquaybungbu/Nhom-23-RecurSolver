"""Request-bound export tests, including tampered raw results and PDF text."""
import json
from io import BytesIO

import pytest
from fastapi.testclient import TestClient
from pypdf import PdfReader

from app.main import app
from app.services import pdf_export
from check_solver import check

client = TestClient(app)

CASES = [
    ('a(n)=5*a(n-1)-6*a(n-2)', ['1','4'], 0, 'AUTO', 0),
    ('a(n)=2*a(n-1)+1', ['0'], 0, 'AUTO', 0),
    ('a(n)=2*a(n-1)+2^n', ['1/2'], 3, 'AUTO', 0),
    ('a(n)=a(n-1)+a(n-2)', ['0','1'], 0, 'AUTO', 0),
    ('a(n)=-a(n-2)', ['1','2'], 0, 'AUTO', 0),
    ('a(n)=4*a(n-2)-4*a(n-4)', ['1','2','3','4'], 0, 'AUTO', 0),
    ('a(n)=2*a(n-1)+0*a(n-2)', ['99','1'], 0, 'AUTO', 0),
    ('a(n)=2*a(n-1)+0*a(n-2)', ['99','1'], 3, 'GENERATING_FUNCTION', 0),
    ('a(n)=a(n-1)+a(n-3)', ['1','2','3'], 3, 'GENERATING_FUNCTION', 0),
    ('a(n)=a(n-1)+a(n-2)+1', ['1','2'], 0, 'GENERATING_FUNCTION', 0),
    ('a(n)=a(n-1)+a(n-2)', ['0','1'], 0, 'GENERATING_FUNCTION', 0),
    ('T(n)=2*T(n/2)+n', [], 0, 'AUTO', 2),
    ('T(n)=2*T(n/2)+n/log(n)', [], 0, 'AUTO', 2),
]


def payload(source, initial, start=0, method='AUTO'):
    return {'recurrence':source, 'initial_conditions':{str(start+i):v for i,v in enumerate(initial)},
            'index_start':start,'method':method}


def exported(request):
    response = client.post('/api/recurrence/export?format=json',json=request)
    assert response.status_code == 200,response.text
    return response.json()


def checked(tmp_path, data):
    p = tmp_path/'output.json'
    p.write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
    return check(str(p))


@pytest.mark.parametrize('source,initial,start,method,status', CASES)
def test_check_exported_json(source,initial,start,method,status,tmp_path):
    req = payload(source,initial,start,method)
    result = exported(req)
    assert result['mock'] is False
    assert result['request']['recurrence'] == source
    assert checked(tmp_path,result)==status


@pytest.mark.parametrize('index',[0,1,2,3,4,6,8,11,12])
def test_pdf_export(index):
    source,initial,start,method,_=CASES[index]
    response=client.post('/api/recurrence/export?format=pdf',json=payload(source,initial,start,method))
    assert response.status_code==200,response.text
    assert response.headers['content-type']=='application/pdf'
    assert response.headers['content-disposition']=='attachment; filename="loi_giai.pdf"'
    assert response.content.startswith(b'%PDF-')
    pdf=PdfReader(BytesIO(response.content))
    text='\n'.join(page.extract_text() for page in pdf.pages)
    assert 'RecurSolver' in text and 'Điều kiện áp dụng' in text and 'Kiểm chứng' in text
    assert 'Chưa chạy Lean 4' in text
    assert len(pdf.pages)>=1


def test_pdf_missing_font(monkeypatch):
    def fail():
        raise pdf_export.ExportUnavailable('Missing test font')
    monkeypatch.setattr(pdf_export,'_font',fail)
    response=client.post('/api/recurrence/export?format=pdf',json=payload(*CASES[0][:4]))
    assert response.status_code==503
    assert response.json()['details']['reason']=='PDF_FONT_UNAVAILABLE'


@pytest.mark.parametrize('mode',['request','expression','scope','exception','report','claim','fraction','partial'])
def test_reject_tampering(mode,tmp_path):
    if mode in ('fraction','partial'):
        data=exported(payload(*CASES[10][:4]))
    elif mode in ('scope','exception'):
        data=exported(payload(*CASES[6][:4]))
    else:
        data=exported(payload(*CASES[0][:4]))
    # Most changes must be rejected even if the attacker omits the rendered report.
    if mode != 'report': data.pop('report')
    final=data['output']['steps'][-1]['data']
    if mode=='request': data['request']['recurrence']='a(n)=6*a(n-1)-6*a(n-2)'
    elif mode=='expression': final['expression'][0]['coefficient']='999'
    elif mode=='scope': final['start']=2
    elif mode=='exception': final['exceptions']={'0':'98'}
    elif mode=='report': data['report']['steps'][-1]['latex']=['wrong']
    elif mode=='claim':
        final['expression'][0]['coefficient']='999'
        data['output']['verification']={'numeric':{'passed':True,'terms_checked':100},'lean':{'compiled':True,'has_sorry':False}}
    elif mode=='fraction':
        final['numerator'][0]='4'
        next(s['data'] for s in data['output']['steps'] if s['kind']=='generating_fraction')['numerator'][0]='4'
    elif mode=='partial':
        partial=next(s['data'] for s in data['output']['steps'] if s['kind']=='partial_fractions')
        partial['terms'][0]['coefficient']='99'
    assert checked(tmp_path,data)==1


def test_inconsistent_nonhomogeneous_request(tmp_path):
    data=exported(payload(*CASES[1][:4]))
    data.pop('report')
    data['request']['recurrence']='a(n)=2*a(n-1)+2'
    assert checked(tmp_path,data)==1
