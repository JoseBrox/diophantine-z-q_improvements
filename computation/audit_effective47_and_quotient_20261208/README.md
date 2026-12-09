# Independent Audit of the Effective 47-Variable Alpöge Quartic (`19658d6`, `a60f52b`), Unconditional Quotient Compression (`b42f6d4`), and Six-Register Contact/Pole Barriers

## Scope and audited snapshots

- **Base `main`:** `71be0f31108ba9fd849629598f2f5b70f2df13de`
- **Audited conditional-on-Alpöge snapshots:**
  - `19658d605845a8061cf4fbfcfb6256665facf520` (`computation/alpoge_exceptional47_20261208/`, `docs/exceptional47_etale_polar_degrees_20261208.md`, `docs/projective_pole_fixed_bridge_obstruction_20261208.md`)
  - `a60f52bc535fdd36d774dee66a224648efa12532` (`docs/exceptional47_effective_covers_20261208.md`, `docs/common_scale_pole_and_compression_20261208.md`, `computation/alpoge_exceptional47_20261208/check_effective47.py`)
- **Audited unconditional quotient snapshot:**
  - `b42f6d4` (`computation/native_quotient_compression_20261207/`, `102–107` variables)
- **Hypothesis regime hygiene:** All results depending on the supplied 41-file Lean bundle (archive SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) remain strictly **conditional on Alpöge's**: every `.lean` file in the bundle ends in `theorem statement : Statement := sorry`, so none of those 41 statements is kernel-proved or unconditional. Inherited elliptic-group, simultaneous prime-pattern, and Bhargava–Burungale congruent-twist realization inputs retain their existing scope.

---

## 1. Independent audit of `19658d6` and `a60f52b` (`A47-EFF-20261208`)

### 1.1 Exact 37-quadric quartic compilation and coefficient census
We independently expanded the 37 quadratic residuals of `19658d6:computation/alpoge_exceptional47_20261208/system-47.json` (SHA-256 `1e4f38193e2bdd1801b2c6413a3088ebf735d37caf499000b0d4920df7e70586`, verified by `check_audit.py`) by exact integer exponent-tuple convolution at $B \in \{1, 9, 65, 257\}$:
- Every specialization has **47 total variables** (all 47 in active monomial support), **37 quadratic rows**, **1,044 nonzero monomials**, **exact total degree 4**, coefficient $1$ on $X^4$ (**content 1**), and **33-bit maximum absolute integer coefficient** at those algebraic fixtures.
- Positive real lower bound on every rational zero: on $E : y^2 = x^3 - \Delta x$ over $K = \mathbb Q(\sqrt 2)$, the two real embeddings have $\Delta_1 = (3 - \sqrt 2)^2 > 0$ and $\Delta_2 = (3 + \sqrt 2)^2 > 0$, forcing $x_1 \ge -(3 - \sqrt 2)$ and $x_2 \ge -(3 + \sqrt 2)$, hence $\operatorname{Tr}_{K/\mathbb Q} x(A) \ge -6$ and $s = X^4 + X^2(\operatorname{Tr} x(A) + 6) \ge X^4 \ge 0$, so $M = B + 8 s \ge B$ on every rational solution.

