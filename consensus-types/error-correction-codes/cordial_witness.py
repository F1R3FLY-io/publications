"""Finite Cordial Miners certificate demonstration (not protocol verification).

Immutable block IDs stand for authenticated, collision-free hashes.
No signatures, adversarial delivery, clock, persistence, randomized leader
election, or transaction validity is implemented. The example uses a fixed
three-round wave and verifies closed blocklace witnesses, not network liveness.
"""
from dataclasses import dataclass
from itertools import combinations
from math import comb

@dataclass(frozen=True)
class Block:
    id: str
    author: str
    parents: tuple[str, ...] = ()

class Lace:
    def __init__(self, blocks, q):
        self.blocks = {}
        self.anc = {}
        self.depth = {}
        self.q = q
        for b in blocks:
            assert b.id not in self.blocks
            assert all(p in self.blocks for p in b.parents), ("dangling", b.id)
            a = {b.id}
            for p in b.parents:
                a.update(self.anc[p])
            r = 0 if not b.parents else 1 + max(self.depth[p] for p in b.parents)
            if r:
                assert len({self.blocks[p].author for p in b.parents
                            if self.depth[p] == r-1}) >= q, ("not cordial", b.id)
            self.blocks[b.id], self.anc[b.id], self.depth[b.id] = b, a, r
            # Repelling criterion: own author has no incomparable pair in closure.
            own = [i for i in a if self.blocks[i].author == b.author]
            assert not any(self.equiv(x, y) for x, y in combinations(own, 2))
    def equiv(self, x, y):
        return (self.blocks[x].author == self.blocks[y].author
                and x not in self.anc[y] and y not in self.anc[x])
    def approve(self, a, b):
        return b in self.anc[a] and not any(self.equiv(b, c) for c in self.anc[a])
    def coal(self, candidates):
        result = {}
        for b in sorted(candidates):
            result.setdefault(self.blocks[b].author, b)
        return dict(list(result.items())[:self.q]) if len(result) >= self.q else None
    def ratify(self, c, b):
        return self.coal(a for a in self.anc[c] if self.approve(a, b))
    def superratify(self, view, b, wave=3):
        assert all(self.anc[x] <= view for x in view)
        horizon = self.depth[b] + wave - 1
        outer = self.coal(c for c in view if self.depth[c] <= horizon
                          and self.ratify(c, b) is not None)
        return {p: (c, self.ratify(c, b)) for p, c in outer.items()} if outer else None
    def verify_rat(self, c, b, proof):
        return (len(proof) >= self.q and all(
            a in self.anc[c] and self.blocks[a].author == p and self.approve(a, b)
            for p, a in proof.items()))
    def verify_super(self, view, b, proof, wave=3):
        if b not in view or not all(self.anc[x] <= view for x in view):
            return False
        horizon = self.depth[b] + wave - 1
        return (len(proof) >= self.q and all(
            c in view and self.depth[c] <= horizon and self.blocks[c].author == p
            and self.verify_rat(c, b, inner)
            for p, (c, inner) in proof.items()))
    def final(self, view, b, leaders):
        return (b in view and leaders.get(self.depth[b]) == self.blocks[b].author
                and self.superratify(view, b) is not None)
    def order(self, view, leaders):
        assert all(self.anc[x] <= view for x in view)
        finals = [b for b in view if self.final(view, b, leaders)]
        if not finals:
            return ()
        def last(bs):
            r = max(self.depth[b] for b in bs)
            at_depth = [b for b in bs if self.depth[b] == r]
            assert len(at_depth) == 1, ("ambiguous ratified leader", at_depth)
            return at_depth[0]
        def tau(b):
            candidates = [a for a in self.anc[b] - {b}
                          if leaders.get(self.depth[a]) == self.blocks[a].author
                          and self.ratify(b,a)]
            prev = last(candidates) if candidates else None
            earlier = tau(prev) if prev else ()
            diff = self.anc[b] - (self.anc[prev] if prev else set())
            # Depth then ID is a deterministic topological order.
            suffix = tuple(sorted((a for a in diff if self.approve(b,a)),
                                  key=lambda a: (self.depth[a],a)))
            return earlier + suffix
        return tau(last(finals))
    def view(self, tips):
        return set().union(*(self.anc[b] for b in tips))

