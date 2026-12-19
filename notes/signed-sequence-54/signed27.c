/* signed27.c: all sequences D on Z_27 with entries in {0, +1, -1}, P entries +1 and Q entries -1, entry 0 equal to -1
   (a translation), whose cyclic autocorrelation C(j) = sum_i D(i) D(i+j) has |C(j)| <= 1 for every j != 0.
   Prints each with its autocorrelation. usage: signed27 P Q
   Why: for a 13-note scale S modulo 54, D(i) = [the even one of i, i+27 is a note] - [the odd one is a note] has
   C(j) = r(even lift of j) - r(odd lift of j), and the count at modulus 54 leaves only r = 3 everywhere except one or two
   pairs with r = 2 and r(27) = 2 or 4. So C(j) is 0, +1 or -1 off the peak. */
#include <stdio.h>
#include <stdlib.h>
#define N 27
#define MASK ((1u << N) - 1)
static unsigned rot(unsigned x, int j) { return ((x << j) | (x >> (N - j))) & MASK; }
static int P, Q; static long long seen = 0, found = 0;
static void test(unsigned plus, unsigned minus) {
    int c[N]; seen++;
    for (int j = 1; j <= N / 2; j++) {
        unsigned pj = rot(plus, j), mj = rot(minus, j);
        int v = __builtin_popcount(plus & pj) + __builtin_popcount(minus & mj) - __builtin_popcount(plus & mj) - __builtin_popcount(minus & pj);
        if (v > 1 || v < -1) return;
        c[j] = v;
    }
    found++;
    printf("plus:"); for (int i = 0; i < N; i++) if (plus >> i & 1) printf(" %d", i);
    printf(" | minus:"); for (int i = 0; i < N; i++) if (minus >> i & 1) printf(" %d", i);
    printf(" | C(1..13):"); for (int j = 1; j <= N / 2; j++) printf(" %d", c[j]); printf("\n");
}
static void choose_plus(unsigned minus, unsigned plus, int from, int left) {
    if (left == 0) { test(plus, minus); return; }
    for (int i = from; i <= N - left; i++) if (!(minus >> i & 1)) choose_plus(minus, plus | 1u << i, i + 1, left - 1);
}
static void choose_minus(unsigned minus, int from, int left) {
    if (left == 0) { choose_plus(minus, 0, 1, P); return; }
    for (int i = from; i <= N - left; i++) choose_minus(minus | 1u << i, i + 1, left - 1);
}
int main(int argc, char **argv) {
    P = atoi(argv[1]); Q = atoi(argv[2]);
    choose_minus(1u, 1, Q - 1);
    fprintf(stderr, "P=%d Q=%d: %lld sequences tried, %lld with every off-peak autocorrelation in {-1,0,1}\n", P, Q, seen, found);
    return 0;
}
