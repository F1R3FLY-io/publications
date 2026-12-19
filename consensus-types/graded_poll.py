"""Finite checks for the graded-where Snowman case study.

Not a protocol implementation, proof assistant, RNG, signature verifier, or
admission checker. Authentication/eligibility are modeled as input facts.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

ZERO, ONE = F(0), F(1)

def semitopology_value(grades, a):
    """Evaluate Definition 9 literally (observer point has grade one)."""
    assert 1 <= a <= len(grades)
    return max(min(grades[j] for j in J)
               for size in range(a, len(grades) + 1)
               for J in combinations(range(len(grades)), size))

def score_and_select(grades, a):
    assert 1 <= a <= len(grades)
    assert all(ZERO <= g <= ONE for g in grades)
    J = tuple(sorted(range(len(grades)), key=lambda j: (-grades[j], j))[:a])
    return min(grades[j] for j in J), J

@dataclass(frozen=True)
class Snapshot:
    poll: tuple  # (observer, epoch, instance, consecutive poll ID)
    revision: int
    sample: tuple
    # Each actual eligible reply is (slot, signer, reported prefix, weight).
    # An omitted slot is missing; weights are abstract verified input grades.
    replies: tuple

    def observations(self, prefix, *, negative=False):
        g = [ZERO] * len(self.sample)
        seen = set()
        for j, author, value, weight in self.replies:
            assert 0 <= j < len(self.sample), "unassigned position"
            assert j not in seen, "duplicate slot"
            assert author == self.sample[j], "sample identity mismatch"
            assert ZERO <= weight <= ONE
            seen.add(j)
            extends = value.startswith(prefix)
            if (not extends if negative else extends):
                g[j] = weight
        return tuple(g)

def qualification(snapshot, prefix, a, cut, *, negative=False):
    assert ZERO < cut <= ONE
    grades = snapshot.observations(prefix, negative=negative)
    value, J = score_and_select(grades, a)
    if value < cut:
        return None
    return (snapshot.poll, snapshot.revision, prefix, a, cut, negative, J)

def verify(snapshot, witness):
    if witness is None:
        return False
    poll, revision, prefix, a, cut, negative, J = witness
    if poll != snapshot.poll or revision != snapshot.revision:
        return False
    if not (1 <= a <= len(snapshot.sample) and ZERO < cut <= ONE):
        return False
    if len(set(J)) != len(J) or len(J) < a:
        return False
    grades = snapshot.observations(prefix, negative=negative)
    return all(0 <= j < len(grades) and grades[j] >= cut for j in J)

def window(snapshots, prefix, a, cut, beta):
    assert beta > 0
    if len(snapshots) != beta:
        return False
    p, e, i, s = snapshots[0].poll
    return all(snap.poll == (p, e, i, s + offset)
               and verify(snap, qualification(snap, prefix, a, cut))
               for offset, snap in enumerate(snapshots))

def tail(k, a, p):
    return sum(F(comb(k, j)) * p**j * (1-p)**(k-j)
               for j in range(a, k+1))

def reject_snapshot(s):
    try:
        s.observations("0")
    except AssertionError:
        return
    raise AssertionError("accepted malformed sample")

def run():
    cases, cuts = 0, 0
    for grades in product((ZERO, F(1, 2), ONE), repeat=5):
        for a in range(1, 6):
            grade, J = score_and_select(grades, a)
            assert grade == semitopology_value(grades, a)
            assert len(set(J)) == a and min(grades[j] for j in J) == grade
            cases += 1
            for c in (F(1, 2), ONE):
                assert (grade >= c) == (sum(g >= c for g in grades) >= a)
                cuts += 1
    print(f"Exhaustive finite grade checks: {cases} frame/threshold cases; {cuts} cuts")

    # Missing slot is zero support but also zero explicit non-support.
    # Repeated A in positions 0 and 1 is legitimate, not two distinct authors.
    s = Snapshot(("observer", 7, "shard", 8), 1, ("A", "A", "B", "C", "D"),
                 ((0, "A", "01", ONE), (1, "A", "01", ONE),
                  (2, "B", "00", ONE), (3, "C", "1", ONE)))
    assert s.observations("0") == (ONE, ONE, ONE, ZERO, ZERO)
    assert s.observations("0", negative=True) == (ZERO, ZERO, ZERO, ONE, ZERO)
    w = qualification(s, "0", 3, ONE)
    assert verify(s, w) and w[-1] == (0, 1, 2)
    assert len({s.sample[j] for j in w[-1]}) == 2
    assert not qualification(s, "0", 2, ONE, negative=True)
    assert not verify(s, (*w[:-1], (0, 0, 2)))
    assert not verify(Snapshot(s.poll, 2, s.sample, s.replies), w)
    reject_snapshot(Snapshot(s.poll, 1, s.sample, s.replies + ((0, "A", "01", ONE),)))
    reject_snapshot(Snapshot(s.poll, 1, s.sample, s.replies + ((5, "A", "01", ONE),)))
    reject_snapshot(Snapshot(s.poll, 1, s.sample, s.replies + ((4, "A", "01", ONE),)))
    soft = Snapshot(s.poll, 1, ("A", "B", "C", "D", "E"),
                    tuple((j, u, "0", g) for j, (u, g) in enumerate(zip(
                        "ABCDE", (ONE, F(9, 10), F(7, 10), F(4, 10), ZERO)))))
    assert score_and_select(soft.observations("0"), 3)[0] == F(7, 10)
    assert qualification(soft, "0", 3, F(7, 10))
    assert not qualification(soft, "0", 3, F(3, 4))
    print("Verified cuts, attainment, missing/negative distinction, multiplicity and snapshot binding")

    def rep(poll, value="01"):
        return Snapshot(("observer", 7, "shard", poll), 1, ("X", "Y", "Z"),
                        tuple((j, u, value, ONE) for j, u in enumerate("XYZ")))
    assert window((rep(9), rep(10), rep(11)), "0", 2, ONE, 3)
    assert not window((rep(9), rep(11), rep(12)), "0", 2, ONE, 3)
    assert not window((rep(9), rep(10, "1"), rep(11)), "0", 2, ONE, 3)
    assert not window((rep(9), rep(10)), "0", 2, ONE, 3)
    print("Verified same-prefix consecutive-poll window; rejected gaps and incompatible support")

    u = tail(80, 72, F(2, 5))
    theta = u + tail(80, 72, F(3, 5)) + tail(80, 72, F(4, 5))
    M = 16 * 10**14
    risk = M * (u + theta**12)
    assert u < F(118, 100)*F(1, 10**20)
    assert theta < F(131, 10000)
    assert theta**12 < F(1, 10**22)
    assert risk < F(2, 10**5)
    print("Exact rational bounds (display approximated):")
    print(f"  escape={float(u):.12g}; false_support={float(theta):.12g}")
    print(f"  false_window={float(theta**12):.12g}; horizon_risk={float(risk):.12g}")
    print("All finite checks passed; no trace or compiler theorem established.")

if __name__ == "__main__":
    run()
