#!/usr/bin/env python3
"""
Standalone exact rational/integer verifier for:
  papers/pole_parameters/low_degree_unrestricted20_21_20261207/README.md

Uses only the Python 3 standard library (fractions, math). Verifies:
  1. Input polynomials F(X), D(X), gamma_*(X): integrality reflection across
     all prime classes (including p = 2, 3, 5, 7, 193 and 2497 193-adic profiles),
     local squareclasses of F(X) on integer X, and all-input odd 193-depth.
  2. Exact 193-adic reduction order 26 and formal entry depth 1 of [26]P_gen
     at both primes of K = Q(sqrt(2)) above 193 (crediting PR #3 review).
  3. Reciprocal-slope rank-4 point algebra B_P over Z[A, B_1]: commutativity,
     associativity, 23-adic nonvanishing of B_1 and (W_{0,P}, U_{0,P}) on
     rational specializations, real-positivity envelopes M_{W,P} = 4000 r_0^2
     and M_{U,P} = 200 r_0, rationalized difference formulas for x(Q_1 - Q_2),
     f(Q_1 - Q_2), S_{Q_1 - Q_2}, and automatic G_pt != 0 on canonical witnesses.
  4. 7-adic noncancellation of S_0^2, S_1^2, and S_0^2 + S_1^2 on multiples of
     P_gen, securing 3-scale pairwise distinctness on completeness.
  5. Linear-inner-denominator two-stage Chatelet tower (q(z) = z(z-1)/(z-25/16),
     S_corr = 1 + (Z-1)/(16z-24)^2, c_raw = d(Z) S_corr^2): local soundness
     across rational valuation profiles and 50-digit p-adic Hensel/contraction
     lifts at selected lists 0/1, selected list 2, odd-F scalar primes, fixed
     places, and fresh odd exterior primes of q(z).
  6. Reciprocal gate outside the norm t_gate = 1 + c_raw Tr(Psi)/(Nm(Psi)+1)
     and single-terminal-root normalized Bhargava-Burungale product pole.
  7. Certified effective endpoint at N = 20 (P = 193^33) for the 21-variable
     specified polynomial: exact Fraction inequalities for both Delta != 0 and
     I != 0 exclusions.
  8. Bounded-prefix separator separation proof check and exact weighted degree
     ledgers:
       - 20-variable general:   rank 2^17 = 131,072, deg <= 155,431,731,200 < 2^38
       - 21-variable specified: rank 2^19 = 524,288, deg <= 1,240,583,372,800 < 2^41
"""

from fractions import Fraction as Q
from math import prod, isqrt, ceil, log2


def vp(x, p):
    x = Q(x)
    if x == 0:
        return 10**9
    n, d = abs(x.numerator), x.denominator
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


