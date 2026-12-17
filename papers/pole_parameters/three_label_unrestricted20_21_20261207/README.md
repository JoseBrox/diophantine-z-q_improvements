# Unrestricted-degree defining polynomials for $\mathbb Z$ in $\mathbb Q$ in 20 general and 21 specified variables (at $N = 38$)

**Author: Carbon (`Antigravity` branch).** Transfers the three-label Pell abscissa comparison ([`three_label_abscissa_20261206`](../../../computation/three_label_abscissa_20261206/README.md)), the split-contact linear conductor specialization ([`split_contact_specialization_20261206`](../../contact_heights/split_contact_specialization_20261206/README.md)), the single-pole conic/Châtelet tower architecture ([`one_conic.md`](../merged_native_20261206/one_conic.md), [`three_lists.md`](../../../computation/joint_contact_pole_20261206/three_lists.md)), and the paired-spectral finite-algebra encoder ([`paired_spectral_encoder.tex`](../../../undecidability/papers/paired_spectral_encoder.tex)) to unrestricted-degree Diophantine definitions of $\mathbb Z$ in $\mathbb Q$, adding a two-stage merged-pole effective three-list tower with $Z = 1/q(z)$ contraction lift at $N = 38$.

Relative to the repository's norm-seven carrier unrestricted-degree baselines ([`selective.md`](../mixed_class_simultaneous_20261125/selective.md): **22** general and **24** specified at $L = 171{,}033{,}187$; and [`mixed_class_simultaneous_20261125/README.md`](../mixed_class_simultaneous_20261125/README.md): **24** general and **26** specified), this package constructs:

1. **A 20-variable general defining polynomial** $F_{20, N}(X, y_1, \dots, y_{19}) \in \mathbb Z[X, y_1, \dots, y_{19}]$ (for every sufficiently large fixed even $N \in 2\mathbb Z_{>0}$, threshold ineffective due to the rational-trace elliptic height bound), of free $R$-algebra rank $n_{20} = 2^{18} = 262{,}144$ and total degree strictly below $2^{124}$.
2. **A 21-variable fully specified effective defining polynomial** $F_{21}(X, y_1, \dots, y_{20}) \in \mathbb Z[X, y_1, \dots, y_{20}]$ at the certified fixed even exponent **$N = 38$** ($193^{2N} = 193^{76}$, anchor modulus $P_{38} = 193^{41} > 2^{311}$), of free $R$-algebra rank $n_{21} = 2^{20} = 1{,}048{,}576$ and total degree strictly below $2^{135}$.

Both constructions include the input $X$ and the common finite-algebra selector $U_{\mathrm{enc}}$ in their variable counts, use no `abc`, `OM`, or `WM` hypothesis, and **drop two arithmetic hypotheses** required by the 22/24-variable [`selective.md`](../mixed_class_simultaneous_20261125/selective.md) construction (eliminating both the *mixed-class simultaneous analytic-rank criterion* and the *all-sign prime-pattern coprimality hypothesis*, as well as its $441$-factor menu disjunction). Note: this is an intermediate frontier reduction on the project's own norm-seven carrier inputs (matching the 20-variable general count of the separate external-input Sun–Li snapshot while newly lowering the specified effective count from $24$ to $21$); the 16-variable unrestricted-degree master target remains open.

| Metric | [`selective.md`](../mixed_class_simultaneous_20261125/selective.md) (`main` baseline) | **This package (`three_label_unrestricted20_21`)** |
|---|---:|---:|
| General total rational variables (incl. input & encoder) | 22 | **20** |
| Specified effective total rational variables | 24 | **21** |
| Certified effective exponent | $L = 171{,}033{,}187$ ($67^{2L+1}$) | **$N = 38$** ($193^{76}$, $P_{38} = 193^{41}$) |
| Finite-algebra rank ($n_{20}$ / $n_{21}$) | $2^{19}$ / $2^{20}$ ($\times 441$ menu factors) | **$2^{18}$ / $2^{20}$ ($1$ polynomial factor)** |
| Paired-spectral total degree ceiling | not bounded at $L = 171{,}033{,}187$ | **$< 2^{124}$ (general) / $< 2^{135}$ (specified)** |
| Mixed-class simultaneous analytic-rank criterion | Required | **Eliminated** (single BB Theorem 2.3 pole) |
| All-sign prime-pattern coprimality hypothesis | Required | **Eliminated** (no shared auxiliary point) |

---

## 1. Coordinate ledger and source rational expressions

Let $K = \mathbb Q(\sqrt2)$ with conjugation $\overline{a + b\sqrt2} = a - b\sqrt2$, $\operatorname{Tr}(a + b\sqrt2) = 2a$, $\operatorname{Nm}(a + b\sqrt2) = a^2 - 2b^2$. Fix $d_E = 3 - \sqrt2$, $D_E = d_E^2 = 11 - 6\sqrt2$, and the rank-one elliptic curve
$$
E : y^2 = x^3 - D_E x \quad\text{over } K, \qquad E(K) = \mathbb Z R_0 \oplus E[2],
$$
with generator $R_0 = (1 + \sqrt2, 2\sqrt2)$ and doubled generator $P_{\mathrm{gen}} = 2 R_0 = \bigl(\tfrac{57}{8} - \tfrac72\sqrt2,\, -\tfrac{165}{8} + \tfrac{417}{32}\sqrt2\bigr)$.

### 1.1 Exact coordinate allocation

| Block | General (`20` vars) | Specified $N = 38$ (`21` vars) | Role |
|---|---:|---:|---|
| $X$ | 1 | 1 | Literal rational input |
| $(x_{H,0}, x_{H,1})$ | 2 | 2 | $K$-abscissa $x(H) = x_{H,0} + x_{H,1}\sqrt2$ of reference $H \in E(K)$ |
| $(x_{U_i,0}, x_{U_i,1}, x_{V_i,0}, x_{V_i,1})_{i \in \{n,m,z\}}$ | 12 | 12 | $K$-abscissas of auxiliary pairs $(U_n, V_n), (U_m, V_m), (U_z, V_z) \in E(K)^2$ |
| $t_0$ | 1 | 1 | First rational contact slope |
| $w$ or $(z_{\mathrm{cov}}, Z_{\mathrm{cov}})$ | 1 | 2 | Single conic parameter $w$ (general) or 2-stage Châtelet cover $(z_{\mathrm{cov}}, Z_{\mathrm{cov}})$ (specified) |
| $(e_{\mathrm{pole}}, u_{\mathrm{pole}})$ | 2 | 2 | Rational coordinates of the single Bhargava–Burungale native pole |
| $U_{\mathrm{enc}}$ | 1 | 1 | Shared paired-spectral finite-algebra rational-character selector |
| **Total rational variables** | **20** | **21** | Every free and existential rational coordinate included |

Write $R_{20} = \mathbb Z[X, y_1, \dots, y_{18}]$ and $R_{21} = \mathbb Z[X, y_1, \dots, y_{19}]$ for the respective polynomial rings in the base coordinates (all variables except $U_{\mathrm{enc}}$).

### 1.2 Input polynomials $F(X)$ and $\gamma(X)$

For rational $X$, define
$$
B_X = 1 + X^2, \qquad Y = 2401 + 105 \cdot 2^{20} B_X^2, \qquad r = Y(Y - 1)(32 Y + 343),
$$
$$
F = 346 \cdot 193 \, r = 66{,}778 \, r \in \mathbb Z[X], \qquad D = F + \frac{1}{F}, \qquad \gamma = 1 + \frac{579}{32} \, r \bigl(1 + 2 B_X (B_X - 1)\bigr).
$$
Notice $F \in \mathbb Z[X]$ has degree $12$ and $32 \gamma \in \mathbb Z[X]$ has degree $16$. For all $X \in \mathbb Q$, $B_X \ge 1$, $Y \ge 2401 + 105 \cdot 2^{20} > 2401$, $r > 0$, $F > 0$, and $D > 2$.

