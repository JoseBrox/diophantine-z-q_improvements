# Cubic input-height amplification on the fourteen-coordinate receiver

Retain the [existing two-scale mixed receiver](../shared_scalar_reference_20261206/README.md), including its fixed exceptions, prime supplier, modular height bounds, trace-height bound, and the allowed progression for its anchor exponent \(L\) at 67. This result uses its original input \(\tau=X^2+1\), with \(X=\prod_{a=0}^{465}(X_0-a)\), and \(\beta=1632X^2+2477\). The zero-product branch is already explicit. Write \(N_0=\operatorname{num}(\tau-n)\), \(r=|c|/\gcd(|c|,|j|)\), and \(B=\max(1,|n|,|c|,|j|)\), with nonzero cyclic indices \(c,j\). The height is logarithmic, namely \(h(A/Q)=\log\max(|A|,Q)\) for reduced fractions with \(Q>0\). The tag \(k\ge3\) is fixed.

**A bound on all false comparisons.** On every accepted main-branch tuple with \(N_0\ne0\),
\[
 \log B\ \le\ \frac{7k}{5k-7}\,h(\tau)+O_k(1)
          \ \le\ \frac{21}{8}\,h(\tau)+O_k(1).                 \tag{1}
\]
The additive constant is independent of \(L\) along the original allowed progression. In particular a uniform lower bound \(\log B\ge D h(\tau)-C\), with any fixed \(D>7k/(5k-7)\) and \(C\) independent of \(L\), suffices. It bounds \(h(\tau)\) and \(B\) on the false comparison locus. The already required divisor \(67^{(k-1)L+1}\mid r\) contradicts that bound for sufficiently large permitted \(L\).

To verify (1), let \(M_i\) be either squarefree ordinary comparison radical. An exterior prime in \(M_i\) either divides \(N_0\) or has odd scalar valuation. In the latter case the [scalar comparison](../mixed_carrier_all_depth_20261204/README.md) forces \(\mu=v_p(\rho)>0\) and \(v_p(r)>(k-3/4)\mu\); hence \(p^k\mid r\). The product of all these latter primes to the \(k\)-th power divides \(r\). Thus
\[
 M_i\le |N_0|r^{1/k}.
\]
A fixed enlargement of the exceptional set contributes only a constant. The [two-scale height estimate](../mixed_pole_odd_mass_20261125/README.md) is \(h(t_i)\ll M_i^{7/6}\). The mixed aggregate and its scale inequality give \(B^2\ll1+h(t_0)+h(t_1)+h(\rho)\). As in the shared receiver, \(h(\rho)\ll1+h(\beta)+\log r\), since the fixed-anchor divisor absorbs the coefficient's \(O(L)\) height. The affine relation \(\beta=1632\tau+845\) gives \(h(\beta)\le h(\tau)+O(1)\). Using \(r\le B\) and \(|N_0|\le2B\exp h(\tau)\), we obtain
\[
 B^2\ll_k B^{(7/6)(1+1/k)}\exp((7/6)h(\tau)).
\]
The displayed term also dominates \(1+h(\tau)+\log B\) up to an absolute factor. Its exponent of \(B\) is strictly below two for \(k\ge3\). Taking logarithms proves (1). The coefficient \(D=3\) therefore works for every such fixed \(k\) and is chosen before increasing \(L\).

**One mixed index condition suffices.** It is enough to impose
\[
                         c/\tau^3\in\mathbf Z .                 \tag{2}
\]
For \(\tau=A/Q\ge1\) reduced, (2) says precisely that \(A^3\mid c\). In particular \(\log B\ge3\log A=3h(\tau)\). The ordinary comparison now forces \(\tau=n\) for all sufficiently large permitted anchors, and the original integrality-reflecting substitution gives \(X_0\in\mathbf Z\).

