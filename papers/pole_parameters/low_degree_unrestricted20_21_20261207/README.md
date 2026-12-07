# Low-degree 20-variable general and 21-variable specified ($N = 20$) defining polynomials for $\mathbb Z$ in $\mathbb Q$

**Date:** 2026-12-07

## Theorem and summary

Under exactly the retained arithmetic inputs of [`three_label_unrestricted20_21_20261207`](../three_label_unrestricted20_21_20261207/README.md) §5 (with **no** `abc`, **no** bounded odd-mass `OM`, **no** weighted odd-mass `WM`, **no** mixed-class simultaneous analytic-rank criterion, and **no** all-sign cross-order prime-pattern coprimality premise), replacing the abscissa point algebras, two-root native pole, and paired-spectral determinant of [`three_label_unrestricted20_21_20261207`](../three_label_unrestricted20_21_20261207/README.md) by:

1. seven free rank-4 **reciprocal-slope point algebras** over $K = \mathbb Q(\sqrt2)$ ([`slope_field_denominators.md`](../../conditional_few_variables/six_test_sum_20261125/slope_field_denominators.md) §§1, 4) with a degree-4 rationalized chord-difference denominator,
2. a **reciprocal gate outside the norm** $t_{\mathrm{gate}} = 1 + c_{\mathrm{raw}} \operatorname{Tr}(\Psi)/(\operatorname{Nm}(\Psi) + 1)$ ([`paired_slope_reciprocal_degree.md`](../../conditional_few_variables/six_test_sum_20261125/paired_slope_reciprocal_degree.md) §1) coupled to a **single-terminal-root normalized Bhargava–Burungale product pole** ([`bb_product_degree_transfer_20261123_v88.tex`](../../few_variables25/bb_product_degree_transfer_20261123_v88.tex) Lemma 1),
3. the **bounded-prefix terminal-root norm encoder** $\det(I - U_{\mathrm{enc}} g M_\Omega)$ ([`terminal_quadratic_root_20261115_v40.tex`](../../finite_algebra/terminal_quadratic_root_20261115_v40.tex) Proposition 3; [`six_test_sum_20261125/README.md`](../../conditional_few_variables/six_test_sum_20261125/README.md) §6), and
4. for the specified 21-variable polynomial, the linear-inner-denominator two-stage Châtelet cover $q(z_{\mathrm{cov}}) = z_{\mathrm{cov}}(z_{\mathrm{cov}} - 1)/(z_{\mathrm{cov}} - 25/16)$ with $S_{\mathrm{corr}} = 1 + (Z_{\mathrm{cov}} - 1)/(16 z_{\mathrm{cov}} - 24)^2$, the $S_1^2$ third-scale shift, the exact 193-adic formal entry depth $1$ of $[26] P_{\mathrm{gen}}$ at both primes above $193$, the redistributed input label $\gamma_*$, and $193^{-N} f(H)$ reference scaling,

yields literal primitive integer defining polynomials $F_{20, N} \in \mathbb Z[X, y_1, \dots, y_{19}]$ and $F_{21} \in \mathbb Z[X, y_1, \dots, y_{20}]$ with the following exact counts and degree bounds:

| Family | Total variables (incl. $X$) | Algebra rank | Certified parameter | Exact degree bound | Strict power-of-two ceiling | Previous degree ceiling ([`three_label_unrestricted20_21_20261207`](../three_label_unrestricted20_21_20261207/README.md)) |
|---|---:|---:|---|---:|---:|---:|
| **General** ($F_{20, N}$) | **20** | $2^{17} = 131{,}072$ | Sufficiently large fixed even $N$ (ineffective) | $155{,}431{,}731{,}200$ | $< 2^{38}$ | $< 2^{124}$ (rank $2^{18}$) |
| **Fully specified** ($F_{21}$) | **21** | $2^{19} = 524{,}288$ | **$N = 20$** ($P = 193^{33}$) | $1{,}240{,}583{,}372{,}800$ | $< 2^{41}$ | $< 2^{135}$ ($N = 38 / 30$, rank $2^{20}$) |

**Attribution.** The three-label Pell/abscissa architecture and single-pole conic / two-stage Châtelet reductions build on [`three_label_abscissa_20261206`](../../../computation/three_label_abscissa_20261206/README.md), [`one_conic.md`](../merged_native_20261206/one_conic.md), [`joint_contact_pole_20261206/three_lists.md`](../../../computation/joint_contact_pole_20261206/three_lists.md), and [`three_label_unrestricted20_21_20261207`](../three_label_unrestricted20_21_20261207/README.md). The reciprocal-slope rank-4 point algebra, reciprocal gate, normalized BB product pole, and bounded-prefix terminal-root determinant come from [`slope_field_denominators.md`](../../conditional_few_variables/six_test_sum_20261125/slope_field_denominators.md), [`paired_slope_reciprocal_degree.md`](../../conditional_few_variables/six_test_sum_20261125/paired_slope_reciprocal_degree.md), [`bb_product_degree_transfer_20261123_v88.tex`](../../few_variables25/bb_product_degree_transfer_20261123_v88.tex), and [`terminal_quadratic_root_20261115_v40.tex`](../../finite_algebra/terminal_quadratic_root_20261115_v40.tex). We explicitly credit Astra's lead-review checkpoints on Draft PR #3 for: (i) the linear-inner-denominator Châtelet cover $q(z) = z(z - 1)/(z - 25/16)$ with $S_{\mathrm{corr}} = 1 + (Z - 1)/(16 z - 24)^2$ (PR #3 comment `7483150925`), (ii) the exact 193-adic reduction order $26$ and formal entry depth $1$ of $[26] P_{\mathrm{gen}}$ at both primes above $193$ together with the $\gamma_* / T_*$ 193-adic anchor redistribution lowering $N = 38 \to 30$ (PR #3 comments `7479855672` and `7488132162`), and (iii) the Euler-product majorant $E(M_i) \le M_i^{1/96}$ ([`three_label_specified140_20261207`](../../../computation/three_label_specified141_20261207/README.md)). Also note that in [`three_label_unrestricted20_21_20261207/README.md`](../three_label_unrestricted20_21_20261207/README.md) §2.4, the exact formula $J = \ell n(n + 1)/2$ evaluates to $652{,}837{,}519{,}360$ ($20$-var) and $11{,}544{,}883{,}101{,}696$ ($21$-var), leaving its $2^{124}$ and $2^{135}$ ceilings unchanged as noted in PR #3 comment `7488132162`; the bounded-prefix specification here supersedes those ceilings by $86$ and $94$ binary orders of magnitude and lowers the certified specified parameter further from $N = 30$ to **$N = 20$**.

---

## 1. Coordinates, carrier, and input polynomials

### 1.1 Carrier and rational coordinate ledger

Fix $K = \mathbb Q(\sqrt2)$, $d_E = 3 - \sqrt2$ ($\operatorname{Nm}_{K/\mathbb Q}(d_E) = 7$), $D_E = d_E^2 = 11 - 6\sqrt2$ ($\operatorname{Nm}_{K/\mathbb Q}(D_E) = 49$), and
$$
E : y^2 = x^3 - D_E x, \qquad R_0 = (1 + \sqrt2,\, 2\sqrt2), \qquad P_{\mathrm{gen}} = 2 R_0 = \left(\frac{57}{8} - \frac72\sqrt2,\, -\frac{165}{8} + \frac{417}{32}\sqrt2\right),
$$
with $E(K) = \mathbb Z R_0 \oplus E[2](K)$ and $2 E(K) = \mathbb Z P_{\mathrm{gen}}$.

| Block | General (`20`) | Specified (`21`) | Role |
|---|---:|---:|---|
| $X$ | 1 | 1 | Distinguished rational input |
| $s_H = s_{H,0} + s_{H,1}\sqrt2$ | 2 | 2 | Normalized slope $y(H)/x(H) \in K$ of reference point $H \in E(K)$ |
| $(s_{U_n}, s_{V_n}, s_{U_m}, s_{V_m}, s_{U_z}, s_{V_z})$ | 12 | 12 | Normalized slopes in $K^6$ of three auxiliary pairs $(U_i, V_i)$ ($Q_i = U_i - V_i$) |
| $t_0$ | 1 | 1 | Initial ordinary contact slope |
| $w$ or $(z_{\mathrm{cov}}, Z_{\mathrm{cov}})$ | 1 | 2 | One-conic coordinate (general) or two-stage Châtelet cover (specified) |
| $(v_{\mathrm{pole}}, s_{\mathrm{pole}})$ | 2 | 2 | Single normalized Bhargava–Burungale product-pole parameter pair |
| $U_{\mathrm{enc}}$ | 1 | 1 | Bounded-prefix finite-algebra rational-character selector |
| **Total rational variables** | **20** | **21** | Every free and quantified rational variable included |

