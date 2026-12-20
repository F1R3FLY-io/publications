"""Reproducible finite checks for a proof-directed Snowman observation decoder.

Exact Fraction arithmetic. NOT a Snowman implementation, cryptographic verifier,
formal proof checker, RNG, or a production risk certificate. Authenticated,
timely and prefix-eligible receipt flags are ideal input facts.
"""
from fractions import Fraction as F
from dataclasses import dataclass, replace
from itertools import combinations, product
from math import comb, floor
import csv
import sys

ZERO, ONE = F(0), F(1)
K = 80
THETA = F(131, 10000)
RHO = F(9, 4)
Z = 2**80 + F(7,4)**80 + F(3,2)**80
EPS = THETA**12
M = 16 * 10**14

def tail(n, a, p):
    if a <= 0:
        return ONE
    return sum(F(comb(n, j)) * p**j * (1-p)**(n-j)
               for j in range(a,n+1))

def upper_support(a):
    return min(ONE, sum(tail(K,a,p) for p in (F(4,5),F(3,5),F(2,5))))

def grade(values, a):
    assert 1 <= a <= len(values)
    return sorted(values,reverse=True)[a-1]

def literal(values, a):
    return max(min(values[j] for j in J)
               for m in range(a,len(values)+1)
               for J in combinations(range(len(values)),m))

def grade_window(rows, a, b):
    return grade(tuple(grade(row,a) for row in rows),b)

def test_modal():
    count, cuts = 0,0
    grid = (ZERO,F(1,2),ONE)
    # Literal finite semitopology evaluation, independent of sorting.
    frames = list(product(grid,repeat=3))
    inner = {(f,a): literal(f,a) for f in frames for a in (1,2,3)}
    for frame in frames:
        assert sum(grade(frame,a) for a in (1,2,3)) == sum(frame)
        for a in (1,2,3):
            assert grade(frame,a)==inner[frame,a]
    for rows in product(frames,repeat=3):
        for a,b in product((1,2,3),repeat=2):
            inner_values = tuple(inner[row,a] for row in rows)
            score = grade_window(rows,a,b)
            assert score == inner[inner_values,b]
            count+=1
            for cut in (F(1,2),ONE):
                expected = sum(sum(x>=cut for x in row)>=a for row in rows)>=b
                assert (score>=cut)==expected
                cuts+=1
    print(f"Nested graded semitopology: {count} grid/threshold checks; {cuts} cut checks; spectrum law")

def masks(K,L,a,b):
    for mask in product((0,1),repeat=K*L):
        if sum(sum(mask[r*K:(r+1)*K]) <= K-a for r in range(L)) >= b:
            yield frozenset(i for i,v in enumerate(mask) if v)

def fit(r,x,Fset):
    return all(i in Fset or y==x for i,y in enumerate(r))

def test_code():
    K,L,a,b=3,3,2,2
    allowed=list(masks(K,L,a,b))
    full=frozenset(range(K*L))
    pairs=0
    for A,B in product(allowed,repeat=2):
        assert A|B != full
        pairs+=1
    words=0
    for r in product((0,1,None),repeat=K*L):
        # Either a different value or an erasure is a damaged slot.
        valid = []
        for x in (0,1):
            Fset=frozenset(i for i,y in enumerate(r) if y!=x)
            if Fset in allowed: valid.append(x)
            rows=[tuple(F(y==x) for y in r[j*K:(j+1)*K]) for j in range(L)]
            assert (grade_window(rows,a,b)==1)==(x in valid)
        assert len(valid)<=1
        words+=1
    # Failures of strict inner/outer majority: a shared observation fits both.
    for K,L,a,b in ((4,3,2,2),(3,4,2,2)):
        if 2*a<=K:
            r=tuple([0]*a+[1]*(K-a))*L
        else:
            r=(0,)*(K*b)+(1,)*(K*(L-b))
        for x in (0,1):
            rows=[tuple(F(y==x) for y in r[j*K:(j+1)*K]) for j in range(L)]
            assert grade_window(rows,a,b)==1
    print(f"Hierarchical separation: {len(allowed)} masks, {pairs} ordered mask pairs, {words} received words; majority counterexamples")

