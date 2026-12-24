"""Finite, independent sanity checks of the paper's abstract definitions.
Python 3.10+, stdlib only. These are not proofs or network simulations."""
from itertools import product, combinations
from collections import deque

def subsets(n, low=0, high=None):
    return [frozenset(c) for k in range(low,n+1 if high is None else high+1)
            for c in combinations(range(n),k)]

# Expressions: ('atom', id), ('not', child), ('min'|'max', tuple(children)).
# Coalition modalities expand to max over minima of concrete indexed terms.
def den(e, vals):
    k, p = e
    if k == 'atom': return vals[p]
    if k == 'not': return 2-den(p, vals)
    return (min if k == 'min' else max)(den(x,vals) for x in p)

def derive(e, t, pos, vals):
    k, p = e
    if k == 'atom':
        return ('leaf',p) if (vals[p]>=t)==pos else None
    if k == 'not':
        d=derive(p,3-t,not pos,vals)
        return ('neg',d) if d is not None else None
    ds=[derive(x,t,pos,vals) for x in p]
    universal=(k=='min')==pos
    if universal:
        return ('all',tuple(ds)) if all(d is not None for d in ds) else None
    return next((('one',i,d) for i,d in enumerate(ds) if d is not None),None)

def check(e,t,pos,vals,d):
    if not isinstance(d,tuple) or not d: return False
    k,p=e
    if k=='atom': return d==('leaf',p) and (vals[p]>=t)==pos
    if k=='not':
        return len(d)==2 and d[0]=='neg' and check(p,3-t,not pos,vals,d[1])
    if (k=='min')==pos:
        return (len(d)==2 and d[0]=='all' and isinstance(d[1],tuple)
                and len(d[1])==len(p)
                and all(check(x,t,pos,vals,w) for x,w in zip(p,d[1])))
    return (len(d)==3 and d[0]=='one' and type(d[1]) is int and
            0<=d[1]<len(p) and check(p[d[1]],t,pos,vals,d[2]))

def test_logic():
    qs=subsets(4,3)
    atoms=tuple(('atom',i) for i in range(4))
    C=('max',tuple(('min',tuple(atoms[i] for i in sorted(q))) for q in qs))
    phi=[C,('not',C),('min',(C,atoms[0])),('max',(C,('not',atoms[1])))]
    count=accepted=0
    for vals in product(range(3),repeat=4):
        for e,t,pos in product(phi,(1,2),(False,True)):
            d=derive(e,t,pos,vals)
            expected=(den(e,vals)>=t)==pos
            assert (d is not None)==expected
            if d is not None:
                assert check(e,t,pos,vals,d); accepted+=1
            count+=1
    d=derive(C,2,True,(2,2,2,0))
    assert check(C,2,True,(2,2,2,0),d)
    assert not check(C,2,True,(2,2,2,0),('one',4,d[2]))
    assert not check(C,2,True,(2,2,2,0),('one',d[1],('all',d[2][1][:-1])))
    print(f'Logic: {count} signed judgments, {accepted} valid derivations; 2 malformed mutations rejected.')

def test_agreement():
    qs=subsets(4,3); faults=subsets(4,0,1)
    count=0
    for f in faults:
        for votes in product(*(range(4) if i in f else (0,1,2) for i in range(4))):
            # bit 0 and bit 1: authenticated votes for competing values
            a={i for i,v in enumerate(votes) if v&1}
            b={i for i,v in enumerate(votes) if v&2}
            assert not(any(q<=a for q in qs) and any(q<=b for q in qs))
            count+=1
    weak_q=subsets(4,2)
    f={1}; votes=(1,3,2,0)
    assert all(v!=3 for i,v in enumerate(votes) if i not in f)
    a={i for i,v in enumerate(votes) if v&1}
    b={i for i,v in enumerate(votes) if v&2}
    assert any(q<=a for q in weak_q) and any(q<=b for q in weak_q)
    print(f'Agreement: {count} admissible vote/fault assignments; q=2 counterexample.')

def check_invariant(graph, init, cert, good):
    return init in cert and all(s in good and graph[s]<=cert for s in cert)

def traces(g,s):
    return {()} | {(a,)+t for a,n in g[s] for t in traces(g,n)}
def both_after_a(g,s):
    return any(a=='a' and {'b','c'}<={l for l,n in g[t]} for a,t in g[s])
def test_branch():
    g={'s':{('a','u')},'u':{('b','z'),('c','z')},'z':set(),
       'r':{('a','v'),('a','w')},'v':{('b','z')},'w':{('c','z')}}
    assert traces(g,'s')==traces(g,'r')
    assert both_after_a(g,'s') and not both_after_a(g,'r')
    h={s:{t for a,t in es} for s,es in g.items()}
    assert check_invariant(h,'s',{'s','u','z'},set(h))
    assert not check_invariant(h,'r',{'r','v','z'},set(h))
    print('Branching: equal finite traces distinguished; omitted successor rejected.')

# Two equal-payload sends o=0 and o=1. status 0=unissued,1=pending,
# 2=ready,3=spent. A single join consumes both. Explicit attack
# transitions (bad recovery, repeated registration, double take) are not
# in the admitted target machine. Check the abstraction with mutations.
def abstract(t):
    return tuple(0 if x==0 else 2 if x==3 else 1 for x in t)
def src_edges(s):
    for i,x in enumerate(s):
        if x==0:
            a=list(s);a[i]=1
            yield ('send',i),tuple(a)
    if s==(1,1): yield ('take',0,1),(2,2)
def tgt_edges(t):
    for i,x in enumerate(t):
        if x==0:
            a=list(t);a[i]=1;yield ('send',i),tuple(a)
        if x==1:
            a=list(t);a[i]=2;yield ('tau',),tuple(a)
    if t==(2,2):yield ('take',0,1),(3,3)
def simstep(t,l,u):
    return (abstract(t)==abstract(u)) if l==('tau',) else (l,abstract(u)) in set(src_edges(abstract(t)))
def test_adapter():
    seen={(0,0)}; queue=deque(seen); edges=0
    while queue:
        t=queue.popleft()
        for l,u in tgt_edges(t):
            assert simstep(t,l,u); edges+=1
            if u not in seen: seen.add(u);queue.append(u)
    assert not simstep((2,2),('take',0,0),(3,2))
    assert not simstep((3,3),('take',0,1),(3,3))
    print(f'Adapter: {len(seen)} reachable states, {edges} steps; duplicate-identity and replay transitions rejected.')

def test_code():
    # F_7, polynomials degree < 3 at all seven points.
    words={tuple((a+b*x+c*x*x)%7 for x in range(7)):(a,b,c)
           for a,b,c in product(range(7),repeat=3)}
    assert len(words)==343
    mind=min(sum(x!=y for x,y in zip(a,b)) for a,b in combinations(words,2))
    assert mind==5
    projections={tuple(sorted(s)) for s in subsets(7,3,3)}
    for inds in projections:
        assert len({tuple(w[i] for i in inds) for w in words})==343
    assert sum(x!=y for x,y in zip((0,0,0),(1,1,0)))==2
    print(f'Code: {len(words)} words, minimum distance {mind}, {len(projections)} injective 3-coordinate projections.')

if __name__=='__main__':
    test_logic(); test_agreement(); test_branch(); test_adapter(); test_code()
