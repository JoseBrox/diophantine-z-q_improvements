# A weighted trace removes the source clamp: 47 variables

The [binary-norm guard](binary_norm_guard_46.md) removes one guard witness under the same Vojta dimension.

**Conditional theorem.** Under the hypotheses of the [48-variable dimension-two construction](automatic_residue_48.md), a sum of 35 squares of integral quadrics in **47 total rational variables** has rational input projection \(\mathbb Z\). The degree is exactly four. The coefficient selection is qualitative.

Use the same five-root surface, canonical height comparison and affine exceptional reduction point as in the 48-variable proof. Choose its good prime \(q>11\) to split in \(K=\mathbb Q(\sqrt2)\), avoiding the finitely many denominators in the separately specified zero-input chart. There are arbitrarily large such primes. The contact geometry and its Vojta exceptional set are fixed before this choice. We replace the source square clamp by a local choice of weights in the elliptic trace.

## 1. Weighted source and automatic residue

For a fixed \(\lambda\in K\) whose two real embeddings lie in \((0,1)\), put
\[
 t_\lambda=\operatorname{Tr}_{K/\mathbb Q}(\lambda\,x(A)),
 \qquad M=B+8(X^8+(t_\lambda+6)X^2),
\]
where \(A=[m]R_0+T\) is the existing difference carrier and \(T\) belongs to its finite torsion group. As in the original source the actual scaled trace \(X^2 t_\lambda\) is quadratic in the retained coordinates, namely \(2\operatorname{Re}(\lambda hp)\) in the notation of the 43-coordinate receiver. The real embedding bound \(x_i\ge-(3\mp\sqrt2)\) implies \(t_\lambda+6\ge0\), so \(M\ge B\) for nonzero input.

Write the two normalized valuations above \(q\) as \(v_i\). Take \(q\) odd, good and prime to the order of the torsion subgroup, and let \(r_i\) be the order of the reduction of \(R_0\) in the \(i\)-th completion. Since the elliptic group has rational 2-torsion and \(q\) is large, the reduction-group order is even and is strictly between 0 and \(2q\), so it is prime to \(q\). In particular \(q\nmid r_i\). On the formal subgroup the logarithm is an isometry at this odd unramified good prime. If \(A\) lies in the formal subgroup, the local parameter depth is \(c_i+v_q(m)\), where \(c_i\) is the depth of \([r_i]R_0\). To see this, multiply \(A\) by the rational torsion exponent \(e\), a \(q\)-unit. This preserves formal depth, kills \(T\), and gives \([em]R_0\) with \(r_i\mid em\); the asserted formula follows by formal multiplication. If \(m=0\) a nonidentity torsion point cannot be formal. For nonformal \(A\) its abscissa is integral. Formal nonidentity \(A\) has \(v_i(x(A))=-2(c_i+v_q(m))\).

By weak approximation choose \(\lambda\) with the required real embeddings and
\[
 v_1(\lambda)=2c_1+1,\qquad v_2(\lambda)=2c_2+3.
\]
At either slot a nonformal contribution has strictly positive valuation. At two formal slots the contribution valuations differ by two, and are odd. Thus \(t_\lambda\) always has either strictly positive \(q\)-valuation (allowing zero trace) or an odd negative valuation. In particular there is no cancellation between the two weighted slots when either would produce a negative valuation.

