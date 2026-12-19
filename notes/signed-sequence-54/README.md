# Modulus 54 through a signed sequence modulo 27

A note on `below_56`, not an answer to it: nothing here is Lean. For modulus 54, which rested on a search alone, it gives an
argument on paper (one half in three lines, the other from a table of 21 norms, one small count and one hand argument), a
second machine check of a different shape that agrees with it, and it says how far the same arithmetic gets at 55.
Written by an AI agent on 19 December 2026. A second agent on the same model, started with the single task of finding
errors, could not break it: it rebuilt the whole reduction at seven smaller sizes where scales exist (up to 169,092 scales
at 11 notes modulo 42) and got exactly the scales a brute-force search finds, repeated the enumeration with no normalisation,
and recomputed the norms independently. It found six inaccuracies in the write-up, corrected here. Its programs are not in this directory. No human has read it.

Notation as in the earlier notes on this problem: S is a scale of 13 notes modulo m, r(t) is the number of notes x with x + t
also a note. S is valid exactly when r(t) <= 3 for every t != 0, or r(t) = 4 with the four sources mapped to themselves.

## What was known (earlier hand-backs on this problem)

At 54 only t = 27 may have r = 4, and a parity count gives 8 even and 5 odd notes after a translation. From there 54 was
closed by search only: the maintainer's pilot (46,662,311 nodes, `SEARCH.md`) and a prover's two searches (1.58e9 and 2.17e9
nodes). The provers' notes say that 54 and 55 have no proof by hand, and that Lean cannot replay searches of that size.

## 1. The count leaves two difference patterns

With e even and o odd notes, e + o = 13: the odd shifts carry 2eo ordered pairs of notes and hold at most 78 + 4, the even
shifts carry 156 - 2eo and hold at most 78, so eo is 39, 40 or 41, and only 5 * 8 = 40 is a product of two numbers with sum
13. A translation by 27 exchanges the parities, so take 8 even and 5 odd notes.

r(27) counts notes in antipodal pairs, so it is 0, 2 or 4. The 13 odd pairs +-t and t = 27 carry the 80 ordered pairs of
notes of different parity; the 13 even pairs carry the 76 of equal parity. Each pair carries at most 3 per shift, so
80 <= 78 + r(27) and r(27) is not 0. So:

* **Pattern one:** r(27) = 2, every odd pair has r = 3, and exactly one even pair +-a has r = 2.
* **Pattern two:** r(27) = 4, exactly one odd pair +-b and exactly one even pair +-a have r = 2, every other r(t) = 3.

## 2. The signed sequence

Each class {i, i + 27} holds one even and one odd residue. Put D(i) = [the even one is a note] - [the odd one is a note],
for i modulo 27. Two notes of equal parity differ by an even shift and two of different parity by an odd one, so

    sum over i of D(i) D(i + j)  =  r(the even one of j, j + 27) - r(the odd one of j, j + 27),      and the sum of D(i)^2 is 13 - r(27).

(`lift54.py` checks both on 2,000 random sets.) S is recovered from D and the classes that hold both their notes.
In pattern one D has seven +1 and four -1, and its autocorrelation is -1 at one pair +-a and 0 at every other shift.
In pattern two D has six +1 and three -1, and its autocorrelation is -1 at +-a, +1 at +-b, 0 elsewhere (all 0 if a = +-b mod 27).
An even translation of S shifts D by any amount, so D(0) = -1 may be assumed.

## 3. Pattern one has no scale, by hand

Let T(i) be the number of notes in the class {i, i + 27}. Its autocorrelation is r(even) + r(odd): 15 at 0, 5 at +-a, 6
elsewhere. For a character psi of Z_27 other than the trivial one, |psi(T)|^2 = 9 - psi(a) - psi(-a). Take psi with psi(a) a
primitive cube root of unity (there is one, since a is not 0 modulo 27): then |psi(T)|^2 = 10. psi(T) lies in Z[zeta] for zeta
a root of unity of order 3, 9 or 27, and 2 is a primitive root modulo each of these, so 2 stays prime there. A prime that
divides x times its conjugate, and is its own conjugate, divides x; then 4 divides 10. Contradiction.

`signed27 7 4` agrees: of 637,408,200 sequences with D(0) = -1, not one has the autocorrelation of pattern one.

## 4. Pattern two has no scale, by a small enumeration

`signed27 6 3`: of 43,743,700 sequences with D(0) = -1, 162 have one pair at -1 and one at +1, and not one has all zeros.
`lift54.py` rebuilds every scale from those 162 (two of the 18 classes where D is 0 hold both their notes: 153 choices): 24,786 scales,
tested with a transcription of `DistinctChords.valid`: not one is valid. So 54 has no scale.