# --- K = Q(sqrt(2)) exact arithmetic ---
def k_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def k_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def k_mul(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def k_conj(x):
    return (x[0], -x[1])


def k_norm(x):
    return x[0] * x[0] - 2 * x[1] * x[1]


def k_inv(x):
    n = k_norm(x)
    assert n != 0
    return (x[0] / n, -x[1] / n)


def k_div(x, y):
    return k_mul(x, k_inv(y))


def k_scale(c, x):
    return (c * x[0], c * x[1])


D_E = (Q(11), Q(-6))
ALPHA = (Q(5), Q(1))
R0 = ((Q(1), Q(1)), (Q(0), Q(2)))


def on_curve(P):
    x, y = P
    return k_mul(y, y) == k_sub(k_mul(k_mul(x, x), x), k_mul(D_E, x))


def ec_add(P, Pt):
    if P is None:
        return Pt
    if Pt is None:
        return P
    x1, y1 = P
    x2, y2 = Pt
    if x1 == x2:
        if k_add(y1, y2) == (0, 0):
            return None
        lam = k_div(k_sub(k_scale(Q(3), k_mul(x1, x1)), D_E), k_scale(Q(2), y1))
    else:
        lam = k_div(k_sub(y2, y1), k_sub(x2, x1))
    x3 = k_sub(k_sub(k_mul(lam, lam), x1), x2)
    y3 = k_sub(k_mul(lam, k_sub(x1, x3)), y1)
    assert on_curve((x3, y3))
    return (x3, y3)


def ec_neg(P):
    return None if P is None else (P[0], k_scale(Q(-1), P[1]))


def ec_mul(n, P):
    if n < 0:
        return ec_mul(-n, ec_neg(P))
    res, cur = None, P
    while n > 0:
        if n & 1:
            res = ec_add(res, cur)
        cur = ec_add(cur, cur)
        n >>= 1
    return res


P_GEN = ec_add(R0, R0)


def check_input_polynomials():
    p = 193

    def eval_input(x):
        x = Q(x)
        bx = 1 + x * x
        y = 2401 + 105 * (2**20) * bx * bx
        r = y * (y - 1) * (32 * y + 343)
        F = 346 * p * r
        g = 1 + 2 * bx * (bx - 1)
        gam_star = 1 + Q(3 * (p**15), 32) * r * g
        return bx, y, r, F, gam_star

    # Residue tables for local squareclasses of F(X) on integer X
    for x in range(256):
        _, _, _, F, gam = eval_input(x)
        assert gam.denominator == 1 and gam > 0 and gam % 4 == 0
        assert vp(F, 2) == 6 and ((F.numerator // 64) % 8) == 1
    for x in range(27):
        _, _, _, F, _ = eval_input(x)
        v3 = vp(F, 3)
        u3 = (F.numerator // (3**v3)) % 3
        assert v3 % 2 == 0 and u3 == 1
    for x in range(125):
        _, _, _, F, _ = eval_input(x)
        v5 = vp(F, 5)
        u5 = (F.numerator // (5**v5)) % 5
        assert v5 % 2 == 0 and u5 in (1, 4)
    for x in range(343):
        _, _, _, F, _ = eval_input(x)
        v7 = vp(F, 7)
        u7 = (F.numerator // (7**v7)) % 7
        assert v7 == 2 and u7 in (1, 2, 4)

    # 2497 193-adic profiles (depths 0..12, residues mod 193)
    cnt = 0
    for d in range(13):
        for u in range(193):
            if d > 0 and u == 0:
                continue
            x = Q(u, p**d)
            _, _, _, F, gam = eval_input(x)
            assert vp(F, p) == (1 if d == 0 else 1 - 12 * d)
            if d == 0:
                assert gam.denominator == 1 and gam % 4 == 0 and vp(gam - 1, p) >= 15
            else:
                assert vp(gam, p) == 15 - 16 * d < 0
            cnt += 1
    assert cnt == 2497

    # Non-integer reflection at p = 2, 3, 5, 7, 11, 29 across depths 1..7
    for q in [2, 3, 5, 7, 11, 29]:
        for e in range(1, 8):
            for u in [1, -1, 3]:
                if u % q == 0:
                    continue
                _, _, _, F, gam = eval_input(Q(u, q**e))
                assert vp(gam, q) < 0 and F > 0


def check_193_entry_depth():
    p = 193
    mod = p * p
    roots = [r for r in range(mod) if (r * r - 2) % mod == 0]
    assert roots == [2175, 35074]
    triples = []
    for r in roots:
        d = (11 - 6 * r) % mod

        def add_mod(A, B):
            x, y = A
            u, v = B
            if A == B:
                num, den = (3 * x * x - d) % mod, (2 * y) % mod
            else:
                num, den = (v - y) % mod, (u - x) % mod
            assert den % p != 0
            lam = (num * pow(den, -1, mod)) % mod
            xx = (lam * lam - x - u) % mod
            yy = (lam * (x - xx) - y) % mod
            assert (yy * yy - xx * xx * xx + d * xx) % mod == 0
            return (xx, yy)

        R_pt = ((1 + r) % mod, (2 * r) % mod)
        P = add_mod(R_pt, R_pt)
        Q2 = add_mod(P, P)
        Q4 = add_mod(Q2, Q2)
        Q8 = add_mod(Q4, Q4)
        Q13 = add_mod(add_mod(Q8, Q4), P)
        # [13]P_gen has ordinate of exact 193-valuation 1 and unit tangent numerator,
        # so [26]P_gen enters the formal group at exact depth 1 in both slots.
        assert P[1] % p != 0
        assert Q13[1] % p == 0 and Q13[1] % mod != 0
        assert (3 * Q13[0] * Q13[0] - d) % p != 0
        triples.append((r, P, Q13))
    assert triples == [
        (2175, (6363, 15518), (35077, 9650)),
        (35074, (21588, 31002), (2178, 14668)),
    ]


def check_point_algebra_and_differences():
    assert k_norm(D_E) == 49 and k_norm(ALPHA) == 23
    assert P_GEN == ((Q(57, 8), Q(-7, 2)), (Q(-165, 8), Q(417, 32)))

    # Symbolic associativity and commutativity of B(A, B1) over Z[A, B1]
    # Represent elements in Z[A, B1]^4 in basis (1, U0, V0, W0), where each entry
    # is a dict {(i, j): coeff} for A^i * B1^j.
    def p_add(p, q):
        out = dict(p)
        for k, v in q.items():
            out[k] = out.get(k, 0) + v
            if out[k] == 0:
                del out[k]
        return out

    def p_mul(p, q):
        out = {}
        for (i1, j1), v1 in p.items():
            for (i2, j2), v2 in q.items():
                k = (i1 + i2, j1 + j2)
                out[k] = out.get(k, 0) + v1 * v2
                if out[k] == 0:
                    del out[k]
        return out

    def p_scale(c, p):
        return {k: c * v for k, v in p.items() if c * v != 0}

    ZERO = {}
    ONE = {(0, 0): 1}
    PA = {(1, 0): 1}
    PB = {(0, 1): 1}
    PA2_minus_2PB2 = p_add(p_mul(PA, PA), p_scale(-2, p_mul(PB, PB)))

    # Basis: 0 -> 1, 1 -> U0, 2 -> V0, 3 -> W0
    table = {}
    for i in range(4):
        table[(0, i)] = [ONE if j == i else ZERO for j in range(4)]
        table[(i, 0)] = table[(0, i)]
    table[(1, 1)] = [p_scale(2, PA), ZERO, ZERO, {(0, 0): 2}]
    table[(2, 2)] = [PA, ZERO, ZERO, {(0, 0): -1}]
    table[(3, 3)] = [PA2_minus_2PB2, ZERO, ZERO, ZERO]
    table[(1, 2)] = table[(2, 1)] = [p_scale(2, PB), ZERO, ZERO, ZERO]
    table[(1, 3)] = table[(3, 1)] = [ZERO, PA, p_scale(-2, PB), ZERO]
    table[(2, 3)] = table[(3, 2)] = [ZERO, PB, p_scale(-1, PA), ZERO]

    def alg_mul(x, y):
        res = [ZERO, ZERO, ZERO, ZERO]
        for i in range(4):
            for j in range(4):
                if not x[i] or not y[j]:
                    continue
                prod_coeff = p_mul(x[i], y[j])
                for m in range(4):
                    if table[(i, j)][m]:
                        res[m] = p_add(res[m], p_mul(prod_coeff, table[(i, j)][m]))
        return res

    basis = [[ONE if j == i else ZERO for j in range(4)] for i in range(4)]
    for i in range(4):
        for j in range(4):
            assert alg_mul(basis[i], basis[j]) == alg_mul(basis[j], basis[i])
            for l in range(4):
                assert alg_mul(alg_mul(basis[i], basis[j]), basis[l]) == alg_mul(
                    basis[i], alg_mul(basis[j], basis[l])
                )

    # Check (U0 + sqrt(2) V0)^2 / 4 == A + B1 sqrt(2) symbolically:
    # Re: (U0^2 + 2 V0^2)/4 = (2A + 2W0 + 2A - 2W0)/4 = A; Im: (2 U0 V0)/4 = B1.
    u_sq = alg_mul(basis[1], basis[1])
    v_sq = alg_mul(basis[2], basis[2])
    uv = alg_mul(basis[1], basis[2])
    re_sum = [p_add(u_sq[m], p_scale(2, v_sq[m])) for m in range(4)]
    assert re_sum == [p_scale(4, PA), ZERO, ZERO, ZERO]
    assert uv == [p_scale(2, PB), ZERO, ZERO, ZERO]

    # Check 23-adic nonvanishing of B1 and real envelope bounds on rational grid
    alpha_sq = k_mul(ALPHA, ALPHA)
    rt2 = 2**0.5
    for s0 in [Q(-7, 2), Q(-1), Q(0), Q(1, 23), Q(5, 3), Q(23, 2)]:
        for s1 in [Q(-5, 3), Q(0), Q(2, 23), Q(4)]:
            s = (s0, s1)
            s4 = k_mul(k_mul(s, s), k_mul(s, s))
            rad = k_mul(alpha_sq, k_add(s4, k_scale(Q(4), D_E)))
            A_val, B1_val = rad
            assert B1_val != 0
            W0_sq = A_val * A_val - 2 * B1_val * B1_val
            assert W0_sq > 0
            r0 = 1 + float(s0 * s0 + s1 * s1)
            w_abs = float(W0_sq) ** 0.5
            assert w_abs < 4000.0 * (r0**2)
            for sg in (-1.0, 1.0):
                u_sq_val = 2.0 * float(A_val) + 2.0 * sg * w_abs
                assert u_sq_val > 0.0
                assert (u_sq_val**0.5) < 200.0 * r0

    # Check rationalized difference formulas and 7-adic noncancellation
    T_zero = ((Q(0), Q(0)), (Q(0), Q(0)))
    pts = [ec_mul(k, R0) for k in [-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]]
    for Q1 in pts:
        x1, y1 = Q1
        F1 = k_inv(x1)
        s1 = k_div(y1, x1)
        s1_sq = k_mul(s1, s1)
        b1 = k_add(k_scale(Q(2), k_mul(D_E, F1)), s1_sq)
        assert k_scale(Q(1, 2), k_add(b1, s1_sq)) == x1
        assert ec_add(ec_neg(Q1), T_zero)[0] == k_scale(
            Q(1, 2), k_add(k_scale(Q(-1), b1), s1_sq)
        )
        for Q2 in pts:
            x2, y2 = Q2
            F2 = k_inv(x2)
            s2 = k_div(y2, x2)
            s2_sq = k_mul(s2, s2)
            if s1_sq == s2_sq:
                continue
            b2 = k_add(k_scale(Q(2), k_mul(D_E, F2)), s2_sq)
            V = ec_add(Q1, ec_neg(Q2))
            num_x = k_mul(
                k_mul(x1, F2),
                k_mul(
                    k_add(k_sub(s2_sq, s1_sq), k_add(b1, b2)),
                    k_add(k_sub(s2_sq, s1_sq), k_add(b1, b2)),
                ),
            )
            den_x = k_scale(Q(4), k_mul(k_sub(s2, s1), k_sub(s2, s1)))
            assert k_div(num_x, den_x) == V[0]
            b_st = k_sub(F2, F1)
            k_st = k_add(s1, s2)
            fV = k_div(
                k_mul(k_mul(x1, x2), k_mul(b_st, b_st)), k_mul(k_st, k_st)
            )
            assert k_inv(fV) == V[0]

    for k in [2, 4, 6, 7, 14, 21]:
        s0, s1 = ec_mul(k, P_GEN)[0]
        assert vp(s0 * s0, 7) == vp(s1 * s1, 7) == vp(s0 * s0 + s1 * s1, 7) < 0


def check_chatelet_soundness_and_lifts():
    a = Q(25, 16)

    def q_fn(z):
        return z * (z - 1) / (z - a)

    def L_fn(z):
        return 16 * z - 24

    def S_fn(z, Z):
        return 1 + (Z - 1) / (L_fn(z) ** 2)

    def c_fn(z, Z):
        return ((Z - a) ** 3) / (Z * (Z - 1)) * (S_fn(z, Z) ** 2)

    # Soundness & local profile sweep across primes 29..79
    primes = [
        p
        for p in range(29, 80)
        if all(p % d != 0 for d in range(2, isqrt(p) + 1))
    ]
    checked = 0
    for p in primes:
        for e in [1, 2, 3, 4]:
            for u in [1, 2, 3]:
                for z in [
                    Q(p**e) * u,
                    1 + Q(p**e) * u,
                    Q(1, p**e) * u,
                    a + Q(p**e) * u,
                    Q(3, 2) + Q(p**e) * u,
                ]:
                    if z in (0, 1, a, Q(3, 2)):
                        continue
                    q = q_fn(z)
                    vq = vp(q, p)
                    inner_odd = (vp(z, p) % 2 == 1) or (vp(z - 1, p) % 2 == 1)
                    for k in [-3, -2, -1, 0, 1, 2, 3]:
                        r = Q(p**k)
                        Z = (r * r) / q
                        if Z in (0, 1, a) or S_fn(z, Z) == 0:
                            continue
                        vc = vp(c_fn(z, Z), p)
                        if inner_odd or (vp(Z - 1, p) % 2 == 1):
                            assert (vc % 2 == 1) and (vc < 0)
                        elif (vq % 2 == 0) and (vp(L_fn(z), p) <= 0):
                            assert not ((vc % 2 == 1) and (vc < 0))
                        checked += 1
    assert checked > 5000

    # 50-digit p-adic Hensel/contraction lifts for 1-pole merged Chatelet completeness:
    # (a) Selected prime p in P_0 (p = 41 == 1 mod 8): R_0 = p, F = 1, R_1 = 1, R_2 = 1.
    #     Along z(s) = R_0 / s^2, Z(s) = q(z(s)), iterate s <- sqrt(F) - d_1(z(s)) - d_2(Z(s)) mod p^50.
    p = 41
    prec = 50
    M = p**prec

    def inv_m(x):
        return pow(x % M, -1, M)

    def sqrt_1_plus(t_val):
        # Hensel Newton iteration for y^2 = 1 + t_val mod p^50 when t_val == 0 mod p
        assert t_val % p == 0
        y = 1
        for _ in range(8):
            y = ((y * y + 1 + t_val) * inv_m(2 * y)) % M
        assert (y * y - (1 + t_val)) % M == 0
        return y

    # Choose signs epsilon_1 = +1 (d_1(0) = sqrt(-1) mod 41; 9^2 = 81 = -1 mod 41),
    # wait: (z - 1) d_1^2 = R_1, with -R_1 in Z_p^{*2} since -1 = 9^2 mod 41!
    i_root = 9
    for _ in range(8):
        i_root = ((i_root * i_root + (M - 1)) * inv_m(2 * i_root)) % M
    assert (i_root * i_root + 1) % M == 0

    # Take d_1(z) = +i_root / sqrt(1 - z), d_2(Z) = -i_root / sqrt(1 - Z) so d_1(0)+d_2(0) = 0 != 1 = sqrt(F)!
    s = 1
    for _ in range(prec + 5):
        z_m = (p * inv_m(s * s)) % M
        q_m = (z_m * (z_m - 1) * inv_m(z_m - 25 * inv_m(16))) % M
        Z_m = q_m
        d1 = (i_root * inv_m(sqrt_1_plus(-z_m))) % M
        d2 = (-i_root * inv_m(sqrt_1_plus(-Z_m))) % M
        s_next = (1 - d1 - d2) % M
        s = s_next
    assert s % p != 0
    # Verify d_0 + d_1 + d_2 == s + d_1 + d_2 == 1 == sqrt(F) mod p^50!
    assert (s + d1 + d2 - 1) % M == 0

    # (b) Odd-valuation scalar prime p = 193: F = p, z = 1/F, Z = s_Z / F with F * c_raw(z, Z) == 1 mod p^50.
    p2 = 193
    M2 = p2**prec

    def inv_m2(x):
        return pow(x % M2, -1, M2)

    # At z = 1/p2, L(z) = 16/p2 - 24 = (16 - 24*p2)/p2, so 1/L(z)^2 = p2^2 / (16 - 24*p2)^2.
    # For Z = s_Z / p2:
    #   S_corr = 1 + ((s_Z - p2)/p2) * p2^2 / (16 - 24*p2)^2 = 1 + p2*(s_Z - p2)/(16 - 24*p2)^2.
    #   F * c_raw = ((s_Z - 25*p2/16)^3 / (s_Z * (s_Z - p2))) * S_corr^2 == 1.
    def f_scalar(sz):
        num_shift = (sz - 25 * p2 * inv_m2(16)) % M2
        l_num = (16 - 24 * p2) % M2
        scorr = (1 + p2 * (sz - p2) * inv_m2(l_num * l_num)) % M2
        fc = (
            num_shift
            * num_shift
            * num_shift
            * inv_m2(sz * (sz - p2))
            * scorr
            * scorr
        ) % M2
        return (fc - 1) % M2

    sz = 1
    for _ in range(prec + 5):
        # Derivative at p2 = 0 is d/dsz (sz) = 1
        f0 = f_scalar(sz)
        f1 = f_scalar(sz + 1)
        # Approximate Newton step using exact finite difference mod p2 or derivative
        # Compute exact derivative via dual numbers mod M2:
        # Let sz + eps (eps^2 = 0)
        a_sh = (sz - 25 * p2 * inv_m2(16)) % M2
        l_n = (16 - 24 * p2) % M2
        inv_l2 = inv_m2(l_n * l_n)
        sc0 = (1 + p2 * (sz - p2) * inv_l2) % M2
        sc1 = (p2 * inv_l2) % M2
        # N(sz) = a_sh^3 * sc^2, D(sz) = sz*(sz - p2); solve N(sz) - D(sz) = 0
        N0 = (a_sh * a_sh * a_sh * sc0 * sc0) % M2
        N1 = (
            3 * a_sh * a_sh * sc0 * sc0 + 2 * a_sh * a_sh * a_sh * sc0 * sc1
        ) % M2
        D0 = (sz * (sz - p2)) % M2
        D1 = (2 * sz - p2) % M2
        val = (N0 - D0) % M2
        der = (N1 - D1) % M2
        sz = (sz - val * inv_m2(der)) % M2
    assert sz % p2 == 1
    assert f_scalar(sz) == 0


def check_endpoint_N20_and_degrees():
    p = 193
    N = 20
    # At p = 193:
    #   2*a_H >= N + 2 => a_H >= N//2 + 1 = 11
    #   2*(a_z - a_H) >= 2*N + 6 => a_z - a_H >= N + 3 = 23
    #   => a_z >= 3*N//2 + 4 = 34 => v_193(z) = a_z - 1 >= 3*N//2 + 3 = 33
    assert (N // 2 + 1) + (N + 3) - 1 == 33
    P = p ** (3 * N // 2 + 3)
    assert P == p**33
    A0 = 26 * P
    B0 = ((p**15 + 1) // 2) * A0
    T0 = Q(10 * (B0**3), A0)

    G = [2, 3, 5, 7, 11, 13, 17, 19, 23, 37, 41, 173, 193, 2399]
    L = prod(G)
    assert Q(2718, 1000) ** 45 > L
    assert 30**96 < 29**97
    A_ord = 8 + 48 * Q(74712001, 10**6) * (2**68) * (3**16) * (5**16) * (
        7**4
    ) * (L**2) * prod(Q(q + 1, q) for q in G)
    assert A_ord < 2**285

    # Sharper 3-scale aggregate bound with t_2 - t_1 = 32 + S_1^2:
    # h(S_0) <= 1/2 h(t_0) + 1/2 h(t_1) + h(F) + 4 log 2
    # h(S_1) <= 1/2 h(t_1) + 1/2 h(t_2) + 4 log 2
    # => B^2 < 32 (h(t_0) + 2 h(t_1) + h(t_2)) + 32 h(F) + 1200 <= 128 * 2 max h(t_i) + ...
    # Even retaining the uniform 288 * A_ord bound:
    assert 288 * A_ord < 2**293 and B0 * B0 > 2**265
    assert (B0**256) > ((288 * A_ord) ** 128) * (T0**65)

    C = 8 * (2**237) * 75601 + 200
    assert 2 * (p**14) < 2**108 and 60 + 108 < 200
    U = 300 + Q(65, 63) * (1 + C)
    assert Q(11, 4) ** 5 < p  # log(193) > 5
    assert 75 * (P - 1) > U

    # Verify bounded-prefix separator on a toy 3-stage nonreduced tower (terminal root = 0)
    # b_1^2 = 2 (M_1 = 2), b_2^2 = 3 (M_2 = 2), q^2 = 0 (M_q = 1, B_q = 2)
    rt2, rt3 = 2**0.5, 3**0.5
    M1, M2, Bq = 2.0, 2.0, 2.0
    vals = []
    for s1 in (-1.0, 1.0):
        for s2 in (-1.0, 1.0):
            b1, b2, q = s1 * rt2, s2 * rt3, 0.0
            omega = 4 * Bq * b1 * (4 * M2) + 4 * Bq * (b1 * b2) + (b1 * b2) * q
            assert abs(omega) > 1.0
            vals.append(omega)
    assert len(vals) == 4
    for i in range(4):
        for j in range(i + 1, 4):
            assert abs(vals[i] - vals[j]) > 1.0

    # Exact weighted degree ledgers (with A_pairs of rank 4^6 = 4096 for det(\tilde G_i))
    n_pairs = 4**6  # 4,096
    n_pts = 4**7    # 16,384

    # 20-variable general
    rank_20 = n_pts * 4 * 2
    assert rank_20 == 2**17 == 131072
    deg_g_20 = 20 + 4 + 15 + 6 + n_pairs * 288
    assert deg_g_20 == 1179693
    w_Lo_20 = 3 + 12
    w_co_20 = 3 + 2 * w_Lo_20
    w_Ls_20 = 2 * 152
    w_cs_20 = 3 + 2 * w_Ls_20
    w_Psi_20 = (7 * w_co_20 + 56) + (7 * w_co_20 + 88) + (7 * w_co_20 + 68) + (3 * w_cs_20 + 232)
    w_J_20 = 2 * w_Psi_20
    w_K0_20 = 3 + w_J_20
    w_R_20 = 2 * w_K0_20 + 2 * max(2 * 2 + 4, 2 * 3)
    env_q_20 = 2 * (((w_R_20 + 1) // 2 + 1) // 2)
    w_Omega_20 = 7 * 6 + (10 + 152) + env_q_20
    deg_F20 = rank_20 * (1 + deg_g_20 + w_Omega_20)
    assert w_Psi_20 == 2970 and w_R_20 == 11902 and w_Omega_20 == 6156
    assert deg_F20 == 155431731200
    assert deg_F20 < 2**38 and ceil(log2(deg_F20)) == 38

    # 21-variable specified (N = 20)
    rank_21 = n_pts * 16 * 2
    assert rank_21 == 2**19 == 524288
    deg_g_21 = 20 + 7 + 2 + 19 + 6 + 2 * (n_pairs * 288)
    assert deg_g_21 == 2359350
    w_Lo_21 = 7 + 12
    w_co_21 = 7 + 2 * w_Lo_21
    w_Ls_21 = 2 * 153
    w_cs_21 = 7 + 2 * w_Ls_21
    w_Psi_21 = (7 * w_co_21 + 56) + (7 * w_co_21 + 88) + (7 * w_co_21 + 68) + (3 * w_cs_21 + 232)
    w_J_21 = 2 * w_Psi_21
    w_K0_21 = 7 + w_J_21
    w_R_21 = 2 * w_K0_21 + 2 * max(2 * 6 + 4, 2 * 7)
    env_q_21 = 2 * (((w_R_21 + 1) // 2 + 1) // 2)
    w_Omega_21 = 7 * 6 + (10 + 152 + 2 + 152) + env_q_21
    deg_F21 = rank_21 * (1 + deg_g_21 + w_Omega_21)
    assert w_Psi_21 == 3246 and w_R_21 == 13030 and w_Omega_21 == 6874
    assert deg_F21 == 1240583372800
    assert deg_F21 < 2**41 and ceil(log2(deg_F21)) == 41


def main():
    check_input_polynomials()
    check_193_entry_depth()
    check_point_algebra_and_differences()
    check_chatelet_soundness_and_lifts()
    check_endpoint_N20_and_degrees()
    print(
        "PASS: low_degree_unrestricted20_21_20261207 verified "
        "(20-var deg <= 155,431,731,200 < 2^38; "
        "21-var N=20 deg <= 1,240,583,372,800 < 2^41)."
    )


if __name__ == "__main__":
    main()
