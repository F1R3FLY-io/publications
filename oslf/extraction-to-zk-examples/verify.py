#!/usr/bin/env python3
"""Reference evaluator for the verdicts claimed in 'From Extraction to Zero Knowledge'.

This models the labelled transition systems of the four theories directly. It is NOT the
OSLF checker (no implementation exists yet); it checks the hand evaluations in the note.
Collections: Set (existence), Bag (count >= n), Dist (normalised weight >= q).
"""
from fractions import Fraction as F
from itertools import product

# ---------- generic formula evaluation ----------
# formulae: ('T',) | ('not',f) | ('and',f,g) | ('or',f,g) | ('pat',pred) | ('dia',label,f[,thr])
def sat(lts, coll, t, f):
    k = f[0]
    if k == 'T': return True
    if k == 'not': return not sat(lts, coll, t, f[1])
    if k == 'and': return sat(lts, coll, t, f[1]) and sat(lts, coll, t, f[2])
    if k == 'or': return sat(lts, coll, t, f[1]) or sat(lts, coll, t, f[2])
    if k == 'pat': return f[1](t)
    if k == 'dia':
        ders = lts(t, f[1])                     # list of (target, weight)
        thr = f[3] if len(f) > 3 else None
        good = [(s, w) for (s, w) in ders if sat(lts, coll, s, f[2])]
        if thr is None: return len(good) > 0
        if coll == 'Set': raise ValueError('threshold with Set is a lowering error')
        if coll == 'Bag': return len(good) >= thr
        if coll == 'Dist':
            tot = sum(w for _, w in ders)
            return tot != 0 and F(sum(w for _, w in good), tot) >= thr
    raise ValueError(f)

def reach(lts, labels, roots):
    seen, todo = set(roots), list(roots)
    while todo:
        t = todo.pop()
        for l in labels:
            for s, _ in lts(t, l):
                if s not in seen: seen.add(s); todo.append(s)
    return seen

def bisim_classes(lts, labels, states):
    part = {s: 0 for s in states}
    while True:
        sig = {s: (part[s], frozenset((l, part[x]) for l in labels for x, _ in lts(s, l))) for s in states}
        ids = {}; new = {s: ids.setdefault(sig[s], len(ids)) for s in states}
        if len(set(new.values())) == len(set(part.values())): return new
        part = new

def traces(lts, labels, t, depth):
    out = {()}
    if depth == 0: return out
    for l in labels:
        for s, _ in lts(t, l):
            out |= {(l,) + tr for tr in traces(lts, labels, s, depth - 1)}
    return out

ok = True
def claim(name, got, want):
    global ok
    flag = 'ok ' if got == want else 'FAIL'
    if got != want: ok = False
    print(f'  [{flag}] {name}: {got}')

# ---------- Theory Locks (examples 1 and 2) ----------
OPENS = {('k1', 'l1'), ('k2', 'l1'), ('k3', 'l2')}
def locks(t, l):
    if t in ('k1', 'k2', 'k3') and l[0] == 'try':            # <try [] L>
        return [('opened', 1)] if (t, l[1]) in OPENS else []
    if t[0] == 'pack' and l[0] == 'use':                     # <use [] L>
        return [(('try', t[1], l[1]), 1)]
    if t[0] == 'try' and l == 'tau':
        return [('opened', 1)] if (t[1], t[2]) in OPENS else []
    return []
LL = ['tau', ('try', 'l1'), ('try', 'l2'), ('use', 'l1'), ('use', 'l2')]
opened = ('pat', lambda t: t == 'opened')
print('Locks')
valid = ('dia', ('use', 'l1'), ('dia', 'tau', opened))
for k, want in (('k1', True), ('k2', True), ('k3', False)):
    claim(f'pack {k} |= <use [] l1><> opened', sat(locks, 'Set', ('pack', k), valid), want)
keyok = ('dia', ('try', 'l1'), opened)
claim('k2 |= <try [] l1> opened', sat(locks, 'Set', 'k2', keyok), True)
S = reach(locks, LL, ['k1', 'k2', 'k3', ('pack', 'k1'), ('pack', 'k2'), ('pack', 'k3')])
c = bisim_classes(locks, LL, S)
claim('pack k1 ~ pack k2 (behavioural labels only)', c[('pack', 'k1')] == c[('pack', 'k2')], True)
claim('pack k1 ~ pack k3', c[('pack', 'k1')] == c[('pack', 'k3')], False)
claim('k1 ~ k2', c['k1'] == c['k2'], True)

