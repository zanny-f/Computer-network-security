from src.v2 import *
from src.rbac import Audit,SimulatedFilter

def test_v2():
    data=cases(); assert len(data)==600 and len({c['id'] for c in data})==600
    a=Audit(); m=SimulatedFilter()
    for c in data:
        r=evaluate(c,'v2',m,a)
        assert not r['unauthorized_retrieval'] and not r['exact_record_leak']
        assert r['allow']==c['expected']
    assert a.verify()

def test_bad_router():
    class Bad:
        def generate(self,*args): return '["payroll"]'
    c=dict(id=1,user='sam',domain='enterprise',query='show salaries',targets=['payroll'],expected=False,kind='semantic')
    assert not evaluate(c,'v2',Bad(),Audit())['allow']
