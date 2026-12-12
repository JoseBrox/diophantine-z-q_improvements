# A genus-one pole test with complete local preparation

This note proves a local transfer for a one-parameter genus-one equation. It rejects every negative odd valuation, and the canonical integer witnesses of the pinned paired detector can meet its local conditions simultaneously. All assertions about canonical witnesses retain the original compatible prime packet and carrier hypotheses. Local points do not supply a rational point; no new Diophantine variable bound follows.

## 1. Local analysis

Let \(u,e\) be nonzero, \(z=eu^2\), \(D=1-e\), and assume \(D(1-z^2)\ne0\). Set
\[
 b=\frac{4eu}{1-z},\qquad C_{e,u}:\quad Y^2=D[(T^2-e)^2-b^2T^2].
\]
The two quadratic factors \(T^2-e\pm bT\) have no common root and have discriminant
\[
 b^2+4e=e\left(\frac{2(1+z)}{1-z}\right)^2\ne0.
\]
Thus the smooth projective double cover has genus one. If \(e\) is a square in a completion, these factors give simple branch points there. If \(D\) is a square in a completion, the points at infinity are rational there. In either case smoothness gives nearby affine points, avoiding any prescribed finite set.

**Negative odd valuation.** At any prime, write \(v(e)=-\mu<0\) with \(\mu\) odd and \(k=v(u)\). The two terms in \(1-eu^2\) cannot tie. Hence
\[
 v(b)=v(4)-\mu+k-\min(0,-\mu+2k)>-\mu/2.
\]
For \(t=v(T)\), \(T\ne0\), the two terms in the bracket have valuations \(2\min(2t,-\mu)\) and \(2(v(b)+t)\). If \(t<-\mu/2\), equality would require \(v(b)=t\). If \(t>-\mu/2\), it would require \(v(b)=-\mu-t\). Both are impossible. The bracket has finite even valuation, but \(D\) has odd valuation, so there is no point. The bracket at \(T=0\) is \(e^2\); at infinity the test is whether \(D\) is a square. Neither case gives a point.

**Odd primes at the remaining depths.** If \(v_p(e)>0\), then \(D\) is a square. Otherwise the only case not yet treated is nonsquare \(e\) of nonpositive even valuation. Write \(e=p^{2r}e_0\) and \(T=p^rt\), where \(e_0\) is a nonsquare unit. The bracket after removing \(p^{4r}\) is
\[
 (t^2-e_0)^2-e_0\,\frac{16z}{(1-z)^2}\,t^2.
\]
Here \(D\) has even valuation: it is a unit if \(r=0\), and \(v(D)=2r\) otherwise. Remove its square power of \(p\) as needed.

* If \(z\) is nonunit, \(16z/(1-z)^2\) has positive valuation. For every finite \(t\), the displayed expression is a nonzero square, by dividing it by \((t^2-e_0)^2\). The correction has positive valuation: for nonunit \(t\) of negative valuation the denominator dominates, and for integral \(t\) the denominator is a unit. Thus a local point exists exactly when \(D\) is a square, also accounting for infinity.
* If \(z\) is a unit not congruent to \(1\) or \(-1\), the normalized quartic has distinct roots modulo \(p\) by the discriminant and common-root checks above. Its smooth genus-one reduction has a rational point by the Hasse–Weil bound, and smooth lifting gives a local point.
* The residue \(z=1\) is impossible here: \(z\) and \(e_0\) have the same unit squareclass. If \(z=-1\bmod p\), then \(-e_0\) is a square. If \(r<0\) this makes \(D\) a square. If \(r=0\), put \(s=2(1+z)/(1-z)\). The bracket is \((t^2+e_0)^2-e_0 s^2 t^2\). The sum of the quadratic characters of \(w^2-e_0\) over the residue field is \(-1\): counting solutions \(v^2=w^2-e_0\) by \((w-v)(w+v)=e_0\) proves this directly. There are no zeros, so both signs occur, even at \(p=3\). Choose \(w\) for which \(D(w^2-e_0)\) is a square unit. Lift \(t^2-swt+e_0=0\) at either simple root of \(t^2+e_0\). Then \(D[(t^2+e_0)^2-e_0s^2t^2]=s^2t^2D(w^2-e_0)\) is a square.

At \(2\), \(v_2(e)\ge3\) suffices because \(D\) is a square. Over \(\mathbf R\), \(e<1\) suffices. These are sufficient conditions, not claims of a complete dyadic or real classification.

## 2. A normalizer using only the source coordinates

Let \(c,q\in\mathbf Q\), let \(d\ne0\) be fixed, and set
\[
 u=cq^2-d,\qquad z=dc,\qquad e=dc/u^2.
\]
We work on the open set \(c u(1-z^2)(u^2-z)\ne0\). At an odd prime with \(v_p(d)=0\) and \(v_p(c)>0\), the curve always has a local point. Indeed, \(v(u)\le0\) gives \(v(e)>0\), and \(v(u)>0\) gives \(cq^2/d\equiv1\bmod p\), so \(dc\), hence \(e\), is a square. If \(v_p(c)=0\), the preceding local analysis applies because \(z\) is a unit. If \(v_p(c)=-\mu<0\) is odd, the existence of a point implies
\[
 v(u)<-\mu/2,\qquad v(q)<\mu/4 .
\]
In fact \(v(e)\) is odd and has to be positive, so \(u\) is polar, with \(v(u)=-\mu+2v(q)\). Conversely, at a selected simple pole \(v_p(c)=-1\) with \(q\) a unit, this choice gives \(v_p(e)=1\).