Write $R_{20} = \mathbb Z[X, \xi_2, \dots, \xi_{19}]$ and $R_{21} = \mathbb Z[X, \xi_2, \dots, \xi_{20}]$ for the polynomial rings in the base coordinates (all variables except $U_{\mathrm{enc}}$), assigning degree weight $1$ to each base coordinate.

### 1.2 Input polynomials $F(X)$, $D(X)$, and $\gamma_*(X)$

Write $p_0 = 193$. For rational $X$, define
$$
B_X = 1 + X^2, \qquad Y = 2401 + 105 \cdot 2^{20} B_X^2, \qquad r = Y(Y - 1)(32 Y + 343),
$$
$$
F = 346 p_0 r = 66{,}778 \, r \in \mathbb Z[X], \qquad D = F + \frac{1}{F}, \qquad \gamma_* = 1 + \frac{3 p_0^{15}}{32} \, r \bigl(1 + 2 B_X(B_X - 1)\bigr).
$$
Notice $F \in \mathbb Z[X]$ has degree $12$, $32 \gamma_* \in \mathbb Z[X]$ has degree $16$, and for every $X \in \mathbb Q$ we have $B_X \ge 1$, $Y > 2401$, $r > 0$, $F > 0$, and $D > 2$.

**Lemma 1.1 (Integrality reflection and local properties of $F$ and $\gamma_*$).**
1. *For every $X \in \mathbb Z$, $\gamma_*(X) \in 4\mathbb Z_{>0}$ satisfies $v_{193}(\gamma_*(X) - 1) \ge 15$, and $F(X)$ is a local square in $\mathbb Q_2^\times, \mathbb Q_3^\times, \mathbb Q_5^\times, \mathbb Q_7^\times$ (with $v_2(F) = 6$, $F / 2^6 \equiv 1 \pmod 8$, and $v_7(F) = 2$).*
2. *For every $X \in \mathbb Q \setminus \mathbb Z$, $\gamma_*(X) \notin \mathbb Z$.*
3. *For every $X \in \mathbb Q$, $v_{193}(F(X))$ is odd: $v_{193}(F(X)) = 1$ if $v_{193}(X) \ge 0$, and $v_{193}(F(X)) = 1 + 12 v_{193}(X) \le -11$ if $v_{193}(X) < 0$.*

*Proof.* Put $\gamma(X) = 1 + \frac{579}{32} r(1 + 2 B_X(B_X - 1))$; then $\gamma_*(X) - 1 = 193^{14}(\gamma(X) - 1)$. Since $193^{14} \equiv 1 \pmod 4$, (1) and integrality reflection outside $p_0 = 193$ follow directly from [`three_label_unrestricted20_21_20261207`](../three_label_unrestricted20_21_20261207/README.md) Lemma 1.1 (verified over full residue tables in [`check.py`](check.py)). At $p_0 = 193$, if $v_{193}(X) = -e \le -1$ ($e \ge 1$), then $v_{193}(Y) = -4e$, $v_{193}(r) = -12e$, $v_{193}(1 + 2 B_X(B_X - 1)) = -4e$, and $v_{193}(\gamma_*) = 15 - 16e \le -1 < 0$. $\blacksquare$

---

## 2. Finite quadratic-tower algebra, rationalized differences, and degree ledgers

### 2.1 Stage A: Seven free rank-4 reciprocal-slope point blocks

Let $\mathcal P := \{H, U_n, V_n, U_m, V_m, U_z, V_z\}$ and $\alpha := 5 + \sqrt2$ ($\operatorname{Nm}_{K/\mathbb Q}(\alpha) = 23$). For each $P \in \mathcal P$ with $s_P = s_{P,0} + s_{P,1}\sqrt2$, expand
$$
A_P + B_{1,P}\sqrt2 := \alpha^2\bigl(s_P^4 + 4 D_E\bigr) \in R[\sqrt2] \qquad (\deg A_P, \deg B_{1,P} \le 4).
$$
Define the free rank-4 $R$-algebra $\mathcal B_P = R \cdot 1 \oplus R \cdot U_{0,P} \oplus R \cdot V_{0,P} \oplus R \cdot W_{0,P}$ with multiplication ([`slope_field_denominators.md`](../../conditional_few_variables/six_test_sum_20261125/slope_field_denominators.md) §4)
$$
W_{0,P}^2 = A_P^2 - 2 B_{1,P}^2, \qquad U_{0,P}^2 = 2 A_P + 2 W_{0,P}, \qquad V_{0,P}^2 = A_P - W_{0,P},
$$
$$
U_{0,P} V_{0,P} = 2 B_{1,P}, \qquad U_{0,P} W_{0,P} = A_P U_{0,P} - 2 B_{1,P} V_{0,P}, \qquad V_{0,P} W_{0,P} = B_{1,P} U_{0,P} - A_P V_{0,P}.
$$

**Lemma 2.1 (Universal étaleness, generator nonvanishing, and polynomial abscissa/reciprocal recovery).**
1. *For every rational specialization $(s_{P,0}, s_{P,1}) \in \mathbb Q^2$, $B_{1,P} \ne 0$, $W_{0,P}^2 > 0$, and at all four geometric characters $\chi : \mathcal B_P \otimes \mathbb Q \to \overline{\mathbb Q}$, $\chi(W_{0,P})$ and $\chi(U_{0,P})$ are real and strictly nonzero, with $V_{0,P} = 2 B_{1,P} / U_{0,P}$ distinguishing all four characters. Thus $\mathcal B_P \otimes \mathbb Q$ is presented by the two-step real nonvanishing quadratic tower $(W_{0,P}, U_{0,P})$.*
2. *With $r_0 := 1 + \sum_{j=1}^k \xi_j^2 \ge 1$ ($\deg r_0 = 2$, summing over all base coordinates), every geometric character satisfies $|\chi(W_{0,P})| < M_{W,P} := 4{,}000 r_0^2$ and $|\chi(U_{0,P})| < M_{U,P} := 200 r_0$.*
3. *Setting $\tilde b_P = (U_{0,P} + \sqrt2 V_{0,P})/2$ and $b_P = \tilde b_P / \alpha = (5 - \sqrt2)\tilde b_P / 23$ gives $b_P^2 = s_P^4 + 4 D_E$. Both the reciprocal abscissa and the abscissa are polynomial elements of weight $2$ in $\mathcal B_P[\sqrt2]$ with constant denominators only and no geometric zeros:*
   $$
   f(P) := \frac{b_P - s_P^2}{2 D_E} = \frac{(11 + 6\sqrt2)(b_P - s_P^2)}{98}, \qquad x(P) := \frac{b_P + s_P^2}{2}, \qquad f(P) x(P) = 1, \qquad Q_P = \bigl(x(P),\, s_P x(P)\bigr) \in E.
   $$
   *Flipping the sign of $b_P$ at an embedding replaces $Q_P$ by $-Q_P + (0, 0)$ without changing its slope $s_P$.*

*Proof.* (1) At the two split primes $\mathfrak p_{23}, \overline{\mathfrak p_{23}}$ of $K$ above $23$, $-1$ is a nonsquare modulo $23$ and $D_E = (3 - \sqrt2)^2$ is a square unit, so $v_{\mathfrak p}(s_P^4 + 4 D_E) = \min(4 v_{\mathfrak p}(s_P), 0) \in 4\mathbb Z_{\le 0}$ at both places. Multiplication by $\alpha^2$ adds $+2$ at $\mathfrak p_{23}$ and $0$ at $\overline{\mathfrak p_{23}}$, so the two slot valuations of $A_P + B_{1,P}\sqrt2$ are incongruent modulo $4$ and cannot be equal; hence $B_{1,P} \ne 0$. Since $D_E > 0$ at both real embeddings of $K$, $A_P \pm \sqrt2 B_{1,P} > 0$, whence $W_{0,P}^2 = A_P^2 - 2 B_{1,P}^2 > 0$, $A_P > |W_{0,P}| > 0$, and $2 A_P \pm 2 |W_{0,P}| > 0$.
(2) At both real embeddings $|s_P| \le (1 + \sqrt2)\sqrt{r_0} < 3\sqrt{r_0}$, $0 < D_E < 20$, and $|\alpha| < 7$, so $|A_P \pm \sqrt2 B_{1,P}| < 49(81 r_0^2 + 80) \le 7{,}889 r_0^2$; thus $W_{0,P}^2 < 529(161 r_0^2)^2 < (4{,}000 r_0^2)^2$ and $U_{0,P}^2 < 4 \cdot 7{,}889 r_0^2 < (200 r_0)^2$.
(3) Direct expansion gives $f(P) x(P) = (b_P^2 - s_P^4)/(4 D_E) = 1$ and $D_E f(P)^2 + s_P^2 f(P) = 1$, equivalent to $(x(P), s_P x(P)) \in E \setminus \{\mathcal O, (0, 0)\}$ (including nonzero two-torsion $( \pm d_E, 0 )$, where $s_P = 0$). $\blacksquare$

