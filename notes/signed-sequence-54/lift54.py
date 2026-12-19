"""lift54.py: finish modulus 54 from the signed sequences.
A scale S modulo 54 with 8 even and 5 odd notes gives D on Z_27: D(i) = [even one of i, i+27 in S] - [odd one in S].
Lemma (checked here on random sets): the autocorrelation of D at j is r(even one of j, j+27) - r(odd one of j, j+27).
S is recovered from D and the set of classes that hold both their notes, so every candidate can be listed and tested with the
goal's own predicate (a transcription of DistinctChords.valid)."""
import sys, random
from itertools import combinations
M = 54
def sources(m, s, t): return [x for x in s if (x + t) % m in s]
def allowed(m, s, t):
    a = sources(m, s, t)
    return len(a) < 4 or (len(a) == 4 and all((x + t) % m in a for x in a))
def valid(n, m, s): return m > 0 and len(s) == n and all(x < m for x in s) and len(set(s)) == len(s) and all(t == 0 or allowed(m, s, t) for t in range(m))
even_of = lambda i: i if i % 2 == 0 else i + 27          # i in 0..26: the even one of i, i + 27
odd_of = lambda i: i + 27 if i % 2 == 0 else i
def D_of(S): return [(even_of(i) in S) - (odd_of(i) in S) for i in range(27)]
def r_of(S, t): return sum(1 for x in S if (x + t) % M in S)
random.seed(54)
for _ in range(2000):                                     # the lemma, on random 13-sets
    S = set(random.sample(range(M), 13)); D = D_of(S)
    for j in range(1, 27):
        assert sum(D[i] * D[(i + j) % 27] for i in range(27)) == r_of(S, even_of(j)) - r_of(S, odd_of(j))
    assert sum(d * d for d in D) == 13 - r_of(S, 27)
print("lemma holds on 2,000 random 13-sets (26 shifts each), and the peak is 13 - r(27)")
cands = tested = good = 0
for l in open("signed_6_3.txt"):
    C = [int(t) for t in l.split("C(1..13):")[1].split()]
    if (C.count(-1), C.count(1)) not in ((1, 1), (0, 0)): continue
    plus = [int(t) for t in l.split("plus:")[1].split("|")[0].split()]; minus = [int(t) for t in l.split("minus:")[1].split("|")[0].split()]
    zero = [i for i in range(27) if i not in plus and i not in minus]; cands += 1
    for both in combinations(zero, 2):
        S = sorted([even_of(i) for i in plus] + [odd_of(i) for i in minus] + [x for i in both for x in (i, i + 27)])
        assert len(S) == 13 and D_of(set(S)) == [1 if i in plus else -1 if i in minus else 0 for i in range(27)]
        tested += 1; good += valid(13, M, S)
print("signed sequences with the needed autocorrelation: %d; scales rebuilt from them (two classes holding both notes, every choice): %d; valid: %d" % (cands, tested, good))
# the test must be able to pass: plant a set that the predicate accepts at a modulus where one exists
REF = [0, 1, 2, 4, 8, 9, 13, 19, 21, 24, 31, 34, 40]; assert valid(13, 56, REF) and not valid(13, 54, [x for x in REF])
print("control: the predicate accepts the known scale at 56 and refuses the same notes at 54")
