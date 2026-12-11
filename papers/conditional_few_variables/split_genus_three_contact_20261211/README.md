# A split genus-three cover for reciprocal contacts

Let \(a,b\) be positive rational numbers with \(a/b\) nonsquare. In the reciprocal chart \(zy=U^2\), the nonzero contact value
\[
 u=-F^2(z^2-a^2)(y^2-b^2)
\]
has squareclass \((z^2-a^2)(z^2-c^2)\), where \(c=U^2/b\) and \(F\ne0\) is any rational scaling. We give a rational substitution that splits all four contacts, makes the generic contact cover have genus three, and gives a positive canonical height in both \(U\) and the new contact coordinate. The height assertion is conditional on [Vojta’s bounded-degree conjecture](https://arxiv.org/abs/math/9806171) for a fixed smooth projective surface, with degree at most two and empty boundary.

## The split substitution and its canonical height

Put
\[
 A=(5a-3c)/4,\qquad C=(-3a+5c)/4,\qquad
 d=A^2-a^2=C^2-c^2=\tfrac9{16}(c-3a)(c-a/3).
\]
The conic \(w^2=z^2+d\) is parametrized by \(t=w+z\), with \(z=(t^2-d)/(2t)\). The four original roots lift to the eight roots
\[
   \theta_i\in\{\,\pm a\pm A,\ \pm c\pm C\,\},
   \qquad Q(t,U)=\prod_i(t-\theta_i).
\]
The signs in each pair are independent. Off the finitely many degenerate \(U\)-fibres the roots are distinct: for \(d\ne0\), \(t\ne0\) recovers a unique \((z,w)\), and a root coincidence then requires \(c=0,\pm a\) or \(A C=0\). The exact identity is
\[
                  u=\left(\frac{Fb}{4t^2z}\right)^2 Q(t,U).
\]
In particular the smooth generic double cover \(v^2=Q(t,U)\) has genus three.

Compactify the total space of \(\mathcal O_{\mathbb P^1}(2)\), with base coordinate \(U\) and fibre coordinate \(t\), to \(\mathbb F_2\). Write \(H\) for the section class given by a polynomial \(t=P(U)\) of degree at most two. If \(S_\infty\) denotes the negative section and \(f\) a fibre class, then \(H=S_\infty+2f\), \(K_{\mathbb F_2}=-2H\); the eight graphs have class \(H\). The poles of the rational product \(Q\) have even multiplicity, so the double cover is branched just on those graphs.

Here is the complete list of graph collisions over the algebraic closure. At \(c=0\) the two pairs in the second block have tangency order two in \(U\). At \(c=\pm a\) there are four transverse pairs. At \(A=0\) and \(C=0\) there are two transverse pairs in the first and second blocks, respectively. If \(d=0\), four roots coincide at \(t=0\) and the other four are \(\pm2a,\pm2c\), all distinct. The slopes at the quadruple point are \(-d'(U)/(2z_i)\) for \(z_i=\pm a,\pm c\), from \(t^2-2z_it-d=0\). They are distinct because \(d'(U)\ne0\) there. At \(U=\infty\) the fibre coordinate is \(t/U^2\). Its leading values \(\pm3/(4b)\) each occur twice (the difference is \(2a/U^2\) up to sign), while \(\pm1/(4b),\pm9/(4b)\) occur once. These statements follow by substituting the listed base values into the displayed linear expressions in \(c\); at finite nonzero \(U\), \(c\) is a local coordinate. The preceding uniqueness of \((z,w)\) excludes other collisions.

Blow up the ordinary quadruple points, with exceptional divisors \(E_i\), and normalize in the double extension. The branch class becomes \(8H-4\sum E_i\), since the exceptional multiplicity four is even. The remaining singularities of the cover are crepant: a pairwise contact of order \(j\) gives the double-cover surface singularity \(xy=s^{2j}\). After their resolution the canonical class is the pullback of
\[
           2H-\sum E_i=H+\widetilde{\{t=0\}},
\]
where the second term is the strict transform of the single section containing all quadruple centres. The equality uses multiplicity one of that section at every centre. Thus the canonical height is at least \(h_H(U,t)-O(1)\) off its fixed support. On the affine chart we may take
\[
                  h_H(U,t)=h([1:U:U^2:t])+O(1).
\]
This follows from the linear system of \(H\), which contracts the negative section. Its pullback \(L\) to the resolved double cover is big and nef. For any ample class \(M\), some positive multiple of \(L\) minus \(M\) is linearly equivalent over the rationals to an effective divisor, so off a further fixed proper subset \(h_M\ll h_L+1\).

Consequently, for each \(\varepsilon>0\), degree-at-most-two Vojta on this fixed resolved surface gives
\[
   \sum_{\substack{p\\ v_p(Q(t,U))\ {\rm odd}}}\log p
             \ \ge\ (2-\varepsilon)h_H(U,t)-O_\varepsilon(1)
\]
for rational \((U,t)\) off a fixed proper algebraic set and away from the zero of \(Q\). Indeed the normalized logarithmic discriminant of the lifted point is at most half the displayed prime mass plus a fixed constant at \(2\). The estimate also covers square \(Q\) with discriminant zero. It does not impose a separate bound on \(h(t)\).

## Effective contact sign and squareclass packet

Suppose \(U=u_0+\kappa/F\) with fixed \(u_0,\kappa\ne0\). At any prime where \(a,b,u_0\) are units and \(\kappa\) is integral, define \(V=u/(uy^2-1)^2\) when the denominator is nonzero. An odd valuation of \(u\) always becomes positive and odd on \(V\). If \(v_p(U)\le0\) and \(v_p(y)>0\), then \(z\) has a pole and both factors of \(u/F^2\) have even valuation, contrary to oddness. Thus in this case \(B=v_p(y)\le0\). For odd \(J=v_p(u)\),
\[
             v_p(V)=J-2\min(0,J+2B)>0;
\]
there is no cancellation because \(J+2B\ne0\). If \(v_p(U)>0\), cancellation with \(u_0\) forces \(v_p(F)=v_p(\kappa)\ge0\). A pole of \(z\) or \(y\) then forces evenness again, since the other coordinate has positive valuation. Otherwise \(u\) is integral, and the same formula keeps an already positive odd valuation positive.

For fixed genuine \(U,F\) with distinct roots, substitute \(t=\theta_1+N/(D w_0)^2\) with \(D\) clearing the differences. Then the squareclass is the product of the eight integral linear-in-\(N\) forms
\[
                 p_i=N+D^2(\theta_1-\theta_i)w_0^2.
\]
If a prime supplier gives distinct positive prime values avoiding the fixed support and the denominator, each selected depth is one and all other depths are even. For this exact depth in \(u\) itself, also omit the primes where a selected root has \(t=0\) or \(z=0\) in reduction; these are contained in a finite support fixed by \(U\). This is an identity of squareclasses, not a simultaneous order or prime-supplier theorem. At any prepared place where \(t\) tends to infinity, \(z\sim t/2,\ y\to0\), and \(uy^2\) has a finite limit; \(V\) still has a pole, even if the limit is \(1\).

## Removing projected curves of degree at least two by fixed local conditions

The following observation applies to *any* fixed, finite list of proper curves on the rational \((U,t)\)-surface. A geometrically integral \(\mathbb Q\)-curve whose projection to \(U\) has degree at least two can be avoided by requiring \(U\equiv u_0\) at one suitable prime. Use its normalization and first choose a rational value at which the finite étale fibre is an irreducible field fibre, by Hilbert irreducibility. The transitive permutation group of that fibre contains a derangement: the average number of fixed letters is one, while the identity fixes more than one. Chebotarev gives arbitrarily large good primes with this Frobenius and hence no residue-field point in that fibre. Use a prime of good reduction for the finite étale model and specialize only in the smooth finite étale open. Any rational point above a \(U\) in the corresponding residue class would reduce to a point of the empty fibre, by finiteness. Singular points outside that open have only finitely many \(U\)-values and can be excluded separately.

Choose a distinct prime for each curve and combine the residues in one \(u_0\) by CRT. A component not defined over \(\mathbb Q\) can have rational points only at its intersections with distinct conjugates, which give a finite set of points. Vertical curves and all other finite bad \(U\)-values can be avoided with one additional good prime and residue. Thus if the source guarantees \(v_p(F)\le0\) at these finitely many primes, taking \(\kappa\) divisible by them removes every fixed exceptional curve of projected degree at least two without restricting the free coordinate \(t\). Rational graphs of degree one are a separate case. Neither a full receiver nor a variable-count improvement is asserted here.

For the local square-denominator exclusions and the full receiver transfer, see [Fixed local exclusions](local_guards.md).
