"""ctl27.py: controls for the enumeration by signed27.c, on BOTH listings (six +1 and three -1; seven +1 and four -1).
(1) The number of sequences the program says it tried (read from the saved stderr, signed_P_Q.err) is the binomial count.
(2) The autocorrelations the program printed equal a plain recomputation, for every listed sequence.
(3) Sequences found by an independent random search (entries placed at random, autocorrelation computed here) with every
off-peak value in {-1, 0, 1} are all present in the program's list: the list misses none of those."""
import random, re
from math import comb
def auto(plus, minus):
    D = [0] * 27
    for i in plus: D[i] = 1
    for i in minus: D[i] = -1
    return [sum(D[i] * D[(i + j) % 27] for i in range(27)) for j in range(1, 14)]
for P, Q, want in ((6, 3, 300), (7, 4, 100)):
    said = int(re.search(r": (\d+) sequences tried, (\d+) with", open("signed_%d_%d.err" % (P, Q)).read()).group(1))
    binom = comb(26, Q - 1) * comb(27 - Q, P)                      # entry 0 is -1; choose the other minus entries, then the plus entries
    assert said == binom, (said, binom)
    listed = {}
    for l in open("signed_%d_%d.txt" % (P, Q)):
        plus = tuple(int(t) for t in l.split("plus:")[1].split("|")[0].split()); minus = tuple(int(t) for t in l.split("minus:")[1].split("|")[0].split())
        assert len(plus) == P and len(minus) == Q and minus[0] == 0
        listed[(plus, minus)] = [int(t) for t in l.split("C(1..13):")[1].split()]
    bad = sum(1 for (p, m), C in listed.items() if auto(p, m) != C)
    assert bad == 0
    random.seed(27 + P); found = hit = tries = 0
    while found < want:
        tries += 1
        rest = random.sample(range(1, 27), P + Q - 1); minus = tuple(sorted([0] + rest[:Q - 1])); plus = tuple(sorted(rest[Q - 1:]))
        if all(abs(c) <= 1 for c in auto(plus, minus)): found += 1; hit += (plus, minus) in listed
    assert hit == found
    print("%d plus, %d minus: tried %s = C(26,%d)*C(%d,%d), as the program reported | listed %d, autocorrelation recomputed here differs on %d | "
          "independent random search: %d sequences with every off-peak value in {-1,0,1} (from %d random tries), in the list: %d" % (
              P, Q, format(said, ","), Q - 1, 27 - Q, P, len(listed), bad, found, tries, hit))
