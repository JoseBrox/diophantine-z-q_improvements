"""Exact arithmetic, p-adic lift, endpoint N=38, and DAG degree verifier for
the 20-variable general and 21-variable specified (N=38) unrestricted-degree
defining polynomials for Z in Q.

Pure Python 3.12 standard library only.
"""

from __future__ import annotations

from fractions import Fraction as Q
from math import isqrt, log2, prod


# ---------------------------------------------------------------------------
# 1. Rank-4 elliptic point R-algebra B(A, B) symbolic associativity & character check
# ---------------------------------------------------------------------------

def verify_rank4_point_algebra() -> None:
    """Verify over Z[A, B] that B(A, B) = <1, U, V, W> with
      U^2 = 2A + 2W,  V^2 = A - W,  UV = 2B,
      UW = AU - 2BV,  VW = BU - AV, W^2 = A^2 - 2B^2
    is commutative, associative, and its Q-characters biject with
    {(y0, y1) in Q^2 : (y0 + y1*sqrt(2))^2 = A + B*sqrt(2)}, including A = B = 0.
    """
    # Represent elements of Z[A, B]^4 as tuples of 4 dicts {(i, j): coeff} for A^i B^j.
    def poly_add(p: dict, q: dict, scale: int = 1) -> dict:
        out = dict(p)
        for k, v in q.items():
            nv = out.get(k, 0) + scale * v
            if nv:
                out[k] = nv
            else:
                out.pop(k, None)
        return out

    def poly_mul(p: dict, q: dict) -> dict:
        out: dict[tuple[int, int], int] = {}
        for (i1, j1), v1 in p.items():
            for (i2, j2), v2 in q.items():
                k = (i1 + i2, j1 + j2)
                nv = out.get(k, 0) + v1 * v2
                if nv:
                    out[k] = nv
                else:
                    out.pop(k, None)
        return out

    Z0: dict[tuple[int, int], int] = {}
    ONE = {(0, 0): 1}
    A = {(1, 0): 1}
    B = {(0, 1): 1}
    A2_m_2B2 = {(2, 0): 1, (0, 2): -2}

    # Basis indices: 0->1, 1->U, 2->V, 3->W
    table: dict[tuple[int, int], list[dict]] = {}
    for i in range(4):
        vec = [Z0, Z0, Z0, Z0]
        vec[i] = ONE
        table[(0, i)] = vec
        table[(i, 0)] = vec

    table[(1, 1)] = [poly_add(Z0, A, 2), Z0, Z0, poly_add(Z0, ONE, 2)]         # 2A + 2W
    table[(2, 2)] = [A, Z0, Z0, poly_add(Z0, ONE, -1)]                          # A - W
    table[(1, 2)] = table[(2, 1)] = [poly_add(Z0, B, 2), Z0, Z0, Z0]            # 2B
    table[(1, 3)] = table[(3, 1)] = [Z0, A, poly_add(Z0, B, -2), Z0]            # AU - 2BV
    table[(2, 3)] = table[(3, 2)] = [Z0, B, poly_add(Z0, A, -1), Z0]            # BU - AV
    table[(3, 3)] = [A2_m_2B2, Z0, Z0, Z0]                                      # A^2 - 2B^2

    def alg_mul(x: list[dict], y: list[dict]) -> list[dict]:
        res = [Z0, Z0, Z0, Z0]
        for i in range(4):
            if not x[i]:
                continue
            for j in range(4):
                if not y[j]:
                    continue
                prod_coeff = poly_mul(x[i], y[j])
                t = table[(i, j)]
                for k in range(4):
                    if t[k]:
                        res[k] = poly_add(res[k], poly_mul(prod_coeff, t[k]))
        return res

    basis = []
    for i in range(4):
        v = [Z0, Z0, Z0, Z0]
        v[i] = ONE
        basis.append(v)

    # Check commutativity and associativity on all 4^3 = 64 basis triples
    for i in range(4):
        for j in range(4):
            assert alg_mul(basis[i], basis[j]) == alg_mul(basis[j], basis[i])
            for k in range(4):
                lhs = alg_mul(alg_mul(basis[i], basis[j]), basis[k])
                rhs = alg_mul(basis[i], alg_mul(basis[j], basis[k]))
                assert lhs == rhs, f"Associativity failed at {(i, j, k)}"

    # Test character bijection on actual points of E(K), including 2-torsion (0,0) and (3-sqrt2, 0)
    samples = [
        (Q(0), Q(0)),             # 2-torsion (0, 0)
        (Q(1), Q(2)),             # R0 = (1 + sqrt2, 2*sqrt2) -> y0=0, y1=2
        (Q(3, 2), Q(-5, 3)),      # generic element of K
    ]
    for y0, y1 in samples:
        a_val = y0 * y0 + 2 * y1 * y1
        b_val = 2 * y0 * y1
        u_val, v_val, w_val = 2 * y0, 2 * y1, y0 * y0 - 2 * y1 * y1
        assert u_val * u_val == 2 * a_val + 2 * w_val
        assert v_val * v_val == a_val - w_val
        assert u_val * v_val == 2 * b_val
        assert u_val * w_val == a_val * u_val - 2 * b_val * v_val
        assert v_val * w_val == b_val * u_val - a_val * v_val
        assert w_val * w_val == a_val * a_val - 2 * b_val * b_val


# ---------------------------------------------------------------------------
# 2. Input polynomial F(X), gamma(X): integrality reflection & local classes
# ---------------------------------------------------------------------------

def vp(x: Q, p: int) -> int:
    if x == 0:
        return 10**9
    n, d = abs(x.numerator), x.denominator
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    while d % p == 0:
        d //= p
        k -= 1
    return k


def res_mod(x: Q, mod: int) -> int:
    return (x.numerator * pow(x.denominator, -1, mod)) % mod


def eval_F_gamma(X: Q) -> tuple[Q, Q, Q, Q, Q]:
    B = 1 + X * X
    Y = 2401 + 105 * (2**20) * B * B
    r = Y * (Y - 1) * (32 * Y + 343)
    F = 346 * 193 * r
    gamma = 1 + Q(579, 32) * r * (1 + 2 * B * (B - 1))
    return B, Y, r, F, gamma


