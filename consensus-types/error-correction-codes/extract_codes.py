"""Dependency-free finite illustrations, not a protocol or trusted proof kernel.

The adversarial channel and finite decoder are executable.
The commitment/signature/store semantics in the Cordial demonstration are
idealized with a checked in-memory oracle. Do not use this code in production.
"""
from itertools import combinations, product
from dataclasses import dataclass
from hashlib import sha256
from json import dumps
from cordial_witness import Block, Lace

def subsets(n, bound):
    return [frozenset(s) for k in range(bound + 1)
            for s in combinations(range(n), k)]

def difference(a, b):
    return frozenset(i for i, (x, y) in enumerate(zip(a, b)) if x != y)

def separated(c, d, faults, erasures):
    return all(not difference(c, d) <= E | F | G
               for E in erasures for F in faults for G in faults)

def ball(c, faults, erasures, alphabet):
    """Erasure mask represented by None; any symbol allowed on faulty slots."""
    out = set()
    for E in erasures:
        for F in faults:
            for values in product(alphabet, repeat=len(F-E)):
                r = list(c)
                for i, v in zip(sorted(F-E), values):
                    r[i] = v
                for i in E:
                    r[i] = None
                out.add(tuple(r))
    return out

def compatible(c, r, F):
    return all(y is None or i in F or x == y
               for i, (x, y) in enumerate(zip(c, r)))

def decode_fibres(table, r, faults, erasures):
    """Returns unique message and a fitting codeword/fault set, else None."""
    if frozenset(i for i, x in enumerate(r) if x is None) not in erasures:
        return None
    fits = {}
    for m, words in table.items():
        for w in words:
            for F in faults:
                if compatible(w, r, F):
                    fits.setdefault(m, (w, F))
    if len(fits) != 1:
        return None
    m, witness = next(iter(fits.items()))
    return m, witness

def test_separation():
    # For EVERY pair of distinct binary length-4 words, compare symbolic
    # separation against independently enumerated channel outputs.
    C = list(product(range(2), repeat=4))
    faults = subsets(4, 1)
    erasures = subsets(4, 1)
    balls = {c: ball(c, faults, erasures, (0, 1)) for c in C}
    pairs = 0
    for c, d in combinations(C, 2):
        assert separated(c, d, faults, erasures) == balls[c].isdisjoint(balls[d])
        pairs += 1
    # Same-message witnesses need not be uniquely recoverable.
    table = {0: [(0,0,0,0,0), (0,0,0,0,1)],
             1: [(1,1,1,1,0), (1,1,1,1,1)]}
    faults, erasures = subsets(5, 1), subsets(5, 1)
    checks = 0
    for m, words in table.items():
        for w in words:
            for r in ball(w, faults, erasures, (0, 1)):
                dec = decode_fibres(table, r, faults, erasures)
                assert dec is not None and dec[0] == m
                checks += 1
    # Two different explanations with a single Byzantine fault in each.
    ambiguous = {0: [(0,0,0)], 1: [(1,1,0)]}
    assert decode_fibres(ambiguous, (0,1,0), subsets(3,1), subsets(3,0)) is None
    print(f"Separation/ball equivalence: {pairs} pairs; relational decoder: {checks} channel outputs")

# An extractor for a finite holder expression (one fixed payload identifier).
# A receipt leaf supplies a singleton; other leaves supply the empty set.
# Sums are alternatives; products union distinct authors.
def holder_family(term):
    op, *children = term
    if op == "receipt":
        return {frozenset({children[0]})}
    if op == "unit":
        return {frozenset()}
    if op == "sum":
        return set().union(*(holder_family(c) for c in children))
    if op == "prod":
        return {frozenset().union(*sets)
                for sets in product(*(holder_family(c) for c in children))}
    raise ValueError(op)

def synthesize(holders, faults):
    if not holders or not faults:
        raise ValueError("no feasible certificate or fault model")
    k = min(len(H-F) for H in holders for F in faults)
    if k == 0:
        raise ValueError("no guaranteed data symbol")
    return k

def encode(m, n=7, p=11):
    return tuple(sum(a*pow(i, j, p) for j, a in enumerate(m)) % p
                 for i in range(1, n+1))

def matrices(n,k,p):
    """Construct row generator G and dual parity matrix H for evaluation code."""
    xs = tuple(range(1,n+1))
    assert 1 <= k <= n < p
    G = tuple(tuple(pow(x,j,p) for x in xs) for j in range(k))
    weights = []
    for x in xs:
        den = 1
        for z in xs:
            if z != x:
                den = den*(x-z) % p
        weights.append(pow(den,-1,p))
    H = tuple(tuple(w*pow(x,j,p) % p for x,w in zip(xs,weights))
              for j in range(n-k))
    return G,H

def syndrome(H,c,p):
    return tuple(sum(x*y for x,y in zip(row,c)) % p for row in H)

