#!/usr/bin/env python3
"""Standalone pure-stdlib verifier for direct_duplication_unrestricted20_21_20261207:
20-variable general (<= 608,436,224 < 2^30) and 21-variable specified (N = 0,
<= 2,909,274,112 < 2^32) defining polynomials for Z in Q.
"""

from fractions import Fraction as Q
from itertools import product
from math import ceil, prod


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
    F6 = 2731722 * r  # 2 * 3 * 7 * 193 * 337 * r
    g = 1 - 2 * X + 2 * X * X
    gam_gen = 1 + Q(337 * F6 * g, 159859578816)
    gam_spec = 1 + (193**6) * (337**6) * (gam_gen - 1)
    assert gam_spec == 1 + Q((193**7) * (337**7) * r * g, (2**5) * 3 * (7**6))
    return Y, r, F6, g, gam_gen, gam_spec


def verify_input_lemma():
    # Verify linear conductor specialization x_sc = 21*X: 105 * 2^20 * (147*X)^2 = 5145 * 2^20 * (21*X)^2
    assert 2268945 == 105 * (147**2) == 5145 * (21**2)
    assert 5145 == 15 * (7**3)
    assert 2731722 == 2 * 3 * 7 * 193 * 337
    assert 159859578816 == (2**6) * (3**2) * (7**7) * 337

    for p in (193, 337):
        for k in range(p):
            Y = (2401 + 2268945 * pow(2, 20, p) * k * k) % p
            r = (Y * (Y - 1) * (32 * Y + 343)) % p
            assert r != 0

    profiles = 0
    for k in range(-300, 301):
        _, _, F6, _, gam_gen, gam_spec = eval_input_polys(k)
        assert F6 > 0 and F6.denominator == 1
        assert vp(F6, 2) == 6 and (int(F6) >> 6) % 8 == 1
        assert vp(F6, 3) == 4 and is_qp_square(F6, 3)
        assert vp(F6, 5) in (2, 4) and is_qp_square(F6, 5)
        assert vp(F6, 7) == 8 and is_qp_square(F6, 7)
        assert vp(F6, 193) == 1 and vp(F6, 337) == 1
        assert gam_gen.denominator == 1 and gam_gen > 0 and gam_gen % 4 == 0
        assert gam_spec.denominator == 1 and gam_spec > 0 and gam_spec % 4 == 0
        assert vp(gam_gen - 1, 7) >= 1 and vp(gam_spec - 1, 7) >= 1
        assert vp(gam_spec - 1, 193) >= 7 and vp(gam_spec - 1, 337) >= 7
        profiles += 1

    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 89, 173, 193, 337):
        for e in range(1, 13):
            for u in (1, -1, 2, 3, p - 1):
                if u % p == 0:
                    continue
                X = Q(u, p**e)
                _, _, F6, _, gam_gen, gam_spec = eval_input_polys(X)
                assert F6 > 0 and gam_gen.denominator > 1 and gam_spec.denominator > 1
                assert vp(gam_gen, p) < 0 and vp(gam_spec, p) < 0
                if p in (193, 337):
                    assert vp(F6, p) == 1 - 6 * e
                profiles += 1

    return profiles


