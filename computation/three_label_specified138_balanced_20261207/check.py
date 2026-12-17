#!/usr/bin/env python3
"""Independent pure-stdlib verifier for the 319-bit 138-variable specified quartic."""

from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from math import gcd, isqrt, prod
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
PARENT_JSON = HERE.parent / "three_label_specified141_20261207" / "system.json"
SYS_JSON = HERE / "system.json"
CENSUS_JSON = HERE / "census.json"
EXPANDED_TXT = HERE / "expanded-specified.txt"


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


def parse_literal(text):
    out = {}
    i = 0
    n = len(text)
    tok_re = re.compile(r"([+-]?)([^+-]+)")
    for m in tok_re.finditer(text):
        if m.start() != i:
            raise AssertionError(f"Unparsed gap at {i}")
        i = m.end()
        sgn = -1 if m.group(1) == "-" else 1
        parts = m.group(2).split("*")
        coeff = 1
        mon = []
        for part in parts:
            if part.startswith("x"):
                if "^" in part:
                    v_s, e_s = part[1:].split("^")
                    mon.extend([int(v_s)] * int(e_s))
                else:
                    mon.append(int(part[1:]))
            else:
                coeff *= int(part)
        key = tuple(sorted(mon))
        out[key] = out.get(key, 0) + sgn * coeff
    assert i == n
    return {k: v for k, v in out.items() if v != 0}


def expand_system(sys_data):
    poly = {}
    for row in sys_data["residuals"]:
        terms = [(tuple(t["monomial"]), int(t["coefficient"])) for t in row["terms"]]
        assert all(len(m) <= 2 and t.get("parameterPower", 0) == 0 for m, _ in terms for t in [row["terms"][0]])
        for t in row["terms"]:
            assert len(t["monomial"]) <= 2 and t.get("parameterPower", 0) == 0
        for i, (m1, c1) in enumerate(terms):
            k_diag = tuple(sorted(m1 + m1))
            poly[k_diag] = poly.get(k_diag, 0) + c1 * c1
            for j in range(i + 1, len(terms)):
                m2, c2 = terms[j]
                k_off = tuple(sorted(m1 + m2))
                poly[k_off] = poly.get(k_off, 0) + 2 * c1 * c2
    return {k: v for k, v in poly.items() if v != 0}


def verify_expansion_and_census():
    sys_data = json.loads(SYS_JSON.read_text(encoding="ascii"))
    census = json.loads(CENSUS_JSON.read_text(encoding="ascii"))
    raw_txt = EXPANDED_TXT.read_text(encoding="ascii")

    assert sys_data["variables"] == 138
    assert len(sys_data["coordinates"]) == 138
    assert sys_data["coordinates"][0] == "x1"
    assert len(sys_data["residuals"]) == 116

    poly = expand_system(sys_data)
    parsed = parse_literal(raw_txt)
    assert poly == parsed, "Expanded TXT does not match exact sum of squared residuals"

    support = {v for mon in poly for v in mon}
    max_deg = max(len(mon) for mon in poly)
    max_bits = max(abs(c).bit_length() for c in poly.values())
    g = 0
    for c in poly.values():
        g = gcd(g, abs(c))

    assert support == set(range(1, 139))
    assert max_deg == 4
    assert poly[(1, 1, 1, 1)] == 1
    assert g == 1
    assert len(poly) == 2252
    assert max_bits == 319
    assert len(raw_txt) == 64764
    assert sha256(raw_txt.encode("ascii")).hexdigest() == census["sha256_expanded"]
    assert census["coefficient_bits"] == 319
    assert census["monomials"] == 2252
    assert census["bytes"] == 64764
    return sys_data


