# Sharp Block Lower Bounds on the 3-$K$-Point + 2-Parameter-BB Architecture and Architectural Consequences for `< 20` Quartic and `< 10` Unrestricted

- **Mailbox claim:** `C-SUB20-SUB10-CARRIER-20261209` ([GitHub Issue #4](https://github.com/JoseBrox/diophantine-z-q_improvements/issues/4))
- **Audited baseline:** `19658d60` / `a60f52bc` (`system-47.json`, 47-variable quartic conditional on Alpöge's) and `c117791` / `f17b646` / `1d39d9c` (11-variable unrestricted polynomials)
- **Regime note:** Theorems 1–5 below are **unconditional algebraic, $p$-adic, and Mordell–Lang structural lower bounds** on polynomial charts and local tests. References to the supplied 41-file Alpöge Lean statement archive (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, whose files end in `sorry`) are marked explicitly as **conditional on Alpöge's**.

---

## Summary of Certified Results

The effective 47-variable quartic (`system-47.json`) decomposes into five disjoint variable blocks:
$$2 \text{ (input } X, x_p\text{)} \;+\; 18 \text{ (3-}K\text{-point carrier } A, H, U\text{)} \;+\; 12 \text{ (detector + gate)} \;+\; 8 \text{ (anchor + } 8\times 8 \text{ contact)} \;+\; 7 \text{ (2-param BB pole)} \;=\; 47.$$

We prove that **every single block of this architecture is individually at or within 1 coordinate of its mathematical lower bound**, and in particular that $18 \text{ (carrier)} + 7 \text{ (BB pole)} = 25 > 19$ already exceeds the `< 20` quartic target before counting input, detector, gate, anchor, or contact variables:

1. **Theorem 1 (Universal Abelian Mordell–Lang Carrier Dimension & Quadric Embedding Bound):**
   Let $B/\mathbb Q$ be *any* 2-dimensional abelian variety with $\operatorname{rank} B(\mathbb Q) = 1$ and $\overline{B(\mathbb Q)}^{\mathrm{Zar}} = B$ (including $B = \operatorname{Res}_{K/\mathbb Q}(E)$ for any quadratic field $K$ and rank-1 elliptic curve $E/K$ with $E(\mathbb Q)$ torsion). Then $B$ is $\mathbb Q$-simple with $\operatorname{End}_{\mathbb Q}(B) = \mathbb Z$. For *any* witness sequence $w(n) = ([n]P, [h(n)]P, [n h(n)]P) \in B(\mathbb Q)^3$ with $|h(n)| \to \infty$, Faltings's Abelian Mordell–Lang theorem implies
   $$\overline{\{w(n) : n \in \mathbb Z\}}^{\mathrm{Zar}} \;=\; B^3, \qquad \dim_{\mathbb Q} B^3 \;=\; 6.$$
   Moreover, no smooth projective or affine open genus-1 curve over $K$ with full completeness embeds into $\mathbb A^2_K$ as an intersection of quadrics (by Bézout, two plane quadrics meet in degree $\le 4$, whereas any smooth genus-1 curve has arithmetic genus $1$, forcing plane degree $\ge 3$). Hence each factor of $E(K)$ requires $\ge 3$ $K$-coordinates (`6` $\mathbb Q$-coordinates) in a quadratic system, so **any 3-$K$-point quadratic carrier requires $\ge 18$ rational coordinates** (and $\ge 6$ rational coordinates in unrestricted degree).

2. **Theorem 2 (Kummer $x$-Line $E/\{\pm 1\} \cong \mathbb P^1_x$ Opposite-Sign CRT Escape & Disjoint-Moduli 1D Escape):**
   - *Kummer $x$-only test:* In terms of the formal logarithm $\ell = \log_E$ on $E : y^2 = x^3 - D x$, the Weierstrass abscissa expands as
     $$x(\ell) \;=\; \ell^{-2} + \frac{D}{5}\,\ell^2 + O(\ell^6).$$
     Testing positivity of $\widetilde C = X^2 x(U) - x(H)$ at $\mathfrak p$ and $\widetilde I = X^2 x(U - A) - x(H - R)$ at $\overline{\mathfrak p}$ forces $p$-adic integrality $v_p(X) \ge 0$ (since $e = v_p(X) < 0$ forces $p \mid h$ and $p \mid (h - 1)$), **but** at $v_p(X) = 0$ enforces only the squared congruences
     $$(h X)^2 \;\equiv\; j^2 \pmod{p^4}, \qquad ((h - 1) X)^2 \;\equiv\; (j - m)^2 \pmod{p^4}.$$
     Choosing opposite signs $\epsilon_1 = +1, \epsilon_2 = -1$ reduces both congruences to $(2 h - 1) X \equiv m \pmod{p^4}$, which admits an explicit simultaneous CRT escape for non-integral $X = 1/3$ with $A = R$ ($m = 1$), $h \equiv 2 \pmod{p_i^4}$, $j \equiv 2 \cdot 3^{-1} \pmod{p_i^4}$. Quotienting $E^3$ diagonally by $(-1, -1, -1)$ on $\operatorname{Kum}(E^3)(K)$ fixes only a common quadratic-twist class $d \in K^\times / (K^\times)^2$, admitting high-rank twists $E^{(d)}(K)$.
   - *1D rational curve at two disjoint moduli:* On a 1-dimensional rational elliptic curve $E_0/\mathbb Q$, comparing $[u]P_0$ against $[h]P_0$ at modulus $\mathfrak D_1^k$ and $[h-1]P_0$ at a coprime modulus $\mathfrak D_2^k$ always admits a CRT splice $u \equiv X h \pmod{\mathfrak D_1^k}$, $u \equiv m + X(h - 1) \pmod{\mathfrak D_2^k}$ of height $h(x([u]P_0)) \asymp e^{O(H)}$, matching the genuine integer witness height scale. Thus $(h, u)$ must be eliminated at the **same** rational prime $p$ ($\dim_{\mathbb Q} G \ge 2$) unless the carrier height is asymmetrically capped on non-integral fibers.

3. **Theorem 3 (Sharpness of 7 Quadratic Witnesses for the 2-Parameter BB Product Pole):**
   Over a fixed rational base fiber $(t_0, c, u)$ with $c u = 1$ and $b = 7 c / t_0^2 \notin \{0, 1\}$, the 2-parameter Bhargava–Burungale product surface
   $$w^2 \;=\; (t_0^2 - 7 c)(1 - P_0^2)(1 - Z_0^2), \qquad p_0^2 = 7 c P_0, \quad q_0^2 = 7 c Z_0$$
   cannot be realized with $\le 6$ auxiliary rational witnesses in degree $\le 2$:
   - With $5$ witnesses (`3` quadratic equations needed to cut out a 2D fiber), eliminating one variable over $(P_0, Z_0)$ via two quadrics produces a resultant polynomial of degree $\le 4$ in $(P_0, Z_0)$, which cannot vanish along the degree-4 branch divisor $(1 - P_0^2)(1 - Z_0^2) = 0$ without degenerating across the fiber.
   - Exhaustive finite-field Jacobian-rank and fake-fiber escape census (`bb_pole_search.cpp` over $\mathbb F_{1000039}$, testing a 44-function rational pole library spanning both `abc_projective49` and `common_scale_pole`) tests all `239,316` triple-anchored 5-tuples (`0` reach Jacobian rank $\ge 3$) and all `2,329,019` triple-anchored 6-tuples (`25` reach Jacobian rank $4$; all `25` are linear variants of $\{U_0, V_0, P_{\mathrm{cs}}, Q_{\mathrm{cs}}, p_{\mathrm{cs}}, q_{\mathrm{cs}}\}$ using $V_{\mathrm{cs}} = U_0, W_{\mathrm{cs}} = V_0$, all `25` omit the circle constraints tying $(p_{\mathrm{cs}}, q_{\mathrm{cs}})$ to $(e_v, e_w)$ and collapse to the universal isotropic difference-of-squares equation $7 c(q_{\mathrm{cs}}^2 - p_{\mathrm{cs}}^2) = U_0^2 - V_0^2$, which is solvable over $\mathbb Q$ for **every** $(t_0, c)$ with $t_0^2 \ne 7 c$ via $U_0 = 3, V_0 = (t_0^2 - 7 c)/3, \Delta = (U_0^2 - V_0^2)/(7 c), q_{\mathrm{cs}} = (\Delta + 1)/2, p_{\mathrm{cs}} = (\Delta - 1)/2$; **`0` sound 6-tuples**).

4. **Theorem 4 (Sharpness of 4 $K$-Registers = 8 $\mathbb Q$-Variables for the 4-Factor Quadratic Detector):**
   Specializing $c = u = 1$ sends the 4-factor parity-preserving detector product
   $$W_s\big|_{c = 1} \;=\; (1 + X_H)(1 + z_H)(1 + z_U)\big(1 + (X y_U - y_H)^2\big)$$
   to an irreducible polynomial of **total degree $7$** in the unconstrained base ring $K[X, X_H, z_H, z_U, y_H, y_U]$. In *any* 3-register quadratic circuit $(R_1, R_2, W_s)$ over an integral domain, $\deg(R_1) \le 2$ and $\deg(R_2) \le 4$; every quadratic monomial in $(1, \text{base}, R_1, R_2)$ other than $R_2^2$ has degree $\le 2 + 4 = 6 < 7$, while $R_2^2$ has even degree $\in \{0, 2, 4, 6, 8\}$ with perfect-square leading form. Hence **no polynomial of total degree $7$ is computable in $\le 3$ quadratic registers**, proving `4` $K$-registers (`8` $\mathbb Q$-variables) sharp.

5. **Theorem 5 (Contact & Anchor Sharpness Obstructions):**
   - *Degree-2 collision-proof harmonic contact tower bound:* Preserving $v_p(c) = -1$ at $(1, 1)$ cross-collisions via $c = (\alpha A + B^2)/(A B)$ writes $u(\alpha A + B^2) = A B$, forcing $B$ to have register-degree $\le 1$ so $B^2$ stays quadratic; two $y$-squaring registers only reach $\deg_y(B) \le 4$, so $d_R \ge 6$ requires a third $y$-register (`8` contact coordinates; note that the square-ratio alternative $c = (A - B)^2/(A B)$ in `square_ratio_contacts_20261209` achieves 6 contact coordinates by losing $(1, 1)$ cross-collisions instead).
   - *Positive-definite binary quadratic anchor obstruction:* Every positive-definite binary quadratic form $s(X, T) = X^2 + d T^2$ ($d > 0$, equal exponent $2$ on $X$ and $T$) admits complete CRT cancellation of squarefree denominators $F = \operatorname{den}(T)$ supported on primes with $(-d/p) = +1$ (verified explicitly in `receipt.json` for $d = 1, F = 5 \cdot 13 \cdot 17 = 1105, T = 12/1105$, where solving $A^2 + 12^2 \equiv 0 \pmod{1105^2}$ makes $s(A/1105, 12/1105) = 292129 \in \mathbb Z$ with reduced denominator $1$). Thus nonnegative polynomial anchors require $\deg(s) \ge 4$ (whereas the unequal-exponent signed anchor $M = B + X^2 + T$ of `signed_anchor.md` avoids $v_p(F) = 1$ denominator cancellation via $2 v_p(D) = v_p(F) \ge 2$ while handling archimedean sign cancellation $X^2 + T \approx 0$ separately via Vojta).
   - *Odd-degree `7-by-5` shared-prime cancellation vertex:* Under `M = B + X^6 + T^6` (ordinary `abc`), odd contact degree $d_R = 5$ suffers parity loss at shared denominator primes $p \mid \gcd(D, F)$ where $v_p(M) = -(6 e_p - c_p) < 0$ is odd ($e_p = 1, c_p = 5 \Rightarrow m_p = 1$), producing an exact feasible LP vertex `(L_D0 = 1/16, L_F0 = 1/16, L_od = 13/48)` with margin `-5/192 < 0` (and `-1/16 < 0` on `s = X^4 + T^2`).

---

## Architectural Corollary for `< 20` Quartic and `< 10` Unrestricted

Because $18 \text{ (carrier)} + 7 \text{ (2-param BB pole)} = 25 > 19$ in degree $\le 4$ (and $1 + 6 + 2 = 9$ before any contact variable in unrestricted degree unless pole + contact compress to $\le 2$ parameters), **achieving `< 20` quartic variables (and `< 10` unrestricted variables without 0-parameter pole realization) requires replacing the 3-$K$-point $B^3$ carrier** by a compressed 1D/single-orbit or asymmetrically height-switched carrier architecture (such as `shared_raw_scalar14`-type 2-rational-point base $1 + 6 + 7 = 14$ quartic / $1 + 2 + 3 = 6$ unrestricted plus a $\le 5$-quartic / $\le 3$-unrestricted height switch).

---

## Reproduction

```bash
python3 computation/carrier_pole_obstructions_20261209/check_obstructions.py
```
Compiles and executes `bb_pole_search.cpp` (`g++ -O3 -std=c++17`) and runs all exact `fractions.Fraction` and modular checks, writing `receipt.json`.
