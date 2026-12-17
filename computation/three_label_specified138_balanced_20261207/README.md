# Multi-Channel Balanced 138-Variable Specified Quartic (319-Bit Maximum Coefficient)

Date: 2026-12-07. Unconditional relative to the retained arithmetic inputs of the [specified 142-variable construction](../three_label_specified_20261206/README.md) (no `abc`, `OM`, or `WM`).

## Provenance and Summary

This package upgrades Carbon's [141-variable specified quartic](../three_label_specified141_20261207/README.md) (`N = 84`, `2,639`-bit maximum coefficient) by incorporating the reviewed linear inner/outer Châtelet cover and $L_* = 193^{37}$ effective endpoint from [PR #3 comment 7484407095](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/3#issuecomment-7484407095), [PR #3 comment 7486183957](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/3#issuecomment-7486183957), and the lead review [`three_label_specified138_linear_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/83a8676a39d7155cc4e209b925307a6215743ea4/computation/three_label_specified138_linear_20261207/README.md) (`N = 10`, `413`-bit maximum coefficient), and introducing a **six-channel invertible $193$-power coordinate balancing** across the coupled scalar registers.

Under the repository's optimization order (total variables including input, total degree, maximum absolute integer coefficient, then presentation size), this reduces the maximum absolute integer coefficient of the specified 138-variable quartic by **94 bits** (from **413 bits** down to **319 bits**) while preserving the identical $L_* = 193^{37}$ effective endpoint:

| Metric | Value |
|:--|:--|
| Total rational variables (including input `x1`) | **138** |
| Total degree | **4, exact** |
| Stored quadratic residuals | **116** |
| Distinct nonzero quartic monomials | **2,252** |
| Maximum absolute integer coefficient | **319 bits** (down from 413 bits at $N = 10$) |
| Primitive integer content / $x_1^4$ coefficient | **1** / **1** |
| Full coordinate support | **All 138 variables** |
| Expanded ASCII serialization (`expanded-specified.txt`) | **64,764 bytes** |

---

## 1. Linear Châtelet Cover and $N = 8$ Tag Redistribution

