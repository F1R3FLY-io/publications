"""Randomised check of the weighted one-step fast path (Section 10).

Round-1 votes: correct validators vote once; Byzantine validators may show
different votes to different observers. A view is any set of voters of
weight >= W - f. Fast decide v on a view if v-weight > (W+3f)/2.
Adopt = weighted majority over the view (equivocators seen twice dropped).
Checks:
  A  two fast decisions never differ;
  B  if some correct observer fast-decides v, every correct observer's
     estimate on every admissible view is v.
"""
import itertools
import random


def run(trials=200000, seed=1):
    rng = random.Random(seed)
    bad = 0
    fast_events = 0
    for _ in range(trials):
        n = rng.randint(4, 9)
        w = [rng.randint(1, 4) for _ in range(n)]
        W = sum(w)
        order = list(range(n))
        rng.shuffle(order)
        byz, fw = [], 0
        cap = rng.randint(0, W // 4)
        for i in order:
            if fw + w[i] <= cap:
                byz.append(i)
                fw += w[i]
        f = fw + rng.randint(0, 2)
        if 5 * f >= W and rng.random() < 0.7:
            continue
        vals = [0, 1, 2]
        vote = {i: rng.choice(vals) for i in range(n) if i not in byz}

        def view_for():
            members = [i for i in range(n) if rng.random() < 0.85]
            while sum(w[i] for i in members) < W - f:
                members = list(range(n))
            seen = {}
            for i in members:
                seen[i] = vote[i] if i in vote else rng.choice(vals)
            return seen

        def weight_of(seen, v):
            return sum(w[i] for i, x in seen.items() if x == v)

        decided = set()
        views = [view_for() for _ in range(8)]
        for s in views:
            for v in vals:
                if 2 * weight_of(s, v) > W + 3 * f:
                    decided.add(v)
        if not decided:
            continue
        fast_events += 1
        if len(decided) > 1:
            bad += 1
            print("A violated", w, byz, f, vote)
            continue
        (v,) = decided
        for s in views + [view_for() for _ in range(8)]:
            sup = weight_of(s, v)
            opp = sum(w[i] for i, x in s.items() if x != v)
            if not sup > opp:
                bad += 1
                print("B violated", w, byz, f, vote, s)
                break
    print(f"trials={trials} fast-decision instances={fast_events} violations={bad}")


def thresholds():
    for f in range(1, 4):
        weak = min(W for W in range(1, 50) if W - f > (W + 3 * f) / 2)
        strong = min(W for W in range(1, 50) if W - 2 * f > (W + 3 * f) / 2)
        good = min(W for W in range(1, 50) if W > (W + 3 * f) / 2)
        print(f"f={f}: some fast decision needs W>{weak-1}, "
              f"robust fast path W>{strong-1}, good case W>{good-1}")


if __name__ == "__main__":
    run()
    thresholds()
