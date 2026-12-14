// Diagnostic search only. No certificate of absence. See README for scope.
// Bit i of a scale means note i. Bit t of one,...,four means at least that
// many ordered pairs currently have difference t (zero always ignored).
#include <bit>
#include <charconv>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
using U = uint64_t;
int m, n;
U full, states, budget;
U bit(int i) { return U(1) << i; }
U rot(U s, int i) { return ((s << i) | (s >> (m - i))) & full; }
int dfs(U s, U live, int left, U one, U two, U three, U four) {
  if (!left) {
    for (int i = 0; i < m; i++)
      if (s & bit(i))
        printf("%d ", i);
    puts("");
    return 1;
  }
  if (++states > budget)
    return -1;
  while (std::popcount(live) >= left) {
    int x = std::countr_zero(live);
    live &= live - 1;
    // New ordered differences in both orientations, including half turns twice.
    U d = rot(s, m - x), e = 0;
    for (U a = d; a; a &= a - 1)
      e |= bit(m - std::countr_zero(a));
    U both = d & e, any = d | e;
    if ((three & any) | (two & both)) {
      if ((four & any) | (three & both))
        continue;
      // Every newly full overlap must be an invariant chord.
      U q = (three & any) | (two & both);
      bool ok = true;
      for (; q; q &= q - 1) {
        int t = std::countr_zero(q);
        U z = s | bit(x), I = z & rot(z, t);
        if (4 * t % m || rot(I, t) != I) {
          ok = false;
          break;
        }
      }
      if (!ok)
        continue;
    }
    U h = three | (two & any) | (one & both),
      f = four | (three & any) | (two & both);
    // A fourth source is impossible unless the shift order divides four.
    U prohibited = h;
    if (m % 2 == 0)
      prohibited &= ~bit(m / 2);
    if (m % 4 == 0)
      prohibited &= ~(bit(m / 4) | bit(3 * m / 4));
    U kids = live;
    for (U a = s | bit(x); a && kids; a &= a - 1)
      kids &= ~rot(prohibited, std::countr_zero(a));
    if (std::popcount(kids) < left - 1)
      continue;
    int k = dfs(s | bit(x), kids, left - 1, one | any, two | (one & any) | both,
                h, f);
    if (k)
      return k;
  }
  return 0;
}
bool parse(const char *arg, auto &x) {
  auto end = arg + std::strlen(arg);
  auto [ptr, err] = std::from_chars(arg, end, x);
  return ptr == end && err == std::errc{};
}
int main(int argc, char **argv) {
  if (argc != 4 || !parse(argv[1], m) || !parse(argv[2], n) ||
      !parse(argv[3], budget) || m < 6 || m > 63 || n < 4 || n > m || !budget) {
    puts("usage: pilot steps[6..63] notes[4..steps] node_budget");
    return 2;
  }
  full = bit(m) - 1;
  // Always start with the adjacent pair 0,1. Not WLOG for arbitrary inputs.
  int rc = dfs(3, full ^ 3, n - 2, bit(1) | bit(m - 1), 0, 0, 0);
  printf("m=%d n=%d result=%d calls=%llu seconds=%.3f [0,1 assumed]\n", m, n,
         rc, (unsigned long long)states, double(clock()) / CLOCKS_PER_SEC);
  return rc < 0 ? 3 : 0;
}
