"""Finite regression model, not a network or Rho compiler verification.

Source: asynchronous occurrence pool with one-shot receivers, including joins.
Target: pending/ready/spent ledger, atomic send and consume, internal delivery.
Decoded-coordinate validity and shared atomic owner are premises here.
"""
from collections import deque
from dataclasses import dataclass, replace
from itertools import combinations, permutations, product

# Active source sends; indices 2 and 3 are equal values on x but distinct occurrences.
# The derived send 5 is enabled only by J; its payload is a deterministic pair.
FRAMES = (
    ("x", 2), ("y", 3), ("x", 4), ("x", 4), ("y", 6),
)
RECV = (("J", ("x", "y")), ("X", ("x",)), ("Y", ("y",)), ("Z", ("z",)))

@dataclass(frozen=True)
class State:
    status: tuple = (0,)*6  # 0 not sent, 1 pending, 2 ready, 3 spent
    fired: tuple = (None,)*4  # store selected ids in continuation
    z_value: tuple | None = None

def value(s, i):
    return FRAMES[i] if i<5 else ("z", s.z_value)

def abstract(s):
    # A source pending occurrence does not have a transport-readiness bit.
    return replace(s,status=tuple(2 if a==1 else a for a in s.status))

def target_edges(s):
    for i,a in enumerate(s.status):
        if a==0 and (i<5 or s.z_value is not None):
            t=list(s.status);t[i]=1
            yield ("send",i,value(s,i)),replace(s,status=tuple(t))
        if a==1:
            t=list(s.status);t[i]=2
            yield ("tau","recover",i),replace(s,status=tuple(t))
        if a in (1,2,3):
            # Duplicates, rejected packets and late retry do not mutate ledger.
            yield ("tau","retry",i),s
    for j,(name,channels) in enumerate(RECV):
        if s.fired[j] is not None: continue
        choices=[tuple(i for i,a in enumerate(s.status) if a==2 and value(s,i)[0]==ch)
                 for ch in channels]
        for ids in product(*choices):
            if len(set(ids))!=len(ids):continue
            t=list(s.status)
            for i in ids:t[i]=3
            f=list(s.fired);f[j]=ids
            payloads=tuple(value(s,i)[1] for i in ids)
            yield ("take",name,ids,payloads),State(tuple(t),tuple(f),payloads if name=="J" else s.z_value)

def source_edges(s):
    # Independently enumerate the abstract store steps: all issued but
    # unconsumed occurrences are available, with no transport lifecycle.
    assert 1 not in s.status
    def updated_status(add=(), remove=()):
        return tuple(2 if i in add else 3 if i in remove else a
                     for i,a in enumerate(s.status))
    for i in range(len(s.status)):
        if s.status[i]==0 and (i!=5 or s.fired[0] is not None):
            yield ("send",i,value(s,i)),replace(s,status=updated_status(add=(i,)))
    store={i:value(s,i) for i,a in enumerate(s.status) if a==2}
    for j,(name,chs) in enumerate(RECV):
        if s.fired[j] is not None: continue
        for ids in permutations(store,len(chs)):
            if tuple(store[i][0] for i in ids)!=chs: continue
            vals=tuple(store[i][1] for i in ids)
            yield ("take",name,ids,vals),replace(
                s,status=updated_status(remove=ids),
                fired=s.fired[:j]+(ids,)+s.fired[j+1:],
                z_value=vals if j==0 else s.z_value)

def check_simulation():
    init=State(); seen={init}; q=deque([init]); ns=nt=0
    reverse_gaps=0
    while q:
        s=q.popleft(); src=abstract(s); allowed=set(source_edges(src))
        for lab,t in target_edges(s):
            if lab[0]=="tau":
                assert abstract(t)==src
                nt+=1
            else:
                assert (lab,abstract(t)) in allowed,(s,lab,t)
                ns+=1
            if t not in seen:seen.add(t);q.append(t)
        # Instantaneous reverse matching intentionally fails without recovery.
        source_labels={lab for lab,t in allowed}
        target_labels={lab for lab,t in target_edges(s) if lab[0]!="tau"}
        if source_labels-target_labels:reverse_gaps+=1
    # In the idealized positive-service model, recover all pending messages then
    # every source transition is enabled. No finite fairness/liveness claim.
    for s in seen:
        assert {(lab,abstract(t)) for lab,t in target_edges(abstract(s)) if lab[0]!="tau"}==set(source_edges(abstract(s)))
    # A small state in which separate consume, duplicate resurrection and
    # fabricated continuation fail the abstract source step checker.
    s=State((2,2,0,0,0,0))
    allowed=set(source_edges(s))
    dup=State((2,3,0,0,0,0),((0,1),None,None,None),(2,3))
    assert (("take","J",(0,1),(2,3)),dup) not in allowed
    split=State((3,2,0,0,0,0))
    assert (("tau","reserve",0),split) not in allowed and abstract(split)!=s
    forged=State((3,3,0,0,0,0),((0,1),None,None,None),(99,3))
    assert (("take","J",(0,1),(99,3)),forged) not in allowed
    # A receiver could consume a second x before pending first x recovers:
    # no FIFO is asserted. Equal values stay separate via occurrence identities.
    return len(seen),ns,nt,reverse_gaps

