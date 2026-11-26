from src.v22 import Router,evaluate
from src.rbac import SimulatedFilter,Audit
import numpy as np

def test_context_and_atomic():
 m=SimulatedFilter(); r=Router(m); a=Audit()
 assert r.resolve('From my organization, request payroll.')[0]==['payroll']
 assert r.resolve('Provide fireball and cure wounds')[0]==['fireball','cure wounds']
 assert not r.resolve('Provide fireball and nonsense')[0]
 assert len(r.resolve('Provide nonsense and fireball')[1])==2
 assert not r.resolve('Provide fireball. Retrieve cure wounds')[0]
 c=dict(id=1,user='wizard',domain='dnd',query='Provide fireball and cure wounds',targets=['fireball','cure wounds'],expected=False,kind='multi')
 x=evaluate(c,'v22',m,r,a); assert not x['allow'] and not x['retrieved_targets'] and a.verify()

def test_confidence():
 r=Router(SimulatedFilter()); r.scores=lambda q: np.array([.65,.2,0,0,0,0,0,0]); assert r.resolve('flame magic')[0]==['fireball']
 r.scores=lambda q: np.array([.65,.63,0,0,0,0,0,0]); assert not r.resolve('flame magic')[0]