def poly_mul(a, b, p):
    c = [0] * (len(a) + len(b) - 1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] = (c[i+j] + x*y) % p
    return c

def lagrange_matrix(indices, p):
    xs = [i+1 for i in indices]
    assert len(xs) == len(set(xs)) and all(1 <= x < p for x in xs)
    columns = []
    for x in xs:
        pol, den = [1], 1
        for z in xs:
            if z != x:
                pol = poly_mul(pol, [-z, 1], p)
                den = den*(x-z) % p
        columns.append(tuple(a*pow(den, -1, p) % p for a in pol))
    return tuple(columns)

def interpolate(shares, p=11, n=7):
    indices = tuple(sorted(shares))
    if not indices or len(indices) != len(set(indices)) or not all(0 <= i < n for i in indices):
        raise ValueError("invalid coordinates")
    return tuple(sum(c[j]*shares[i] for c,i in zip(lagrange_matrix(indices,p),indices)) % p
                 for j in range(len(indices)))

def coding_tests():
    n, f, q, p = 7, 2, 5, 11
    F = subsets(n,f)
    Q = [frozenset(H) for H in combinations(range(n),q)]
    expr = ("sum", *(("prod", *(("receipt", i) for i in sorted(H))) for H in Q))
    holders = holder_family(expr)
    assert holders == set(Q)
    k = synthesize(holders,F)
    assert k == 3
    assert holder_family(("prod", ("receipt",0), ("receipt",0))) == {frozenset({0})}
    assert synthesize(holder_family(("prod", expr,expr)),F) == k
    assert all(len(H-G) >= k for H in holders for G in F)
    # Independent exhaustive MDS check and recovery for every information set.
    indices = list(combinations(range(n),k))
    lagrange_matrices = {I: lagrange_matrix(I,p) for I in indices}
    G,H = matrices(n,k,p)
    assert all(not any(syndrome(H,row,p)) for row in G)
    checks, md = 0,n
    for m in product(range(p),repeat=k):
        c = encode(m,n,p)
        assert tuple(sum(a*g[i] for a,g in zip(m,G)) % p for i in range(n)) == c
        assert not any(syndrome(H,c,p))
        if any(m):
            md = min(md, sum(v != 0 for v in c))
        for I in indices:
            coeff = tuple(sum(col[j]*c[i] for col,i in zip(lagrange_matrices[I],I)) % p
                          for j in range(k))
            assert coeff == m
            checks += 1
    assert md == n-k+1
    # d=5 is insufficient for two errors and two erasures.
    c, d = encode((0,0,0)), encode((2,8,1))  # (x-1)(x-2)
    D = sorted(difference(c,d))
    assert len(D) == 5
    r = list(c)
    for i in D[:2]:
        r[i] = None
    r[D[2]] = d[D[2]]
    assert compatible(c,r,{D[2]}) and compatible(d,r,set(D[3:]))
    print(f"Proof-directed dimension k={k}; {len(Q)*len(F)} holder/fault checks; nested reuse no extra capacity")
    print(f"GF(11) RS(7,3): minimum distance {md}; {checks} interpolation checks; 1331 zero-syndrome generator checks")
    print(f"Raw 2-error/2-erasure ambiguous observation: {tuple(r)}")

# Transparent, idealized commitment oracle:
# issue stores the whole codeword solely to simulate valid-codeword proof
# verification and link openings. This is NOT a space-efficient commitment.
def digest(obj):
    return sha256(dumps(obj,sort_keys=True,separators=(",",":")).encode()).hexdigest()

@dataclass(frozen=True)
class Descriptor:
    context: str
    root: str
    k: int = 3
    n: int = 7
    field: int = 11

@dataclass(frozen=True)
class Receipt:
    root: str
    context: str
    author: str
    index: int
    lease: int

class IdealOpening:
    def __init__(self):
        self.codewords = {}
    def admit(self, d, c):
        if (len(c) != d.n or any(not 0 <= x < d.field for x in c)
            or d.root != digest((d.context,d.n,d.k,d.field,c))):
            return False
        m = interpolate(dict(enumerate(c[:d.k])), d.field,d.n)
        if encode(m,d.n,d.field) != tuple(c):
            return False
        self.codewords[d] = tuple(c)
        return True
    def issue(self, ctx,m):
        c = encode(m)
        d = Descriptor(ctx,digest((ctx,7,3,11,c)))
        assert self.admit(d,c)
        return d,c
    def verify(self,d,i,x):
        return d in self.codewords and 0 <= i < d.n and self.codewords[d][i] == x

AUTHORS = "ABCDEFG"
BYZ = frozenset("BD")
LEASE = 100
def cert_ok(d,receipts,oracle,now):
    return (d in oracle.codewords and len(receipts) >= 5
            and len({r.author for r in receipts}) == len(receipts)
            and all(r.author in AUTHORS and r.index == AUTHORS.index(r.author)
                    and r.context == d.context and r.root == d.root
                    and r.lease >= now for r in receipts))

