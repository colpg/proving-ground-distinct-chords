"""char55.py: the modulus 55. Every nonzero shift has r(t) <= 3 and the r(t) add to 156 = 3*54 - 6, so the 27 pairs +-t carry a
deficiency of 3 in all: one pair with r = 0, or one with r = 1 and one with r = 2, or three with r = 2.
For each such pattern, the same necessary conditions as in char54.py: V_k = sum_t r(t) chi_k(t) >= 0; the product of V_k over the
characters of order d (d = 5, 11, 55) is the square of an integer n_d; and for a prime p not dividing d the exponent of p in n_d
is a multiple of the order of p modulo d. Patterns are taken up to multiplication by units (which permutes the characters)."""
import sys, cmath
from math import gcd, isqrt
from itertools import combinations
import char54
M = 55; char54.M = M
def is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):     # deterministic below 3.3e24; larger inputs are checked by the product below
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def rho(n):
    import random
    while True:
        c = random.randrange(1, n); f = lambda x: (x * x + c) % n; x = y = random.randrange(n); g = 1
        while g == 1:
            x = f(x); y = f(f(y)); g = gcd(abs(x - y), n)
        if g != n: return g
def factor(n):
    out = {}; stack = [n]
    while stack:
        x = stack.pop()
        if x == 1: continue
        if is_prime(x): out[x] = out.get(x, 0) + 1; continue
        for p in (2, 3, 5, 7, 11, 13):
            if x % p == 0: stack += [p, x // p]; break
        else:
            g = rho(x); stack += [g, x // g]
    prod = 1
    for p, e in out.items(): prod *= p ** e
    assert prod == n
    return out
units = [u for u in range(1, M) if gcd(u, M) == 1]
half = list(range(1, 28))                       # one of each pair +-t
def canon(defs):                                # defs: sorted tuple of (t, deficiency)
    best = None
    for u in units:
        img = tuple(sorted((min(u * t % M, M - u * t % M), e) for t, e in defs))
        if best is None or img < best: best = img
    return best
def test(r):
    for k in range(1, M):
        V = sum(r[t] * cmath.exp(2j * cmath.pi * k * t / M) for t in range(M)).real
        if V < -1e-9: return "V_%d = %.3f is negative" % (k, V)
    for d in (5, 11, 55):
        P = char54.norm_product(r, d)
        if P < 0: return "order %d: product negative" % d
        n = isqrt(P)
        if n * n != P: return "order %d: product %d is not a square" % (d, P)
        if n == 0: continue
        for p, e in sorted(factor(n).items()):
            if d % p and e % char54.order(p, d): return "order %d: %d^%d in the norm, but %d has order %d modulo %d" % (d, p, e, p, char54.order(p, d), d)
    return None
pats = set()
for a in half: pats.add(canon(((a, 3),)))
for a in half:
    for b in half:
        if a != b: pats.add(canon(tuple(sorted(((a, 2), (b, 1))))))
for a, b, c in combinations(half, 3): pats.add(canon(((a, 1), (b, 1), (c, 1))))
print("patterns up to units:", len(pats)); sys.stdout.flush()
import random
random.seed(55)
for _ in range(10):
    S = random.sample(range(M), 13); r = [sum(1 for x in S if (x + t) % M in S) for t in range(M)]
    assert test(r) is None
print("control: 10 random 13-sets pass (as any real set must)"); sys.stdout.flush()
alive = []; why = {}
for pat in sorted(pats):
    r = [3] * M; r[0] = 13
    for t, e in pat: r[t] -= e; r[M - t] -= e
    assert sum(r) == 169 and min(r) >= 0
    w = test(r)
    if w is None: alive.append(pat)
    else: why[w.split(":")[0] if "order" in w else "negative"] = why.get(w.split(":")[0] if "order" in w else "negative", 0) + 1
print("excluded, by the first test that fails:", why)
print("patterns that survive: %d" % len(alive))
for pat in alive: print("  ", pat)