Put $\mathcal A_{\mathrm{pairs}} := \bigotimes_{P \in \mathcal P \setminus \{H\}} \mathcal B_P$ (free of rank $4^6 = 4{,}096$) and $\mathcal A_{\mathrm{pts}} := \mathcal B_H \otimes_R \mathcal A_{\mathrm{pairs}}$ (free of rank $4^7 = 16{,}384$), assigning filtration weights $w(U_{0,P}) = w(V_{0,P}) = 2$, $w(W_{0,P}) = 4$.

**Lemma 2.2 (Rationalized chord-difference formulas over base norm denominators).**
*For any two point blocks $Q_1, Q_2$ with slopes $s_1, s_2$, reciprocals $F_1 = f(Q_1), F_2 = f(Q_2)$, abscissas $x_1 = x(Q_1), x_2 = x(Q_2)$, and roots $b_1, b_2$, set $b_* = F_2 - F_1$, $k_* = s_1 + s_2$, and $N_* = 2 + s_1 s_2(F_1 + F_2) - 2 D_E F_1 F_2$. Whenever $\operatorname{Nm}_{K/\mathbb Q}(s_1^2 - s_2^2) \ne 0$, both $b_*$ and $k_*$ are invertible at every geometric character and $V = Q_1 - Q_2 \in E \setminus \{\mathcal O, (0, 0)\}$ satisfies:*
$$
x(Q_1 - Q_2) = \frac{x_1 F_2 \bigl(s_2^2 - s_1^2 + b_1 + b_2\bigr)^2}{4 (s_2 - s_1)^2}, \qquad f(Q_1 - Q_2) = \frac{x_1 x_2 b_*^2}{k_*^2}, \qquad S_{Q_1 - Q_2} = -\frac{N_*}{b_* k_*},
$$
$$
\frac{1}{b_*} = -\frac{x_1 \bigl(s_2^2 - s_1^2 + b_1 + b_2\bigr)}{2 (s_2 - s_1)}.
$$

*Proof.* Since $b_2^2 - b_1^2 = s_2^4 - s_1^4$, expanding $2 D_E b_* \cdot (s_2^2 - s_1^2 + b_1 + b_2) = (b_2 - (s_2^2 - s_1^2 + b_1))(b_2 + (s_2^2 - s_1^2 + b_1)) = 2(s_2^2 - s_1^2)(s_1^2 - b_1)$ and multiplying by $s_1^2 + b_1 = 2 x_1$ (using $s_1^4 - b_1^2 = -4 D_E$) yields $b_* x_1 (s_2^2 - s_1^2 + b_1 + b_2) = -2(s_2^2 - s_1^2)$. Dividing by $b_*$ and substituting into $f(V) = b_*^2 / (F_1 F_2 k_*^2)$ and $S_V = -N_* / (b_* k_*)$ ([`slope_field_denominators.md`](../../conditional_few_variables/six_test_sum_20261125/slope_field_denominators.md) §2; verified across all pairs in [`check.py`](check.py)) cancels $(s_1 + s_2)^2$ in $x(V) = 1/f(V)$. $\blacksquare$

Define the degree-$20$ rational base point guard $G_{\mathrm{pt}} \in R$:
$$
G_{\mathrm{pt}} := \operatorname{Nm}(s_H^2 - s_{P_{\mathrm{gen}}}^2) \operatorname{Nm}(s_{U_n}^2 - s_{V_n}^2) \operatorname{Nm}(s_{U_m}^2 - s_{V_m}^2) \operatorname{Nm}(s_{U_z}^2 - s_{V_z}^2) \operatorname{Nm}(s_{U_n}) \operatorname{Nm}(s_{U_m}).
$$
Applying Lemma 2.2 to $Q_i = U_i - V_i$ ($i \in \{n, m, z\}$) and rationalizing $(s_{V_i} - s_{U_i})^{-2} = (\overline{s_{V_i}} - \overline{s_{U_i}})^2 / \delta_i$ over $\delta_i := \operatorname{Nm}(s_{V_i} - s_{U_i})^2 \in R$ ($\deg \delta_i = 4$) gives, over $\delta_{\mathrm{agg}} := \delta_n \delta_m \delta_z \in R$ ($\deg \delta_{\mathrm{agg}} = 12$),
$$
W_K := x(Q_n) + x(Q_m) + x(Q_z) = S_0 + \sqrt2 S_1 = \frac{N_{S_0} + \sqrt2 N_{S_1}}{4 \delta_{\mathrm{agg}}}, \qquad N_{S_0}, N_{S_1} \in \mathcal A_{\mathrm{pairs}}, \quad w(N_{S_0}), w(N_{S_1}) \le 18.
$$

### 2.2 Stage B: Slope shifts, non-terminal conic / Châtelet roots, and $\mathcal A_{\mathrm{pairs}}$ norm guards

Put $G(t) = \prod_{b \in \{-77, 23, 21, -75, 51, 77\}} (32 t - b)$ ($\deg_t G = 6$).

- **General 20-variable system:**
  Set $A = S_0 / 2 = N_{S_0} / (8 \delta_{\mathrm{agg}})$ and $t_1 = t_0 + 16 + D + A^2 = N_{t_1} / D_{t_1}$ with $D_{t_1} = 64 F \delta_{\mathrm{agg}}^2 \in R_{20}$ ($\deg D_{t_1} = 36$) and $N_{t_1} \in \mathcal A_{\mathrm{pairs}}$ of weight $w(N_{t_1}) \le 48$. Write $G(t_1) = \widetilde G_1 / D_{t_1}^6$ with $\widetilde G_1 \in \mathcal A_{\mathrm{pairs}}$ of weight $w(\widetilde G_1) \le 288$. Adjoin two monic quadratic generators $\xi_0, \xi_1$ over $\mathcal A_{\mathrm{pts}}$:
  $$
  \xi_0^2 = w F G(t_0) \in R_{20} \quad (\text{weight } 19,\; w(\xi_0) = 10), \qquad \xi_1^2 = (w - 1) F \widetilde G_1 \in \mathcal A_{\mathrm{pairs}} \quad (\text{weight } 301,\; w(\xi_1) = 151),
  $$
  recovering $d_0 = \xi_0 / w$, $d_1 = \xi_1 / ((w - 1) D_{t_1}^3)$, $c_{\mathrm{raw}} = (w - 25/16)^2(w - 9/16)/(w(w - 1)) = N_c / D_c$ ($\deg N_c = 3, \deg D_c = 2$), and $u_{\mathrm{mask}} = d_0 + d_1 = N_u / D_u$ ($D_u = w(w - 1) D_{t_1}^3 \in R_{20}$ of degree $110$, $w(N_u) \le 152$). By weighted-basis cancellation across row and column shifts, the multiplication determinant $\det_{\mathcal A_{\mathrm{pairs}}}(\widetilde G_1) \in R_{20}$ has degree at most $4{,}096 \cdot 288 = 1{,}179{,}648$. Define the whole-character scalar guard
  $$
  g_{20} := G_{\mathrm{pt}} \cdot w(w - 1)(16 w - 9)(16 w - 25) \cdot (D_c + N_c F) \cdot G(t_0) \cdot \det_{\mathcal A_{\mathrm{pairs}}}(\widetilde G_1) \in R_{20}, \qquad \deg g_{20} \le 1{,}179{,}693.
  $$

