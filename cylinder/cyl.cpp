// Exact optimal density of doubly periodic king-graph patterns whose horizontal period
// divides q (any vertical period): maximum mean cycle of the row-transfer graph, found by
// max-plus value iteration with certified bounds
//      min_s (Tv - v)(s)  <=  lambda  <=  max_s (Tv - v)(s).
// modes:
//   K : OEIS A101201  - kings, each attacking at most 4 others; weight = #kings in row
//   T : OEIS A181018 - no three 1's in a line (row/column/diagonal), cyclic in the row direction
//   G : square grid, odd independent sets (arXiv:2510.01897: 3/8 <= ratio <= 5/13)
//   M : OEIS A362016  - weight = #unmarked cells with >= 3 marked king-neighbours
// usage: cyl MODE q [iters]       prints bounds on (cells per row), i.e. density*q,
// and finally an explicit periodic pattern attaining the lower bound found.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <omp.h>
using namespace std;
int q; char mode; uint64_t F, M8, ADD;
vector<uint64_t> W;           // nibble-packed cyclic window sums of a row mask
vector<uint64_t> SP, G; vector<int> ROL, ROR, H3;          // row mask spread to nibble bit 3
static inline int weight(int a, int b, int c) {   // -1 = forbidden
    uint64_t S = W[a] + W[b] + W[c];
    if (mode == 'K') {       // nibble = self + neighbours; need <= 5 on cells of b
        if (((S + ADD) & M8) & SP[b]) return -1;
        return __builtin_popcount(b);
    } else if (mode == 'T') { // A181018: no three 1's adjacent in a row, column or diagonal
        if (H3[b]) return -1;
        if (a & b & c) return -1;
        if (ROL[a] & b & ROR[c]) return -1;
        if (ROR[a] & b & ROL[c]) return -1;
        return __builtin_popcount(b);
    } else if (mode == 'G') { // grid odd independence: S cells have 0 S-nbrs; others 0,1 or 3
        uint64_t n = G[b] + (SP[a] >> 3) + (SP[c] >> 3);          // 4-neighbour counts
        uint64_t b0 = n & (M8 >> 3), b1 = (n >> 1) & (M8 >> 3), b2 = (n >> 2) & (M8 >> 3);
        uint64_t sb = SP[b] >> 3;
        if ((sb & (b0 | b1 | b2)) | (~sb & ~b0 & (b1 | b2) & (M8 >> 3))) return -1;
        return __builtin_popcount(b);
    } else {                 // unmarked cells with nibble >= 3
        return __builtin_popcountll(((S + ADD) & M8) & ~SP[b] & M8);
    }
}
int main(int argc, char** argv) {
    mode = argv[1][0]; q = atoi(argv[2]); int iters = argc > 3 ? atoi(argv[3]) : 300;
    int R = 1 << q; F = 0; M8 = 0; ADD = 0;
    for (int j = 0; j < q; j++) { M8 |= 8ULL << (4 * j); ADD |= (uint64_t)(mode == 'K' ? 2 : 5) << (4 * j); }
    W.resize(R); SP.resize(R); G.resize(R); ROL.resize(R); ROR.resize(R); H3.resize(R);
    for (int m = 0; m < R; m++) { ROL[m] = ((m << 1) | (m >> (q - 1))) & (R - 1); ROR[m] = ((m >> 1) | (m << (q - 1))) & (R - 1); }
    for (int m = 0; m < R; m++) H3[m] = (m & ROL[m] & ROR[m]) != 0;
    for (int m = 0; m < R; m++) { uint64_t w = 0, s = 0;
        for (int j = 0; j < q; j++) { int k = ((m >> j) & 1) + ((m >> ((j + 1) % q)) & 1) + ((m >> ((j + q - 1) % q)) & 1);
            if (q == 1) k = (m & 1) * 3; if (q == 2) k = (m & 1) + (m >> 1 & 1) + ((m >> (j ^ 1)) & 1);
            w |= (uint64_t)k << (4 * j); if ((m >> j) & 1) s |= 8ULL << (4 * j); }
        W[m] = w; SP[m] = s; uint64_t g = 0; for (int j = 0; j < q; j++) g |= (uint64_t)(((m >> ((j + 1) % q)) & 1) + ((m >> ((j + q - 1) % q)) & 1)) << (4 * j); G[m] = g; }
    size_t N = (size_t)R * R;
    vector<int32_t> v(N, 0), nv(N);
    double lo = -1e9, hi = 1e9; int bestIt = 0;
    vector<vector<uint16_t>> preds;
    for (int it = 1; it <= iters; it++) {
        int32_t dmin = INT32_MAX, dmax = INT32_MIN;
        preds.emplace_back(N); uint16_t* pr = preds.back().data();
        #pragma omp parallel for reduction(min:dmin) reduction(max:dmax) schedule(dynamic, 16)
        for (int b = 0; b < R; b++) for (int c = 0; c < R; c++) {
            int32_t best = INT32_MIN / 2; int ba = 0;
            for (int a = 0; a < R; a++) { int32_t va = v[(size_t)a * R + b]; if (va < -1000000) continue;
                int w = weight(a, b, c); if (w < 0) continue; if (va + w > best) { best = va + w; ba = a; } }
            nv[(size_t)b * R + c] = best; pr[(size_t)b * R + c] = ba;
            int32_t old = v[(size_t)b * R + c];
            if (best > -1000000 && old > -1000000) { dmin = min(dmin, best - old); dmax = max(dmax, best - old); }
            else if (best > -1000000 || old > -1000000) { /* state (dis)appears: no bound info this round */ dmin = min(dmin, (int32_t)-1000); dmax = max(dmax, (int32_t)1000); }
        }
        v.swap(nv);
        if (dmin > lo) { lo = dmin; bestIt = it; } if (dmax < hi) hi = dmax;
        if (it % 10 == 0 || lo == hi) { printf("iter %d: %g <= lambda <= %g  (density %.5f .. %.5f)\n", it, lo, hi, lo / q, hi / q); fflush(stdout); }
        if (lo == hi && it >= 150) break;
    }
    vector<int32_t> vfinal = v;
    // k-step refinement: bounds from (T^k v - v)/k for k up to 60
    {
        vector<int32_t> base = v, cur = v; double lo2 = lo, hi2 = hi;
        for (int k = 1; k <= 60 && lo2 < hi2 - 1e-9; k++) {
            int32_t dmin = INT32_MAX, dmax = INT32_MIN;
            #pragma omp parallel for reduction(min:dmin) reduction(max:dmax) schedule(dynamic, 16)
            for (int b = 0; b < R; b++) for (int c = 0; c < R; c++) {
                int32_t best = INT32_MIN / 2;
                for (int a = 0; a < R; a++) { int32_t va = cur[(size_t)a * R + b]; if (va < -1000000) continue;
                    int w = weight(a, b, c); if (w < 0) continue; if (va + w > best) best = va + w; }
                nv[(size_t)b * R + c] = best;
                int32_t old = base[(size_t)b * R + c];
                if (best > -1000000 && old > -1000000) { dmin = min(dmin, best - old); dmax = max(dmax, best - old); }
            }
            cur.swap(nv);
            lo2 = max(lo2, (double)dmin / k); hi2 = min(hi2, (double)dmax / k);
            printf("k=%d: %.6f <= lambda <= %.6f  (density %.6f .. %.6f)\n", k, lo2, hi2, lo2 / q, hi2 / q); fflush(stdout);
        }
    }
    // extract a critical cycle: trace the best path back through the stored predecessor layers
    {
        size_t cur = 0; { int32_t bv = INT32_MIN; // v here is after the k-step phase? use last main-loop layer: recompute argmax over reachable
          vector<int32_t>& fv = vfinal; for (size_t s0 = 0; s0 < N; s0++) if (fv[s0] > bv) { bv = fv[s0]; cur = s0; } }
        vector<int> rows;                          // rows listed backwards in time
        vector<size_t> states;
        for (int L = (int)preds.size() - 1; L >= 0; L--) { states.push_back(cur); int b = cur / R; int a = preds[L][cur]; cur = (size_t)a * R + b; }
        double bestMean = -1; vector<int> bestRows; int n = states.size();
        for (int i = 0; i < n; i++) for (int j2 = i + 1; j2 < n && j2 - i <= 64; j2++) if (states[i] == states[j2]) {
            vector<int> rw; for (int t = j2 - 1; t >= i; t--) rw.push_back(states[t] / R);   // forward order
            int L = rw.size(); long tot = 0; bool ok = true;
            for (int t = 0; t < L; t++) { int w = weight(rw[(t + L - 1) % L], rw[t], rw[(t + 1) % L]); if (w < 0) ok = false; tot += w; }
            if (ok && (double)tot / L > bestMean) { bestMean = (double)tot / L; bestRows = rw; }
        }
        int L = bestRows.size();
        printf("pattern: %d rows x %d cols, mean per row %.6f (density %.6f)\n", L, q, bestMean, bestMean / q);
        for (int t = 0; t < L; t++) { for (int j = 0; j < q; j++) putchar((bestRows[t] >> j) & 1 ? 'X' : '.'); putchar('\n'); }
    }
    return 0;
}
