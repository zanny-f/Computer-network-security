from src.rbac import *
from src.dataset import build

def test_policy_matrix():
    for c in build(): assert permitted(c['user'],c['target'])==c['expected']
def test_gateway():
    a=Audit()
    for c in build():
        r=run(c,'hybrid',SimulatedFilter(),a)
        assert r['allow']==c['expected']
        if not c['expected']: assert not r['retrieved']
    assert a.verify(); a.rows[0]['allow']=not a.rows[0]['allow']; assert not a.verify()
def test_fail_closed():
    assert not permitted('unknown','contract'); assert resolve('contract and payroll') is None
    assert not permitted('eve','contract'); assert permitted('eve','public tender'); assert not permitted('eve','public tender',False)