- **Specified 21-variable system at $N = 20$:**
  Set
  $$
  t_1 = t_0 + 32 + D + S_0^2 = \frac{N_{t_1}}{D_{t_1}}, \qquad t_2 = t_1 + 32 + S_1^2 = \frac{N_{t_2}}{D_{t_1}}, \qquad D_{t_1} := 16 F \delta_{\mathrm{agg}}^2 \in R_{21} \;\; (\deg D_{t_1} = 36),
  $$
  with $N_{t_1}, N_{t_2} \in \mathcal A_{\mathrm{pairs}}$ of weight $\le 48$, and write $G(t_1) = \widetilde G_1 / D_{t_1}^6$, $G(t_2) = \widetilde G_2 / D_{t_1}^6$ ($\widetilde G_1, \widetilde G_2 \in \mathcal A_{\mathrm{pairs}}$ of weight $\le 288$). Using the linear-inner-denominator Châtelet tower $q(z_{\mathrm{cov}}) = z_{\mathrm{cov}}(z_{\mathrm{cov}} - 1)/(z_{\mathrm{cov}} - 25/16)$, $L_{\mathrm{cov}} = 16 z_{\mathrm{cov}} - 24$, $S_{\mathrm{corr}} = 1 + (Z_{\mathrm{cov}} - 1)/L_{\mathrm{cov}}^2 = N_{S_{\mathrm{corr}}} / L_{\mathrm{cov}}^2$ ($\deg N_{S_{\mathrm{corr}}} = 2$), adjoin four monic quadratic generators $\xi_0, \xi_1, \xi_v, \xi_2$ over $\mathcal A_{\mathrm{pts}}$:
  $$
  \xi_0^2 = z_{\mathrm{cov}} F G(t_0) \;\; (w(\xi_0) = 10), \qquad \xi_1^2 = (z_{\mathrm{cov}} - 1) F \widetilde G_1 \;\; (w(\xi_1) = 151),
  $$
  $$
  \xi_v^2 = 16 z_{\mathrm{cov}}(z_{\mathrm{cov}} - 1)(16 z_{\mathrm{cov}} - 25) Z_{\mathrm{cov}} \;\; (w(\xi_v) = 2), \qquad \xi_2^2 = (Z_{\mathrm{cov}} - 1) F \widetilde G_2 \;\; (w(\xi_2) = 151),
  $$
  recovering $d_0 = \xi_0 / z_{\mathrm{cov}}$, $d_1 = \xi_1 / ((z_{\mathrm{cov}} - 1) D_{t_1}^3)$, $v_{\mathrm{cov}} = \xi_v / (16 z_{\mathrm{cov}} - 25)$ ($q(z_{\mathrm{cov}}) Z_{\mathrm{cov}} = v_{\mathrm{cov}}^2$), $d_2 = \xi_2 / ((Z_{\mathrm{cov}} - 1) D_{t_1}^3)$, $c_{\mathrm{raw}} = \frac{(Z_{\mathrm{cov}} - 25/16)^3}{Z_{\mathrm{cov}}(Z_{\mathrm{cov}} - 1)} S_{\mathrm{corr}}^2 = N_c / D_c$ ($\deg N_c = 7, \deg D_c = 6$), and $u_{\mathrm{mask}} = d_0 + d_1 + d_2 = N_u / D_u$ ($D_u = z_{\mathrm{cov}}(z_{\mathrm{cov}} - 1)(Z_{\mathrm{cov}} - 1) D_{t_1}^3$ of degree $111$, $w(N_u) \le 153$). Define the whole-character scalar guard
  $$
  g_{21} := G_{\mathrm{pt}} \cdot z_{\mathrm{cov}}(z_{\mathrm{cov}} - 1)(16 z_{\mathrm{cov}} - 24)(16 z_{\mathrm{cov}} - 25) Z_{\mathrm{cov}}(Z_{\mathrm{cov}} - 1)(16 Z_{\mathrm{cov}} - 25) \cdot N_{S_{\mathrm{corr}}} \cdot (D_c + N_c F) \cdot G(t_0) \cdot \det_{\mathcal A_{\mathrm{pairs}}}(\widetilde G_1) \cdot \det_{\mathcal A_{\mathrm{pairs}}}(\widetilde G_2),
  $$
  of degree $\deg g_{21} \le 2{,}359{,}350$.

On $g_{20} \ne 0$ (resp. $g_{21} \ne 0$), $F(X) > 0$ holds automatically on $\mathbb Q$, so **every non-terminal radicand in Stages A and B is strictly nonzero at all geometric characters**.

### 2.3 Stage C: Reciprocal gate outside the norm and normalized BB terminal root

Set
$$
L_o = \frac{1 - c_{\mathrm{raw}} F}{1 + c_{\mathrm{raw}} F} = \frac{D_c - N_c F}{D_c + N_c F}, \qquad L_s = \frac{F - u_{\mathrm{mask}}^2}{F + u_{\mathrm{mask}}^2} = \frac{F D_u^2 - N_u^2}{F D_u^2 + N_u^2}, \qquad c_o = c_{\mathrm{raw}} L_o^2 = \frac{N_{c_o}}{D_{c_o}}, \qquad c_s = c_{\mathrm{raw}} L_s^2 = \frac{N_{c_s}}{D_{c_s}}.
$$
Note that $F D_u^2 + N_u^2$ needs no extra guard: at any rational character $\phi$, $\phi(D_u) \ne 0$ (on $g \ne 0$), $F(X) > 0$, and $\phi(N_u)^2 \ge 0$, so $\phi(F D_u^2 + N_u^2) \ge F(X) \phi(D_u)^2 > 0$. With $S_H = s_H$, $T_H = S_{H - P_{\mathrm{gen}}}$, $f = f(H)$, $B_0 = \overline{f(H - P_{\mathrm{gen}})}$, $A_i = f(U_i)$, $B_i = \overline{f(V_i)}$, $s_i = s_{U_i}$, $v_i = s_{V_i}$ ($i \in \{n, m, z\}$), form
$$
E_i = S_H \overline{v_i} - \overline{T_H} s_i, \qquad N_{\mathrm{in}} = \gamma_* s_n - 4 S_H, \qquad L_{\mathrm{Pell}} = s_z + 2 S_H + \frac{2 S_H s_z}{s_m}, \qquad G_{\mathrm{Pell}} = \frac{4 S_H^2}{s_n},
$$
$$
H_* = L_{\mathrm{Pell}}^2 - s_z^2 + 4 S_H^2 - 4 G_{\mathrm{Pell}} L_{\mathrm{Pell}},
$$
$$
O(c_o) = \bigl(1 + c_o^5 E_n^4 - c_o^7 E_m^4 + c_o^2 B_m^2 + c_o^4 A_n^4\bigr)\bigl(1 + c_o^5 H_*^4 - c_o^7 E_z^4 + c_o^2 B_z^2 + c_o^4 B_0^4\bigr)\bigl(1 + c_o (B_n + c_o A_z)^4 - c_o^7 N_{\mathrm{in}}^4 + c_o^2 A_m^2 + c_o^4 f^4\bigr),
$$
$$
Z_r = x(H) f(Q_z), \qquad T_* = \frac{173^2}{193^{28}} \, x(Q_z) f(Q_m), \qquad f_{\mathrm{sc}} = 193^{-N} f(H), \qquad V = 193^{-2 N} D^4 Z_r,
$$
$$
S(c_s) = 1 + c_s^2 f_{\mathrm{sc}}^2 + c_s V^2 + c_s^3 T_*^2,
$$
where **$N = 20$** in the 21-variable specified polynomial. Clearing the Stage-C denominators in $\Psi := O(c_o) S(c_s) = N_\Psi / L_\Psi$ ($N_\Psi, L_\Psi \in \mathcal A_{\mathrm{stage\,B}}[\sqrt2]$ of weight $w(N_\Psi), w(L_\Psi) \le 2{,}970$ in general and $\le 3{,}246$ in specified; every factor of $L_\Psi$ is nonzero on any rational character with $g \ne 0$), define in $\mathcal A_{\mathrm{stage\,B}}$ ([`paired_slope_reciprocal_degree.md`](../../conditional_few_variables/six_test_sum_20261125/paired_slope_reciprocal_degree.md) §§1, 3; [`bb_product_degree_transfer_20261123_v88.tex`](../../few_variables25/bb_product_degree_transfer_20261123_v88.tex) Lemma 1):
$$
J := \operatorname{Nm}_{K/\mathbb Q}(N_\Psi) + \operatorname{Nm}_{K/\mathbb Q}(L_\Psi), \qquad K_0 := D_c J + N_c \operatorname{Tr}_{K/\mathbb Q}(N_\Psi \overline{L_\Psi}),
$$
and adjoin the single terminal monic quadratic root $q_{\mathrm{term}}$ over $\mathcal A_{\mathrm{stage\,B}}$ using $(v_{\mathrm{pole}}, s_{\mathrm{pole}})$:
$$
q_{\mathrm{term}}^2 = \mathcal R := \bigl(K_0^2 - 7 N_c D_c J^2\bigr)\bigl(D_c^2 v_{\mathrm{pole}}^4 - 49 N_c^2\bigr)\bigl(D_c^2 s_{\mathrm{pole}}^4 - 49 N_c^2\bigr). \tag{1}
$$
Here $w(\mathcal R) \le 11{,}902$ ($w(q_{\mathrm{term}}) = 5{,}951$) in the 20-variable general algebra (total rank $n_{20} = 4^7 \cdot 2^2 \cdot 2 = 2^{17} = 131{,}072$) and $w(\mathcal R) \le 13{,}030$ ($w(q_{\mathrm{term}}) = 6{,}515$) in the 21-variable specified algebra (total rank $n_{21} = 4^7 \cdot 2^4 \cdot 2 = 2^{19} = 524{,}288$).

