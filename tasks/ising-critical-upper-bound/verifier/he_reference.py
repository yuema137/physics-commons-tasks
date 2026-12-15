"""Transcribe the published G_m triangulation; not a new construction."""
from fractions import Fraction as F

def he_network(m):
    if type(m) is not int or m<0: raise ValueError('m must be a nonnegative integer')
    vertices=[];index={};edges={}
    def node(p):
        shift=tuple(x.numerator//x.denominator for x in p)
        rep=tuple(x-s for x,s in zip(p,shift))
        if rep not in index:index[rep]=len(vertices);vertices.append(list(map(str,rep)))
        return index[rep],shift
    def edge(a,b):
        u,sa=node(a);v,sb=node(b);d=tuple(y-x for x,y in zip(sa,sb))
        key=min((u,v,*d),(v,u,*[-x for x in d]))
        edges[key]={'u':key[0],'v':key[1],'shift':list(key[2:])}
    O=(F(0),F(0));A=(F(1),F(0));B=(F(0),F(1))
    for shift in [A,B,(-F(1),F(1))]:edge(O,shift)
    for c,corners in [((F(1,3),F(1,3)),[O,A,B]),((F(2,3),F(2,3)),[A,B,(F(1),F(1))])]:
        for v in corners:edge(c,v)
    chains=[(A,(F(1,3),F(1,3))),(B,(-F(1,3),F(2,3))),((-F(1),F(1)),(-F(2,3),F(1,3)))]
    for v,previous in chains:
        for i in range(m):
            p=tuple((a+b+c)/3 for a,b,c in zip(O,v,previous))
            for neighbour in [O,v,previous]:edge(p,neighbour)
            previous=p
    # Input labels do not alter the graph. Put high-degree backbone vertices
    # last so the reused frontier order need not keep all inserted chains live.
    labels=list(range(3,len(vertices)))+[1,2,0]
    remap={old:new for new,old in enumerate(labels)}
    renumbered=[{'u':remap[e['u']],'v':remap[e['v']],'shift':e['shift']} for e in edges.values()]
    return {'schema':1,'q_budget':6*m+12,'vertices':[vertices[i] for i in labels],'edges':renumbered,'precision_bits':80,'curve_iterations':4096}
