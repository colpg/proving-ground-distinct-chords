"""char54.py: the modulus 54. By the parity count a valid 13-note scale has one of two difference patterns:
  (b)  r(27) = 2, one even pair +-a with r = 2, every other r(t) = 3;
  (iv) r(27) = 4, one even pair +-a and one odd pair +-b with r = 2, every other r(t) = 3.
For a character chi_k(x) = exp(2 pi i k x / 54):  V_k = |chi_k(S)|^2 = sum_t r(t) chi_k(t)  (r(0) = 13).
Necessary conditions tested here, per order d of the character (values of chi_k(S) lie in Z[zeta_d], d | 54):
  1. V_k >= 0 for every k.
  2. P_d = product of V_k over the phi(d) characters of order d is the square of an integer n_d (n_d = norm of chi(S)).
  3. for every prime p not dividing d, the exponent of p in n_d is a multiple of the order of p modulo d
     (the residue degree of p in Q(zeta_d); for d = 2 the order is 1 and the condition is empty).
Exact arithmetic: V_k is expanded in the basis of zeta_54 powers with integer coefficients and P_d is computed as a
resultant-free product by exact polynomial arithmetic modulo the cyclotomic polynomial, then read off as an integer."""
import sys
from math import gcd, isqrt
from fractions import Fraction
M = 54
def cyclotomic(n):
    # integer coefficient list (low to high) of the n-th cyclotomic polynomial, by exact division
    def polydiv(a, b):
        a = a[:]; q = [0] * (len(a) - len(b) + 1)
        for i in range(len(a) - len(b), -1, -1):
            q[i] = a[i + len(b) - 1] // b[-1]
            for j, c in enumerate(b): a[i + j] -= q[i] * c
        assert not any(a); return q
    p = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0: p = polydiv(p, cyclotomic(d))
    return p
def reduce(poly, phi):
    poly = poly[:]
    for i in range(len(poly) - 1, len(phi) - 2, -1):
        c = poly[i]
        if c:
            for j, f in enumerate(phi): poly[i - len(phi) + 1 + j] -= c * f
    return poly[:len(phi) - 1] + [0] * max(0, len(phi) - 1 - len(poly))
def mul(a, b, phi):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): out[i + j] += x * y
    return reduce(out, phi)
def norm_product(r, d):
    """product over k of order d (k = (54/d) j, gcd(j, d) = 1) of V_k, exactly: V_k = sum_t r(t) z^(j t), z = zeta_d"""
    phi = cyclotomic(d); deg = len(phi) - 1; prod = [1] + [0] * (deg - 1)
    for j in range(1, d + 1):
        if gcd(j, d) != 1: continue
        v = [0] * d
        for t in range(M): v[(j * t * (M // d) * d // M) % d if False else (j * t) % d] += r[t]
        prod = mul(prod, reduce(v, phi), phi)
    assert not any(prod[1:]), "the product is not rational"
    return prod[0]
def order(p, d):
    k, x = 1, p % d
    while x != 1: x = x * p % d; k += 1
    return k
def test(r):
    import cmath
    for k in range(1, M):
        V = sum(r[t] * cmath.exp(2j * cmath.pi * k * t / M) for t in range(M)).real
        if V < -1e-9: return "V_%d = %.3f is negative" % (k, V)
    for d in (2, 3, 6, 9, 18, 27, 54):
        P = norm_product(r, d)
        if P < 0: return "order %d: product %d negative" % (d, P)
        n = isqrt(P)
        if n * n != P: return "order %d: product %d is not a square" % (d, P)
        if n == 0: continue
        x = n; p = 2
        while x > 1 and p * p <= x:
            if x % p == 0:
                e = 0
                while x % p == 0: x //= p; e += 1
                if d % p and e % order(p, d): return "order %d: norm %d has %d^%d, but %d has order %d modulo %d" % (d, n, p, e, p, order(p, d), d)
            p += 1
        if x > 1 and d % x and order(x, d) != 1: return "order %d: norm %d has the prime %d once, but %d has order %d modulo %d" % (d, n, x, x, order(x, d), d)
    return None
def pattern(r27, defs):
    r = [3] * M; r[0] = 13; r[27] = r27
    for t in defs: r[t] = 2; r[M - t] = 2
    assert sum(r) == 169, sum(r)
    return r
if __name__ == "__main__":
    # control: the autocorrelation of a real set must pass (any set passes conditions 1 to 3)
    import random
    random.seed(5)
    for _ in range(20):
        S = random.sample(range(M), 13); r = [sum(1 for x in S if (x + t) % M in S) for t in range(M)]
        assert test(r) is None, (S, test(r))
    print("control: 20 random 13-sets pass every test (as any real set must)")
    print("pattern (b): r(27) = 2, even pair a")
    for a in range(2, 27, 2): print("  a = %2d: %s" % (a, test(pattern(2, [a])) or "SURVIVES"))
    print("pattern (iv): r(27) = 4, even pair a, odd pair b")
    alive = []
    for a in range(2, 27, 2):
        for b in range(1, 27, 2):
            why = test(pattern(4, [a, b]))
            if why is None: alive.append((a, b))
    print("  pairs (a, b) that survive: %d of %d: %s" % (len(alive), 13 * 13, alive))
    # the same, one line per class of pairs under multiplication by a unit (which only permutes the characters)
    units = [u for u in range(1, M) if gcd(u, M) == 1]
    fold = lambda t: min(t % M, M - t % M)
    classes = {}
    for a in range(2, 27, 2):
        for b in range(1, 27, 2):
            classes.setdefault(min((fold(u * a), fold(u * b)) for u in units), []).append((a, b))
    print("  by class under multipliers (%d classes):" % len(classes))
    for rep in sorted(classes):
        print("    (a, b) = %-9s class of %2d pairs: %s" % (rep, len(classes[rep]), test(pattern(4, list(rep))) or "SURVIVES"))