Choose \(B\equiv1\bmod8\) in a residue class modulo \(q\) outside the image of
\[
 x\longmapsto -8(x^8+6x^2)\quad\text{on }\mathbb F_q.
\]
The image has size at most \((q+1)/2\) by evenness, and includes zero. If \(X\) has a \(q\)-pole, the \(X^8\) term has negative even valuation. When the weighted trace has a pole, its contribution \(X^2 t_\lambda\) has odd negative valuation and cannot tie it; when the trace is integral, \(X^8\) dominates the lower-degree terms. Thus \(M\) has a pole. If \(X\) is integral at \(q\), the weighted contribution \(X^2t_\lambda\) has either a pole or positive valuation; it cannot have valuation zero. In the latter case the prescribed choice of \(B\) makes \(M\) a unit. The zero-input chart has fixed \(hp\) with integral components at the two places by the initial exclusion of bad primes, so its weighted contribution vanishes modulo \(q\); its \(M\) is a unit too. Consequently
\[
 U=q/M\ne0,\qquad U\equiv0\bmod q
\]
on the nonzero-input chart and the canonical zero chart. For large \(B\), these charts have \(M>0\). The geometric map \(U=q/M\) has \(h(U)=h(M)+O(1)\).

Use \(L=M^2,\ k=K/L\), and the unchanged guard \(v_q(K-k_0L)\ge v_q(qL)\) from the 48-variable proof. The contact rows there are identical after replacing \(N\) by \(M\) in the affine expression \(S=L+qM+q^2\). The receiver scalar is now \(u=M^{10}g\). The row \(N=1+\delta M^2\) and its coordinate are gone.

## 2. Weighted trace height estimates

We justify using the eighth-power source estimates for the new weighted trace. Work over the fixed splitting field of the product of the two elliptic curves, and let \(D_1,D_2\) be the two abscissa polar fibers. The trace function
\[
 f=\lambda_1 x_1+\lambda_2 x_2
\]
has polar divisor \(2D_1+2D_2\) on the abelian surface; the only base point of this pencil on the surface is their intersection. In formal parameters \(u,v\) at that intersection, its expression is
\[
 f=\frac{\lambda_1 v^2+\lambda_2 u^2+u^2v^2h(u,v)}{u^2v^2}
\]
with \(h\) regular. On the first blowup, putting \(v=uw\), the two possible remaining indeterminacies occur at the simple nonzero roots of \(\lambda_1w^2+\lambda_2\); the function there is a regular parameter divided by \(u^2\) up to a unit. Resolving each ideal \((r,u^2)\) by two ordinary point blowups gives a morphism with reduced SNC polar support and polar multiplicities at most two. One can blow up Galois orbits of centers, so all models are over a fixed field. This is the weighted version of the [reduced-polar trace calculation](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/ff58c5a5a71c216596ad83016102ad4c1a3d43d0/computation/alpoge_linear_trace41_20261208/README.md).

For completeness, write \(P_m\) for the actual pair on the abelian surface. Its ample height is comparable to \(m^2+1\) on the finitely many torsion translates. On the fixed resolution the canonical divisor is effective with strictly positive coefficients on all exceptional divisors. The pullback of \(2D_1+2D_2\) differs from \(f^*(\infty)\) by an effective exceptional divisor bounded by a fixed multiple of this canonical divisor. An ample height of the lifted point is \(O(m^2+1)\), since the inverse birational map is fixed. Ordinary fixed-field Vojta on the resolution therefore makes the exceptional error at most \(\epsilon(m^2+1)+O_\epsilon(1)\) after scaling \(\epsilon\). The exceptions project to proper subsets meeting the dense cyclic orbit in finitely many points on each torsion translate by Mordell–Lang, as in the retained source. Taking \(\epsilon\) sufficiently small shows \(h(t_\lambda)\gg m^2-O(1)\).

