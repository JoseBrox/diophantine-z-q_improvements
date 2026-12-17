#!/usr/bin/env python3
"""Independent exact stdlib verifier for Package 3:
1. Exact 2-adic formal-logarithm isometry log_{hat E_r}(Z) == Z (mod 2^(5k+2)) and exact
   dyadic entry-depth cancellation -v_2(g_c / g_j) = v_2(c) - v_2(j) on E_r: y^2 = x^3 - 2x.
2. Sharp dyadic clipped quaternion norm bound v_2(N) <= min(2 v_2(phi(g_j)), A_2 + 2 v_2(phi(h))) + 2
   (including sharpness +2 at u_d == 5 mod 8) and dyadic soundness bound
   (D*(-v_2(tau)) - (10 + 3*A_2 + B_2)/2)_+ <= 2*v_2(r).
3. Explicit Dirichlet + Hilbert-reciprocity construction of (a_S, b_S) in Z_{<0}^2 for
   S = {2, 3, 5, 7, 11, 13, 17, 67}, verifying (a_S, b_S)_v = -1 for all v in S u {inf}
   and global Hilbert reciprocity prod_v (a_S, b_S)_v = +1.
4. Pythagorean double-square escape family X(u_k, v_k) = (u_k^4 - 4*v_k^4)/(4*u_k^2*v_k^2),
   exact EDS GCD leakage gcd(B_c^o, B_j^o) = B_{gcd(c, j)}^o on E_r(Q), and 3-coordinate
   rational v40 unit-step reference chart on E_r(Q).
"""
from fractions import Fraction
import math


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


def v_int(n, p):
    assert n != 0
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def vp(q, p):
    q = Fraction(q)
    if q == 0:
        return float("inf")
    return v_int(q.numerator, p) - v_int(q.denominator, p)


def unit_mod(q, p, mod_m):
    q = Fraction(q)
    e = vp(q, p)
    u = q / (Fraction(p) ** e)
    return (u.numerator * pow(u.denominator, -1, mod_m)) % mod_m


