# General type and odd valuation bounds for a six-branch contact cover

## The contact surface

Work in characteristic zero. Let \(a,b\ne0\), let \(U\in k(\mu)\) have degree \(m\ge3\), and put
\[
  D(\mu,z)=z(z^2-a^2)(z^2-U(\mu)^4/b^2).
\]
The smooth projective model \(T\) of \(w^2=D(\mu,z)\) is geometrically of general type.

Indeed, the six branch sections of the projection to the \(\mu\)-line are
\(0,\infty,\pm a,\pm U^2/b\). On \(\mathbf P^1_\mu\times\mathbf P^1_z\) let \(H_\mu,H_z\) be the fibre classes of the two projections. The branch class is \(4mH_\mu+6H_z\); the initial half-branch formula gives \((2m-2)H_\mu+H_z\) for the canonical class downstairs. If \(U^2/b=\pm a\), only two sections meet at either collision point. Even for a tangency these give rational double points: after multiplication by a local unit and completing the square the double-cover equation is \(uv=f(\mu)^2\).

At a zero or pole of \(U\) of order \(e>0\), use \(z\) or \(1/z\), respectively. The three sections have local equations \(x=0\) and \(x=\pm t^{2e}u(t)\), with \(t\) a parameter and \(u(0)\ne0\). Blow up their common point successively \(2e\) times. At stage \(j\) use the chart \(x=t^j x_j\); the earlier exceptionals meet the latest exceptional at infinity in this chart, away from the next centre. The branch multiplicity at the centre alternates \(3,4\), since the preceding exceptional is a branch component exactly after an odd stage. The canonical correction on a blowup of multiplicity \(q\) is \(1-\lfloor q/2\rfloor\) on the base, by retaining the exceptional in the branch precisely for odd \(q\). Thus the accumulated loss at the strict transform of the \(j\)-th exceptional is \(\lfloor j/2\rfloor\). At the final stage the three sections are separated. Any remaining transverse double-branch intersections give canonical nodes.

Write \(\pi\) for this sequence of base blowups and \(L\) for the resulting effective loss divisor. At stage \(j\) the pullback of the fixed section \(x=0\) has multiplicity \(j\), and the pullback of the original fibre \(t=0\) has multiplicity one. Consequently, \(L\) is bounded by each of
\[
 \tfrac12\pi^*(\{z=0\}+\{z=\infty\}),\qquad
 \sum_{v} |\operatorname{ord}_{v} U|\,\pi^*(\{\mu=v\}),
\]
where the sum is over zeros and poles. Taking the mean of these two bounds, the resolved canonical divisor dominates the pullback of
\[
 (m-2)H_\mu+\tfrac12 H_z.
\]
The latter divisor is ample. This proves general type, with no restriction on the multiplicities of the zeros and poles of \(U\).

## Pullback along a trace on an abelian surface

Let \(A\) be an abelian surface and let \(r\in k(A)\) have order-two poles along translates of two distinct elliptic subgroups of \(A_{\bar k}\). Let \(s\ne0\) and \(n\ge3\). A smooth projective model \(Y\) of the incidence
\[
 X^n+r=s\mu,\qquad w^2=D(\mu,z)
\]
is geometrically of general type.

Here is a fibrewise proof that does not require arithmetic simplicity of \(A\). Project to \(T\). For general fixed \(\mu\), the fibre is a smooth model of the normal cover of \(A\) obtained by adjoining an \(n\)-th root of \(s\mu-r\). A general fibre of the rational function \(r\) is generically reduced in characteristic zero, so \(s\mu-r\) has a simple zero on \(A\). The root extension is geometrically of degree \(n\), by Eisenstein at that divisor. Both polar divisors are in the branch locus: the ramification index there is \(n/\gcd(n,2)>1\). These arguments apply also over the geometric generic point of \(T\); in particular the fibration has geometrically connected general fibres.

For clarity, a normal finite cover of an abelian surface ramified along two elliptic translates in distinct directions has general type. Kodaira dimension zero is impossible by Kawamata's étaleness theorem. For Kodaira dimension one, the proof of Kawamata's structure theorem identifies the images of general Iitaka fibres as translates of one fixed elliptic subgroup \(B\subset A\). After passing to a smooth model, the map to \(A/B\) factors through that fibration. Over a general point of \(A/B\), each connected component of the fibre is thus a smooth elliptic curve mapping nonconstantly to a translate of \(B\), hence étale. The resolution of the finite normal surface is an isomorphism away from finitely many points on it, so it has no effect on a general such fibre. Any elliptic translate in the branch divisor that is not parallel to \(B\) dominates \(A/B\), and its ramification at a general point persists in this fibre. This contradicts étaleness. Kodaira dimension is nonnegative by pullback of a nonzero top form from \(A\), leaving only general type. By subadditivity over a base of general type, general type of both \(T\) and its general fibre implies general type of \(Y\).

## Conditional odd valuation estimate

Suppose now that the data are over \(\mathbf Q\), and assume Vojta's conjecture with empty boundary, dimension four and point degree at most two, on the fixed smooth projective \(Y\). On the rational incidence chart where \(D\) is nonzero and finite, write
\[
 M(\mu,z)=\sum_{\substack{p\text{ prime}\\ v_p(D(\mu,z))\text{ odd}}}\log p .
\]
Then there are a proper algebraic exceptional subset of \(Y\), a constant \(\gamma>0\), and a bounded error such that off that subset,
\[
 M(\mu,z)\ \ge\ \gamma(h_A+h(X)+h(z))-O(1).
\]
Here \(h_A\) is an ample height on \(A\). Resolve the projective coordinate maps on the chosen smooth model if necessary. A lift of a rational tuple has degree at most two, with field \(\mathbf Q(\sqrt D)\). Its normalized logarithmic discriminant is at most \(\tfrac12 M+O(1)\), by the quadratic discriminant formula (also valid with logarithmic discriminant zero when the field is \(\mathbf Q\)). Take an ample height on \(Y\) that controls the sum of the displayed heights, and apply Kodaira's lemma to the big canonical divisor. Outside the support of the resulting effective divisor its height is bounded below by a positive multiple of that ample height. Vojta, with a smaller ample error, now gives the estimate.

Odd valuation mass can be read using only positive odd depths, without deciding whether a given prime is a zero or a pole. In the rational \(z\)-chart put
\[
 u=\frac{b^2(z^2-a^2)(z^2-U^4/b^2)}{z(z+1)^2},
 \qquad V=\frac{u}{(u-1)^2}.
\]
Exclude \(z=0,-1\) and \(u=0,1\). The ratio \(u/D=(b/[z(z+1)])^2\) is a square. If \(v_p(u)\ne0\), then \(v_p(V)=|v_p(u)|\); if \(v_p(u)=0\), then \(v_p(V)\) is even. Thus every prime in \(M\) is detected at positive odd depth in \(V\), and these are exactly its odd-depth primes. Removing any further *fixed* finite set of primes changes \(M\) by a bounded amount. The estimate does not control tuples whose lifts lie in the exceptional subset and does not by itself give a Diophantine definition.

## References

* Y. Kawamata, [Characterization of abelian varieties](https://www.numdam.org/item/CM_1981__43_2_253_0/), *Compositio Mathematica* **43** (1981), 253–276, Theorems 4 and 13 and the proof of Theorem 13.
* E. Viehweg, [Die Additivität der Kodaira Dimension für projektive Faserräume über Varietäten des allgemeinen Typs](https://esaga.uni-due.de/eckart.viehweg/ecpubl/), *J. Reine Angew. Math.* **330** (1982), 132–142.