At good primes outside the coefficient support of \(\lambda\), an odd denominator depth of \(t_\lambda\) requires a simultaneous pole of the two abscissae: a single pole, or a dominant pole of unequal depth, has even valuation. The log radical of simultaneous poles is bounded by the exceptional height on the first blowup, by the local minimum formula for that blowup. Its canonical divisor is the exceptional divisor. Vojta with empty boundary, the same orbit argument and the height lower bound for \(t_\lambda\) just proved give
\[
 \sum_{f_p>0,\ f_p\ {\rm odd}}\log p\le\epsilon h(t_\lambda)+O_\epsilon(1),
 \qquad f_p=v_p(\operatorname{den}t_\lambda).
\]
On the full resolution apply truncated Vojta to the reduced SNC polar divisor. Its height is at least \(h(t_\lambda)/2-O(1)\) since all multiplicities are at most two; the canonical divisor is effective. The fixed-field normalized truncated count is at most \(\log\operatorname{rad}(\operatorname{den}t_\lambda)+O(1)\). Hence
\[
 \log\operatorname{rad}(\operatorname{den}t_\lambda)\ge(1/2-\epsilon)h(t_\lambda)-O_\epsilon(1).
\]
Subtract twice this inequality from the denominator height, using the odd-depth estimate at depth one, to obtain \(\sum_{f_p\ge3}(f_p-2)\log p\le3\epsilon h(t_\lambda)+O_\epsilon(1)\). All these applications are on surfaces, and their models, exceptions and constants are fixed after \(q,\lambda\) but before the final choice of \(B\). The contact exception was already fixed independently.

These are precisely the two trace estimates and the index-height comparison used by the original eighth-power source. Its cancellation at a denominator prime of \(X\) still requires \(f_p=6v_p(\operatorname{den}X)\), since the source rows and the shift by 6 are unchanged. Repeating the rational height calculation of [the parent, §1](README.md) with \(t_\lambda\) gives \(h(X)\le.13h(M)+O(1)\), \(d_M=\log\operatorname{rad}(\operatorname{den}M)\le.51h(M)+O(1)\), and a false-input upper bound \(.196h(M)+O(\log(h(M)+2))\) for the positive odd comparison primes with \(M\) integral.

## 3. Soundness, completeness and width

As in the 48-variable proof, let \(R\) count the odd primes of \(g\) with \(U,k\) integral. With \(M\) also integral, multiplication by \(M^{10}\) preserves positivity of each such odd valuation, so the weighted source comparison applies. Charge the remaining primes to \(d_M\). Thus
\[
 R\le(.196+.51)h(M)+O(\log(h(M)+2))
    =.706h(U)+O(\log(h(U)+2)).
\]
The unchanged contact lower bound off the exception is \(R\ge(1-4\eta)h(U)-O(1)\) for any fixed \(0<\eta<1/20\); the chosen residue guard avoids the exception. Large \(B\) therefore excludes every nonzero false input.

For any integer fix the canonical point chart and weighted \(M\) first. Use exactly the finite-residue packet of the 48-variable proof; exclude the support of \(M\) from the selected primes. The factor \(M^{10}\) is a positive square, preserves every selected valuation \(1\), and is fixed before choosing arbitrarily deep denominators at 2, 7 and the other prepared primes except \(q\), and large positive real slope. At \(q\) the contact is a unit before the square factor, so its valuation is even, which is sufficient for the unchanged BB preparation. The same normalizer and final BB rational witnesses complete the lift. The residue packet can also be taken directly from [Sun, arXiv:2610.20691v5, Proposition 10.2](https://arxiv.org/html/2610.20691v5#S10): at the prescribed \(q\)-pair choose a norm lift for each nonzero form value avoiding \(N(1\pm\pi)=0\bmod q\); there are at most four forbidden members of each Gaussian norm fiber. The other fixed rays and deep denominator conditions are unchanged and combine by CRT.

The original 38 coordinates and 28 rows are retained. The six new source/contact coordinates are \(X_4,M,L,K,Q,P\); there are three guard witnesses. There are three new source rows, three contact rows (including the existing receiver scalar), and one guard row. The total is 47 coordinates and 35 integral quadric residuals after clearing fixed coefficient denominators. Only the original input-square row uses literal \(X\), so its squared sum has exact degree four and coefficient one on \(X^4\). Run `node check47.mjs` for the exact compilation, contact-identity checks and dual expansions at illustrative coefficient tuples.