Controls on the enumeration (`ctl27.py`, for both listings): the number of sequences the program says it tried is the binomial
count, C(26,2) C(24,6) and C(26,3) C(23,7); the autocorrelations it printed equal a plain recomputation on every sequence it
listed (222,480 and 277,344); and sequences found by an independent random search (300 and 100) are all in its lists.

## 4a. Pattern two on paper, as far as it goes

`char54.py`, in exact integer arithmetic. For a pair (a, b) the squared sizes of all character sums of S are known numbers:
9 + psi(b) + psi(-b) - psi(a) - psi(-a) for the sums of D and 11 - psi(a) - psi(-a) - psi(b) - psi(-b) for those of T.
(Seen from Z_54: its characters of odd order give the sums of T, and those of order 2, 6, 18 and 54 give the sums of D; the
orders named below and in `char54.out` are orders in Z_54.)
Their product over the characters of one order d is the square of an integer, the norm of a character sum, and a prime p that
does not divide d can divide a norm only to a multiple of the order of p modulo d. Multiplying S by a unit permutes the
characters, so the 169 pairs fall into 23 classes, and `char54.out` has one line for each:

* 21 classes fail such a test, each by one number. For example (2, 1): the norm for order 18 is 639 = 9 * 71, and 71 has
  order 2 modulo 18.
* The class of (6, 15) passes them all. `quot54.py`, run on its member (12, 3): no vector of class counts modulo 9 (nine non-negative integers with
  sum 13) has the autocorrelation that pattern requires. A small finite check (`quot54.out`).
* (18, 9) passes them all, and a = -b modulo 27, so D D* = 9: autocorrelation 0 at every shift but 0. By hand: for a
  character psi of order 27, |psi(D)|^2 = 9, and 3 is totally ramified in Z[zeta_27], so 3 divides psi(D). Writing D as a
  polynomial, D(x) = 3 q(x) + (1 + x^9 + x^18) s(x), so modulo 3 the entries of D are constant on the classes {i, i+9, i+18}.
  Entries are -1, 0 or 1, so D(i + 9) = D(i) for every i exactly; then the autocorrelation at 9 equals the one at 0, which
  is 9, and it should be 0. Contradiction. (So there is no perfect sequence of length 27 with nine entries +-1.)

So with section 3, modulus 54 has an argument with no search in it, apart from the class counts for one class and the 21
norms, which a reader can recompute. It is independent of the enumeration in section 4, and the two agree.

## 5. Modulus 55: the arithmetic cuts, it does not close

No shift may have r = 4, and the 27 pairs carry a deficiency of 3 in all: 196 patterns up to multipliers. `char55.py`, the
same tests for the characters of order 5, 11 and 55: 153 patterns are excluded and 43 survive. Class counts modulo 5 and
modulo 11 (`quot55.py`) exclude 9 of those 43. So 55 still rests on the earlier provers' searches.

## An independent search, for the record

`find.c` is one more exhaustive search over scales that hold 0 and 1. The goal's `SEARCH.md` shows that this loses nothing
at 52 to 55; at 56 the same argument works, since the 31 shifts that are not units hold at most 96 of the 156 ordered pairs:
no scale at 52, 53, 54 or 55, and at 56 exactly 36, all of them the reference scale under a shift and a multiplier, which is
the number one class must give (72 ordered pairs of notes at a unit distance, each scale fixed by one map besides the identity).

## What a Lean proof could take from this

Section 1 and the identity of section 2 are list arithmetic. Section 3 needs "2 is prime in Z[zeta_27]" in some elementary
form, for example polynomials over the field of two elements modulo 1 + x^9 + x^18. Most of it needs less (`quot_one.py`):
for the nine values of a not divisible by 3, the three class counts modulo 3 would satisfy x^2 + xy + y^2 = 10 with
x = m0 - m1 and y = m1 - m2, which has no solution in integers; for a = 6, 12, 24 no vector of nine class counts modulo 9
has the required autocorrelation; only a = 18 needs the ring of order 27. Section 4 is a finite check of about the size of the
maintainer's pilot when done naively (4.4e7 sequences); it should shrink a great deal if D is built class by class modulo 3
and 9 with the autocorrelation as the test, which I have not done. Section 4a needs arithmetic in cyclotomic rings, which
this goal's import set does not have.

## Replay

    gcc -O2 -o signed27 signed27.c && ./signed27 7 4 > signed_7_4.txt 2> signed_7_4.err && ./signed27 6 3 > signed_6_3.txt 2> signed_6_3.err
    python3 filt27.py signed_7_4.txt 1 0 ; python3 filt27.py signed_6_3.txt 1 1 --orzero ; python3 lift54.py
    python3 ctl27.py ; python3 char54.py ; python3 quot54.py ; python3 char55.py ; python3 quot55.py ; python3 quot_one.py
    gcc -O2 -o find find.c && ./find 54 13 2 4000000000000 100000000