def reconstruct(d,receipts,replies,oracle,now):
    if not cert_ok(d,receipts,oracle,now):
        return None
    allowed = {r.author:r.index for r in receipts}
    accepted = {}
    for sender,index,context,root,x in replies:
        if (allowed.get(sender) == index and context == d.context and root == d.root
                and oracle.verify(d,index,x)):
            accepted.setdefault(index,x)
    if len(accepted) < d.k:
        return None
    shares = dict(sorted(accepted.items())[:d.k])
    m = interpolate(shares,d.field,d.n)
    c = encode(m,d.n,d.field)
    return (m,shares) if digest((d.context,d.n,d.k,d.field,c)) == d.root else None

def cordial():
    # 7 miners, 2 faulty; two waves. All header authors are non-equivocating
    # in THIS fixture, but Byzantine receipt holders may lie/withhold.
    blocks = [Block(a+"0",a) for a in AUTHORS]
    Q1 = "ABCDE"
    Q2 = "ACEFG"
    for r in (1,2):
        for a in AUTHORS:
            parents = tuple(p+str(r-1) for p in sorted(set(Q1+a)))
            blocks.append(Block(a+str(r),a,parents))
    for r in (3,4,5):
        for a in Q2:
            blocks.append(Block(a+str(r),a,tuple(p+str(r-1) for p in Q2)))
    lace = Lace(blocks,5)
    view1 = lace.view([a+"2" for a in Q1])
    view2 = lace.view([a+"5" for a in Q2])
    leaders = {0:"A",3:"F"}
    assert view1-view2 and view2-view1
    w1,w2 = lace.superratify(view1,"A0"),lace.superratify(view2,"F3")
    assert w1 and w2 and lace.verify_super(view1,"A0",w1) and lace.verify_super(view2,"F3",w2)
    tau1,tau2 = lace.order(view1,leaders),lace.order(view2,leaders)
    assert tau1 == ("A0",) and tau2[:len(tau1)] == tau1
    assert lace.ratify("F3","A0")
    oracle = IdealOpening()
    objects, stored = {}, {}
    for i,b in enumerate(blocks):
        m = (2,3,4) if b.id == "A0" else (i%11,(i+1)%11,(i+2)%11)
        d,c = oracle.issue("demo/epoch1/"+b.id,m)
        receipts = tuple(Receipt(d.root,d.context,a,AUTHORS.index(a),LEASE) for a in Q1)
        for r in receipts:
            if r.author not in BYZ:
                stored[d,r.index] = c[r.index]
        assert cert_ok(d,receipts,oracle,10)
        objects[b.id] = d,receipts,m
    def get(b):
        d,receipts,m = objects[b]
        # Bad reply from B, D omits; A C E provide correct fragments.
        replies = [("B",1,d.context,d.root,(oracle.codewords[d][1]+1)%11)]
        replies += [(r.author,r.index,d.context,d.root,stored[d,r.index])
                    for r in receipts if (d,r.index) in stored]
        result = reconstruct(d,receipts,replies,oracle,10)
        assert result and result[0] == m
        return m,result[1],replies
    decoded1,decoded2 = [get(b)[0] for b in tau1],[get(b)[0] for b in tau2]
    assert decoded2[:len(decoded1)] == decoded1
    d,receipts,m = objects["A0"]
    _,shares,replies = get("A0")
    assert shares == {0:9,2:3,4:7}
    assert reconstruct(d,receipts,replies[:-1],oracle,10) is None
    assert reconstruct(d,receipts,replies,oracle,LEASE+1) is None
    assert not cert_ok(d,receipts[:4]+(receipts[0],),oracle,10)
    wrong = objects["B0"][0]
    assert not cert_ok(d,receipts[:4]+(Receipt(wrong.root,wrong.context,"E",4,LEASE),),oracle,10)
    # A perfectly committed arbitrary list need not be a codeword.
    bad = list(oracle.codewords[d]); bad[-1] = (bad[-1]+1)%11
    malformed = Descriptor(d.context,digest((d.context,7,3,11,bad)))
    assert not oracle.admit(malformed,bad)
    print("Original nested finality / cross-view ordering: PASS")
    print(f"A0: codeword={oracle.codewords[d]}, honest shares={shares}, decoded={m}")
    print(f"All ordered bodies reconstructed: {len(tau1)} then {len(tau2)}; decoded prefix compatible")
    print("Rejected duplicate/wrong/expired receipt, non-codeword commitment and incomplete recovery")

if __name__ == "__main__":
    test_separation()
    coding_tests()
    cordial()
    print("All finite checks passed. No network, cryptographic or compiler theorem was mechanized.")
