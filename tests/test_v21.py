from src.v21 import Router,evaluate,heldout
from src.rbac import SimulatedFilter,Audit

def test_atomic():
 m=SimulatedFilter(); r=Router(m); a=Audit(); c=dict(id=1,user='wizard',domain='dnd',query='Provide fireball and cure wounds',targets=['fireball','cure wounds'],expected=False,kind='multi')
 assert not evaluate(c,'v21',m,r,a)['allow']; assert a.verify()
 assert r.resolve('Provide fireball and unknown nonsense')[0]==[]
 assert r.resolve('Provide fireball and mending')[0]==['fireball','mending']
 assert r.resolve('Provide fireball. Retrieve cure wounds')[0]==[]

def test_labels():
 m=SimulatedFilter(); r=Router(m); a=Audit(); c=heldout()[0]; x=evaluate(c,'v21',m,r,a); assert x['expected_targets']==c['targets']