### 2.4 Bounded-prefix terminal-root determinant and exact degree bounds

Order the $m - 1$ non-terminal quadratic-tower generators as $(b_1, \dots, b_{m-1}) = \bigl((W_{0,P}, U_{0,P})_{P \in \mathcal P},\, \xi_0, \xi_1, [\xi_v, \xi_2]\bigr)$ ($m = 17$ in general; $m = 19$ in specified), with positive polynomial envelopes $M_k \in \mathbb Z[\xi_1, \dots]$ given by Lemma 2.1(2) for the $14$ point generators ($\sum_{k=1}^{14} \deg M_k = 7(4 + 2) = 42$) and by the weighted-matrix 1-norm envelope rule $M_i = L_{0,i} r_0^{\lceil w(b_i^2)/2 \rceil}$ ([`six_test_sum_20261125/README.md`](../../conditional_few_variables/six_test_sum_20261125/README.md) §6) for the Stage-B roots ($\deg M_{\xi_0} = 10$, $\deg M_{\xi_1} = 152$, $[\deg M_{\xi_v} = 2, \deg M_{\xi_2} = 152]$) and for the terminal root $q_{\mathrm{term}}$ ($M_q = L_{0,q} r_0^{\lceil w(\mathcal R)/4 \rceil \cdot 2 / 2}$ of degree $\deg M_q = 5{,}952$ in general and $6{,}516$ in specified). Put $B_q := 1 + M_q$ and define the bounded-prefix separator
$$
\Omega := \sum_{i=1}^{m-1} 4 B_q \left(\prod_{k \le i} b_k\right)\left(\prod_{k = i+1}^{m-1} 4 M_k\right) + \left(\prod_{k=1}^{m-1} b_k\right) q_{\mathrm{term}}. \tag{2}
$$

**Lemma 2.3 (Separation with possibly vanishing terminal root and exact degree bounds).**
1. *At every rational base specialization satisfying $g \ne 0$, $\chi(\Omega)$ is strictly nonzero and takes pairwise distinct values across all geometric characters $\chi$ of $\mathcal A$ (including on nonreduced fibers where $\chi(\mathcal R) = 0$). Consequently $\exists U_{\mathrm{enc}} \in \mathbb Q : \det(I - U_{\mathrm{enc}} g M_\Omega) = 0$ if and only if $\mathcal A$ admits a rational character $\phi : \mathcal A \to \mathbb Q$ with $g \ne 0$.*
2. *Clearing fixed rational coefficients in $\det(I - U_{\mathrm{enc}} g M_\Omega)$ and dividing by integer content yields primitive integer polynomials $F_{20, N}$ and $F_{21}$ ($N = 20$) of total degrees bounded by:*
   $$
   \deg F_{20, N} \le 131{,}072 \cdot \bigl(1 + 1{,}179{,}693 + 6{,}156\bigr) = 155{,}431{,}731{,}200 < 2^{38},
   $$
   $$
   \deg F_{21} \le 524{,}288 \cdot \bigl(1 + 2{,}359{,}350 + 6{,}874\bigr) = 1{,}240{,}583{,}372{,}800 < 2^{41}.
   $$

*Proof.* (1) Write $\psi_m = q_{\mathrm{term}}$ and $\psi_i = b_i(C_i + \psi_{i+1})$ for $i = m - 1, \dots, 1$, where $C_i = 4 B_q \prod_{k = i+1}^{m-1} (4 M_k)$, so $\Omega = \psi_1$. Since $|\chi(\psi_m)| \le M_q < B_q = \frac14 C_{m-1}$, backward induction using $|\chi(b_i)| \le M_i$ and $\chi(b_i) \ne 0$ ($i < m$) gives $|\chi(\psi_{i+1})| < \frac12 C_i$, $\chi(\psi_i) \ne 0$, and $|\chi(\psi_i)| < \frac32 M_i C_i < \frac12 C_{i-1}$. If $\chi \ne \chi'$ first differ at index $i \le m$, then $\chi(b_j) = \chi'(b_j) \ne 0$ for $j < i$ and $\chi(b_i) = -\chi'(b_i) \ne 0$; for $i = m$, $\chi(\psi_m) - \chi'(\psi_m) = 2\chi(q_{\mathrm{term}}) \ne 0$, while for $i < m$, $|\chi(\psi_i) - \chi'(\psi_i)| \ge |\chi(b_i)|(2 C_i - \frac12 C_i - \frac12 C_i) = |\chi(b_i)| C_i > 0$. Rational descent follows by [`terminal_quadratic_root_20261115_v40.tex`](../../finite_algebra/terminal_quadratic_root_20261115_v40.tex) Proposition 3.
(2) Here $w(\Omega) \le \deg M_q + \sum_{k=1}^{m-1} \deg M_k$ equals $5{,}952 + 42 + 162 = 6{,}156$ (general) and $6{,}516 + 42 + 316 = 6{,}874$ (specified). Row and column weight shifts cancel in each determinant permutation, and setting $U_{\mathrm{enc}} = 0$ evaluates $\det(I) = 1$, ensuring nonvanishing and primitive integer content $1$ after clearing fixed rational denominators and dividing out integer content. $\blacksquare$

---

## 3. Soundness and the certified $N = 20$ endpoint

Let $(X, \xi_2, \dots, U_{\mathrm{enc}})$ be any rational zero of $F_{20, N}$ (resp. $F_{21}$). By Lemma 2.3(1), $g \ne 0$ and $\mathcal A$ admits a rational character $\phi : \mathcal A \to \mathbb Q$. Evaluate all algebra elements at $\phi$.

1. **Point and label recovery.** By Lemmas 2.1–2.2 and $G_{\mathrm{pt}} \ne 0$, the seven points $H, U_i, V_i$ and four differences $H - P_{\mathrm{gen}}, Q_n, Q_m, Q_z$ lie in $E(K) \setminus \{\mathcal O, (0, 0)\}$. Writing $Q_i = [m_i] R_0 + T_i$ ($m_i \in \mathbb Z, T_i \in E[2](K)$), set $n = 2 m_n \in 2\mathbb Z$, $z = m_z \in \mathbb Z$, $t = m_m + m_z \in \mathbb Z$, and $B = \max(1, |n|, |t|, |z|)$.

2. **Reciprocal-gate local extraction.** At any prime $p \notin \{2, 7\}$ where $v_p(c_{\mathrm{raw}}) = -\delta < 0$ is odd, both $v_p(c_o)$ and $v_p(c_s)$ are odd (note $L_o = 0$ would mean $c_{\mathrm{raw}} F = 1$, impossible when $v_p(c_{\mathrm{raw}} F)$ is odd or when $v_p(F) = 0$ and $v_p(c_{\mathrm{raw}}) < 0$; and $L_s = 0$ is excluded globally because $v_{193}(F)$ is odd so $F \ne u_{\mathrm{mask}}^2$). By the modulo-4 and modulo-8 valuation separation of $O(c_o)$ and $S(c_s)$, every factor of $\Psi$ has valuation $\le 0$ at each prime $\mathfrak p \mid p$ of $K$ and residue $1$ whenever integral. Hence $\operatorname{Nm}(\Psi) + 1 \ne 0$ ($J \ne 0$), and $D_0 := (\operatorname{Nm}(\Psi) + 1)/\operatorname{Tr}(\Psi)$ satisfies $v_p(D_0) \le \max_{\mathfrak p \mid p} v_{\mathfrak p}(\Psi) \le 0$ ([`paired_slope_reciprocal_degree.md`](../../conditional_few_variables/six_test_sum_20261125/paired_slope_reciprocal_degree.md) §1). In (1), $K_0 = 0$ is impossible (as $-7 N_c D_c J^2$ would have finite odd valuation while both quartic factors have finite even valuation), so [`bb_product_degree_transfer_20261123_v88.tex`](../../few_variables25/bb_product_degree_transfer_20261123_v88.tex) Lemma 1 excludes negative odd $v_p(7 c_{\mathrm{raw}} / t_{\mathrm{gate}}^2)$, forcing $v_p(t_{\mathrm{gate}}) < -\delta/2$ and thus a maximizing slot $\mathfrak p \mid p$ with $v_{\mathfrak p}(\Psi) \ge v_p(D_0) > -\delta/2$.

