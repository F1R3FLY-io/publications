"""D HW: the Leibniz derivative of the high-watermark relay, summand by summand.

Model
  * rho combinators of draft 3 (presentation A), phase-one image with the
    binder flattened to constants (one instance per binder here, so this is exact).
  * Leibniz D: one atom demoted one step in the lattice order on kinds, or one
    name occurrence faulted.  Every summand is run in the context of the sender
    and classified by exhaustive exploration of its reduction graph.

Usage: python3 dhw.py [K] [N]     K unpackers, N sequence numbers (default 3 2)
"""
import sys
from collections import Counter

NIL_NAME = '@0'

# ---------------------------------------------------------------- terms
def proc(*atoms):
    c = Counter()
    for a in atoms:
        if isinstance(a, Counter):
            c.update(a)
        else:
            c[a] += 1
    return c

def freeze(c):
    return frozenset((a, n) for a, n in c.items() if n > 0)

def thaw(f):
    return Counter(dict(f))

def quote(p):
    """@p for a frozen process p, with @0 and @(*b) = b normalised."""
    if not p:
        return NIL_NAME
    items = list(p)
    if len(items) == 1 and items[0][1] == 1 and items[0][0][0] == 'drop':
        return items[0][0][1]
    return ('Q', p)

def opened(v):
    """The process *v."""
    if v == NIL_NAME:
        return Counter()
    if isinstance(v, tuple) and v[0] == 'Q':
        return thaw(v[1])
    return Counter({('drop', v): 1})

# ---------------------------------------------------------------- reduction
def react(cons, msg):
    """Right-hand side for a consumer meeting a message at its subject, or None."""
    k, v = cons[0], msg[2]
    if cons[1] != msg[1]:
        return None
    if k == 'd':  return proc(('m', cons[2], v), ('m', cons[3], v))
    if k == 'k':  return proc()
    if k == 'fw': return proc(('m', cons[2], v))
    if k == 'bl': return proc(('fw', v, cons[2]))
    if k == 'br': return proc(('fw', cons[2], v))
    if k == 's':  return proc(('fw', cons[2], cons[3]))
    if k == 'e':  return opened(v)
    return None

def steps(state):
    out = []
    atoms = list(state)
    for a in atoms:
        if a[0] == 'm':
            for b in atoms:
                if b[0] in ('d', 'k', 'fw', 'bl', 'br', 's', 'e'):
                    r = react(b, a)
                    if r is not None:
                        out.append((a, b, r))
        elif a[0] == 'q':
            for b in atoms:
                if b[0] == 'fw' and b[1] == a[1]:
                    out.append((a, b, proc(('m', b[2], quote(a[2])))))
    return out

def explore(init, watch, limit=400000):
    """All reachable (state, history) pairs.  history = the values emitted on
    `watch`, in order of emission.  Returns (histories, terminal histories, n, capped)."""
    start = (freeze(init), ())
    seen = {start}
    stack = [start]
    hist, term = set(), set()
    capped = False
    while stack:
        fs, h = stack.pop()
        hist.add(h)
        st = thaw(fs)
        nx = steps(st)
        if not nx:
            term.add(h)
            continue
        for a, b, r in nx:
            u = st.copy()
            u[a] -= 1
            u[b] -= 1
            u.update(r)
            h2 = h
            for x, n in r.items():
                if x[0] == 'm' and x[1] == watch:
                    h2 = h2 + (x[2],) * n
            key = (freeze(u), h2)
            if key not in seen:
                if len(seen) >= limit:
                    capped = True
                    continue
                seen.add(key)
                stack.append(key)
    return hist, term, len(seen), capped

# ---------------------------------------------------------------- the lattice order on kinds
HEIGHT = {'m': 1, 'bl': 2, 'br': 2, 's': 2, 'd': 3, 'e': 3, 'k': 3, 'q': 3, 'fw': 4}

