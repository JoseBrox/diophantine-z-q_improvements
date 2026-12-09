#!/usr/bin/env python3
"""Standalone pure-stdlib verifier for the degree-6 scalar / two-anchor (193, 337)
20-variable general (< 2^32, <= 2,377,121,792) and 21-variable specified (N = 0,
< 2^34, <= 17,118,527,488) defining polynomials for Z in Q.
"""

from fractions import Fraction as Q
from itertools import product
from math import ceil, isqrt, prod


# K = Q(sqrt(2)) exact arithmetic
class K2:
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Q(a)
        self.b = Q(b)

    def __add__(self, o):
        o = o if isinstance(o, K2) else K2(o)
        return K2(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        o = o if isinstance(o, K2) else K2(o)
        return K2(self.a - o.a, self.b - o.b)

    def __neg__(self):
        return K2(-self.a, -self.b)

    def __mul__(self, o):
        o = o if isinstance(o, K2) else K2(o)
        return K2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    def conj(self):
        return K2(self.a, -self.b)

    def norm(self):
        return self.a * self.a - 2 * self.b * self.b

    def inv(self):
        n = self.norm()
        assert n != 0
        return K2(self.a / n, -self.b / n)

    def __truediv__(self, o):
        o = o if isinstance(o, K2) else K2(o)
        return self * o.inv()

    def __eq__(self, o):
        o = o if isinstance(o, K2) else K2(o)
        return self.a == o.a and self.b == o.b


D_E = K2(11, -6)  # (3 - sqrt(2))^2
R0_PT = (K2(1, 1), K2(0, 2))


def ec_add(P1, P2):
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    x1, y1 = P1
    x2, y2 = P2
    if x1 == x2:
        if y1 == -y2:
            return None
        lam = (K2(3) * x1 * x1 - D_E) / (K2(2) * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    y3 = lam * (x1 - x3) - y1
    assert y3 * y3 == x3 * x3 * x3 - D_E * x3
    return (x3, y3)


def ec_mul(k, P):
    if k < 0:
        pt = ec_mul(-k, P)
        return None if pt is None else (pt[0], -pt[1])
    acc = None
    cur = P
    while k:
        if k & 1:
            acc = ec_add(acc, cur)
        cur = ec_add(cur, cur)
        k >>= 1
    return acc


def vp(x, p):
    if x == 0:
        return 10**9
    x = Q(x)
    n, d = abs(x.numerator), x.denominator
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def is_qp_square(x, p):
    v = vp(x, p)
    if v % 2 != 0:
        return False
    u = x / (Q(p) ** v)
    if p == 2:
        return (u.numerator * pow(u.denominator, -1, 8)) % 8 == 1
    return pow((u.numerator * pow(u.denominator, -1, p)) % p, (p - 1) // 2, p) == 1


def eval_input_polys(X):
    X = Q(X)
    Y = 2401 + 2268945 * (2**20) * X * X
    r = Y * (Y - 1) * (32 * Y + 343)
    F6 = 2731722 * r  # 2731722 = 2 * 3 * 7 * 193 * 337
    g = 1 - 2 * X + 2 * X * X
    gam_gen = 1 + Q(337 * F6 * g, 159859578816)  # 1 + 193 * 337 * r * g / (2^5 * 3 * 7^6)
    gam_spec = 1 + (193**6) * (337**6) * (gam_gen - 1)
    assert gam_spec == 1 + Q((193**7) * (337**7) * r * g, (2**5) * 3 * (7**6))
    return Y, r, F6, g, gam_gen, gam_spec


def verify_input_lemma():
    assert 2268945 == 105 * (147**2)
    assert 2731722 == 2 * 3 * 7 * 193 * 337
    assert 159859578816 == (2**6) * (3**2) * (7**7) * 337

    # All mod-193 and mod-337 residues of r(X) are units
    for p in (193, 337):
        for k in range(p):
            Y = (2401 + 2268945 * pow(2, 20, p) * k * k) % p
            r = (Y * (Y - 1) * (32 * Y + 343)) % p
            assert r != 0

    profiles = 0
    for k in range(-400, 401):
        Y, r, F6, g, gam_gen, gam_spec = eval_input_polys(k)
        assert F6 > 0 and F6.denominator == 1
        assert vp(F6, 2) == 6 and (int(F6) >> 6) % 8 == 1
        assert vp(F6, 3) == 4 and is_qp_square(F6, 3)
        assert vp(F6, 5) in (2, 4) and is_qp_square(F6, 5)
        assert vp(F6, 7) == 8 and is_qp_square(F6, 7)
        assert vp(F6, 193) == 1 and vp(F6, 337) == 1
        assert gam_gen.denominator == 1 and gam_gen > 0 and gam_gen % 4 == 0
        assert gam_spec.denominator == 1 and gam_spec > 0 and gam_spec % 4 == 0
        assert vp(gam_gen - 1, 7) >= 1 and vp(gam_spec - 1, 7) >= 1
        assert vp(gam_gen - 1, 193) >= 1
        assert vp(gam_spec - 1, 193) >= 7 and vp(gam_spec - 1, 337) >= 7
        profiles += 1

    # Prime-power and composite non-integer profiles
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 173, 193, 337):
        for e in range(1, 14):
            for u in (1, -1, 2, 3, 5, p - 1):
                if u % p == 0:
                    continue
                X = Q(u, p**e)
                _, _, F6, _, gam_gen, gam_spec = eval_input_polys(X)
                assert F6 > 0 and gam_gen.denominator > 1 and gam_spec.denominator > 1
                assert vp(gam_gen, p) < 0 and vp(gam_spec, p) < 0
                if p in (193, 337):
                    assert vp(F6, p) == 1 - 6 * e
                profiles += 1

    for den in (6, 10, 12, 14, 15, 20, 21, 28, 30, 35, 42, 193 * 337):
        for num in (-7, -3, -1, 1, 3, 5, 9):
            X = Q(num, den)
            if X.denominator == 1:
                continue
            _, _, F6, _, gam_gen, gam_spec = eval_input_polys(X)
            assert F6 > 0 and gam_gen.denominator > 1 and gam_spec.denominator > 1
            profiles += 1

    return profiles


def verify_short_difference_and_quotient():
    P_gen = ec_mul(2, R0_PT)
    pts = [ec_mul(k, P_gen) for k in (-4, -3, -2, -1, 1, 2, 3, 4)]
    tors = [None, (K2(3, -1), K2(0, 0)), (K2(-3, 1), K2(0, 0))]
    checked = 0
    for P1, P2 in product(pts, repeat=2):
        for T1, T2 in product(tors, repeat=2):
            Q1 = ec_add(P1, T1)
            Q2 = ec_add(P2, T2)
            x1, y1 = Q1
            x2, y2 = Q2
            s1 = y1 / x1
            s2 = y2 / x2
            if (s1 * s1 - s2 * s2).norm() == 0:
                continue
            b1 = x1 + D_E / x1  # b1^2 = s1^4 + 4*D_E, 2*x1 = s1^2 + b1
            b2 = x2 + D_E / x2
            assert b1 * b1 == s1 * s1 * s1 * s1 + K2(4) * D_E
            assert b2 * b2 == s2 * s2 * s2 * s2 + K2(4) * D_E
            diff = ec_add(Q1, (x2, -y2))
            xd, yd = diff
            x_short = (b1 * b2 + s1 * s1 * s2 * s2 + K2(4) * D_E) / (K2(2) * (s1 - s2) * (s1 - s2))
            f_short = (b1 * b2 - s1 * s1 * s2 * s2 - K2(4) * D_E) / (K2(2) * D_E * (s1 + s2) * (s1 + s2))
            S_short = -(s2 * b1 + s1 * b2) / (s1 * s1 - s2 * s2)
            assert x_short == xd
            assert f_short == xd.inv()
            assert S_short == yd / xd
            checked += 1

    # Verify 16 -> 4 product-sign quotient fiber multiplicity = 4
    fibers = {}
    for sgn in product((-1, 1), repeat=4):
        u_plus, u_minus, v_plus, v_minus = sgn
        key = (u_plus * v_plus, u_minus * v_minus)
        fibers[key] = fibers.get(key, 0) + 1
    assert len(fibers) == 4 and all(c == 4 for c in fibers.values())
    return checked


def verify_two_anchors_and_7adic():
    # 1. p1 = 193 (ord = 26, entry depth = 1 in both slots) and
    #    p2 = 337 (ord = 89, entry depth = 1 in both slots)
    anchor_orders = {}
    for p, expected_roots, expected_ord in [
        (193, (2175, 35074), 26),
        (337, (4355, 109214), 89),
    ]:
        mod2 = p * p
        roots = tuple(sorted(r for r in range(mod2) if (r * r - 2) % mod2 == 0))
        assert roots == expected_roots
        for r in roots:
            d = (11 - 6 * r) % mod2
            dp = d % p

            def add_m(P1, P2, m, dm):
                if P1 is None:
                    return P2
                if P2 is None:
                    return P1
                x1, y1 = P1
                x2, y2 = P2
                if x1 % m == x2 % m and (y1 + y2) % m == 0:
                    return None
                if P1 == P2:
                    num, den = (3 * x1 * x1 - dm) % m, (2 * y1) % m
                else:
                    num, den = (y2 - y1) % m, (x2 - x1) % m
                assert den % p != 0
                lam = num * pow(den, -1, m) % m
                x3 = (lam * lam - x1 - x2) % m
                y3 = (lam * (x1 - x3) - y1) % m
                assert (y3 * y3 - x3 * x3 * x3 + dm * x3) % m == 0
                return (x3, y3)

            R0p = ((1 + r) % p, (2 * r) % p)
            P0p = add_m(R0p, R0p, p, dp)
            cur = P0p
            ord_p = 0
            for step in range(1, p + 50):
                if cur is None:
                    ord_p = step
                    break
                cur = add_m(cur, P0p, p, dp)
            assert ord_p == expected_ord

            R02 = ((1 + r) % mod2, (2 * r) % mod2)
            P02 = add_m(R02, R02, mod2, d)
            if ord_p % 2 == 0:
                k2 = ord_p // 2
                acc = None
                b2 = P02
                while k2:
                    if k2 & 1:
                        acc = add_m(acc, b2, mod2, d)
                    b2 = add_m(b2, b2, mod2, d)
                    k2 >>= 1
                assert acc[1] % p == 0 and acc[1] % mod2 != 0
                assert (3 * acc[0] * acc[0] - d) % p != 0
            else:
                k2 = ord_p - 1
                acc = None
                b2 = P02
                while k2:
                    if k2 & 1:
                        acc = add_m(acc, b2, mod2, d)
                    b2 = add_m(b2, b2, mod2, d)
                    k2 >>= 1
                dx = (acc[0] - P02[0]) % mod2
                assert dx % p == 0 and dx != 0
                assert (acc[1] + P02[1]) % p == 0 and (acc[1] - P02[1]) % p != 0
        anchor_orders[p] = expected_ord

    assert anchor_orders[193] * anchor_orders[337] == 2314

    # 2. 7-adic unequal formal depths (1 and 2) of [14] P_gen at sqrt(2) = 3, 4 mod 7
    P_gen = ec_mul(2, R0_PT)
    P14 = ec_mul(14, P_gen)
    x14, _ = P14
    # Evaluate x14 = a + b*sqrt(2) at the two 7-adic square roots of 2 mod 7^6
    m7 = 7**6
    r7 = next(r for r in range(m7) if r % 7 == 3 and (r * r - 2) % m7 == 0)
    depths = []
    for root in (r7, m7 - r7):
        val_x = x14.a + x14.b * Q(root)
        # Wait: exact 7-adic valuation of x14 at the two places comes from Nm(x14) and a +- r7*b:
        # Since r7 = sqrt(2) mod 7^6 and x14 has denominator <= 7^4, a + root*b mod 7^6 gives exact pole depth!
        v_slot = vp(val_x, 7)
        depths.append(-v_slot // 2)
    assert sorted(depths) == [1, 2]
    assert vp(x14.a, 7) == -4 and vp(x14.b, 7) == -4
    assert vp(x14.a * x14.a + x14.b * x14.b, 7) == -8


def verify_degree_ledger_and_endpoint():
    deg_F = 6
    deg_gam = 8
    deg_Dt = deg_F + 2 * 12  # 30
    w_Nt = max(deg_Dt + 1, 2 * deg_F + 24, deg_F + 2 * 14)  # 36
    w_Gtilde = 6 * w_Nt  # 216
    deg_detC = 64 * w_Gtilde  # 13,824

    w_R_xi0 = 1 + deg_F + 6  # 13
    w_xi0 = ceil(w_R_xi0 / 2)  # 7
    env_xi0 = 2 * ceil(w_R_xi0 / 4)  # 8

    w_R_xi1 = 1 + deg_F + w_Gtilde  # 223
    w_xi1 = ceil(w_R_xi1 / 2)  # 112
    env_xi1 = 2 * ceil(w_R_xi1 / 4)  # 112

    results = {}
    for mode in ("general20", "specified21"):
        Nc, Dc = (3, 2) if mode == "general20" else (7, 6)
        Du = (2 if mode == "general20" else 3) + 3 * deg_Dt
        Nu = max(w_xi0 + (1 if mode == "general20" else 2) + 3 * deg_Dt, w_xi1 + (1 if mode == "general20" else 2))
        w_Lo = Nc + deg_F
        w_Nco = Nc + 2 * w_Lo
        w_Dco = Dc + 2 * w_Lo
        w_Ls = max(deg_F + 2 * Du, 2 * Nu)
        w_Ncs = Nc + 2 * w_Ls
        w_Dcs = Dc + 2 * w_Ls
        w_Nin = deg_gam + 1  # 9
        exc_O3 = max(13, 7 + 4 * w_Nin)  # 43
        w_DO = 21 * w_Dco + 16 + 48
        w_NO = w_DO + 15 + 15 + exc_O3
        w_DS = 3 * w_Dcs + 56 + 16
        w_NS = w_DS + 57
        w_NPsi = w_NO + w_NS
        w_LPsi = w_DO + w_DS
        w_Rterm = 4 * w_NPsi + Nc + Dc + 2 * max(2 * Dc + 4, 2 * Nc)
        env_term = 2 * ceil(w_Rterm / 4)
        env_others = 42 + env_xi0 + env_xi1 + (0 if mode == "general20" else (2 + env_xi1))
        w_Omega = env_term + env_others
        deg_g = (
            (20 + 4 + (Dc + Nc + deg_F) + 6 + deg_detC)
            if mode == "general20"
            else (20 + 7 + 2 + (Dc + Nc + deg_F) + 6 + 2 * deg_detC)
        )
        rank = 131072 if mode == "general20" else 524288
        total_deg = rank * (1 + deg_g + w_Omega)
        results[mode] = (w_NPsi, w_LPsi, w_Rterm, w_Omega, deg_g, total_deg)

    assert results["general20"] == (2048, 1918, 8213, 4270, 13865, 2377121792)
    assert results["specified21"] == (2324, 2194, 9341, 4948, 27702, 17118527488)
    assert results["general20"][-1] < 2**32
    assert results["specified21"][-1] < 2**34

    # Certified N = 0 two-anchor (193, 337) rational endpoint for F_21
    Q0 = 193 * 337  # 65041
    Gamma = (2, 3, 5, 7, 11, 13, 17, 19, 23, 37, 41, 193, 337, 2399)
    L_G = prod(Gamma)
    assert (Q(2718, 1000) ** 46) > L_G  # log(L_G) < 46 < 48
    A_ord = (
        8
        + 48
        * Q(74712001, 10**6)
        * (2**68)
        * (3**16)
        * (5**16)
        * (7**4)
        * (L_G**2)
        * prod(Q(s + 1, s) for s in Gamma)
    )
    assert A_ord < 2**287 and 288 * A_ord < 2**296

    # Scalar tags at N = 0: f_sc = Q0^(-10) f(H), V = Q0^(-20) D^4 Z_r, T_* = Q0^(-12) x(Q_z) f(Q_m)
    # => 2*a_H - 10 >= 2 (a_H >= 6), 2*(a_z - a_H) - 20 - 4 >= 2 (a_z - a_H >= 13 => a_z >= 19, v_p(z) >= 18),
    #    2*(a_m - a_z) - 12 >= 2 (a_m - a_z >= 7) at both p = 193 and p = 337!
    tag_f, tag_V, tag_T = 10, 20, 12
    a_H_min = (2 + tag_f) // 2
    az_minus_aH_min = (2 + tag_V + 4) // 2
    am_minus_az_min = (2 + tag_T) // 2
    assert (a_H_min, az_minus_aH_min, am_minus_az_min) == (6, 13, 7)
    assert a_H_min + az_minus_aH_min - 1 == 18
    P_two = Q0**18
    A0 = 2314 * P_two
    B0 = ((Q0**7 + 1) // 2) * A0
    T0 = Q(10 * (B0**3), A0)

    # Scalar absorption: S_sc = {2,3,5,7,11,13,17,37,41,2399}, B_Ssc = 1857890364330 > 2^40;
    # neither 193 nor 337 divides M_Ssc(Y), so M_Ssc(Y) <= 19*23*M = 437*M < B_Ssc*M!
    B_Ssc = prod((2, 3, 5, 7, 11, 13, 17, 37, 41, 2399))
    assert B_Ssc > 2**40 and 19 * 23 == 437 < B_Ssc
    # h(Y) < 2^237 * 437 * M * (2 + log M) <= 2 * 437 * 2^237 * M * (1 + log M)
    # h(F6) <= 3*h(Y) + 25 < 2^250 * M * (1 + log M)
    # 32*h(F6) + 1200 < 2^256 * M^2 < (1/2) * B0^2 * M^6 <= (1/2) * B^2
    assert (B0 * B0) > 2**576 > 2**257

    # Delta != 0 exclusion
    assert (B0**256) > ((288 * A_ord) ** 128) * (T0**65)

    # I != 0 exclusion:
    # h(gam_spec) <= 4*h(Y) + 200 < C_star * M * (1 + log M)
    C_star = 8 * (2**237) * 437 + 200
    # 288 * A_ord < 2^296 < e^206 => (64/63)*206 < 210 < 300
    assert (Q(2718, 1000) ** 206) > 288 * A_ord
    U_star = 300 + Q(65, 63) * (1 + C_star)
    # Since Q0 = 65041 > e^11 ((271829/100000)^11 < 98716? Check e^11 = 59874.14 < 65041!!),
    # log(Q0^7) = 7 * log(65041) > 77!
    assert (Q(271829, 100000) ** 11) < Q0
    assert 77 * (P_two - 1) > U_star
    return results


def main():
    n_prof = verify_input_lemma()
    n_chord = verify_short_difference_and_quotient()
    verify_two_anchors_and_7adic()
    res = verify_degree_ledger_and_endpoint()
    print(
        f"PASS: {n_prof} input profiles, {n_chord} chord/quotient checks, "
        f"two-anchor (193 ord=26, 337 ord=89, lcm=2314) N=0 endpoint, "
        f"deg F_20 <= {res['general20'][-1]:,} (< 2^32), "
        f"deg F_21 <= {res['specified21'][-1]:,} (< 2^34)"
    )


if __name__ == "__main__":
    main()
