"""Necessary conditions only. Print small starting cases for splitting the proof."""
from math import gcd


def classes(m, d):
    assert m % d == 0
    # A non-identity shift can have four sources only when its order divides 4.
    cap = [sum(3 + (4*t % m == 0) for t in range(1,m) if t % d == j)
           for j in range(d)]
    units = [a for a in range(d) if gcd(a,d) == 1]

    def gen(rest, budget, x):
        if len(x) == d:
            if rest == 0 and all(sum(v*x[(i+j) % d] for i,v in enumerate(x)) <= cap[j]
                                 for j in range(1, d)):
                yield x
            return
        for v in range(min(m//d, rest) + 1):
            if v*(v-1) <= budget:
                yield from gen(rest-v, budget-v*(v-1), x + (v,))

    seen = set()
    for x in gen(13, cap[0], ()):
        if x in seen:
            continue
        orbit = {tuple(x[(a*j+b) % d] for j in range(d)) for a in units for b in range(d)}
        seen.update(orbit)
        yield x, len(orbit)


if __name__ == "__main__":
    for m,d in [(54,9), (55,11)]:
        reps = list(classes(m,d))
        print(f"m={m}, mod {d}: {sum(n for _,n in reps)} vectors; {len(reps)} affine classes")
        for counts, size in reps:
            print(" ", "".join(map(str, counts)), "orbit", size)