def verify_physical_equivalence(sys_data):
    """Verify every row of system.json against the unrescaled physical equations over Q."""
    parent = json.loads(PARENT_JSON.read_text(encoding="ascii"))
    p = Q(193)
    cfg = json.loads(CENSUS_JSON.read_text(encoding="ascii"))["parameters"]
    N = cfg["N"]
    kappa = cfg["kappa"]
    A = cfg["A"]
    B = cfg["B"]
    mgap = cfg["mgap"]
    alpha = cfg["alpha"]
    beta = cfg["beta"]
    rho = cfg["rho"]
    tau = cfg["tau"]
    sigma = cfg["sigma"]
    ep = (2 * N + kappa) // 2
    eu = kappa
    assert (3 * N) // 2 + 1 + A + B == 37
    assert 4 * (N + 1 + A) - alpha == 57 > 0

    coords = sys_data["coordinates"]
    idx = {name: i + 1 for i, name in enumerate(coords)}

    # Build unrescaled physical 138-variable residuals over Q at N=8, A=9, B=15, mgap=7
    # where physical coordinates satisfy:
    #   x50_phys = p^alpha * x50_bal  (except VG2 uses x50_bal directly!)
    #   Zratio_phys = p^beta * Zratio_bal  (x(H)/x(Q_z))
    #   Zerror_phys = p^tau * Zerror_bal   (R^{-1} T_*, T_* = 2^26 3^4 7^2 p^{3N+2-2*mgap} x(Q_z)/x(Q_m))
    #   rinv_old    = p^rho * rinv_bal     (C^2 / R)
    #   R_phys      = p^kappa * R_bal
    #   ScS_phys    = p^kappa * ScS_bal
    #   ScW_phys    = p^sigma * ScW_bal
    #   ScNorm_phys = p^(2*sigma) * ScNorm_bal
    #   sp_p_phys   = p^ep * sp_p_bal, sp_q_phys = p^ep * sp_q_bal
    #   sp_U_phys   = p^eu * sp_U_bal, sp_V_phys = p^eu * sp_V_bal
    del_names = {"outer_shift_inv", "cover_square", "slope_correction"}
    ren = {
        "inner_weight": "inner_inv_weight",
        "inner_root": "inner_scaled_root",
        "correction": "linear_correction",
        "outer_inv_weight": "outer_linear_inv",
    }
    C = p**N
    z_i, M_i, Z_i = idx["cover"], idx["inner_inv_weight"], idx["outer_cover"]
    v_i, S_i, Q_i, c_i = idx["inner_scaled_root"], idx["linear_correction"], idx["outer_linear_inv"], idx["x155"]
    tower_map = {
        "tower.inner": [(Q(16), (z_i, M_i)), (Q(-25), (M_i,)), (Q(-16), (z_i, z_i)), (Q(16), (z_i,))],
        "tower.inner_root": [(Q(1), (M_i, Z_i)), (Q(-1), (v_i, v_i))],
        "tower.correction": [(Q(16), (S_i,)), (Q(-25), ()), (Q(-16), (z_i, Z_i)), (Q(16), (z_i,)), (Q(9), (Z_i,))],
        "tower.outer_inv_weight": [(Q(16), (Z_i, Q_i)), (Q(-25), (Q_i,)), (Q(-16), (Z_i, Z_i)), (Q(16), (Z_i,))],
        "tower.common_weight": [(Q(1), (c_i, Q_i)), (Q(-1), (S_i, S_i))],
    }

    scale = {i: Q(1) for i in range(1, 139)}
    scale[idx["x50"]] = p**alpha
    scale[idx["x51"]] = p**alpha
    scale[idx["Zratioa"]] = p**beta
    scale[idx["Zratiob"]] = p**beta
    scale[idx["Zerrora"]] = p**tau
    scale[idx["Zerrorb"]] = p**tau
    scale[idx["rinv"]] = p**rho
    scale[idx["x86"]] = p**kappa
    scale[idx["ScS"]] = p**kappa
    scale[idx["ScWa"]] = p**sigma
    scale[idx["ScWb"]] = p**sigma
    scale[idx["ScNorm"]] = p ** (2 * sigma)
    scale[idx["scalarPole_p"]] = p**ep
    scale[idx["scalarPole_q"]] = p**ep
    scale[idx["scalarPole_U"]] = p**eu
    scale[idx["scalarPole_V"]] = p**eu

    raw_rows = {}
    for row in parent["residuals"]:
        rname = row["name"]
        if rname in {"tower.outer_shift_inv", "joint.cover_square", "tower.slope_correction"}:
            continue
        d = {}
        if rname in tower_map:
            for coeff, mon in tower_map[rname]:
                k = tuple(sorted(mon))
                d[k] = d.get(k, Q(0)) + coeff
        else:
            for t in row["terms"]:
                mon = tuple(sorted(idx[ren.get(parent["coordinates"][i - 1], parent["coordinates"][i - 1])] for i in t["monomial"]))
                c0 = Q(int(t["coefficient"])) * (C ** t.get("parameterPower", 0))
                if rname.startswith("inputerror."):
                    k_tag = Q(45441143) * (p**mgap)
                    raw_c = int(t["coefficient"])
                    if raw_c == 17540281198:
                        c0 = 2 * k_tag
                    elif raw_c == -17540281198:
                        c0 = -2 * k_tag
                    elif raw_c == -8770288055:
                        c0 = -Q(147456) - k_tag
                elif rname.startswith("zquot.") and any(coords[m - 1].startswith("Zratio") for m in mon):
                    c0 = Q(int(t["coefficient"]))  # Z_phys * pZ = x(H)
                elif rname.startswith("eqquot."):
                    if idx["rinv"] in mon:
                        c0 = Q(int(t["coefficient"])) * (p ** (N + 2 - 2 * mgap))
                    else:
                        c0 = Q(int(t["coefficient"]))
                elif rname.startswith("ScW."):
                    if idx["rinv"] in mon:
                        c0 *= p ** (-4 * A)
                    elif any(coords[m - 1].startswith("Zratio") for m in mon):
                        c0 = Q(int(t["coefficient"])) * (p ** (2 * N - 4 * B))
                    elif any(coords[m - 1].startswith("Zerror") for m in mon):
                        c0 = Q(int(t["coefficient"])) * (p ** (2 * N))
                # Apply invertible coordinate scaling (except VG2 uses balanced x50,x51 directly)
                mult = Q(1)
                for m in mon:
                    if rname.startswith("VG2.") and m in (idx["x50"], idx["x51"]):
                        continue
                    mult *= scale[m]
                d[mon] = d.get(mon, Q(0)) + c0 * mult
        raw_rows[rname] = {k: v for k, v in d.items() if v != 0}

    assert len(raw_rows) == 116
    for row in sys_data["residuals"]:
        rname = row["name"]
        bal = {tuple(t["monomial"]): Q(int(t["coefficient"])) for t in row["terms"]}
        phys = raw_rows[rname]
        assert set(bal.keys()) == set(phys.keys()), f"Monomial support mismatch in {rname}"
        ratios = {phys[k] / bal[k] for k in bal}
        assert len(ratios) == 1, f"Non-proportional scaling in {rname}: {ratios}"
        ratio = ratios.pop()
        assert ratio > 0
        # ratio must be an exact integer power of 193
        e193 = vp(ratio, 193)
        assert ratio == p**e193, f"Unexpected non-193 factor in {rname}: {ratio}"


