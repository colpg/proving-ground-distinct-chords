/* Depth-first search for N notes modulo M, notes in increasing order, 0 and 1 in the scale. Shift t may have at most 3 sources,
   or 4 when 4t = 0 mod M (checked exactly afterwards by the Python transcription). Prints the first scales found.
   usage: find M N START LIMIT : START permutes the order in which second-level branches are tried (third note s2 = START .. ). */
#include <stdio.h>
#include <stdlib.h>
static int M, N, cap[128], r[128], s[32]; static long long nodes = 0, limit; static int found = 0, want = 3;
#define WANT_FROM_ARGV 1
static void dfs(int k, int lo) {
    if (found >= want || nodes > limit) return;
    nodes++;
    if (k == N) { found++; for (int i = 0; i < N; i++) printf("%d ", s[i]); printf("\n"); return; }
    for (int x = lo; x <= M - (N - k); x++) {
        int ok = 1, i;
        for (i = 0; i < k; i++) { int d = x - s[i], e = M - d; if (++r[d] > cap[d]) ok = 0; if (++r[e] > cap[e]) ok = 0; }
        if (ok) { s[k] = x; dfs(k + 1, x + 1); }
        for (i = 0; i < k; i++) { int d = x - s[i]; r[d]--; r[M - d]--; }
        if (found >= want || nodes > limit) return;
    }
}
int main(int argc, char **argv) {
    M = atoi(argv[1]); N = atoi(argv[2]); int start = atoi(argv[3]); limit = atoll(argv[4]); if (argc > 5) want = atoi(argv[5]);
    for (int t = 1; t < M; t++) cap[t] = ((4 * t) % M == 0) ? 4 : 3;
    s[0] = 0; s[1] = 1; r[1]++; r[M - 1]++;
    for (int x = start; x < M && found < want; x++) {      /* third note from START upward */
        int d = x, e = M - x, d1 = x - 1, e1 = M - d1;
        r[d]++; r[e]++; r[d1]++; r[e1]++;
        if (r[d] <= cap[d] && r[e] <= cap[e] && r[d1] <= cap[d1] && r[e1] <= cap[e1]) { s[2] = x; dfs(3, x + 1); }
        r[d]--; r[e]--; r[d1]--; r[e1]--;
    }
    fprintf(stderr, "M=%d N=%d start=%d: %d found, %lld nodes%s\n", M, N, start, found, nodes, nodes > limit ? " (limit reached)" : "");
    return 0;
}
