# A three-term paired detector: degree at most 30,465 in eleven variables

**Theorem, conditional on Alpöge's and the retained inputs.** The signed
affine eleven-variable literal definition from
[`separator_23.md`](../../../computation/affine_contact_width_20261209/separator_23.md)
admits a coefficient prescription of total degree at most **30,465**, down
from 30,977. Its variable count, arithmetic hypotheses and fixed-anchor
effectivity are unchanged. This is a degree improvement, not a result below
ten variables. No expanded determinant, numerical defining anchor or
numerical coefficient-height bound is claimed.

All ordinary-abc, carrier, prime-pattern, prepared BB pole and signed-anchor
inputs are exactly those of the parent. The supplied Vojta and effective
statements remain assumptions. The geometric point algebras and their
guards are unchanged. Here are the new detector, its all-depth arithmetic
verification, exact clearing and finite-degree prescription.

## 1. Replace one product by a three-term sum

Use the parent's notation

\[
 b=1+X^2,\quad c=P/Q,\quad
 J_1=(b/X)^2 f(H)f(U),\quad E_1=XS_U-S_H.
\]

Keep its conjugate-pair terms \(J_2,E_2\), and replace

\[
 (1+cJ_1)(1+cE_1^2)
 \quad\hbox{by}\quad
 F_1=1+cJ_1+c^2E_1^4.
\]

The new field product is

\[
 W=F_1(1+cJ_2)(1+cE_2^2).
\]

The shared rational factor and reciprocal normalizer remain

\[
 G=1+1/(cb^6),\qquad
 t=1+\frac{c\operatorname{Tr}W}
 {G(\operatorname{Nm}W+1)},\qquad e=7c/t^2.
\]

All formulas concern \(X\ne0\); the final exterior factor supplies zero.

## 2. Local implication at every consumed depth

Let \(v(c)=-\mu\), with \(\mu>0\) odd, at a good unramified
prime in either split slot. The reciprocal abscissas have even valuation,
so \(v(J_1)\) is even. When \(E_1\ne0\), the three summands in
\(F_1\) have valuations

\[
 0,\qquad -\mu+v(J_1)\text{ odd},\qquad
 -2\mu+4v(E_1)\equiv2\pmod4.
\]

They are pairwise distinct. Consequently \(F_1\) is nonzero, has
nonpositive valuation, and has residue one whenever integral. The same
statements hold when \(E_1=0\), with the last summand absent. They also
hold for every odd \(v(c)\), of either sign. No residue-square
restriction on the prime is used.

The parent's norm/trace proof therefore still gives, in its passing slot,
\(v(W)>-\mu/2\), as well as \(v(G)>-\mu/2\). Since all three
factors of \(W\) have nonpositive valuation, each has that same strict
lower bound. Uniqueness of the least valuation in \(F_1\) yields

\[
 v(J_1)>\mu/2,\qquad v(E_1)>3\mu/8.
\]

The second statement includes \(E_1=0\). It is stronger than the old
bound \(v(E_1)>\mu/4\). The unchanged second pair gives its old
two bounds, and the unchanged scalar factor gives
\(v(b)<\mu/4\). Thus the entire paired-formality argument applies:
both pairs are formal and their reference-index subtraction gives
\(X\equiv m\pmod{p^2}\). The signed-anchor contact and height
contradiction is unchanged for all rational witnesses.

The argument also preserves the exclusions of
\(\operatorname{Nm}W+1=0\) and \(t=0\). The first follows from
the nonpositive-valuation/residue-one property exactly as in the parent;
the second follows from the same odd valuation of the first factor of
the cleared BB terminal when its \(K\) vanishes. No denominator or zero
ordinate stratum has been silently omitted.

## 3. Ordered integer completeness

At a selected simple contact the canonical successful slot has
\(v(c)=-1\), \(v(J_1)\ge4\), and \(v(E_1)\ge3\). Hence
\(F_1\equiv1\pmod p\); each of the other factors has its previous
residue. The normalizer therefore again has \(v(t)=-1\) and
\(v(e)=1\).

At a foreign prime where \(v(c)\) is odd, the valuation proof in
Section 2, valid with either sign, gives precisely the nonpositive/residue-one
property required by the parent's foreign-prime gate argument. At even
\(v(c)\), the physical multiplier \(t^{-2}\) changes valuation by an
even integer. The coefficient-seven prime and all fixed small primes remain
in the existing preparation set.

At every fixed prepared place and at positive real contact infinity,
\(c\to0\) while the point functions stay in their previously chosen
bounded neighborhoods. Thus \(F_1\to1\), \(W\to1\), and
\(t=1+O(c^2)\to1\). The old real bound, dyadic class seven and
square reduced denominator hold for the actual scalar \(e\). The same
BB theorem supplies its two free rational pole parameters and terminal
root, after all point and contact choices. In particular no new rational
point existence or incidence premise is introduced.

## 4. Exact polynomial clearing

Use the parent's affine coordinates \(x=a-z,y=a+z\), which replace
the second slope component of \(A\) and the old contact coordinate.
Their contact polynomials satisfy \(\deg P\le12,\deg Q\le14\).
Write \(J_2=A_2/B_2\) and \(E_2=A_3/B_3\) using exactly the
parent's polynomial chord formulas and guarded denominators. Their
weighted numerator/denominator degrees are respectively \((12,8)\)
and \((8,6)\). Put

\[
 \begin{aligned}
 N_1&=X^2Q^2+PQb^2f(H)f(U)+P^2X^2E_1^4,\
 L_1&=X^2Q^2,\
 N&=N_1(QB_2+PA_2)(QB_3^2+PA_3^2),\
 L&=L_1(QB_2)(QB_3^2).
 \end{aligned}
\]

