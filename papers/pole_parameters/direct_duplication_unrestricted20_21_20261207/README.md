# Direct Pre-$t_0$ Duplication Chart and Unrationalized $K$-Denominator Clearing for the 20/21-Variable Unrestricted Defining Polynomials

Date: 2026-12-07. Unconditional relative to the retained arithmetic inputs of [`low_degree_unrestricted20_21_20261207`](../low_degree_unrestricted20_21_20261207/README.md) and [`degree6_two_anchor_unrestricted20_21_20261207`](../degree6_two_anchor_unrestricted20_21_20261207/README.md) (no `abc`, `OM`, or `WM`).

## Provenance and Summary

This package advances the `20`-variable general and `21`-variable specified ($N = 0$) defining polynomials of [`degree6_two_anchor_unrestricted20_21_20261207`](../degree6_two_anchor_unrestricted20_21_20261207/README.md), incorporating and crediting the lead audit's corrected fixed exclusion set $\Gamma_+ = \{2, 3, 5, 7, 11, 13, 17, 19, 23, 37, 41, 89, 173, 193, 337, 2399\}$ and conservative split-contact height constant ([`carbon_two_anchor_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/3ac8d8ba2fb3a713de1f138de42d3af75b4e22b1/docs/audits/carbon_two_anchor_20261207/README.md); [`quotient_guard_20_21_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e5f487d52362004a8e08d50c88d489b663c5bc78/papers/pole_parameters/quotient_guard_20_21_20261207/README.md)), together with two structural reductions in the finite-algebra degree ledger:

1. **Direct pre-$t_0$ slope chart and rational duplication eliminating the rank-64 norm determinant ($\deg g_{20} : 13{,}865 \to 275$, $\deg g_{21} : 27{,}702 \to 504$):**
   Instead of quantifying post-$t_0$ pairs $(U_i, V_i)$ and computing the pre-$t_0$ differences $Q_i = U_i - V_i$ via quadratic roots $b_{U_i} b_{V_i}$ (which forced the shifted contact polynomials $\widetilde G_i$ into a rank-64 product-sign algebra $\mathcal C$ and required degree-$13{,}824$ multiplication norms in the scalar guard $g$), we quantify the pre-$t_0$ points $Q_n, Q_m, Q_z$ and one post-$t_0$ partner $V_n, V_m, V_z$ directly by their slopes $s_{Q_i}, s_{V_i} \in K$ (`14` point coordinates total, including $s_H$), recover $U_i := Q_i + V_i$ in Stage C, and evaluate the aggregate and scalar abscissas at the **doubled** pre-$t_0$ points $[2] Q_i \in 2 E(K) \setminus \{\mathcal O\}$ via the exact root-free duplication identity on $E : y^2 = x^3 - D_E x$:
   $$
   x\bigl([2] Q_i\bigr) = \frac{s_{Q_i}^4 + 4 D_E}{4 s_{Q_i}^2}, \qquad f\bigl([2] Q_i\bigr) = \frac{4 s_{Q_i}^2}{s_{Q_i}^4 + 4 D_E}.
   $$
   Because $x([2] Q_i) \in \mathbb Q(\text{base})[\sqrt2]$ contains **zero** quadratic-tower generators, $S_0$, $S_1$, $t_1$, $t_2$, $\widetilde G_1$, and $\widetilde G_2$ are ordinary polynomials in the base ring $R$ of degree $\deg \widetilde G_i = 216$, reducing the contact-guard contribution in $g$ by a factor of $64$ ($13{,}824 \to 216$). Doubling $Q_i \mapsto [2] Q_i$ simultaneously removes $2$-torsion translates before the aggregate height and odd-prime scalar formal-depth steps while tightening the effective abscissa-sum height constant by a factor of $4$.
2. **Unrationalized $K$-denominator clearing in the reciprocal gate:**
   Clearing $\Psi = O(c_o) S(c_s) = N_\Psi / L_\Psi$ over $\mathcal A_{\mathrm{stage\,B}}[\sqrt2]$ without pre-rationalizing $K$-denominators to $\mathbb Q$ factors $\bigl(\operatorname{Nm}_{K/\mathbb Q}(L_\Psi)\bigr)^2 \in (\mathbb Q^\times)^2$ out of the terminal radicand $\mathcal R$ while halving the point-difference denominator degrees inside $O(c_o)$ and $S(c_s)$.