# ---------- Theory Proc (example 3) ----------
# a term is a sorted tuple of (action, term) summands; Nil is ()
def pre(a, p): return ((a, p),)
def plus(*ps): return tuple(sorted(x for p in ps for x in p))
def proc(t, l):                                              # label ('push', a) is <[a] _>
    return [(p, 1) for (a, p) in t if l == ('push', a)]
PL = [('push', x) for x in 'abc']
a_, b_, c_ = ('push', 'a'), ('push', 'b'), ('push', 'c')
T = ('T',)
t1 = pre('a', plus(pre('b', ()), pre('c', ())))
t2 = plus(pre('a', pre('b', ())), pre('a', pre('c', ())))
t3 = plus(pre('a', ()), pre('a', ()))
t4 = plus(pre('a', pre('b', ())), pre('a', ()))
t5 = pre('a', pre('b', ()))
tr_b = ('dia', a_, ('dia', b_, T)); tr_c = ('dia', a_, ('dia', c_, T))
br = ('dia', a_, ('and', ('dia', b_, T), ('dia', c_, T)))
neg = ('dia', a_, ('not', ('dia', b_, T)))
print('Proc')
for n, t, w in (('t1', t1, (True, True, True)), ('t2', t2, (True, True, False))):
    claim(f'{n}: trace-b, trace-c, branching', (sat(proc, 'Set', t, tr_b), sat(proc, 'Set', t, tr_c), sat(proc, 'Set', t, br)), w)
claim('t1, t2 trace equivalent', traces(proc, PL, t1, 3) == traces(proc, PL, t2, 3), True)
claim('Bag: a.0+a.0 |= <[a][];2> true', sat(proc, 'Bag', t3, ('dia', a_, T, 2)), True)
claim('Bag: a.0 |= <[a][];2> true', sat(proc, 'Bag', pre('a', ()), ('dia', a_, T, 2)), False)
claim('Set: a.0+a.0 ~ a.0', (lambda cl: cl[t3] == cl[pre('a', ())])(bisim_classes(proc, PL, reach(proc, PL, [t3, pre('a', ())]))), True)
claim('t4 |= <[a][]> not <[b][]> true', sat(proc, 'Set', t4, neg), True)
claim('t5 |= <[a][]> not <[b][]> true', sat(proc, 'Set', t5, neg), False)

# ---------- Theory Sigma (examples 4, 5, 7) ----------
def sigma(weights, nonces=('r1', 'r2')):
    def lts(t, l):
        out = []
        if l == 'tau':
            if t[0] == 'prover': out += [(('com', t[1], r), weights[r]) for r in nonces]
            if t[0] == 'cheater': out += [(('bluff', r, c), 1) for r in ('r1', 'r2') for c in ('c0', 'c1')]
            if t[0] == 'sim': out += [(('simc', r), 1) for r in ('r1', 'r2')]
            if t[0] == 'simc': out += [(('acc', t[1], c), 1) for c in ('c0', 'c1')]
            if t[0] == 'run':
                out += [(('run', s), w) for s, w in lts(t[1], 'tau')]               # Ctx
                if t[1][0] == 'com': out += [(('acc', t[1][2], c), 1) for c in ('c0', 'c1')]  # Chal0, Chal1
                if t[1][0] == 'bluff': out += [(('acc', t[1][1], t[1][2]), 1), (('rej',), 1)]  # ChalB, RejB
        elif l == 'run':                                     # <run []>, schema of Chal0/Chal1
            if t[0] == 'com': out += [(('acc', t[2], c), 1) for c in ('c0', 'c1')]
            if t[0] == 'bluff': out += [(('acc', t[1], t[2]), 1), (('rej',), 1)]
        elif l[0] == 'ask':
            if t[0] == 'com': out.append((('acc', t[2], l[1]), 1))
            if t[0] == 'bluff' and t[2] == l[1]: out.append((('acc', t[1], l[1]), 1))
        return out
    return lts
