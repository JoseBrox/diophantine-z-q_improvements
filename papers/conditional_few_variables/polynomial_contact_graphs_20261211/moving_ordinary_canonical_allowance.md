# Ordinary canonical height on a fixed moving contact component

This note gives a sufficient height estimate for the [fixed-slope quartic candidate](fixed_slope_uniform_height.md). It can replace the logarithmic height argument on a fixed moving component when its ordinary canonical height is strong enough. In particular it requires no comparison between the resolved reduced boundary and pullback of \(F=B\). It does not dispose of that component's own Vojta exceptional set.

## Hypotheses and statement

Keep the weighted trace, fixed coefficient preparation, and paired comparison in the cited construction. Write \(S\) for the abelian carrier, \(H=1+h_S(P)\) for a fixed ample height up to normalization, and \(T\) for the shifted trace. On the cyclic ray \(\log(2+|m|)=O(\log(2+H))\). Let \(V\subset S\times\mathbf P^1_x\times\mathbf P^1_y\) be a fixed image component and \(Y\) a fixed smooth projective model of its quadratic contact cover, with the maps to this product resolved. A retained witness lifts to a point of degree at most two on \(Y\). It satisfies, on the real prepared chart,
\[
 F=x+y=B+C(X^4+X^2T),\qquad C=C_0\ell>0,\quad X\ne0,\quad
 F\ge C|X|^4 ,
\]
where \(B,C_0\) are fixed and \(\ell\) is the new coefficient prime. All geometric constants and source exclusions below are fixed before choosing \(\ell\). Assume
\[
 h_{K_Y}\ \ge\ \kappa\bigl(h(x)+h(y)\bigr)+cH-O(1),
 \qquad \kappa>25/28,\quad c>0
\tag{1}
\]
off a fixed proper subset.

For clarity, the particular source inputs used here are as follows.

* Outside fixed bad places, a trace pole at a single smooth elliptic axis has depth \(2r\) for some integer \(r\ge1\). With \(X\) a unit, \(F\) then has pole depth \(2r\), or \(2r-1\) at \(\ell\). The radical of the remaining simultaneous-axis trace-pole places with unit \(X\) is at most \(\epsilon H+O_\epsilon(1)\).
* At a good \(X\)-pole of depth \(d\), the pole depth of \(F\) is at least \(4d-L_p-\mathbf1_{p=\ell}\), where \(L_p\) is the tied-term cancellation allowance. Outside the fixed source exception, \(\sum_p L_p\log p\le(8/5+\epsilon)h(X)+\epsilon H+O_\epsilon(1)\). These statements are the weighted trace inputs of the cited fixed-slope argument; if simultaneous axes contribute errors to the pole-depth bound they are included in this allowance.
* At the finitely many fixed bad places, the corresponding \(4d\) pole contribution can be counted with loss \(O(1+\log(2+|m|))\), by the fixed-place cyclic trace bounds. The primes discarded there contribute only a fixed radical constant. At any usable odd contact prime the comparison implies \(X-m\in p^2\mathbf Z_p\). The normalized discriminant of the quadratic lift is at most one half of the full odd-contact mass plus a fixed constant.

Under empty-boundary degree-at-most-two Vojta on \(Y\), no false witness with \(X\ne m\) remains outside the fixed exclusions and the proper Vojta exceptional set of \(Y\), once \(\ell\) is sufficiently large in the allowed progression.

## Proof

Let \(R\) be the mass of usable odd contact primes, with weight \(\log p\); let \(E\) be the mass of discarded odd contact primes. Empty-boundary Vojta and the discriminant bound give \(R\ge2h_{K_Y}-E\) minus an arbitrarily small ample-height term and a fixed additive constant. That ample height is bounded above by a fixed multiple of \(h(x)+h(y)+H+1\) off another proper closed subset: the pullback of a product ample divisor is big since the map to the image is generically finite, then apply Kodaira's lemma to compare it to a fixed ample divisor on \(Y\). Reserve a small positive fraction of (1) for the ample error and for a final positive multiple of \(h(x)+h(y)+H\). The remaining multiple of (1) can still use a coefficient \(\kappa'\) strictly between \(25/28\) and \(\kappa\).