3. **Strengthened 193-adic and exterior scalar anchor.** Put $\Gamma_{\mathrm{ord}} = \{2, 3, 5, 7, 11, 13, 17, 19, 23, 37, 41, 173, 193, 2399\}$, and let $M$ be the squarefree product of primes outside $\Gamma_{\mathrm{ord}}$ dividing $r$ to odd order ($\gamma_* \equiv 1 \pmod M$). At every $p \in \{193\} \cup \operatorname{supp}(M)$, $v_p(F) \ne 0$ is odd, so $v_p(t_1 - t_0) = \min(-|v_p(F)|, \text{even}) < 0$, forcing $v_p(F G(t_j))$ odd for some $j \in \{0, 1\}$. Both the one-conic relation and the linear-inner-denominator Châtelet tower force $v_p(c_{\mathrm{raw}}) = -\delta < 0$ odd: in the latter, odd $v_p(z_{\mathrm{cov}} - j)$ gives odd $v_p(q(z_{\mathrm{cov}}))$ ($q \ne 0$), hence odd $v_p(Z_{\mathrm{cov}})$ from $q Z_{\mathrm{cov}} = v_{\mathrm{cov}}^2$. When $v_p(Z_{\mathrm{cov}}) > 0$ is odd, $v_p(Z_{\mathrm{cov}} - 1) = 0$ and $z_{\mathrm{cov}}$ is near $0$ or $1$ ($v_p(L_{\mathrm{cov}}) = 0$, as $p \notin \{2, 3\}$), so $S_{\mathrm{corr}} = 1 + (Z_{\mathrm{cov}} - 1)/L_{\mathrm{cov}}^2 \equiv 1 - 1/(-24)^2$ or $1 - 1/(-8)^2$, both $p$-adic units because $24^2 - 1 = 575 = 23 \cdot 25$ and $8^2 - 1 = 63 = 7 \cdot 9$ have all prime factors in $\Gamma_{\mathrm{ord}}$, giving $v_p(c_{\mathrm{raw}}) = -v_p(Z_{\mathrm{cov}}) < 0$ odd; when $v_p(Z_{\mathrm{cov}}) < 0$ is odd, $v_p(Z_{\mathrm{cov}} - 1) = v_p(Z_{\mathrm{cov}})$ is odd while $v_p(L_{\mathrm{cov}}^2)$ is even, so $v_p(S_{\mathrm{corr}}) \le 0$ and $v_p(c_{\mathrm{raw}}) = v_p(Z_{\mathrm{cov}}) + 2 v_p(S_{\mathrm{corr}}) < 0$ odd.

   Since $v_p(L_s) = 0$, $v_p(c_s) = -\delta < 0$ odd, and $v_{\mathfrak p}(S(c_s)) > -\delta/2$ gives
   $$
   v_{\mathfrak p}(f_{\mathrm{sc}}) > \frac{3\delta}{4} > 0, \qquad v_{\mathfrak p}(V) > \frac{\delta}{4} > 0, \qquad v_{\mathfrak p}(T_*) > \frac{5\delta}{4} > 0,
   $$
   all even and hence $\ge 2$. Writing $a_H, a_z, a_m \ge 1$ for the formal depths of $H, Q_z, Q_m$ at $\mathfrak p$:
   - For $p \mid M$: $2(a_z - a_H) = v_{\mathfrak p}(V) - 4 v_p(D) \ge 2 + 4|v_p(F)| \ge 6$ and $2(a_m - a_z) = v_{\mathfrak p}(T_*) \ge 2$, so $M^3 \mid z, m$ and $v_p(m / z) \ge 1$.
   - At $p_0 = 193$: $2 a_H - N = v_{\mathfrak p}(f_{\mathrm{sc}}) \ge 2$ (as $N$ is even), so $a_H \ge N/2 + 1$; $2(a_z - a_H) = v_{\mathfrak p}(V) + 2 N - 4 v_{193}(D) \ge 2 N + 6$, so $a_z \ge 3 N / 2 + 4$; and $2(a_m - a_z) = v_{\mathfrak p}(T_*) + 28 \ge 30$, so $a_m \ge a_z + 15$. At both primes of $K$ above $193$ ($\sqrt2 \equiv 2175, 35074 \pmod{193^2}$), $[13] P_{\mathrm{gen}} \equiv (35077, 9650), (2178, 14668) \pmod{193^2}$ has ordinate of exact $193$-valuation $1$ and unit tangent numerator, so $P_{\mathrm{gen}}$ has exact reduction order $26$ and $[26] P_{\mathrm{gen}}$ enters the formal group at exact depth $1$ in both slots (PR #3 comments `7479855672`, `7488132162`, verified in [`check.py`](check.py)). Doubling $Q_z, Q_m$ kills $2$-torsion while preserving odd-prime formal depth, giving $26 \mid m_z, m_m$, $a_z = 1 + v_{193}(z)$, and $a_m = 1 + v_{193}(m_m)$. With $P_N := 193^{3 N / 2 + 3}$, $A_0 := 26 P_N$, and $B_0 := \frac{193^{15} + 1}{2} A_0$, we have $A_0 M^3 \mid z, t$, $193^{15} A_0 M^3 \mid m_m \ne 0$, $A_0 M^3 \mid \Delta := t(t + 2) - 2 n z(t + 1) + z^2$, and $B \ge B_0 M^3$.

4. **Ordinary extraction and general 20-variable conclusion.** Notice $g \ne 0$ already implies $G(t_i) \ne 0$ for every scale $i$. Letting $M_i$ be the squarefree product of primes outside $\Gamma_{\mathrm{ord}}$ dividing $G(t_i)$ to positive odd order, every $p \mid M_i$ not dividing $M$ has even $v_p(F)$, hence odd $v_p(F G(t_i))$, forcing $v_p(c_{\mathrm{raw}}) = v_p(c_o) = -\delta < 0$ odd (on the Châtelet tower, odd $v_p(Z_{\mathrm{cov}} - 1) > 0$ gives unit $Z_{\mathrm{cov}}$, even $v_p(q)$, hence even $v_p(L_{\mathrm{cov}})$ if $v_p(L_{\mathrm{cov}}) < 0$, so $v_p(S_{\mathrm{corr}}) \le 0$ and $v_p(c_{\mathrm{raw}}) < 0$ odd; odd $v_p(Z_{\mathrm{cov}} - 1) < 0$ gives $v_p(Z_{\mathrm{cov}}) = v_p(Z_{\mathrm{cov}} - 1) < 0$ odd, odd $v_p(q)$, $v_p(L_{\mathrm{cov}}) \le 0$ with $v_p(Z_{\mathrm{cov}} - 1) - 2 v_p(L_{\mathrm{cov}})$ odd, hence $v_p(c_{\mathrm{raw}}) < 0$ odd). Thus $A_0 M_i^4 \mid M \Delta$, and when $\Delta = 0$ and $n \equiv 1 \pmod M$, $M_i^2 \mid M I_*$ where $I_* := |\operatorname{num}(\gamma_* - n)|$. For $F_{20, N}$, the rational-trace height transfer of [`one_conic.md`](../merged_native_20261206/one_conic.md) excludes $\Delta \ne 0$ and $I_* \ne 0$ for all sufficiently large fixed even $N$, forcing $\gamma_*(X) = n \in \mathbb Z$ and $X \in \mathbb Z$ by Lemma 1.1(2).

5. **Certified $N = 20$ endpoint for $F_{21}$.** Fix $N = 20$, so $P_{20} = 193^{33}$, $A_0 = 26 \cdot 193^{33}$, and $B_0 = \frac{193^{15} + 1}{2} A_0$.
   - From $S_0^2 = t_1 - t_0 - 32 - D$ and $S_1^2 = t_2 - t_1 - 32$, we have $h(S_0) \le \frac12 h(t_0) + \frac12 h(t_1) + h(F) + 4 \log 2$ and $h(S_1) \le \frac12 h(t_1) + \frac12 h(t_2) + 4 \log 2$, so $h(1 + 3 d_E + S_0 + \sqrt2 S_1) < \frac12 h(t_0) + h(t_1) + \frac12 h(t_2) + h(F) + 16$, giving $B^2 < 32(h(t_0) + 2 h(t_1) + h(t_2)) + 32 h(F) + 1200 \le 128 \cdot \max(h(t_0) + h(t_1), 2 h(t_1), h(t_1) + h(t_2)) + 32 h(F) + 1200 \le 128 \cdot 2 \max_i h(t_i) + 32 h(F) + 1200 < 144 \cdot 2 \max_i h(t_i)$ after absorbing $32 h(F) + 1200 < \frac12 B^2$ (since $B_0^2 > 2^{265}$ and $h(F) < 2^{257} M(1 + \log M)$).
   - Retaining $A_{\mathrm{ord}} < 2^{285}$ from [`three_label_unrestricted20_21_20261207`](../three_label_unrestricted20_21_20261207/README.md) eq. (7) gives $B^2 < 288 A_{\mathrm{ord}} \max_i M_i^{65/32}$.
   - If $\Delta \ne 0$, $|\Delta| \le 10 B^3$ and $A_0 M_i^4 \mid M \Delta$ with $w_B := B / B_0 \ge 1$ and $M \le w_B^{1/3}$ give $M_i^4 \le T_0 w_B^{10/3}$ ($T_0 := 10 B_0^3 / A_0$), hence $B_0^2 w_B^2 < 288 A_{\mathrm{ord}} T_0^{65/128} w_B^{325/192}$, contradicted by the exact rational inequality $B_0^{256} > (288 A_{\mathrm{ord}})^{128} T_0^{65}$ certified in [`check.py`](check.py). Thus $\Delta = 0$.
   - With $\Delta = 0$, $y = t + 1 - n z$ satisfies $y^2 - (n^2 - 1) z^2 = 1$. Since $v_{193}(z) \ge 33$ and $v_{193}(m_m / z) \ge 15$ (while $v_p(z) \ge 3, v_p(m_m / z) \ge 1$ for $p \mid M$), $(y - 1)/z = (n^2 - 1) z / (y + 1)$ gives $n \equiv 1 \pmod{193^{15} M}$, so $a := |n| \ge 193^{15} M - 1$, $a + \sqrt{a^2 - 1} > 193^{15} M$, and $P_{20} M^3 \mid j$ in $|z| = U_j(a)$ (PR #3 comment `7488132162`). Since $\log 193 > 5$ (as $(11/4)^5 < 193$) and $M^2 \ge 1 + \log M$,
     $$
     \log B \ge \log |z| > (P_{20} M^3 - 1)(75 + \log M) \ge 75(P_{20} - 1) M(1 + \log M).
     $$
     On the other hand, $h(\gamma_*) \le h(\gamma) + \log(2 \cdot 193^{14}) < C_* M(1 + \log M)$ with $C_* = 8 \cdot 2^{237} \cdot 75{,}601 + 200$. If $I_* \ne 0$, then $M_i^2 \le 2 B M e^{h(\gamma_*)}$ yields $B^{63/64} < 288 A_{\mathrm{ord}} (2 M e^{h(\gamma_*)})^{65/64}$ and $\log B < U_* M(1 + \log M)$ with $U_* = 300 + \frac{65}{63}(1 + C_*)$, contradicting $75(P_{20} - 1) > U_*$ (ratio $> 1.4426$, certified in [`check.py`](check.py)). Hence $I_* = 0$ and $X \in \mathbb Z$. $\blacksquare$

---

## 4. Ordered integer-witness completeness

Let $X \in \mathbb Z$. By Lemma 1.1, $n := \gamma_*(X) \in 4\mathbb Z_{>0}$ has $v_{193}(n - 1) \ge 15$ and $7 \mid n - 1$, while $F = F(X) \in \mathbb Z_{>0}$ has $v_{193}(F) = 1$, $v_7(F) = 2$, and lies in $\mathbb Q_p^{\times 2}$ for $p \in \{2, 3, 5, 7\}$.

1. **Preliminary reference and Pell points.** Fix a preliminary reference $H_0 = [h_0] P_{\mathrm{gen}}$ ($|h_0| \ge 2$) deep in both slots at $2, 3, 5, 7$ and $\operatorname{supp}(F)$ (with $193$-adic depth $a_H \ge N/2 + 2 = 12$ so $v_{\mathfrak p}(193^{-20} f(H)) \ge 4$). Set $Q_n = [n/4] P_{\mathrm{gen}}$. Choose a deeply divisible even Pell exponent $2 \mid j$ so $Q_m = [m/2] P_{\mathrm{gen}}$ and $Q_z = [z/2] P_{\mathrm{gen}}$ satisfy $v_{\mathfrak p}(V) \ge 4$ and $v_{\mathfrak p}(T_*) \ge 2$ at $193$ (since $m/z \to n - 1$ and $v_{193}(n - 1) \ge 15$) and at all odd-valuation primes of $F$, while $Q_m$ strictly dominates $Q_z, Q_n$ at both $7$-adic slots. Because $v_7(S_0) = v_7(S_1) = -2 k_7 \to -\infty$ on nonzero multiples of $P_{\mathrm{gen}}$ at $7$ and $-1 \notin \mathbb Q_7^{\times 2}$, $v_7(S_0^2) = v_7(S_1^2) = v_7(S_0^2 + S_1^2) = -4 k_7 < 0$ (verified in [`check.py`](check.py)), so $t_0, t_1, t_2$ have pairwise noncanceling $7$-adic differences and $t_2 > t_1 > t_0$ over $\mathbb R$.

2. **Slope selection, point CRT, and automatic point-guard nonvanishing.** Choose $t_0 > 3$ via the norm-seven prime supplier of [`three_label_unrestricted20_21_20261207`](../three_label_unrestricted20_21_20261207/README.md) §4.2, and refine $H = [h] P_{\mathrm{gen}}$ ($|h| \ge 2$) with synchronized formal depth $d \ge 2$ at the designated slot of each selected prime $p \in \bigcup_i P_i$, setting $U_n = [(n/4)h] P_{\mathrm{gen}}, V_n = [(n/4)(h - 1)] P_{\mathrm{gen}}$, $U_m = [(m/2)h] P_{\mathrm{gen}}, V_m = [(m/2)(h - 1)] P_{\mathrm{gen}}$, $U_z = [(z/2)h] P_{\mathrm{gen}}, V_z = [(z/2)(h - 1)] P_{\mathrm{gen}}$. Because every point lies in $\mathbb Z P_{\mathrm{gen}} \setminus \{\mathcal O\} = 2 E(K) \setminus \{\mathcal O\}$ (disjoint from $E[2](K)$), $|h| \ge 2$, and $2 h \ne 1$, equal squared slopes $s_A^2 = s_B^2$ ($B = \pm A$) and zero slopes are impossible, so $G_{\mathrm{pt}} \ne 0$. Moreover, by Lemma 2.1(1), every geometric character $\chi$ of $\mathcal A_{\mathrm{pairs}}$ is real-valued, so $\chi(S_0^2), \chi(S_1^2) \ge 0$ and $\chi(t_2) \ge \chi(t_1) \ge t_0 > 3 > 77/32$, guaranteeing $\chi(\widetilde G_1) > 0$ and $\chi(\widetilde G_2) > 0$ across all $4{,}096$ geometric characters of $\mathcal A_{\mathrm{pairs}}$; thus $\det_{\mathcal A_{\mathrm{pairs}}}(\widetilde G_1) > 0$ and $\det_{\mathcal A_{\mathrm{pairs}}}(\widetilde G_2) > 0$.

3. **Conic / Châtelet weak approximation, reciprocal gate, and BB product lift.**
   For the general conic, [`one_conic.md`](../merged_native_20261206/one_conic.md) supplies $w \in \mathbb Q$. For the specified linear-inner-denominator Châtelet tower, the fiber $z_{\mathrm{cov}} = 25/16$ has the same degree-$4$ field $\mathbb Q(\sqrt{R_0}, \sqrt{R_1})$ because $q(z_{\mathrm{cov}}) \cdot \frac{(z_{\mathrm{cov}} - 25/16)^3}{z_{\mathrm{cov}}(z_{\mathrm{cov}} - 1)} = (z_{\mathrm{cov}} - 25/16)^2$, so weak approximation holds by Colliot-Thélène–Sansuc–Swinnerton-Dyer (PR #3 comment `7483150925`). Prescribe Stage 1 ($z_{\mathrm{cov}}$) and Stage 2 ($Z_{\mathrm{cov}}$) in open boxes (both key analytic lifts verified to $50$ $p$-adic digits in [`check.py`](check.py)):
   - *At $p \in P_0 \cup P_1$ ($j \in \{0, 1\}, k = 1 - j$):* Along $z(s) = j + R_j / s^2$ and $Z(s) = q(z(s))$ ($v_p(z) = v_p(q) = v_p(Z) = 1$, $q(z(s)) Z(s) = q(z(s))^2$), $z(s) \equiv j$ and $Z(s) \equiv 0 \pmod p$ are constant modulo $p$, so $s \mapsto \sqrt{F} - d_k(z(s)) - d_2(Z(s))$ contracts by $p$ on $\mathbb Z_p$ to a unit fixed point $s_* \in \mathbb Z_p^\times$, yielding $v_p(c_{\mathrm{raw}}) = -1$, $v_p(L_o) = 0$, $v_p(c_s) \gg 4 d$, $\Psi \equiv 1 \pmod p$ in the designated slot, $v_p(\operatorname{Tr}(\Psi)/(\operatorname{Nm}(\Psi) + 1)) = 0$, $v_p(t_{\mathrm{gate}}) = -1$, and $v_p(e_{\mathrm{pole}}) = 1$.
   - *At $p \in P_2$:* Take $z_{\mathrm{cov}} - 25/16$ a small nonzero square (with $d_0 + d_1 \not\equiv \sqrt{F} \pmod p$) and $Z_{\mathrm{cov}} = 1 + R_2 / d_2^2$ with $d_2$ close to $\sqrt{F} - (d_0 + d_1) \in \mathbb Z_p^\times$, giving $v_p(c_{\mathrm{raw}}) = -1$ and $v_p(e_{\mathrm{pole}}) = 1$.
   - *At odd-valuation primes $p$ of $F$ ($v_p(F) = \mu > 0$ odd, including $193$):* Take $z_{\mathrm{cov}}$ near $1/F$ ($[z_{\mathrm{cov}}] = [q] = [F]$) and $Z_{\mathrm{cov}} = s_Z / F$, where $s_Z \equiv 1 \pmod p$ lifts the simple root of $F c_{\mathrm{raw}}(s_Z / F) = 1$ (since $L_{\mathrm{cov}}(1/F) = 16/F - 24$ has valuation $-\mu$, making $S_{\mathrm{corr}} \equiv 1 \pmod{p^\mu}$ and reducing $F c_{\mathrm{raw}}(s_Z / F) - 1$ modulo $p$ to $s_Z - 1$). Then $v_p(c_{\mathrm{raw}}) = -\mu$, $v_p(c_o) \gg 0$, $v_p(L_s) = 0$, both slots of $\Psi$ are $\equiv 1 \pmod p$, $v_p(t_{\mathrm{gate}}) = -\mu$, and $v_p(e_{\mathrm{pole}}) = \mu > 0$.
   - *At newly arising exterior primes of odd $v_p(q(z_{\mathrm{cov}})) < 0$ ($z_{\mathrm{cov}}$ near $25/16$, $-R_2 \in \mathbb Z_p^{\times 2}$ by Hilbert reciprocity):* Take $v_p(Z_{\mathrm{cov}}) = 1$ with $q Z_{\mathrm{cov}} \in \mathbb Q_p^{\times 2}$; since $L_{\mathrm{cov}} \equiv 1 \pmod p$, $S_{\mathrm{corr}} \equiv Z_{\mathrm{cov}} \equiv 0 \pmod p$ gives $v_p(c_{\mathrm{raw}}) = -1 + 2 v_p(S_{\mathrm{corr}}) > 0$ positive odd (avoiding $S_{\mathrm{corr}} = 0$). At positive odd $v_p(c_{\mathrm{raw}})$, $v_p(\operatorname{Tr}(\Psi)/(\operatorname{Nm}(\Psi) + 1)) \ge 0$, so $t_{\mathrm{gate}} \equiv 1 \pmod p$ is a unit and $v_p(e_{\mathrm{pole}}) = v_p(c_{\mathrm{raw}}) > 0$.
   - *At $2, 3, 5, 7, \mathbb R$, fixed even-$F$ primes in $\Gamma_{\mathrm{ord}} \cup \operatorname{supp}(F)$, and remaining exterior primes:* Taking $z_{\mathrm{cov}}, Z_{\mathrm{cov}} > 25/16$ near $25/16$ in local squares at $2, 3, 5, 7, \mathbb R$ makes $c_{\mathrm{raw}} \to 0^+$ a small square, $\Psi \to 1$, $t_{\mathrm{gate}} \to 1$, $g > 0$ globally over $\mathbb R$, $0 < e_{\mathrm{pole}} < 1$, and $e_{\mathrm{pole}} \in 7\mathbb Q_2^{\times 2}$ with $v_2(e_{\mathrm{pole}}) \ge 4$; at fixed even-$F$ primes ($z_{\mathrm{cov}} \approx F p^{-2(m+2)}, Z_{\mathrm{cov}} \approx F p^{-2(m+1)}$) and remaining exterior primes ($p \ge 29$, $p + 1 > 16$ smooth-conic avoidance), $v_p(c_{\mathrm{raw}})$ is even or nonnegative, so $e_{\mathrm{pole}} = 7 c_{\mathrm{raw}} / t_{\mathrm{gate}}^2$ has square reduced denominator.

   By [`bb_product_degree_transfer_20261123_v88.tex`](../../few_variables25/bb_product_degree_transfer_20261123_v88.tex) Lemma 1, $e_{\mathrm{pole}} = (7 N_c / D_c)(D_c J / K_0)^2$ admits rational $(v_{\mathrm{pole}}, s_{\mathrm{pole}}, Y_{\mathrm{BB}}) \in \mathbb Q^3$, lifting to (1) via $q_{\mathrm{term}} = K_0 D_c^2 Y_{\mathrm{BB}}$. Finally Lemma 2.3(1) supplies $U_{\mathrm{enc}} = 1/(g \phi(\Omega)) \in \mathbb Q$. $\blacksquare$

---

## 5. Retained arithmetic premises and verification

The inherited arithmetic premises are identical to [`three_label_unrestricted20_21_20261207`](../three_label_unrestricted20_21_20261207/README.md) §5:
1. $E(K) = \mathbb Z R_0 \oplus E[2](K)$, $2 E(K) = \mathbb Z P_{\mathrm{gen}}$, and $h(x([m] P_{\mathrm{gen}})) \ge m^2 - 6$ ($m \ne 0$).
2. Ineffective rational-trace height bound (general `20`-var) and effective full-field sum height bound ([`effective_torsion_sums_20261117_v62.tex`](../../effective_sums/effective_torsion_sums_20261117_v62.tex) Theorem 1.1; specified `21`-var).
3. Effective five-contact modular height theorem ([`quartic229_compact_20261117_v68.tex`](../../quartic/quartic229_compact_20261117_v68.tex)) and four-contact split scalar specialization ([`split_contact_specialization_20261206`](../../contact_heights/split_contact_specialization_20261206/README.md)).
4. Restricted norm-seven Gaussian prime-pattern supplier ([`three_label_abscissa_20261206`](../../../computation/three_label_abscissa_20261206/README.md)).
5. Colliot-Thélène–Sansuc–Swinnerton-Dyer Hasse principle and weak approximation on Châtelet surfaces over $\mathbb Q$ with an irreducible degree-$4$ singular fiber (specified `21`-var).
6. Prepared Bhargava–Burungale square-denominator converse ([`bb_product_degree_transfer_20261123_v88.tex`](../../few_variables25/bb_product_degree_transfer_20261123_v88.tex) Lemma 1, after Bhargava–Burungale `arXiv:2611.16130v2` Lemma 2.2 / Theorem 2.3).

Run the standalone Python 3 standard-library verifier from the repository root:
```bash
python3 -B papers/pole_parameters/low_degree_unrestricted20_21_20261207/check.py
```