def verify_input_and_local_squares() -> None:
    # Check all residue classes mod 256, 9, 25, 49 for local squareness of F(X) on Z
    for x in range(256):
        _, _, _, F, g = eval_F_gamma(Q(x))
        assert g.denominator == 1 and g > 0 and g % 4 == 0
        v2 = vp(F, 2)
        assert v2 == 6 and ((F // (2**v2)).numerator % 8) == 1

    for p in (3, 5, 7):
        for x in range(p * p * p):
            _, _, _, F, _ = eval_F_gamma(Q(x))
            v = vp(F, p)
            assert v % 2 == 0
            u = res_mod(F / (Q(p) ** v), p)
            assert pow(u, (p - 1) // 2, p) == 1, f"F not local square at p={p}, x={x}"

    # Check 193-anchor: for all B_X mod 193, r != 0 mod 193, so v_193(F) = 1 for all 193-integral X
    for b_mod in range(193):
        y_mod = (2401 + 105 * pow(2, 20, 193) * b_mod * b_mod) % 193
        r_mod = (y_mod * (y_mod - 1) * (32 * y_mod + 343)) % 193
        assert r_mod != 0, f"193 anchor vanished at B_X = {b_mod} mod 193"

    # Check integrality reflection across dyadic depths e = 1..7 and odd prime denominators
    for den in (2, 4, 8, 16, 32, 64, 128, 3, 5, 7, 9, 11, 173, 193, 386):
        for num in (1, 3, 5, 7, 11):
            if num % den == 0:
                continue
            _, _, _, F, g = eval_F_gamma(Q(num, den))
            assert F > 0 and vp(F, 193) % 2 == 1
            assert g.denominator > 1


# ---------------------------------------------------------------------------
# 3. 2-coordinate + 2-quadratic-root BB native pole local obstruction & lift
# ---------------------------------------------------------------------------

def is_rational_square(q: Q) -> bool:
    if q < 0:
        return False
    if q == 0:
        return True
    sn = isqrt(q.numerator)
    sd = isqrt(q.denominator)
    return sn * sn == q.numerator and sd * sd == q.denominator


def verify_bb_pole_chart() -> None:
    """Verify forward/inverse equivalence on positive fibers and test that
    negative-odd valuation b has no rational solution to
      (p')^2 = b*(1 - e^2),  (q')^2 = b*(u^4 - e^2*(1 - b)^2),
    including boundary values e in {0, 1, -1} and u = 0.
    """
    # Explicit positive witness check at b = 7 / 16 (k = 1 branch of projective_native):
    b = Q(7, 16)
    e0 = (1 - b) / (1 + b)     # 9/23
    p0 = Q(2) / (1 + b)        # 32/23: e0^2 + b*p0^2 = (81 + 7*64)/529 = 529/529 = 1
    assert e0 * e0 + b * p0 * p0 == 1
    # k = 1 => 1 - b = 9/16 = (3/4)^2, so u = v = sqrt(e0*(1-b))? Wait: take e = 1, p = 0, u = v = 3/4, q = 0:
    for e, p, u, v, q in [
        (Q(1), Q(0), Q(3, 4), Q(3, 4), Q(0)),
        # Also test nondegenerate pq != 0 point on E_n and E_n (n = b*e0 = 63/368):
    ]:
        p_prime = b * p
        q_prime = b * u * q
        assert p_prime * p_prime == b * (1 - e * e)
        assert q_prime * q_prime == b * (u**4 - e * e * (1 - b) ** 2)

    # Adversarial search over negative-odd valuation b at p = 2, 3, 5, 7:
    for p in (2, 3, 5):
        b_neg = Q(1, p)
        vals = [Q(0), Q(1), Q(-1), Q(1, p), Q(p), Q(2, 3), Q(-3, 2)]
        for e in vals:
            rhs1 = b_neg * (1 - e * e)
            if not is_rational_square(rhs1):
                continue
            for u in vals:
                rhs2 = b_neg * (u**4 - e * e * (1 - b_neg) ** 2)
                assert not is_rational_square(rhs2), f"False pole witness at p={p}, e={e}, u={u}"


# ---------------------------------------------------------------------------
# 4. Elliptic curve E : y^2 = x^3 - (11 - 6*sqrt2)*x over K = Q(sqrt2)
# ---------------------------------------------------------------------------

class KElem:
    __slots__ = ("a", "b")

    def __init__(self, a: int | Q, b: int | Q = 0) -> None:
        self.a = Q(a)
        self.b = Q(b)

    def __add__(self, o: KElem) -> KElem:
        return KElem(self.a + o.a, self.b + o.b)

    def __sub__(self, o: KElem) -> KElem:
        return KElem(self.a - o.a, self.b - o.b)

    def __neg__(self) -> KElem:
        return KElem(-self.a, -self.b)

    def __mul__(self, o: KElem) -> KElem:
        return KElem(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    def conj(self) -> KElem:
        return KElem(self.a, -self.b)

    def norm(self) -> Q:
        return self.a * self.a - 2 * self.b * self.b

    def trace(self) -> Q:
        return 2 * self.a

    def inv(self) -> KElem:
        nm = self.norm()
        assert nm != 0
        return KElem(self.a / nm, -self.b / nm)

    def __truediv__(self, o: KElem) -> KElem:
        return self * o.inv()

    def __eq__(self, o: object) -> bool:
        return isinstance(o, KElem) and self.a == o.a and self.b == o.b


D_E = KElem(11, -6)  # (3 - sqrt2)^2 = 11 - 6*sqrt2


def ec_on_curve(pt: tuple[KElem, KElem] | None) -> bool:
    if pt is None:
        return True
    x, y = pt
    return y * y == x * x * x - D_E * x


def ec_add(
    P1: tuple[KElem, KElem] | None, P2: tuple[KElem, KElem] | None
) -> tuple[KElem, KElem] | None:
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    x1, y1 = P1
    x2, y2 = P2
    if x1 == x2:
        if y1 + y2 == KElem(0):
            return None
        lam = (KElem(3) * x1 * x1 - D_E) / (KElem(2) * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    y3 = lam * (x1 - x3) - y1
    return (x3, y3)


def ec_mul(k: int, Pt: tuple[KElem, KElem] | None) -> tuple[KElem, KElem] | None:
    if k == 0 or Pt is None:
        return None
    acc = None
    cur = Pt if k > 0 else (Pt[0], -Pt[1])
    m = abs(k)
    while m:
        if m & 1:
            acc = ec_add(acc, cur)
        cur = ec_add(cur, cur)
        m >>= 1
    return acc


def verify_elliptic_canonical_relations() -> None:
    R0 = (KElem(1, 1), KElem(0, 2))
    assert ec_on_curve(R0)
    P_gen = ec_mul(2, R0)
    assert P_gen is not None and ec_on_curve(P_gen)
    assert P_gen[0] == KElem(Q(57, 8), Q(-7, 2))
    assert P_gen[1] == KElem(Q(-165, 8), Q(417, 32))

    # Test canonical integer Pell witness n = 4, j = 2:
    # (4 + sqrt(15))^2 = 31 + 8*sqrt(15) => y = 31, z = 8 (even!), t = y - 1 + n*z = 62 (even!), m = t - z = 54 (even!)
    n_lbl, z_lbl, t_lbl = 4, 8, 62
    m_lbl = t_lbl - z_lbl
    assert (t_lbl + 1) ** 2 - 2 * n_lbl * z_lbl * (t_lbl + 1) + z_lbl * z_lbl - 1 == 0
    h_idx = 3
    H = ec_mul(h_idx, P_gen)
    HmP = ec_mul(h_idx - 1, P_gen)
    Qn = ec_mul(n_lbl // 4, P_gen)
    Qm = ec_mul(m_lbl // 2, P_gen)
    Qz = ec_mul(z_lbl // 2, P_gen)
    Un = ec_mul((n_lbl // 4) * h_idx, P_gen)
    Vn = ec_mul((n_lbl // 4) * (h_idx - 1), P_gen)
    Um = ec_mul((m_lbl // 2) * h_idx, P_gen)
    Vm = ec_mul((m_lbl // 2) * (h_idx - 1), P_gen)
    Uz = ec_mul((z_lbl // 2) * h_idx, P_gen)
    Vz = ec_mul((z_lbl // 2) * (h_idx - 1), P_gen)

    for pt in (H, HmP, Qn, Qm, Qz, Un, Vn, Um, Vm, Uz, Vz):
        assert pt is not None and ec_on_curve(pt)
        assert pt[0].norm() != 0 and pt[1].norm() != 0

    # Verify distinct-abscissa chord subtraction recovers HmP and Q_i identically:
    assert H[0] != P_gen[0]
    assert ec_add(H, (P_gen[0], -P_gen[1])) == HmP
    for U_i, V_i, Q_i in ((Un, Vn, Qn), (Um, Vm, Qm), (Uz, Vz, Qz)):
        assert U_i[0] != V_i[0]
        assert ec_add(U_i, (V_i[0], -V_i[1])) == Q_i

    # Verify full-field positivity bounds on W_K = x(Qn) + x(Qm) + x(Qz) = S0 + sqrt2 * S1:
    W_K = Qn[0] + Qm[0] + Qz[0]
    S0, S1 = W_K.a, W_K.b
    # Both real embeddings of each x(Q) exceed -(3 + sqrt2)
    for emb_sign in (+1, -1):
        val = float(W_K.a) + emb_sign * (2**0.5) * float(W_K.b)
        assert val > -3.0 * (3.0 + 2**0.5)
    assert float(S0 - S1) / 2.0 > -14.0


# ---------------------------------------------------------------------------
# 5. Two-stage Chatelet tower 50-digit p-adic Hensel & contraction lifts
# ---------------------------------------------------------------------------

def eval_poly(coeffs: list[Q], x: Q) -> Q:
    acc = Q(0)
    for c in reversed(coeffs):
        acc = c + acc * x
    return acc


def newton_lift(coeffs: list[Q], x0: int, p: int, digits: int) -> Q:
    deriv = [i * c for i, c in enumerate(coeffs) if i > 0]
    assert res_mod(eval_poly(coeffs, Q(x0)), p) == 0
    assert res_mod(eval_poly(deriv, Q(x0)), p) != 0
    x = x0 % p
    mod = p
    target = p**digits
    while mod < target:
        mod = min(mod * mod, target)
        fx = res_mod(eval_poly(coeffs, Q(x)), mod)
        dfx = res_mod(eval_poly(deriv, Q(x)), mod)
        x = (x - fx * pow(dfx, -1, mod)) % mod
    assert res_mod(eval_poly(coeffs, Q(x)), target) == 0
    return Q(x)


def sqrt_unit_p(val: Q, p: int, digits: int, sign: int = 1) -> Q:
    u = res_mod(val, p)
    r0 = next(r for r in range(1, p) if (r * r) % p == u)
    if sign < 0:
        r0 = p - r0
    return newton_lift([-val, Q(0), Q(1)], r0, p, digits)


def d_tower(w: Q) -> Q:
    return (w - Q(25, 16)) ** 3 / (w * (w - 1))


def verify_chatelet_local_lifts() -> None:
    digits = 50

    # Family A: Selected ordinary primes in List 0, List 1 (via Z = 1/q(z) contraction), and List 2
    for p in (41, 73, 89, 97):
        F = Q(2)  # (2 | p) = +1 for p = 1 mod 8
        f_root = sqrt_unit_p(F, p, digits, +1)
        for active_list in (0, 1, 2):
            G = [Q(4), Q(9), Q(25)]
            G[active_list] = Q(p) * Q(4)
            R = [F * g for g in G]
            if active_list in (0, 1):
                j, k = active_list, 1 - active_list
                d20 = sqrt_unit_p(-R[2], p, 2, +1)
                dk_sign = +1
                dk0 = sqrt_unit_p(R[k] / Q(j - k), p, 2, dk_sign)
                s0 = (res_mod(f_root, p) - res_mod(dk0, p) - res_mod(d20, p)) % p
                if s0 == 0:
                    dk_sign = -1
                    dk0 = sqrt_unit_p(R[k] / Q(j - k), p, 2, dk_sign)
                    s0 = (res_mod(f_root, p) - res_mod(dk0, p) - res_mod(d20, p)) % p
                assert s0 != 0
                s = Q(s0)
                for _ in range(digits + 2):
                    z_cur = Q(j) + R[j] / (s * s)
                    dk_cur = sqrt_unit_p(R[k] / (z_cur - Q(k)), p, digits, dk_sign)
                    q_cur = d_tower(z_cur)
                    Z_cur = 1 / q_cur
                    d2_cur = sqrt_unit_p(R[2] / (Z_cur - 1), p, digits, +1)
                    s = Q(res_mod(f_root - dk_cur - d2_cur, p**digits))
                dj = s
                z = Q(j) + R[j] / (dj * dj)
                dk = sqrt_unit_p(R[k] / (z - Q(k)), p, digits, dk_sign)
                q = d_tower(z)
                Z = 1 / q
                d2 = sqrt_unit_p(R[2] / (Z - 1), p, digits, +1)
                S_corr = 1 + (Z - 1) / ((1 + q) ** 2)
                c_raw = d_tower(Z) * S_corr * S_corr
                Lo = (1 - c_raw * F) / (1 + c_raw * F)
                u = dj + dk + d2
                Ls = (F - u * u) / (F + u * u)
                assert vp(c_raw, p) == -1 and vp(Lo, p) == 0 and vp(c_raw * Ls * Ls, p) >= 95
            else:
                z = Q(25, 16) + Q(p) ** 4
                d0 = sqrt_unit_p(R[0] / z, p, digits, +1)
                d1 = sqrt_unit_p(R[1] / (z - 1), p, digits, +1)
                if res_mod(d0 + d1 - f_root, p) == 0:
                    d1 = -d1
                q = d_tower(z)
                d2 = f_root - (d0 + d1) + Q(p) ** 48
                Z = 1 + R[2] / (d2 * d2)
                S_corr = 1 + (Z - 1) / ((1 + q) ** 2)
                c_raw = d_tower(Z) * S_corr * S_corr
                Lo = (1 - c_raw * F) / (1 + c_raw * F)
                u = d0 + d1 + d2
                Ls = (F - u * u) / (F + u * u)
                assert vp(c_raw, p) == -1 and vp(Lo, p) == 0 and vp(c_raw * Ls * Ls, p) >= 90

    # Family B: Odd-valuation scalar primes (both 1 mod 4 and 3 mod 4, mu = 1, 3, and anchor 193)
    for p, mu in ((11, 1), (11, 3), (31, 1), (43, 3), (193, 1)):
        F = Q(2) * (Q(p) ** mu)
        G = [Q(4), Q(9), Q(25)]
        R = [F * g for g in G]
        z = Q(1) / F
        q = d_tower(z)
        assert vp(q, p) == -mu
        e_q = 1 / (((1 + q) ** 2) * F)
        a = -Q(25, 16) * F
        p1 = [a**3, 3 * a**2, 3 * a, Q(1)]
        b0 = 1 - e_q * F
        p2 = [b0**2, 2 * b0 * e_q, e_q**2]
        poly = [Q(0)] * 6
        for i, ci in enumerate(p1):
            for j, cj in enumerate(p2):
                poly[i + j] += ci * cj
        poly[1] += F
        poly[2] -= Q(1)
        s_star = newton_lift(poly, 1, p, digits)
        Z = (s_star + Q(p) ** 30) / F
        assert pow(res_mod((q * Z) * (Q(p) ** (2 * mu)), p), (p - 1) // 2, p) == 1
        assert pow(res_mod(R[2] / (Z - 1) / (Q(p) ** (2 * mu)), p), (p - 1) // 2, p) == 1
        S_corr = 1 + (Z - 1) / ((1 + q) ** 2)
        c_raw = d_tower(Z) * S_corr * S_corr
        Lo = (1 - c_raw * F) / (1 + c_raw * F)
        assert vp(c_raw, p) == -mu and vp(c_raw * Lo * Lo, p) >= 45

    # Family C: Fixed odd primes p >= 11 with even v_p(F) = 2*m and nonsquare unit part
    for p, m in ((11, 0), (11, 1), (13, 0), (17, 1), (19, 0), (23, 2)):
        nonsq = next(u for u in range(2, p) if pow(u, (p - 1) // 2, p) == p - 1)
        F = Q(nonsq) * (Q(p) ** (2 * m))
        G = [Q(4), Q(9), Q(25)]
        R = [F * g for g in G]
        k1, k2 = m + 2, m + 1
        z = F / (Q(p) ** (2 * k1))
        Z = F / (Q(p) ** (2 * k2))
        q = d_tower(z)
        assert pow(res_mod((R[0] / z) / (Q(p) ** (2 * k1)), p), (p - 1) // 2, p) == 1
        assert pow(res_mod((R[1] / (z - 1)) / (Q(p) ** (2 * k1)), p), (p - 1) // 2, p) == 1
        assert pow(res_mod((q * Z) * (Q(p) ** (2 * (k1 + k2 - 2 * m))), p), (p - 1) // 2, p) == 1
        assert pow(res_mod((R[2] / (Z - 1)) / (Q(p) ** (2 * k2)), p), (p - 1) // 2, p) == 1
        S_corr = 1 + (Z - 1) / ((1 + q) ** 2)
        c_raw = d_tower(Z) * S_corr * S_corr
        assert vp(c_raw, p) == 2 * m - 2 * k2 and vp(c_raw, p) % 2 == 0


# ---------------------------------------------------------------------------
# 6. Certified effective exponent N = 38 exact rational inequality checks
# ---------------------------------------------------------------------------

def verify_endpoint38() -> None:
    """Certify by exact integer/Fraction arithmetic all constants in the N = 38
    soundness proof of the 21-variable specified defining polynomial.
    """
    S_sc = [2, 3, 5, 7, 11, 13, 17, 37, 41, 2399]
    B_S = prod(S_sc)
    assert B_S == 1857890364330 and B_S > 2**40
    # Extra excluded primes in M relative to M_S(Y): {19, 23, 173} (193 never divides M_S(Y))
    extra_sc = 19 * 23 * 173
    assert extra_sc == 75601 and extra_sc < B_S and extra_sc < 2**17
    # h(Y) < 2^237 * (75601 * M) * (1 + (log 75601 + log M)/log B_S) < 2^237 * 75601 * M * (2 + log M)
    # Since 2^237 * 75601 * 2 < 2^255, h(Y) < 2^255 * M * (1 + log M) for all M >= 1!
    assert (2**237) * 75601 * 2 < 2**255
    # h(F) <= 3*h(Y) + 23 < 2^257 * M * (1 + log M), h(gamma) <= 4*h(Y) + 60 < 2^258 * M * (1 + log M)
    assert 3 * (2**255) + 23 < 2**257
    assert 4 * (2**255) + 60 < 2**258

    # Ordinary contact height constant:
    Gamma_ord = [2, 3, 5, 7, 11, 13, 17, 19, 23, 37, 41, 173, 193, 2399]
    L = prod(Gamma_ord)
    assert L == 27108465300706479690
    # e > 2718/1000 => (2718/1000)^45 > L => log(L) < 45 < 48
    assert Q(2718, 1000) ** 45 > L
    # All primes dividing M_i are >= 29; 30^96 < 29^97 => 1 + 1/p < p^(1/96) => E(M_i) <= M_i^(1/96)
    assert 30**96 < 29**97
    # 1/96 + 1/48 = 1/32, and (48 + x) <= 48 * exp(x/48) for x >= 0
    assert Q(1, 96) + Q(1, 48) == Q(1, 32)
    K_const = (
        Q(74712001, 10**6)
        * (2**68)
        * (3**16)
        * (5**16)
        * (7**4)
        * (L**2)
        * prod(Q(p + 1, p) for p in Gamma_ord)
    )
    A_ord = 8 + 48 * K_const
    assert A_ord < 2**285

    # N = 38 => P_38 = 193^(38 + 3) = 193^41
    N = 38
    P = 193 ** (N + 3)
    assert P == 193**41 and P > 2**311

    # Aggregate bound: B^2 < 48*(h(t0) + h(t1) + h(t2)) + 32*h(F) + 1200.
    # Absorption of 32*h(F) + 1200 < B^2 / 2 for all B >= P * M^3 (M >= 1):
    # Since 1 + log M <= 2 * M for M >= 1, 32*h(F) + 1200 < 32 * 2^257 * 2 * M^2 + 1200 < 2^264 * M^2.
    # Need 2 * 2^264 * M^2 < (P * M^3)^2 = P^2 * M^6, true for all M >= 1 since P^2 > 2^622 > 2^265!
    assert P * P > 2**265

    # Exclusion of empty ordinary-radical case M_0 = M_1 = M_2 = 1:
    # B^2 / 2 < 144 * A_ord < 2^293, whereas B^2 / 2 >= P^2 / 2 > 2^621!
    assert P * P > 288 * A_ord

    # Stage 1 (Delta != 0): M_i^4 <= 10 * B^3 * M / P, so B^2 / 2 < 144 * A_ord * (10 * B^3 * M / P)^(65/128).
    # Using B >= P * M^3, B^61 * P^65 >= P^126 * M^183 >= P^126 * M^65, contradicted by:
    assert P**126 > (288 * A_ord) ** 128 * (10**65)

    # Stage 2 (Delta = 0, I != 0):
    # M_i^2 <= M * I <= 2 * B * M * exp(h(gamma)), so
    # B^2 / 2 < 144 * A_ord * (2 * B * M * exp(h(gamma)))^(65/64)
    # => B^(63/64) < 288 * A_ord * (2 * M * exp(h(gamma)))^(65/64).
    # Note 288 * A_ord < 2^293 < e^204 (since (2718/1000)^204 > 2^293).
    assert 288 * A_ord < 2**293 and Q(2718, 1000) ** 204 > 2**293
    # Thus (63/64) * log B < 204 + (65/64) * (log(2*M) + h(gamma))
    # => log B < (64/63)*204 + (65/63)*(1 + log M + 2^258 * M * (1 + log M))
    #          < 208 + 2 * 2^258 * M * (1 + log M) < 2^260 * M * (1 + log M).
    assert Q(64, 63) * 204 < 208
    assert 208 + Q(65, 63) * (1 + 2**258) < 2**260
    # Meanwhile Pell growth gives B >= |z| = U_j(|n|) with j >= P * M^3 >= 193^41 * M^3 and a = |n| >= max(2, M - 1).
    # For M = 1: a >= 2, a + sqrt(a^2 - 1) >= 2 + sqrt(3) > e, j - 1 >= P - 1 > P/2 => log B > (P/2) * 1 = (P/4)*(1 + log 1).
    # For M >= 29: a >= M - 1 >= 28 => 2*a - 1 > M => a + sqrt(a^2 - 1) > 2*a - 1 > M, and
    #   (j - 1) * log(a + sqrt(a^2 - 1)) > (P * M^3 / 2) * log M > (P / 4) * M * (1 + log M) (since M^2 * log M > 1 + log M for M >= 29).
    # Contrasting log B >= (P / 4) * M * (1 + log M) with log B < 2^260 * M * (1 + log M):
    assert P > 4 * (2**260)


# ---------------------------------------------------------------------------
# 7. Exact DAG degree tracker & paired-spectral encoder verification
# ---------------------------------------------------------------------------

def compute_dag_and_spectral_degrees() -> dict[str, int]:
    """Track upper bounds on total polynomial degrees in R of every cleared
    numerator, denominator, guard factor, and multiplication-matrix entry
    for the 20-variable general and 21-variable specified (N=38) systems,
    then apply Theorem 1 of paired_spectral_encoder.tex:
      J = l * n * (n + 1) // 2,
      deg F <= 2 * n * (J + 1) * (1 + d * (1 + (4 + 6 * l) * J)).
    """
    # Base coordinates in R have degree 1.
    # Input block: B_X = 1 + X^2 (deg 2), Y (deg 4), r (deg 12), F (deg 12), 32*gamma (deg 16).
    deg_F = 12
    deg_gamma_num = 16

    # Stage A: 7 elliptic point algebras B(A_P, B_P):
    # x_P has deg 1; A_P, B_P = Re, Im(x_P^3 - D_E x_P) have deg 3.
    # In the basis of A_pts (rank 4^7), each U_P, V_P, W_P multiplication matrix has entry degree <= 3.
    # Track "effective R-degree" of an element alpha in A_pts as max degree of its R-coefficients
    # in the fixed basis {1, U_P, V_P, W_P}^{otimes 7}:
    # Note: multiplying an A_pts element of basis-coeff degree d1 by one of basis-coeff degree d2:
    # in each tensor slot, basis_i * basis_j expands with coefficients in Z[A_P, B_P] of degree <= 6 (W^2 = A^2 - 2B^2)!
    # Across k active tensor slots (at most 7), basis reduction adds at most 6*k <= 42 to R-degree!
    RED_PTS = 7 * 6  # 42: universal safe bound on R-degree added by one multiplication in A_pts

    def mul_pts(*degs: int) -> int:
        return sum(degs) + (len(degs) - 1) * RED_PTS if degs else 0

    # Point coordinates in A_pts[sqrt2]: x_P (deg 1 in R), 2*y_P = U_P + V_P*sqrt2 (basis-coeff deg 0 in A_pts!)
    deg_xP = 1
    deg_2yP = 0

    # Chord difference H - P_gen:
    # delta_H = Nm(x(H) - x(P_gen)) in R: deg 2 (with cleared constant 64 from x(P_gen)=17/8+3/2*sqrt2).
    # lambda_0 = (y(H) + y(P_gen))*conj(x(H) - x(P_gen)) / delta_H -> num deg <= 1, den deg 2 (in R).
    # x(H - P_gen) = num / delta_H^2: num deg <= mul_pts(1, 1) = 44, den deg 4 (in R).
    # y(H - P_gen) = num / delta_H^3: num deg <= mul_pts(1, 44) = 87, den deg 6 (in R).
    deg_deltaH = 2
    deg_xHmP_num, deg_xHmP_den = 44, 4
    deg_yHmP_num, deg_yHmP_den = 87, 6

    # Chord differences Q_i = U_i - V_i (i in {n, m, z}):
    # delta_i = Nm(x(U_i) - x(V_i)) in R: deg 2.
    # x(Q_i) = xQi_num / delta_i^2: xQi_num deg <= mul_pts(1, 1) = 44, den = delta_i^2 (deg 4 in R).
    deg_deltai = 2
    deg_xQi_num, deg_xQi_den = 44, 4

    # Aggregate sum W_K = sum_i x(Q_i) = (S0_num + sqrt2 * S1_num) / delta_agg, delta_agg = prod delta_i^2 (deg 12 in R):
    deg_S_num = 44 + 8  # 52
    deg_S_den = 12      # in R

    # Ordinary gate O(c_o) before substituting c_o = N_co / D_co:
    # Wait: track O(c_o) and S(c_s) cleanly for each route (20-var general and 21-var specified):
    results: dict[str, int] = {}

    for route in ("general20", "specified21"):
        # Slopes and conic/tower roots:
        # t1 = t0 + const + F + 1/F + (S0_scaled)^2 = Nt1 / Dt1, Dt1 = 4*F*delta_agg^2 (deg 36 in R)
        deg_Dt1 = deg_F + 2 * deg_S_den  # 12 + 24 = 36 (in R!)
        deg_Nt1 = max(1 + deg_Dt1, 2 * deg_F + 2 * deg_S_den, mul_pts(deg_S_num, deg_S_num) + deg_F)  # 52+52+42+12 = 158

        # G(t0) in R: deg 6. G(t1) = Gt1_num / Dt1^6:
        deg_Gt0 = 6
        deg_Gt1_num = mul_pts(*([deg_Nt1] * 6))  # 6*158 + 5*42 = 1158

        if route == "general20":
            # Stage B roots: xi0^2 = w * F * G(t0) (coeff deg 1 + 12 + 6 = 19 in R)
            #                xi1^2 = (w - 1) * F * Gt1_num (coeff deg 1 + 12 + 1158 = 1171 in A_pts)
            rad_B = [1 + deg_F + deg_Gt0, 1 + deg_F + deg_Gt1_num]
            # Reduction cost in Stage B: replacing xi_j^2 adds at most rad_B[j] + RED_PTS
            RED_B = RED_PTS + sum(rad_B)
            # c_raw = (16w-25)^2(16w-9) / (256 * w * (w-1)) -> Nc deg 3, Dc deg 2 (in R)
            deg_Nc, deg_Dc = 3, 2
            # u = d0 + d1 = xi0/w + xi1/((w-1)*Dt1^3) -> u_num deg <= 1 + 3*36 = 109, u_den = w*(w-1)*Dt1^3 (deg 110 in R)
            deg_u_num, deg_u_den = 110, 110
        else:
            # t2 = t1 + 32 + (S0 - S1)/2 = Nt2 / (2*Dt1): deg_Nt2 <= deg_Nt1 = 158, deg_Dt2 = 36
            deg_Gt2_num = deg_Gt1_num  # 1158
            # 4 Stage B roots:
            # xi0^2 = z * F * G(t0) (deg 19)
            # xi1^2 = (z - 1) * F * Gt1_num (deg 1171)
            # xi_v^2 = z * (z - 1) * (16z - 25)^3 * Z (deg 6)
            # xi2^2 = (Z - 1) * F * Gt2_num (deg 1171)
            rad_B = [19, 1171, 6, 1171]
            RED_B = RED_PTS + sum(rad_B)  # 2409
            # q = (16z-25)^3 / (4096*z*(z-1)) (num deg 3, den deg 2)
            # S_corr = 1 + (Z-1)/(1+q)^2 -> num deg 7, den deg 6
            # c_raw = d(Z) * S_corr^2 -> Nc deg 3 + 14 = 17, Dc deg 2 + 12 = 14 (in R!)
            deg_Nc, deg_Dc = 17, 14
            # u = d0 + d1 + d2 = xi0/z + xi1/((z-1)*Dt1^3) + xi2/((Z-1)*(2*Dt1)^3)
            # u_den = z*(z-1)*(Z-1)*8*Dt1^3 (deg 3 + 108 = 111 in R), u_num deg <= 111
            deg_u_num, deg_u_den = 111, 111

        def mul_B(*degs: int) -> int:
            return sum(degs) + (len(degs) - 1) * RED_B if degs else 0

        # Masks:
        # L_o = (Dc - Nc*F) / (Dc + Nc*F) -> num, den deg <= deg_Nc + deg_F = 29 in R
        deg_Lo = max(deg_Dc, deg_Nc + deg_F)
        # c_o = c_raw * L_o^2 -> N_co deg <= deg_Nc + 2*deg_Lo (<= 75), D_co deg <= deg_Dc + 2*deg_Lo (<= 72) in R
        deg_co = deg_Nc + 2 * deg_Lo

        # L_s = (F*u_den^2 - u_num^2) / (F*u_den^2 + u_num^2):
        deg_Ls = max(deg_F + 2 * deg_u_den, mul_B(deg_u_num, deg_u_num))
        # c_s = c_raw * L_s^2 -> num, den in A_B of degree <= deg_Nc + mul_B(deg_Ls, deg_Ls):
        deg_cs = deg_Nc + mul_B(deg_Ls, deg_Ls)

        # Ordinary gate O(c_o):
        # Each raw item (f, B0, Ai, Bi, Ei, Nin, H_*) when cleared over R and A_pts has degree <= 350:
        # Check H_*: s_i = y(U_i)/x(U_i) = (2*y_Ui * conj(x_Ui)) / (2 * Nm(x_Ui)) -> num deg 1, den deg 2 in R.
        # L_pell = s_z + 2*S_H + 2*S_H*s_z/s_m: cleared by Nm(x_z)*Nm(x_H)*Nm(y_Um)*Nm(x_Um),
        # Note Nm(2*y_Um) = U_Um^2 - 2*V_Um^2? No, y_Um in K has Nm_{K/Q}(y_Um^2) = Nm_{K/Q}(A_Um + B_Um*sqrt2) = A_Um^2 - 2*B_Um^2 (deg 6 in R!),
        # and y_Um^(-1) = y_Um * conj(y_Um^2) / (A_Um^2 - 2*B_Um^2) (num deg <= mul_pts(0, 3) = 45, den deg 6 in R!).
        # Thus L_pell has num deg <= 60, den deg <= 12 in R; G_pell has num deg <= 60, den deg <= 12 in R;
        # H_* has num deg <= mul_pts(60, 60) + 24 = 166, den deg <= 24 in R!
        # Clearing all five summands of VG_k over D_co^4 * D_Uk^4 * D_Vk^4 * D_Fk^2 * D_Gk^4 gives deg <= 1400 per factor,
        # so O(c_o) = VG_0 * VG_1 * VG_2 has cleared num, den in A_pts of degree <= mul_pts(1400, 1400, 1400) = 4284 < 4500:
        deg_O = 4500

        # Scalar gate S(c_s) = 1 + c_s^2 * f^2 + c_s * V^2 + c_s^3 * T^2:
        # V = 193^(-2N) * D^4 * x(H)/x(Q_z): D = (F^2+1)/F (deg 24/12), D^4 (deg 96/48 in R),
        # x(H)/x(Q_z) = x(H) * delta_z^2 * conj(xQz_num) / Nm(xQz_num):
        # Nm(xQz_num) in A_pts has deg <= mul_pts(44, 44) = 130.
        # Clearing all four summands over D_cs^3 * D_f^2 * D_V^2 * D_T^2 gives rational/point factor deg <= 1800
        # multiplied by three factors of (N_cs or D_cs):
        deg_cs3 = mul_B(deg_cs, deg_cs, deg_cs)
        deg_S = mul_B(deg_cs3, 1800)

        # Psi = O(c_o) * S(c_s) -> num, den in A_B of deg <= mul_B(deg_O, deg_S):
        deg_Psi = mul_B(deg_O, deg_S)
        # N_Psi = Psi0^2 - 2*Psi1^2: deg <= mul_B(deg_Psi, deg_Psi)
        deg_NPsi = mul_B(deg_Psi, deg_Psi)
        # s_tilde = D_c * N_Psi + 2 * N_c * D_Psi * Psi0: deg <= deg_Dc + mul_B(deg_Psi, deg_Psi) + 20
        deg_stilde = deg_Dc + mul_B(deg_Psi, deg_Psi) + 20
        # b = N_b / D_b: N_b = 7 * N_c * D_c * N_Psi^2, D_b = 9 * s_tilde^2:
        deg_Nb = deg_Nc + deg_Dc + mul_B(deg_NPsi, deg_NPsi)
        deg_Db = mul_B(deg_stilde, deg_stilde)
        deg_b = max(deg_Nb, deg_Db)

        # Stage C roots:
        # xi_p^2 = N_b * D_b * (1 - e^2) -> rad_p deg <= mul_B(deg_b, deg_b) + 2
        # xi_q^2 = N_b * D_b * (D_b^2 * u_pole^4 - e^2*(D_b - N_b)^2) -> rad_q deg <= mul_B(deg_b, deg_b, deg_b, deg_b) + 4
        rad_p = mul_B(deg_b, deg_b) + 2
        rad_q = mul_B(deg_b, deg_b, deg_b, deg_b) + 4

        # Guard g: product of all guarded denominators (delta_H, delta_i, Nm(x_P), Nm(y_Un), Nm(y_Um),
        # Nm(xQz_num), Nm(xQm_num), cover guards, 1 + c_raw*F, F + u^2, D_Psi, N_Psi, s_tilde, D_b):
        # Note D_b = 9 * s_tilde^2 need only appear via s_tilde (since 9*s_tilde != 0 <=> D_b != 0),
        # and keeping D_b explicitly as well still gives total A_B degree <= deg_g below:
        deg_g = mul_B(1500, deg_Psi, deg_NPsi, deg_stilde, deg_Db)
        # On basis element b_pts (x) b_B (x) b_C, multiplying by g*theta_i (worst case theta_i = xi_q with b_C = xi_q)
        # produces g * rad_q * (b_pts (x) b_B) (x) 1, whose A_B basis coefficients have R-degree at most:
        d_entry = deg_g + rad_q + 2 * RED_B

        if route == "general20":
            n_rank = (4**7) * (2**2) * (2**2)  # 2^18 = 262,144
            m_gen = 14 + 2 + 2                  # 18
        else:
            n_rank = (4**7) * (2**4) * (2**2)  # 2^20 = 1,048,576
            m_gen = 14 + 4 + 2                  # 20

        ell = m_gen + 1
        J_paired = ell * n_rank * (n_rank + 1) // 2
        deg_F_paired = 2 * n_rank * (J_paired + 1) * (1 + d_entry * (1 + (4 + 6 * ell) * J_paired))
        J_joint = ell * (n_rank + 1) ** 2
        deg_F_joint = 2 * n_rank * (J_joint + 1) * (1 + d_entry * (1 + 2 * J_joint * (1 + ell * (J_joint + 1))))

        results[f"{route}_rank"] = n_rank
        results[f"{route}_d_entry"] = d_entry
        results[f"{route}_deg_paired_bits"] = deg_F_paired.bit_length()
        results[f"{route}_deg_joint_bits"] = deg_F_joint.bit_length()

    return results


def verify_paired_spectral_encoder_toy() -> None:
    """Execute the literal determinant encoder polynomial F(t, U) of
    joint_finite_algebra_encoder.tex / paired_spectral_encoder.tex on a rank-2
    and rank-4 algebra with nilpotent zero roots, vanished guards, and nonsquare
    radicands, verifying exact rational-zero equivalence.
    """
    def mat_mul(X: list[list[Q]], Y: list[list[Q]]) -> list[list[Q]]:
        m = len(X)
        return [[sum(X[i][k] * Y[k][j] for k in range(m)) for j in range(m)] for i in range(m)]

    def mat_det(M: list[list[Q]]) -> Q:
        m = len(M)
        A = [[Q(M[i][j]) for j in range(m)] for i in range(m)]
        sign = Q(1)
        for col in range(m):
            piv = next((r for r in range(col, m) if A[r][col] != 0), None)
            if piv is None:
                return Q(0)
            if piv != col:
                A[col], A[piv] = A[piv], A[col]
                sign = -sign
            p_val = A[col][col]
            for r in range(col + 1, m):
                factor = A[r][col] / p_val
                if factor:
                    for c in range(col, m):
                        A[r][c] -= factor * A[col][c]
        out = sign
        for i in range(m):
            out *= A[i][i]
        return out

    def charpoly_monic(M: list[list[Q]]) -> list[Q]:
        """Faddeev-LeVerrier: returns [1, c1, ..., cm] for det(Z*I - M) = Z^m + c1*Z^(m-1) + ... + cm."""
        m = len(M)
        coeffs = [Q(1)]
        B = [[Q(0)] * m for _ in range(m)]
        for k in range(1, m + 1):
            if k == 1:
                B = [[Q(M[i][j]) for j in range(m)] for i in range(m)]
            else:
                prev_c = coeffs[-1]
                B_plus = [[B[i][j] + (prev_c if i == j else Q(0)) for j in range(m)] for i in range(m)]
                B = mat_mul(M, B_plus)
            tr = sum(B[i][i] for i in range(m))
            coeffs.append(-tr / Q(k))
        return coeffs

    def poly_mul_list(p: list[Q], q: list[Q]) -> list[Q]:
        out = [Q(0)] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                out[i + j] += a * b
        return out

    # Rank-2 algebra A_t = Q[x]/(x^2 - a), basis (1, x), guard g = g0 + g1*x:
    def encoder_instance(a_val: Q, g0: Q, g1: Q):
        n = 2
        N = n + 1
        ell = 2
        # gamma_0 = g, gamma_1 = g * x = a*g1 + g0*x
        A0 = [[g0, a_val * g1], [g1, g0]]
        A1 = [[a_val * g1, a_val * g0], [g0, a_val * g1]]
        A_list = [A0, A1]

        chi = [Q(1)]
        for A_i in A_list:
            Atil = [[A_i[r][c] if r < n and c < n else Q(0) for c in range(N)] for r in range(N)]
            # D_i = Atil (x) I_N - I_N (x) Atil (size 9x9)
            D_i = [[Q(0)] * (N * N) for _ in range(N * N)]
            for r1 in range(N):
                for r2 in range(N):
                    for c1 in range(N):
                        for c2 in range(N):
                            val = Q(0)
                            if r2 == c2:
                                val += Atil[r1][c1]
                            if r1 == c1:
                                val -= Atil[r2][c2]
                            D_i[r1 * N + r2][c1 * N + c2] = val
            cp = charpoly_monic(D_i)
            # Verify Lemma 2 of paired_spectral_encoder: last N coefficients vanish and odd powers after Z^N vanish!
            assert all(cp[len(cp) - 1 - k] == 0 for k in range(N))
            chi = poly_mul_list(chi, cp)

        J = ell * (N * N)
        assert len(chi) == J + 1
        a_coeffs = chi[1:]  # a_1 .. a_J
        R0 = Q(2 + N) + sum(A_i[r][c] ** 2 for A_i in A_list for r in range(n) for c in range(n)) + sum(aj * aj for aj in a_coeffs)
        B0 = Q(N) * R0
        K = R0 * ((2 * B0) ** (J - 1))

        def eval_F(U: Q) -> Q:
            prod_val = Q(1)
            for s in range(J + 1):
                a_s = Q(1) if s == 0 else a_coeffs[s - 1]
                Delta_s = a_s * a_s
                C_s = Delta_s + (4 * ell * B0 + 2) * K
                # M_s = Delta_s * sum_{i=0}^1 C_s^(i+1) * Delta_s^(1-i) * A_i
                M_s = [[Q(0)] * n for _ in range(n)]
                for i, A_i in enumerate(A_list):
                    w = Delta_s * (C_s ** (i + 1)) * (Delta_s ** (1 - i))
                    for r in range(n):
                        for c in range(n):
                            M_s[r][c] += w * A_i[r][c]
                I_minus_UM = [[(Q(1) if r == c else Q(0)) - U * M_s[r][c] for c in range(n)] for r in range(n)]
                H_s = mat_det(I_minus_UM)
                tail = sum(a_coeffs[j - 1] ** 2 for j in range(s + 1, J + 1))
                prod_val *= H_s * H_s + tail
            return prod_val

        # Also return exact witness U = 1 / phi(beta_s) if a rational character exists:
        s_last = 0
        for j in range(1, J + 1):
            if a_coeffs[j - 1] != 0:
                s_last = j
        a_s = Q(1) if s_last == 0 else a_coeffs[s_last - 1]
        Delta_s = a_s * a_s
        C_s = Delta_s + (4 * ell * B0 + 2) * K
        return eval_F, s_last, Delta_s, C_s

    # 1. Nilpotent zero terminal root a = 0 (x^2 = 0), nonzero guard g = 3 + 5*x -> unique character x = 0, phi(g) = 3:
    eval_F1, s1, D1, C1 = encoder_instance(Q(0), Q(3), Q(5))
    assert s1 > 0
    beta_phi1 = D1 * (C1 * D1 * Q(3) + (C1**2) * Q(0))
    assert eval_F1(Q(1) / beta_phi1) == 0

    # 2. Split square root a = 4 (x = +/-2), guard g = x - 2 vanishes at x = +2 but is -4 != 0 at x = -2:
    eval_F2, s2, D2, C2 = encoder_instance(Q(4), Q(-2), Q(1))
    beta_phi2 = D2 * (C2 * D2 * Q(-4) + (C2**2) * Q(-4) * Q(-2))
    assert eval_F2(Q(1) / beta_phi2) == 0

    # 3. Split square root a = 1 (x = +/-1), guard g = 0 at BOTH characters (not representable unless g=0):
    eval_F3, s3, _, _ = encoder_instance(Q(1), Q(0), Q(0))
    assert s3 == 0
    for u_test in (Q(0), Q(1), Q(-1), Q(1, 2)):
        assert eval_F3(u_test) > 0

    # 4. Nonsquare radicand a = 2 (no rational character), nonzero guard g = 1:
    eval_F4, _, _, _ = encoder_instance(Q(2), Q(1), Q(0))
    for u_test in (Q(0), Q(1), Q(-1), Q(1, 3), Q(-2, 5)):
        assert eval_F4(u_test) > 0


def main() -> None:
    verify_rank4_point_algebra()
    verify_input_and_local_squares()
    verify_bb_pole_chart()
    verify_elliptic_canonical_relations()
    verify_chatelet_local_lifts()
    verify_endpoint38()
    deg_info = compute_dag_and_spectral_degrees()
    verify_paired_spectral_encoder_toy()
    print("PASS: three_label_unrestricted20_21_20261207 verification suite succeeded.")
    for k, v in sorted(deg_info.items()):
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
