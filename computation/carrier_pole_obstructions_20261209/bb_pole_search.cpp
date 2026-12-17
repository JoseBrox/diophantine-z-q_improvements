#include <iostream>
#include <vector>
#include <string>
#include <cstdint>
#include <random>
#include <cstring>
#include <algorithm>

using i64 = int64_t;
using u64 = uint64_t;
const i64 P = 1000039; // P = 3 mod 4

static i64 INV_TAB[P];

inline i64 mod(i64 x) { x %= P; return x < 0 ? x + P : x; }
inline i64 modpow(i64 b, i64 e) {
    i64 r = 1; b = mod(b);
    while (e > 0) {
        if (e & 1) r = (__int128)r * b % P;
        b = (__int128)b * b % P;
        e >>= 1;
    }
    return r;
}
inline i64 inv(i64 x) { return INV_TAB[mod(x)]; }
inline bool is_sq(i64 x) {
    x = mod(x);
    if (x == 0) return true;
    return modpow(x, (P - 1) / 2) == 1;
}
inline i64 sqroot(i64 x) {
    x = mod(x);
    if (x == 0) return 0;
    return modpow(x, (P + 1) / 4);
}

int main() {
    INV_TAB[0] = 0;
    INV_TAB[1] = 1;
    for (i64 i = 2; i < P; ++i) {
        INV_TAB[i] = (P - P / i) * INV_TAB[P % i] % P;
    }

    std::mt19937_64 rng(20261208);

    std::vector<std::string> pool_names = {
        "P0", "Z0", "p0", "q0", "L0", "U0", "V0",           // 0..6: abc_projective49
        "Ucs", "Vcs", "Wcs", "Pcs", "Qcs", "pcs", "qcs",    // 7..13: common_scale_pole
        "ev", "ew", "av", "aw",                             // 14..17: circle coords
        "v", "w", "tv", "tw",                               // 18..21: v, w, t0*v, t0*w
        "sv_u", "sw_u",                                     // 22..23: u*(t0*v)^2, u*(t0*w)^2
        "Pp", "Qp",                                         // 24..25: (sv_u - 7)(sw_u - 7), (sv_u + 7)(sw_u + 7)
        "U0_m_V0", "U0_p_V0",                               // 26..27
        "u_p0", "u_q0", "u_U0", "u_V0",                     // 28..31
        "t0_ev", "t0_ew", "t0_av", "t0_aw",                 // 32..35
        "ev_ew", "sig", "t0_sig",                           // 36..38: ev*ew, sqrt((1-b)*ev*ew), t0*sig
        "P0_Z0", "P0_m_Z0", "P0_p_Z0",                      // 39..41
        "one_p_P0_U0", "one_m_P0_V0"                        // 42..43: (1+P0)*U0, (1-P0)*V0
    };
    const int NP = pool_names.size();
    const int NS = 64;

    struct Sample {
        i64 t0, c, u;
        i64 w[48];
    };
    std::vector<Sample> trues(NS);

    auto populate_from_sig = [&](i64 t0, i64 c, i64 v, i64 w_par, i64 sig, i64 Ucs, i64 U0, i64 V0, Sample& S) {
        i64 u = inv(c);
        i64 R = mod(7 * c);
        i64 b = mod(R * inv(mod(t0 * t0)));
        i64 v2 = mod(v * v), w2 = mod(w_par * w_par);
        i64 ev = mod((v2 - b) * inv(v2 + b));
        i64 av = mod(2 * v * inv(v2 + b));
        i64 ew = mod((w2 - b) * inv(w2 + b));
        i64 aw = mod(2 * w_par * inv(w2 + b));

        i64 P0 = mod((1 - ev) * inv(1 + ev));
        i64 Z0 = mod((1 - ew) * inv(1 + ew));
        i64 p0 = mod(R * av % P * inv(mod(t0 * mod(1 + ev))));
        i64 q0 = mod(R * aw % P * inv(mod(t0 * mod(1 + ew))));
        i64 L0 = mod(1 - mod(P0 * Z0));

        i64 Vcs = mod(Ucs * ev);
        i64 Wcs = mod(Ucs * ew);
        i64 pcs = mod(mod(Ucs * av) * inv(t0));
        i64 qcs = mod(mod(Ucs * aw) * inv(t0));
        i64 Pcs = mod(pcs * pcs);
        i64 Qcs = mod(qcs * qcs);

        i64 tv = mod(t0 * v), tw = mod(t0 * w_par);
        i64 sv_u = mod(u * mod(tv * tv));
        i64 sw_u = mod(u * mod(tw * tw));
        i64 Pp = mod(mod(sv_u - 7) * mod(sw_u - 7));
        i64 Qp = mod(mod(sv_u + 7) * mod(sw_u + 7));

        S.t0 = t0; S.c = c; S.u = u;
        i64 arr[] = {
            P0, Z0, p0, q0, L0, U0, V0,
            Ucs, Vcs, Wcs, Pcs, Qcs, pcs, qcs,
            ev, ew, av, aw,
            v, w_par, tv, tw,
            sv_u, sw_u,
            Pp, Qp,
            mod(U0 - V0), mod(U0 + V0),
            mod(u * p0), mod(u * q0), mod(u * U0), mod(u * V0),
            mod(t0 * ev), mod(t0 * ew), mod(t0 * av), mod(t0 * aw),
            mod(ev * ew), sig, mod(t0 * sig),
            mod(P0 * Z0), mod(P0 - Z0), mod(P0 + Z0),
            mod(mod(1 + P0) * U0), mod(mod(1 - P0) * V0)
        };
        std::memcpy(S.w, arr, sizeof(arr));
    };

    for (int k = 0; k < NS; ) {
        i64 t0 = 2 + rng() % (P - 3);
        i64 c = 2 + rng() % (P - 3);
        i64 v = 2 + rng() % (P - 3);
        i64 w_par = 2 + rng() % (P - 3);
        i64 R = mod(7 * c);
        i64 b = mod(R * inv(mod(t0 * t0)));
        if (b == 0 || b == 1) continue;
        i64 v2 = mod(v * v), w2 = mod(w_par * w_par);
        if (mod(v2 + b) == 0 || mod(v2 - b) == 0 || mod(w2 + b) == 0 || mod(w2 - b) == 0) continue;
        i64 ev = mod((v2 - b) * inv(v2 + b));
        i64 ew = mod((w2 - b) * inv(w2 + b));
        if (ev == 0 || ew == 0 || mod(1 + ev) == 0 || mod(1 + ew) == 0) continue;
        i64 prod = mod(mod(1 - b) * mod(ev * ew));
        if (prod == 0 || !is_sq(prod)) continue;
        i64 sig = sqroot(prod);
        i64 Ucs = mod(mod(t0 * mod(1 - b)) * inv(sig));
        i64 U0 = mod(mod(t0 * sig) * inv(ew));
        i64 V0 = mod(mod(t0 * sig) * inv(ev));
        populate_from_sig(t0, c, v, w_par, sig, Ucs, U0, V0, trues[k]);
        ++k;
    }

    // Build 4 fake adversarial points on a NONSQUARE fiber (1 - b)*ev*ew not a square in F_P:
    //   Fake 0: Ucs = 13 free homogeneous scale, sig = t0*(1-b)/Ucs!
    //   Fake 1: sig = 11, Ucs = 13 independent scales, U0 = t0*sig/ew, V0 = t0*sig/ev!
    //   Fake 2: U0*V0 = t0^2 - 7c preserved, U0/V0 != ev/ew!
    //   Fake 3 (isotropic difference-of-squares escape): U0 = 1, V0 = t0^2 - 7c (or Vcs = 1, Wcs = t0^2 - 7c),
    //           solving 7c*(qcs^2 - pcs^2) = U0^2 - V0^2 identically over F_P via Delta = (U0^2 - V0^2)/(7c),
    //           qcs = (Delta + 1)/2, pcs = (Delta - 1)/2, Pcs = pcs^2, Qcs = qcs^2!
    std::vector<Sample> fakes(4);
    for (;;) {
        i64 t0 = 2 + rng() % (P - 3);
        i64 c = 2 + rng() % (P - 3);
        i64 v = 2 + rng() % (P - 3);
        i64 w_par = 2 + rng() % (P - 3);
        i64 R = mod(7 * c);
        i64 b = mod(R * inv(mod(t0 * t0)));
        if (b == 0 || b == 1) continue;
        i64 v2 = mod(v * v), w2 = mod(w_par * w_par);
        if (mod(v2 + b) == 0 || mod(v2 - b) == 0 || mod(w2 + b) == 0 || mod(w2 - b) == 0) continue;
        i64 ev = mod((v2 - b) * inv(v2 + b));
        i64 ew = mod((w2 - b) * inv(w2 + b));
        if (ev == 0 || ew == 0 || mod(1 + ev) == 0 || mod(1 + ew) == 0) continue;
        i64 prod = mod(mod(1 - b) * mod(ev * ew));
        if (prod == 0 || is_sq(prod)) continue;

        i64 Ucs0 = 13;
        i64 sig0 = mod(mod(t0 * mod(1 - b)) * inv(Ucs0));
        populate_from_sig(t0, c, v, w_par, sig0, Ucs0, mod(mod(t0 * sig0) * inv(ew)), mod(mod(t0 * sig0) * inv(ev)), fakes[0]);

        i64 sig1 = 11, Ucs1 = 13;
        populate_from_sig(t0, c, v, w_par, sig1, Ucs1, mod(mod(t0 * sig1) * inv(ew)), mod(mod(t0 * sig1) * inv(ev)), fakes[1]);

        i64 D = mod(mod(t0 * t0) - R);
        i64 U0_2 = 17, V0_2 = mod(D * inv(U0_2));
        populate_from_sig(t0, c, v, w_par, sig0, Ucs0, U0_2, V0_2, fakes[2]);

        // Fake 3: isotropic difference-of-squares escape decoupling (pcs, qcs) from circle!
        fakes[3] = fakes[2];
        i64 U3 = 3, V3 = mod(D * inv(U3));
        // Note: in common_scale vs U0/V0: Vcs^2 - 7c*Pcs = Ucs^2 - (t0^2 - 7c)? Check!
        // On true manifold:
        //   7c*Pcs + U0^2 = 7c*Qcs + V0^2  ==>  7c*(Qcs - Pcs) = U0^2 - V0^2!
        //   AND what about Vcs, Wcs? Vcs = Ucs*ev = t0*(1-b)*ev/sig = t0*sig/ew = U0 !!
        //   WAIT A SECOND: ON THE TRUE MANIFOLD, Vcs === U0 AND Wcs === V0 IDENTICALLY!!
        //   Verify: Vcs = Ucs * ev = [t0*(1-b)/sig] * ev = t0 * [(1-b)*ev*ew / sig] / ew = t0 * sig / ew = U0 !!
        //   YES!! Vcs == U0 AND Wcs == V0 IDENTICALLY ON THE TRUE MANIFOLD!!
        i64 Delta = mod(mod(U3 * U3 - V3 * V3) * inv(R));
        i64 inv2 = inv(2);
        i64 qcs3 = mod(mod(Delta + 1) * inv2);
        i64 pcs3 = mod(mod(Delta - 1) * inv2);
        i64 u = inv(c);
        fakes[3].w[5] = U3;                 // U0
        fakes[3].w[6] = V3;                 // V0
        fakes[3].w[8] = U3;                 // Vcs == U0
        fakes[3].w[9] = V3;                 // Wcs == V0
        fakes[3].w[10] = mod(pcs3 * pcs3);  // Pcs
        fakes[3].w[11] = mod(qcs3 * qcs3);  // Qcs
        fakes[3].w[12] = pcs3;              // pcs
        fakes[3].w[13] = qcs3;              // qcs
        fakes[3].w[26] = mod(U3 - V3);      // U0 - V0
        fakes[3].w[27] = mod(U3 + V3);      // U0 + V0
        fakes[3].w[30] = mod(u * U3);       // u * U0
        fakes[3].w[31] = mod(u * V3);       // u * V0
        break;
    }

    const int NS_FAST = 56;
    struct EvalResult {
        int pole_q;
        int jr;
        bool rejects_all_fakes;
    };

    auto full_analyze = [&](const int* idx, int m) -> EvalResult {
        int tot = 3 + m;
        int nm = 1 + tot + tot * (tot + 1) / 2;
        int min_nd = m - 1;
        int max_rank = nm - min_nd;

        i64 mat[58][68];
        for (int s = 0; s < NS_FAST; ++s) {
            i64 vals[12];
            vals[0] = trues[s].t0; vals[1] = trues[s].c; vals[2] = trues[s].u;
            for (int i = 0; i < m; ++i) vals[3 + i] = trues[s].w[idx[i]];
            mat[s][0] = 1;
            for (int i = 0; i < tot; ++i) mat[s][1 + i] = vals[i];
            int col = 1 + tot;
            for (int i = 0; i < tot; ++i)
                for (int j = i; j < tot; ++j)
                    mat[s][col++] = vals[i] * vals[j] % P;
        }

        int r = 0;
        int piv_col[68];
        bool is_piv[68] = {false};
        for (int c = 0; c < nm && r < NS_FAST; ++c) {
            int piv = -1;
            for (int ri = r; ri < NS_FAST; ++ri) if (mat[ri][c] != 0) { piv = ri; break; }
            if (piv == -1) continue;
            if (r + 1 > max_rank) return {0, 0, false};
            if (piv != r) {
                for (int cc = c; cc < nm; ++cc) std::swap(mat[r][cc], mat[piv][cc]);
            }
            i64 iv = INV_TAB[mat[r][c]];
            for (int cc = c; cc < nm; ++cc) mat[r][cc] = mat[r][cc] * iv % P;
            for (int ri = r + 1; ri < NS_FAST; ++ri) {
                i64 f = mat[ri][c];
                if (f != 0) {
                    mat[ri][c] = 0;
                    for (int cc = c + 1; cc < nm; ++cc) {
                        i64 v = mat[ri][cc] - f * mat[r][cc] % P;
                        mat[ri][cc] = v < 0 ? v + P : v;
                    }
                }
            }
            piv_col[r] = c; is_piv[c] = true; ++r;
        }
        int nd = nm - r;
        int pole_q = nd - 1;
        if (pole_q < m - 2) return {pole_q, 0, false};

        for (int ri = r - 1; ri >= 0; --ri) {
            int pc = piv_col[ri];
            for (int up = 0; up < ri; ++up) {
                i64 f = mat[up][pc];
                if (f != 0) {
                    for (int cc = pc; cc < nm; ++cc) {
                        i64 v = mat[up][cc] - f * mat[ri][cc] % P;
                        mat[up][cc] = v < 0 ? v + P : v;
                    }
                }
            }
        }

        std::pair<int,int> mons[68];
        mons[0] = {-1, -1};
        for (int i = 0; i < tot; ++i) mons[1 + i] = {i, -1};
        int mc = 1 + tot;
        for (int i = 0; i < tot; ++i)
            for (int j = i; j < tot; ++j)
                mons[mc++] = {i, j};

        i64 vals0[12];
        vals0[0] = trues[0].t0; vals0[1] = trues[0].c; vals0[2] = trues[0].u;
        for (int i = 0; i < m; ++i) vals0[3 + i] = trues[0].w[idx[i]];

        i64 fmon[4][68];
        for (int fk = 0; fk < 4; ++fk) {
            i64 fvals[12];
            fvals[0] = fakes[fk].t0; fvals[1] = fakes[fk].c; fvals[2] = fakes[fk].u;
            for (int i = 0; i < m; ++i) fvals[3 + i] = fakes[fk].w[idx[i]];
            fmon[fk][0] = 1;
            for (int i = 0; i < tot; ++i) fmon[fk][1 + i] = fvals[i];
            int fcol = 1 + tot;
            for (int i = 0; i < tot; ++i)
                for (int j = i; j < tot; ++j)
                    fmon[fk][fcol++] = fvals[i] * fvals[j] % P;
        }

        i64 J[68][10] = {{0}};
        int nb = 0;
        bool rej[4] = {false, false, false, false};
        for (int fc = 0; fc < nm; ++fc) {
            if (is_piv[fc]) continue;
            i64 vec[68] = {0};
            vec[fc] = 1;
            for (int ri = 0; ri < r; ++ri) vec[piv_col[ri]] = mod(-mat[ri][fc]);
            for (int fk = 0; fk < 4; ++fk) {
                i64 feval = 0;
                for (int c = 0; c < nm; ++c) feval = (feval + vec[c] * fmon[fk][c]) % P;
                if (feval != 0) rej[fk] = true;
            }
            for (int c = 1; c < nm; ++c) {
                if (vec[c] == 0) continue;
                auto [i1, i2] = mons[c];
                if (i2 == -1) {
                    if (i1 >= 3) J[nb][i1 - 3] = mod(J[nb][i1 - 3] + vec[c]);
                } else {
                    if (i1 >= 3) J[nb][i1 - 3] = mod(J[nb][i1 - 3] + vec[c] * vals0[i2]);
                    if (i2 >= 3) J[nb][i2 - 3] = mod(J[nb][i2 - 3] + vec[c] * vals0[i1]);
                }
            }
            ++nb;
        }
        int jr = 0;
        for (int c = 0; c < m && jr < nb; ++c) {
            int piv = -1;
            for (int ri = jr; ri < nb; ++ri) if (J[ri][c] != 0) { piv = ri; break; }
            if (piv == -1) continue;
            for (int cc = c; cc < m; ++cc) std::swap(J[jr][cc], J[piv][cc]);
            i64 iv = INV_TAB[J[jr][c]];
            for (int cc = c; cc < m; ++cc) J[jr][cc] = J[jr][cc] * iv % P;
            for (int ri = 0; ri < nb; ++ri) {
                if (ri != jr && J[ri][c] != 0) {
                    i64 f = J[ri][c];
                    for (int cc = c; cc < m; ++cc) J[ri][cc] = mod(J[ri][cc] - f * J[jr][cc]);
                }
            }
            ++jr;
        }
        return {pole_q, jr, rej[0] && rej[1] && rej[2] && rej[3]};
    };

    int s7a[7] = {0,1,2,3,4,5,6};
    auto r7a = full_analyze(s7a, 7);
    int s7b[7] = {7,8,9,10,11,12,13};
    auto r7b = full_analyze(s7b, 7);

    u64 sq_mask = 0, vp_mask = 0, wp_mask = 0;
    for (int id : {5, 6, 7, 8, 9, 30, 31, 37, 38, 42, 43}) sq_mask |= (1ULL << id);
    for (int id : {2, 12, 16, 18, 20, 28, 34}) vp_mask |= (1ULL << id);
    for (int id : {3, 13, 17, 19, 21, 29, 35}) wp_mask |= (1ULL << id);

    // Incremental 2-stage search: reduce the 45 monomial columns of (t0, c, u, w_a..w_e) ONCE per 5-tuple,
    // record row operations (swap & elimination multipliers), and for each 6th variable w_f apply those
    // exact row operations ONLY to the 10 new monomial columns involving w_f!
    long long tested5 = 0;
    int hits5 = 0;
    long long tested6 = 0;
    int hits6_jr4 = 0;
    int hits6_sound = 0;

    #pragma omp parallel for schedule(dynamic) reduction(+:tested5,hits5,tested6,hits6_jr4,hits6_sound)
    for (int a = 0; a < NP; ++a) {
      for (int b = a+1; b < NP; ++b) {
        for (int c = b+1; c < NP; ++c) {
          for (int d = c+1; d < NP; ++d) {
            for (int e = d+1; e < NP; ++e) {
                u64 msk5 = (1ULL<<a)|(1ULL<<b)|(1ULL<<c)|(1ULL<<d)|(1ULL<<e);
                // Check if ANY f > e can complete msk5 to touch sq, vp, wp:
                u64 rem_mask = (~0ULL) << (e + 1);
                if (e + 1 >= 64) rem_mask = 0;
                bool can5 = (msk5 & sq_mask) && (msk5 & vp_mask) && (msk5 & wp_mask);
                bool can6 = (e + 1 < NP) &&
                            ((msk5 | (rem_mask & ((1ULL<<NP)-1))) & sq_mask) &&
                            ((msk5 | (rem_mask & ((1ULL<<NP)-1))) & vp_mask) &&
                            ((msk5 | (rem_mask & ((1ULL<<NP)-1))) & wp_mask);
                if (!can5 && !can6) continue;

                // Build 45-column matrix for 5-tuple (t0, c, u, w_a, w_b, w_c, w_d, w_e):
                const int idx5[5] = {a, b, c, d, e};
                i64 mat5[56][45];
                i64 base8[56][8];
                for (int s = 0; s < NS_FAST; ++s) {
                    base8[s][0] = trues[s].t0; base8[s][1] = trues[s].c; base8[s][2] = trues[s].u;
                    for (int i = 0; i < 5; ++i) base8[s][3 + i] = trues[s].w[idx5[i]];
                    mat5[s][0] = 1;
                    for (int i = 0; i < 8; ++i) mat5[s][1 + i] = base8[s][i];
                    int col = 9;
                    for (int i = 0; i < 8; ++i)
                        for (int j = i; j < 8; ++j)
                            mat5[s][col++] = base8[s][i] * base8[s][j] % P;
                }

                // Forward eliminate 45 columns while recording row swaps & multipliers!
                int r5 = 0;
                int swap_row[45];
                i64 piv_inv[45];
                i64 mults[45][56];
                for (int col = 0; col < 45 && r5 < NS_FAST; ++col) {
                    int piv = -1;
                    for (int ri = r5; ri < NS_FAST; ++ri) if (mat5[ri][col] != 0) { piv = ri; break; }
                    if (piv == -1) continue;
                    swap_row[r5] = piv;
                    if (piv != r5) {
                        for (int cc = col; cc < 45; ++cc) std::swap(mat5[r5][cc], mat5[piv][cc]);
                    }
                    i64 iv = INV_TAB[mat5[r5][col]];
                    piv_inv[r5] = iv;
                    for (int cc = col; cc < 45; ++cc) mat5[r5][cc] = mat5[r5][cc] * iv % P;
                    for (int ri = r5 + 1; ri < NS_FAST; ++ri) {
                        i64 f = mat5[ri][col];
                        mults[r5][ri] = f;
                        if (f != 0) {
                            mat5[ri][col] = 0;
                            for (int cc = col + 1; cc < 45; ++cc) {
                                i64 v = mat5[ri][cc] - f * mat5[r5][cc] % P;
                                mat5[ri][cc] = v < 0 ? v + P : v;
                            }
                        }
                    }
                    ++r5;
                }

                if (can5) {
                    ++tested5;
                    int nd5 = 45 - r5;
                    if (nd5 - 1 >= 3) {
                        auto res5 = full_analyze(idx5, 5);
                        if (res5.jr >= 3) ++hits5;
                    }
                }

                if (!can6) continue;
                // Note: for 6-tuple, nm = 55, min_nd = 5 => max_rank = 50!
                // If r5 > 50 (impossible since r5 <= 45), skip. We only need rank of remaining 10 columns
                // in rows [r5 .. NS_FAST-1] to be <= 50 - r5!
                int max_extra_rank = 50 - r5;
                for (int f = e + 1; f < NP; ++f) {
                    u64 msk6 = msk5 | (1ULL << f);
                    if (!(msk6 & sq_mask) || !(msk6 & vp_mask) || !(msk6 & wp_mask)) continue;
                    ++tested6;

                    // Build ONLY the 10 new columns involving wf: wf, base8[0..7]*wf, wf^2
                    i64 ext[56][10];
                    for (int s = 0; s < NS_FAST; ++s) {
                        i64 wf = trues[s].w[f];
                        ext[s][0] = wf;
                        for (int i = 0; i < 8; ++i) ext[s][1 + i] = base8[s][i] * wf % P;
                        ext[s][9] = wf * wf % P;
                    }
                    // Replay recorded row operations from the first 45 columns onto ext[0..NS_FAST-1][0..9]!
                    for (int step = 0; step < r5; ++step) {
                        int piv = swap_row[step];
                        if (piv != step) {
                            for (int cc = 0; cc < 10; ++cc) std::swap(ext[step][cc], ext[piv][cc]);
                        }
                        i64 iv = piv_inv[step];
                        for (int cc = 0; cc < 10; ++cc) ext[step][cc] = ext[step][cc] * iv % P;
                        for (int ri = step + 1; ri < NS_FAST; ++ri) {
                            i64 mf = mults[step][ri];
                            if (mf != 0) {
                                for (int cc = 0; cc < 10; ++cc) {
                                    i64 v = ext[ri][cc] - mf * ext[step][cc] % P;
                                    ext[ri][cc] = v < 0 ? v + P : v;
                                }
                            }
                        }
                    }
                    // Eliminate the remaining rows [r5 .. NS_FAST-1] in the 10 columns!
                    int r_ext = 0;
                    bool too_big = false;
                    for (int col = 0; col < 10 && r5 + r_ext < NS_FAST; ++col) {
                        int cur = r5 + r_ext;
                        int piv = -1;
                        for (int ri = cur; ri < NS_FAST; ++ri) if (ext[ri][col] != 0) { piv = ri; break; }
                        if (piv == -1) continue;
                        if (r_ext + 1 > max_extra_rank) { too_big = true; break; }
                        if (piv != cur) {
                            for (int cc = col; cc < 10; ++cc) std::swap(ext[cur][cc], ext[piv][cc]);
                        }
                        i64 iv = INV_TAB[ext[cur][col]];
                        for (int cc = col; cc < 10; ++cc) ext[cur][cc] = ext[cur][cc] * iv % P;
                        for (int ri = cur + 1; ri < NS_FAST; ++ri) {
                            i64 mf = ext[ri][col];
                            if (mf != 0) {
                                ext[ri][col] = 0;
                                for (int cc = col + 1; cc < 10; ++cc) {
                                    i64 v = ext[ri][cc] - mf * ext[cur][cc] % P;
                                    ext[ri][cc] = v < 0 ? v + P : v;
                                }
                            }
                        }
                        ++r_ext;
                    }
                    if (!too_big) {
                        int idx6[6] = {a, b, c, d, e, f};
                        auto res6 = full_analyze(idx6, 6);
                        if (res6.jr >= 4) {
                            ++hits6_jr4;
                            if (res6.rejects_all_fakes) ++hits6_sound;
                        }
                    }
                }
            }
          }
        }
      }
    }

    std::cout << "{\n"
              << "  \"prime\": " << P << ",\n"
              << "  \"pool_size\": " << NP << ",\n"
              << "  \"abc_projective49_7var\": {\"pole_quadrics\": " << r7a.pole_q << ", \"jac_rank\": " << r7a.jr << ", \"rejects_all_fakes\": " << (r7a.rejects_all_fakes ? "true" : "false") << "},\n"
              << "  \"common_scale_7var\": {\"pole_quadrics\": " << r7b.pole_q << ", \"jac_rank\": " << r7b.jr << ", \"rejects_all_fakes\": " << (r7b.rejects_all_fakes ? "true" : "false") << "},\n"
              << "  \"tested_5tuples\": " << tested5 << ",\n"
              << "  \"rank3_5tuples\": " << hits5 << ",\n"
              << "  \"tested_6tuples\": " << tested6 << ",\n"
              << "  \"rank4_6tuples\": " << hits6_jr4 << ",\n"
              << "  \"sound_rank4_6tuples\": " << hits6_sound << "\n"
              << "}\n";
    return (r7a.jr == 7 && r7a.rejects_all_fakes && r7b.jr == 7 && r7b.rejects_all_fakes && hits5 == 0 && hits6_sound == 0) ? 0 : 1;
}
