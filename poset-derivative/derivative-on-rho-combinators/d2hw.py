"""Second-order summands of D HW: a random sample of double faults, classified."""
import sys, random
from multiprocessing import Pool
import dhw
from dhw import *
if '--no-copies' in sys.argv:
    dhw.COPIES = False          # the variant without the multiplier
sys.argv = [a for a in sys.argv if not a.startswith('--')]
K, N, SAMPLE, SEED = 3, 2, int(sys.argv[1]), int(sys.argv[2])
# 'generic': the two faults yield distinct fresh names; 'coincident': the same one
MODE = sys.argv[3] if len(sys.argv) > 3 else 'generic'
F2 = 'xi2' if MODE == 'generic' else 'xi'
hw, snd, rcv = HW(K, N), sender(N), receiver(N)
def job(args):
    d1, d2, fm = args
    r = classify(snd + thaw(fm) + rcv, N)
    return (label(r), d1, d2, r['witness'])
if __name__ == '__main__':
    rnd = random.Random(SEED)
    first = mutants(hw)
    total = 0; seen = set(); work = []
    sizes = [len(mutants(m, fresh=F2)) for _, _, m in first]
    total = sum(sizes)
    while len(work) < SAMPLE:
        c1, d1, m1 = rnd.choice(first)
        c2, d2, m2 = rnd.choice(mutants(m1, fresh=F2))
        f = freeze(m2)
        if f in seen: continue
        seen.add(f); work.append((d1, d2, f))
    tab = Counter(); bad = []
    with Pool(2) as p:
        for lab, d1, d2, w in p.imap_unordered(job, work, chunksize=8):
            tab[lab] += 1
            if lab == 'UNSAFE': bad.append((d1, d2, w))
    print(f"copies {dhw.COPIES}, mode {MODE}: ordered double faults in D^2 HW: {total}; sampled {SAMPLE} distinct")
    for k, v in tab.items(): print(f"  {k:22s} {v}")
    for b in bad[:20]: print("  UNSAFE:", b)