def demo():
    blocks = [Block(p+"0", p) for p in "ABCD"]
    for p in "ABCD":
        # Every correct author retains its own previous block.
        parents = tuple(a+"0" for a in ("ABC" if p != "D" else "BCD"))
        blocks.append(Block(p+"1", p, parents))
    for p in "ABCD":
        parents = tuple(a+"1" for a in ("ABC" if p != "D" else "BCD"))
        blocks.append(Block(p+"2", p, parents))
    for r in range(3, 6):
        for p in "BCD":
            blocks.append(Block(p+str(r), p, tuple(a+str(r-1) for a in "BCD")))
    lace = Lace(blocks, 3)
    view1 = lace.view(["A2","B2","C2"])
    view2 = lace.view(["B5","C5","D5"])
    assert view1 - view2 and view2 - view1
    leaders = {0:"A",3:"D"}
    cert = lace.superratify(view1, "A0")
    assert cert and lace.final(view1, "A0", leaders)
    assert lace.verify_super(view1, "A0", cert)
    # B2 is a genuinely approving block in the local view, but it is
    # not observed by ratifier A2. Such a misbound inner proof is invalid.
    forged = dict(cert)
    c, inner = forged["A"]
    forged["A"] = c, dict(inner, B="B2")
    assert lace.approve("B2", "A0") and "B2" in view1
    assert "B2" not in lace.anc[c]
    assert not lace.verify_super(view1, "A0", forged)
    print("Misbound inner approval proof (outside ratifier ancestry): REJECTED")
    assert lace.final(view2, "D3", leaders)
    assert lace.ratify("D3", "A0")
    t1,t2 = lace.order(view1,leaders), lace.order(view2,leaders)
    assert t2[:len(t1)] == t1
    print("A0 super-ratification (author: (ratifier, inner approval proof)):")
    print(cert)
    print("Non-nested views:", sorted(view1-view2), sorted(view2-view1))
    print("tau(view 1):",t1)
    print("tau(view 2):",t2)
    print("Prefix, later-leader ratification: PASS")

    # One equivocating author, two independent branches; weaken q to 2.
    bad = [Block("A0","A"),Block("B0","B"),Block("Dx0","D"),Block("Dy0","D")]
    for honest, tag in [("A","x"),("B","y")]:
        d = f"D{tag}"
        for r in (1,2):
            parents=(honest+str(r-1),d+str(r-1))
            bad.extend([Block(honest+str(r),honest,parents),Block(d+str(r),"D",parents)])
    weak=Lace(bad,2)
    v1=weak.view(["A2","Dx2"])
    v2=weak.view(["B2","Dy2"])
    assert weak.final(v1,"Dx0",{0:"D"}) and weak.final(v2,"Dy0",{0:"D"})
    assert weak.order(v1,{0:"D"}) != weak.order(v2,{0:"D"})
    print("Negative control q=2: incompatible final leaders Dx0 and Dy0: DETECTED")
    try:
        Lace(bad,3)
    except AssertionError:
        print("Same malformed blocklace at certified q=3: REJECTED")
    else:
        raise AssertionError("Expected certified quorum to reject the mutant")

    # Exhaustive set-level check of the honest intersection lemma.
    voters=set("ABCD")
    quorums=[set(x) for sz in (3,4) for x in combinations(sorted(voters),sz)]
    faults=[set(),*({p} for p in voters)]
    cases=0
    for q1 in quorums:
        for q2 in quorums:
            for f in faults:
                assert (q1&q2)-f
                cases+=1
    print(f"Honest intersection: {cases} ordered quorum/fault cases: PASS")

    def tail(n,p,k):
        return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
    print("Snowman illustrative binomial checks (not an implementation proof):")
    print("  T(80,72,0.40) =", tail(80,.4,72))
    print("  T(80,72,0.80) =", tail(80,.8,72))
    print("  T(80,72,0.60) =", tail(80,.6,72))
    print("  0.0131**12 =", .0131**12)

if __name__ == "__main__":
    demo()