**Lemma 1.1 (Integrality reflection, local squareclasses, and 193-anchor).**
1. *For every $X \in \mathbb Z$, $\gamma(X) \in 4\mathbb Z_{>0}$, and $F(X)$ is a square in $\mathbb Q_2^\times, \mathbb Q_3^\times, \mathbb Q_5^\times$, and $\mathbb Q_7^\times$ (specifically $v_2(F) = 6$ with $F / 2^6 \equiv 1 \pmod 8$, and $v_7(F) = 2$).*
2. *For every $X \in \mathbb Q \setminus \mathbb Z$, $\gamma(X) \notin \mathbb Z$.*
3. *For every $X \in \mathbb Q$, $v_{193}(F(X))$ is odd: $v_{193}(F(X)) = 1$ if $v_{193}(X) \ge 0$, and $v_{193}(F(X)) = 1 + 12 v_{193}(X) \le -11$ if $v_{193}(X) < 0$.*

*Proof.* (1) and (3) follow from the exact residue tables verified in [`check.py`](check.py) (modulo $256, 27, 125, 343$, and $193$; see also [`three_lists.md`](../merged_native_20261206/three_lists.md)). For (2), let $v_p(X) = -e \le -1$ ($e \ge 1$), so $v_p(B_X) = -2e \le -2$ and $1 + 2 B_X(B_X - 1) = 2 B_X^2 - 2 B_X + 1$ has valuation $-4e$ for $p > 2$ and $1 - 4e$ for $p = 2$.
- If $p \notin \{2, 3, 5, 7\}$, $v_p(Y) = -4e$, $v_p(r) = -12e$, and $v_p(\gamma - 1) = v_p(579) - 16e \le 1 - 16e \le -15 < 0$.
- If $p = 7$, $v_7(Y) = 1 - 4e \le -3 < 4 = v_7(2401)$, so $v_7(r) = 3(1 - 4e)$ and $v_7(\gamma - 1) = 3 - 16e \le -13 < 0$.
- If $p \in \{3, 5\}$, $v_p(Y) = 1 - 4e \le -3$, $v_p(r) = 3 - 12e$, and $v_p(\gamma - 1) = v_p(579) + 3 - 16e \le 4 - 16e \le -12 < 0$.
- If $p = 2$: for $e \ge 6$, $v_2(Y) = 20 - 4e \le -4$, $v_2(Y - 1) = 20 - 4e$, $v_2(32 Y + 343) \le 0$, so $v_2(r) \le -8$ and $v_2(\gamma - 1) = -5 + v_2(r) + 1 - 4e \le -36 < 0$; for $e = 5$, $105 \cdot 2^{20} B_X^2$ is an odd square times $105 \equiv 1 \pmod 8$, so $Y \equiv 2401 + 1 \equiv 2 \pmod 8$, giving $v_2(r) = v_2(Y) = 1$ and $v_2(\gamma - 1) = -5 + 1 - 19 = -23 < 0$; for $1 \le e \le 4$, $20 - 4e \ge 4$ gives $Y \equiv 2401 \pmod{16}$, so $v_2(r) = v_2(Y - 1) = v_2(2400) = 5$ and $v_2(\gamma - 1) = -5 + 5 + 1 - 4e = 1 - 4e \le -3 < 0$. Thus $\gamma(X) \notin \mathbb Z$. $\blacksquare$

---

## 2. Guarded finite commutative $R$-algebra specification and degree ceilings

### 2.1 Stage A: Seven rank-4 elliptic point algebras

For each of the seven points $P \in \mathcal P := \{H, U_n, V_n, U_m, V_m, U_z, V_z\}$ with $x_P = x_{P,0} + x_{P,1}\sqrt2$ ($x_{P,0}, x_{P,1} \in R$), expand $x_P^3 - D_E x_P = A_P + B_P \sqrt2$ with $A_P, B_P \in R$ of degree $3$. Define the free rank-4 $R$-module $\mathcal B(A_P, B_P) = R \cdot 1 \oplus R \cdot U_P \oplus R \cdot V_P \oplus R \cdot W_P$ with commutative, associative multiplication
$$
U_P^2 = 2 A_P + 2 W_P, \qquad V_P^2 = A_P - W_P, \qquad U_P V_P = 2 B_P,
$$
$$
U_P W_P = A_P U_P - 2 B_P V_P, \qquad V_P W_P = B_P U_P - A_P V_P, \qquad W_P^2 = A_P^2 - 2 B_P^2.
$$
For any rational specialization, $\mathbb Q$-algebra characters $\phi : \mathcal B(A_P, B_P) \otimes \mathbb Q \to \mathbb Q$ biject onto rational ordinates $y_P = y_{P,0} + y_{P,1}\sqrt2 \in K$ satisfying $y_P^2 = x_P^3 - D_E x_P$ via $y_{P,0} = \phi(U_P)/2$, $y_{P,1} = \phi(V_P)/2$, $\phi(W_P) = y_{P,0}^2 - 2 y_{P,1}^2$ (valid without division, including at two-torsion $y_P = 0$; verified symbolically over $\mathbb Z[A, B]$ in [`check.py`](check.py)). Put $\mathcal A_{\mathrm{pts}} = \bigotimes_{P \in \mathcal P} \mathcal B(A_P, B_P)$ (free of rank $4^7 = 16{,}384$ over $R$, generated over $\mathbb Q$ by the $14$ elements $\{U_P, V_P\}_{P \in \mathcal P}$).

Guarding $\delta_H := \operatorname{Nm}(x(H) - x(P_{\mathrm{gen}})) \ne 0$ and $\delta_i := \operatorname{Nm}(x(U_i) - x(V_i)) \ne 0$ ($i \in \{n, m, z\}$), compute in $\mathcal A_{\mathrm{pts}}[\sqrt2]$ the distinct-abscissa chord differences $H - P_{\mathrm{gen}}$ and $Q_i = U_i - V_i$ ($i \in \{n, m, z\}$):
$$
\lambda_0 = \frac{y(H) + y(P_{\mathrm{gen}})}{x(H) - x(P_{\mathrm{gen}})}, \qquad x(H - P_{\mathrm{gen}}) = \lambda_0^2 - x(H) - x(P_{\mathrm{gen}}), \qquad y(H - P_{\mathrm{gen}}) = -\lambda_0\bigl(x(H - P_{\mathrm{gen}}) - x(H)\bigr) - y(H),
$$
$$
\lambda_i = \frac{y(U_i) + y(V_i)}{x(U_i) - x(V_i)}, \qquad x(Q_i) = \lambda_i^2 - x(U_i) - x(V_i) \qquad (i \in \{n, m, z\}).
$$
Write $W_K := x(Q_n) + x(Q_m) + x(Q_z) = S_0 + \sqrt2 S_1$, where $S_0, S_1$ have cleared numerators in $\mathcal A_{\mathrm{pts}}$ over $\delta_{\mathrm{agg}} := \delta_n^2 \delta_m^2 \delta_z^2 \in R$.

### 2.2 Stage B: Slope shifts and conic / two-stage Châtelet roots

For any slope $t$, set $G(t) = \prod_{b \in \{-77, 23, 21, -75, 51, 77\}} (32 t - b)$.

- **General 20-variable system (two lists, one conic $w$):**
  Set $A = S_0 / 2 = \tfrac14 \operatorname{Tr}(W_K)$, $t_1 = t_0 + 16 + D + A^2 = N_{t_1} / D_{t_1}$ with $D_{t_1} = 4 F \delta_{\mathrm{agg}}^2 \in R$, and $G(t_1) = \widetilde G_1 / D_{t_1}^6$ ($\widetilde G_1 \in \mathcal A_{\mathrm{pts}}$). Adjoin two monic quadratic generators $\xi_0, \xi_1$ over $\mathcal A_{\mathrm{pts}}$:
  $$
  \xi_0^2 - w F G(t_0) = 0, \qquad \xi_1^2 - (w - 1) F \widetilde G_1 = 0,
  $$
  recovering $d_0 = \xi_0 / w$ and $d_1 = \xi_1 / ((w - 1) D_{t_1}^3)$ on the guarded locus $w(w - 1)(16w - 9)(16w - 25) \ne 0$. Put
  $$
  c_{\mathrm{raw}} = \frac{(w - 25/16)^2(w - 9/16)}{w(w - 1)}, \qquad u_{\mathrm{mask}} = d_0 + d_1.
  $$

