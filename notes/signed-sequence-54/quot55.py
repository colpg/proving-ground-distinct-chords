"""quot55.py: for each difference pattern at modulus 55 that survives the norm tests, do class-count vectors exist on Z_5 and
on Z_11? (non-negative integers with sum 13 whose cyclic autocorrelation is the pattern's, summed over each class)"""
import sys, io, contextlib
import char54
char54.M = 55
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    import char55
M = 55
alive = [eval(l.strip()) for l in buf.getvalue().split("patterns that survive")[1].split("\n")[1:] if l.strip().startswith("((")]
print("patterns surviving the norm tests:", len(alive)); sys.stdout.flush()
def vectors(r, d, cap):
    N = [sum(r[t] for t in range(M) if t % d == j) for j in range(d)]
    out = []; n = [0] * d
    def dfs(i, left, sq):
        if i == d:
            if left == 0 and sq == N[0] and all(sum(n[k] * n[(k + j) % d] for k in range(d)) == N[j] for j in range(1, d // 2 + 1)): out.append(tuple(n))
            return
        for v in range(min(cap, left), -1, -1):
            if sq + v * v > N[0] or (d - i - 1) * cap < left - v: continue
            n[i] = v; dfs(i + 1, left - v, sq + v * v)
        n[i] = 0
    dfs(0, 13, 0)
    return out
left = []
for pat in alive:
    r = [3] * M; r[0] = 13
    for t, e in pat: r[t] -= e; r[M - t] -= e
    v5 = vectors(r, 5, 11); v11 = vectors(r, 11, 5)
    print(pat, "| Z_5:", len(v5), "| Z_11:", len(v11)); sys.stdout.flush()
    if v5 and v11: left.append(pat)
print("patterns with class-count vectors on both quotients: %d of %d" % (len(left), len(alive)))
for p in left: print("  ", p)
