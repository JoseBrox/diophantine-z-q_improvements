# Uniform Laurent-unit saturation of `quartic129`, two-pair Pell counterexample, and an 86-variable mixed-carrier quartic base

This package records two structural obstruction proofs explaining why the three-pair quadratic-field architecture of [`one_conic_quartic129_20261206`](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/computation/one_conic_quartic129_20261206) cannot reach the $107$-variable quartic target by coordinate elimination or pair deletion, together with an explicit **86-variable, 73-residual mixed-carrier quartic base system** ([`mixed_base86.json`](mixed_base86.json), [`census.json`](census.json)) leaving **21 rational variables of headroom below 107** for a coupled reduced-index growth certificate.

> **Scope qualification.** [`mixed_base86.json`](mixed_base86.json) is the compiled degree-$4$ base system of the 14-coordinate mixed-carrier diagonal receiver *before* adjoining the reduced-index growth certificate. Without that growth certificate it is **not** claimed as an 86-variable defining polynomial of $\mathbb Z$ in $\mathbb Q$.

---

## 1. Uniform Laurent-unit pivot saturation of `quartic129`

In [`quartic129_review_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/898ca78/computation/quartic129_review_20261207), 46 constant-coefficient linear pivots $a v + P(z) = 0$ ($a \in \mathbb Q^\times$) were tested and shown to raise at least one recipient residual to degree $\ge 3$. However, `quartic129` also enforces four explicit multiplicative unit equations among seven unit registers $\mathcal U = \{F, J, c_o, u_o, u_{o2}, c_s, \mathrm{csinv}\}$ (where $c_o = x_{155}, u_o = x_{156}, u_{o2} = x_{157}$):
$$
\mathcal I_{\mathcal U} = \langle F J - 1,\ c_o u_o - 1,\ u_o^2 - u_{o2},\ c_s \cdot \mathrm{csinv} - 1 \rangle.
$$
Because every coordinate in $\mathcal U$ is nonvanishing on the entire rational zero set, any residual of the form
$$
(a C^p \cdot u_0) v + Q(z) = 0 \qquad (a \in \mathbb Z \setminus \{0\},\ u_0 \in \{1\} \cup \mathcal U)
$$
also solves uniquely for $v = -Q(z) / (a C^p u_0)$ on the full rational zero set, and every recipient row $R_j$ may be cleared and rescaled by any Laurent monomial $F^\alpha u_o^\beta c_s^\gamma$ ($\alpha, \beta, \gamma \in \mathbb Z$) modulo $\mathcal I_{\mathcal U}$.

### Theorem 1 (Uniform Laurent-unit saturation)

Across the pinned 129-variable, 110-residual snapshot [`quartic129_snapshot.json`](quartic129_snapshot.json) (`sha256: 1fefe5d750509ca70e31cad9d345b4f0c5fd53d80d5e6237e4524492569ba58b`, matching `b1b71f2:computation/one_conic_quartic129_20261206/system.json`):

1. Across all non-input, non-unit coordinates $v \notin \{x_1\} \cup \mathcal U$, there are **121** guarded Laurent-unit pivots (**41** constant pivots with $u_0 = 1$, complementing the **5** constant pivots on $\mathcal U$ itself for 46 constant pivots total, plus **80** genuine unit-multiplied pivots with $u_0 \in \mathcal U$).
2. Over $\mathbb Z[C]$, for **every** pivot among the 121 and **every** choice of per-row Laurent multiplier $F^\alpha u_o^\beta c_s^\gamma$ modulo $\mathcal I_{\mathcal U}$, at least one recipient residual has total polynomial degree $\ge 3$ at every $C = 193^N$ ($N \ge 1$). Thus **0 of 121** guarded Laurent-unit substitutions preserve degree $\le 2$.
3. Every residue-class slot of the three-factor modulo-8 ordinary gate (`VG0, VG1, VG2`) is saturated: all 6 odd fourth-power slots ($5, 7 \bmod 8$), all 3 `2 mod 4` slots, and all 3 `4 mod 8` slots are occupied by the 5 cleared comparison errors (`E0, E1, E2, H, inputerror`) and 8 point/reference reciprocals.

---

## 2. Closed-form false integer Pell witnesses when Pair $Q_n$ is omitted

A natural question is whether one of the three quadratic-field difference pairs $(Q_n, Q_m, Q_z)$ on $E(K)$ ($12 + 2 = 14$ rational coordinates per pair plus its error/gate overhead) can be eliminated by retaining only $(Q_m, Q_z)$ (indices $m, z$, $t = m + z$) and substituting the rational input polynomial
$$
\gamma(X) = 1 + \frac{F(X)\big(1 + 2(X^2 - X)\big)}{159859578816}
$$
directly into the Pell norm identity
$$
\Delta(\gamma(X), t, z) := (t + 1)^2 - 2 \gamma(X) z (t + 1) + z^2 - 1 = 0.
$$

### Proposition 2 (Unsoundness of two-pair Pell comparison on $X = 1/2$)

At the non-integer rational input $X = 1/2 \notin \mathbb Z$, $Y(1/2) = 2401 + 105 \cdot 9 \cdot 7^4 \cdot 2^{18} \in \mathbb Z$ satisfies $v_2(Y(1/2) - 1) = v_2(2400) = 5$, so $v_2(F(1/2)) = 6 = v_2(159859578816)$, while $1 + 2((1/2)^2 - 1/2) = 1/2$. Hence $\gamma(1/2) = a / 2 \notin \mathbb Z$ has exact reduced denominator $2$, odd numerator $a$, and satisfies $\gamma(1/2) \equiv 1 \pmod{193 M}$ for every exterior scalar radical $M \mid F(1/2)$ coprime to $2 \cdot 159859578816$. Consequently:

1. $D := a^2 - 4 \equiv 5 \pmod 8$ is a positive nonsquare integer satisfying $D = (a - 2)(a + 2) \equiv 0 \pmod{193 M}$.
2. The cube $\big((a + \sqrt{a^2 - 4})/2\big)^3$ yields the closed-form integer Pell unit
   $$
   U_1 = \frac{a(a^2 - 3)}{2} \in \mathbb Z_{>0}, \qquad w_1 = \frac{a^2 - 1}{2} \in \mathbb Z_{>0}, \qquad U_1^2 - D w_1^2 = 1,
   $$
   with $U_1 \equiv 1 \pmod{193 M}$.
3. For every $N \ge 1$ and every exterior scalar radical $M$, raising $(U_1 + w_1 \sqrt D)^k$ to $k = 193^N M$ produces positive **integers** $(U_k, w_k) \in \mathbb Z_{>0}^2$ with $193^N M \mid w_k$ and $U_k \equiv 1 \pmod{(193^N M)^2}$. Setting
   $$
   z := 2 w_k \in \mathbb Z_{>0}, \qquad t := U_k - 1 + a w_k \in \mathbb Z_{>0}
   $$
   gives exact integer elliptic indices $(t, z) \in \mathbb Z_{>0}^2$ satisfying $\Delta(\gamma(1/2), t, z) = 0$ identically, $193^N M \mid z$, and $t - z \equiv 0 \pmod{(193^N M)^2}$ (hence $t / z \equiv 1 \pmod{193^N M}$ and $m / z = (t - z)/z \equiv 0 \pmod{193^N M}$).

In the three-pair construction, Pair $Q_n$ supplies an actual elliptic point $Q_n = [n] P_0$ of **integer** index $n \in \mathbb Z$ together with the separate ordinary congruence $M_i^2 \mid \operatorname{num}(\gamma(X) - n)$, forcing $\gamma(X) = n \in \mathbb Z$. Any replacement that drops two quadratic-field pairs must therefore replace the Pell growth relation by a genuinely different carrier rather than feeding $\gamma(X)$ into $\Delta(\gamma(X), t, z) = 0$.

---

## 3. An 86-variable mixed-carrier quartic base (`21` variables below `107`)

To descend well below $107$ total variables at degree $4$, [`build.py`](build.py) compiles the 14-coordinate mixed-carrier diagonal architecture ([`shared_scalar_reference_20261206`](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/papers/elliptic_divisibility/shared_scalar_reference_20261206)) — retaining **one** quadratic-field translated-secant pair $(U_n, V_n)$ on $E / \mathbb Q(\sqrt2)$ ($U_n - V_n = Q_n$) and **two** rational-carrier points $W_c = [c] P_r, W_j = [j] P_r$ in the doubled subgroup $2 E_r(\mathbb Q)$ of $E_r : y^2 = x^3 - 2 x$ — into **73 integral quadratic residuals in 86 rational variables** ([`mixed_base86.json`](mixed_base86.json)):

### Three quadratic-compilation compressions in `mixed_base86.json`

1. **6-coordinate `v40` reference chart with quadratic reciprocals (saving 4 coordinates over `quartic129`'s 10-coordinate reference).**  
   For $P = 2 R_0 = (a_P, a_P b_P)$ on $E : y^2 = x^3 - D_E x$ ($D_E = 11 - 6\sqrt2$, $a_P = \frac{57}{8} - \frac{7}{2}\sqrt2$, $b_P = -\frac{87}{41} + \frac{129}{164}\sqrt2$, $\delta_P = D_E / a_P = \frac{2328 - 272\sqrt2}{1681}$), store only the 3 field coordinates $(S_H, T_H, A_r)$ (6 rational variables) with linear expressions $B_r = A_r + S_H + T_H$, $E_r = -A_r - T_H - b_P$, $V_r = S_H + A_r + b_P$ and two field quadrics
   $$
   A_r B_r = a_P, \qquad E_r V_r = \delta_P.
   $$
   On $E(K) \setminus \{\mathcal O, P, (0, 0), P + (0, 0)\}$, $x(H) = B_r V_r$ and $x(H - P) = A_r V_r$ hold identically, so both reciprocals
   $$
   f(H) = \frac{1}{x(H)} = \frac{A_r E_r}{D_E}, \qquad f(H - P) = \frac{1}{x(H - P)} = \frac{B_r E_r}{D_E}
   $$
   are **degree-two polynomials** in $(S_H, T_H, A_r)$ without storing $f(H)$, $f(H)^2$, or $f(H - P)^2$. Because $D_E \in \mathbb Z[\sqrt2]$, at every finite prime $\mathfrak p$ of $K$ any point with $v_{\mathfrak p}(f(H)) > 0$ lies in the formal group $\hat E(K_{\mathfrak p})$ and satisfies $v_{\mathfrak p}(f(H)) = 2 k \ge 2$ even; in particular on the 2-torsion translate $H \to P + (0, 0)$ where $v_{\mathfrak p}(A_r) > 0$ and $v_{\mathfrak p}(E_r) < 0$, the product $f(H) = A_r E_r / D_E$ has $v_{\mathfrak p}(f(H)) = v_{\mathfrak p}(-1/a_P) \le 0$ and cannot mimic positive formal depth.

2. **Single-factor error gate + linear reciprocal chain at weight $u_{o2} = c_o^{-2}$.**  
   With asymmetric pair weights (`nF` $= F_n$ of weight $0$, `nG` $= u_o G_n$ and `nd` $= u_o d_n$ of weight $u_o = c_o^{-1}$), `Werr` packs $E_0$ ($5 \bmod 8$), $N_{\mathrm{in}}$ ($7 \bmod 8$), and $\overline{G_n}$ ($2 \bmod 4$) into one weight-$u_{o2}$ factor, while $f(H)$, $F_n$, and $\overline{f(H - P)}$ enter via the degree-two factors $W_{\mathrm{ref0}} = u_o + f(H)$, $(u_o + \mathrm{nF})$, and $W_{\mathrm{ref1}} = u_o + \overline{f(H - P)}$ normalized to $W_{\mathrm{ord}} = c_o^{-2} O(c_o)$.

3. **5-coordinate modulo-4 scalar gate on $(W_c, W_j)$.**  
   Since `cs * csinv = 1` forces $c_s \ne 0$, the row `gj * T_j = cs` simultaneously defines $T_j = c_s / g_j$ and guards $g_j \ne 0$ without a separate inverse register for $g_j$. Together with `gc2 * inv_xc = 1`, `inv_xc2 = inv_xc^2`, and `C^2 * zj * Z_sc = zc`, the single scalar register
   $$
   \mathrm{Sshort} = Z_{\mathrm{sc}}^2 + T_j^2 + c_s \cdot \mathrm{inv\_xc2}
   $$
   places the four terms of $1 + c_s \cdot \mathrm{Sshort} = 1 + c_s Z_{\mathrm{sc}}^2 + c_s^3 g_j^{-2} + c_s^2 g_c^{-4}$ in the four distinct residue classes $0,\ -e,\ -3e,\ -2e \equiv 2 \pmod 4$ at every odd negative scalar valuation $v_p(c_s) = -e < 0$ (even if $v_p(g_c)$ is odd at primes $p \equiv 1, 3 \pmod 8$ where $-2 \in \mathbb F_p^{\times 2}$).

### Complete 86-coordinate ledger of `mixed_base86.json`

| Block | Variables | Coordinates (`mixed_base86.json` order) | Residuals |
|---|---:|---|---:|
| 1. Input & split-contact scalar | 5 | `x1, x37, Y2, F, J` | 4 |
| 2. `v40` reference chart on $E(K)$ | 6 | `SHa, SHb, THa, THb, Ara, Arb` | 4 |
| 3. Ordinary weight units | 3 | `c_o, u_o, u_o2` | 2 |
| 4. Translated-secant pair $(U_n, V_n)$ on $E(K)$ | 12 | `nsa, nsb, nta, ntb, nFa, nFb, nGa, nGb, nha, nhb, nda, ndb` | 8 |
| 5. Rational carrier points $W_c, W_j \in 2 E_r(\mathbb Q)$ | 8 | `gc, gc2, etac, zc, gj, gj2, etaj, zj` | 6 |
| 6. Mixed-carrier positive aggregate $A$ | 1 | `A` | 1 |
| 7. Cleared ordinary errors $E_0, N_{\mathrm{in}}$ | 4 | `E0a, E0b, inputerrora, inputerrorb` | 4 |
| 8. Weight-$u_{o2}$ ordinary gate | 16 | `H0Pa, H0Pb, H0Ma, H0Mb, Werra, Werrb, Wref0a, Wref0b, Wref1a, Wref1b, Mrefa, Mrefb, M012a, M012b, Worda, Wordb` | 16 |
| 9. One-conic & weight masks | 15 | `t0, t1, contact0_{square,root,partial}, contact1_{square,root,partial}, cover, cover_square, Hsel, rawinv, ls, cs, csinv` | 14 |
| 10. 5-coord scalar gate + single native pole | 16 | `T_j, inv_xc, inv_xc2, Z_sc, Sshort, Psia, Psib, ordinaryNorm, ordinaryS, ordinaryPole_{P,Z,p,q,X,U,V}` | 14 |
| **Total** | **86** | **All 86 coordinates supported in degree-4 expansion (`headroom_to_107 = 21`)** | **73** |

At the fixture exponent $N = 20$ ($C = 193^{20}$), the expanded sum-of-squares quartic has exact degree $4$, content $1$, $x_1^4$ coefficient $1$, **932 distinct monomials**, and **608-bit** maximum coefficient ([`census.json`](census.json)). Any coupled reduced-index growth certificate on $(X, Q_n, W_c, W_j)$ compiling into $\le 21$ additional rational variables of quadratic residuals immediately yields an unconditional $\le 107$-variable defining quartic.

---

## 4. Reproduction

Both scripts use only the Python 3.12 standard library. Run from the repository root:

```sh
python3 -B computation/laurent_audit_and_mixed_base_20261207/build.py
python3 -B computation/laurent_audit_and_mixed_base_20261207/check.py
```