def verify_arithmetic_and_endpoint():
    p = 193
    N, A, B, mgap = 8, 9, 15, 7
    mu = 2 * N + 1
    mod = p * p
    for r0, r, want in [(52, 2175, (35077, 9650)), (141, 35074, (2178, 14668))]:
        assert r % p == r0 and (r * r - 2) % mod == 0
        d = (11 - 6 * r) % mod

        def add(P_pt, Q_pt):
            x, y = P_pt
            z, w = Q_pt
            n, k = (3 * x * x - d, 2 * y) if P_pt == Q_pt else (w - y, z - x)
            assert k % p != 0
            lam = n * pow(k, -1, mod) % mod
            xx = (lam * lam - x - z) % mod
            yy = (lam * (x - xx) - y) % mod
            assert (yy * yy - xx**3 + d * xx) % mod == 0
            return xx, yy

        R0 = (1 + r, 2 * r)
        P_gen = add(R0, R0)
        Q2 = add(P_gen, P_gen)
        Q4 = add(Q2, Q2)
        Q8 = add(Q4, Q4)
        Q13 = add(add(Q8, Q4), P_gen)
        assert Q13 == want and P_gen[1] % p != 0 and Q13[1] % p == 0
        assert Q13[1] % mod != 0 and (3 * Q13[0] ** 2 - d) % p != 0

    G = (2, 3, 5, 7, 11, 13, 17, 19, 23, 37, 41, 2399, 193, 311, 359)
    K = Q(74712001, 10**6) * (2**68) * (3**16) * (5**16) * (7**4) * (prod(G) ** 2) * prod(Q(s + 1, s) for s in G)
    assert prod(G) < Q(2718, 1000) ** 52
    ps = [s for s in range(29, 101) if all(s % d for d in range(2, isqrt(s) + 1))]
    J = prod(ps)
    E = prod(Q(s + 1, s) for s in ps)
    assert Q(98, 97) ** 448 > 97 and Q(102, 101) ** 448 < 101

    assert N % 2 == 0
    v_kstar = 3 * N + 2 - 2 * mgap  # = 12 at N=8, mgap=7
    assert v_kstar == 12
    assert v_kstar + 2 * mgap > Q(3 * mu, 2)
    assert Q(3 * mu, 2) - v_kstar == Q(27, 2)
    assert N + 1 + A == 18 and N // 2 + 1 + B == 20
    L = p ** (3 * N // 2 + 1 + A + B)
    assert L == p**37
    A0 = 26 * L
    D0 = 2 * A0
    B0 = ((p**mgap + 1) // 2) * A0
    T0 = Q(201, 100) * (B0**3) / D0

    assert T0 < Q(2718, 1000) ** 508 and T0 < (J**4) * (Q(23, 20) ** 1792)
    H = 51 * K * E * 179 * Q(23, 20)
    assert (H**2) * T0 < (Q(9, 10) ** 2) * (B0**4) and 493 < Q(B0**2, 10)
    assert Q(3, 4) * (2 + Q(1, 448)) + Q(1, 100) < 2 and Q(179, 100) > Q(3, 4)
    assert 17 * (3 * (8 + 52 * K) + 5) < B0**2
    Aord = 8 + 128 * K
    assert Aord < 2**306 and 300 * Aord + 5000 < 2**315 and 5000 < Aord
    assert L > 8 * (2**275)
    assert 400 + Q(129, 127) * (2**274) < 2**275
    assert 2 * (p**6) < Q(2718, 1000) ** 33 and 2**273 + 33 < 2**274

    # 3,873 input profiles
    def vals(x):
        Y = 2401 + 105 * (2**20) * x * x
        r = Y * (Y - 1) * (32 * Y + 343)
        g = 1 + 2 * x * (x - 1)
        return Y, r, g, 1 + Q(3 * p, 32) * r * g, 1 + Q(3 * (p**7), 32) * r * g

    cnt = 0
    for x in range(-400, 401):
        Y, r, g, g0, g1 = vals(Q(x))
        assert g0.denominator == g1.denominator == 1
        assert g1 % 4 == 0 and g1 > 0 and vp(g1 - 1, p) >= 7
        assert g1 == (p**6) * g0 + 1 - p**6
        assert 2 * vp(g1 - 1, p) + v_kstar > Q(3 * mu, 2)
        cnt += 1
    for depth in range(1, 9):
        for unit in range(-p + 1, p):
            if unit == 0:
                continue
            x = Q(unit, p**depth)
            Y, r, g, g0, g1 = vals(x)
            assert vp(Y, p) == -2 * depth and vp(r, p) == -6 * depth and vp(g, p) == -2 * depth
            assert vp(g1, p) == 7 - 8 * depth < 0
            cnt += 1
    assert cnt == 3873

    # Linear Chatelet tower profiles
    a = Q(25, 16)
    odd = lambda v: v != 10**9 and v % 2 == 1
    q_fn = lambda w: w * (w - 1) / (w - a)
    S_fn = lambda w, W: 1 + (w - Q(9, 16)) * (W - 1)
    c_fn = lambda w, W: (W - a) / (W * (W - 1)) * (S_fn(w, W) ** 2)

    ct = Counter()
    for pr in ps[:6]:
        for e, unit in product(range(1, 4), [1, 2, 3]):
            for w in (Q(pr) ** e * unit, 1 + Q(pr) ** e * unit, Q(pr) ** (-e) * unit, a + Q(pr) ** e * unit):
                if w in (0, 1, a):
                    continue
                vq = vp(q_fn(w), pr)
                inner = odd(vp(w, pr)) or odd(vp(w - 1, pr))
                for k, ru in product(range(-3, 4), [1, 2]):
                    W = ((Q(pr) ** k * ru) ** 2) / q_fn(w)
                    if W in (0, 1, a) or S_fn(w, W) == 0:
                        continue
                    vw, vw1, vc = vp(W, pr), vp(W - 1, pr), vp(c_fn(w, W), pr)
                    assert 16 * S_fn(w, W) == 25 + 16 * W * w - 16 * w - 9 * W
                    ct["identity"] += 1
                    if inner or odd(vw1):
                        assert odd(vc) and vc < 0
                        ct["sound"] += 1
    assert ct["identity"] > 1000 and ct["sound"] > 500
    return cnt, dict(ct)


def main():
    sys_data = verify_expansion_and_census()
    verify_physical_equivalence(sys_data)
    cnt, ct = verify_arithmetic_and_endpoint()
    print(
        f"PASS: 138 variables, 116 quadrics, 2252 monomials, 319-bit max coeff, "
        f"64764 bytes, content 1, full support, 116-row physical equivalence, "
        f"{cnt} input profiles, {ct['identity']} tower profiles, L_*=193^37 endpoint"
    )


if __name__ == "__main__":
    main()