def verify_duplication_and_sum_identities():
    tors = [None, (K2(0, 0), K2(0, 0)), (K2(3, -1), K2(0, 0)), (K2(-3, 1), K2(0, 0))]
    pts = []
    for k in (-5, -4, -3, -2, -1, 1, 2, 3, 4, 5):
        base = ec_mul(k, R0_PT)
        for T in tors:
            Qpt = ec_add(base, T)
            if Qpt is not None and Qpt[1] != K2(0, 0):
                pts.append(Qpt)

    dup_checks = 0
    for Qpt in pts:
        x, y = Qpt
        s = y / x
        assert s.norm() != 0
        assert (s * s * s * s + K2(4) * D_E).norm() > 0
        Q2 = ec_add(Qpt, Qpt)
        x_dup = (s * s * s * s + K2(4) * D_E) / (K2(4) * s * s)
        f_dup = (K2(4) * s * s) / (s * s * s * s + K2(4) * D_E)
        assert x_dup == Q2[0]
        assert f_dup == Q2[0].inv()
        dup_checks += 1

    sum_checks = 0
    for Q1, V1 in product(pts[:14], repeat=2):
        sQ = Q1[1] / Q1[0]
        sV = V1[1] / V1[0]
        if (sQ * sQ - sV * sV).norm() == 0:
            continue
        bQ = Q1[0] + D_E / Q1[0]
        bV = V1[0] + D_E / V1[0]
        U1 = ec_add(Q1, V1)
        xU = (bQ * bV + sQ * sQ * sV * sV + K2(4) * D_E) / (K2(2) * (sQ + sV) * (sQ + sV))
        fU = (bQ * bV - sQ * sQ * sV * sV - K2(4) * D_E) / (K2(2) * D_E * (sQ - sV) * (sQ - sV))
        sU = (sV * bQ - sQ * bV) / (sQ * sQ - sV * sV)
        assert xU == U1[0]
        assert fU == U1[0].inv()
        assert sU == U1[1] / U1[0]
        # Verify base-ring factorization of (sV*bQ - sQ*bV)*(sV*bQ + sQ*bV) across all 4 sign flips of (bQ, bV)
        for epsQ, epsV in product((-1, 1), repeat=2):
            bq_c = bQ if epsQ == 1 else -bQ
            bv_c = bV if epsV == 1 else -bV
            prod_conj = (sV * bq_c - sQ * bv_c) * (sV * bq_c + sQ * bv_c)
            expected = (sQ * sQ - sV * sV) * (sQ * sQ * sV * sV - K2(4) * D_E)
            assert prod_conj == expected
        if (sQ * sQ * sV * sV - K2(4) * D_E).norm() != 0:
            inv_sU = (sV * bQ + sQ * bV) / (sQ * sQ * sV * sV - K2(4) * D_E)
            assert sU * inv_sU == K2(1, 0)
        sum_checks += 1

    # Verify unrationalized K-denominator factoring out of J and K0
    Psi = K2(Q(5, 3), Q(-7, 11))
    L_Psi = K2(Q(13, 5), Q(4, 7))
    assert L_Psi.norm() != 0
    N_Psi = Psi * L_Psi
    Dc_val, Nc_val = Q(17, 1), Q(23, 1)
    J = N_Psi.norm() + L_Psi.norm()
    Tr_NL = (N_Psi * L_Psi.conj()).a * 2
    K0 = Dc_val * J + Nc_val * Tr_NL
    J_phys = Psi.norm() + 1
    K0_phys = Dc_val * J_phys + Nc_val * (Psi.a * 2)
    assert J == L_Psi.norm() * J_phys
    assert K0 == L_Psi.norm() * K0_phys
    assert (K0 * K0 - 7 * Nc_val * Dc_val * J * J) == (L_Psi.norm() ** 2) * (
        K0_phys * K0_phys - 7 * Nc_val * Dc_val * J_phys * J_phys
    )

    return dup_checks, sum_checks


