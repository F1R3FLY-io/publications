"""Finite safety check for the crash-only single-decree Paxos example.

No network, cryptography, persistence failures, liveness, or Byzantine behavior
are modeled. First promise reports are immutable, proposals are unique per
ballot, and acceptance masks record historical events.
"""
from collections import deque
from itertools import combinations

N, QUORUM = 3, 2
BALLOTS, VALUES = (1, 2), (0, 1)
# (promises, accepted, first reports, proposals, acceptance-history masks)
INITIAL = (
    (0,) * N,
    ((0, -1),) * N,
    ((None,) * N,) * len(BALLOTS),
    (-1,) * len(BALLOTS),
    (0,) * len(BALLOTS),
)


def replace(t, i, v):
    return t[:i] + (v,) + t[i + 1:]


def successors(state, broken_select=False):
    promises, accepted, reports, proposals, masks = state
    for ballot in BALLOTS:
        j = ballot - 1
        for i in range(N):
            if promises[i] < ballot:
                yield (
                    replace(promises, i, ballot),
                    accepted,
                    replace(reports, j, replace(reports[j], i, accepted[i])),
                    proposals, masks,
                )
        if proposals[j] < 0:
            for ids in combinations(range(N), QUORUM):
                snapshots = [reports[j][i] for i in ids]
                if any(x is None for x in snapshots):
                    continue
                prior_ballot, prior_value = max(snapshots)
                choices = VALUES if broken_select or not prior_ballot else (prior_value,)
                for value in choices:
                    yield (
                        promises, accepted, reports,
                        replace(proposals, j, value), masks,
                    )
        else:
            for i in range(N):
                if promises[i] <= ballot and not masks[j] & (1 << i):
                    yield (
                        replace(promises, i, ballot),
                        replace(accepted, i, (ballot, proposals[j])),
                        reports, proposals,
                        replace(masks, j, masks[j] | (1 << i)),
                    )


def check(*, broken_select=False):
    visited = {INITIAL}
    todo = deque([INITIAL])
    while todo:
        state = todo.popleft()
        chosen = {
            value for value, mask in zip(state[3], state[4])
            if mask.bit_count() >= QUORUM
        }
        if len(chosen) > 1:
            return len(visited), state
        for successor in successors(state, broken_select):
            if successor not in visited:
                visited.add(successor)
                todo.append(successor)
    return len(visited), None


if __name__ == "__main__":
    count, bad = check()
    assert bad is None, bad
    print(f"Correct model: {count} reachable states; no conflicting certificates.")
    count, bad = check(broken_select=True)
    assert bad is not None, "Negative control failed to expose a safety violation"
    print(f"Broken maximal-prior selection: conflicting certificates found "
          f"after discovering {count} states.")
    print("Counterexample state:", bad)