| Family | Total variables (incl. $X, U_{\mathrm{enc}}$) | Encoding rank | Previous reviewed degree bound (`3ac8d8b`) | **New degree upper bound** | Reduction factor | Parameter regime |
|:--|--:|--:|--:|--:|--:|:--|
| $F_{20, N}$ (general) | **20** | $2^{17} = 131{,}072$ | $2{,}377{,}121{,}792$ ($< 2^{32}$) | **$608{,}436{,}224$ ($< 2^{30}$)** | **$3.91\times$** ($-1{,}768{,}685{,}568$) | Sufficient even $N$ ineffective |
| $F_{21}$ (specified) | **21** | $2^{19} = 524{,}288$ | $17{,}118{,}527{,}488$ ($< 2^{34}$, $N = 0$) | **$2{,}909{,}274{,}112$ ($< 2^{32}$)** | **$5.88\times$** ($-14{,}209{,}253{,}376$) | **Fixed $N = 0$**, two-anchor $(193, 337)$ |

---

## 1. Coordinate Ledger, Root-Free Duplication, and Addition Identities

Let $K = \mathbb Q(\sqrt2)$, $d_E = 3 - \sqrt2$, $D_E = d_E^2 = 11 - 6\sqrt2$, $E : y^2 = x^3 - D_E x$, $R_0 = (1 + \sqrt2, 2\sqrt2)$, and $P_{\mathrm{gen}} = [2] R_0$. Retain the degree-six scalar $F_6(X)$, $D = F_6 + 1/F_6$, and degree-eight tags $\gamma_{\mathrm{gen}}(X)$ and $\gamma_*(X)$ from [`degree6_two_anchor_unrestricted20_21_20261207`](../degree6_two_anchor_unrestricted20_21_20261207/README.md) §1 ($Q_0 = 193 \cdot 337 = 65{,}041$; noting $x_{\mathrm{sc}} = 21 X$ in the linear conductor specialization as recorded in [`carbon_two_anchor_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/3ac8d8ba2fb3a713de1f138de42d3af75b4e22b1/docs/audits/carbon_two_anchor_20261207/README.md) §2).

The base polynomial ring $R = \mathbb Z[\xi_1, \dots, \xi_{k-1}]$ ($k = 20$ in $F_{20, N}$, $k = 21$ in $F_{21}$, with $\xi_k = U_{\mathrm{enc}}$ adjoined in the determinant) comprises:
- $X$ (`1` coordinate: input);
- seven slope pairs $(s_{P,0}, s_{P,1})$ ($s_P = s_{P,0} + s_{P,1}\sqrt2$) for $P \in \mathcal P := \{H, Q_n, Q_m, Q_z, V_n, V_m, V_z\}$ (`14` coordinates);
- $t_0$ (`1` coordinate: first ordinary contact slope);
- cover coordinate(s): $w$ (`1` coordinate in $F_{20, N}$) or $(z_{\mathrm{cov}}, Z_{\mathrm{cov}})$ (`2` coordinates in $F_{21}$);
- native pole coordinates $(v_{\mathrm{pole}}, s_{\mathrm{pole}})$ (`2` coordinates).

For each $P \in \mathcal P$, retain the universally étale rank-4 point block $\mathcal B_P$ over $R$ ([`low_degree_unrestricted20_21_20261207`](../low_degree_unrestricted20_21_20261207/README.md) Lemma 2.1, $b_P^2 = s_P^4 + 4 D_E$, $x(P) = (b_P + s_P^2)/2$, $f(P) = (b_P - s_P^2)/(2 D_E)$, filtration weights $w(U_{0,P}) = w(V_{0,P}) = 2$, $w(W_{0,P}) = 4$), and set $\mathcal A_{\mathrm{pts}} := \bigotimes_{P \in \mathcal P} \mathcal B_P$ (free of rank $4^7 = 16{,}384$).

**Lemma 1.1 (Root-free duplication and shortened sum identities).**
1. *For any $Q = (x, s x) \in E \setminus \{\mathcal O, (0, 0)\}$ with $s \ne 0$ (so $Q \notin E[2]$ and $[2] Q \notin \{\mathcal O, (0, 0)\}$),*
   $$
   x\bigl([2] Q\bigr) = \frac{s^4 + 4 D_E}{4 s^2}, \qquad f\bigl([2] Q\bigr) = \frac{1}{x([2] Q)} = \frac{4 s^2}{s^4 + 4 D_E}.
   $$
   *For every $(s_0, s_1) \in \mathbb Q^2$, $s^4 + 4 D_E > 0$ at both real embeddings of $K$, so $\operatorname{Nm}_{K/\mathbb Q}(s^4 + 4 D_E) > 0$ vanishes nowhere on $\mathbb Q^2$.*
2. *For any $Q = (x_Q, s_Q x_Q)$ and $V = (x_V, s_V x_V)$ in $E \setminus \{\mathcal O, (0, 0)\}$ with $b_Q = 2 x_Q - s_Q^2$, $b_V = 2 x_V - s_V^2$, and $\operatorname{Nm}_{K/\mathbb Q}(s_Q^2 - s_V^2) \ne 0$, the sum $U := Q + V \in E \setminus \{\mathcal O, (0, 0)\}$ satisfies at all $16$ geometric characters of $\mathcal B_Q \otimes \mathcal B_V$:*
   $$
   x(U) = \frac{b_Q b_V + s_Q^2 s_V^2 + 4 D_E}{2(s_Q + s_V)^2}, \qquad f(U) = \frac{b_Q b_V - s_Q^2 s_V^2 - 4 D_E}{2 D_E (s_Q - s_V)^2}, \qquad s_U = \frac{s_V b_Q - s_Q b_V}{s_Q^2 - s_V^2},
   $$
   *and $(s_V b_Q - s_Q b_V)(s_V b_Q + s_Q b_V) = (s_Q^2 - s_V^2)(s_Q^2 s_V^2 - 4 D_E)$. In particular, whenever $\operatorname{Nm}_{K/\mathbb Q}(s_Q^2 s_V^2 - 4 D_E) \ne 0$, $s_U$ is invertible at every geometric character with*
   $$
   \frac{1}{s_U} = \frac{s_V b_Q + s_Q b_V}{s_Q^2 s_V^2 - 4 D_E}.
   $$

*Proof.* (1) From $x - D_E / x = s^2$, $(x + D_E / x)^2 = (x - D_E / x)^2 + 4 D_E = s^4 + 4 D_E$. The duplication formula on $y^2 = x^3 - D_E x$ gives $x([2] Q) = ((3 x^2 - D_E)^2 - 8 x(x^3 - D_E x))/(4 y^2) = (x^2 + D_E)^2 / (4 x^2 s^2) = (s^4 + 4 D_E)/(4 s^2)$, nonzero because $s^4 + 4 D_E > 0$ at both real embeddings.
(2) Negating $V = (x_V, s_V x_V)$ gives $-V = (x_V, -s_V x_V)$, replacing $s_V \mapsto -s_V$ while preserving $b_V = 2 x_V - s_V^2$. Applying the shortened difference formulas of [`quotient_guard_20_21_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e5f487d52362004a8e08d50c88d489b663c5bc78/papers/pole_parameters/quotient_guard_20_21_20261207/README.md) §1 to $Q - (-V) = Q + V$ yields $x(U), f(U), s_U$, and direct expansion of $s_V^2(s_Q^4 + 4 D_E) - s_Q^2(s_V^4 + 4 D_E) = (s_Q^2 - s_V^2)(s_Q^2 s_V^2 - 4 D_E)$ yields $1/s_U$. $\blacksquare$

Define the degree-$38$ base point guard $G_{\mathrm{pt}} \in R$:
$$
G_{\mathrm{pt}} := \operatorname{Nm}_{K/\mathbb Q}\bigl(s_H^2 - s_{P_{\mathrm{gen}}}^2\bigr) \cdot \prod_{i \in \{n, m, z\}} \Bigl(\operatorname{Nm}_{K/\mathbb Q}(s_{Q_i}) \, \operatorname{Nm}_{K/\mathbb Q}\bigl(s_{Q_i}^2 - s_{V_i}^2\bigr)\Bigr) \cdot \prod_{i \in \{n, m\}} \operatorname{Nm}_{K/\mathbb Q}\bigl(s_{Q_i}^2 s_{V_i}^2 - 4 D_E\bigr).
$$

---

## 2. Base-Ring Slope Shifts, Unrationalized $K$-Denominator Clearing, and Degree Ledger

### 2.1 Stage B: Pure base-ring shifts and cover roots

Rationalizing $1/s_{Q_i}^2 = \overline{s_{Q_i}}^2 / \delta_i$ over $\delta_i := \operatorname{Nm}_{K/\mathbb Q}(s_{Q_i})^2 \in R$ ($\deg \delta_i = 4$) and setting $\delta_{\mathrm{agg}} := \delta_n \delta_m \delta_z \in R$ ($\deg \delta_{\mathrm{agg}} = 12$) expresses the doubled-point abscissa sum directly in $R[\sqrt2]$:
$$
W_K := x\bigl([2] Q_n\bigr) + x\bigl([2] Q_m\bigr) + x\bigl([2] Q_z\bigr) = S_0 + \sqrt2 S_1 = \frac{N_{S_0} + \sqrt2 N_{S_1}}{4 \delta_{\mathrm{agg}}}, \qquad N_{S_0}, N_{S_1} \in R, \quad \deg N_{S_0}, \deg N_{S_1} = 14.
$$
With $G(t) = \prod_{b \in \{-77, 23, 21, -75, 51, 77\}} (32 t - b)$ ($\deg_t G = 6$):
- **In $F_{20, N}$:** Put $A = S_0 / 2 = N_{S_0} / (8 \delta_{\mathrm{agg}})$ and $t_1 = t_0 + 16 + D + A^2 = N_{t_1} / D_{t_1}$ with $D_{t_1} = 64 F_6 \delta_{\mathrm{agg}}^2 \in R_{20}$ ($\deg D_{t_1} = 30$) and $N_{t_1} \in R_{20}$ ($\deg N_{t_1} = 36$). Then $\widetilde G_1 := D_{t_1}^6 G(t_1) \in R_{20}$ is already a **base polynomial** of degree $\deg \widetilde G_1 = 6 \cdot 36 = \mathbf{216}$. Adjoin $\xi_0^2 = w F_6 G(t_0) \in R_{20}$ ($\deg = 13$, $w(\xi_0) = 7$, envelope degree $8$) and $\xi_1^2 = (w - 1) F_6 \widetilde G_1 \in R_{20}$ ($\deg = 223$, $w(\xi_1) = 112$, envelope degree $112$), with $c_{\mathrm{raw}} = N_c / D_c$ of degrees $(3, 2)$, $u_{\mathrm{mask}} = d_0 + d_1 = N_u / D_u$ of weights $(113, 92)$, $c_o = N_{c_o} / D_{c_o}$ of weights $(21, 20)$, $c_s = N_{c_s} / D_{c_s}$ of weights $(455, 454)$, and scalar guard
  $$
  g_{20} := G_{\mathrm{pt}} \cdot w(w - 1)(16 w - 9)(16 w - 25) \cdot (D_c + N_c F_6) \cdot G(t_0) \cdot \widetilde G_1 \in R_{20}, \qquad \deg g_{20} = 38 + 4 + 11 + 6 + 216 = \mathbf{275}.
  $$
- **In $F_{21}$ ($N = 0$):** Put $t_1 = t_0 + 32 + D + S_0^2 = N_{t_1} / D_{t_1}$ and $t_2 = t_1 + 32 + S_1^2 = N_{t_2} / D_{t_1}$ with $D_{t_1} = 16 F_6 \delta_{\mathrm{agg}}^2 \in R_{21}$ ($\deg D_{t_1} = 30$) and $N_{t_1}, N_{t_2} \in R_{21}$ ($\deg = 36$), so $\widetilde G_1 := D_{t_1}^6 G(t_1) \in R_{21}$ and $\widetilde G_2 := D_{t_1}^6 G(t_2) \in R_{21}$ both have base degree $\mathbf{216}$. Adjoin $\xi_0^2 = z_{\mathrm{cov}} F_6 G(t_0)$ ($\deg = 13$, $w(\xi_0) = 7$, envelope degree $8$), $\xi_1^2 = (z_{\mathrm{cov}} - 1) F_6 \widetilde G_1$ ($\deg = 223$, $w(\xi_1) = 112$, envelope degree $112$), $\xi_v^2 = 16 z_{\mathrm{cov}}(z_{\mathrm{cov}} - 1)(16 z_{\mathrm{cov}} - 25) Z_{\mathrm{cov}}$ ($\deg = 4$, $w(\xi_v) = 2$, envelope degree $2$), and $\xi_2^2 = (Z_{\mathrm{cov}} - 1) F_6 \widetilde G_2$ ($\deg = 223$, $w(\xi_2) = 112$, envelope degree $112$), with $c_{\mathrm{raw}} = N_c / D_c$ of degrees $(7, 6)$, $u_{\mathrm{mask}} = d_0 + d_1 + d_2 = N_u / D_u$ of weights $(114, 93)$, $c_o = N_{c_o} / D_{c_o}$ of weights $(33, 32)$, $c_s = N_{c_s} / D_{c_s}$ of weights $(463, 462)$, and scalar guard
  $$
  g_{21} := G_{\mathrm{pt}} \cdot z_{\mathrm{cov}}(z_{\mathrm{cov}} - 1)(16 z_{\mathrm{cov}} - 24)(16 z_{\mathrm{cov}} - 25) Z_{\mathrm{cov}}(Z_{\mathrm{cov}} - 1)(16 Z_{\mathrm{cov}} - 25) \cdot N_{S_{\mathrm{corr}}} \cdot (D_c + N_c F_6) \cdot G(t_0) \cdot \widetilde G_1 \cdot \widetilde G_2 \in R_{21},
  $$
  of degree $\deg g_{21} = 38 + 7 + 2 + 19 + 6 + 216 + 216 = \mathbf{504}$.

### 2.2 Stage C: Unrationalized $K$-denominator clearing and terminal degree bounds

Write $\delta_{H,\pm} = s_H \pm s_{P_{\mathrm{gen}}}$ ($\deg 1$), $\delta_H = s_H^2 - s_{P_{\mathrm{gen}}}^2$ ($\deg 2$), $\delta_{i,\pm} = s_{Q_i} \pm s_{V_i}$ ($\deg 1$), $d_i = s_{Q_i}^2 - s_{V_i}^2$ ($\deg 2$), $\mu_i = s_{Q_i}^2 s_{V_i}^2 - 4 D_E$ ($\deg 4$, $i \in \{n, m\}$), and $q_i = s_{Q_i}^4 + 4 D_E$ ($\deg 4$, $i \in \{z, m\}$) in $R[\sqrt2]$. In $\mathcal A_{\mathrm{pts}}[\sqrt2]$, the quantities of Lemma 1.1 have (numerator weight, $R[\sqrt2]$-denominator) pairs:
- $S_H = s_H$: $(1, 1)$ [weight $(1, 0)$]; $f = f(H)$ and $B_i = \overline{f(V_i)}$: weight $(2, 0)$;
- $T_H = S_{H - P_{\mathrm{gen}}}$: $(2, 2)$ over $\delta_H$; $B_0 = \overline{f(H - P_{\mathrm{gen}})}$: $(2, 2)$ over $\overline{\delta_{H,+}}^2$;
- $A_i = f(U_i)$: $(4, 2)$ over $\delta_{i,-}^2$; $s_{U_i}$: $(3, 2)$ over $d_i$; $1/s_{U_i}$: $(3, 4)$ over $\mu_i$ ($i \in \{n, m\}$);
- $E_i = S_H \overline{s_{V_i}} - \overline{T_H} s_{U_i}$: $(6, 4)$ over $\overline{\delta_H} d_i$; $N_{\mathrm{in}} = \gamma_{\mathrm{tag}} s_{U_n} - 4 S_H$: $(11, 2)$ over $d_n$ ($\gamma_{\mathrm{tag}} \in \{\gamma_{\mathrm{gen}}, \gamma_*\}$);
- $L_{\mathrm{Pell}} = s_{U_z} + 2 S_H + 2 S_H s_{U_z} (1/s_{U_m})$: $(7, 6)$ over $d_z \mu_m$; $G_{\mathrm{Pell}} = 4 S_H^2 (1/s_{U_n})$: $(5, 4)$ over $\mu_n$;
- $H_* = L_{\mathrm{Pell}}^2 - s_{U_z}^2 + 4 S_H^2 - 4 G_{\mathrm{Pell}} L_{\mathrm{Pell}}$: $(18, 16)$ over $d_z^2 \mu_m^2 \mu_n$.

Clear the three factors of $O(c_o)$ in $\mathcal A_{\mathrm{stage\,B}}[\sqrt2]$ over
- $L_{O,1} = D_{c_o}^7 \overline{\delta_H}^4 \delta_{n,-}^8 \delta_{n,+}^4 d_m^4$ (weight $7 w(D_{c_o}) + 28$, numerator excess $15$),
- $L_{O,2} = D_{c_o}^7 d_z^8 \mu_m^8 \mu_n^4 \overline{\delta_{H,-}}^4 \overline{\delta_{H,+}}^8$ (weight $7 w(D_{c_o}) + 76$, numerator excess $15$),
- $L_{O,3} = D_{c_o}^7 \delta_{z,-}^8 d_n^4 \delta_{m,-}^4$ (weight $7 w(D_{c_o}) + 20$, numerator excess $43$),

giving $O(c_o) = N_O / L_O$ of weights $(w(N_O), w(L_O)) = (21 w(D_{c_o}) + 197,\, 21 w(D_{c_o}) + 124)$, i.e. $(617, 544)$ in $F_{20, N}$ and $(869, 796)$ in $F_{21}$.

For the scalar factor $S(c_s) = 1 + c_s^2 f_{\mathrm{sc}}^2 + c_s V^2 + c_s^3 T_*^2$, evaluate $Z_r$ and $T_*$ at $[2] Q_z$ and $[2] Q_m$:
- **In $F_{20, N}$:** $f_{\mathrm{sc}} = 193^{-N} f(H)$, $Z_r = x(H) f([2] Q_z)$ (weights $(4, 4)$ over $q_z$), $V = 193^{-2 N} D^4 Z_r$ (weights $(52, 28)$ over $F_6^4 q_z$), $T_* = x([2] Q_z) f([2] Q_m)$ (weights $(6, 6)$ over $s_{Q_z}^2 q_m$).
- **In $F_{21}$ ($N = 0$):** $f_{\mathrm{sc}} = Q_0^{-10} f(H)$, $V = Q_0^{-20} D^4 x(H) f([2] Q_z)$, $T_* = Q_0^{-12} x([2] Q_z) f([2] Q_m)$.

Clearing $S(c_s) = N_S / L_S$ over $L_S := D_{c_s}^3 F_6^8 q_z^2 s_{Q_z}^4 q_m^2$ gives $(w(N_S), w(L_S)) = (3 w(D_{c_s}) + 117,\, 3 w(D_{c_s}) + 68)$, i.e. $(1{,}479, 1{,}430)$ in $F_{20, N}$ and $(1{,}503, 1{,}454)$ in $F_{21}$. Hence $\Psi = N_\Psi / L_\Psi$ has weights $(w(N_\Psi), w(L_\Psi)) = (2{,}096, 1{,}974)$ in $F_{20, N}$ and $(2{,}372, 2{,}250)$ in $F_{21}$.

Define $J := \operatorname{Nm}_{K/\mathbb Q}(N_\Psi) + \operatorname{Nm}_{K/\mathbb Q}(L_\Psi) \in \mathcal A_{\mathrm{stage\,B}}$ and $K_0 := D_c J + N_c \operatorname{Tr}_{K/\mathbb Q}(N_\Psi \overline{L_\Psi}) \in \mathcal A_{\mathrm{stage\,B}}$, and adjoin the terminal root $q_{\mathrm{term}}^2 = \mathcal R := (K_0^2 - 7 N_c D_c J^2)(D_c^2 v_{\mathrm{pole}}^4 - 49 N_c^2)(D_c^2 s_{\mathrm{pole}}^4 - 49 N_c^2)$. Because $\operatorname{Tr}_{K/\mathbb Q}$ is $\mathcal A_{\mathrm{stage\,B}}$-linear and $L_\Psi \overline{L_\Psi} = \operatorname{Nm}_{K/\mathbb Q}(L_\Psi) \in \mathcal A_{\mathrm{stage\,B}}$, at every rational character $\phi : \mathcal A_{\mathrm{stage\,B}} \to \mathbb Q$ with $g \ne 0$ we have $\phi(\operatorname{Nm}_{K/\mathbb Q}(L_\Psi)) = \operatorname{Nm}_{K/\mathbb Q}(\phi_K(L_\Psi)) \in \mathbb Q^\times$ (every factor of $L_\Psi$ is nonzero in $K^\times$ by Lemma 1.1(1) and $G_{\mathrm{pt}}, g \ne 0$), so $\bigl(\operatorname{Nm}_{K/\mathbb Q}(\phi_K(L_\Psi))\bigr)^2 \in (\mathbb Q^\times)^2$ factors out of $\phi(\mathcal R)$ without altering the square condition or $t_{\mathrm{gate}} = \phi(K_0)/(\phi(D_c)\phi(J))$.

- **In $F_{20, N}$:** $w(\mathcal R) \le 4 \cdot 2{,}096 + 3 + 2 + 2 \cdot 8 = \mathbf{8{,}405}$, terminal envelope degree $2 \lceil 8{,}405 / 4 \rceil = 4{,}204$, non-terminal envelope sum $42 + 8 + 112 = 162$, $w(\Omega) \le \mathbf{4{,}366}$, and $\deg g_{20} = \mathbf{275}$, giving
  $$
  \deg F_{20, N} \le 131{,}072 \cdot (1 + 275 + 4{,}366) = \mathbf{608{,}436{,}224} < 2^{30}.
  $$
- **In $F_{21}$ ($N = 0$):** $w(\mathcal R) \le 4 \cdot 2{,}372 + 7 + 6 + 2 \cdot 16 = \mathbf{9{,}533}$, terminal envelope degree $2 \lceil 9{,}533 / 4 \rceil = 4{,}768$, non-terminal envelope sum $42 + 8 + 112 + 2 + 112 = 276$, $w(\Omega) \le \mathbf{5{,}044}$, and $\deg g_{21} = \mathbf{504}$, giving
  $$
  \deg F_{21} \le 524{,}288 \cdot (1 + 504 + 5{,}044) = \mathbf{2{,}909{,}274{,}112} < 2^{32}.
  $$

---

## 3. Soundness, Corrected $\Gamma_+$ Two-Anchor $N = 0$ Endpoint, and Completeness

### 3.1 Soundness and corrected fixed exclusion set $\Gamma_+$

On any rational zero of $F_{20, N}$ (resp. $F_{21}$), $g \ne 0$ and $\mathcal A$ admits a rational character $\phi : \mathcal A \to \mathbb Q$. By Lemma 1.1, the seven base points $H, Q_i, V_i$ and three sums $U_i = Q_i + V_i$ lie in $E(K) \setminus \{\mathcal O, (0, 0)\}$ with $U_i - V_i = Q_i$ and $Q_i \notin E[2](K)$ (as $\operatorname{Nm}(s_{Q_i}) \ne 0$). Writing $Q_i = [m_i] R_0 + T_i$ ($m_i \in \mathbb Z \setminus \{0\}$, $T_i \in E[2](K)$), we have $[2] Q_i = [2 m_i] R_0 = [m_i] P_{\mathrm{gen}} \in 2 E(K) \setminus \{\mathcal O\}$ directly. Set $n = 2 m_n \in 2\mathbb Z$, $z = m_z \in \mathbb Z \setminus \{0\}$, $t = m_m + m_z \in \mathbb Z$, and $B = \max(1, |n|, |t|, |z|)$.

Adopt the corrected fixed exclusion set from the lead audit [`carbon_two_anchor_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/3ac8d8ba2fb3a713de1f138de42d3af75b4e22b1/docs/audits/carbon_two_anchor_20261207/README.md) §2:
$$
\Gamma_+ := \{2, 3, 5, 7, 11, 13, 17, 19, 23, 37, 41, 89, 173, 193, 337, 2399\},
$$
letting $M$ and $M_i$ denote the exterior odd scalar radical of $r(X)$ and exterior odd contact radicals of $G(t_i)$ outside $\Gamma_+$. Since $\{2, 13, 89, 193, 337\} \subset \Gamma_+$, both $M$ and $M_i$ are coprime to $2{,}314 Q_0 = \operatorname{lcm}(26, 89) \cdot 193 \cdot 337$. At every consumed scalar prime $p \in \{193, 337\} \cup \operatorname{supp}(M)$, note $v_p(c_s) \le -\delta < 0$ is odd and $[2] Q_z = [z] P_{\mathrm{gen}}$, $[2] Q_m = [m_m] P_{\mathrm{gen}}$ already lie in $\mathbb Z P_{\mathrm{gen}}$ without $2$-torsion, giving:
- in $F_{20, N}$: $26 \cdot 193^{3 N / 2 + 3} M^3 \mid z, t, \Delta$ and $n \equiv 1 \pmod{193 M}$ on $\Delta = 0$, closing for sufficiently large even $N$ by the rational-trace height bound on $S_0 = \frac12\operatorname{Tr}(W_K)$;
- in $F_{21}$ ($N = 0$): $P_{\mathrm{two}} := Q_0^{18} > 2^{287}$, $A_0 := 2{,}314 P_{\mathrm{two}}$, $B_0 := \frac{Q_0^7 + 1}{2} A_0$, $A_0 M^3 \mid z, t, \Delta$, $Q_0^7 A_0 M^3 \mid m_m \ne 0$, $B \ge B_0 M^3$, $A_0 M_i^4 \mid M \Delta$, and $M_i^2 \mid M I_*$ on $\Delta = 0$.

For the effective abscissa-sum height bound in $F_{21}$, applying [`effective_torsion_sums_20261117_v62.tex`](../../effective_sums/effective_torsion_sums_20261117_v62.tex) Theorem 1.1 with $r = 3$ and $P = P_{\mathrm{gen}}$ ($\hat h(P_{\mathrm{gen}}) \ge 1/2$, $h(x([m_i] P_{\mathrm{gen}})) \ge m_i^2 - 3$, $A_3 = 8$, $B_3 = \log 12$, $R_K = 0$) to $Z_{\mathrm{agg}} := 1 + 3 d_E + W_K$ gives $B^2 \le 4 \max_i m_i^2 < 8 h(Z_{\mathrm{agg}}) + 88 < 32 h(Z_{\mathrm{agg}}) + 672$. With $K_{\mathrm{sc}} = 19 \cdot 23 \cdot 89 \cdot 173 < e^{16}$, $h(F_6), h(\gamma_*) < 2^{270} M(1 + \log M)$, $L_{\Gamma_+} = \prod_{p \in \Gamma_+} p < e^{56}$, and $A_{\mathrm{ord}} < 2^{316}$ ($288 A_{\mathrm{ord}} < e^{226}$), the exact rational inequalities $B_0^{256} > (288 A_{\mathrm{ord}})^{128} (10 B_0^3 / A_0)^{65}$ and $77(P_{\mathrm{two}} - 1) > 300 + \frac{65}{63}(1 + 2^{270})$ certified in [`check.py`](check.py) exclude $\Delta \ne 0$ and $I_* \ne 0$, proving $X \in \mathbb Z$.

### 3.2 Ordered integer-witness completeness

For $X \in \mathbb Z$, fix the preliminary reference $H_0 = [h_0] P_{\mathrm{gen}}$ ($a_H \ge 6$ at $193$ and $337$ in $F_{21}$, and deep at $2, 3, 5, 7$ and $\operatorname{supp}(F_6)$), set $Q_n = [n/4] P_{\mathrm{gen}}$, and choose a deeply divisible even Pell exponent so $Q_m = [m/2] P_{\mathrm{gen}}$ and $Q_z = [z/2] P_{\mathrm{gen}}$ have $14 \cdot 2{,}314 \cdot Q_0^{20} \mid m, z$ and deep formal valuation at $\operatorname{supp}(F_6)$. Then $[2] Q_n = [n/2] P_{\mathrm{gen}}$, $[2] Q_m = [m] P_{\mathrm{gen}}$, and $[2] Q_z = [z] P_{\mathrm{gen}}$ fix $S_0, S_1, t_1[, t_2]$ before ordinary prime selection, with $[2] Q_m$ an integer multiple of $[14] P_{\mathrm{gen}}$ having unequal $7$-adic formal depths ($1 + v_7(m/14)$ and $2 + v_7(m/14)$) so $v_7(S_0^2) = v_7(S_1^2) = v_7(S_0^2 + S_1^2) < 0$. Choose $t_0 > 3$ via the Gaussian prime supplier (since $t_2 > t_1 > t_0 > 3$ in $\mathbb Q$, the base polynomials $G(t_0), \widetilde G_1[, \widetilde G_2]$ are immediately positive), refine $H = [h] P_{\mathrm{gen}}$ ($|h| \ge 2$) at synchronized depth $d \ge 1$ at the designated slots of the selected primes (including any primes in $\Gamma_+$ omitted from $M, M_i$, which are handled in the fixed-place preparation), and set $V_n = [(n/4)(h - 1)] P_{\mathrm{gen}}$, $V_m = [(m/2)(h - 1)] P_{\mathrm{gen}}$, $V_z = [(z/2)(h - 1)] P_{\mathrm{gen}}$, so $U_i = Q_i + V_i = [\text{idx}(Q_i) \cdot h] P_{\mathrm{gen}} \in 2 E(K) \setminus \{\mathcal O\}$ and $G_{\mathrm{pt}} \ne 0$. Cover approximation, the BB square-denominator lift, and $U_{\mathrm{enc}} = 1/(g \phi(\Omega))$ conclude verbatim as in [`low_degree_unrestricted20_21_20261207`](../low_degree_unrestricted20_21_20261207/README.md) §4.3.

---

## 4. Verification

From the repository root, using only the Python 3 standard library:

```bash
python3 -B papers/pole_parameters/direct_duplication_unrestricted20_21_20261207/check.py
```