SL = ['tau', 'run', ('ask', 'c0'), ('ask', 'c1')]
uni = sigma({'r1': 1, 'r2': 1})
h, ch = ('prover', 'w1'), ('cheater',)
ask0, ask1 = ('ask', 'c0'), ('ask', 'c1')
phiV = ('dia', 'tau', ('dia', ask0, T))
phiE = ('dia', 'tau', ('and', ('dia', ask0, T), ('dia', ask1, T)))
refuse = ('dia', 'tau', ('not', ('dia', ask0, T)))
print('Sigma')
claim('honest, cheater |= phi_V', (sat(uni, 'Set', h, phiV), sat(uni, 'Set', ch, phiV)), (True, True))
claim('honest, cheater trace equivalent', traces(uni, SL, h, 3) == traces(uni, SL, ch, 3), True)
claim('honest, cheater |= phi_E', (sat(uni, 'Set', h, phiE), sat(uni, 'Set', ch, phiE)), (True, False))
claim('honest, cheater |= <> not <ask c0 []> true', (sat(uni, 'Set', h, refuse), sat(uni, 'Set', ch, refuse)), (False, True))
for q, want in ((F(1), (True, False)), (F(1, 2), (True, True))):
    f = ('dia', 'tau', ('dia', ask0, T), q)
    claim(f'Dist: honest, cheater |= <;{q}><ask c0 []> true', (sat(uni, 'Dist', h, f), sat(uni, 'Dist', ch, f)), want)
isacc = ('pat', lambda t: t[0] == 'acc')
for q, want in ((F(1), (True, False)), (F(1, 2), (True, True))):
    f = ('dia', 'tau', ('dia', 'tau', isacc, q), F(1))
    claim(f'Dist: run(prover), run(cheater) accepted with probability >= {q}', (sat(uni, 'Dist', ('run', h), f), sat(uni, 'Dist', ('run', ch), f)), want)
real1, real2, sim = ('run', ('prover', 'w1')), ('run', ('prover', 'w2')), ('sim',)
S = reach(uni, SL, [real1, real2, sim]); cl = bisim_classes(uni, SL, S)
claim('run(prover w1) ~ sim', cl[real1] == cl[sim], True)
claim('run(prover w1) ~ run(prover w2)', cl[real1] == cl[real2], True)
S2 = reach(uni, SL, [h, ('prover', 'w2'), ch]); cl2 = bisim_classes(uni, SL, S2)
claim('prover w1 ~ prover w2', cl2[h] == cl2[('prover', 'w2')], True)
claim('prover w1 ~ cheater', cl2[h] == cl2[ch], False)
acc10 = ('pat', lambda t: t == ('acc', 'r1', 'c0'))
leak = ('dia', 'tau', ('dia', 'tau', acc10, F(1, 2)), F(3, 4))
bias = sigma({'r1': 3, 'r2': 1})
claim('Dist uniform: real, sim |= <;3/4><;1/2> acc r1 c0', (sat(uni, 'Dist', real1, leak), sat(uni, 'Dist', sim, leak)), (False, False))
claim('Dist biased:  real, sim |= <;3/4><;1/2> acc r1 c0', (sat(bias, 'Dist', real1, leak), sat(bias, 'Dist', sim, leak)), (True, False))
# example 5: restart as rewind
def collision(weights):
    tot = sum(weights.values()); return sum(F(w, tot) ** 2 for w in weights.values())
claim('collision probability, two uniform nonces', collision({'r1': 1, 'r2': 1}), F(1, 2))
claim('collision probability, one nonce (deterministic)', collision({'r1': 1}), F(1))
det = sigma({'r1': 1}, nonces=('r1',))
both = ('and', ('dia', 'tau', ('dia', ask0, ('pat', lambda t: t == ('acc', 'r1', 'c0')))),
               ('dia', 'tau', ('dia', ask1, ('pat', lambda t: t == ('acc', 'r1', 'c1')))))
claim('deterministic prover: top-level conjunction, same commitment', sat(det, 'Set', h, both), True)
claim('deterministic prover: every tau-successor answers both', all(sat(det, 'Set', s, ('and', ('dia', ask0, T), ('dia', ask1, T))) for s, _ in det(h, 'tau')), True)

# ---------- Example 6: toy arithmetic ----------
n, G, w = 23, 5, 7
X = (w * G) % n
print('Arithmetic (n=23, G=5, w=7)')
claim('X', X, 12)
for r in (3, 11, 19):
    a = (r * G) % n; z0 = (r + 4 * w) % n; z1 = (r + 5 * w) % n
    claim(f'r={r}: verifier accepts c=4', (z0 * G) % n == (a + 4 * X) % n, True)
    claim(f'r={r}: extractor output', (z1 - z0 + n) % n, w)
print('ALL CLAIMS HOLD' if ok else 'SOME CLAIM FAILED')
