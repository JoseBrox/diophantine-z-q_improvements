#!/usr/bin/env python3
"""Independent exact audit of:
1. 19658d6 & a60f52b (47-variable conditional-on-Alpoge quartic, etale-polar bidegree compensation,
   effective bounded-hypersurface ramified-cover exclusion, five-step pullback discrepancy margin,
   and 7-witness common-scale pole + merged-square p=41 counterexample).
2. b42f6d4 (102-107 variable quotient compression boundary strata and dyadic progression).
3. Six-register contact compression barriers (homothetic disjoint-radii y = lambda*x collapse inside
   Vojta Data.exceptional, and asymmetric 8-by-4 fixed-x height deficit).

Uses standard-library exact integer and Fraction arithmetic only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import subprocess
from fractions import Fraction
from pathlib import Path


def v_p(q: Fraction, p: int) -> int | None:
    q = Fraction(q)
    if q == 0:
        return None
    num, den = abs(q.numerator), q.denominator
    val = 0
    while num % p == 0:
        num //= p
        val += 1
    while den % p == 0:
        den //= p
        val -= 1
    return val


def dyadic_class(q: Fraction) -> tuple[int, int]:
    q = Fraction(q)
    assert q != 0
    v2 = v_p(q, 2)
    assert v2 is not None
    u = q * (Fraction(2) ** (-v2))
    return v2, (u.numerator * u.denominator) % 8


def is_rational_square(q: Fraction) -> bool:
    q = Fraction(q)
    if q < 0:
        return False
    if q == 0:
        return True
    rn = math.isqrt(q.numerator)
    rd = math.isqrt(q.denominator)
    return rn * rn == q.numerator and rd * rd == q.denominator


def ec_add(P: tuple[Fraction, Fraction] | None, Q: tuple[Fraction, Fraction] | None, a_coeff: int = -2):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if y1 + y2 == 0:
            return None
        lam = (3 * x1 * x1 + a_coeff) / (2 * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    y3 = lam * (x1 - x3) - y1
    return (x3, y3)


def ec_mul(k: int, P: tuple[Fraction, Fraction], a_coeff: int = -2):
    if k == 0:
        return None
    if k < 0:
        res = ec_mul(-k, P, a_coeff=a_coeff)
        assert res is not None
        return (res[0], -res[1])
    R = None
    A = P
    while k > 0:
        if k & 1:
            R = ec_add(R, A, a_coeff=a_coeff)
        A = ec_add(A, A, a_coeff=a_coeff)
        k >>= 1
    return R


def verify_effective47_margins() -> dict:
    eps = Fraction(1, 10000)

    # 1. Etale-cover margin (19658d6 & a60f52b section 4)
    gamma_etale = Fraction(51, 100)
    margin_etale = (
        Fraction(347, 200)
        - Fraction(13, 4) * gamma_etale
        - Fraction(3, 4) * eps * (1 + 4 * gamma_etale)
    )
    assert margin_etale == Fraction(9659, 125000) and margin_etale > 0

    # Quadratic pencil gap in a60f52b section 4: gamma*(2 - 1/100) - 1 = 149/10000
    pencil_coeff = gamma_etale * (2 - Fraction(1, 100)) - 1
    assert pencil_coeff == Fraction(149, 10000) and pencil_coeff > 0

    # 2. Original off-exceptional threefold margin (19658d6 section 4)
    gamma_orig = (1 + 17 * eps) / (2 - 69 * eps)
    lambda_orig = 1 + 4 * gamma_orig
    assert gamma_orig == Fraction(10017, 19931)
    assert lambda_orig == Fraction(59999, 19931)
    margin_orig = (
        Fraction(347, 200)
        - Fraction(13, 4) * gamma_orig
        - Fraction(3, 4) * eps * lambda_orig
    )
    assert margin_orig == Fraction(80821403, 797240000) and margin_orig > 0

    # 3. Strengthened five-blowup pullback discrepancy margin (a60f52b section 5)
    for ell in (1, 2, 3, 4):
        assert Fraction(ell + 1, ell) >= Fraction(5, 4)
    assert Fraction(4 + 1, 4) == Fraction(5, 4)  # sharp at ell = 4

    a_new = Fraction(8, 5) + Fraction(4, 5) * eps
    b_new = Fraction(84, 5) * eps
    gamma_off = (1 + b_new) / (4 - a_new - 4 * b_new)
    assert gamma_off == Fraction(12521, 29915)
    margin_off_new = (
        Fraction(347, 200)
        - (Fraction(5, 2) + a_new / 4) * gamma_off
        - (3 * eps / 4 + b_new / 4) * (1 + 4 * gamma_off)
    )
    assert margin_off_new == Fraction(622071003, 1196600000) and margin_off_new > 0

    # 4. Finite trace-label margin (h(s) = 4 h(X) + O_t(1) => gamma_fin = 1/4, eps term 0)
    gamma_fin = Fraction(1, 4)
    margin_fin = Fraction(347, 200) - Fraction(13, 4) * gamma_fin
    assert margin_fin == Fraction(369, 400) and margin_fin > 0

    return {
        "etale_cover_margin": f"{margin_etale.numerator}/{margin_etale.denominator}",
        "etale_pencil_quadratic_coeff": f"{pencil_coeff.numerator}/{pencil_coeff.denominator}",
        "original_threefold_margin": f"{margin_orig.numerator}/{margin_orig.denominator}",
        "strengthened_five_blowup_margin": f"{margin_off_new.numerator}/{margin_off_new.denominator}",
        "finite_trace_label_margin": f"{margin_fin.numerator}/{margin_fin.denominator}",
    }


def verify_bidegree_compensation_and_cm_hensel() -> dict:
    # Exhaustive check of 249,248 feasible discrete bidegree/cancellation profiles
    profiles = 0
    min_excess = None
    for n in range(1, 9):
        limit = 2 * n + 4
        for d1 in range(limit + 1):
            for d2 in range(limit + 1):
                for e1 in range(min(d1, n) + 1):
                    for b1 in range(e1 + 1):
                        if b1 > 0 and d2 < 2 * n:
                            continue
                        for e2 in range(min(d2, n) + 1):
                            for b2 in range(e2 + 1):
                                if b2 > 0 and d1 < 2 * n:
                                    continue
                                profiles += 1
                                p1_lb = 4 * d1 - 2 * e1 - 2 * b1
                                p2_lb = 4 * d2 - 2 * e2 - 2 * b2
                                excess = (p1_lb + p2_lb) - 2 * (d1 + d2)
                                assert excess >= 0
                                if min_excess is None or excess < min_excess:
                                    min_excess = excess
    assert profiles == 249248
    assert min_excess == 0

    # CM squareclass independence over K(i) = Q(sqrt(2), i):
    # A real element alpha = u + v*sqrt(2) in K is a square in K(i) iff +alpha or -alpha is a square in K.
    # For d = 3 - sqrt(2), d' = 3 + sqrt(2), d*d' = 7:
    # Nm_{K/Q}(+-d) = 7 (not a rational square), Nm_{K/Q}(+-d') = 7 (not a rational square),
    # and +-7 = (a + b*sqrt(2))^2 => a^2 + 2*b^2 = +-7 and 2*a*b = 0 => a^2 = 7 or 2*b^2 = 7 (impossible).
    for norm_val in (7,):
        assert not is_rational_square(Fraction(norm_val))
    for a in range(-10, 11):
        for b in range(-10, 11):
            if 2 * a * b == 0:
                assert a * a + 2 * b * b not in (7, -7)

    # Hensel wild-ramification discriminant exponent check:
    # v_p(disc F) <= d_* - 1 + d_* * floor(log_p(d_*)) < d_* * (1 + d_*)
    hensel_pairs = 0
    for p in (2, 3, 5, 7, 11, 13):
        for d_star in range(1, 201):
            log_p_floor = int(math.log(d_star, p) + 1e-12)
            while p ** (log_p_floor + 1) <= d_star:
                log_p_floor += 1
            while p ** log_p_floor > d_star:
                log_p_floor -= 1
            hensel_ub = d_star - 1 + d_star * log_p_floor
            claimed_ub = d_star * (1 + d_star)
            assert hensel_ub < claimed_ub
            hensel_pairs += 1

    return {
        "bidegree_profiles_checked": profiles,
        "min_bidegree_excess": min_excess,
        "hensel_wild_ramification_pairs_checked": hensel_pairs,
    }


def verify_common_scale_pole_and_merger_obstruction() -> dict:
    # Test completeness lift of common-scale 7-witness pole on Bhargava-Burungale's
    # explicit (j, k, n) = (7, 113, 21) witness:
    # c_bb = 7 / 120? Wait: j = sqf(b), k = sqf(1 - b).
    # Take b = 7 / 120? No, 120 is not a square! We need b = N / Q^2 with sqf(N)=7, sqf(Q^2 - N)=113!
    # Check Q = 11: Q^2 = 121, N = 7? 121 - 7 = 114 (not 113).
    # Solve Q^2 - 7*m^2 = 113*r^2: take m = 4, N = 7 * 16 = 112, Q = 15 => Q^2 = 225, Q^2 - N = 225 - 112 = 113!!
    b = Fraction(112, 225)
    t = Fraction(15, 1)
    R = b * t * t  # R = 112
    assert R == 112 and 1 - b == Fraction(113, 225)
    v2_b, cl2_b = dyadic_class(b)
    assert v2_b == 4 and cl2_b == 7

    # Points from BB Theorem 2.3: (28, 98) in E_21(Q), (23548, 3595130) in E_2373(Q)
    x1, y1, D1 = Fraction(28), Fraction(98), Fraction(21)
    x2, y2, D2 = Fraction(23548), Fraction(3595130), Fraction(2373)
    assert y1 * y1 == x1**3 - D1 * D1 * x1
    assert y2 * y2 == x2**3 - D2 * D2 * x2

    # Construct BB (v, w, z) for z^2 = (1 - b)*(v^4 - b^2)*(w^4 - b^2):
    # x1 = b * r1^2 => r1^2 = 28 / (112/225) = 225/4 => r1 = 15/2
    # x2 = b * r2^2 => r2^2 = 23548 / (112/225) = 210.25 * 225 = (29/2)^2 * 15^2 => r2 = 435/2
    r1 = Fraction(15, 2)
    r2 = Fraction(435, 2)
    assert b * r1 * r1 == x1 and b * r2 * r2 == x2
    v = y1 / (r1 * (x1 - D1))
    w = y2 / (r2 * (x2 - D2))
    radicand = (1 - b) * (v**4 - b**2) * (w**4 - b**2)
    assert is_rational_square(radicand) and radicand > 0

    # Lift to a60f52b common-scale 7-witness system:
    ev = (v * v - b) / (v * v + b)
    av = (2 * v) / (v * v + b)
    ew = (w * w - b) / (w * w + b)
    aw = (2 * w) / (w * w + b)
    U_sq = t * t * (1 - b) / (ev * ew)
    assert is_rational_square(U_sq) and U_sq > 0
    U = Fraction(math.isqrt(U_sq.numerator), math.isqrt(U_sq.denominator))
    V = U * ev
    W = U * ew
    p = U * av / t
    q = U * aw / t
    P = p * p
    Q = q * q
    assert V * W == t * t - R
    assert U * U - V * V == R * P
    assert U * U - W * W == R * Q
    assert P == p * p and Q == q * q

    # Exact p=41 counterexample when P=p^2, Q=q^2 are merged into P*Q = p_merged^2:
    R_bad = Fraction(1, 41)
    t_bad = Fraction(1, 1)
    D_bad = t_bad * t_bad - R_bad
    U_bad = Fraction(0)
    V_bad = Fraction(1)
    W_bad = D_bad
    P_bad = -Fraction(1) / R_bad
    Q_bad = -(D_bad * D_bad) / R_bad
    p_merged = D_bad / R_bad
    assert V_bad * W_bad == t_bad * t_bad - R_bad
    assert U_bad * U_bad - V_bad * V_bad == R_bad * P_bad
    assert U_bad * U_bad - W_bad * W_bad == R_bad * Q_bad
    assert P_bad * Q_bad == p_merged * p_merged
    assert v_p(R_bad / (t_bad * t_bad), 41) == -1  # negative odd valuation accepted!

    return {
        "bb_21_2373_common_scale_lift_verified": True,
        "merged_square_p41_counterexample_verified": True,
    }


def expand_quartic_if_snapshot_present(repo_dir: Path) -> dict:
    try:
        raw = subprocess.check_output(
            ["git", "show", "19658d605845a8061cf4fbfcfb6256665facf520:computation/alpoge_exceptional47_20261208/system-47.json"],
            cwd=repo_dir,
            stderr=subprocess.DEVNULL,
        )
    except Exception:
        return {"snapshot_present": False}

    sha256 = hashlib.sha256(raw).hexdigest()
    sys47 = json.loads(raw)
    assert sys47["variables"] == 47
    assert len(sys47["residuals"]) == 37

    fixtures = []
    for B in (1, 9, 65, 257):
        poly: dict[tuple[int, ...], int] = {}
        for r in sys47["residuals"]:
            terms = [
                (int(t["coefficient"]) * (B ** int(t["parameterPower"])), tuple(sorted(t["monomial"])))
                for t in r["terms"]
            ]
            n_t = len(terms)
            for i in range(n_t):
                ci, mi = terms[i]
                key_ii = tuple(sorted(mi + mi))
                poly[key_ii] = poly.get(key_ii, 0) + ci * ci
                for j in range(i + 1, n_t):
                    cj, mj = terms[j]
                    key_ij = tuple(sorted(mi + mj))
                    poly[key_ij] = poly.get(key_ij, 0) + 2 * ci * cj
        nz = {k: v for k, v in poly.items() if v != 0}
        deg = max(len(k) for k in nz)
        supp = len({idx for k in nz for idx in k})
        max_bits = max(abs(v).bit_length() for v in nz.values())
        assert len(nz) == 1044
        assert deg == 4
        assert supp == 47
        assert nz[(1, 1, 1, 1)] == 1
        assert max_bits == 33
        fixtures.append(
            {
                "B": B,
                "monomials": len(nz),
                "degree": deg,
                "support": supp,
                "x1_fourth_coeff": nz[(1, 1, 1, 1)],
                "max_coeff_bits": max_bits,
            }
        )
    return {
        "snapshot_present": True,
        "system47_sha256": sha256,
        "fixtures": fixtures,
    }


def verify_quotient_b42f6d4_and_contact_barriers() -> dict:
    # 1. Exact replay of E_r: y^2 = x^3 - 2x, P_r = (9/4, -21/8) for quotient compression (b42f6d4)
    P_r = (Fraction(9, 4), Fraction(-21, 8))
    P_prim = (Fraction(-1, 1), Fraction(1, 1))
    assert ec_mul(2, P_prim, a_coeff=-2) == P_r
    multiples_checked = 0
    for j in range(-16, 17):
        if j == 0:
            continue
        W = ec_mul(j, P_r, a_coeff=-2)
        assert W is not None
        xj, yj = W
        assert yj * yj == xj**3 - 2 * xj
        assert is_rational_square(xj)
        gj = Fraction(math.isqrt(xj.numerator), math.isqrt(xj.denominator))
        etaj = yj / gj
        assert gj * gj == xj and etaj * etaj == gj**4 - 2
        if abs(j) == 1:
            assert 4 * xj - 9 == 0
        else:
            Hold = yj * (4 * xj - 9)
            Hnew = gj * (4 * xj - 9) / etaj
            assert Hold != 0 and Hnew != 0
            assert dyadic_class(Hold)[1] == dyadic_class(Hnew)[1]
            multiples_checked += 1

    # Check canonical dyadic progression j = 2^(a0 - 1) * u with a0 = 4, u = 3 => j = 24
    W24 = ec_mul(24, P_r, a_coeff=-2)
    assert W24 is not None
    x24, y24 = W24
    g24 = Fraction(math.isqrt(x24.numerator), math.isqrt(x24.denominator))
    eta24 = y24 / g24
    H24 = g24 * (4 * x24 - 9) / eta24
    v2_H24, cl_H24 = dyadic_class(H24)
    assert v2_H24 == -2 and cl_H24 == 1 and H24 < 0
    # Negating gj -> -gj (or j -> -24) makes H_new > 0 with even 2-adic valuation -2 and unit 7 mod 8!
    H24_neg = (-g24) * (4 * x24 - 9) / eta24
    v2_pos, cl_pos = dyadic_class(H24_neg)
    assert H24_neg > 0 and v2_pos == -2 and cl_pos == 7

    # 2. Six-register disjoint-radii homothetic collapse inside Vojta Data.exceptional:
    # R_L = {+-1, +-4, +-7, +-8}, R_R = 100 * R_L = {+-100, +-400, +-700, +-800}
    r_left = [-8, -7, -4, -1, 1, 4, 7, 8]
    r_right = [100 * r for r in r_left]
    assert set(r_left).isdisjoint(r_right)
    diffs = {ry - rx for rx in r_left for ry in r_right}
    assert len(diffs) == 64 and 0 not in diffs  # all 64 cross-differences distinct and nonzero!

    # Yet on the genus-0 line y = 100*x (defined by 100*x - y = 0, total degree 1, 1-norm 101,
    # hence belonging to Data.exceptional(e) for every e >= 101):
    collapsed_samples = 0
    for x_num in range(20, 45):
        x = Fraction(x_num, 3)
        y = 100 * x
        rx, ry = x * x, y * y
        kx = rx * rx - 65 * rx + 424
        ky = ry * ry - 650000 * ry + 42400000000
        P = (kx - 360) * (ky - 36000000000)
        Q = P + 72000000000 * kx + 720 * ky
        assert Q == (kx + 360) * (ky + 36000000000)
        assert P == (10**8) * (kx - 360) ** 2
        assert Q == (10**8) * (kx + 360) ** 2
        if P == 0 or Q == 0:
            continue
        u = (2 * P * Q) / (P + Q)
        # Verify u has NO positive odd valuation at any prime p > 5 (outside gcd(A_-, A_+) | 720 = 2^4*3^2*5)!
        num_u = abs(u.numerator)
        assert num_u > 0
        for p_fixed in (2, 3, 5):
            while num_u % p_fixed == 0:
                num_u //= p_fixed
        rn = math.isqrt(num_u)
        assert rn * rn == num_u  # exact integer square outside {2, 3, 5}!
        collapsed_samples += 1

    # 3. Asymmetric 6-register (8-by-4) fixed-x height deficit check:
    # At fixed x = x0, deg_y(A_y) = 4 gives R_u_coeff = 2 - 2*(1/2) = 1, requiring (2.5 + 1)*gamma < 1 => gamma < 2/7.
    gamma_threshold_8by4 = Fraction(2, 7)
    assert Fraction(51, 100) > gamma_threshold_8by4  # fails 47-quartic etale gamma = 0.51
    assert Fraction(501, 997) > gamma_threshold_8by4  # fails 49-quartic ordinary-abc gamma

    return {
        "quotient_multiples_checked": multiples_checked,
        "quotient_j24_dyadic_class": [v2_pos, cl_pos],
        "disjoint_64_differences_verified": len(diffs),
        "homothetic_line_collapsed_samples": collapsed_samples,
        "asymmetric_8by4_max_gamma": f"{gamma_threshold_8by4.numerator}/{gamma_threshold_8by4.denominator}",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-receipt", type=Path, default=None)
    args = parser.parse_args()

    repo_dir = Path(__file__).resolve().parents[2]
    report = {
        "effective47_margins": verify_effective47_margins(),
        "bidegree_cm_hensel": verify_bidegree_compensation_and_cm_hensel(),
        "common_scale_pole": verify_common_scale_pole_and_merger_obstruction(),
        "system47_expansion": expand_quartic_if_snapshot_present(repo_dir),
        "quotient_and_barriers": verify_quotient_b42f6d4_and_contact_barriers(),
    }
    out_json = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.write_receipt is not None:
        args.write_receipt.write_text(out_json, encoding="utf-8")
    print(out_json, end="")


if __name__ == "__main__":
    main()