On a nonexceptional integer input, \(\tau\) is already a positive integer. In the [ordered preparation by fixed multiples](../shared_scalar_reference_20261206/README.md#exact-zero-gain-on-the-diagonal-comparison-circuit), take its integer multiplier \(m\) additionally divisible by \(\tau^3\). Set \(c=mj\). At each of the finitely many fixed and scalar places, \(m\) can be made arbitrarily divisible so \(W_c\) is sufficiently deep relative to \(W_j\). Enlarging \(m\) preserves these depth inequalities. At the real place the \(m\)-torsion grid in the identity circle contains nonidentity points arbitrarily near the origin as \(m\) increases. Choose such a point for \(W_j\) and perturb it so \(W_c=[m]W_j\) approaches the identity while \(W_j\) remains nonidentity. Real recurrence in the permitted index progression reaches the two resulting open conditions. The remaining poles and prime lists are prepared after these two points are fixed, exactly as in the parent. This proves integer completeness of (2) in the mixed-index model. It also shows that this condition can be certified along witnesses with zero elliptic denominator gain.

**Alternative square condition.** The same input-height lower bound up to \(\tfrac12\log 2\) follows from
\[
                  j^2-(\tau^6-1)c^2\in\{b^2:b\in\mathbf Z\}.   \tag{3}
\]
For \(\tau=A/Q>1\), any integer witness \(b\) gives \(Q^3\mid c\), since \(j^2+c^2-b^2=\tau^6c^2\) is integral. Thus \(|c|\ge Q^3\) and \(|j|\ge\sqrt{A^6-Q^6}\). Their maximum is at least \(A^3/\sqrt2\), including when \(\tau\) is arbitrarily close to one. On integer inputs with \(m=\tau^3>1\), take norm-one powers \(y+z\sqrt{m^2-1}\) of \(m+\sqrt{m^2-1}\), with \(z\) sufficiently divisible and \(y\) sufficiently near one at the finite scalar places. Put \(c=dz,\ j=dy\); then \(b=d\). Choose \(d\) sufficiently divisible at the prepared finite places to put both points into the required formal disks. The relative depth is supplied by \(v_p(z/y)\) through the Pell powers. For real preparation \(\gcd(y,z)=1\), so multiplication by \(y\) permutes the real \(z\)-torsion grid in the identity circle. For large \(z\) some point on this grid has image under \(y\) nonidentity and suitably near zero, and image under \(z\) equal to zero. Perturb and use recurrence for \(d\) in the fixed progression as above. This gives the parent ordering for (3) as well.

These are arithmetic conditions on the integer coefficients of elliptic points. Neither the projection of \(W_c\) nor a finite choice of its ordinate exposes \(c\) as a rational polynomial variable. A rational test on the physical points with the same height implication and ordered integer completeness, using at most two more ordinary coordinates, would give sixteen total variables on the parent arithmetic inputs. No such test follows from (1)–(3).

## A linear input factor suffices

For fixed tag \(k\ge6\) the strictly weaker mixed condition
\[
                              c/\tau\in\mathbf Z                 \tag{4}
\]
already suffices on the same fourteen-coordinate receiver. The variable count and retained hypotheses are unchanged. The proof uses both the separate anchor and the logarithmic ten-contact estimate.

Write \(\tau=A/Q\) as above. Enlarge the fixed exclusions to contain 67, the fixed primes of the source, all primes of 1632, and all prime divisors of
\[
             845\cdot844\cdot(845-2401)\cdot(32\cdot845+343).
\]
Let \(M\) be the product of primes outside this enlarged set where \(v_p(\rho)\) is odd. This choice does not exclude the variable support of a scale or any prime depending on \(L\). The scalar tests show \(P_LM^k\mid r\), with \(P_L=67^{(k-1)L+1}\). Every prime in the reduced scalar height radical of \(\beta\), outside these exceptions, occurs in \(M\): a denominator prime of \(\beta=1632X^2+2477\) has even denominator depth and an odd finite contact gives an odd valuation of \(\rho\). This follows directly from the original scalar and its fixed square-class rescaling. The five-contact height bound and \(\beta=1632\tau+845\) therefore give \(h(\tau)\ll1+M^{7/3}\), uniformly in \(L\). [Five-contact height estimate, equations baseheight and logbase](../../few_variables27/explicit27_20261110_v19.tex) · [Finite-contact and denominator treatment, section before Local tests](../../few_variables25/four_contact_scalar_20261119_v78.tex)

If \(p\mid A\), then \(\beta\equiv845\bmod p\). The squareclass of \(\rho\) is that of \(7\cdot67^L\beta(\beta-1)(\beta-2401)(32\beta+343)\), because \(T_L\) and the other omitted factors are rational squares. Therefore \(\gcd(A,M)=1\). In addition \(67\nmid A\): in lowest terms \(X=a/b\) gives \(A=a^2+b^2\), coprime to \(b^2\), and \(-1\) is a nonsquare modulo 67. Condition (4) says \(A\mid c\). The pairwise coprime divisors yield
\[
          A P_L M^k\mid c,\qquad
          U\ge H+\log P_L+k m,\qquad
          U=\log B,\quad H=h(\tau),\quad m=\log M .
\]
[The four-contact formula for \(\rho_*\)](../../few_variables25/bb_product_degree_transfer_20261123_v88.tex) · [The square multiplier defining \(\rho\)](../../pole_parameters/mixed_class_simultaneous_20261125/README.md)

At either ordinary slope the [explicit ten-contact estimate, equation tenheight](../../few_variables27/explicit27_20261110_v19.tex) gives \(h(t_i)\ll M_i(1+\log M_i)^2\). Indeed each actual list is the translate by \(\sigma_i-4i\) of the exact ten positions in that estimate. Apply it to \(t_i-\sigma_i+4i\). Translation affects height by a constant and preserves the contact arguments at every prime outside the fixed denominator primes. Omitting any further fixed set multiplies an old squarefree radical by at most the product of that set, also absorbed in the constant. If an argument is an exceptional contact its height is bounded, and the corresponding estimate is unnecessary; the original guards exclude vanishing contact weights. This argument uses the two original five-position subsets separately: outside a fixed collision set their radicals have product \(M_i\). Their individual projective height bounds \(C M_5^2(1+\log M_5)^2\) give the stated log-square by geometric mean. The constants are independent of the rational scales and of \(L\). [Mixed-list translation and the fixed exceptional primes](../../pole_parameters/mixed_class_simultaneous_20261125/README.md)

When \(N_0\ne0\), every reduced ordinary prime outside \(M\) divides \(N_0\), so \(M_i\le M|N_0|\). From \(|N_0|\le2B e^H\), the aggregate bound and \(h(\rho)\ll1+H+\log B\) give
\[
             U\le H+m+2\log(1+U)+O_k(1).
\]
Here \(H,m\le U\) by the preceding lower bound, and the additive height of \(\rho\) is dominated before taking logarithms. First absorb \(2\log(1+U)\le U/2+O(1)\) to get \(U\ll_k1+H+m\). Then \(H\ll 1+M^{7/3}\) gives \(\log(1+U)\le(7/3)m+O_k(1)\). Combining the upper and lower bounds proves
\[
               \log P_L+(k-1)m\le(14/3)m+O_k(1).
\]
This is impossible for \(k\ge6\) and all sufficiently large permitted \(L\), including when \(M=1\). The tag is fixed before choosing the anchor. Integer completeness of (4) follows from the same ordered multiples as for (2), with \(\tau\mid m\) sufficient for the multiplier there.

Thus the retained arithmetic inputs suffice for the **linear** condition (4) with \(k=6\); the cubic condition (2) also works already at \(k=3\). A two-coordinate rational implementation of either sufficient condition remains open.

**Tag four.** One may take \(k=4\) in (4) by retaining the Euler factor in the original [v78 full-family modular bound, section Effective soundness for three arguments](../../few_variables25/four_contact_scalar_20261119_v78.tex). It states
\[
 h(q)<C_* R^2 {\cal E}(R)\log R,\qquad {\cal E}(R)=\prod_{p\mid R}(1+1/p).
\]
For each of the two individual projective five-contact blocks in an ordinary list, \(R\) divides a fixed constant times its exterior squarefree radical \(M_a\) or \(M_b\), as in the ten-contact proof cited above. The two exterior supports are disjoint and \(M_a M_b=M_i\). Multiplying the two inequalities and taking their square root gives
\[
 h(t_i)\ll M_i\sqrt{{\cal E}(M_i)}(1+\log M_i).
\]
Here \({\cal E}(M_a){\cal E}(M_b)={\cal E}(M_i)\), and the square root of \((C+\log M_a)(C+\log M_b)\) is at most \(C+\tfrac12\log M_i\). All exceptional primes and the rational translations contribute only fixed factors as above. If an odd squarefree \(b\) has \(s\) prime factors in increasing order, its \(i\)-th factor is at least \(2i+1\). Thus \(\log{\cal E}(b)\le\sum_{i=1}^s(2i+1)^{-1}\le \tfrac12\log(1+s)+O(1)\), with \(s\le\log b/\log3\). This also gives the required bound at \(b=1\). The logarithmic exponent in the ordinary estimate is therefore \(5/4\) in place of two. Repeating the preceding inequalities yields
\[
          \log P_L+\bigl(k-1-35/12\bigr)m\le O_k(1).
\]
For \(k=4\) the coefficient is \(1/12>0\). The linear mixed condition (4) thus suffices already at tag four, on precisely the same retained arithmetic inputs.
