"""filt27.py FILE NEG POS: count the sequences listed by signed27 by the number of -1 pairs and +1 pairs in their
autocorrelation, and show those with exactly NEG pairs at -1 and POS pairs at +1 (or, with --orzero, none at all)."""
import sys
from collections import Counter
path, neg, pos = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); c = Counter(); keep = []
for l in open(path):
    C = [int(t) for t in l.split("C(1..13):")[1].split()]; k = (C.count(-1), C.count(1)); c[k] += 1
    if k == (neg, pos) or ("--orzero" in sys.argv and k == (0, 0)): keep.append(l.strip())
print(path, "| sequences by (pairs at -1, pairs at +1):", dict(sorted(c.items())) or "none listed")
print("  wanted (%d, %d)%s: %d" % (neg, pos, " or (0, 0)" if "--orzero" in sys.argv else "", len(keep)))
for l in keep[:8]: print("   ", l)