def covers(a):
    """The kinds immediately below a's kind, with positional transfer of arguments."""
    k = a[0]
    if k == 'm':
        return [None]                                   # decays to nil
    if k in ('bl', 'br'):
        return [('m', a[1], a[2])]
    if k == 's':
        return [('m', a[1], a[2])]
    if k == 'd':
        return [('bl', a[1], a[2]), ('br', a[1], a[2]), ('s', a[1], a[2], a[3])]
    if k in ('e', 'k'):
        return [('bl', a[1], NIL_NAME), ('br', a[1], NIL_NAME), ('s', a[1], NIL_NAME, NIL_NAME)]
    if k == 'q':
        n = quote(a[2])
        return [('bl', a[1], n), ('br', a[1], n), ('s', a[1], n, NIL_NAME)]
    if k == 'fw':
        return [('q', a[1], freeze(proc(('drop', a[2]))))]
    return []

COPIES = True      # D makes copies: an atom of height h decays to h parallel products

def demote(a):
    """The summands of delta(a): (weight, description, Counter of atoms).
    With COPIES, delta(a) = (sum of the covers)^h for h the height of a's kind,
    expanded by distributivity: one summand per multiset of h products, with its
    multinomial coefficient.  Without, delta(a) = the sum of the covers."""
    from itertools import combinations_with_replacement
    from math import factorial
    cs = covers(a)
    if not cs:
        return []                                       # a drop is not an atom
    if cs == [None]:
        return [(1, 'nil', Counter())]
    h = HEIGHT[a[0]] if COPIES else 1
    out = []
    for combo in combinations_with_replacement(range(len(cs)), h):
        c = Counter(cs[i] for i in combo)
        w = factorial(h)
        for n in Counter(combo).values():
            w //= factorial(n)
        d = '.'.join(f"{cs[i][0]}" + (f"^{n}" if n > 1 else '') for i, n in sorted(Counter(combo).items()))
        out.append((w, d, c))
    return out

FRESH = 'xi'          # the generic name a faulted name occurrence becomes

def mutants(p, opaque=frozenset(), fresh=FRESH):
    """Single-point mutants of a process (a Counter): (class, description, mutant).
    Classes: 'kind' (lattice demotion of an atom), 'name' (fault inside a name
    occurrence).  Stores and quoted payloads are entered."""
    out = []
    for a, n in list(p.items()):
        base = p.copy()
        base[a] -= 1
        # demotion of the atom itself
        for w, tgt, alt in demote(a):
            u = base.copy()
            u.update(alt)
            out.append(('kind', f"{show(a)} -> {tgt}", +u))
        # faults in its arguments
        for i in range(1, len(a)):
            x = a[i]
            if a[0] == 'q' and i == 2:                                  # a stored process
                for cls, d, body in mutants(thaw(x), opaque, fresh):
                    b = list(a); b[i] = freeze(body)
                    u = base.copy(); u[tuple(b)] += 1
                    out.append((cls, f"in store of {show(a)}: {d}", +u))
            elif isinstance(x, tuple) and x[0] == 'Q':                  # a quoted payload
                for cls, d, body in mutants(thaw(x[1]), opaque, fresh):
                    b = list(a); b[i] = quote(freeze(body))
                    u = base.copy(); u[tuple(b)] += 1
                    out.append((cls, f"in payload of {show(a)}: {d}", +u))
            elif isinstance(x, str) and x != NIL_NAME and x not in opaque:
                b = list(a); b[i] = fresh
                u = base.copy(); u[tuple(b)] += 1
                out.append(('name', f"{show(a)} arg {i} ({x}) renamed", +u))
    return out

# ---------------------------------------------------------------- printing
def show_name(x):
    if isinstance(x, tuple) and x[0] == 'Q':
        return '@{' + show_proc(thaw(x[1])) + '}'
    return x

def show(a):
    if a[0] == 'drop':
        return '*' + show_name(a[1])
    args = []
    for i, x in enumerate(a[1:], 1):
        if a[0] == 'q' and i == 2:
            args.append('{' + show_proc(thaw(x)) + '}')
        else:
            args.append(show_name(x))
    return a[0] + '(' + ','.join(args) + ')'