By the rational height inequality for addition, \(h(x)+h(y)\ge h(F)-\log 2\). Spend \(2\kappa' h(F)\) against the discard as follows. A discarded single-axis trace-pole prime with \(X\) a unit is paid for by its contribution to \(h(F)\), since the pole has depth at least one and \(2\kappa'>1\). The exceptional simultaneous trace poles with unit \(X\) cost only \(\epsilon H+O_\epsilon(1)\). A discarded prime with nonunit \(X\) is already counted in the numerator or denominator radical of \(X\). These radicals together cost at most \(2h(X)\).

The remaining contributions to \(h(F)\) include the archimedean value and the \(X\)-pole terms, disjoint from the single-axis costs just paid. Their sum is bounded below by
\[
 4h(X)-\sum_p L_p\log p
 -\mathbf1_{\ell\mid\operatorname{den}(X)}\log\ell
 -O(1+\log(2+|m|)).
\]
Indeed the archimedean term pays \(4\log^+|X|-O(1)\) (take \(C\ge1\)), and the finite \(X\)-pole depths pay the other part of \(4h(X)\) up to the stated losses. The \(\ell\) term is at most \(h(X)\). Multiplying by \(2\kappa'\) and subtracting the numerator and denominator radicals gives a remaining coefficient
\[
 8\kappa'-\tfrac{16}{5}\kappa'-2\kappa'-2=\tfrac{14}{5}\kappa'-2>\tfrac12
\]
on \(h(X)\). The arbitrary \(\epsilon\) errors are absorbed using slack in this strict inequality and in the remaining positive carrier-height coefficient; the \(\log(2+|m|)\) terms are absorbed using the same carrier-height coefficient. Thus \(R\ge(\tfrac12+\delta)h(X)+\delta'(h(x)+h(y)+H)-O(1)\) away from the listed exclusions for some fixed \(\delta,\delta'>0\).

For \(X\ne m\), the comparison gives \(R\le\tfrac12 h(X-m)\le\tfrac12 h(X)+O(1+\log(2+|m|))\). This forces a fixed bound on \(h(X)+h(x)+h(y)+H\), and hence on \(h(F)\), independently of \(\ell\). The inequality \(\log C\le\log^+|F|+4h(X)\), from real positivity and \(X\ne0\), contradicts \(C=C_0\ell\) for sufficiently large \(\ell\).

## A geometric sufficient condition for (1)

Suppose \(V\) is normal Cartier in the product with divisor class \(L\boxtimes\mathcal O(a,b)\), where \(a,b\ge1\) and \(L\) is ample on the abelian surface \(S\). Assume the restricted branch section of bidegree \((4,4)\), including the two contact infinities, is reduced in codimension one on \(V\), and the resulting normal double cover has canonical singularities. The flat double cover is normal by the codimension-one check and the depth condition for a finite locally free cover of a Cartier variety. Its dualizing sheaf is the pullback of \(K_V+\mathcal O(2,2)|_V\). Adjunction cancels the canonical sheaf of \(\mathbf P^1\times\mathbf P^1\), and \(K_S=0\). Thus the ordinary canonical divisor on the normal cover is the pullback of \(L\boxtimes\mathcal O(a,b)\) restricted to \(V\). On a resolution, the effective canonical discrepancy contributes a height bounded below off its support, giving (1) with \(\kappa=1\) and some \(c>0\). This sufficient condition does not require the auxiliary logarithmic boundary to be transverse. It does require the stated ordinary canonical and branch hypotheses: a conductor loss from repeated divisorial branching, or a negative ordinary discrepancy, must be analyzed separately.

The assertion is about soundness on the indicated locus of a fixed component, not a 42-variable definition or an assertion that all components satisfy (1). See [Vojta, *A more general abc conjecture*](https://arxiv.org/abs/math/9806171) for the bounded-degree inequality in the empty-boundary case.
