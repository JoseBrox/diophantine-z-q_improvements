# An isogeny-uniform odd-zero height bound

Retain the hypotheses and generic coefficient condition of the [odd-zero theorem](../odd_divisors_elliptic_trace_20261211/README.md#an-ample-version). In particular \(r=\alpha x_1+\beta x_2+c\) on a product of elliptic curves, with distinct finite branch triples after the indicated affine change of coordinates. Let \(\pi:A'\to E_1\times E_2\) be any finite isogeny in characteristic zero and pull \(r\) back to \(A'\). Fix \(f\ne0\) in the function field of \(A'\) and even \(N\ge4\). Write \(D\) for the reduced good odd-zero divisor of \(f^N+r\), \(L=(f)_\infty\), and \(R=(r)_\infty\) with its full multiplicities.

**Result.** On the conjugate cyclic ray of the original twisted elliptic product, and on every isogenous lift of that ray, the symmetric canonical heights satisfy
\[
  \widehat h_D\ \ge\ \frac{N-4}{1+16N/(N-2)}\,\widehat h_L .
\]
In particular at \(N=10\) the coefficient is \(2/7>1/4\). No uniform sextic coefficient above \(1/4\) is asserted, and the bound is not a completed receiver or a variable-count improvement.

## A four-differential inequality

Factor each projection \(A'\to E_i\) through its connected elliptic kernel and then through an isogeny of degree \(m_i\). Let \(V,H\) denote the two connected fibre classes in that order, and \(k=V\cdot H>0\). Then \(R=2m_1V+2m_2H\) numerically. Choose an ample irreducible component \(C\) of \(D\), provided by the cited theorem, and write \(d_1=C\cdot V,\ d_2=C\cdot H\). On the smooth normalization of \(C\), the maps to \(E_1,E_2\) have degrees \(m_1d_1,m_2d_2\). We will show that with \(a_N=(N+2)/(N-2)\),
\[
 m_1d_1+m_2d_2\ \le\ 4(a_N+1)\frac{d_1d_2}{k}.            \tag{1}
\]

Normalize invariant one-forms \(\omega_i\) on \(E_i\) so their formal primitives \(u,v\) at the origins satisfy \(x_1=u^{-2}+O(1)\), \(x_2=v^{-2}+O(1)\). This follows from the pole expansion in the Weierstrass parameter and their odd formal logarithms. We use the pullbacks to the normalization of \(C\) of the four forms
\[
 \omega_1,\quad \omega_2,\quad \omega_1+\gamma\omega_2,\quad
 \omega_1-\gamma\omega_2,\qquad \gamma^2=-\alpha/\beta .
\]
They are all nonzero: an ample irreducible curve generates the abelian surface after translation, so the induced map from its Jacobian is surjective and pullback of invariant forms is injective. Each has \(2g-2\) zeros counted with multiplicity, for \(g\) the genus of the normalization.

At a point of the normalization lying over the polar locus, let \(e_i\) be the order of the corresponding formal primitive if the projection is at its origin, and zero otherwise. Call \(e_1+e_2\) its total pole exposure. The sums of the two kinds of exposure over the curve are \(m_1d_1,m_2d_2\). The identity \(f^N=-r\) on \(C\) implies the following bounds.

* If only one projection is at its origin, or the positive orders are unequal, \(r\) has pole order twice the larger positive order, so that order is at least \(N/2\). The two projection differentials have combined vanishing at least \(e_1+e_2-2\) if both are present, or \(e_1+e_2-1\) if there is just one. In the first case \(e_1+e_2\ge N/2+1\), so \(a_N\) times the combined vanishing pays the total exposure. It does so in the second case as well. If the two orders are equal with \(2e_1\ge N\), the same projection bound suffices.
* If the orders are equal to \(e<N/2\), \(r\) is regular: a pole would have order at most \(2e<N\), impossible for \(f^N\). From \(r=\alpha/u^2+\beta/v^2+O(1)\) it follows that \((u-\gamma v)(u+\gamma v)\) vanishes to order at least \(4e\). One factor has order exactly \(e\), so the other has order at least \(3e\). The corresponding mixed differential vanishes to order at least \(3e-1\ge2e\), paying the full exposure in this case.

Consequently the weighted sum of the vanishing orders of the four forms, with weights \(a_N,a_N,1,1\), dominates all pole exposures. It gives \(m_1d_1+m_2d_2\le2(a_N+1)(2g-2)\). Adjunction on the abelian surface gives \(2g-2\le C^2\). By the Hodge index theorem the class \(C-(d_2/k)V-(d_1/k)H\), orthogonal to the ample class \(V+H\), has nonpositive square. Hence \(C^2\le2d_1d_2/k\), proving (1).

## Transfer to the original height ray

Choose an isogeny \(\sigma:E_1\times E_2\to A'\) and an integer \(j>0\) with \(\pi\sigma=[j]\), \(\sigma\pi=[j]\). Such a choice follows by taking a multiplication map killing the finite kernel. On the first elliptic factor \(\sigma\) lands in the connected subgroup of class \(H\), with degree \(j^2/(m_1 k)\): the composition to \(E_1\) is \([j]\), and the restriction of \(\pi_1\) to \(H\) has degree \(m_1 k\). Similarly the second factor maps with degree \(j^2/(m_2 k)\) onto the subgroup of class \(V\). For any lift \(P'\) of \(P\), the identity \(\sigma(P)=[j]P'\) gives
\[
  \widehat h_C(P')=j^{-2}\widehat h_{\sigma^*C}(P).
\]

On the [conjugate ray for the twisted product](../odd_divisor_height_20261211/README.md#height-consequence-on-the-original-product), all cross pairings vanish and the two elliptic canonical heights are equal. Specifically for \(P=(P_1,P_1^\sigma)\) over the real quadratic field of that construction, the auxiliary involution fixing the field and the CM endomorphisms negates the transported second point; this kills the pairing for every geometric cross homomorphism, regardless of the field of definition of \(A'\) or \(C\). If the common height is \(h_0\), the diagonal contribution for \(C\) is \(h_0(s+t)\), with \(s=d_2/(m_1 k)\), \(t=d_1/(m_2 k)\), whereas \(\widehat h_R(P')=4h_0\). Inequality (1) becomes \(1/s+1/t\le4(a_N+1)\); thus \(s+t\ge1/(a_N+1)\) by the arithmetic-geometric mean inequality. The rest of the effective divisor \(D\) is nef, so
\[
 \widehat h_D(P')\ \ge\ \frac{N-2}{8N}\widehat h_R(P').
\]
If the two heights are not equal but the cross pairings still vanish, (1) separately bounds \(s,t\ge1/[4(a_N+1)]\), giving the weaker coefficient \((N-2)/(16N)\).

Combine either coefficient with the [nef inequality](../odd_divisor_height_20261211/README.md) \(D+2R-(N-4)L\) nef and nonnegativity of nef canonical heights. This gives the asserted result; in the unequal-weight case the coefficient is \((N-4)/(1+32N/(N-2))\), already above \(1/4\) at \(N=14\). At \(N=6\) the equal-weight coefficient is \(2/25\). More precisely, combining \(D\ge R/12\) on the ray with \(D\ge2L-2R\) using weights \(77/80,3/80\) gives \(\widehat h_D\ge(3/40)\widehat h_L+(1/192)\widehat h_R\). This already exceeds the \(1/16\) coefficient of the [existing modulus-\(p^{16}\) comparator](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/papers/conditional_few_variables/arbitrary_precision_pair_20261209/README.md), whose higher precision does not add a free variable at unrestricted degree. Thus this numerical comparison does not require increasing the sextic source exponent. The transfer from this height to retained simple primes at the actual contact boundary and the other ambient exceptional branches remain separate obligations. For fixed isogeny, divisor, and ray, ordinary divisor heights have the usual lower-order \(O(1+|m|)\) correction at index \(m\).

## A vertical specialization criterion

Here is a precise way to use the sextic margin without a toric height bound. Suppose the original ray points are over a fixed number field, and all lifts in question come from the fixed isogeny. Their residue fields have bounded degrees and are unramified away from a fixed finite set: spread the isogeny to a finite étale morphism of good proper models and pull back the sections given by ray points. Hence the fields have bounded discriminant, by the local discriminant bounds in bounded degree and Hermite's theorem. For a finite union of extra fixed étale isogenies the same argument applies.

Assume truncated Vojta in dimension two for these bounded-degree lifts on a fixed log resolution of the zero and pole supports and on its empty-boundary version. Blow up intersections and bad specialization points of the supports so a good simple strict hit of \(D\) outside the exceptional divisors meets only the corresponding odd-zero component. Let \(E_j\) be the exceptional divisors. Their positive canonical discrepancies and empty-boundary Vojta bound \(\sum h_{E_j}\le\epsilon h_R+O(1)\) off the exceptional locus: an ample height upstairs is bounded above by a constant times \(1+h_R+\sum h_{E_j}\), and the exceptional term can be absorbed by taking a sufficiently small Vojta error. This bounds the cost of discarding reductions on the exceptional divisors. Apply truncated Vojta with the reduced strict transform of \(D\) as boundary; the inequality \(1_{w=1}\ge2\,1_{w>0}-w\) for local multiplicity \(w\) converts the truncated count to a simple-hit count. Since the ordinary count is at most the divisor height, and the difference between the pulled-back and strict heights costs only exceptional heights, the normalized logarithmic weight of clean simple hits is at least \(h_D-\epsilon h_R-O(1)\) for any sufficiently small fixed \(\epsilon>0\), after removing proper closed loci.

Suppose in the application \(X=f(P')\) and \(f(P')^6+r(P')\) are rational and the contact rule consumes every good rational prime below such a clean odd-zero hit (apart from fixed primes). Then \(X\ne m\) cannot persist for unbounded indices on the ray with a modulus-\(p^{16}\) comparator. Indeed each rational prime has total weight at all places above it at most \(\log p\) in the normalized count, and their sum is at most \(h(X-m)/16\). The lower bound proved above is \((3/40)h_L+(1/192)h_R-\epsilon h_R-O(1+|m|)\), and \(h(X-m)\le h_L+O(\log(2+|m|))\) for a fixed rational map, where \(m\) is the compared index on the ray. Both coefficients leave strict slack. Proper closed exceptional images in the original abelian surface meet the conjugate cyclic ray only finitely by Mordell–Lang: no nontrivial elliptic subgroup can contain a finite-index subray, by the same cross-homomorphism involution used above. Thus this criterion treats the vertical height comparison. Whether a given contact chart supplies the required sign and prime-transfer rule is a separate hypothesis, not a conclusion of this criterion.

References: [Milne, *Abelian Varieties*](https://www.jmilne.org/math/CourseNotes/av.html), on isogenies, Jacobian generation and canonical polarization classes; [Silverman, *The Arithmetic of Elliptic Curves*](https://doi.org/10.1007/978-0-387-09494-6), on Weierstrass formal expansions and canonical heights. The geometric comparison uses only Riemann–Hurwitz, adjunction and the Hodge index theorem in addition to the cited odd-zero theorem.