These are elements of the same polynomial point algebra over
\(\mathbf Q(\sqrt2)\); its reciprocal abscissas use only fixed
coefficient denominators. On the existing guard, \(W=N/L\) exactly.
There is no new coordinate for any displayed expression. The complete
clearing remains

\[
 \begin{aligned}
 J'&=(\operatorname{Nm}N+\operatorname{Nm}L)(Pb^6+Q),\
 K&=QJ'+P^2b^6\operatorname{Tr}(N\overline L),\
 \mathcal R&=(K^2-7PQ(J')^2)
   (Q^2-49P^2v^4)(Q^2-49P^2w^4).
 \end{aligned}
\]

Adjoin the monic root \(q^2=\mathcal R\). The physical value is
\(t=K/(QJ')\). With \(d=7P/Q\), the terminal clearing identity is

\[
 \mathcal R=(Q^3J')^2(t^2-d)(1-d^2v^4)(1-d^2w^4).
\]

The last product is the same BB product pole after the parent's invertible
change of its two free parameters. Its nonzero square multiplier is
absorbed into the monic terminal root, including root zero. The guard
still has degree at most 38: the two squared-slope differences and \(PQ\).
All other nonzero denominators are the parent ones or are automatic at a
consumed prime. In particular \(X\ne0\) is supplied by the exterior
input factor and \(b\ne0\) holds over the rationals.

## 5. Degree and separator, including guard-zero base tuples

The exact weighted upper bounds are

\[
 \begin{array}{c|rrrrrrrr}
 \text{element}&N_1&L_1&N&L&J'&K&\mathcal R&q\\ \hline
 \text{weight}&34&30&86&78&196&210&476&238.
 \end{array}
\]

For instance \(\operatorname{Nm}N+\operatorname{Nm}L\) weighs
at most 172, and \(\operatorname{Tr}(N\overline L)\) at most 164.
The two small terminal factors each weigh at most 28. A positive polynomial
envelope for the root is obtained from the finite multiplication matrix
coefficient norm exactly as in the parent; its degree is 238. None of these
statements assumes that the root or a raw error is nonzero.

For the better rational separator, retain the two places above 23, the
six coefficients \(\gamma_i\), the point expression \(T_*\) and
its denominator product \(D_*\) from the parent. For the ten ordinary
base coordinates \(\xi_j\), set

\[
 E_{222}=1+\sum_{j=1}^{10}23^j\xi_j^{222},\qquad
 N_*=D_*E_{222},\qquad
 \Omega=N_*T_*+23^k q.
\]

The parent proves \(D_*\ne0\) at every rational base tuple. The
eleven summands in \(E_{222}\) have distinct valuations modulo 222,
so it also never vanishes at a rational base tuple. Let \(V\) be the
maximum negative 23-adic depth of the ten coordinates, and let
\(d_{A,+},d_{A,-},d_{H,+},d_{H,-},d_{U,+},d_{U,-}\) be the six
split slope depths. The attached exact checker proves

\[
 -v_{23}(q)\le222V+2\sum_i d_i+C
\]

by evaluating all 64 vertices of the depth box
\([0,2]^2\times[0,1]^4\) after normalizing \(V=1\).
The majorant is built only by addition, positive scaling and maxima of
affine functions, so it is convex; subtracting \(2\sum_i d_i\)
preserves convexity. The case \(V=0\) is handled by the same formulas
with zero variable weights. The computable constant \(C\) covers fixed
coefficient denominators; no new non-23-integral coefficient was introduced.

Taking an integer \(k>C+15\) gives precisely the parent's separation:
different point characters differ in \(T_*\) at valuation at most five,
and the terminal perturbation has valuation greater than five after
division by \(N_*\). Opposite distinct roots over the same point
character are separated as well; a zero terminal root is admitted. This
holds even when the whole-character guard vanishes.

Since \(\deg D_*\le16\), \(\Omega\) has filtration weight at
most \(222+16=238\). The point algebra has rank 64 and its monic
terminal extension rank 128. Use the same translated guarded determinant

\[
 X\det\big((G_{\rm whole}Y+L_\Omega)I-M_\Omega\big),
 \qquad
 L_\Omega=C_\Omega\left(1+\sum\xi_j^2\right)^{119},
\]

where the positive integer \(C_\Omega\) strictly exceeds the required
matrix coefficient norm. The parent's row-sum envelope proves that this
determinant has no root on \(G_{\rm whole}=0\), while off that set
its rational roots correspond to rational characters. Its degree is at
most

\[
 1+128\max(238,1+38)=\boxed{30,465}.
\]

Clear the finitely many fixed rational coefficient denominators and divide
by integer content. These finite operations specify the integer polynomial
without an expansion. There remain exactly ten base coordinates and the
one determinant selector, including the literal input among the base
coordinates. The parent's terminating fixed-anchor recipe under its explicit
hypotheses is unaffected.

## 6. Reproduction and limits

    python -B papers/conditional_few_variables/reduction_under10_20261209/check_three_term_pair.py

The checker verifies the exact field-valued clearing identities, the
terminal square multiplier, finite valuation fixtures including both signs
of odd contact depth and zero errors, the full 64-vertex separator bound,
and the degree ledger. The local argument above establishes its all-depth
scope; the finite fixtures do not prove the inherited prime supplier,
height inequalities, BB theorem or rational-character theorem.

Credit: the paired comparison, affine signed anchor, BB product, point
algebras, translated guard and 23-adic separator are inherited project
work. The three-term factor and its propagated degree improvement are
new deductions in this continuation.