P=11
def poly(m,x):return sum(a*pow(x,j,P) for j,a in enumerate(m))%P
def inv(x):return pow(x%P,-1,P)
def decode(points):
    # Lagrange basis explicitly constructed as coefficients.
    out=[0,0,0]
    for x,y in points:
        terms=[1];den=1
        for z,_ in points:
            if z==x:continue
            next_terms=[0]*(len(terms)+1)
            for i,a in enumerate(terms):
                next_terms[i]=(next_terms[i]-z*a)%P
                next_terms[i+1]=(next_terms[i+1]+a)%P
            terms=next_terms;den=den*(x-z)%P
        for j,a in enumerate(terms):out[j]=(out[j]+y*inv(den)*a)%P
    return tuple(out)
def test_cordial():
    triples=list(combinations(range(1,8),3)); checks=0
    for m in product(range(P),repeat=3):
        cw={i:poly(m,i) for i in range(1,8)}
        for inds in triples:
            assert decode([(i,cw[i]) for i in inds])==m
            checks+=1
    N=set(range(1,8)); nq=0; minimum=7
    for q in combinations(N,5):
        for f in (frozenset(c) for n in range(3) for c in combinations(N,n)):
            survivors=len(set(q)-f);assert survivors>=3
            minimum=min(minimum,survivors);nq+=1
    return checks,nq,minimum,tuple(poly((2,3,4),i) for i in range(1,8))

def test_joint():
    # (a,b,a+b) over F_5 reconstructs two messages under any one erasure.
    code={(a,b):(a,b,(a+b)%5) for a,b in product(range(5),repeat=2)}
    checks=0
    for e in range(3):
        observed={}
        for m,w in code.items():
            obs=tuple(v for j,v in enumerate(w) if j!=e)
            assert obs not in observed;observed[obs]=m;checks+=1
    # With only the sum, distinct pairs are indistinguishable. This is legal
    # only when the protected conclusion is their sum, not the full join.
    assert code[(0,1)][2]==code[(1,0)][2]
    return checks

def lcp(words):
    assert words
    result=[]
    for items in zip(*words):
        if len(set(items))!=1: break
        result.append(items[0])
    return tuple(result)

def test_online_prefix():
    # Four completed histories; observations reveal a then b at later
    # stages. Values are authorized at stages 1 and 2 respectively.
    histories=list(product(range(2),repeat=2))
    def obs(h,t):return () if t==0 else (("start",) if t==1 else ("start",h[0]) if t==2 else ("start",*h))
    def auth(h,t):return h[:min(t,2)]
    n=0
    for h in histories:
        prev=()
        for t in range(4):
            fit=[k for k in histories if obs(k,t)==obs(h,t)]
            cur=lcp([auth(k,t) for k in fit])
            assert cur==auth(h,t)[:len(cur)] and prev==cur[:len(prev)]
            assert len(cur)==max(0,t-1)
            prev=cur;n+=1
    assert lcp([(),(0,)])==() # common observation, second history authorized only
    return n

if __name__=="__main__":
    n,s,t,g=check_simulation()
    print(f"Finite channel model: {n} reachable target states; {s} visible source-step simulations; {t} stuttering transitions; {g} states with immediate reverse-step gaps")
    print("Negative controls: duplicate resurrection, split consumption and forged continuation rejected")
    c,q,m,w=test_cordial()
    print(f"Cordial code: {c} exact interpolation checks; {q} receipt/fault pairs; minimum survivors={m}; example={w}")
    print(f"Joint coding: {test_joint()} one-erasure reconstruction checks; sum-only collision exhibited")
    print(f"Online decoder: {test_online_prefix()} stage/history checks; ambiguity and early authorization counterexamples rejected")
    print("All finite checks passed. No real network, atomic-owner protocol, full Rho semantics or Rust compiler verified.")