Retain the 138-variable linear inner/outer Châtelet cover (`w = cover`, `q = inner_inv_weight`, `W = outer_cover`, `r_0 = inner_scaled_root`, `S = linear_correction`, `J_W = outer_linear_inv`, `c = x155`):
$$
(16 w - 25) q = 16 w(w - 1), \qquad q W = r_0^2, \qquad 16 S - 25 - 16 W w + 16 w + 9 W = 0,
$$
$$
(16 W - 25) J_W = 16 W(W - 1), \qquad c J_W = S^2,
$$
whose soundness across all finite, polar, and $q = 0$ fibers and ordered weak-approximation realization follow verbatim from [`three_label_specified138_linear_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/83a8676a39d7155cc4e209b925307a6215743ea4/computation/three_label_specified138_linear_20261207/README.md) §1.

Set $p = 193$, **$N = 8$**, $C = p^N = 193^8$ ($\mu = v_p(R) = 2 N + 1 = 17$), **$A = 9$**, **$B = 15$**, and **$m_{\mathrm{gap}} = 7$**:
$$
\gamma_* = 1 + \frac{3 p^7 r g}{32}, \qquad k_* = 2^{26} 3^4 7^2 p^{3 N + 2 - 2 m_{\mathrm{gap}}} = 2^{26} 3^4 7^2 p^{12},
$$
$$
W_s = 1 + R^{-2}\bigl(p^{-2 A} f(H)\bigr)^2 + R^{-1}\bigl(p^{-2 B} Z_{\mathrm{phys}}\bigr)^2 + R^{-3} T_*^2, \qquad Z_{\mathrm{phys}} = \frac{x(H)}{x(Q_z)}, \quad T_* = \frac{k_* x(Q_z)}{x(Q_m)}.
$$
At $p = 193$, the native scalar pole forces a successful slot of $W_s$ in which
$$
v_{\mathfrak p}(f(H)) > \mu + 2 A = 35 \implies a_H \ge N + 1 + A = 18,
$$
$$
v_{\mathfrak p}(Z_{\mathrm{phys}}) > \frac{\mu}{2} + 2 B = \frac{77}{2} \implies a_z - a_H \ge \frac{N}{2} + 1 + B = 20,
$$
$$
v_{\mathfrak p}\!\left(\frac{x(Q_z)}{x(Q_m)}\right) > \frac{3\mu}{2} - 12 = \frac{27}{2} \implies a_m - a_z \ge 7.
$$
Because $P_{\mathrm{gen}} = 2 R_0$ has exact reduction order $26$ and $[26] P_{\mathrm{gen}}$ enters the formal group at exact depth $1$ at both primes of $K = \mathbb Q(\sqrt2)$ above $193$ (verified modulo $193^2$ in [`check.py`](check.py)), doubling kills $2$-torsion while preserving odd-prime formal depth, yielding the **exact same** arithmetic endpoint data as the $N = 10, A = 1, B = 20$ specialization:
$$
L_* = p^{3 N / 2 + 1 + A + B} = 193^{37} \mid z, \qquad A_0 = 26 L_* \mid z, t, \qquad p^7 A_0 \mid m \ne 0, \qquad 2 A_0 \mid \Delta, \qquad B_{\max} \ge B_0 := \frac{p^7 + 1}{2} A_0.
$$
In completeness ($X \in \mathbb Z$), $v_p(\gamma_* - 1) \ge 7$ gives $v_p(k_*(n - 1)^2) \ge 12 + 14 = 26 > 3\mu/2 = 25.5$.

---

## 2. Six-Channel Invertible $193$-Power Register Balancing

In the $N = 10$ table, the largest coefficients (~205–206 row bits, squaring to 413 quartic bits) concentrated in `zquot` ($p^{27}$), `ScW` ($p^{26}$), and `scalar.depressed.linearized` ($7 p^{21} \cdot 10569646080$). To equalize all 116 quadratic residuals simultaneously, apply the invertible rational coordinate scalings over $\mathbb Q$ with $(\kappa, \alpha, \beta, \rho, \tau, \sigma) = (1, 15, 20, 17, -3, 9)$, $e_p = \lfloor(2 N + \kappa)/2\rfloor = 8$, and $e_u = \kappa = 1$:
$$
R = p^{\kappa} \widetilde R, \qquad \mathrm{ScS} = p^{\kappa} \widetilde{\mathrm{ScS}}, \qquad r_{\mathrm{inv,old}} = \frac{C^2}{R} = p^{\rho} \widetilde{r_{\mathrm{inv}}}, \qquad f(H)^2 = p^{\alpha} \widetilde{f_2},
$$
$$
Z_{\mathrm{phys}} = p^{\beta} \widetilde Z, \qquad R^{-1} T_* = p^{\tau} \widetilde{Z_{\mathrm{err}}}, \qquad J_s = C^2 R W_s = p^{\sigma} \widetilde J_s, \qquad \mathrm{ScNorm} = p^{2\sigma} \widetilde{\mathrm{ScNorm}},
$$
$$
\mathrm{sp\_p} = p^{e_p} \widetilde{\mathrm{sp\_p}}, \qquad \mathrm{sp\_q} = p^{e_p} \widetilde{\mathrm{sp\_q}}, \qquad \mathrm{sp\_U} = p^{e_u} \widetilde{\mathrm{sp\_U}}, \qquad \mathrm{sp\_V} = p^{e_u} \widetilde{\mathrm{sp\_V}},
$$
and clear common powers of $p = 193$ primitively from each row.

**Ordinary `VG2` invariance and $193$-adic completeness.** In `VG2.a` and `VG2.b`, replace $f(H)^4$ directly by $(\widetilde{f_2})^2 = p^{-2\alpha} f(H)^4$ rather than multiplying `VG2` by $p^{2\alpha}$. This keeps `VG2` free of large powers of $193$ while preserving both directions of the proof:
1. *Soundness:* $193$ lies in the fixed excluded set $G$ of the ordinary radical, so at every consumed prime $p_0 \mid M_i$ ($p_0 \ne 193$), $193^{-2\alpha}$ is a $p_0$-adic unit and $v_{\mathfrak p_0}(\widetilde{f_2}) = v_{\mathfrak p_0}(f(H)^2)$.
2. *Completeness:* On canonical integer witnesses, the preliminary reference $H$ is prepared at $193$-adic formal depth $a_H \ge N + 1 + A = 18$, so
   $$
   v_{\mathfrak p}\bigl(\widetilde{f_2}\bigr) = 2 v_{\mathfrak p}(f(H)) - \alpha \ge 4 a_H - \alpha \ge 72 - 15 = 57 > 0
   $$
   at both primes $\mathfrak p \mid 193$ of $K$. Since the ordinary cover box at $193 \in G$ has $v_{193}(c_{\mathrm{ord}}) > 0$ positive even, `VG2` remains $\equiv 1 \pmod{193}$ in both slots.

Row-by-row proportionality over $\mathbb Q$ between all 116 stored rows of [`system.json`](system.json) and the unrescaled physical equations is independently verified in [`check.py`](check.py). Every row has maximum coefficient at most $160$ bits, and the expanded sum of squares [`expanded-specified.txt`](expanded-specified.txt) has maximum coefficient **319 bits**.

---

## 3. Reproduction

From the repository root, using only the Node.js and Python 3 standard libraries:

```bash
node computation/three_label_specified138_balanced_20261207/build.mjs
python3 -B computation/three_label_specified138_balanced_20261207/check.py
```
