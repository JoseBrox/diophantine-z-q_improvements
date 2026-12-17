# Degree-Six Scalar Specialization and Symmetric Two-Anchor `(193, 337)` Reduction for the 20/21-Variable Unrestricted Families

Date: 2026-12-07. Unconditional relative to the retained arithmetic inputs of [`low_degree_unrestricted20_21_20261207`](../low_degree_unrestricted20_21_20261207/README.md) (no `abc`, `OM`, or `WM`).

## Provenance and Summary

This note combines Carbon's 20-variable general and 21-variable specified low-degree unrestricted constructions ([`low_degree_unrestricted20_21_20261207`](../low_degree_unrestricted20_21_20261207/README.md)) and the lead review's rank-64 product-sign quotient norm guard and shortened difference formulas ([`quotient_guard_20_21_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e5f487d52362004a8e08d50c88d489b663c5bc78/papers/pole_parameters/quotient_guard_20_21_20261207/README.md), explicitly credited here) with two further improvements:

1. **Halving the input-scalar and comparison degrees ($\deg_X F : 12 \to 6$, $\deg_X \gamma : 16 \to 8$):** Replacing $B_X = 1 + X^2$ by the $7$-adic pre-scaled quadratic specialization $Y(X) = 2401 + 105 \cdot 2^{20} (147 X)^2 = 2401 + 2{,}268{,}945 \cdot 2^{20} X^2$ (`one_conic_quartic129_20261206`) halves the $X$-degrees of $F(X)$ and $\gamma(X)$ while preserving positivity, all four local squareclasses at $2, 3, 5, 7$, integrality reflection across $\mathbb Q$, and the split-contact modular height specialization ([`split_contact_specialization_20261206`](../../contact_heights/split_contact_specialization_20261206/README.md)).
2. **Symmetric two-anchor `(193, 337)` $N = 0$ endpoint for $F_{21}$:** Because $F_6(X) = 2{,}731{,}722 \, r(X) = 2 \cdot 3 \cdot 7 \cdot 193 \cdot 337 \, r(X)$ already carries odd valuation $1 + 6 \min(0, v_p(X))$ at **both** primes $p_1 = 193$ and $p_2 = 337$, and both $193 \equiv 1 \pmod 8$ and $337 \equiv 1 \pmod 8$ split in $K = \mathbb Q(\sqrt2)$ with exact formal entry depth $1$ and coprime reduction orders $26$ and $89$ ($\operatorname{lcm}(26, 89) = 2{,}314$), balancing the fixed scalar shifts symmetrically across $Q_0 := 193 \cdot 337 = 65{,}041$ eliminates the auxiliary parameter $N = 20$ ($N = 0$) and cuts the maximum scalar tag exponent from $40$ to $20$.

| Family | Total variables (incl. $X, U_{\mathrm{enc}}$) | Encoding rank | Previous reviewed degree bound (`quotient_guard_20_21`) | **New degree upper bound** | Parameter regime |
|:--|--:|--:|--:|--:|:--|
| $F_{20, N}$ (general) | **20** | $2^{17} = 131{,}072$ | $3{,}209{,}428{,}992$ ($< 2^{32}$) | **$2{,}377{,}121{,}792$ ($< 2^{32}$, $-832{,}307{,}200$)** | Sufficient even $N$ ineffective |
| $F_{21}$ (specified) | **21** | $2^{19} = 524{,}288$ | $22{,}882{,}549{,}760$ ($< 2^{35}$, $N = 20$) | **$17{,}118{,}527{,}488$ ($< 2^{34}$, $-5{,}764{,}022{,}272$)** | **Fixed $N = 0$**, two-anchor $(193, 337)$ |

---

## 1. Degree-Six Scalar $F_6(X)$ and Degree-Eight Input Tags

Retain the coordinate ledgers ($20$ and $21$ total rational coordinates), curve $E : y^2 = x^3 - D_E x$ over $K = \mathbb Q(\sqrt2)$ ($D_E = (3 - \sqrt2)^2 = 11 - 6\sqrt2$, $P_{\mathrm{gen}} = 2(1 + \sqrt2, 2\sqrt2)$), reciprocal-slope point blocks, shortened difference identities
$$
x(Q) = \frac{b d + s^2 t^2 + 4 D_E}{2(s - t)^2}, \qquad f(Q) = \frac{b d - s^2 t^2 - 4 D_E}{2 D_E (s + t)^2}, \qquad S_Q = -\frac{t b + s d}{s^2 - t^2},
$$
and rank-64 product-sign quotient algebra $\mathcal C = \mathcal C_n \otimes \mathcal C_m \otimes \mathcal C_z$ from [`quotient_guard_20_21_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e5f487d52362004a8e08d50c88d489b663c5bc78/papers/pole_parameters/quotient_guard_20_21_20261207/README.md) §§1–2.

Set $Q_0 := 193 \cdot 337 = 65{,}041$ and define:
$$
Y(X) := 2401 + 2{,}268{,}945 \cdot 2^{20} X^2 = 2401 + 105 \cdot 2^{20} (147 X)^2 \in \mathbb Z[X] \quad (\deg_X Y = 2),
$$
$$
r(X) := Y(Y - 1)(32 Y + 343), \qquad F_6(X) := 2{,}731{,}722 \, r(X) = 2 \cdot 3 \cdot 7 \cdot Q_0 \, r(X) \in \mathbb Z[X] \quad (\deg_X F_6 = 6),
$$
$$
D := F_6 + \frac{1}{F_6}, \qquad g(X) := 1 - 2 X + 2 X^2,
$$
$$
\gamma_{\mathrm{gen}}(X) := 1 + \frac{Q_0 \, r(X) g(X)}{2^5 \cdot 3 \cdot 7^6} = 1 + \frac{337 \, F_6(X) g(X)}{159{,}859{,}578{,}816}, \qquad \gamma_*(X) := 1 + \frac{Q_0^7 \, r(X) g(X)}{2^5 \cdot 3 \cdot 7^6} = 1 + Q_0^6\bigl(\gamma_{\mathrm{gen}}(X) - 1\bigr).
$$
Both $2^5 \cdot 3 \cdot 7^6 \gamma_{\mathrm{gen}}(X)$ and $2^5 \cdot 3 \cdot 7^6 \gamma_*(X)$ lie in $\mathbb Z[X]$ of degree $8$. On all $X \in \mathbb Q$, $Y(X) \ge 2401$, $r(X) > 0$, $F_6(X) > 0$, $g(X) = (X - 1)^2 + X^2 > 0$, and $D > 2$.

**Lemma 1.1 (Local squareclasses, integrality reflection, and dual split anchors).**
1. *For every $X \in \mathbb Z$: $\gamma_{\mathrm{gen}}(X), \gamma_*(X) \in 4\mathbb Z_{>0}$ satisfy $7 \mid (\gamma_{\mathrm{gen}}(X) - 1)$, $7 \mid (\gamma_*(X) - 1)$, $Q_0 \mid (\gamma_{\mathrm{gen}}(X) - 1)$, and $Q_0^7 \mid (\gamma_*(X) - 1)$; moreover $F_6(X) \in \mathbb Q_p^{\times 2}$ for every $p \in \{2, 3, 5, 7\}$ ($v_2(F_6) = 6$ with $F_6 / 2^6 \equiv 1 \pmod 8$, $v_3(F_6) = 4$ with unit $1 \pmod 3$, $v_5(F_6) \in \{2, 4\}$ with unit $4 \pmod 5$, and $v_7(F_6) = 8$ with unit $4 \pmod 7$).*
2. *For every $X \in \mathbb Q \setminus \mathbb Z$: $\gamma_{\mathrm{gen}}(X) \notin \mathbb Z$ and $\gamma_*(X) \notin \mathbb Z$.*
3. *For every $X \in \mathbb Q$ and each $p \in \{193, 337\}$: $v_p(F_6(X)) = 1 + 6 \min(0, v_p(X))$ is strictly odd.*

*Proof.* (1) and (3): Direct evaluation across all residues modulo $32, 27, 25, 49, 193, 337$ (verified in [`check.py`](check.py)) confirms $r(X) \not\equiv 0 \pmod{193}$ and $r(X) \not\equiv 0 \pmod{337}$ for all $X \in \mathbb Z$, together with the stated local valuations and square units. On $X \in \mathbb Z$, $v_2(r) = v_2(Y - 1) = 5$ ($g$ odd, leaving $2^2 \mid (\gamma_{\mathrm{gen}} - 1)$), $v_3(r) = 3 \ge 1$, and $v_7(Y) = 4, v_7(32 Y + 343) = 3 \implies v_7(r) = 7 > 6$, so $7 \mid (\gamma_{\mathrm{gen}} - 1)$.
(2): Let $v_p(X) = -e \le -1$ ($e \ge 1$). Note $v_p(g) = -2 e$ for $p > 2$ and $1 - 2 e$ for $p = 2$.
- For $p \notin \{2, 3, 5, 7, 193, 337\}$: $v_p(Y) = -2 e$, $v_p(r) = -6 e$, $v_p(\gamma_{\mathrm{gen}} - 1) = v_p(\gamma_* - 1) = -8 e \le -8 < 0$.
- For $p \in \{193, 337\}$: $v_p(Y) = -2 e$, $v_p(r) = -6 e$, $v_p(\gamma_{\mathrm{gen}} - 1) = 1 - 8 e \le -7 < 0$, and $v_p(\gamma_* - 1) = 7 - 8 e \le -1 < 0$.
- For $p = 7$: at $e = 1$, $v_7(2{,}268{,}945 X^2) = 5 - 2 = 3$ and $Y / 343 \equiv 4 u^2 \pmod 7$ ($7 \nmid u$), so $32(Y / 343) + 1 \equiv 8 u^2 + 1 \in \{2, 3, 5\} \not\equiv 0 \pmod 7$, giving $v_7(r) = 3 + 0 + 3 = 6$ and $v_7(\gamma_* - 1) = 6 - 2 - 6 = -2 < 0$; at $e = 2$, $v_7(Y) = 1, v_7(r) = 2, v_7(\gamma_* - 1) = 2 - 4 - 6 = -8 < 0$; for $e \ge 3$, $v_7(Y) = 5 - 2 e \le -1$, $v_7(r) = 15 - 6 e$, $v_7(\gamma_* - 1) = 9 - 8 e \le -15 < 0$.
- For $p = 5$: $v_5(Y) = 1 - 2 e \le -1$, $v_5(r) = 3 - 6 e$, $v_5(\gamma_* - 1) = 3 - 8 e \le -5 < 0$.
- For $p = 3$: at $e = 1$, $v_3(2{,}268{,}945 X^2) = 1$ gives $Y \equiv 1 + 6 = 7 \pmod 9$, so $v_3(Y - 1) = v_3(32 Y + 343) = 1$, $v_3(r) = 2$, and $v_3(\gamma_* - 1) = 2 - 2 - 1 = -1 < 0$; for $e \ge 2$, $v_3(Y) = 3 - 2 e \le -1$, $v_3(r) = 9 - 6 e$, $v_3(\gamma_* - 1) = 8 - 8 e \le -8 < 0$.
- For $p = 2$: for $1 \le e \le 7$, $20 - 2 e \ge 6 \implies v_2(r) = v_2(Y - 1) = 5$ and $v_2(\gamma_* - 1) = 5 + (1 - 2 e) - 5 = 1 - 2 e \le -1 < 0$; for $e = 8, 9, 10$, $2{,}268{,}945 \equiv 1 \pmod 8$ gives $v_2(r) = 4, 2, 1$ and $v_2(\gamma_* - 1) = -16, -20, -23 < 0$; for $e \ge 11$, $v_2(Y) = 20 - 2 e \le -2$ and $v_2(32 Y + 343) \le 0$ give $v_2(r) \le 40 - 4 e$ and $v_2(\gamma_* - 1) \le 36 - 6 e \le -30 < 0$. $\blacksquare$

---

## 2. Exact Clearing and Degree Ledger

In Stage C, use $\gamma_{\mathrm{gen}}$ and
$$
f_{\mathrm{sc}} = 193^{-N} f(H), \qquad V = 193^{-2 N} D^4 Z_r, \qquad T_* = x(Q_z) f(Q_m)
$$
in the general 20-variable family $F_{20, N}$, and use $\gamma_*$ and the $N = 0$ balanced two-anchor scalar tags
$$
f_{\mathrm{sc}} = Q_0^{-10} f(H), \qquad V = Q_0^{-20} D^4 Z_r, \qquad T_* = Q_0^{-12} x(Q_z) f(Q_m) \qquad (Q_0 = 193 \cdot 337)
$$
in the specified 21-variable polynomial $F_{21}$. Following the exact common-denominator clearing schedule of [`quotient_guard_20_21_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e5f487d52362004a8e08d50c88d489b663c5bc78/papers/pole_parameters/quotient_guard_20_21_20261207/README.md) §3 with $\deg F_6 = 6$ and $\deg \gamma = 8$:

- **Shift denominators and rank-64 norm guards:** $\deg \delta_{\mathrm{agg}} = 12$, $w(N_{S_0}), w(N_{S_1}) \le 14$, so $\deg D_{t_1} = \deg(F_6 \delta_{\mathrm{agg}}^2) = 6 + 24 = \mathbf{30}$ (down from $36$) and $w(N_{t_i}) \le \max(30 + 1, 2 \cdot 6 + 24, 6 + 28) = \mathbf{36}$ (down from $48$). Hence $w(\widetilde G_i) \le 6 \cdot 36 = \mathbf{216}$ and $\deg \det_{\mathcal C}(M_{\widetilde G_i}) \le 64 \cdot 216 = \mathbf{13{,}824}$ (down from $18{,}432$).
- **Cover roots and masks:** $w(\xi_0^2) = 1 + 6 + 6 = 13$ ($w(\xi_0) = 7$, envelope degree $8$); $w(\xi_1^2) = 1 + 6 + 216 = 223$ ($w(\xi_1) = 112$, envelope degree $112$, and identically for $\xi_2$ in $F_{21}$, with $w(\xi_v) = 2$, envelope degree $2$). Thus $(w(N_u), \deg D_u)$ drops to $(113, 92)$ in $F_{20, N}$ and $(114, 93)$ in $F_{21}$. With $(N_c, D_c)$ of weights $(3, 2)$ or $(7, 6)$, $c_o$ has weights $(21, 20)$ or $(33, 32)$, and $c_s$ has weights $(455, 454)$ or $(463, 462)$ (down from $(611, 610)$ and $(619, 618)$).
- **Ordinary and scalar factors:** $w(N_{\mathrm{in}}) = 8 + 1 = 9$ (down from $17$), reducing the third ordinary factor's numerator excess from $75$ to $\max(13, 7 + 4 \cdot 9) = \mathbf{43}$ and giving $(w(N_O), w(D_O)) = (557, 484)$ or $(809, 736)$. Since $D = (F_6^2 + 1)/F_6$ has weights $(12, 6)$, $V$ has weights $(56, 28)$ (down from $(104, 52)$), reducing the scalar numerator excess from $105$ to $\mathbf{57}$ and giving $(w(N_S), w(D_S)) = (1{,}491, 1{,}434)$ or $(1{,}515, 1{,}458)$.
- **Terminal root, separator, and determinant degree:**
  - In $F_{20, N}$: $(w(N_\Psi), w(L_\Psi)) = (2{,}048, 1{,}918)$, $w(\mathcal R) \le \mathbf{8{,}213}$, terminal envelope degree $2 \lceil 8{,}213 / 4 \rceil = 4{,}108$, non-terminal envelope sum $42 + 8 + 112 = 162$, $w(\Omega) \le \mathbf{4{,}270}$, and $\deg g_{20} \le 20 + 4 + 11 + 6 + 13{,}824 = \mathbf{13{,}865}$, yielding
    $$
    \deg F_{20, N} \le 131{,}072 \cdot (1 + 13{,}865 + 4{,}270) = \mathbf{2{,}377{,}121{,}792} < 2^{32}.
    $$
  - In $F_{21}$ ($N = 0$): $(w(N_\Psi), w(L_\Psi)) = (2{,}324, 2{,}194)$, $w(\mathcal R) \le \mathbf{9{,}341}$, terminal envelope degree $2 \lceil 9{,}341 / 4 \rceil = 4{,}672$, non-terminal envelope sum $42 + 8 + 112 + 2 + 112 = 276$, $w(\Omega) \le \mathbf{4{,}948}$, and $\deg g_{21} \le 20 + 7 + 2 + 19 + 6 + 2 \cdot 13{,}824 = \mathbf{27{,}702}$, yielding
    $$
    \deg F_{21} \le 524{,}288 \cdot (1 + 27{,}702 + 4{,}948) = \mathbf{17{,}118{,}527{,}488} < 2^{34}.
    $$

---

## 3. Certified $N = 0$ Two-Anchor `(193, 337)` Endpoint for $F_{21}$

Put $\Gamma_{\mathrm{ord}} = \{2, 3, 5, 7, 11, 13, 17, 19, 23, 37, 41, 193, 337, 2399\}$, and let $M$ be the squarefree product of primes outside $\Gamma_{\mathrm{ord}}$ dividing $r(X)$ to odd order ($\gamma_* \equiv 1 \pmod M$).

1. **Dual split-anchor extraction at $193$ and $337$.**
   - At $p_1 = 193$ ($\sqrt2 \equiv 2175, 35074 \pmod{193^2}$), $P_{\mathrm{gen}}$ has exact reduction order $26$ and $[26] P_{\mathrm{gen}}$ enters the formal group at exact depth $1$ in both slots.
   - At $p_2 = 337$ ($\sqrt2 \equiv 4355, 109214 \pmod{337^2}$), $P_{\mathrm{gen}}$ has exact reduction order $89$ and $[89] P_{\mathrm{gen}}$ enters the formal group at exact depth $1$ in both slots ($x([88] P_{\mathrm{gen}}) - x(P_{\mathrm{gen}}) \equiv 36396, 30330 \not\equiv 0 \pmod{337^2}$, verified in [`check.py`](check.py)).
   - For $p \in \{193, 337\}$, Lemma 1.1(3) gives odd $v_p(F_6(X))$, forcing $v_p(c_{\mathrm{raw}}) = v_p(c_s) = -\delta < 0$ odd and a slot $\mathfrak p \mid p$ with $v_{\mathfrak p}(f_{\mathrm{sc}}), v_{\mathfrak p}(V), v_{\mathfrak p}(T_*) \ge 2$:
     $$
     2 a_H - 10 \ge 2 \implies a_H \ge 6, \qquad 2(a_z - a_H) - 20 - 4 \ge 2 \implies a_z - a_H \ge 13 \implies a_z \ge 19,
     $$
     $$
     2(a_m - a_z) - 12 \ge 2 \implies a_m - a_z \ge 7.
     $$
     Doubling away $2$-torsion gives $26 \mid m_z, m_m$, $v_{193}(z) \ge 18$, $v_{193}(m_m / z) \ge 7$, and simultaneously $89 \mid m_z, m_m$, $v_{337}(z) \ge 18$, $v_{337}(m_m / z) \ge 7$. Since $\gcd(26, 89) = 1$, putting $P_{\mathrm{two}} := Q_0^{18} = 65{,}041^{18} > 2^{287}$, $A_0 := 2{,}314 P_{\mathrm{two}}$, and $B_0 := \frac{Q_0^7 + 1}{2} A_0$, we obtain
     $$
     A_0 M^3 \mid z, t, \Delta, \qquad Q_0^7 A_0 M^3 \mid m_m \ne 0, \qquad B \ge B_0 M^3.
     $$

2. **Scalar height, $\Delta \ne 0$ exclusion, and Pell descent.**
   - *Scalar height:* For $X = 0 \in \mathbb Z$ soundness holds tautologically; for $X \ne 0$, setting $x_{\mathrm{sc}} = 21^2 X^2 / 7 = 63 X^2 \in \mathbb Q_{>0}$ in [`split_contact_specialization_20261206`](../../contact_heights/split_contact_specialization_20261206/README.md) ($S_{\mathrm{sc}} = \{2, 3, 5, 7, 11, 13, 17, 37, 41, 2399\}$, $B_{S_{\mathrm{sc}}} > 2^{40}$) gives $M_{S_{\mathrm{sc}}}(Y) \le (19 \cdot 23) M = 437 M < B_{S_{\mathrm{sc}}} M$ (as neither $193$ nor $337$ divides $M_{S_{\mathrm{sc}}}(Y)$ by Lemma 1.1(3)), whence
     $$
     h(Y) < 2^{237} \cdot 437 M (2 + \log M) \le 874 \cdot 2^{237} M(1 + \log M),
     $$
     $$
     h(F_6) \le 3 h(Y) + 25 < 2^{250} M(1 + \log M), \qquad h(\gamma_*) \le 4 h(Y) + 200 < C_* M(1 + \log M)
     $$
     with $C_* := 8 \cdot 2^{237} \cdot 437 + 200$. In particular $32 h(F_6) + 1200 < 2^{256} M^2 < \frac12 B_0^2 M^6 \le \frac12 B^2$.
   - *Ordinary contact bound and $\Delta \ne 0$:* With $L_{\Gamma} = \prod_{p \in \Gamma_{\mathrm{ord}}} p < e^{46} < e^{48}$, $h(t_i) < A_{\mathrm{ord}} M_i^{65/32}$ ($A_{\mathrm{ord}} < 2^{287}$, $288 A_{\mathrm{ord}} < 2^{296} < e^{206}$), and the exact rational inequality $B_0^{256} > (288 A_{\mathrm{ord}})^{128} (10 B_0^3 / A_0)^{65}$ certified in [`check.py`](check.py) forces $\Delta = 0$.
   - *Exclusion of $I_* \ne 0$:* With $\Delta = 0$, $v_p(z) \ge 18$ and $v_p(m_m / z) \ge 7$ at $p \in \{193, 337\}$ (and $v_p(z) \ge 3, v_p(m_m / z) \ge 1$ at $p \mid M$) yield $n \equiv 1 \pmod{Q_0^7 M}$, $a := |n| \ge Q_0^7 M - 1$, $a + \sqrt{a^2 - 1} > Q_0^7 M$, and $P_{\mathrm{two}} M^3 \mid j$ in $|z| = U_j(a)$. Since $Q_0 = 65{,}041 > e^{11}$ (as $(271829/100000)^{11} < 65{,}041$), $\log(Q_0^7) > 77$, so
     $$
     \log B \ge \log |z| > (P_{\mathrm{two}} M^3 - 1)(77 + \log M) \ge 77 (P_{\mathrm{two}} - 1) M(1 + \log M),
     $$
     which strictly exceeds $U_* M(1 + \log M)$ ($U_* := 300 + \frac{65}{63}(1 + C_*)$, verified in [`check.py`](check.py)), forcing $I_* = 0$ and $X \in \mathbb Z$.

3. **Ordered completeness.** Identical to [`low_degree_unrestricted20_21_20261207`](../low_degree_unrestricted20_21_20261207/README.md) §4 and [`quotient_guard_20_21_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e5f487d52362004a8e08d50c88d489b663c5bc78/papers/pole_parameters/quotient_guard_20_21_20261207/README.md) §4, preparing the preliminary reference $H_0$ at formal depth $a_H \ge 6$ at both $193$ and $337$ and choosing the even Pell multiple divisible by $14 \cdot 2{,}314 \cdot Q_0^{20}$ so $v_{\mathfrak p}(V) \ge 2$ and $v_{\mathfrak p}(T_*) \ge 2$ (using $v_p(n - 1) \ge 7$ at $p \in \{193, 337\}$ and $7 \mid n - 1$ at $p = 7$ by Lemma 1.1(1)).

---

## 4. Verification

From the repository root, using only the Python 3 standard library:

```bash
python3 -B papers/pole_parameters/degree6_two_anchor_unrestricted20_21_20261207/check.py
```
