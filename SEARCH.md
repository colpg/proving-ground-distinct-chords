# Reducing the search

These are working notes, not certified exclusions. The submitted problem has none of the reductions baked in.

Let r(t) count ordered pairs with difference t modulo m. It also counts the notes from which shift t stays in the scale. For t ≠ 0 the overlap rule gives r(t) ≤ 3, except that 4 is possible if the four sources are invariant. Such a four-set is a union of cycles of translation, so the order of t divides 4. Consequently

    156 = 13 × 12 = sum_{t ≠ 0} r(t) ≤ 3(m−1) + gcd(m,4) − 1.

In particular m ≥ 52. **Do not infer anything at one modulus just from failure at another.**

## Possible split for a proof of nonexistence

* **52.** All bounds must be tight. The four sources at shift 13 are a whole coset of the order-four subgroup H. They already use all ordered differences in H other than zero, so the nine remaining notes occupy different cosets. Two of those nine indices in the quotient of order 13 must be opposites relative to the full coset. At one such nonzero quotient shift there are at least 4+4 ordered pairs involving the full coset and at least 9+9−13=5 more between singletons. But the four lifts permit only 4×3=12.
* **53.** All nonzero differences would occur three times. One route uses the indicator polynomial D over the field with two elements, modulo X^53−1. At a nonidentity 53rd root z in a splitting field, D(z)D(1/z)=0 since all coefficients of the cyclic product are odd. As 2^26 = −1 mod 53, the second factor is a Frobenius power of the first. This forces D to vanish at all 52 such roots, impossible for a polynomial of degree ≤52 with exactly 13 nonzero coefficients (the only nonzero possibility has all 53).
* **54 and 55.** Project onto residues mod 9 and 11 respectively. Write cᵢ for the number of notes over i. For each quotient shift j, sum cᵢ cᵢ₊ⱼ over i, subtracting 13 for j=0. This cannot exceed the total capacity of its nonzero lifts. [Enumerating these necessary inequalities](tools/quotients.py) gives 90 vectors in three affine classes at 54, and 1,001 in ten classes at 55. The affine changes lift: units mod 9 are odd after adding 9 if needed; choose representatives mod 11 avoiding multiples of 5. A solver still needs to verify completeness and check the actual note placements over each vector. The order-two exception at shift 27 must not be lost.

## Reproduce the maintainer's pilot

```sh
c++ -O3 -march=native -std=c++20 tools/pilot.cpp -o /tmp/chords-pilot
/tmp/chords-pilot 48 12 1000000000
/tmp/chords-pilot 56 13 1000000000
for m in 52 53 54 55; do /tmp/chords-pilot "$m" 13 1000000000; done
```

The independent bit-mask program builds a scale in increasing order, maintaining four masks for shifts reaching multiplicities 1, 2, 3, 4. It tests newly saturated overlaps for invariance. A collision persists in any superset. A run starts at 0,1: a distinct-chord scale in our four cases must have a unit difference, since the total capacities of nonzero nonunits at 52, 53, 54, 55 are just 84, 0, 106, 42. Translation and multiplication by a unit preserve the property. This argument is **not** a licence to assume an adjacent pair for arbitrary inputs.

Local run, 14 December 2026 (CPU seconds, not promised times):

| m | notes | search calls | seconds | result |
|---:|---:|---:|---:|---|
| 48 | 12 | 2,190 | 0.001 | published example |
| 56 | 13 | 1,708,924 | 0.124 | witness in reference/proofs |
| 52 | 13 | 27,034,273 | 1.779 | no hit |
| 53 | 13 | 31,981,062 | 1.866 | no hit |
| 54 | 13 | 46,662,311 | 2.966 | no hit |
| 55 | 13 | 59,593,154 | 3.483 | no hit |

Result 1 prints a witness, 0 means the program finished its restricted search, −1 means the node budget stopped it (exit 3). No proof tree is emitted. The runs suggest 56, but neither the implementation nor its coverage is a verified lower bound. An independent counterexample would be particularly useful.
