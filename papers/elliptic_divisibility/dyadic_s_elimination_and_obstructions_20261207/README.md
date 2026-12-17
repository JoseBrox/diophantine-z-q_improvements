# Exact dyadic formal-logarithm isometry, full $S \cup \{\infty\}$ fixed-quaternion elimination in 16 variables, and structural coupling obstructions

This note establishes two complementary sets of results on the 14-coordinate mixed-carrier diagonal receiver ([`shared_scalar_reference_20261206`](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/papers/elliptic_divisibility/shared_scalar_reference_20261206), [`high_precision_receiver_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/b14d8cb652149963b6da868ec47262e1df2ccdcb/papers/elliptic_divisibility/high_precision_receiver_20261207)) and its 16-variable / $\le 107$-variable quartic extensions:

1. **Positive theorem (Sections 1–2):** Despite additive reduction at $p = 2$, the formal logarithm of $E_r : y^2 = x^3 - 2 x$ is an **exact $2$-adic valuation isometry on the entire maximal formal disk $2 \mathbb Z_2$**, cancelling dyadic entry depths identically ($-v_2(g_c / g_j) = v_2(r)$). Combining this with a sharp dyadic valuation bound on the clipped quaternion norm expression extends equations (3)–(4) of [`late_quaternion.md`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b14d8cb652149963b6da868ec47262e1df2ccdcb/papers/elliptic_divisibility/high_precision_receiver_20261207/late_quaternion.md) from odd primes to $p = 2$. Via Dirichlet's theorem and Hilbert reciprocity, **a single fixed definite quaternion $(a_S, b_S) \in \mathbb Z_{<0}^2$** ramifying at **every** place of $S \cup \{\infty\}$ (plus at most one auxiliary prime $q_{\mathrm{aux}} \notin S$ when $|S_{\mathrm{odd}}|$ is odd) bounds all archimedean height $\log \tau$ and **all** $S$-supported denominator mass — **including all even and odd dyadic depths at $p = 2$** — within **16 total rational variables**, with $U_B$-multiplier $\frac{2 + C_\infty}{D}$ independent of $|S|$ and ordinary precision $s$.
2. **Structural obstructions (Section 3):** Four exact algebraic and arithmetic obstructions explain why closing the remaining exterior even-exponent denominator locus (for the 16-variable target) and compressing three-pair translated-secant comparison (for the 107-variable quartic target) require a genuinely coupled rational certificate:
   - *Pythagorean double-square escape family* $X(u_k, v_k) = \frac{u_k^4 - 4 v_k^4}{4 u_k^2 v_k^2}$ ($u_k^2 - 2 v_k^2 = 1$, $k \equiv 1 \pmod{2 L_S}$);
   - *Equivalence of input-only binary-form scalar sieves to Weighted Odd-Mass (`WM`)*;
   - *Diagonal EDS GCD leakage* $\gcd(B_c^\circ, B_j^\circ) = B_{\gcd(|c|, |j|)}^\circ$ and *missing unit-step calibration* for inhomogeneous index relations on $(W_c, W_j) \in E_r(\mathbb Q)^2$ without a 3-coordinate rational `v40` reference $(H_r, H_r - 2 P_r)$;
   - *Split-place & rank-1 non-base-change necessity* for moving-prime translated-secant pairs $(U_i, V_i)$.

> **Scope qualification.** Theorem 2.2 proves 16-variable exactness on the domain where exterior even-exponent denominator mass outside $S$ does not dominate $h_S(\tau) + 2 \log O_S(b_{\mathrm{in}})$ (eliminating all archimedean, all dyadic, all $S$-adic, and all exterior odd-depth denominator mass simultaneously). It is **not** claimed as an unconditional global 16-variable definition of $\mathbb Z$ in $\mathbb Q$; the exterior even-depth locus outside $S$ remains open.

---

## 1. Exact $2$-adic formal-logarithm isometry on $E_r : y^2 = x^3 - 2 x$ and dyadic clipped penalty

On $E_r : y^2 = x^3 - 2 x$ over $\mathbb Q$ ($a_1 = a_2 = a_3 = a_6 = 0$, $a_4 = -2$, $\Delta = 2^8$, additive reduction at $p = 2$), let $Z = -x / y$ be the local parameter at $\mathcal O$. Substituting $y = -x / Z$ gives $Z^2 x^2 - x - 2 Z^2 = 0$, whence $2 Z^2 x - 1 = \sqrt{1 + 8 Z^4}$ and
$$
\omega(Z) = \frac{dx}{2 y} = \big(1 + 8 Z^4\big)^{-1/2} \, dZ = \sum_{i = 0}^\infty (-1)^i \binom{2 i}{i} 2^i Z^{4 i} \, dZ.
$$

### Lemma 1.1 ($2$-adic valuation isometry on the maximal formal disk $2 \mathbb Z_2$)

The formal logarithm
$$
\log_{\hat E_r}(Z) = \sum_{i = 0}^\infty \frac{(-1)^i \binom{2 i}{i} 2^i}{4 i + 1} Z^{4 i + 1}
$$
converges on $2 \mathbb Z_2$ and satisfies
$$
\log_{\hat E_r}(Z) \equiv Z \pmod{2^{5 k + 2} \mathbb Z_2} \qquad \text{for every } Z \in 2 \mathbb Z_2 \setminus \{0\},\ k = v_2(Z) \ge 1. \tag{1}
$$
In particular $\log_{\hat E_r} : \hat E_r(2 \mathbb Z_2) \xrightarrow{\sim} (2 \mathbb Z_2, +)$ is a bijective group isomorphism and $2$-adic valuation isometry: for every $Q \in \hat E_r(2 \mathbb Z_2)$ and $m \in \mathbb Z \setminus \{0\}$, $v_2(Z([m] Q)) = v_2(m) + v_2(Z(Q))$. On the doubled subgroup $2 E_r(\mathbb Q)$ ($x = g^2, y = g \eta, \eta^2 = g^4 - 2, Z = -g / \eta$), $v_2(g) \le -1$ implies $v_2(g^4) \le -4 < 1 = v_2(2)$, hence $v_2(\eta) = 2 v_2(g)$ and $v_2(Z) = -v_2(g) \ge 1$. Consequently, whenever $W_j = [j] P_r, W_c = [c] P_r \in 2 E_r(\mathbb Q)$ ($r = c / j \in \mathbb Q^\times$) satisfy $v_2(g_j) \le -1$ and $v_2(g_c) \le -1$, **dyadic entry depths cancel identically**:
$$
-v_2(g_c / g_j) = v_2(Z(W_c)) - v_2(Z(W_j)) = v_2(c) - v_2(j) = v_2(r). \tag{2}
$$

*Proof.* For every $i \ge 1$, $4 i + 1$ is odd ($v_2(4 i + 1) = 0$) and by Kummer's theorem $v_2\big(\binom{2 i}{i}\big) = s_2(i) \ge 1$, where $s_2(i)$ is the binary digit sum of $i$. Thus for $v_2(Z) = k \ge 1$ and $i \ge 1$,
$$
v_2\!\left(\frac{(-1)^i \binom{2 i}{i} 2^i}{4 i + 1} Z^{4 i + 1}\right) = s_2(i) + i + (4 i + 1) k \ge 1 + 1 + 5 k = 5 k + 2 > k,
$$
proving (1). Standard formal-group inversion gives $\exp_{\hat E_r}(W) \equiv W \pmod{2^{5 v_2(W) + 2}}$, whence $v_2(Z([m] Q)) = v_2(m \log_{\hat E_r}(Z(Q))) = v_2(m) + v_2(Z(Q))$ and (2). $\square$

### Lemma 1.2 (Dyadic clipped quaternion soundness bound)

In the clipped quaternion trace setup of [`late_quaternion.md`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b14d8cb652149963b6da868ec47262e1df2ccdcb/papers/elliptic_divisibility/high_precision_receiver_20261207/late_quaternion.md), let $(a, b)_2 = -1$ ($a, b \in \mathbb Q^\times \setminus \{1\}$), $d = \frac{64 a}{(1 - a)^2}$, $e = \frac{64 b}{(1 - b)^2}$, $A_2 = v_2(d) \ge 2$, $B_2 = v_2(e) \ge 2$, $\phi(z) = (1 - d z^2)^{-1}$, $h = g_c / g_j$, $N = \phi(g_j)^2 - d \phi(h)^2$, $t_0 = \pm \frac{2(1 + a)}{1 - a}$, and
$$
T = t_0 + 2^8 d^2 e \tau^{2 D} N.
$$
On any rational witness with $T \in \mathbb Z_2$ (forced by reduced-norm integrality $T^2 - 4 \in (d/4) \mathbb Q_2^2$ on the ramified quaternion algebra $(a, b)$ over $\mathbb Q_2$, since $(a, b)_2 = -1$ implies $d \notin (\mathbb Q_2^\times)^2$):

1. $t_0 \in \mathbb Z_2$, $v_2(\phi(z)) \le \max(0, -A_2 - 2 v_2(z))$ for all $z \in \mathbb Q_2^\times$, and
   $$
   v_2(N) \le \min\big(2 v_2(\phi(g_j)),\ A_2 + 2 v_2(\phi(h))\big) + 2. \tag{3}
   $$
2. For every $t_2 := -v_2(\tau) \ge 0$ (even or odd) and arbitrary $r = c / j \in \mathbb Q^\times$,
   $$
   \left(D (-v_2(\tau)) - \frac{10 + 3 A_2 + B_2}{2}\right)_+ \le 2 \max\big(0, v_2(r)\big). \tag{4}
   $$

*Proof.* Since $(a, b)_2 = -1$, neither $a$ nor $d = 64 a / (1 - a)^2$ is a square in $\mathbb Q_2^\times$. If $v_2(a) \ne 0$, $v_2(1 \pm a) = \min(0, v_2(a))$, giving $v_2(t_0) = 1$. If $v_2(a) = 0$, $a \not\equiv 1 \pmod 8$ gives $v_2(1 - a) \in \{1, 2\}$ and $v_2(1 + a) = 3 - v_2(1 - a)$ when $v_2(1 - a) = 2$ (or $\ge 2$ when $v_2(1 - a) = 1$), so $v_2(t_0) \ge 0$ in all cases.

Write $d = 2^{A_2} u_d$ with $u_d \in \mathbb Z_2^\times$. Because $d \notin (\mathbb Q_2^\times)^2$, whenever $A_2$ is even we have $u_d \in \{3, 5, 7\} \bmod 8$, so for every $2$-adic unit $u \in \mathbb Z_2^\times$ ($u^2 \equiv 1 \pmod 8$) one has $1 \le v_2(1 - u_d u^2) \le 2$ (attaining $2$ when $u_d \equiv 5 \pmod 8$). Thus at a tie $A_2 + 2 v_2(z) = 0$, $v_2(1 - d z^2) \in \{1, 2\} > 0$, giving $v_2(\phi(z)) \in \{-2, -1\} < 0 = \max(0, -A_2 - 2 v_2(z))$; away from a tie, $v_2(\phi(z)) = \max(0, -A_2 - 2 v_2(z))$. Likewise, at a tie $2 v_2(\phi(g_j)) = A_2 + 2 v_2(\phi(h)) =: 2 m$ ($A_2$ even), $N = 2^{2 m}(u_1^2 - u_d u_2^2)$ has $v_2(N) \le 2 m + 2$, proving (3).

For $t_2 = -v_2(\tau) > 0$, $T - t_0 \in \mathbb Z_2$ and (3) give
$$
10 + 2 A_2 + B_2 - 2 D t_2 + \min\big(2 v_2(\phi(g_j)),\ A_2 + 2 v_2(\phi(h))\big) \ge 0.
$$
Suppose $2 D t_2 > 10 + 3 A_2 + B_2$ (otherwise the left-hand side of (4) is $0 \le 2 \max(0, v_2(r))$). Then $2 v_2(\phi(g_j)) > A_2 \ge 2$ and $2 v_2(\phi(h)) > 0$, so $v_2(\phi(g_j)) \ge 2$ and $v_2(\phi(h)) \ge 1$. By $v_2(\phi(z)) \le \max(0, -A_2 - 2 v_2(z))$, we obtain
$$
-4 v_2(g_j) \ge 2 D t_2 - B_2 - 10 > 3 A_2 \ge 6, \qquad -4 v_2(h) \ge 2 D t_2 - A_2 - B_2 - 10 > 2 A_2 \ge 4.
$$
Hence $v_2(g_j) \le -2$ and $v_2(h) \le -2$, so $v_2(g_c) = v_2(g_j) + v_2(h) \le -4 \le -1$; both $W_j$ and $W_c$ lie in $\hat E_r(2 \mathbb Z_2)$. Applying Lemma 1.1 ($v_2(r) = -v_2(h) \ge 2 > 0$) and $A_2 \ge 2$ gives $2 \max(0, v_2(r)) = 2 v_2(r) \ge D t_2 - \frac{10 + A_2 + B_2}{2} > D t_2 - \frac{10 + 3 A_2 + B_2}{2}$, proving (4). $\square$

---

## 2. Single fixed definite quaternion ramifying on all of $S \cup \{\infty\}$

### Proposition 2.1 (Explicit construction of $(a_S, b_S)$ for arbitrary finite $S$)

Let $S$ be any finite set of rational primes with $2 \in S$, and put $S_{\mathrm{odd}} := S \setminus \{2\}$. If $|S_{\mathrm{odd}}|$ is odd, adjoin one fixed odd prime $q_{\mathrm{aux}} \notin S$ and set $S' := S \cup \{q_{\mathrm{aux}}\}$; if $|S_{\mathrm{odd}}|$ is even, set $S' := S$. Put $S'_{\mathrm{odd}} := S' \setminus \{2\}$ (so $|S'_{\mathrm{odd}}|$ is always **even**).

1. Set $a_S := -2 \prod_{p \in S'_{\mathrm{odd}}} p \in \mathbb Z_{<0}$.
2. For each $p \in S'_{\mathrm{odd}}$, fix an integer quadratic nonresidue $r_p$ modulo $p$ ($\left(\frac{r_p}{p}\right) = -1$). By CRT and Dirichlet's theorem on primes in arithmetic progressions (since $\gcd(8, \prod_{p \in S'_{\mathrm{odd}}} p) = 1$ and every residue class $3 \bmod 8$ and $-r_p \bmod p$ is coprime to $8 \prod_{p \in S'_{\mathrm{odd}}} p$), choose an odd prime $q_0 \notin S'$ satisfying
   $$
   q_0 \equiv 3 \pmod 8, \qquad q_0 \equiv -r_p \pmod p \quad (\forall p \in S'_{\mathrm{odd}}),
   $$
   and set $b_S := -q_0 \in \mathbb Z_{<0}$.

Then the quaternion algebra $\mathcal A_S = (a_S, b_S)_{\mathbb Q}$ has exact ramification locus $\operatorname{Ram}(\mathcal A_S) = S' \cup \{\infty\} \supseteq S \cup \{\infty\}$:
- At $\infty$: $a_S < 0, b_S < 0 \implies (a_S, b_S)_\infty = -1$.
- At $2$: $a_S = 2 u$ with $u$ odd and $b_S = -q_0 \equiv 5 \pmod 8$. Since $\frac{5 - 1}{2} = 2$ is even and $\frac{5^2 - 1}{8} = 3$ is odd, the dyadic Hilbert symbol is
  $$
  (a_S, b_S)_2 = (-1)^{\frac{u - 1}{2} \cdot \frac{5 - 1}{2} + 1 \cdot \frac{5^2 - 1}{8}} = (-1)^{2 \cdot \frac{u - 1}{2} + 3} = -1
  $$
  for **every** odd unit $u$.
- At each $p \in S'_{\mathrm{odd}}$: $v_p(a_S) = 1$ and $v_p(b_S) = 0$ with $b_S \equiv r_p \pmod p$, so $(a_S, b_S)_p = \left(\frac{b_S}{p}\right) = \left(\frac{r_p}{p}\right) = -1$.
- At every prime $\ell \notin S' \cup \{q_0\}$: $v_\ell(a_S) = v_\ell(b_S) = 0$, so $(a_S, b_S)_\ell = +1$.
- At $q_0$: since $|S' \cup \{\infty\}| = |S'_{\mathrm{odd}}| + 2$ is **even**, Hilbert reciprocity $\prod_v (a_S, b_S)_v = +1$ forces $(a_S, b_S)_{q_0} = (-1)^{|S'_{\mathrm{odd}}| + 2} = +1$.

### Theorem 2.2 ($|S|$-independent $U_B$-multiplier for full $S \cup \{\infty\}$ elimination in 16 variables)

Adjoin the two rational quaternion coordinates $(\alpha, \beta)$ of the single fixed definite quaternion algebra $\mathcal A_S = (a_S, b_S)_{\mathbb Q}$ to the 14-coordinate high-precision mixed-carrier receiver ([`high_precision_receiver_20261207`](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/b14d8cb652149963b6da868ec47262e1df2ccdcb/papers/elliptic_divisibility/high_precision_receiver_20261207)), for **16 total rational variables** including the input $x$.

1. **Integer completeness:** Because $a_S, b_S < 0$ are fixed constants independent of late point choices, Sections 2–3 of [`late_quaternion.md`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b14d8cb652149963b6da868ec47262e1df2ccdcb/papers/elliptic_divisibility/high_precision_receiver_20261207/late_quaternion.md) preserve ordered integer completeness for every $x \in \mathbb Z$ at every ramified place $v \in S' \cup \{\infty\}$ (including $v = 2$ and $v = \infty$).
2. **Simultaneous $S \cup \{\infty\}$ soundness bound:** Summing Lemma 1.2 at $p = 2$ and the corresponding nonnegative bound $(D(-v_p(\tau)) - \frac{3 A_p + B_p}{2})_+ \le 2 \max(0, v_p(r))$ across $p \in S_{\mathrm{odd}}$ yields
   $$
   D \sum_{p \in S} (-v_p(\tau))_+ \log p \le 2 \sum_{p \in S} \max(0, v_p(r)) \log p + C_S \le 2 \log \operatorname{num}(|r|) + C_S \le 2 \log |c| + C_S \le 2 U_B + C_S,
   $$
   where $C_S := \frac{10 + 3 A_2 + B_2}{2} \log 2 + \frac{1}{2} \sum_{p \in S_{\mathrm{odd}}} (3 |v_p(a_S)| + |v_p(b_S)|) \log p = \frac{10 + 3 A_2 + B_2}{2} \log 2 + \frac{3}{2} \sum_{p \in S_{\mathrm{odd}}} \log p$ is a fixed constant depending only on $S$. Together with the archimedean bound $D \log \tau \le 2 \log^+ |g_j| + O_S(1) \le C_\infty U_B + O_S(1)$ (by linear forms in elliptic logarithms on $E_r(\mathbb Q)$), the full $S \cup \{\infty\}$ height $h_S(\tau) := \log \tau + \sum_{p \in S} (-v_p(\tau))_+ \log p$ satisfies
   $$
   h_S(\tau) \le \frac{2 + C_\infty}{D} U_B + O_{S, D}(1), \tag{5}
   $$
   whose coefficient $\frac{2 + C_\infty}{D}$ is **independent of $|S|$ and of the ordinary formal-group precision $s$**. Combining (5) with the high-precision exterior odd-depth bound $U_B \ll_{J, k, s} \log O_S(b_{\mathrm{in}}) + O(1)$ eliminates all archimedean, all dyadic (even and odd depth), all $S$-supported, and all exterior odd-exponent denominator mass simultaneously in 16 variables.

---

## 3. Four structural obstructions on the remaining exterior even-depth locus and three-pair compression

### Proposition 3.1 (Pythagorean double-square escape family)

Fix any finite set of primes $S$ with $2 \in S$. Let $(u_k, v_k) \in \mathbb Z_{>0}^2$ be the $k$-th positive solution of $u^2 - 2 v^2 = 1$ ($u_k + v_k \sqrt2 = (3 + 2 \sqrt2)^k$), and let $L_S$ be the period of $(3 + 2\sqrt2)^k$ modulo $9 \prod_{p \in S \setminus \{2, 3\}} p$. For every $k \equiv 1 \pmod{2 L_S}$, set
$$
X_k := \frac{u_k^4 - 4 v_k^4}{4 u_k^2 v_k^2} \in \mathbb Q \setminus \mathbb Z. \tag{6}
$$
Then as $k \to \infty$ along $k \equiv 1 \pmod{2 L_S}$:

1. $\gcd(u_k^4 - 4 v_k^4, 4 u_k^2 v_k^2) = 1$, so $X_k$ has exact reduced denominator $b_{\mathrm{in}}(X_k) = (2 u_k v_k)^2 \to \infty$, a **global integer square** ($O_S(b_{\mathrm{in}}(X_k)) = 1$).
2. $1 + X_k^2 = \left(\frac{u_k^4 + 4 v_k^4}{4 u_k^2 v_k^2}\right)^2$ is a **global rational square**.
3. $|X_k|_\infty = \frac{u_k^2 + 2 v_k^2}{4 u_k^2 v_k^2} = \frac{2 u_k^2 - 1}{2 u_k^2 (u_k^2 - 1)} \sim u_k^{-2} \to 0$, so $\log(1 + X_k^2) \to 0$.
4. Since $(u_k, v_k) \equiv (3, 2) \pmod{9 \prod_{p \in S \setminus \{2, 3\}} p}$ and $k$ is odd ($v_2(v_k) = 1$), $v_2(b_{\mathrm{in}}(X_k)) = 4$, $v_3(b_{\mathrm{in}}(X_k)) = 2$, and $v_p(b_{\mathrm{in}}(X_k)) = 0$ for every $p \in S \setminus \{2, 3\}$.

Consequently $h(\tau(X_k)) = 4 \log(2 u_k v_k) + o(1) \to +\infty$, while **both** $h_S(\tau(X_k)) = 8 \log 2 + 4 \log 3 + o(1) = O(1)$ **and** $2 \log O_S(b_{\mathrm{in}}(X_k)) = 0$ remain bounded. Thus no combination of $S \cup \{\infty\}$ quaternion tests and unshifted exterior odd-exponent denominator charges can exclude $\{X_k\}$. (Fixed shifts $X \mapsto X - a_0$ move the escape locus to $(u_k', v_k')$ approaching $a_0$ via square denominators; see also [`even_depth_obstruction.md`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a98b0df/papers/elliptic_divisibility/fixed_tag_sieve_20261207/even_depth_obstruction.md).)

### Proposition 3.2 (Equivalence of input-only binary-form scalar sieves to `WM`)

Let $P_1(A, b), \dots, P_m(A, b) \in \mathbb Z[A, b]$ be any finite family of pairwise non-proportional primitive homogeneous binary forms ($X = A / b$, $\gcd(A, b) = 1$, $b \ge 1$). Any input-only scalar contact tag $q'(X)$ built from rational combinations of $P_1, \dots, P_m$ extracts exterior odd-depth radical mass at most
$$
\sum_{i = 1}^m \log O_S\big(|P_i(A, b)|\big) + O_{P_1, \dots, P_m, S}(1)
$$
(up to primes dividing $\prod_{i < j} \operatorname{Res}(P_i, P_j)$). Hence obtaining a uniform linear height lower bound $U_B \ge \theta \log \max(|A|, b) - C$ ($\theta > 0$) across all coprime pairs $(A, b)$ from input-only scalar odd-depth extraction is **equivalent** to the unproved Weighted Odd-Mass (`WM`) hypothesis $\prod_{i = 1}^m O_S(|P_i(A, b)|) \gg \max(|A|, b)^{\theta_0}$. Similarly, single-step quadratic root halving $1 + K X = y^2$ halves $2 \cdot \text{odd}$ depths on the single square class $1 + K X \in (\mathbb Q^\times)^2$, leaving fourth-power denominators $b_{\mathrm{in}} = w^4$ on the root branch and nonsquare $1 + K X$ with $b_{\mathrm{in}} = w^2$ on the generic branch open.

### Proposition 3.3 (Diagonal EDS GCD leakage and missing unit-step calibration on $E_r(\mathbb Q)$)

Write $x([m] P_r) = A_m / B_m^2$ in lowest terms on $E_r(\mathbb Q)$ ($P_r = (9/4, -21/8)$), and let $B_m^\circ$ denote the prime-to-$2$ part of $B_m > 0$.

1. **Exact EDS GCD identity:** For all nonzero integers $c, j \in \mathbb Z \setminus \{0\}$,
   $$
   \gcd(B_c^\circ, B_j^\circ) = B_{\gcd(|c|, |j|)}^\circ. \tag{7}
   $$
   In particular, on the 14-coordinate diagonal $H_r = T = W_j = [j] P_r$ where canonical integer witnesses satisfy $c = r j$ with $r \ge 67^{(k - 1) L + 1}$, one has $\gcd(|c|, |j|) = |j|$ and
   $$
   \frac{\log \gcd(B_c^\circ, B_j^\circ)}{\log B_c^\circ} = \frac{\log B_j^\circ}{\log B_{r j}^\circ} = \frac{1}{r^2} + o_{|j| \to \infty}(1) \le 67^{-2(k - 1) L - 2} + o(1),
   $$
   so any shared-denominator clipping inequality requiring $\log B_c^\circ - \log \gcd(B_c^\circ, B_j^\circ) \le (1 - \delta_0) \log B_c^\circ$ fails on canonical integer witnesses whenever $\delta_0 > r^{-2}$.
2. **Unit-step calibration for inhomogeneous index surfaces:** In [`ramified_pell_surface.md`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/papers/elliptic_divisibility/reduced_index_certificates_20261206/ramified_pell_surface.md), the three-index growth relation $(K j - c)^2 = K^2 c^2 (2 c + D c^2)$ is **inhomogeneous** in $(c, j)$ (degree $2$ vs degrees $3, 4$). At any moving good prime $p$ where $W_c, W_j \in \hat E_r(p \mathbb Z_p)$, $Z(W_c) \equiv c \lambda_p$ and $Z(W_j) \equiv j \lambda_p$ carry the unknown prime-dependent elliptic logarithm $\lambda_p = \log_{\hat E_r}(P_r) \in \mathbb Z_p$, which cancels in homogeneous ratios $c / j$ but **not** in $(K j - c)^2 - K^2 c^2(2 c + D c^2)$. Calibrating $\lambda_p$ on $E_r(\mathbb Q)$ requires a translated unit-step reference $(H_r, H_r - 2 P_r)$, which compiles via the **3-coordinate rational `v40` chart** $(S_{H_r}, T_{H_r}, A_{H_r}) \in \mathbb Q^3$ with two rational quadrics ($2 P_r = (a_r, a_r b_r)$, $a_r = \frac{12769}{7056}$, $b_r = \frac{7967}{9492}$, $\delta_r = \frac{2}{a_r} = \frac{14112}{12769}$):
   $$
   A_{H_r} B_{H_r} = a_r, \qquad E_{H_r} V_{H_r} = \delta_r. \tag{8}
   $$

### Proposition 3.4 (Split-place & rank-1 non-base-change necessity for moving-prime translated-secant pairs)

In the quartic track, the aggregate shift $T$ depends on $x(Q_i)$ *before* the ordinary primes $p \mid M_0 M_1$ are selected, so for any fixed non-identity $Q_i \in E_0(\mathbb Q)$ one has $Q_i \notin \hat E_0(\mathbb Q_p)$ for all sufficiently large selected primes $p$.

1. **No purely rational translated-secant pair:** Over $\mathbb Q$, if $U_i, V_i \in E_0(\mathbb Q)$ satisfy $U_i - V_i = Q_i$, then at every prime $p \nmid \operatorname{den}(x(Q_i))$ at least one of $U_i, V_i$ lies outside $\hat E_0(\mathbb Q_p)$ (since $\hat E_0(\mathbb Q_p)$ is a subgroup). Thus both points cannot enter the formal group at a single rational place above $p$.
2. **No conjugate-reflected pair $V_i = -\overline{U_i}$ on a base-changed curve $E_0 / \mathbb Q$:** Over $K = \mathbb Q(\sqrt d)$ on a curve $E_0$ defined over $\mathbb Q$, $\operatorname{rk} E_0(K) = \operatorname{rk} E_0(\mathbb Q) + \operatorname{rk} E_0^{(d)}(\mathbb Q)$. To have both $H + \overline{H} = P_0 \in E_0(\mathbb Q)$ of infinite order and $H$ separating a split prime $p = \mathfrak p \overline{\mathfrak p}$ ($H \in \hat E_0(K_{\mathfrak p}), H \notin \hat E_0(K_{\overline{\mathfrak p}})$), both $\operatorname{rk} E_0(\mathbb Q) \ge 1$ and $\operatorname{rk} E_0^{(d)}(\mathbb Q) \ge 1$ must hold, forcing $\operatorname{rk} E_0(K) \ge 2$; a single formal congruence $U_i \equiv [\ell_i] H \pmod{\mathfrak p^{2 d}}$ at one split factor $\mathfrak p$ then fails to determine the trace $U_i + \overline{U_i} \in E_0(\mathbb Q)$. This explains why two independent $K$-points $(U_i, V_i) \in E(K)^2$ on a **rank-1 non-base-change curve** $E / K$ are structurally required whenever an elliptic label is compared across moving ordinary primes selected after its abscissa enters the aggregate.

---

## 4. Exact verification

[`check.py`](check.py) uses only the Python 3.12 standard library. Run from the repository root:

```sh
python3 -B papers/elliptic_divisibility/dyadic_s_elimination_and_obstructions_20261207/check.py
```

It verifies:
1. Exact $2$-adic formal-logarithm congruence (1) and dyadic entry-depth cancellation (2) on multiples $[m] P_r \in 2 E_r(\mathbb Q)$ modulo $2^{45}$;
2. Lemma 1.2's dyadic norm bound (3) (confirming sharpness $+2$ at $u_d \equiv 5 \pmod 8$) and dyadic soundness penalty bound (4) across ramified $2$-adic quaternion parameters and rational depths;
3. Proposition 2.1's explicit construction of $(a_S, b_S)$ for $S = \{2, 3, 5, 7, 11, 13, 17, 67\}$, checking $(a_S, b_S)_v = -1$ at every $v \in S \cup \{\infty\}$, $(a_S, b_S)_{q_0} = +1$, and global Hilbert reciprocity $\prod_v (a_S, b_S)_v = +1$;
4. Proposition 3.1's Pythagorean double-square family $X_k$ for the first 12 Pell solutions of $u^2 - 2 v^2 = 1$ (including exact $S$-valuation stability along periodic progressions);
5. Proposition 3.3's exact EDS GCD identity $\gcd(B_c^\circ, B_j^\circ) = B_{\gcd(|c|, |j|)}^\circ$ on curve multiples $[m] P_r \in E_r(\mathbb Q)$ ($1 \le c, j \le 18$) and the 3-coordinate rational `v40` calibration identities (8) on $E_r(\mathbb Q)$.
