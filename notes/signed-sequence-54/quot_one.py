# pattern one at modulus 54, seen through class counts: T on Z_27 has autocorrelation 15 at 0, 5 at +-a, 6 elsewhere.
# For each even a, list the quotients Z_3 and Z_9 on which NO vector of non-negative class counts (sum 13) has the summed autocorrelation.
from itertools import product
def vectors(d, N):
    out = []; n = [0] * d
    def dfs(i, left, sq):
        if i == d:
            if left == 0 and sq == N[0] and all(sum(n[k] * n[(k + j) % d] for k in range(d)) == N[j] for j in range(1, d)): out.append(tuple(n))
            return
        for v in range(left + 1):
            if sq + v * v > N[0]: break
            n[i] = v; dfs(i + 1, left - v, sq + v * v)
        n[i] = 0
    dfs(0, 13, 0); return out
for a in range(2, 27, 2):
    A = [6] * 27; A[0] = 15; A[a % 27] = 5; A[(-a) % 27] = 5
    assert sum(A) == 169
    res = []
    for d in (3, 9):
        N = [sum(A[j] for j in range(27) if j % d == c) for c in range(d)]
        v = vectors(d, N); res.append("Z_%d: N=%s, %d vectors" % (d, N if d == 3 else N[:5], len(v)))
    print("a = %2d | %s" % (a, " | ".join(res)))
print("x^2+xy+y^2 = 10 solutions with |x|,|y| <= 13:", [(x, y) for x in range(-13, 14) for y in range(-13, 14) if x * x + x * y + y * y == 10])