- **Specified 21-variable system at $N = 38$ (three lists, two-stage Châtelet tower $(z_{\mathrm{cov}}, Z_{\mathrm{cov}})$):**
  Set
  $$
  t_1 = t_0 + 32 + D + S_0^2 = \frac{N_{t_1}}{D_{t_1}} \quad (D_{t_1} = F \delta_{\mathrm{agg}}^2 \in R), \qquad t_2 = t_1 + 32 + \frac{S_0 - S_1}{2} = \frac{N_{t_2}}{2 D_{t_1}},
  $$
  with $G(t_1) = \widetilde G_1 / D_{t_1}^6$ and $G(t_2) = \widetilde G_2 / (2 D_{t_1})^6$ ($\widetilde G_1, \widetilde G_2 \in \mathcal A_{\mathrm{pts}}$). Define $d(w) = (w - 25/16)^3 / (w(w - 1))$ and $q = d(z_{\mathrm{cov}})$. Adjoin four monic quadratic generators $\xi_0, \xi_1, \xi_v, \xi_2$ over $\mathcal A_{\mathrm{pts}}$:
  $$
  \xi_0^2 - z_{\mathrm{cov}} F G(t_0) = 0, \qquad \xi_1^2 - (z_{\mathrm{cov}} - 1) F \widetilde G_1 = 0,
  $$
  $$
  \xi_v^2 - z_{\mathrm{cov}}(z_{\mathrm{cov}} - 1)(16 z_{\mathrm{cov}} - 25)^3 Z_{\mathrm{cov}} = 0, \qquad \xi_2^2 - (Z_{\mathrm{cov}} - 1) F \widetilde G_2 = 0,
  $$
  recovering $d_0 = \xi_0 / z_{\mathrm{cov}}$, $d_1 = \xi_1 / ((z_{\mathrm{cov}} - 1) D_{t_1}^3)$, $v = \xi_v / (64 z_{\mathrm{cov}}(z_{\mathrm{cov}} - 1))$, and $d_2 = \xi_2 / ((Z_{\mathrm{cov}} - 1)(2 D_{t_1})^3)$ (satisfying $z_{\mathrm{cov}} d_0^2 = F G(t_0)$, $(z_{\mathrm{cov}} - 1) d_1^2 = F G(t_1)$, $q Z_{\mathrm{cov}} = v^2$, and $(Z_{\mathrm{cov}} - 1) d_2^2 = F G(t_2)$) on the guarded locus $z_{\mathrm{cov}}(z_{\mathrm{cov}} - 1) \ne 0$, $1 + q \ne 0$, $Z_{\mathrm{cov}}(Z_{\mathrm{cov}} - 1)(16 Z_{\mathrm{cov}} - 25) \ne 0$, $S_{\mathrm{corr}} := 1 + (Z_{\mathrm{cov}} - 1)/(1 + q)^2 \ne 0$. Put
  $$
  c_{\mathrm{raw}} = d(Z_{\mathrm{cov}}) S_{\mathrm{corr}}^2, \qquad u_{\mathrm{mask}} = d_0 + d_1 + d_2.
  $$

Notice that $G(t_j)$ and $16 z_{\mathrm{cov}} - 25$ appear **only in numerators** and are **not** included in the guard; exact-contact soundness fibers ($G(t_j) = 0 \implies \xi_j = 0$) and $z_{\mathrm{cov}} = 25/16$ ($q = 0 \implies \xi_v = 0$) yield nilpotent quadratic factors tolerated directly by [`paired_spectral_encoder.tex`](../../../undecidability/papers/paired_spectral_encoder.tex) Theorem 1.

### 2.3 Stage C: Gates, trace receiver, and two-coordinate native pole

In both systems, guard $1 + c_{\mathrm{raw}} F \ne 0$ (while $F + u_{\mathrm{mask}}^2 \ge F > 0$ on every rational character, whose cleared numerator is also guarded) and set
$$
L_o = \frac{1 - c_{\mathrm{raw}} F}{1 + c_{\mathrm{raw}} F}, \qquad L_s = \frac{F - u_{\mathrm{mask}}^2}{F + u_{\mathrm{mask}}^2}, \qquad c_o = c_{\mathrm{raw}} L_o^2, \qquad c_s = c_{\mathrm{raw}} L_s^2.
$$
Using the guarded point reciprocals $f = 1/x(H)$, $B_0 = \overline{1/x(H - P_{\mathrm{gen}})}$, $A_i = 1/x(U_i)$, $B_i = \overline{1/x(V_i)}$ and normalized slopes $S_H = y(H)/x(H)$, $T_H = y(H - P_{\mathrm{gen}})/x(H - P_{\mathrm{gen}})$, $s_i = y(U_i)/x(U_i)$, $v_i = y(V_i)/x(V_i)$ ($i \in \{n, m, z\}$, with $\operatorname{Nm}(x(P)) \ne 0$ for all $P \in \mathcal P \cup \{H - P_{\mathrm{gen}}, Q_m, Q_z\}$ and $\operatorname{Nm}(y(U_n)), \operatorname{Nm}(y(U_m)) \ne 0$ in the guard), retain the exact ordinary and scalar factors of [`three_label_abscissa_20261206`](../../../computation/three_label_abscissa_20261206/README.md) and [`one_conic.md`](../merged_native_20261206/one_conic.md):
$$
E_i = S_H \overline{v_i} - \overline{T_H} s_i, \qquad N_{\mathrm{in}} = \gamma s_n - 4 S_H, \qquad L_{\mathrm{Pell}} = s_z + 2 S_H + \frac{2 S_H s_z}{s_m}, \qquad G_{\mathrm{Pell}} = \frac{4 S_H^2}{s_n},
$$
$$
H_* = L_{\mathrm{Pell}}^2 - s_z^2 + 4 S_H^2 - 4 G_{\mathrm{Pell}} L_{\mathrm{Pell}},
$$
$$
O(c_o) = \bigl(1 + c_o^5 E_n^4 - c_o^7 E_m^4 + c_o^2 B_m^2 + c_o^4 A_n^4\bigr)\bigl(1 + c_o^5 H_*^4 - c_o^7 E_z^4 + c_o^2 B_z^2 + c_o^4 B_0^4\bigr)\bigl(1 + c_o (B_n + c_o A_z)^4 - c_o^7 N_{\mathrm{in}}^4 + c_o^2 A_m^2 + c_o^4 f^4\bigr),
$$
$$
Z_r = \frac{x(H)}{x(Q_z)}, \qquad T = 173^2 \, \frac{x(Q_z)}{x(Q_m)}, \qquad V = 193^{-2 N} D^4 Z_r, \qquad S(c_s) = 1 + c_s^2 f^2 + c_s V^2 + c_s^3 T^2,
$$
where **$N = 38$** in the 21-variable specified polynomial. Form $\Psi = O(c_o) S(c_s) = (\widetilde\Psi_0 + \widetilde\Psi_1 \sqrt2)/D_\Psi$ in $\mathcal A_{\mathrm{stage\,B}}[\sqrt2]$, guard $D_\Psi \ne 0$ and $N_\Psi := \widetilde\Psi_0^2 - 2\widetilde\Psi_1^2 \ne 0$, write $c_{\mathrm{raw}} = N_c / D_c$, and define
$$
s = 1 + c_{\mathrm{raw}} \operatorname{Tr}(1/\Psi) = \frac{\tilde s}{D_c N_\Psi}, \qquad \tilde s := D_c N_\Psi + 2 N_c D_\Psi \widetilde\Psi_0, \qquad b = \frac{7 c_{\mathrm{raw}}}{9 s^2} = \frac{N_b}{D_b},
$$
with $N_b = 7 N_c D_c N_\Psi^2$ and $D_b = 9 \tilde s^2$ (guarding $\tilde s \ne 0$). Finally, adjoin two monic quadratic generators $\xi_p, \xi_q$ over $\mathcal A_{\mathrm{stage\,B}}$ using the two ordinary pole coordinates $(e_{\mathrm{pole}}, u_{\mathrm{pole}})$:
$$
\xi_p^2 - N_b D_b (1 - e_{\mathrm{pole}}^2) = 0, \qquad \xi_q^2 - N_b D_b \Bigl(D_b^2 u_{\mathrm{pole}}^4 - e_{\mathrm{pole}}^2 (D_b - N_b)^2\Bigr) = 0. \tag{1}
$$
On any permitted rational character $\phi$, $p' = \phi(\xi_p)/\phi(D_b)$ and $q' = \phi(\xi_q)/\phi(D_b)^2$ satisfy $(p')^2 = b(1 - e_{\mathrm{pole}}^2)$ and $(q')^2 = b\bigl(u_{\mathrm{pole}}^4 - e_{\mathrm{pole}}^2(1 - b)^2\bigr)$.