def show_proc(p):
    return ' | '.join(sorted(show(a) + (f'^{n}' if n > 1 else '') for a, n in p.items() if n > 0))

# ---------------------------------------------------------------- HW and its image
def unpacker(j):
    """[[ for(y <- xs){ *y } ]]  (Def. 6.3, one (o4) occurrence)."""
    p0, p1, b, c, k = (f"{n}{j}" for n in ('up', 'uq', 'ub', 'uc', 'uk'))
    return proc(('d', 'xs', p0, p1), ('s', p0, b, c),
                ('q', b, freeze(proc(('e', k)))), ('e', c), ('fw', p1, k))

def stage(i):
    """[[ for(t <- tok_i){ for(d <- n_i){ xt!(*d) | for(a <- at){ tok_{i+1}!(Nil) } } } ]]
    The token passes only once the consumer has acknowledged on at = @(xt!(Nil))."""
    P0, P1, b, c, b2, c2 = (f"{n}{i}" for n in ('sp', 'sq', 'sb', 'sc', 'ab', 'ac'))
    ackgate = proc(('s', 'at', b2, c2),
                   ('q', b2, freeze(proc(('m', f"tok{i+1}", NIL_NAME)))), ('e', c2))
    inner = proc(('d', f"n{i}", P0, P1), ('s', P0, b, c),
                 ('q', b, freeze(ackgate)), ('e', c), ('fw', P1, 'xt'))
    B, C = f"SB{i}", f"SC{i}"
    return proc(('s', f"tok{i}", B, C), ('q', B, freeze(inner)), ('e', C))

def consumer(i):
    """[[ for(v <- xt){ at!(Nil) } ]]: take one item, acknowledge it."""
    b, c = f"qb{i}", f"qc{i}"
    return proc(('s', 'xt', b, c), ('q', b, freeze(proc(('m', 'at', NIL_NAME)))), ('e', c))

def receiver(N):
    return proc(*[consumer(i) for i in range(1, N + 1)])

def HW(K, N):
    return proc(*[unpacker(j) for j in range(1, K + 1)],
                *[stage(i) for i in range(1, N + 1)],
                ('m', 'tok1', NIL_NAME))

def packet(i):
    return ('m', 'xs', quote(freeze(proc(('m', f"n{i}", f"v{i}")))))

def sender(N):
    return proc(*[packet(i) for i in range(1, N + 1)])

def count_atoms(p):
    """(top-level, hereditary) atom counts by kind; payloads and stores entered."""
    top, her = Counter(), Counter()
    def walk(p, depth):
        for a, n in p.items():
            her[a[0]] += n
            if depth == 0:
                top[a[0]] += n
            if a[0] == 'q':
                walk(thaw(a[2]), depth + 1)
            for x in a[1:]:
                if isinstance(x, tuple) and x[0] == 'Q':
                    walk(thaw(x[1]), depth + 1)
    walk(p, 0)
    return top, her

# ---------------------------------------------------------------- classification
def classify(system, N):
    want = tuple(f"v{i}" for i in range(1, N + 1))
    hist, term, n, capped = explore(system, 'xt')
    safe = all(h == want[:len(h)] for h in hist)
    live = all(t == want for t in term)
    may = any(t == want for t in term)
    worst = None
    if not safe:
        worst = min((h for h in hist if h != want[:len(h)]), key=len)
    stuck = min((len(t) for t in term), default=0)
    return dict(safe=safe, live=live, may=may, states=n, capped=capped, witness=worst, least=stuck)

def label(r):
    if r['safe'] and r['live']: return 'intact'
    if r['safe'] and r['may']:  return 'safe, may stall'
    if r['safe']:               return 'safe, always stalls'
    return 'UNSAFE'