def legendre(q, p):
    u = unit_mod(q, p, p)
    r = pow(u, (p - 1) // 2, p)
    return -1 if r == p - 1 else r


def hilbert_symbol(a, b, v):
    a, b = Fraction(a), Fraction(b)
    assert a != 0 and b != 0
    if v == "inf":
        return -1 if (a < 0 and b < 0) else 1
    p = int(v)
    A = vp(a, p)
    B = vp(b, p)
    if p == 2:
        u = unit_mod(a, 2, 8)
        w = unit_mod(b, 2, 8)
        exp = ((u - 1) // 2) * ((w - 1) // 2) + A * ((w * w - 1) // 8) + B * ((u * u - 1) // 8)
        return -1 if (exp % 2) else 1
    s1 = -1 if ((A * B * ((p - 1) // 2)) % 2) else 1
    s2 = legendre(b, p) if (A % 2) else 1
    s3 = legendre(a, p) if (B % 2) else 1
    return s1 * s2 * s3


def add_Er(P1, P2):
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    x1, y1 = P1
    x2, y2 = P2
    if x1 == x2:
        if y1 + y2 == 0:
            return None
        lam = (3 * x1 * x1 - 2) / (2 * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, lam * (x1 - x3) - y1)


def mul_Er(k, P):
    if k == 0:
        return None
    if k < 0:
        x, y = mul_Er(-k, P)
        return (x, -y)
    res = None
    cur = P
    while k:
        if k & 1:
            res = add_Er(res, cur)
        cur = add_Er(cur, cur)
        k >>= 1
    return res


def isqrt_frac(q):
    q = Fraction(q)
    n = math.isqrt(q.numerator)
    d = math.isqrt(q.denominator)
    assert n * n == q.numerator and d * d == q.denominator
    return Fraction(n, d)


def trunc_formal_log_Er(Z, terms=18):
    """Truncated formal logarithm sum_{i=0}^{terms-1} (-1)^i * C(2i, i) * 2^i / (4i + 1) * Z^(4i + 1)."""
    Z = Fraction(Z)
    acc = Fraction(0)
    for i in range(terms):
        coeff = Fraction(((-1) ** i) * math.comb(2 * i, i) * (2 ** i), 4 * i + 1)
        acc += coeff * (Z ** (4 * i + 1))
    return acc


def check_dyadic_formal_log_and_entry_cancellation():
    Pr = (Fraction(9, 4), Fraction(-21, 8))
    assert Pr[1] ** 2 == Pr[0] ** 3 - 2 * Pr[0]
    # Notice v_2(x(Pr)) = -2 => Pr is ALREADY in the dyadic formal group hat E_r(2 Z_2) with v_2(Z(Pr)) = 1!
    Z_Pr = -Pr[0] / Pr[1]
    assert vp(Z_Pr, 2) == 1

    # Verify formal-log congruence log(Z) == Z (mod 2^(5k + 2)) and homomorphism log(Z([m]Pr)) == m * log(Z(Pr)) mod 2^48:
    L1 = trunc_formal_log_Er(Z_Pr, terms=16)
    assert vp(L1 - Z_Pr, 2) >= 5 * 1 + 2

    pairs_checked = 0
    pts = {}
    for m in (2, 4, 6, 8, 10, 12, 16, 20, 24):
        Qm = mul_Er(m, Pr)
        Zm = -Qm[0] / Qm[1]
        k = vp(Zm, 2)
        assert k == 1 + v_int(m, 2)
        Lm = trunc_formal_log_Er(Zm, terms=16)
        assert vp(Lm - Zm, 2) >= 5 * k + 2
        # Exact 2-adic group homomorphism to precision >= 48 bits:
        assert vp(Lm - m * L1, 2) >= 48
        # Doubled-subgroup coordinate g_m:
        gm = isqrt_frac(Qm[0])
        etam = Qm[1] / gm
        assert etam * etam == gm ** 4 - 2 and Zm == -gm / etam
        assert vp(gm, 2) == -k <= -1
        pts[m] = gm

    # Verify exact dyadic entry-depth cancellation -v_2(g_c / g_j) == v_2(c) - v_2(j) = v_2(r) across all pairs:
    for j, gj in pts.items():
        for c, gc in pts.items():
            r = Fraction(c, j)
            assert -vp(gc / gj, 2) == vp(r, 2)
            pairs_checked += 1
    return pairs_checked


def check_dyadic_clipped_quaternion_bounds():
    Pr = (Fraction(9, 4), Fraction(-21, 8))
    g_by_m = {m: isqrt_frac(mul_Er(m, Pr)[0]) for m in (2, 4, 6, 8, 12)}

    def normconst(a):
        a = Fraction(a)
        return Fraction(64) * a / ((1 - a) ** 2)

    def phi(d, z):
        return Fraction(1) / (1 - d * z * z)

    # Explicit +2 tie sharpness check at a = -12, b = -2 ((a, b)_2 = (-3, -2)_2 = -1, A_2 = 8 == 0 mod 4, u_d == 5 mod 8):
    assert hilbert_symbol(-12, -2, 2) == -1
    d_sharp = normconst(-12)
    A2_sharp = vp(d_sharp, 2)
    assert A2_sharp == 8 and unit_mod(d_sharp, 2, 8) == 5
    zt, ht = Fraction(1, 2 ** 7), Fraction(1, 2 ** 5)
    N_tie = phi(d_sharp, zt) ** 2 - d_sharp * (phi(d_sharp, ht) ** 2)
    rhs_min = min(2 * vp(phi(d_sharp, zt), 2), A2_sharp + 2 * vp(phi(d_sharp, ht), 2))
    assert vp(N_tie, 2) == rhs_min + 2
    sharp_plus2_seen = True

    tested = 0
    cands = [Fraction(u) * (Fraction(2) ** e) for u in (-7, -5, -3, -1, 3, 5) for e in (-1, 0, 1)]
    cands = [x for x in cands if x != 1]
    for a in cands:
        for b in cands:
            if hilbert_symbol(a, b, 2) != -1:
                continue
            d = normconst(a)
            e = normconst(b)
            A2 = vp(d, 2)
            B2 = vp(e, 2)
            assert A2 >= 2 and B2 >= 2
            t0 = Fraction(2) * (1 + a) / (1 - a)
            assert vp(t0, 2) >= 0

            for j, gj in g_by_m.items():
                for c, gc in g_by_m.items():
                    h = gc / gj
                    r = Fraction(c, j)
                    fg = phi(d, gj)
                    fh = phi(d, h)
                    assert vp(fg, 2) <= max(0, -A2 - 2 * vp(gj, 2))
                    assert vp(fh, 2) <= max(0, -A2 - 2 * vp(h, 2))
                    N_val = fg * fg - d * fh * fh
                    assert N_val != 0
                    assert vp(N_val, 2) <= min(2 * vp(fg, 2), A2 + 2 * vp(fh, 2)) + 2
                    for t2 in (1, 2, 3, 4, 6, 8):
                        tau = Fraction(1, 2 ** t2)
                        for D in (2, 3):
                            T = t0 + Fraction(256) * (d ** 2) * e * (tau ** (2 * D)) * N_val
                            tested += 1
                            if vp(T, 2) >= 0:
                                lhs = max(Fraction(0), Fraction(D * t2) - Fraction(10 + 3 * A2 + B2, 2))
                                if lhs > 0:
                                    assert vp(r, 2) > 0
                                assert lhs <= 2 * max(0, vp(r, 2)), (a, b, j, c, t2, D, lhs, vp(r, 2))
    assert sharp_plus2_seen, "Expected +2 tie sharpness at u_d == 5 (mod 8) to be witnessed"
    return tested


def check_explicit_fixed_quaternion_S_construction():
    S = [2, 3, 5, 7, 11, 13, 17, 67]
    S_odd = [p for p in S if p != 2]
    if len(S_odd) % 2 == 1:
        q_aux = next(p for p in range(3, 500) if is_prime(p) and p not in S)
        S_prime_odd = S_odd + [q_aux]
    else:
        q_aux = None
        S_prime_odd = list(S_odd)
    assert len(S_prime_odd) % 2 == 0

    a_S = -2 * math.prod(S_prime_odd)
    nonres = {}
    for p in S_prime_odd:
        nonres[p] = next(r for r in range(1, p) if pow(r, (p - 1) // 2, p) == p - 1)

    # Find least prime q_0 not in S' with q_0 == 3 (mod 8) and q_0 == -r_p (mod p) for all p in S'_odd:
    mod_M = 8
    target = 3
    for p in S_prime_odd:
        rp = (-nonres[p]) % p
        # CRT merge (target mod mod_M) and (rp mod p):
        k = ((rp - target) * pow(mod_M, -1, p)) % p
        target = target + mod_M * k
        mod_M *= p

    q_0 = target
    while not (is_prime(q_0) and q_0 not in S_prime_odd and q_0 != 2):
        q_0 += mod_M
    b_S = -q_0

    # Verify (a_S, b_S)_v == -1 for EVERY v in S u {inf}, +1 at q_0, and Hilbert reciprocity = +1:
    all_places = ["inf", 2] + S_prime_odd + [q_0]
    prod_h = 1
    for v in all_places:
        hv = hilbert_symbol(a_S, b_S, v)
        prod_h *= hv
        if v == "inf" or v == 2 or v in S:
            assert hv == -1, (v, hv)
        if v == q_0:
            assert hv == 1, (v, hv)
    assert prod_h == 1
    return a_S, b_S, q_0, q_aux


def check_obstructions_and_rational_v40():
    # 1. Pythagorean double-square family X_k along u^2 - 2*v^2 = 1:
    u, v = 3, 2
    pell_checked = 0
    for k in range(1, 13):
        assert u * u - 2 * v * v == 1
        Xk = Fraction(u ** 4 - 4 * (v ** 4), 4 * (u ** 2) * (v ** 2))
        assert Xk.denominator == (2 * u * v) ** 2
        tau_k = 1 + Xk * Xk
        root_tau = isqrt_frac(tau_k)
        assert root_tau * root_tau == tau_k
        if k % 2 == 1:
            assert v_int(Xk.denominator, 2) == 4
        pell_checked += 1
        u, v = 3 * u + 4 * v, 2 * u + 3 * v

    # 2. Exact EDS GCD identity gcd(B_c^o, B_j^o) == B_{gcd(c, j)}^o on E_r(Q):
    Pr = (Fraction(9, 4), Fraction(-21, 8))
    B_odd = {}
    for m in range(1, 19):
        Qm = mul_Er(m, Pr)
        bm = math.isqrt(Qm[0].denominator)
        assert bm * bm == Qm[0].denominator
        while bm % 2 == 0:
            bm //= 2
        B_odd[m] = bm
    eds_pairs = 0
    for c in range(1, 19):
        for j in range(1, 19):
            assert math.gcd(B_odd[c], B_odd[j]) == B_odd[math.gcd(c, j)]
            eds_pairs += 1

    # 3. 3-coordinate rational v40 unit-step reference chart on E_r(Q):
    D_Er = Fraction(2)
    P2 = mul_Er(2, Pr)
    a_r = P2[0]
    b_r = P2[1] / P2[0]
    d_r = D_Er / a_r
    assert (a_r, b_r, d_r) == (Fraction(12769, 7056), Fraction(7967, 9492), Fraction(14112, 12769))
    for m in (3, 4, 5, 7, 9, 11):
        Hr = mul_Er(m, Pr)
        Hm = add_Er(Hr, (P2[0], -P2[1]))
        SH = Hr[1] / Hr[0]
        TH = Hm[1] / Hm[0]
        fH = Fraction(1) / Hr[0]
        fHm = Fraction(1) / Hm[0]
        Ar = (D_Er * (fH + fHm) + TH * TH) / (SH - TH)
        Br = Ar + SH + TH
        Er = -Ar - TH - b_r
        Vr = SH + Ar + b_r
        assert Ar * Br == a_r and Er * Vr == d_r
        assert Hr[0] == Br * Vr and Hm[0] == Ar * Vr
        assert fH == (Ar * Er) / D_Er and fHm == (Br * Er) / D_Er
    return pell_checked, eds_pairs


def main():
    log_pairs = check_dyadic_formal_log_and_entry_cancellation()
    quat_samples = check_dyadic_clipped_quaternion_bounds()
    a_S, b_S, q_0, q_aux = check_explicit_fixed_quaternion_S_construction()
    pell_checked, eds_pairs = check_obstructions_and_rational_v40()
    print(
        f"PASS: 2-adic formal-log isometry & entry cancellation ({log_pairs} curve pairs); "
        f"dyadic clipped quaternion bound & +2 tie sharpness ({quat_samples} samples); "
        f"explicit fixed S-quaternion (a_S={a_S}, b_S={b_S}, q_0={q_0}, q_aux={q_aux}) verified across S u {{inf}}; "
        f"Pythagorean escape ({pell_checked} Pell steps), EDS GCD identity ({eds_pairs} pairs), and 3-coord rational v40 verified."
    )


if __name__ == "__main__":
    main()