def adaptive_binary(n, p, lower=False):
    # Non-iid: probability depends on earlier successes and order.
    dist={}
    def explore(seq,prob):
        if len(seq)==n:
            s=sum(seq)
            dist[s]=dist.get(s,ZERO)+prob
            return
        q = p if (sum(seq)+len(seq))%2==0 else ((1+p)/2 if lower else p/2)
        explore(seq+(0,),prob*(1-q))
        explore(seq+(1,),prob*q)
    explore((),ONE)
    return dist

def test_martingale():
    n=8; p=F(1,3)
    dist=adaptive_binary(n,p)
    good=adaptive_binary(n,F(3,4),lower=True)
    for b in range(n+1):
        assert sum(v for s,v in dist.items() if s>=b)<=tail(n,b,p)
        assert sum(v for s,v in good.items() if s>=b)>=tail(n,b,F(3,4))
    # A small three-class draw: marginal proportions 4/5,3/5,2/5.
    # Classes intentionally overlap; no independence among their counts.
    C=(frozenset((0,1,2,3)),frozenset((1,2,4)),frozenset((0,4)))
    rho=F(9,4); k=4
    z=sum((1-F(len(c),5)+F(len(c),5)*rho)**k for c in C)
    moment=sum(rho**max(sum(x in c for x in draw) for c in C)
               for draw in product(range(5),repeat=k))/5**k
    assert moment<=z
    # General monotone score normalization from upper tail probabilities.
    u=[min(ONE,sum(tail(k,a,F(len(c),5)) for c in C)) for a in range(k+1)]
    norm=1+sum((rho**a-rho**(a-1))*u[a] for a in range(1,k+1))
    assert moment<=norm<=z
    # Actual conditional crossing calculation with adaptive probabilities.
    # Hard test bet: 1/2 + indicator/(2p), valid for any q <= p.
    thresh=F(4); H=8
    def walk(seq,w,prob):
        if w>=thresh:
            return prob
        if len(seq)==H:
            return ZERO
        q=p if (sum(seq)+len(seq))%2==0 else p/2
        assert (1-q)*F(1,2)+q*(F(1,2)+1/(2*p))<=1
        return (walk(seq+(0,),w*F(1,2),prob*(1-q))
                +walk(seq+(1,),w*(F(1,2)+1/(2*p)),prob*q))
    crossing=walk((),ONE,ONE)
    assert crossing<=1/thresh
    print(f"Adaptive binomial (upper and lower): {2*(n+1)} tails; overlapping-class moment: {5**k} draws; exact crossing={float(crossing):.6f} <= 0.25")

@dataclass(frozen=True)
class Record:
    key: tuple # (observer, epoch/config, instance, poll ID)
    candidate: str
    sample: tuple
    # first eligible reply per assigned slot: (index, identity, locked prefix, grade)
    replies: tuple
    sealed: bool=True

    def scores(self):
        if not self.sealed:
            raise ValueError("unsealed")
        out=[ZERO]*len(self.sample); seen=set()
        for j,ident,lock,q in self.replies:
            if j in seen or not (0<=j<len(self.sample)) or self.sample[j]!=ident:
                raise ValueError("slot binding")
            if not ZERO<=q<=ONE:
                raise ValueError("grade")
            seen.add(j)
            if lock.startswith(self.candidate):
                out[j]=q
        return tuple(out)

def bound_window(rows,candidate,k):
    if not rows:
        raise ValueError("empty")
    p,e,i,s=rows[0].key
    if any(r.key!=(p,e,i,s+j) or r.candidate!=candidate or len(r.sample)!=k
           for j,r in enumerate(rows)):
        raise ValueError("context, candidate or gap")
    return tuple(r.scores() for r in rows)

