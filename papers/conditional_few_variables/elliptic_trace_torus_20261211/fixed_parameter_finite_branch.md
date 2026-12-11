# A fixed finite contact branch is enough for the paired receiver

The result below is conditional and modular. It treats a finite **preassigned** list of stationary rational contact graphs, not arbitrary moving exceptional contact points.

Take a \(\mathbb Q\)-simple abelian trace surface \(A\), the rank-one carrier points \(mR\) on it, and \(\Phi=X^6+r(mR)\) with weighted two-abscissa trace \(r\). Fix \(s>0\) rational. For each of the chosen stationary graphs write \(zy=U^2\), with nonzero rational functions \(z,y\) of \(U\), \(U=u_0+1/\mu\) and \(\mu=\Phi/s\). Let \(Q=-(z^2-a^2)(y^2-b^2)\), \(a,b>0\) rational with \(ab\) nonsquare. Work on the valid chart of the paired receiver, with nonzero \(Q,\Phi\), where a retained positive odd \(\operatorname{ord}_p(\Phi^2Q/( \Phi^2Qy^2-1)^2)\) is consumed and gives \(X-m\in p^{4N+4}\mathbb Z_p\). More generally use the actual sign normalization \(u/(uy^2-1)^2\) with \(u=\Phi^2Q\), at the places where its verified rule converts odd contact order into positive odd order.

Assume the fixed carrier, trace pole-depth and simultaneous-pole estimates, the \(\mathbb Q\)-simple surface and dense-ray Mordell–Lang inputs, and the bounded-degree truncated Vojta inequalities in dimensions at most three. The trace weights are chosen with the leading-pole noncancellation of [the ample odd-divisor theorem](all_shift_trace_nonsquare.md). Require each graph to have a finite nonzero odd value \(\lambda\) in the \(\mu\) coordinate, and enough such values so that for every fixed \(m\) that needs to be treated, at least one satisfies \(r(mR)-s\lambda\ne0\). Graphs without a finite nonzero odd value in the chosen coordinate are not covered here. If no odd branch is over \(U=\infty\), existence of a finite value is given by the [odd-contact theorem](odd_contact_branching.md).

**Conclusion.** With the geometry and coefficients fixed first, the receiver precision can be chosen large enough that on the listed graphs all witnesses with \(X\ne m\) have bounded \(h(X)\) and bounded \(|m|\). Thus at most finitely many false rational inputs occur on this part of the receiver. This is not a proof of completeness or a variable count.

## Good primes and the ambient height estimate

At a good prime \(p\), outside the fixed supports of \(s\), the branch expansions and the conjugate branch discriminant, let \(\Phi-s\lambda\) have positive odd valuation at a place of the fixed splitting field. Then \(\mu-\lambda\) has that same valuation. The order of \(Q\) is the product of this depth and the odd order of its fixed branch, so it is odd. The unramified normalization and \(Q\in\mathbb Q\) identify this with the rational \(p\)-valuation. A finite \(U\) at which \(z\) or \(y\) has a pole has even contact pole order (\(zy=U^2\) forces the other to vanish), so a finite nonzero \(\mu\)-branch is an odd zero and an exact hit is outside the noncontact chart.

For an orbit \(\{\lambda_j\}\) adjoin the square roots of all \(\Phi-s\lambda_j\). The [fixed-parameter general-type theorem](positive_log_genus_bigness.md) applies to the resulting dimension-three cover of \(A\times\mathbb P^1_X\). Its field points have bounded degree. Away from the fixed field discriminant and 2, the normalized discriminant is at most \(\tfrac12\log p\) per rational prime, supported at primes with an odd radicand valuation. Negative odd order comes only from the weighted trace poles or a trace/\(X^6\) pole tie of depth at least six, since \(s\) is a unit. The pinned trace excess estimates give this part arbitrarily small coefficient compared with \(h_A\), plus an additive constant. Bounded-degree Vojta therefore gives a positive lower bound
\[
 R=\sum_{p\ \mathrm{consumed}}\log p
     \ \ge\ c\,(h(X)+h_A)-O(1)
\]
outside a proper closed subset, for some \(c>0\). The constants are fixed by the geometry, not by \(N\) when the jet change has only its established finite-place effect.

## The proper exceptional subsets

Project a proper exceptional subset to \(A\times\mathbb P^1_X\) and take rational Zariski closures of actual rational points. These have dimension at most two. If not dominant over \(A\), they give finitely many \(m\) by Mordell–Lang on the dense cyclic ray. If dominant, their finite normalization over \(A\) is covered by the fixed base alternatives. In the ramified case the \(\mathbb Q\)-simple surface argument gives general type, and rational-point Vojta confines the carrier indices to finitely many. In the étale case the normalization is an isogeny after choosing a rational origin, and \(X\) is a rational function on this abelian cover. Indeterminacy points and rational points on distinct conjugate components go into lower-dimensional sets. On the fixed isogeny, an ample odd-zero divisor exists by the all-shift theorem (or \(X=0\) is already integral). Reduced-divisor Vojta on a resolution, with the established clean-hit and intersection estimates, supplies \(R\ge c'h_A-O(1)\) on the dense cyclic cosets. Also \(h(X)\ll h_A+1\) on this fixed graph. One can treat at least one usable branch this way; overlap with other conjugate factors at a zero is excluded by \(s\ne0\) and distinct \(\lambda_j\).

For each remaining fixed \(m\), choose the stipulated value with \(c_m=r(mR)-s\lambda\ne0\). The curve \(W^2=X^6+c_m\) has genus two. The bounded-degree curve inequality gives consumed odd mass \(\gg h(X)-O(1)\), up to a finite set and bounded-height inputs. Outside the fixed places negative odd orders cannot come from its poles, whose orders are even. This closes the fixed-index estimate.

## Precision and scope

With finitely many models, take the comparison precision after the positive height coefficients are fixed and larger than their inverse coefficients. The extra excluded primes are fixed. If \(X\ne m\), all the consumed primes divide the numerator of \(X-m\) to order \(4N+4\), so
\[
 (4N+4)R\ \le\ h(X)+\log(1+|m|)+O(1).
\]
Since \(h_A\asymp m^2+O(1)\) on the carrier, the preceding lower bounds make \(X,m\) bounded in height. Any finite false-input list can be appended without another coordinate if the final root variable fits the [monic reciprocal guard](finite_exclusion_guard.md); we do not assert this for an unchecked compiler.

The nonzero \(c_m\) condition is automatic if one chooses the real additive trace shift after a fixed finite branch list to stay above all real \(s\lambda\), since the real elliptic abscissae are bounded below. This choice cannot be used if the graph list depends circularly on that shift. An alternative at unrestricted degree is the odd-degree substitution
\[
 U=u_0+\frac{\mu(\mu+1)}{\mu^3+\mu+1}.
\]
It has three simple preimages of \(U=u_0\) at \(0,-1,\infty\); above every other \(U\) there is an odd-multiplicity preimage away from the endpoints. Hence two distinct odd \(U\)-branches always give two distinct finite nonzero \(\mu\)-branches, so at least one avoids any prescribed \(r(mR)/s\). This substitution changes the ambient contact geometry; it is not an assertion that the full canonical packet and compiler remain valid after the change.
