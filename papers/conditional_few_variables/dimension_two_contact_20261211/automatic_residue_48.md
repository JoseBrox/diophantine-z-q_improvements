# Automatic source residue: 48 variables in Vojta dimension two

The [weighted-trace construction](weighted_trace_47.md) removes one further coordinate. The finite-residue packet below is also stated in [Sun, v5, Proposition 10.2](https://arxiv.org/html/2610.20691v5#S10).

**Conditional theorem.** Under the same fixed-degree Vojta and retained elliptic and BB inputs as in the [50-variable construction](README.md), there is a defining polynomial for \(\mathbb Z\) in \(\mathbb Q\) with **48 total rational variables and exact degree four**. The polynomial is a sum of 36 squares of integral quadrics. The parameter choice is qualitative.

This construction uses the finite-residue version of the prime packet proved in §4 below. It does not assume that a residue condition is part of the statement of Sun's Theorem 4.1.

## 1. Contact surface and quadratic rows

Use the same 38-coordinate carrier, receiver and pole system, and the same eighth-power source \(M=B+8(X^8+(t+6)X^2)\) as in §1 of the parent proof. The new contact surface has finite root sections
\[
 r_1=1+U+U^2,\quad r_2=-1-U-U^2,\quad
 r_3=1+U+6U^2,\quad r_4=-1-U+2U^2,\quad
 r_5=10+8U^2 .
\]
Write \(g=\prod_{i=1}^{5}(k-r_i(U))\). In \(\mathbb F_2\) take the double cover defined by \(y^2=g\). Its branch divisor is the five graphs and the negative section \(C_\infty\), of class \(5H+C_\infty\), where \(H=C_\infty+2F\). There is no vertical branch at infinity of \(U\), since the transition divides the defining product by \(U^{10}\).

At \(U=0\) there are two disjoint order-two tangent pairs, \((1,3)\) and \((2,4)\), giving \(A_3\) singularities on the cover. The other collisions of the first four graphs are transverse: their difference polynomials, up to sign, are \(2+2U+2U^2\), \(2+2U+4U^2\), \(2+2U+7U^2\), and \(2+2U-U^2\), all separable. Any triple among those graphs would contain one of the tangent pairs, and neither point over \(U=0\) is triple. The differences with the fifth graph are \(9-U+7U^2\), \(11+U+9U^2\), \(9-U+2U^2\), \(11+U+6U^2\); their discriminants are respectively \(-251,-395,-71,-263\). They are irreducible over \(\mathbb Q\), and none is proportional to a nontangent difference of the first four graphs, which are also irreducible. Thus there are no other triple intersections. At \(U=\infty\) the five rescaled root values are distinct. These facts also show that all finite roots are distinct for rational \(U\ne0\).

All singularities are \(A_1\) or \(A_3\), hence the smooth resolution \(Y\) is crepant. As in the parent proof its canonical class is the pullback of \(H-F\). The surface, choice of ample error and Vojta exceptional set are fixed before any guard constants.

We will choose a good prime \(q\) and a positive integer \(\delta\) with \(-\delta\) a nonsquare unit modulo \(q\). Put
\[
 N=1+\delta M^2,\quad L=N^2,\quad U=q/N,\quad k=K/L .
\]
Only \(M,N,L,K\) are stored, not \(U,k\); \(N\) never vanishes. The contact coordinates are realized by the following quadratic rows, with \(S=L+qN+q^2\) an affine expression:
\[
 Q=K(K-4q^2)-S(S+q^2),\qquad
 P=Q^2-q^4(K+4S)^2,\qquad
 u=P(K-10L-8q^2).
\]
Indeed the homogenized factors \(K-Lr_i(U)\) for the first four roots are \(K\pm S\) and \((K-4q^2)\pm(S+q^2)\). The four-factor expression is the difference of the squares of \(K(K-4q^2)-S(S+q^2)\) and \(K(S+q^2)-(K-4q^2)S=q^2(K+4S)\). Hence the retained receiver scalar is \(u=L^5 g=N^{10}g\). In particular \(\mathbb Q(\sqrt u)=\mathbb Q(\sqrt g)\) for \(u\ne0\).

## 2. Soundness and exception removal

At every rational \(M\), \(v_q(N)\le0\): if \(M\) is integral then \(N\) is a unit by the choice of \(\delta\), and if \(M\) is nonintegral its square term dominates. Thus \(U\) is always \(0\bmod q\), while \(U\ne0\) over \(\mathbb Q\). The fixed degree-two map \(M\mapsto q/(1+\delta M^2)\) gives \(h(U)=2h(M)+O(1)\), uniformly in \(B\).

Project the proper closed Vojta exceptional set to \(\mathbb F_2\), descend by a finite union of conjugates if needed, and discard any components contained in the fiber \(U=0\). All discarded components are irrelevant to actual witnesses. The remaining set meets this fiber in finitely many points. Choose \(q\) sufficiently large and good, greater than 11, and choose a finite residue \(k_0\bmod q\) avoiding that intersection and the values \(0,1,-1,10\). Enforce \(v_q(k-k_0)\ge1\) by the [three-witness homogeneous quadratic fixed-prime test](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/51bb61362187ae76bc130c65b66dd26976613448/papers/local_tests/finite_set_integrality_quadratic_20261211/README.md) on \(K-k_0L\) relative to \(qL\). This forces reduction to the chosen point \((0,k_0)\), and hence avoids the exceptional set. No square-root or division register is needed in the guard.

Let \(R\) denote the log radical of odd valuations of \(g\) at good primes where both \(U,k\) are integral. They are necessarily positive. If \(M\) is also integral at such a prime, then \(N\) is integral, so \(u=N^{10}g\) still has positive odd valuation at that prime. The comparison and discard argument of (1) in the parent proof bounds the corresponding sum by \(.196h(M)+O(\log(h(M)+2))\) for \(X\ne0,m\). Charge every other prime in \(R\) to the denominator radical of \(M\), at most \(h(M)\). Thus
\[
 R\le 1.196h(M)+O(\log(h(M)+2))
   =.598h(U)+O(\log(h(U)+2)).
\]
The lower bound (4) of the parent proof applies to \(g\) on this cover unchanged: poles of \(k\) with \(U\) integral are paid for by \(C_\infty\), and poles of \(U\) by its denominator radical. With \(\eta<1/20\) it gives \(R\ge(1-4\eta)h(U)-O(1)\), whose leading coefficient exceeds \(.8\). The guard puts all actual affine points off the exception. Since \(h(M)\ge\log B\) for nonzero input, sufficiently large fixed \(B\equiv1\bmod8\) excludes every false tuple. The prime-3 guard of the unchanged receiver excludes \(u=0\) for nonzero inputs, as before.

## 3. Integer witnesses and degree

Fix the canonical integer chart, including the zero-input chart when applicable, before choosing the prime packet. Now \(M,N,L,U\) are fixed. Choose \(B\) large enough that on the canonical charts \(0<U<1/2\), so the five roots are nonzero and distinct. Take a fixed denominator dilation \(D\) with \(D^2r_i(U)\in\mathbb Z\); it can be coprime to \(q\) since the roots are \(q\)-integral. Prepare deep denominators at 2, 7 and all other required finite places **except** \(q\). Use the six positions
\[
 A,\quad A-D^2r_i(U)w^2\quad (1\le i\le5),\qquad
 k=A/(Dw)^2 .
\]
The first prime is auxiliary. Invoke the packet of §4 with \(w\equiv1\) and \(A\equiv D^2k_0\bmod q\). All six forms are units there by choice of \(k_0\), which guarantees the guard.

Choose the selected primes away from the support of \(N\). Exactly five primes are consumed; each has valuation one in \(g\) and in \(u\). All other valuations are even because \(g\) is the product of those five primes over \((Dw)^{10}\) and \(N^{10}\) is a square. Deep denominator preparation away from \(q\) and large real \(k\) make \(1/u\) small as before. At 2, \(u\) is a square since the selected primes are \(1\bmod8\). The valuation of \(u\) at \(q\) is even; no deep-pole preparation is required there. The unchanged ordered index refinements and receiver then realize the prepared BB scalar with square reduced denominator, real value in \((0,1)\), and deep dyadic class seven. Use the same BB realization last.

The 38 retained coordinates and 28 quadrics are as in the parent proof. Add seven coordinates \(X_4,M,N,L,K,Q,P\), and three guard witnesses. There are four power/source rows, three contact rows (including the existing output \(u\)), and one homogeneous guard row. The total is 48 coordinates and 36 quadratic residuals. After clearing constant denominators the squared sum has coefficient one on \(X^4\), since only the input-square row uses literal \(X\). Run `node check48.mjs` to reproduce the row and identity checks. Numerical fixtures are illustrative, not defining parameters.

## 4. One fixed admissible residue in the compatible prime packet

We spell out the modification of [Sun, arXiv:2610.20691v2, §§5–6](https://arxiv.org/html/2610.20691v2#S5) to retain a prescribed residue of both variables at a single sufficiently large odd prime \(q\). The original base Gaussian rays at 2, 7 and any other fixed primes distinct from \(q\), fixed denominator divisibilities prime to \(q\), and the ordered comparison requirements are unchanged. Where the application needs both adjacent orders coprime to \(q\), retain that actual avoidance condition rather than fixing the Gaussian generator to \(i\bmod q\). The retained curve has twist parameter \(3-\sqrt2\) of norm \(7\), so the two reductions at the selected primes have the two adjacent Gaussian norms; the base rays determining this and their 2-adic depths are unchanged.

Fix the integer coefficients \(c_i\) of all the forms \(A+c_i w^2\) and fix a pair \((a_q,w_q)\bmod q\) for which all these forms are nonzero. In Sun's notation take \(L_1=11\), omit \(q\) from the base modulus \(H_0\), and take the finite tail cutoff \(J\ge q\), so \(q\) appears among the additional norm-fibre primes \(T_J\). At \(q\) keep the specified norm \(s_i=a_q+c_i w_q^2\) at each position. Lemma 6.1 counts the Gaussian lifts over each nonzero norm residue and excludes at most four, out of \(q-\chi(q)\). Thus positive local density remains, uniformly in the chosen nonzero norms. This applies also if coefficient differences vanish modulo \(q\); their pairwise distinctness is needed over the integers and all the local forms here are units.

In the \(W\)-trick proof of Proposition 5.1, restrict the admissible pairs \((b,c)\bmod W\) in (5.13)–(5.15) to those reducing to \((a_q,w_q)\bmod q\). The counting estimate used in (5.13)–(5.15) is uniform over the admissible pairs; the bound on total error after summation is unchanged or smaller, since the total admissible mass is bounded by the unrestricted mass. In the leading Euler product used in Proposition 6.2 this replaces the ordinary local average at \(q\) by one fixed positive term, with the above lower bound on its norm-fibre density. The remaining new-prime factors are kept in full. Consequently the weighted lower bound still has a positive fixed constant times \((\log J)^{-4k}\) for \(k\) positions. The constant may depend on the prescribed pair and on \(q\), but not on \(J\).

Finally the upper bound for order collisions at primes \(>J\) (Proposition 4.3) applies to the restricted count because it applies before imposing the extra residue. Choose the fixed \(J\) large enough for the same comparison of \(1/(J\log J)\) with the lower-bound constant times \((\log J)^{-4k}\), then follow the scale order of §6.1. The positive weighted remainder has the required self- and cross-order avoidance, including \(q\), and retains the prescribed pair. The small parameter makes the real slope arbitrarily large, as in the original theorem. The modification imposes neither a prime-tuple conjecture nor a fixed norm restriction at the infinitely many primes of the tail.
