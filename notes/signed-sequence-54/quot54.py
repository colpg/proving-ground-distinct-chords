"""quot54.py: for the difference patterns at modulus 54 that survive the norm tests, list the class-count vectors on the quotients
Z_d (d | 54): non-negative integers n_0..n_{d-1} with sum 13 whose cyclic autocorrelation is the pattern's, summed over each class:
sum_i n_i n_{i+j} = sum over t = j mod d of r(t). Plain depth-first search with the partial sums as the only pruning."""
import sys
from char54 import pattern, M
def vectors(r, d, cap):
    N = [sum(r[t] for t in range(M) if t % d == j) for j in range(d)]
    out = []; n = [0] * d
    def dfs(i, left):
        if i == d:
            if left == 0 and all(sum(n[k] * n[(k + j) % d] for k in range(d)) == N[j] for j in range(d)): out.append(tuple(n))
            return
        for v in range(min(cap, left), -1, -1):
            n[i] = v
            # partial check: the products among the first i+1 entries cannot already exceed the target
            if sum(n[k] * n[k] for k in range(i + 1)) <= N[0] and (d - i - 1) * cap >= left - v: dfs(i + 1, left - v)
        n[i] = 0
    dfs(0, 13)
    return N, out
for name, r27, defs in (("(a, b) = (12, 3)", 4, [12, 3]), ("(a, b) = (18, 9)", 4, [18, 9])):
    r = pattern(r27, defs)
    for d, cap in ((2, 13), (3, 13), (6, 9), (9, 6)):
        N, vs = vectors(r, d, cap)
        classes = {min(tuple(v[(i * u + s) % d] for i in range(d)) for u in range(1, d) if __import__("math").gcd(u, d) == 1 for s in range(d)) for v in vs}
        print(flush=True, end="") or print("%s  quotient Z_%-2d  autocorrelation %s : %d vectors, %d up to shifts and multipliers%s" % (name, d, N if d <= 9 else "...", len(vs), len(classes), (": " + str(sorted(classes)[:4])) if 0 < len(classes) <= 4 else ""))