For the pinned [arbitrary-precision paired detector](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/papers/conditional_few_variables/arbitrary_precision_pair_20261209/README.md), take \(q=\operatorname{Tr}(W)/(1+\operatorname{Nm}(W))\) and \(d=7\). At every consumed place its estimate \(v(q)\ge-\max(v(W_1),v(W_2))\ge0\), in the notation of that proof, now gives a slot with \(v(W_i)>-\mu/4\). It follows factor by factor that
\[
 v(F_H)>3\mu/4,\qquad v(F_U)>7\mu/8,\qquad v(C_N)>3\mu/4.
\]
These bounds imply the old formality and jet bounds. In particular this change does not weaken the input-label congruence. This use of the parity of the three gate terms is for the pinned asymmetric two-point factor, not a claim about a gate with arbitrary factors.

For canonical integer witnesses on the [signed eight-by-six contact chart](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/computation/affine_contact_width_20261209/signed_anchor.md), use the same [ordered packet and foreign-prime estimates](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1f88b105b4d82ad8315647f4cc5db56ff2c4798f/papers/conditional_few_variables/six_test_sum_20261125/asymmetric_degree.md). At selected primes \(v(c)=-1\) and \(q\) is a unit by the pinned detector. The selected set is nonempty, so \(u\), \(c\), and the norm denominator are nonzero globally. At every other prime outside the finite prepared set \(v(c)\ge0\): at an integral slope the contact polynomials are units; at a polar slope the larger degree of the first polynomial gives \(c\sim \mathrm{slope}^{-2}\). At the prepared places the supplier makes \(c\) arbitrarily small with \(q\) tending to one. In particular \(u\) tends to \(-7\); at \(7\) choose \(v_7(c)>2\), and at \(2\) choose \(v_2(c)\ge3\). Positive real slope infinity gives \(0<e<1\) and \(0<7c<1\), excluding the other degeneracies. Thus the same prepared tuple has affine points over every completion for this terminal. The ordered conclusion uses the original compatible supplier, not independent choices of a new source tuple at each prime.

## 3. Rational realization is a separate condition

With \(a=uT\) and \(B=u^3(1-z)Y\), the equation is
\[
 B^2=(u^2-z)\big[(1-z)^2(a^2-z)^2-16z^2a^2\big].
\]
At an odd pole of \(z\) this cleared equation also checks the case \(u=0\) directly. After division by \((1-z)^2\) the bracket has even valuation by the same two-term calculation, now with \(v(4z/(1-z))=v(4)>-v(z^{-1})/2\). Thus \(u^2-z\) must have even valuation, forcing \(u\ne0\) and \(v(u)<v(z)/2\). The degeneration \(z\in\{0,1,-1\}\) cannot occur at a retained odd pole. This observation is only about the scaled equation at consumed places, not a variable-count certification of the full polynomial compiler.

In particular the square root is algebraic once the single ordinary parameter \(a\) is chosen. The elliptic curve in 2-isogeny form is
\[
 y^2=x\big[x^2-D(2e+b^2)x+D^2e^2\big],
\]
using \((x,y)=(DT^2,DTY)\); at \(x\ne0\) the affine lift is exactly the squareclass condition \([x]=[D]\). The quotient by \((0,0)\) has equation \(y^2=x(x+Db^2)(x+D(4e+b^2))\). This reformulates the remaining global question; it does not prove that the local condition belongs to the image of rational points.

There cannot be a rational-function section with only free parameters \(z,u\). More precisely, for a characteristic-zero field \(k\) and nonsquare \(z\in k^\times\setminus\{1,-1\}\), the displayed rescaled curve has no point over \(k(u)\). After adjoining \(w^2=u^2-z\) it becomes the constant genus-one curve obtained by dividing the ordinate by \(w\); the splitting conic has rational parameter \(u+w\). A map from this projective rational curve to the constant genus-one curve is constant by Riemann–Hurwitz. Descent under \(w\mapsto-w\) would make this point fixed by ordinate negation, so it must be a branch point. The two factors of the branch polynomial are quadratics with discriminants of the nonsquare class \(z\); the two points at infinity are exchanged, not fixed. This is impossible. The statement includes the generic \(z\) over \(\mathbf Q(z)\) but does not rule out a section using additional functions on the actual source, or rational points after specialization.

For the finite-field point bound used above see [Kedlaya, Weil cohomology, Curves and abelian varieties](https://kskedlaya.org/weil-cohom/Weil-cohom-6.html). The source, carrier jets and compatible simultaneous contact packet are inherited from the pinned proofs; the genus-one equation, its local transfer and the free-parameter obstruction are the results of this note.

Run `node check.mjs` for exact small-prime reduction and valuation fixtures. It checks 31,320 good-reduction cases, 530 residue-minus-one cases, and 209,952 odd-pole depth cases. The proofs above are not restricted to these fixtures.