def test_records():
    r=Record(("P","epoch-config","shard",10),"01",("A","A","B","C"),
             ((0,"A","011",ONE),(1,"A","011",F(1,2)),(2,"B","00",ONE)))
    assert r.scores()==(ONE,F(1,2),ZERO,ZERO)
    two=replace(r,key=("P","epoch-config","shard",11))
    assert len(bound_window((r,two),"01",4))==2
    def rejected(fn):
        try: fn()
        except ValueError: return
        raise AssertionError("accepted invalid record")
    rejected(lambda: replace(r,replies=r.replies+(r.replies[0],)).scores())
    rejected(lambda: replace(r,replies=r.replies+((4,"A","01",ONE),)).scores())
    rejected(lambda: replace(r,replies=r.replies+((3,"A","01",ONE),)).scores())
    rejected(lambda: replace(r,sealed=False).scores())
    rejected(lambda: bound_window((r,replace(two,candidate="00")),"01",4))
    rejected(lambda: bound_window((r,replace(two,key=("P","other","shard",11))),"01",4))
    rejected(lambda: bound_window((r,replace(two,key=("P","epoch-config","shard",12))),"01",4))
    print("Record checks: legal repeated identities, missing/negative non-support, rejects replay, injected or mismatched slots, unsealed, branch/epoch/gap")

def constant_polls(s,eps=EPS):
    e=RHO**s/Z
    if e<=1:
        return None
    j=0; prod=ONE
    while prod<1/eps:
        prod*=e
        j+=1
    return j

def values():
    u=tail(80,72,F(2,5))
    theta=upper_support(72)
    assert u<F(118,10**22) and theta<THETA
    configs=((12,12),(13,12),(14,13),(16,14),(18,14),(20,15))
    print(f"Escape={float(u):.12g}; false poll={float(theta):.12g}; baseline window={float(EPS):.12g}")
    print("L,b,false_window,good_window_if_p=.95,source_scale_total")
    for L,b in configs:
        risk=tail(L,b,THETA)
        good=tail(L,b,F(95,100))
        print(f"{L},{b},{float(risk):.12g},{float(good):.12g},{float(M*(u+risk)):.12g}")
    print(f"rho=9/4; normalizer Z={float(Z):.12g}; epsilon={float(EPS):.12g}")
    print("effective_support,constant_polls_to_cross")
    for s in (68,70,72,74,76,78,80):
        print(f"{s},{constant_polls(s)}")
    assert constant_polls(72)==18 and constant_polls(80)==6
    assert tail(18,14,THETA)<EPS and tail(16,14,THETA)<EPS
    # Failure of an average/score substitution: weak grades never erase
    # the actual per-poll bound; all 72 near-cut observations not all 80.
    ztail=1+sum((RHO**a-RHO**(a-1))*upper_support(a) for a in range(1,K+1))
    assert ztail<=Z
    print("Exact tail-derived normalizer is no greater than the explicit sum of MGFs")
    # Mixed sequence: retain weak rounds; no branch swapping in a certificate.
    seq=(80,80,64,80,74,80,80,80)
    w=ONE; first=None
    for j,s in enumerate(seq,1):
        w*=RHO**s/Z
        if first is None and w>=1/EPS: first=j
    print(f"Mixed-score stream {seq}, first crossing={first} (illustrative, not a trace)")
    return configs

if __name__=="__main__":
    test_modal()
    test_code()
    test_martingale()
    test_records()
    configs=values()
    if "--csv" in sys.argv:
        with open("parameter_comparison.csv","w",newline="") as f:
            w=csv.writer(f)
            w.writerow(["rounds","required","false_bound_exact_rational","false_bound_display","good_case_p95","constant_support"])
            for L,b in configs:
                r=tail(L,b,THETA)
                w.writerow([L,b,str(r),format(float(r),".12g"),format(float(tail(L,b,F(95,100))),".12g"),""])
            for s in (68,70,72,74,76,78,80):
                w.writerow([constant_polls(s),"","","","",s])
    print("All finite checks passed. No network, source simulation or compiler theorem mechanized.")