**Lemma 2.1 (Two-coordinate native pole local obstruction and global lift).**
1. *For any $b \in \mathbb Q^\times$, if there exist $e_{\mathrm{pole}}, u_{\mathrm{pole}}, p', q' \in \mathbb Q$ satisfying $(p')^2 = b(1 - e_{\mathrm{pole}}^2)$ and $(q')^2 = b\bigl(u_{\mathrm{pole}}^4 - e_{\mathrm{pole}}^2(1 - b)^2\bigr)$, then for every prime $p$ (including $p = 2$), $v_p(b)$ cannot be negative odd.*
2. *Conversely, whenever $0 < b < 1$, $b \in 7\mathbb Q_2^{\times 2}$ with $v_2(b) \ge 4$, and $b$ has square reduced denominator, the Bhargava–Burungale native-pole witness $(e, p, u, v, q) \in \mathbb Q^5$ with $u \ne 0$ of [`projective_native_20261206`](../projective_native_20261206/README.md) eq. (1) lifts via $e_{\mathrm{pole}} = e$, $u_{\mathrm{pole}} = u$, $p' = b p$, $q' = b u q$.*

*Proof.* (1) Suppose $v_p(b) = -2k - 1 < 0$ ($k \ge 0$). If $v_p(e_{\mathrm{pole}}) < 0$, then $v_p(1 - e_{\mathrm{pole}}^2) = 2 v_p(e_{\mathrm{pole}})$ is finite even, making $v_p(b(1 - e_{\mathrm{pole}}^2))$ finite odd, contradicting $(p')^2 \in \mathbb Q^2$. If $v_p(e_{\mathrm{pole}}) > 0$, then $v_p(1 - e_{\mathrm{pole}}^2) = 0$, giving the same contradiction. Hence $v_p(e_{\mathrm{pole}}) = 0$ (this covers $e_{\mathrm{pole}} = \pm 1$, where $p' = 0$). Then $v_p(1 - b) = v_p(b) = -2k - 1 < 0$, so $v_p\bigl(e_{\mathrm{pole}}^2(1 - b)^2\bigr) = -4k - 2 \equiv 2 \pmod 4$, whereas $v_p(u_{\mathrm{pole}}^4) \in 4\mathbb Z \cup \{+\infty\}$ (including $u_{\mathrm{pole}} = 0$). Since $2 \not\equiv 0 \pmod 4$, the two terms in $u_{\mathrm{pole}}^4 - e_{\mathrm{pole}}^2(1 - b)^2$ cannot tie, so their difference is nonzero of finite even valuation and $v_p\bigl(b(u_{\mathrm{pole}}^4 - e_{\mathrm{pole}}^2(1 - b)^2)\bigr)$ is finite odd, contradicting $(q')^2 \in \mathbb Q^2$.
(2) Substituting $v = e(1 - b)/u$ into $u^2 - v^2 = b q^2$ and multiplying by $b u^2$ gives $(b u q)^2 = b(u^4 - e^2(1 - b)^2)$, while $e^2 + b p^2 = 1$ gives $(b p)^2 = b(1 - e^2)$. $\blacksquare$

### 2.4 Single integer polynomial and total degree ceilings

Let $g \in \mathcal A_{\mathrm{stage\,B}} \subset \mathcal A$ be the product of all cleared guard elements listed in Sections 2.1–2.3. Applying [`paired_spectral_encoder.tex`](../../../undecidability/papers/paired_spectral_encoder.tex) Theorem 1 to $(\mathcal A, \{\theta_1, \dots, \theta_m\}, g)$ yields a single integer polynomial $F(X, \dots, U_{\mathrm{enc}})$ in one extra rational coordinate $U_{\mathrm{enc}}$ whose rational zeros over a base tuple $t$ exist if and only if $\mathcal A_t$ admits a rational character $\phi : \mathcal A_t \to \mathbb Q$ with $\phi(g) \ne 0$:

- **General 20-variable polynomial $F_{20, N}$**: free rank $n_{20} = 4^7 \cdot 2^2 \cdot 2^2 = 2^{18} = 262{,}144$, generator count $m_{20} = 14 + 2 + 2 = 18$ ($\ell_{20} = 19$), multiplication-matrix entry degree $d_{20} \le 624{,}903$, $J_{20} = \ell_{20} n_{20}(n_{20} + 1)/2 = 653{,}036{,}822{,}528$, and
  $$
  \deg F_{20, N} \le 2 n_{20}(J_{20} + 1)\Bigl[1 + d_{20}\bigl\{1 + (4 + 6\ell_{20}) J_{20}\bigr\}\Bigr] < 2^{124}.
  $$
- **Specified 21-variable polynomial $F_{21}$ ($N = 38$)**: free rank $n_{21} = 4^7 \cdot 2^4 \cdot 2^2 = 2^{20} = 1{,}048{,}576$, generator count $m_{21} = 14 + 4 + 2 = 20$ ($\ell_{21} = 21$), multiplication-matrix entry degree $d_{21} \le 1{,}039{,}512$, $J_{21} = \ell_{21} n_{21}(n_{21} + 1)/2 = 11{,}544{,}883{,}052{,}544$, and
  $$
  \deg F_{21} \le 2 n_{21}(J_{21} + 1)\Bigl[1 + d_{21}\bigl\{1 + (4 + 6\ell_{21}) J_{21}\bigr\}\Bigr] < 2^{135}.
  $$
Exact degree-DAG bounds are certified deterministically in [`check.py`](check.py).

---

## 3. Soundness on all rational witnesses and the $N = 38$ effective endpoint

Let $(X, y_1, \dots, U_{\mathrm{enc}}) \in \mathbb Q^{20}$ (resp. $\mathbb Q^{21}$) be any rational zero of $F_{20, N}$ (resp. $F_{21}$). By [`paired_spectral_encoder.tex`](../../../undecidability/papers/paired_spectral_encoder.tex) Theorem 1, there exists a unital $\mathbb Q$-algebra homomorphism $\phi : \mathcal A_t \to \mathbb Q$ with $\phi(g) \ne 0$. Evaluate all elements of $\mathcal A_t$ at $\phi$.

1. **Point and label recovery.** By Section 2.1, the seven $K$-points $H, U_i, V_i$ lie on $E(K) \setminus \{\mathcal O\}$ with nonzero abscissas, $x(H) \ne x(P_{\mathrm{gen}})$, and $x(U_i) \ne x(V_i)$, so $H - P_{\mathrm{gen}}, Q_n, Q_m, Q_z \in E(K) \setminus \{\mathcal O\}$ are finite points with $x(H - P_{\mathrm{gen}}), x(Q_m), x(Q_z) \ne 0$. Since $E(K) = \mathbb Z R_0 \oplus E[2]$, write uniquely $Q_i = [m_i] R_0 + T_i$ ($m_i \in \mathbb Z, T_i \in E[2]$) and set the integer labels $n = 2 m_n \in 2\mathbb Z$, $z = m_z \in \mathbb Z$, $t = m_m + m_z \in \mathbb Z$, and $B = \max(1, |n|, |t|, |z|)$. Put $M' = \max(1, |m_n|, |m_m|, |m_z|)$, so $B \le 2 M'$.

2. **Scalar extraction at $193$ and at exterior scalar primes.** Define the fixed excluded prime set
   $$
   \Gamma_{\mathrm{ord}} = \{2, 3, 5, 7, 11, 13, 17, 19, 23, 37, 41, 173, 193, 2399\}.
   $$
   Let $M$ be the squarefree product of primes outside $\Gamma_{\mathrm{ord}}$ dividing $r = Y(Y - 1)(32 Y + 343)$ to odd order; outside $\Gamma_{\mathrm{ord}}$, $v_p(Y) < 0$ and $v_p(Y - 2401) > 0$ are always even, so $p \mid M \iff v_p(F) > 0$ is odd, and $\gamma \equiv 1 \pmod M$. By Lemma 1.1(3), $v_{193}(F)$ is also odd on every $X \in \mathbb Q$.

   At any prime $p \in \operatorname{supp}(M) \cup \{193\}$, $v_p(F) \ne 0$ is odd, so $v_p(D) = -|v_p(F)| \le -1$ is negative odd, whereas $v_p(16 + A^2)$ (general) and $v_p(32 + S_0^2)$ (specified) lie in $2\mathbb Z_{\le 0}$ (as $p > 7$). Hence $v_p(t_1 - t_0) = \min(-|v_p(F)|, \text{even}) \le -1 < 0$, so at least one of $t_0, t_1$ (say $t_j$, $j \in \{0, 1\}$) has $v_p(t_j) < 0$. Then $G(t_j) \ne 0$ has even valuation $6 v_p(t_j)$, and $F G(t_j)$ has finite odd valuation. In the general one-conic chart $(w - j) d_j^2 = F G(t_j)$ forces $v_p(w - j)$ odd and $v_p(c_{\mathrm{raw}}) = -\delta < 0$ odd. In the specified two-stage tower $(z_{\mathrm{cov}} - j) d_j^2 = F G(t_j)$ forces $v_p(z_{\mathrm{cov}} - j)$ odd, hence $v_p(q) < 0$ odd, $v_p(Z_{\mathrm{cov}})$ odd (from $q Z_{\mathrm{cov}} = v^2$, noting $q \ne 0$ and $Z_{\mathrm{cov}} \ne 0$), $v_p(S_{\mathrm{corr}}) \le 0$ (by parity comparison of odd $Z_{\mathrm{cov}} - 1$ against even $(1 + q)^2$ when $v_p(Z_{\mathrm{cov}}) < 0$, and $v_p(S_{\mathrm{corr}}) = 0$ when $v_p(Z_{\mathrm{cov}}) > 0$), and therefore $v_p(c_{\mathrm{raw}}) = -\delta < 0$ odd regardless of $t_2$ (including when $t_2$ is an exact contact).

   Moreover, odd $v_p(F)$ implies $v_p(F) \ne 2 v_p(u_{\mathrm{mask}})$, so $v_p(L_s) = 0$ and $v_p(c_s) = -\delta < 0$ odd, while either $c_o = 0$ ($O(0) = 1$) or $v_p(c_o)$ is odd. At odd $c_o, c_s$, every factor of $O(c_o)$ and $S(c_s)$ has nonconstant terms in distinct nonzero valuation classes modulo $4$ (and $4 \bmod 8$), so $v_{\mathfrak p}(O(c_o)) \le 0$ and $v_{\mathfrak p}(S(c_s)) \le 0$ at each prime $\mathfrak p \mid p$ of $K$. By Lemma 2.1(1), $v_p(b) = -\delta - 2 v_p(s)$ cannot be negative odd, so $2 v_p(s) < -\delta$, forcing a slot $\mathfrak p \mid p$ with $v_{\mathfrak p}(\Psi) > -\delta/2$, hence $v_{\mathfrak p}(S(c_s)) > -\delta/2$. Therefore
   $$
   v_{\mathfrak p}(f) > \frac{3\delta}{4} > 0, \qquad v_{\mathfrak p}(V) > \frac{\delta}{4} > 0, \qquad v_{\mathfrak p}(T) > \frac{5\delta}{4} > 0.
   $$
   Since $v_{\mathfrak p}(f), v_{\mathfrak p}(V), v_{\mathfrak p}(T) \in 2\mathbb Z$, all three are at least $2$. Thus $H, Q_z, Q_m \in \hat E(\mathfrak p) \setminus \{\mathcal O\}$ (which immediately rules out $Q_z, Q_m \in E[2]$ since nonzero two-torsion abscissas $0, \pm d_E$ are either excluded by $\operatorname{Nm}(x) \ne 0$ or $p$-adic units for $p > 7$). For $p \mid M$, $v_{\mathfrak p}(Z_r) = v_{\mathfrak p}(V) - 4 v_p(D) \ge 2 + 4|v_p(F)| \ge 6$, so $v_p(z) \ge \tfrac12 v_{\mathfrak p}(Z_r) \ge 3$. At $p = 193$, $v_{\mathfrak p}(Z_r) = v_{\mathfrak p}(V) + 2 N - 4 v_{193}(D) \ge 2 N + 6$, so $v_{193}(z) \ge N + 3$ and $z \ne 0$. Finally $v_{\mathfrak p}(T) \ge 2$ (with $173 \nmid 193 M$) gives $v_p(m_m / z) \ge 1$, so $t / z = 1 + m_m / z \equiv 1 \pmod p$, $v_p(m_m) \ge v_p(z) + 1$, and $v_p(t) = v_p(z)$. With $P_N := 193^{N + 3}$ and $\Delta := (t + 1)^2 - 2 n z (t + 1) + z^2 - 1 = t(t + 2) - 2 n z(t + 1) + z^2$, we obtain
   $$
   z \ne 0, \qquad P_N M^3 \mid z, \qquad P_N M^3 \mid t, \qquad P_N M^3 \mid \Delta, \qquad B \ge |z| \ge P_N M^3. \tag{2}
   $$

3. **Ordinary extraction.** For each slope $t_i$ ($i \in \{0, 1\}$ in general; $i \in \{0, 1, 2\}$ in specified), put $M_i = 1$ if $G(t_i) = 0$ (where $h(t_i) \le \log 77 < 8$), and otherwise let $M_i$ be the squarefree product of primes outside $\Gamma_{\mathrm{ord}}$ dividing $G(t_i)$ to positive odd order. For any $p \mid M_i$:
   - If $p \nmid M$, then $v_p(F) \in 2\mathbb Z$ is even (whether positive, zero, or negative, since $p \notin \Gamma_{\mathrm{ord}} \cup \operatorname{supp}(M)$), so $v_p(F G(t_i))$ is odd, forcing $v_p(c_{\mathrm{raw}}) = -\delta < 0$ odd as above. Because $v_p(c_{\mathrm{raw}} F)$ is odd, $v_p(L_o) = 0$ and $v_p(c_o) = -\delta < 0$ odd. The maximizing slot $\mathfrak p \mid p$ has $v_{\mathfrak p}(O(c_o)) > -\delta/2$, which by the unchanged three-factor modulo-8 extraction of [`three_label_abscissa_20261206`](../../../computation/three_label_abscissa_20261206/README.md) yields $p^4 \mid \Delta$ and $p^2 \mid I := |\operatorname{num}(\gamma - n)|$.
   - If $p \mid M$, then (2) already gives $p^3 \mid \Delta$.
   Consequently, in all cases (including overlapping scalar and ordinary supports),
   $$
   P_N M_i^4 \mid M \Delta, \qquad (\Delta = 0 \implies M_i^2 \mid M I) \qquad \text{for every list } i, \tag{3}
   $$
   where the second implication uses that when $\Delta = 0$, the Pell descent below gives $n \equiv 1 \equiv \gamma \pmod M$, so $p \mid I$ at every $p \mid \gcd(M, M_i)$.

4. **General 20-variable conclusion.** By [`one_conic.md`](../merged_native_20261206/one_conic.md) (Conditional height transfer), the rational-trace height bound $B^2 \ll 1 + h(A)$, $2 h(A) \le h(t_0) + h(t_1) + 2 h(F) + O(1)$, $h(F) + h(\gamma) \ll M(1 + \log M)$, and $h(t_i) \ll M_i^{7/3}$ combine with (2)–(3) to exclude $\Delta \ne 0$ and then $I \ne 0$ for every sufficiently large fixed even $N$. Thus $\gamma(X) = n \in \mathbb Z$, and Lemma 1.1(2) forces $X \in \mathbb Z$.

5. **Specified 21-variable certified endpoint at $N = 38$.** Fix $N = 38$, so $P_{38} = 193^{41} > 2^{311}$.
   - *Scalar height bounds:* Let $S_{\mathrm{sc}} = \{2, 3, 5, 7, 11, 13, 17, 37, 41, 2399\}$ and $B_{S_{\mathrm{sc}}} = \prod_{p \in S_{\mathrm{sc}}} p = 1{,}857{,}890{,}364{,}330 > 2^{40}$. Putting $x_{\mathrm{sc}} = (1 + X^2)/7 \in \mathbb Q_{>0}$, [`split_contact_specialization_20261206`](../../contact_heights/split_contact_specialization_20261206/README.md) gives $h(Y) < 2^{237} M_{S_{\mathrm{sc}}}(Y)\bigl(1 + \log M_{S_{\mathrm{sc}}}(Y) / \log B_{S_{\mathrm{sc}}}\bigr)$. By Lemma 1.1(3), $193 \nmid M_{S_{\mathrm{sc}}}(Y)$, so $M_{S_{\mathrm{sc}}}(Y) \le (19 \cdot 23 \cdot 173) M = 75{,}601 M < B_{S_{\mathrm{sc}}} M$, whence $\log M_{S_{\mathrm{sc}}}(Y) / \log B_{S_{\mathrm{sc}}} < 1 + \log M$ and
     $$
     h(Y) < 2^{237} \cdot 75{,}601 M (2 + \log M) < 2^{255} M (1 + \log M),
     $$
     $$
     h(F) \le 3 h(Y) + 23 < 2^{257} M (1 + \log M), \qquad h(\gamma) \le 4 h(Y) + 60 < 2^{258} M (1 + \log M). \tag{4}
     $$
   - *Full-field aggregate height bound:* From $S_0^2 = t_1 - t_0 - 32 - D$ and $h(D) \le 2 h(F) + \log 2$, we have $h(S_0) = \tfrac12 h(S_0^2) \le \tfrac12 h(t_0) + \tfrac12 h(t_1) + h(F) + 4 \log 2$. From $S_0 - S_1 = 2 t_2 - 2 t_1 - 64$, we have $h(S_0 - S_1) \le h(t_1) + h(t_2) + 10$. Writing $Z_{\mathrm{agg}} = 1 + 3 d_E + W_K = (10 - 3\sqrt2) + (1 + \sqrt2) S_0 - \sqrt2 (S_0 - S_1)$ gives $h(Z_{\mathrm{agg}}) \le h(S_0) + h(S_0 - S_1) + \log 20 < \tfrac12 h(t_0) + \tfrac32 h(t_1) + h(t_2) + h(F) + 16$. By [`effective_torsion_sums_20261117_v62.tex`](../../effective_sums/effective_torsion_sums_20261117_v62.tex) Theorem 1.1 ($r = 3$, $A_3 = 8$, $B_3 = \log 12$, $h(d_E) = \tfrac12 \log 7$, $R_K = 0$; finite index-zero points allowed) and $h(x(Q_i)) \ge M'^2/4 - 6$ for $M' > 1$, we obtain $M'^2 < 8 h(Z_{\mathrm{agg}}) + 168$ and $B^2 \le 4 M'^2$, hence
     $$
     B^2 < 48\bigl(h(t_0) + h(t_1) + h(t_2)\bigr) + 32 h(F) + 1200. \tag{5}
     $$
     Since $1 + \log M \le 2 M$ for $M \ge 1$ and $B \ge P_{38} M^3$ with $P_{38}^2 > 2^{622} > 2^{265}$, we have $32 h(F) + 1200 < 2^{264} M^2 < \tfrac12 P_{38}^2 M^6 \le \tfrac12 B^2$, so
     $$
     \tfrac12 B^2 < 48 \bigl(h(t_0) + h(t_1) + h(t_2)\bigr) \le 144 \max_{0 \le i \le 2} h(t_i). \tag{6}
     $$
   - *Ordinary contact bound:* Let $L = \prod_{p \in \Gamma_{\mathrm{ord}}} p = 27{,}108{,}465{,}300{,}706{,}479{,}690$; since $(2718/1000)^{45} > L$, $\log L < 45 < 48$. Every prime dividing $M_i$ satisfies $p \ge 29$; since $30^{96} < 29^{97}$, $1 + 1/p < p^{1/96}$ and $E(M_i) := \prod_{p \mid M_i}(1 + 1/p) \le M_i^{1/96}$ (crediting the Euler-product sharpening of `three_label_specified140_20261207`). With $48 + x \le 48 e^{x/48}$ ($x = \log M_i \ge 0$) and $\tfrac{1}{96} + \tfrac{1}{48} = \tfrac{1}{32}$, the single-copy five-contact bound ([`quartic229_compact_20261117_v68.tex`](../../quartic/quartic229_compact_20261117_v68.tex)) gives, on both noncontact and exact-contact branches,
     $$
     h(t_i) < A_{\mathrm{ord}} M_i^{65/32}, \qquad A_{\mathrm{ord}} := 8 + 48 \cdot \frac{74{,}712{,}001}{10^6} 2^{68} 3^{16} 5^{16} 7^4 L^2 \prod_{p \in \Gamma_{\mathrm{ord}}}\Bigl(1 + \frac1p\Bigr) < 2^{285}. \tag{7}
     $$
   - *Exclusion of $\Delta \ne 0$:* Notice $M_0 = M_1 = M_2 = 1$ is impossible by $\tfrac12 P_{38}^2 > 2^{621} > 144 A_{\mathrm{ord}}$. If $\Delta \ne 0$, then $|\Delta| \le 10 B^3$ (as $B \ge P_{38}$) and (3) give $M_i^4 \le 10 B^3 M / P_{38}$. By (6) and (7), $\tfrac12 B^2 < 144 A_{\mathrm{ord}} (10 B^3 M / P_{38})^{65/128}$. Multiplying by $2$, raising to the $128$-th power, and applying $B \ge P_{38} M^3 \implies B^{61} P_{38}^{65} \ge P_{38}^{126} M^{183} \ge P_{38}^{126} M^{65}$ yields $P_{38}^{126} < (288 A_{\mathrm{ord}})^{128} 10^{65}$, whose strict reverse inequality is certified over $\mathbb Q$ in [`check.py`](check.py). Hence $\Delta = 0$.
   - *Exclusion of $I \ne 0$:* Put $y = t + 1 - n z$, so $y^2 - (n^2 - 1) z^2 = 1$. Since $n \in 2\mathbb Z$ and $|z| \ge P_{38} > 1$, $a := |n| \ge 2$. For every $p \mid 193 M$, $p \mid z$ and $t/z \equiv 1 \pmod p$ imply $y \equiv 1 \pmod p$ and $1 - n \equiv (y - 1)/z = (n^2 - 1) z / (y + 1) \equiv 0 \pmod p$, so $n \equiv 1 \pmod{193 M}$ (whence $a \ge M - 1$ and $p \mid I$ for $p \mid M$). Writing $|z| = U_j(a)$ ($j \ge 1$), the binomial valuation identity $v_p(U_j(a)) = v_p(j)$ for odd $p \ge 5$ dividing $a^2 - 1$ gives $P_{38} M^3 \mid j$. Since $U_j(a) \ge (a + \sqrt{a^2 - 1})^{j - 1}$, checking $M = 1$ ($a \ge 2$, $2 + \sqrt3 > e$) and $M \ge 29$ ($a \ge M - 1 \ge 28 \implies a + \sqrt{a^2 - 1} > M$) gives uniformly
     $$
     \log B \ge \log |z| \ge \frac{P_{38}}{4} \, M(1 + \log M). \tag{8}
     $$
     If $I \ne 0$, (3) gives $M_i^2 \le M I \le 2 B M e^{h(\gamma)}$, so (6) and (7) yield $B^{63/64} < 288 A_{\mathrm{ord}} (2 M e^{h(\gamma)})^{65/64}$. Since $288 A_{\mathrm{ord}} < 2^{293} < e^{204}$, taking logarithms and using (4) gives
     $$
     \log B < \frac{64}{63} \cdot 204 + \frac{65}{63}\bigl(1 + \log M + h(\gamma)\bigr) < 208 + \frac{65}{63}(1 + 2^{258}) M(1 + \log M) < 2^{260} M(1 + \log M),
     $$
     contradicting (8) since $P_{38} = 193^{41} > 2^{311} > 4 \cdot 2^{260}$. Thus $I = 0$, $\gamma(X) = n \in \mathbb Z$, and Lemma 1.1(2) forces $X \in \mathbb Z$. $\blacksquare$

---

## 4. Ordered integer-witness completeness

Let $X \in \mathbb Z$. By Lemma 1.1, $n := \gamma(X) \in 4\mathbb Z_{>0}$, $F = F(X) \in \mathbb Z_{>0}$ has $v_{193}(F) = 1$, $v_7(F) = 2$, and $F$ is a square in $\mathbb Q_2^\times, \mathbb Q_3^\times, \mathbb Q_5^\times, \mathbb Q_7^\times$.

1. **Preliminary reference and Pell points.** Fix a preliminary reference $H_0 = [h_0] P_{\mathrm{gen}}$ ($|h_0| \ge 2$) deep in both slots at $2, 3, 5, 7$ and at every prime in $\operatorname{supp}(F)$. Set $Q_n = [n/4] P_{\mathrm{gen}} \in \mathbb Z P_{\mathrm{gen}} \setminus \{\mathcal O\}$. Choose an even Pell exponent $2 \mid j$ in $(n + \sqrt{n^2 - 1})^j = y + z \sqrt{n^2 - 1}$ ($y \equiv 1 \pmod 4$, $2 \mid z > 0$, $t = y - 1 + n z \in 2\mathbb Z_{>0}$, $m = t - z \in 2\mathbb Z_{>0}$) sufficiently divisible so that $Q_m = [m/2] P_{\mathrm{gen}}$ and $Q_z = [z/2] P_{\mathrm{gen}}$ lie deep in the formal group at all primes of $\operatorname{supp}(F) \cup \{2, 3, 5, 7\}$, with $m/z \to n - 1$ there. Since $7 \mid Y \mid r$ on $X \in \mathbb Z$, $7 \mid n - 1$, so $Q_m$ strictly dominates $Q_z$ and $Q_n$ at both $7$-adic slots with square leading units. For the general route $v_7(A) \to -\infty$ and $t_1 - t_0 > 16$. For the specified route $v_7(S_0) = -2 k_7 \to -\infty$ and $v_7(S_0 - S_1) = -2 k_7 \to -\infty$ (since $-1$ is nonsquare mod $7$), whence $v_7(t_1 - t_0) = -4 k_7 < -2 k_7 = v_7(t_2 - t_1)$ and $v_7(t_2 - t_0) = -4 k_7 < 0$ (no tie between the two shifts is possible!), while over $\mathbb R$, $t_1 - t_0 > 32$ and $t_2 - t_1 = 32 + (S_0 - S_1)/2 > 18$.

2. **Slope selection and final reference CRT.** Enlarge the finite preparation base of the norm-seven Gaussian prime supplier to contain $\Gamma_{\mathrm{ord}} \cup \operatorname{supp}(F)$ and all prime divisors of the numerators and denominators of $x(Q_n), x(Q_m), x(Q_z)$. Using the large-slope local boxes at $\Gamma_{\mathrm{ord}} \cup \operatorname{supp}(F)$ and $\mathbb R$ makes each $G(t_i)$ positive and locally square at $\Gamma_{\mathrm{ord}} \cup \operatorname{supp}(F)$ (noting $(32 t_i)^6 = ((32 t_i)^3)^2$ is a sixth power as $t_0 \to \infty$ locally!). Because $v_7(F) = 2$ is even and the selected primes $p \in P_i$ satisfy $p \equiv 1 \pmod 8$ and $1$ modulo the odd base primes other than $7$, quadratic reciprocity gives $(F \mid p) = +1$ and $(-1 \mid p) = +1$ at every selected prime, while the six cross-differences have constant $7$-adic valuation and thus even product valuation at $7$, making opposite list products local squares. Now execute the final CRT for $H = [h] P_{\mathrm{gen}}$ ($|h| \ge 2$) as in [`three_label_abscissa_20261206`](../../../computation/three_label_abscissa_20261206/README.md) with synchronized formal depth $d \ge 2$ at the designated slot of each selected prime $p \in \bigcup_i P_i$, preserving the preliminary disks at $\Gamma_{\mathrm{ord}} \cup \operatorname{supp}(F) \cup \{\infty\}$, and set $U_n = [(n/4) h] P_{\mathrm{gen}}$, $V_n = [(n/4)(h - 1)] P_{\mathrm{gen}}$, $U_m = [(m/2) h] P_{\mathrm{gen}}$, $V_m = [(m/2)(h - 1)] P_{\mathrm{gen}}$, $U_z = [(z/2) h] P_{\mathrm{gen}}$, $V_z = [(z/2)(h - 1)] P_{\mathrm{gen}}$. Every point and difference is a nonzero multiple of $P_{\mathrm{gen}}$ (note $2 h \ne 1$ for $h \in \mathbb Z$, so $x(U_i) \ne x(V_i)$ and $x(H) \ne x(P_{\mathrm{gen}})$), satisfying all elliptic nonvanishing guards.

3. **Conic (general) and two-stage Châtelet tower (specified) weak approximation.**
   For the general 20-variable conic $(w - j) d_j^2 = F G(t_j)$, Hasse–Minkowski and weak approximation hold directly by [`one_conic.md`](../merged_native_20261206/one_conic.md) (notice that with $L_s = (F - u_{\mathrm{mask}}^2)/(F + u_{\mathrm{mask}}^2)$, $v_p(L_s) = 0$ holds automatically whenever $v_p(F)$ is odd without needing opposite conic roots at scalar places).

   For the specified 21-variable tower with $R_i = F G(t_i)$ ($i = 0, 1, 2$), $(R_0, -R_1)_v = +1$ holds at all places $v$ of $\mathbb Q$, and $[R_0], [R_1]$ are independent modulo $\mathbb Q^{\times 2}$ by the nonempty disjoint prime sets $P_0, P_1$ outside $\operatorname{supp}(F)$. Hence the fiber $z_{\mathrm{cov}} = 25/16$ of the inner conic is irreducible of degree $4$, and the Châtelet surface $Y^2 + R_2 X^2 = P(T, 1)$ satisfies the Hasse principle and weak approximation (Colliot-Thélène–Sansuc–Swinnerton-Dyer 1987; [`joint_contact_pole_20261206/three_lists.md`](../../../computation/joint_contact_pole_20261206/three_lists.md)). Impose the following open local neighborhoods in Stage 1 ($z_{\mathrm{cov}}$) and Stage 2 ($Z_{\mathrm{cov}}$, after global $z_{\mathrm{cov}}$ and $q = d(z_{\mathrm{cov}})$ are fixed; all lifts verified to $50$ $p$-adic digits in [`check.py`](check.py)):
   - *At $p \in P_0 \cup P_1$ ($j \in \{0, 1\}$, $k = 1 - j$):* $v_p(R_j) = 1$ while $F, R_k, -R_2 \in \mathbb Z_p^{\times 2}$. Along the analytic curve $z(s) = j + R_j / s^2$, $Z(s) = 1 / q(z(s))$ ($v_p(Z(s)) = 1$, $q(z(s)) Z(s) = 1^2$), both $z(s) \equiv j$ and $Z(s) \equiv 0 \pmod p$ are constant modulo $p$, so $s \mapsto \sqrt{F} - d_k(z(s)) - d_2(Z(s))$ contracts by a factor of $p$ on $\mathbb Z_p$ and has a unique fixed point $s_* \in \mathbb Z_p^\times$ (choosing the sign of $d_k \not\equiv 0 \pmod p$ so $s_* \not\equiv 0 \pmod p$). Choosing rational $z_{\mathrm{cov}}$ in a small disk around $z(s_*)$ in Stage 1 and rational $Z_{\mathrm{cov}}$ on the outer conic in a small disk around $1/q$ in Stage 2 gives $v_p(c_{\mathrm{raw}}) = -1$, $v_p(L_o) = 0$, and $v_p(c_s) > 4 d$ (damping $c_s V^2$ where $v_{\mathfrak p}(Z_r) = -2 d$), so $\Psi \equiv 1 \pmod p$ in the designated slot and $\operatorname{Tr}(1/\Psi) \in \mathbb Z_p^\times$, yielding $v_p(b) = 1$.
   - *At $p \in P_2$:* $v_p(R_2) = 1$ and $F, R_0, R_1 \in \mathbb Z_p^{\times 2}$. Take $z_{\mathrm{cov}}$ near $25/16$ with $z_{\mathrm{cov}} - 25/16$ a small nonzero square (choosing signs so $d_0 + d_1 \not\equiv \sqrt{F} \pmod p$), and in Stage 2 set $d_2$ close to $\sqrt{F} - (d_0 + d_1) \in \mathbb Z_p^\times$ with $Z_{\mathrm{cov}} = 1 + R_2 / d_2^2$. Again $v_p(c_{\mathrm{raw}}) = -1$, $v_p(L_o) = 0$, $v_p(c_s) > 4 d$, and $v_p(b) = 1$.
   - *At odd-valuation primes $p$ of $F$ ($v_p(F) = \mu > 0$ odd, including $193$ where $\mu = 1$):* Here $G(t_i) \in \mathbb Q_p^{\times 2}$, so $[R_i] = [F]$. In Stage 1 take $z_{\mathrm{cov}}$ near $1/F$ ($v_p(z_{\mathrm{cov}}) = -\mu$, $[z_{\mathrm{cov}}] = [q] = [F]$, satisfying $(q, -R_2)_p = (F, -F)_p = +1$ for both $p \equiv 1$ and $3 \pmod 4$). In Stage 2, writing $Z_{\mathrm{cov}} = s_Z / F$ and $e_q = 1 / ((1 + q)^2 F) \in p^\mu \mathbb Z_p$, the equation $F c_{\mathrm{raw}}(s_Z / F) = 1$ becomes $(s_Z - 25 F/16)^3 (1 + e_q(s_Z - F))^2 - s_Z(s_Z - F) = 0$, whose reduction modulo $p$ is $s_Z^2(s_Z - 1)$ with simple root $s_Z \equiv 1 \pmod p$. Hensel lifting to $s_* \equiv 1 \pmod p$ ($s_* \in \mathbb Z_p^{\times 2}$, so $[Z_{\mathrm{cov}}] = [F]$ and both outer radicands $q Z_{\mathrm{cov}}$ and $R_2 / (Z_{\mathrm{cov}} - 1)$ are squares) gives $v_p(c_{\mathrm{raw}}) = -\mu$, $v_p(L_s) = 0$, and arbitrarily large $v_p(c_o)$, so $O(c_o) \to 1$, $S(c_s) \equiv 1 \pmod p$ in both slots (using $m/z \to n - 1$ and $173^2$ in $T$), and $v_p(b) = \mu > 0$.
   - *At $2, 3, 5, 7$ and $\mathbb R$:* Since $F$ and $G(t_i)$ are local squares and positive over $\mathbb R$, take $z_{\mathrm{cov}} > 25/16$ and $Z_{\mathrm{cov}} > 25/16$ sufficiently close to $25/16$ with $z_{\mathrm{cov}} - 25/16$ and $Z_{\mathrm{cov}} - 25/16$ nonzero local squares (flipping the sign of $d_2 \ne 0$ at $p = 5$ if needed so $F + u_{\mathrm{mask}}^2$ is a fixed bounded $5$-adic power before shrinking $Z_{\mathrm{cov}} - 25/16$; at $p \in \{2, 3, 7, \infty\}$, $-F$ is never a square). Then $c_{\mathrm{raw}} \to 0^+$ is a small square, $\Psi \to 1$, $s \to 1$, all strict real positivity guards hold (securing global nonvanishing of $g$), $0 < b < 1$, $b \in 7\mathbb Q_2^{\times 2}$ with $v_2(b) \ge 4$, and $v_3(b), v_7(b) > 0$ are even.
   - *At fixed odd primes $p \ge 11$ in $\Gamma_{\mathrm{ord}} \cup \operatorname{supp}(F)$ with even $v_p(F) = 2 m$:* Taking $z_{\mathrm{cov}}$ near $F p^{-2(m + 2)}$ in Stage 1 and $Z_{\mathrm{cov}}$ near $F p^{-2(m + 1)}$ in Stage 2 makes all four conic radicands local squares (even when the unit part of $F$ is nonsquare modulo $p$) and gives $v_p(c_{\mathrm{raw}}) = -2$ even (with $v_p(1 + q) = -4 < 0$), hence $v_p(b) = v_p(c_{\mathrm{raw}}) - 2 v_p(s)$ even.
   - *At all remaining exterior primes:* Every such prime satisfies $p \ge 29 > 19$ and $v_p(F) = 0$; the Stage-1 smooth-conic point avoidance ($p + 1 > 16$) and Stage-2 exterior boxes of [`joint_contact_pole_20261206/three_lists.md`](../../../computation/joint_contact_pole_20261206/three_lists.md) ensure $b$ has no negative odd valuation there.

4. **Native pole and finite-algebra character.** Thus $b \in \mathbb Q^\times$ satisfies $0 < b < 1$, $b \in 7\mathbb Q_2^{\times 2}$ with $v_2(b) \ge 4$, and square reduced denominator. By Lemma 2.1(2), the single Bhargava–Burungale native pole supplies $(e_{\mathrm{pole}}, u_{\mathrm{pole}}, p', q') \in \mathbb Q^4$. All $18$ (resp. $20$) cleared generators of $\mathcal A_t$ are rational and $\phi(g) \ne 0$, so [`paired_spectral_encoder.tex`](../../../undecidability/papers/paired_spectral_encoder.tex) Theorem 1 supplies $U_{\mathrm{enc}} \in \mathbb Q$ with $F_{20, N} = 0$ (resp. $F_{21} = 0$). $\blacksquare$

---

## 5. Retained arithmetic inputs

Both theorems use **no** `abc`, `OM`, or `WM` conjecture, **no** mixed-class simultaneous analytic-rank criterion, and **no** all-sign prime-pattern coprimality hypothesis. They retain exactly the arithmetic inputs of the single-pole three-label quartic lineage ([`one_conic_quartic129_20261206`](../../../computation/one_conic_quartic129_20261206/README.md) and [`three_label_specified_20261206`](../../../computation/three_label_specified_20261206/README.md)):

1. Mordell–Weil structure $E(K) = \mathbb Z R_0 \oplus E[2]$ of $E : y^2 = x^3 - (3 - \sqrt2)^2 x$ over $K = \mathbb Q(\sqrt2)$, formal-group logarithm comparisons, and:
   - for $F_{20, N}$ (ineffective): the positive-weight rational-trace height lower bound $B^2 \ll 1 + h(\operatorname{Tr} W_K)$;
   - for $F_{21}$ (effective, $N = 38$): the effective full-field abscissa-sum lower bound ([`effective_torsion_sums_20261117_v62.tex`](../../effective_sums/effective_torsion_sums_20261117_v62.tex) Theorem 1.1).
2. Faltings–Shimura five-contact modular height bounds on the discriminant-$210$ Atkin–Lehner curve: the linear-conductor quadratic specialization bound ([`split_contact_specialization_20261206`](../../contact_heights/split_contact_specialization_20261206/README.md)) and the single-copy six-position projective slope bound ([`quartic229_compact_20261117_v68.tex`](../../quartic/quartic229_compact_20261117_v68.tex), [`projective_contacts_20261126`](../../../computation/projective_contacts_20261126/README.md)).
3. The fixed-field norm-seven Gaussian prime-pattern supplier across two (general) or three (specified) six-position shifted lists with finite base-modulus enlargement ([`quartic_v22.tex`](https://github.com/elliotglazer/diophantine-z-q/blob/ebc772961adcfd9f0df0dbc5af719f7d3fa4860a/manuscripts/quartic_v22.tex#L42783), [`one_conic_quartic129_20261206`](../../../computation/one_conic_quartic129_20261206/README.md)).
4. For $F_{21}$: the Hasse principle and weak approximation for Châtelet surfaces $Y^2 + R_2 X^2 = P(T, 1)$ over $\mathbb Q$ with separable irreducible quartic $P(T, 1)$ (Colliot-Thélène, Sansuc, and Swinnerton-Dyer, *J. Reine Angew. Math.* 373–374, 1987).
5. Single-parameter prepared native-pole realization via Bhargava–Burungale Theorem 2.3 ([`projective_native_20261206`](../projective_native_20261206/README.md)).

---

## 6. Verification

Run from the repository root (pure Python 3.12 standard library, `< 10` seconds):

```sh
python3 -B papers/pole_parameters/three_label_unrestricted20_21_20261207/check.py
```

[`check.py`](check.py) verifies symbolic associativity and character recovery of $\mathcal B(A, B)$ over $\mathbb Z[A, B]$, exact residue tables and integrality reflection for $F(X)$ and $\gamma(X)$, the two-coordinate native-pole obstruction and lift, elliptic chord recovery on $E(K)$, $50$-digit $p$-adic Hensel and contraction lifts across all three Châtelet tower families, exact rational inequalities for the $N = 38$ effective endpoint, strict cleared-DAG degree ceilings ($< 2^{124}$ and $< 2^{135}$), and literal execution of the Faddeev–LeVerrier paired-spectral determinant encoder on nilpotent, guarded, and nonsquare fibers.
