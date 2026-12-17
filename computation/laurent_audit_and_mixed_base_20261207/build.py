#!/usr/bin/env python3
"""Deterministic pure-stdlib builder for the 86-variable mixed-carrier quartic base system.

Compiles the 14-coordinate mixed-carrier diagonal receiver (one quadratic-field difference
pair Q_n = [n]P on E/Q(sqrt(2)) and two rational-carrier points W_c = [c]P_r, W_j = [j]P_r
on E_r: y^2 = x^3 - 2x), using the 6-coordinate v40 reference chart, the odd-constant
ordinary gate, the 5-coordinate mod-4 scalar gate, and the single-conic / single-pole
native receiver, into an explicit system of integral quadratic equations in 86 rational
variables (21 variables below the 107-variable quartic target before the reduced-index
growth certificate).
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import reduce
from hashlib import sha256
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIXTURE_N = 20


class Poly:
    """Exact sparse polynomial over Q in named coordinates and param (C = 193^N)."""

    def __init__(self, terms=None):
        self.terms = {}
        if terms:
            for k, v in terms.items():
                val = Fraction(v)
                if val:
                    self.terms[k] = val

    @staticmethod
    def const(c):
        return Poly({(0, ()): Fraction(c)})

    @staticmethod
    def sym(name):
        if name == "param":
            return Poly({(1, ()): Fraction(1)})
        return Poly({(0, (name,)): Fraction(1)})

    def _coerce(self, other):
        if isinstance(other, Poly):
            return other
        if isinstance(other, (int, Fraction)):
            return Poly.const(other)
        return None

    def __add__(self, other):
        c = self._coerce(other)
        if c is None:
            return NotImplemented
        out = dict(self.terms)
        for k, v in c.terms.items():
            nv = out.get(k, Fraction(0)) + v
            if nv:
                out[k] = nv
            else:
                out.pop(k, None)
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.terms.items()})

    def __sub__(self, other):
        c = self._coerce(other)
        if c is None:
            return NotImplemented
        return self + (-c)

    def __rsub__(self, other):
        c = self._coerce(other)
        if c is None:
            return NotImplemented
        return c + (-self)

    def __mul__(self, other):
        c = self._coerce(other)
        if c is None:
            return NotImplemented
        out = {}
        for (p1, m1), v1 in self.terms.items():
            for (p2, m2), v2 in c.terms.items():
                key = (p1 + p2, tuple(sorted(m1 + m2)))
                nv = out.get(key, Fraction(0)) + v1 * v2
                if nv:
                    out[key] = nv
                else:
                    out.pop(key, None)
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        res = Poly.const(1)
        for _ in range(n):
            res = res * self
        return res


class K:
    """Element a + b * sqrt(2) with Poly components."""

    def __init__(self, a, b=0):
        self.a = a if isinstance(a, Poly) else Poly.const(a)
        self.b = b if isinstance(b, Poly) else Poly.const(b)

    def _coerce(self, other):
        return other if isinstance(other, K) else K(other, 0)

    def __add__(self, other):
        other = self._coerce(other)
        return K(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-self._coerce(other))

    def __rsub__(self, other):
        return self._coerce(other) + (-self)

    def __mul__(self, other):
        if not isinstance(other, K):
            return K(self.a * other, self.b * other)
        return K(self.a * other.a + 2 * self.b * other.b, self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __pow__(self, n):
        if n == 2:
            return self * self
        raise ValueError(n)

    def bar(self):
        return K(self.a, -self.b)


def build():
    coords = []
    seen = set()

    def var(name):
        if name not in seen:
            seen.add(name)
            coords.append(name)
        return Poly.sym(name)

    def kvar(prefix):
        return K(var(prefix + "a"), var(prefix + "b"))

    PARAM = Poly.sym("param")
    raw_rows = []

    def add_row(name, val):
        if isinstance(val, K):
            add_row(name + ".a", val.a)
            add_row(name + ".b", val.b)
            return
        assert isinstance(val, Poly) and val.terms, name
        for (_, mon), _ in val.terms.items():
            assert len(mon) <= 2, (name, mon)
        raw_rows.append((name, val.terms))

    # 1. Input and split-contact scalar (5 coordinates): x1, x37, Y2, F, J.
    x1 = var("x1")
    x37 = var("x37")
    Y2 = var("Y2")
    F_sc = var("F")
    J_sc = var("J")
    K_in = 105 * (3 ** 2) * (7 ** 4) * (2 ** 20)
    c_F = 42 * 337 * 193
    add_row("inputSquare", x1 ** 2 - x37)
    add_row("Y2", Y2 - (2401 + K_in * x37) ** 2)
    # F = c_F * Y * (Y - 1) * (32 Y + 343) = c_F * (32 Y^3 + 311 Y^2 - 343 Y).
    Y_lin = 2401 + K_in * x37
    add_row("F", F_sc - c_F * (32 * Y_lin * Y2 + 311 * Y2 - 343 * Y_lin))
    add_row("J", F_sc * J_sc - 1)

    # 2. v40 6-coordinate reference chart for H in E(K), P = 2 R0 = (a_P, a_P * b_P) (6 coordinates).
    D_E = K(11, -6)
    D_E_inv = K(Fraction(11, 49), Fraction(6, 49))  # (11 + 6*sqrt(2)) / (121 - 72) = (11 + 6*sqrt(2))/49
    a_P = K(Fraction(57, 8), Fraction(-7, 2))
    b_P = K(Fraction(-87, 41), Fraction(129, 164))
    d_P = K(Fraction(2328, 1681), Fraction(-272, 1681))
    S_H = kvar("SH")
    T_H = kvar("TH")
    A_r = kvar("Ar")
    B_r = A_r + S_H + T_H
    E_r = -A_r - T_H - b_P
    V_r = S_H + A_r + b_P
    add_row("ref.AB", A_r * B_r - a_P)
    add_row("ref.EV", E_r * V_r - d_P)
    f_H_quad = (A_r * E_r) * D_E_inv
    f_HmP_quad = (B_r * E_r) * D_E_inv

    # 3. Ordinary weight units (3 coordinates): c_o, u_o, u_o2.
    c_o = var("c_o")
    u_o = var("u_o")
    u_o2 = var("u_o2")
    add_row("unit.c_o", c_o * u_o - 1)
    add_row("unit.u_o2", u_o2 - u_o ** 2)

    # 4. Single translated-secant pair (U_n, V_n) on E(K) with asymmetric weights (12 coordinates):
    #    nF stored = F_n (weight 0), nG stored = u_o * G_n (weight u_o), nd stored = u_o * d_n (weight u_o).
    ns = kvar("ns")
    nt = kvar("nt")
    nF = kvar("nF")
    nG = kvar("nG")
    nh = kvar("nh")
    nd = kvar("nd")
    npi = nh + ns + nt
    add_row("nd1", c_o * nd - npi * nF)
    add_row("nd2", nd - nG * nh)
    add_row("nsum", D_E * (nF + c_o * nG) - (ns - nt) * nh + nt ** 2)
    add_row("nunit", u_o - nd * (ns - nt) + D_E * nF * nG)

    # 5. Two rational-carrier points W_c, W_j on E_r(Q): y^2 = x^3 - 2x in doubled subgroup (8 coordinates).
    gc, gc2, etac, zc = var("gc"), var("gc2"), var("etac"), var("zc")
    gj, gj2, etaj, zj = var("gj"), var("gj2"), var("etaj"), var("zj")
    add_row("Wc.x", gc2 - gc ** 2)
    add_row("Wc.y", etac ** 2 - (gc2 ** 2 - 2))
    add_row("Wc.z", etac * zc + gc)
    add_row("Wj.x", gj2 - gj ** 2)
    add_row("Wj.y", etaj ** 2 - (gj2 ** 2 - 2))
    add_row("Wj.z", etaj * zj + gj)

    # 6. Mixed-carrier positive aggregate A = (1/4) Tr(x(Q_n)) + x(W_c) + x(W_j) (1 coordinate).
    A_agg = var("A")
    tr_half_Qn = (nh * npi).a
    add_row("A", 2 * A_agg - (tr_half_Qn + 2 * gc2 + 2 * gj2))

    # 7. Two cleared ordinary errors on E(K): E0 and inputerror (4 coordinates).
    E0 = kvar("E0")
    add_row("E0", E0 - (S_H * nt.bar() - T_H.bar() * ns))
    N_in = kvar("inputerror")
    g_in = 1 + 2 * (x37 - x1)
    c_gamma_over_F = Fraction(579, 32 * (3 ** 2) * (7 ** 6) * c_F)
    add_row("inputerror", (N_in - ns + 4 * S_H) * J_sc - c_gamma_over_F * g_in * ns)

    # 8. Ordinary gate for 4 reciprocals + 2 errors, normalized to weight u_o2 = c_o^(-2) (16 coordinates).
    H0P = kvar("H0P")
    H0M = kvar("H0M")
    add_row("H0s", H0P + u_o * H0M - 2 * (E0 ** 2))
    add_row("H0d", u_o * H0P - u_o2 * H0M - 2 * (N_in ** 2))
    W_err = kvar("Werr")
    # Packs E0 (5 mod 8), N_in (7 mod 8), and conj(G_n) (2 mod 4, since nG = u_o * G_n) at weight u_o2:
    add_row("Werr", u_o2 * W_err - (u_o2 ** 2 + H0P * H0M + (nG.bar() ** 2)))

    W_ref0 = kvar("Wref0")
    W_ref1 = kvar("Wref1")
    add_row("Wref0", W_ref0 - (u_o + f_H_quad))
    add_row("Wref1", W_ref1 - (u_o + f_HmP_quad.bar()))

    # Since nF = F_n has weight 0, (u_o + nF) = c_o^(-1)*(1 + c_o*F_n) is linear of weight u_o:
    M_ref = kvar("Mref")
    M_012 = kvar("M012")
    W_ord = kvar("Word")
    add_row("Mref", u_o * M_ref - W_ref0 * (u_o + nF))
    add_row("M012", u_o2 * M_012 - M_ref * W_ref1)
    add_row("Word", W_ord - W_err * M_012)

    # 9. Common one-conic & weight masks (15 coordinates).
    t0 = var("t0")
    t1 = var("t1")
    h0, d0, v0 = var("contact0_square"), var("contact0_root"), var("contact0_partial")
    h1, d1, v1 = var("contact1_square"), var("contact1_root"), var("contact1_partial")
    cover = var("cover")
    cover_sq = var("cover_square")
    Hsel = var("Hsel")
    rawinv = var("rawinv")
    ls = var("ls")
    cs = var("cs")
    csinv = var("csinv")

    add_row("aggregate", F_sc * (t1 - t0 + 17) + 6 * ((A_agg + F_sc + J_sc) ** 2))
    add_row("list0.square", h0 * J_sc - 625 * (t0 ** 2))
    add_row("list0.partial", v0 * d0 - (h0 - 576 * F_sc) * (h0 - 1521 * F_sc))
    add_row("list0.cover", d0 * cover - v0 * (h0 - 625 * F_sc))
    add_row("list1.square", h1 * J_sc - 625 * (t1 ** 2))
    add_row("list1.partial", v1 * d1 - (h1 - 576 * F_sc) * (h1 - 1521 * F_sc))
    add_row("list1.cover", d1 * (cover - 1) - v1 * (h1 - 625 * F_sc))
    add_row("cover_square", cover_sq - cover ** 2)
    add_row("Hsel", (16 * cover - 9) * Hsel - 16 * F_sc * (cover_sq - cover))
    add_row("gauge", (256 * cover_sq - 800 * cover + 625) * rawinv - 256 * J_sc * Hsel)
    add_row("lo_weight", c_o * rawinv - ((1 - Hsel) ** 2))
    add_row("ls", F_sc * (1 - ls) - ((d0 + d1) ** 2))
    add_row("ls_weight", cs * rawinv - ls ** 2)
    add_row("csinv", cs * csinv - 1)

    # 10. 5-coordinate mod-4 scalar gate on W_c, W_j + single projective native pole (16 coordinates).
    T_j = var("T_j")
    inv_xc = var("inv_xc")
    inv_xc2 = var("inv_xc2")
    Z_sc = var("Z_sc")
    Sshort = var("Sshort")

    # Since cs * csinv = 1 forces cs != 0, gj * T_j = cs automatically guards gj != 0:
    add_row("sc.T_j", gj * T_j - cs)
    add_row("sc.inv_xc", gc2 * inv_xc - 1)
    add_row("sc.inv_xc2", inv_xc2 - inv_xc ** 2)
    add_row("sc.Z_sc", (PARAM ** 2) * zj * Z_sc - zc)
    # 1 + cs * Sshort = 1 + cs * Z_sc^2 + cs^3 / gj^2 + cs^2 / gc^4 occupies all 4 classes mod 4 at odd v_p(cs):
    add_row("sc.Sshort", Sshort - (Z_sc ** 2 + T_j ** 2 + cs * inv_xc2))

    Psi = kvar("Psi")
    add_row("Psidef", csinv * Psi - W_ord * (csinv + Sshort))

    ord_norm = var("ordinaryNorm")
    ord_s = var("ordinaryS")
    op_P, op_Z = var("ordinaryPole_P"), var("ordinaryPole_Z")
    op_p, op_q = var("ordinaryPole_p"), var("ordinaryPole_q")
    op_X, op_U, op_V = var("ordinaryPole_X"), var("ordinaryPole_U"), var("ordinaryPole_V")

    add_row("ordinaryNorm", ord_norm - (Psi.a ** 2 - 2 * (Psi.b ** 2)))
    add_row("ordinaryPole.s", (ord_s - rawinv) * ord_norm - 2 * u_o2 * Psi.a)
    add_row("ordinaryPole.p", 9 * op_P * rawinv - 7 * (op_p ** 2))
    add_row("ordinaryPole.q", 9 * op_Z * rawinv - 7 * (op_q ** 2))
    add_row("ordinaryPole.x", op_P * op_Z + op_X - 1)
    add_row("ordinaryPole.uv", 9 * op_U * op_V - 9 * (ord_s ** 2) + 7 * rawinv)
    add_row("ordinaryPole.ratio", (op_X + op_P - op_Z) * op_U - (op_X - op_P + op_Z) * op_V)

    assert len(coords) == 86 and coords[0] == "x1", len(coords)
    ren = {v: i + 1 for i, v in enumerate(coords)}
    out_rows = []
    for name, rdict in raw_rows:
        nz = {k: Fraction(v) for k, v in rdict.items() if v}
        cden = math.lcm(*(q.denominator for q in nz.values()))
        ivals = {k: int(cden * q) for k, q in nz.items()}
        cont = reduce(math.gcd, (abs(v) for v in ivals.values()), 0)
        terms = [
            {
                "parameterPower": p_e,
                "monomial": sorted(ren[v] for v in mon),
                "coefficient": str(iv // cont),
            }
            for (p_e, mon), iv in ivals.items()
        ]
        terms.sort(key=lambda t: (t["parameterPower"], t["monomial"]))
        out_rows.append({"name": name, "terms": terms})

    return {
        "variables": len(coords),
        "input": 1,
        "parameter": "C=193^N, N even (base system before reduced-index growth certificate)",
        "coordinates": coords,
        "residuals": out_rows,
    }


def coefficients(rows, parameter):
    polynomial = Counter()
    for row in rows:
        terms = [
            (
                tuple(term["monomial"]),
                int(term["coefficient"]) * (parameter ** term["parameterPower"]),
            )
            for term in row["terms"]
        ]
        for i, (monomial, coefficient) in enumerate(terms):
            assert len(monomial) <= 2
            for j, (other, weight) in enumerate(terms[: i + 1]):
                polynomial[tuple(sorted(monomial + other))] += (
                    coefficient * weight * (1 if i == j else 2)
                )
    return {m: n for m, n in polynomial.items() if n}


def main(write):
    system = build()
    poly = coefficients(system["residuals"], 193 ** FIXTURE_N)
    assert max(map(len, poly)) == 4
    assert poly[(1, 1, 1, 1)] == 1
    assert math.gcd(*poly.values()) == 1
    assert set().union(*map(set, poly)) == set(range(1, system["variables"] + 1))
    sys_txt = json.dumps(system, separators=(",", ":")) + "\n"
    census = {
        "base_variables": system["variables"],
        "headroom_to_107": 107 - system["variables"],
        "residuals": len(system["residuals"]),
        "fixture_exponent": FIXTURE_N,
        "monomials_at_N20": len(poly),
        "coefficient_bits_at_N20": max(abs(v).bit_length() for v in poly.values()),
        "sha256_system_json": sha256(sys_txt.encode("ascii")).hexdigest(),
    }
    for name, body in (
        ("mixed_base86.json", sys_txt),
        ("census.json", json.dumps(census, indent=2) + "\n"),
    ):
        path = HERE / name
        if write:
            path.write_text(body, encoding="ascii")
        else:
            assert path.read_text(encoding="ascii") == body, f"Mismatch in {name}"
    print(json.dumps(census, sort_keys=True))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true")
    main(parser.parse_args().refresh)