### 1.2 Severe-pole Laurent criterion and bidegree compensation on finite étale covers
We independently rederived the bidegree compensation inequality $p_1 + p_2 \ge 2(d_1 + d_2)$ for $g = f^4 + f^2 r$ on $S = E_d \times E_{d'}$, where $r = r_1(P_1) + r_2(P_2) + 6$ has $n = N^2$ double poles $u^{-2} + O(u^2)$ in each direction:
- Along a severe cancellation fiber $F = \{P_0\} \times E_{d'}$ where $f$ has a simple pole $f = a_{-1} u^{-1} + a_0 + a_1 u + \dots$ ($a_k \in \overline{\mathbb Q}(E_{d'})$) and $\operatorname{ord}_F(g) \ge -1$, we have $\operatorname{ord}_F(f^2 + r) \ge +1$. Matching coefficients of $u^{-2}, u^{-1}, u^0$ yields $a_{-1}^2 = -1$, $a_0 = 0$, and $2 a_{-1} a_1 = -(r_2 + 6)$.
- Because $a_{-1} \in \{\pm i\}$ is a nonzero constant, $H := (u f - a_{-1})/u^2$ is regular at the generic point of $F$ and satisfies $\operatorname{ord}_D(H) = \operatorname{ord}_D(f) \ge -D_f(D)$ along every prime divisor $D \ne F$ in $U_1 \times E_{d'}$ (where $U_1 \subset E_d$ is an open neighborhood of $P_0$ on which $u$ has no other zero or pole). Since $U_1 \times E_{d'}$ is smooth, $H \in H^0(U_1 \times E_{d'}, \mathcal O(D_f - F))$. Since $F \not\subset \operatorname{Supp}(D_f - F)$, the restriction $H|_F = a_1$ has polar divisor bounded by $(D_f - F)|_F$, even when oblique polar components of $D_f$ meet $F$. Because $F^2 = 0$, $2 n = \deg\operatorname{pole}(r_2 + 6) = \deg\operatorname{pole}(a_1) \le (D_f - F)\cdot F = D_f \cdot F = d_2$.
- Exhaustive replay across all **249,248** discrete profiles $(n, d_1, d_2, e_1, e_2, b_1, b_2)$ with $1 \le n \le 8$, $0 \le d_i \le 2n + 4$, $0 \le b_i \le e_i \le \min(d_i, n)$, and $b_1 > 0 \Rightarrow d_2 \ge 2n$, $b_2 > 0 \Rightarrow d_1 \ge 2n$ confirms $(4 d_1 - 2 e_1 - 2 b_1) + (4 d_2 - 2 e_2 - 2 b_2) \ge 2(d_1 + d_2)$ everywhere (minimum excess $0$).

### 1.3 CM Néron–Severi orthogonality and single-pencil effective Vojta estimate
- Over $K(i) = \mathbb Q(\sqrt 2, i)$, none of $\pm d, \pm d', \pm 7$ is a square in $K$, so $d = 3 - \sqrt 2$ and $d' = 3 + \sqrt 2$ generate independent quadratic extensions of $K(i)$ ($[K(i, \sqrt d, \sqrt{d'}) : K(i)] = 4$). The automorphism fixing $K(i, \sqrt d)$ and negating $\sqrt{d'}$ fixes $R$, sends $R' \mapsto -R'$, and commutes with $\operatorname{End}(E_0) = \mathbb Z[i]$ on $E_0 : y^2 = x^3 - x$. Galois invariance of the Néron–Tate pairing gives $\langle R, \alpha R' \rangle = \langle R, -\alpha R' \rangle = 0$ for all $\alpha \in \mathbb Z[i]$, which persists unchanged over any enlarged number field $L \supseteq K(i, \sqrt d, \sqrt{d'})$.
- Consequently $\hat h(\alpha R + \beta R') = (|\alpha|^2 + |\beta|^2)\kappa > 0$ for all $(\alpha, \beta) \in \mathbb Z[i]^2 \setminus \{(0, 0)\}$ (preventing any infinite intersection of $\{[m]G + T\}$ with genus-1 cosets over $L$), and every Cartier divisor $D$ of fiber bidegree $(d_1, d_2)$ on $E_0^2$ has $h_D([k](R, R')) = \kappa(d_1 + d_2) k^2 + O_D(|k| + 1)$ with computable linear error.
- In `a60f52b` §4, resolving only the pencil $[1 : g]$ via point blowups $q : \widetilde S \to S$ gives $F_g \le C K_{\widetilde S}$ with effective $C$ (every point-blowup discrepancy on $K_S = 0$ is strictly positive), so one explicit Vojta call controls $h(g([k]G)) \ge (2\kappa d - \delta) k^2 - C_g(|k| + 1)$ off `Data.exceptional`, while $h(f([k]G)) \le \kappa d k^2 + C_f(|k| + 1)$ follows directly from $F_f \ge 0$ without a second Vojta call. At $\gamma = 51/100$ and $\delta = \kappa_{\mathrm{lo}} d / 100$, the quadratic gap is $(\frac{51}{100}\cdot\frac{199}{100} - 1)\kappa_{\mathrm{lo}} d = \frac{149}{10000}\kappa_{\mathrm{lo}} d > 0$.

### 1.4 Verification against the exact Lean statement interfaces in the 41-file bundle
We checked the exact Lean definitions in `EffectiveMordell.lean`, `VojtaConjecture.lean`, and `BombieriLangHypersurface.lean`:
1. **`EffectiveMordell.lean` (`Plane` & `PlaneGenus`):** `HasLargeHeight (MvPolynomial.map i G)` requires `Irreducible (MvPolynomial.map i G)` over `AlgebraicClosure ℚ` (geometric irreducibility). Prior geometric decomposition over an enlarged number field $L$ in `a60f52b` §1 satisfies this hypothesis exactly.
2. **`VojtaConjecture.lean` (`VojtaExplicitWith`):**
   - `Inequality` divides `lK.height`, `lD.height`, `lD.truncatedCount`, and `lA.height` uniformly by `finrank ℚ k`, and `Data.IsModulus` vacates its lower-height clause whenever $\varepsilon \le 1$ (all calls in `a60f52b` use rational $\varepsilon \le 10^{-4} < 1$).
   - `Data.exceptional Δ e` includes the union over all nonzero $H \in \mathbb Z[\tau_1, \dots, \tau_{\dim V}]$ satisfying `Bounded e H`. On $S$ ($\dim = 2$) and $\widetilde S$, this finite union of proper closed curves meets the Zariski-dense CM-independent orbit $\{[m]G + T\}$ in finitely many effectively bounded indices; on $V' \to S \times \mathbb P^1_X$ ($\dim = 3$), every proper closed component either projects properly into $S$ or dominates $S$ and is routed through §§3–4.
3. **`BombieriLangHypersurface.lean` (`ProjectiveHeights.OneHypersurfaceOver`):**
   - Verified Dedekind–Hensel wild-ramification bound on the Chevalley–Weil residue fields $F / L$ ($[F : \mathbb Q] \le d_* = [L : \mathbb Q]\deg q$, unramified outside $\Sigma$): at every rational prime $p$ below $\Sigma$ or ramified in $L$,
     $$v_p(\operatorname{disc} F) \le d_* - 1 + d_* \lfloor \log_p d_* \rfloor < d_*(1 + d_*),$$
     checked across all $1 \le d_* \le 200$ and primes $p \ge 2$ (including wild dyadic ramification at $p = 2$).
   - **Minor precision note on `a60f52b` §3 (no gap, explicit ordering clarification):** Before normalizing $S$ in the function field of a dominating surface component $Z_0 \subset Z \subset S \times \mathbb P^1_X$ and invoking Kawamata (*Compositio Math.* 43 (1981), Theorems 4 & 13, pp. 254, 257), decompose $Z$ into **geometrically integral** components over an enlarged number field $L_0$ (matching §1), so that each normalized cover $\pi : Y \to S_{L_0}$ is geometrically normal and geometrically connected/integral (rather than a $K$-irreducible cover splitting over a constant-field extension into disconnected components). After this finite base-field enlargement, Kawamata's structure theorem and the finite-union `OneHypersurfaceOver` elimination apply verbatim.
4. **Strengthened five-blowup discrepancy (`a60f52b` §5) and all four exact margins:**
   - On the smooth threefold $V = S \times \mathbb P^1_X$, successive codimension-2 curve blowups along $\{w = 0, u_1 = 0\}$ and $\{w = 0, g_{j-1} = 0\} \subset E_j$ carry pulled-back total canonical discrepancy $\sum_{r=1}^{\ell+1} r\,\widetilde E_r$, charging $(\ell + 1)\log p \ge \frac{5}{4}\ell\log p$ for $\ell = \min(v_p(G), 4) \in \{1, 2, 3, 4\}$ (sharp at $\ell = 4$).
   - All four exact rational margins are independently confirmed:
     - Étale covers: `9659/125000`
     - Original threefold off-exceptional: `80821403/797240000`
     - Strengthened five-blowup off-exceptional: `622071003/1196600000`
     - Finite trace labels: `369/400`.
5. **Common-scale 7-witness pole and merged-square obstruction (`a60f52b`):**
   - Verified exact rational completeness lift on Bhargava–Burungale's explicit $(j, k, n) = (7, 113, 21)$ points $(28, 98) \in E_{21}(\mathbb Q)$ and $(23548, 3595130) \in E_{2373}(\mathbb Q)$ at $b = 112/225 \in 7(\mathbb Q_2^\times)^2$ ($1 - b = 113/225$), and verified the exact $p = 41$ soundness counterexample ($R = 1/41, t = 1$) when $P = p^2, Q = q^2$ are merged into $P Q = p^2$.

---

## 2. Independent audit of unconditional quotient compression (`b42f6d4`) and 6-register contact/coupling barriers

1. **Unconditional quotient compression (`b42f6d4`, `102–107` variables):**
   - Verified on $E_r : y^2 = x^3 - 2x$ that $P_r = (9/4, -21/8) = [2](-1, 1) \in 2 E_r(\mathbb Q)$, so every nonzero multiple $W_j = [j] P_r$ satisfies $x_j = g_j^2 \in (\mathbb Q^\times)^2$ and $\eta_j = y_j / g_j$ with $\eta_j^2 = g_j^4 - 2$, with $4 x_j - 9 = 0 \Leftrightarrow |j| = 1$.
   - Confirmed across all $j \in [-16, 16] \setminus \{-1, 0, 1\}$ that $H_{\mathrm{new}} = g_j(4 x_j - 9)/\eta_j$ preserves the exact odd dyadic unit class of $H_{\mathrm{old}} = y_j(4 x_j - 9)$, and at the canonical dyadic progression $j = 2^{a_0 - 1} u$ ($a_0 = 4, u = 3 \Rightarrow j = 24$) choosing the sign $-g_{24}$ yields $H_{\mathrm{new}} > 0$ with $v_2(H_{\mathrm{new}}) = -2$ (even!) and odd dyadic unit $\equiv 7 \pmod 8$.
2. **Six-register contact compression barriers (exact scope):**
   - *Disjoint-Euler-radii harmonic sum (`z, r_x, r_y, k_x, k_y, P` with $2 P Q = u(P + Q)$):* Taking disjoint Euler radii $R_L \cap R_R = \emptyset$ (e.g. $R_L = \{\pm 1, \pm 4, \pm 7, \pm 8\}$ and $R_R = \{\pm 2, \pm 5, \pm 10, \pm 11\}$ or $100 R_L$) eliminates the $z = 0$ ($y = x$) diagonal collapse of `63c6f15` §3 and prevents $P = Q = 0$ on $x + y = 2(M + 16)$ for $M \ge 1$. However, on $\widetilde Y = \operatorname{Bl}_{W_{64}}(\mathbb P^1_x \times \mathbb P^1_y)$, `VojtaConjecture.Data.exceptional(e)` contains all bounded algebraic curves $H(x, y) = 0$ while $z \in \mathbb Q$ is an unconstrained rational variable. For homothetic $R_R = 100 R_L$ (even though all 64 cross-differences $r'_j - r_i$ are distinct and nonzero), on the genus-0 line $100 x - y = 0$ inside `Data.exceptional(e)` ($e \ge 101$) one has $P(x, 100 x) = 10^8(k_x - 360)^2$ and $Q(x, 100 x) = 10^8(k_x + 360)^2$, so $u(x, 100 x)$ has **zero** positive odd valuations outside the fixed difference primes $\{2, 3, 5\}$ ($R_u = 0$). For non-homothetic $(R_L, R_R)$, excluding all genus-0 curves inside `Data.exceptional(max(G(g), B_ex))` would require a uniform high-bidegree grid-Nagata / Belyi non-collision bound not proved here.
   - *Asymmetric 8-by-4 six-register harmonic sum ($u F_{\mathrm{ct}} = k_x^2 - 360^2$, $(k_y - 360)(F_{\mathrm{ct}} - k_y + 360) = 3 u F_{\mathrm{ct}}$):* Eliminates $(1, 1)$ collision and opposite-pole losses completely, but at fixed-$x$ fibers $x = x_0 \notin R_L$ the degree-4 factor $A_y(y) = k_y - 360$ yields only $R_u \ge (2 - 2\varepsilon)H - 2 d_M - O(1) \approx H - h(X)$, requiring $\gamma < 2/7 \approx 0.2857$ (insufficient for the quartic anchors where $\gamma = 51/100$ or $501/997$).
   - *Coupled contact slope $z = z(H)$ obstruction:* Setting $z$ to any nonconstant rational function of the reference point $H = [h]R_0 \in E(K)$ fails integer completeness: $h(z([h]R_0)) \asymp h^2$, so $G(a \pm z([h]R_0))$ has logarithmic height $\asymp (\deg G) h^2$, whereas the primes $p$ at which $[h]R_0$ reduces to $O \bmod \mathfrak p_1$ or $R_0 \bmod \mathfrak p_2$ satisfy $\operatorname{ord}(R_0 \bmod \mathfrak p) \mid h(h - 1)$ and therefore have total logarithmic radical $O(\log |h|) \ll h^2$, leaving uncontrolled positive-odd valuations of $u$ under `abc`.

---

## Reproduction

```bash
python3 -B computation/audit_effective47_and_quotient_20261208/check_audit.py \
  --write-receipt computation/audit_effective47_and_quotient_20261208/receipt.json
```