def main():
    global COPIES
    args = [x for x in sys.argv[1:] if not x.startswith('--')]
    if '--no-copies' in sys.argv:
        COPIES = False
    K = int(args[0]) if len(args) > 0 else 3
    N = int(args[1]) if len(args) > 1 else 2
    print("delta makes copies:", COPIES)
    hw, snd, rcv = HW(K, N), sender(N), receiver(N)
    top, her = count_atoms(hw)
    print(f"HW with K={K} unpackers, N={N} sequence numbers")
    print("  top-level atoms :", dict(top), "total", sum(top.values()))
    print("  hereditary atoms:", dict(her), "total", sum(her.values()))
    print("  total height (hereditary):", sum(HEIGHT[k] * n for k, n in her.items()))

    r = classify(snd + hw + rcv, N)
    print(f"\nS = P | HW | Q, no faults: {label(r)}  ({r['states']} states)")

    # the unprotected pair: messages straight onto the target channel
    raw = proc(*[('m', 'xt', f"v{i}") for i in range(1, N + 1)])
    print("unprotected P(x) | Q(x): both orders are available at once; a duplicate or a loss is observed directly")

    # ---- the adversary: loss and duplication of packets on xs
    print("\nAdversary on xs (words in loss and duplication), applied to S:")
    pk = [packet(i) for i in range(1, N + 1)]
    faults = []
    for i, m in enumerate(pk, 1):
        faults.append((f"lose packet {i}", {m: -1}))
        faults.append((f"duplicate packet {i}", {m: +1}))
    for i, m in enumerate(pk, 1):
        faults.append((f"duplicate packet {i} twice", {m: +2}))
    faults.append(("duplicate packet 1 and packet 2", {pk[0]: +1, pk[1]: +1}))
    faults.append(("duplicate packet 1, lose packet 2", {pk[0]: +1, pk[1]: -1}))
    for name, delta in faults:
        sysm = snd + hw + rcv
        for a, dn in delta.items():
            sysm[a] += dn
        r = classify(+sysm, N)
        print(f"  {name:36s} {label(r):22s} delivers at least {r['least']} of {N}   ({r['states']} states)")

    # ---- D HW: every summand, in the context of the sender
    print("\nD HW: single-point mutants of [[HW]], each run as P | HW' | Q")
    ms = mutants(hw)
    table = Counter()
    rows = []
    for cls, desc, m in ms:
        r = classify(snd + m + rcv, N)
        table[(cls, label(r))] += 1
        rows.append((cls, label(r), desc, r))
    for cls in ('kind', 'name'):
        tot = sum(n for (c, _), n in table.items() if c == cls)
        print(f"  class {cls}: {tot} summands")
        for lab in ('intact', 'safe, may stall', 'safe, always stalls', 'UNSAFE'):
            if table[(cls, lab)]:
                print(f"     {lab:22s} {table[(cls, lab)]}")
    print("\n  by kind demoted (class kind):")
    bykind = Counter()
    for cls, lab, desc, r in rows:
        if cls == 'kind':
            tail = desc.split(': ')[-1]
            src = tail.split('(')[0]
            dst = tail.split('-> ')[-1]
            where = 'store' if desc.startswith('in store') else 'top'
            bykind[(src, dst, where, lab)] += 1
    for key in sorted(bykind):
        print(f"     {key[0]:3s} -> {key[1]:3s} ({key[2]:5s})  {key[3]:22s} {bykind[key]}")
    print("\n  UNSAFE summands:")
    for cls, lab, desc, r in rows:
        if lab == 'UNSAFE':
            print(f"     [{cls}] {desc}   witness {r['witness']}")
    print("\n  intact summands:")
    for cls, lab, desc, r in rows:
        if lab == 'intact':
            print(f"     [{cls}] {desc}")
    if any(r['capped'] for *_ , r in rows):
        print("  WARNING: some explorations hit the state cap")

    # ---- D S: also the sender's atoms
    print("\nD P: single-point mutants of the sender, run as P' | HW | Q")
    t2 = Counter()
    for cls, desc, m in mutants(snd, opaque=frozenset(f"v{i}" for i in range(1, N + 1))):
        r = classify(m + hw + rcv, N)
        t2[(cls, label(r))] += 1
        print(f"     [{cls}] {desc:60s} {label(r)}")

if __name__ == '__main__':
    main()