def verify_two_anchors_and_7adic():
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
                acc, b2 = None, P02
                while k2:
                    if k2 & 1:
                        acc = add_m(acc, b2, mod2, d)
                    b2 = add_m(b2, b2, mod2, d)
                    k2 >>= 1
                assert acc[1] % p == 0 and acc[1] % mod2 != 0
                assert (3 * acc[0] * acc[0] - d) % p != 0
            else:
                k2 = ord_p - 1
                acc, b2 = None, P02
                while k2:
                    if k2 & 1:
                        acc = add_m(acc, b2, mod2, d)
                    b2 = add_m(b2, b2, mod2, d)
                    k2 >>= 1
                dx = (acc[0] - P02[0]) % mod2
                assert dx % p == 0 and dx != 0
                assert (acc[1] + P02[1]) % p == 0 and (acc[1] - P02[1]) % p != 0

    P_gen = ec_mul(2, R0_PT)
    x14, _ = ec_mul(14, P_gen)
    m7 = 7**6
    r7 = next(r for r in range(m7) if r % 7 == 3 and (r * r - 2) % m7 == 0)
    depths = [-vp(x14.a + x14.b * Q(root), 7) // 2 for root in (r7, m7 - r7)]
    assert sorted(depths) == [1, 2]
    assert vp(x14.a, 7) == -4 and vp(x14.b, 7) == -4
    assert vp(x14.a * x14.a + x14.b * x14.b, 7) == -8


def verify_degree_ledger_and_endpoint():
    # Coordinate counts (including X and U_enc)
    assert 1 + 14 + 1 + 1 + 2 + 1 == 20
    assert 1 + 14 + 1 + 2 + 2 + 1 == 21

    deg_F = 6
    deg_gam = 8
    deg_Gpt = 4 + 3 * (2 + 4) + 2 * 8
    assert deg_Gpt == 38

    # Base-ring aggregate W_K = x([2]Q_n) + x([2]Q_m) + x([2]Q_z)
    deg_delta_i = 4
    deg_delta_agg = 3 * deg_delta_i  # 12
    deg_NS = (4 + 2) + 2 * deg_delta_i  # 14
    deg_Dt = deg_F + 2 * deg_delta_agg  # 30
    deg_Nt = max(deg_Dt + 1, 2 * deg_F + 2 * deg_delta_agg, deg_F + 2 * deg_NS)  # 36
    deg_Gtilde = 6 * deg_Nt  # 216 (pure base polynomial in R!)
    assert (deg_delta_agg, deg_NS, deg_Dt, deg_Nt, deg_Gtilde) == (12, 14, 30, 36, 216)

    w_R_xi0 = 1 + deg_F + 6  # 13
    w_xi0 = ceil(w_R_xi0 / 2)  # 7
    env_xi0 = 2 * ceil(w_R_xi0 / 4)  # 8

    w_R_xi1 = 1 + deg_F + deg_Gtilde  # 223
    w_xi1 = ceil(w_R_xi1 / 2)  # 112
    env_xi1 = 2 * ceil(w_R_xi1 / 4)  # 112

    results = {}
    for mode in ("general20", "specified21"):
        Nc, Dc = (3, 2) if mode == "general20" else (7, 6)
        Du = (2 if mode == "general20" else 3) + 3 * deg_Dt  # 92 or 93
        Nu = max(
            w_xi0 + (1 if mode == "general20" else 2) + 3 * deg_Dt,
            w_xi1 + (1 if mode == "general20" else 2),
        )  # 113 or 114
        w_Lo = Nc + deg_F  # 9 or 13
        w_Nco = Nc + 2 * w_Lo  # 21 or 33
        w_Dco = Dc + 2 * w_Lo  # 20 or 32
        w_Ls = max(deg_F + 2 * Du, 2 * Nu)  # 226 or 228
        w_Ncs = Nc + 2 * w_Ls  # 455 or 463
        w_Dcs = Dc + 2 * w_Ls  # 454 or 462

        # Unrationalized K-denominator Stage-C weights:
        w_E, d_E_den = max(1 + 1 + 4, 2 + 3), 2 + 2  # (6, 4)
        w_Nin, d_Nin = max(deg_gam + 3, 1 + 2), 2  # (11, 2)
        w_LPell, d_LPell = max(3 + 4, 1 + 6, 1 + 3 + 3), 2 + 4  # (7, 6)
        w_GPell, d_GPell = 2 + 3, 4  # (5, 4)
        w_Hstar, d_Hstar = (
            max(2 * w_LPell + 4, 2 * 3 + 8 + 4, 2 + 16, w_GPell + w_LPell + 6),
            2 * 2 + 2 * 4 + 4,
        )  # (18, 16)
        assert (w_E, d_E_den, w_Nin, d_Nin, w_LPell, d_LPell, w_GPell, d_GPell, w_Hstar, d_Hstar) == (
            6, 4, 11, 2, 7, 6, 5, 4, 18, 16,
        )

        # Factor O_1 over D_co^7 * conj(delta_H)^4 * delta_{n,-}^8 * delta_{n,+}^4 * d_m^4
        w_LO1 = 7 * w_Dco + 8 + 8 + 4 + 8  # 7*w_Dco + 28
        exc_O1 = max(0, 5 + 4 * (w_E - d_E_den), 7 + 4 * (w_E - d_E_den), 2 + 4, 4 + 4 * (4 - 2))
        # Factor O_2 over D_co^7 * d_z^8 * mu_m^8 * mu_n^4 * conj(delta_{H,-})^4 * conj(delta_{H,+})^8
        w_LO2 = 7 * w_Dco + 16 + 32 + 16 + 4 + 8  # 7*w_Dco + 76
        exc_O2 = max(0, 5 + 4 * (w_Hstar - d_Hstar), 7 + 4 * (w_E - d_E_den), 2 + 4, 4 + 4 * (2 - 2))
        # Factor O_3 over D_co^7 * delta_{z,-}^8 * d_n^4 * delta_{m,-}^4
        w_LO3 = 7 * w_Dco + 8 + 8 + 4  # 7*w_Dco + 20
        exc_Bn_Az = max(2 + w_Dco + 2, w_Nco + 4) - (w_Dco + 2)  # 3
        exc_O3 = max(0, 1 + 4 * exc_Bn_Az, 7 + 4 * (w_Nin - d_Nin), 2 + 2 * (4 - 2), 4 + 8)
        assert (exc_O1, exc_O2, exc_O3) == (15, 15, 43)

        w_LO = w_LO1 + w_LO2 + w_LO3
        w_NO = w_LO + exc_O1 + exc_O2 + exc_O3

        # Scalar S(c_s) over D_cs^3 * F_6^8 * q_z^2 * s_{Q_z}^4 * q_m^2
        w_Zr, d_Zr = 2 + 2, 4  # (4, 4)
        w_V, d_V = 4 * 12 + w_Zr, 4 * 6 + d_Zr  # (52, 28)
        w_T, d_T = 4 + 2, 2 + 4  # (6, 6)
        w_LS = 3 * w_Dcs + 2 * d_V + 2 * d_T  # 3*w_Dcs + 68
        exc_S = max(0, 2 + 4, 1 + 2 * (w_V - d_V), 3 + 2 * (w_T - d_T))  # 49
        assert exc_S == 49
        w_NS = w_LS + exc_S

        w_NPsi = w_NO + w_NS
        w_LPsi = w_LO + w_LS
        assert w_NPsi > w_LPsi

        w_J = 2 * w_NPsi
        w_K0 = max(Dc + w_J, Nc + w_NPsi + w_LPsi)
        w_R1 = max(2 * w_K0, Nc + Dc + 2 * w_J)
        assert w_R1 == 4 * w_NPsi + Nc + Dc
        w_Rterm = w_R1 + 2 * max(2 * Dc + 4, 2 * Nc)
        env_term = 2 * ceil(w_Rterm / 4)
        env_others = 42 + env_xi0 + env_xi1 + (0 if mode == "general20" else (2 + env_xi1))
        w_Omega = env_term + env_others
        deg_g = (
            (deg_Gpt + 4 + (Dc + Nc + deg_F) + 6 + deg_Gtilde)
            if mode == "general20"
            else (deg_Gpt + 7 + 2 + (Dc + Nc + deg_F) + 6 + 2 * deg_Gtilde)
        )
        rank = 131072 if mode == "general20" else 524288
        total_deg = rank * (1 + deg_g + w_Omega)
        results[mode] = (w_NPsi, w_LPsi, w_Rterm, w_Omega, deg_g, total_deg)

    assert results["general20"] == (2096, 1974, 8405, 4366, 275, 608436224)
    assert results["specified21"] == (2372, 2250, 9533, 5044, 504, 2909274112)
    assert results["general20"][-1] < 2**30
    assert results["specified21"][-1] < 2**32

    # Certified N = 0 two-anchor (193, 337) rational endpoint with corrected Gamma_+
    Gamma_plus = (2, 3, 5, 7, 11, 13, 17, 19, 23, 37, 41, 89, 173, 193, 337, 2399)
    L_G = prod(Gamma_plus)
    E_G = prod(Q(p + 1, p) for p in Gamma_plus)
    Q0 = 193 * 337
    P_two = Q0**18
    A0 = 2314 * P_two
    B0 = ((Q0**7 + 1) // 2) * A0
    K_sc = 19 * 23 * 89 * 173

    assert set((2, 13, 89, 193, 337)) <= set(Gamma_plus)
    assert (Q(2718, 1000) ** 56) > L_G
    assert K_sc < Q(2718, 1000) ** 16
    assert P_two > 2**287
    assert (Q(271829, 100000) ** 11) < Q0

    A_ord = 8 + 56 * Q(74712001, 10**6) * (2**68) * (3**16) * (5**16) * (7**4) * (L_G**2) * E_G
    assert A_ord < 2**316
    assert 288 * A_ord < Q(2718, 1000) ** 226
    assert (B0**256) > ((288 * A_ord) ** 128) * (Q(10 * (B0**3), A0) ** 65)
    assert 4 * (2**237) * K_sc * 17 + 200 < 2**270
    assert 3 * (2**237) * K_sc * 17 + 25 < 2**270
    assert B0 * B0 > 2**280
    assert 77 * (P_two - 1) > 300 + Q(65, 63) * (1 + 2**270)

    return results


def main():
    n_prof = verify_input_lemma()
    n_dup, n_sum = verify_duplication_and_sum_identities()
    verify_two_anchors_and_7adic()
    res = verify_degree_ledger_and_endpoint()
    print(
        f"PASS: {n_prof} input profiles, {n_dup} duplication checks, {n_sum} sum/conjugate checks, "
        f"corrected Gamma_+ two-anchor N=0 endpoint, "
        f"deg F_20 <= {res['general20'][-1]:,} (< 2^30), "
        f"deg F_21 <= {res['specified21'][-1]:,} (< 2^32)"
    )


if __name__ == "__main__":
    main()
