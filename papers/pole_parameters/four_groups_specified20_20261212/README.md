# Twenty variables with a specified coefficient recipe

**Theorem under the retained arithmetic inputs.** The prescription below gives one integer polynomial of degree less than \(2^{150}\) in 20 rational variables, including its literal input \(X\). The first-coordinate projection of its rational zeros is exactly \(\mathbb Z\). There is no ineffective threshold in this prescription. The polynomial has not been numerically expanded.

The construction replaces the two Châtelet parameters in [Carbon's 21-variable construction](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/7e26ca1ba2ef5521a9fbc44b1eb7189cc335278c/papers/pole_parameters/direct_duplication_unrestricted20_21_20261207/README.md) by one coordinate on a genus-one cover. We retain the [five-contact estimate H4.1](../../../papers/quartic/quartic229_compact_20261117_v68.tex), the [effective full-field sum inequality](../../effective_sums/effective_torsion_sums_20261117_v62.tex), the [carrier calculation](../../../docs/audits/compact_quartics_20261212/saturation.md), [Sun v5](https://arxiv.org/abs/2610.20691v5), [Tian–Yuan–Zhang Theorem 1.4 as used in row 5a](../../../sources/hexagon/jaswal_row5a_audit_and_simultaneous_twists_20261113.tex) and [Bhargava–Burungale v2 Lemmas 2.2 and 2.4](https://arxiv.org/html/2611.16130v2#S2). The [unequal-multiplier prime lemma](prime.md) is a new proof adaptation of Sun's argument. The [independent review](prime_review.md) treats the changes in the transference and sieve estimates. No extra abc, OM or WM assumption is made.

| Ordinary rational variables | Count |
|---|---:|
| Literal \(X\) | 1 |
| Two slope components for each of seven preimages | 14 |
| \(T\) for the lists and \(w\) for the common cover | 2 |
| \(s,v\) in the final square-denominator equation | 2 |
| One guarded character selector | 1 |
| Total | 20 |

The [constant choices and explicit height proof](parameters.md), [preparation order](prep.md), [rank calculation](graph.md), [local and real lifts](local.md), [guarded compilation](compilation.md) and [lead review](review.md) form part of the proof. In particular the cover roots make a finite algebra together with the point roots and terminal root. The selector certifies a rational character on the guarded locus.

Each odd-degree list has a
common marker at the denominator. This permits unboundedly many
auxiliary scalar vertices in the rank-one graph even though the number
of ordinary contacts is fixed. Their parity is hidden from the scalar
comparison by an explicit ratio of the roots of the cover. The rank
calculation is a four-vertex version of the star method of BB with
TYZ's **first** sum.

## Carrier and affine scales

Put \(R_0=(1+\sqrt2,2\sqrt2)\), with \(G=2R_0\) generating \(2E(K)\)
for \(K=\mathbf Q(\sqrt2)\), \(E:y^2=x^3-(3-\sqrt2)^2x\).
All seven points are doubles of chart points. Write
\[
 Q_i=[i]G\quad (i=n,m,z),\qquad H=[h]G,\qquad U_i=[j_i]G .
\]
Here and below the labels are for the proof only. Require all these
points, \(H-[64]G\) and \(U_i-[64]Q_i\) to be finite nonidentity.
Use the effective sum
\[
 S_0+\sqrt2 S_1=\sum_i x(Q_i),\quad
 B=\max(2,|m|,|z|,|n|),\qquad B^2\ll1+h(S_0)+h(S_1).
\]
This follows from the full-field torsion sum theorem and the fixed
duplication estimates as on the snapshot.

The effective five contacts, after scaling by 32, are infinity and
the roots of \(P(Y)=Y(Y-32)(Y-76832)(Y+343)\).
Outside any fixed enlarged exceptional set the height bound is
\(h(Y)\ll M(Y)^4\), where \(M\) is the product of primes
of odd positive contact depth. The bound is effective by the
explicit inequality in
`papers/quartic/quartic229_compact_20261117_v68.tex` using
\(E(R)\le R,\log R\le R\).
Choose integer constants as below. Set
\[
 Y=c+\lambda X^2,\quad
 F=q_s P(c)P(Y)/16,\quad
 D=F+1/F,\quad \gamma=1+F(X^2+1)^d .
\]
Take \(c>76832\), \(c\equiv5\pmod8\), and avoid all four roots
at every odd prime in the fixed set and at \(q_s\), possible
even at 3. Let \(\lambda>0\) be supported on precisely those primes
including 2, to sufficiently high **odd** exponents.
For all integer inputs \(F\) is a positive odd integer, locally as
close as prescribed to \(q_s(P(c)/4)^2\) at the prescribed primes,
and \(v_{q_s}(F)=1\). At \(q_s\) arbitrary rational inputs always
give odd valuation, possibly negative. At a denominator prime of X
in this fixed set, each difference \(Y-r\) has valuation at most
\(v_p(c-r)\), since the latter is even and the moving term odd.
Outside the set, \(v_p(P(Y))=8v_p(X)\) at such a prime.
The elementary squarefree choice in parameters.md permits \(d=1\)
and then \(\gamma\) reflects integrality exactly. For arbitrary X, F is nonzero
since c exceeds the roots. Put \(M\) equal to the product of the
primes outside the exceptional set and \(q_s\) at which F has odd
valuation. Only in the height inequality absorb the fixed divisors of P(c)
into the constant. They are still tested when outside the prescribed set.
Then \(h(F)+h(X)+h(\gamma)\ll1+M^4\).

Let \(r_i=\beta/(S_i^2-21)\),
\[
 U=A^2(D^5-7r_0^2)^2,\qquad V=B_1^2 U^2(D^5-7r_1^2)^2,
\]
where \(u_i^0\) are integral offsets and \(A,B_1,\beta\) are positive integers and nonzero U,V
are required. Use one rational T and three arguments
\[
 t_0=T/q_0,\qquad
 t_1=q_a F T/q_1+u_1^0+U,\qquad t_2=q_a F T/q_2+u_2^0+V .
\]
Outside the fixed exceptional set, including at the anchor \(q_s\),
whenever F has odd valuation, \(v(D)=-|v(F)|\). Thus U,V have
negative even valuations with \(v(V)<v(U)\).
Some \(t_i\) then has negative even valuation. Indeed if T has one,
take \(t_0\). If T has odd negative valuation the two linear terms
in the last arguments have the same even valuation, so at most one
sum can have a tie. The other has negative even valuation. Here
v(U)<=−10|v(F)| since 5v(D) is odd and v(7r_0²) even, and
v(V)<=2v(U)−10|v(F)| by the same reasoning. If T is integral these terms are strictly
dominated. Also
\[
 h(S_0)+h(S_1)\ll 1+h(F)+\sum h(t_i)
\]
by recovering U,V successively and taking square roots in the
height inequalities. Write \(G_i\) for a monic polynomial with
seven rational roots, including the four roots of P, and put
\(a_0=0,a_1=1,a_2=-1\).
Require \(t_i,G_i(t_i)\ne0\). The cover is
\[
 u_i^2=F G_i(t_i)(w-a_i),\qquad u_i\ne0 .
\]
Here w is a second rational coordinate, the three roots are finite.
The prime and rank constructions are in prep.md, graph.md and
prime.md. The complete finite and real local argument is in local.md.

## Terminal test

Set \(D_*=F^3\prod G_i(t_i)\), \(P_w=w(w-1)(w+1)\) and
\[
 R_\infty=F^{-2}\frac{\sqrt{V}/\sqrt{U}}{t_0^4t_1^3t_2^4},
\quad
 J=3D_* C^2
 \left(\frac{1+L R_\infty P_w^4}{1+L P_w^4}
             \frac{w^2-21}{w^2+1}\right)^2 .
\]
Use the signed rational square roots from the formulas for U,V.
Constants C,L are supported on \(2,3,q_0,q_1,q_2\).
Write \(f(P)=1/x(P)\). Fix \(b=16,k_*=64\).
The ordinary tests and their required integral precisions k are

* f at \(H,U_i\) and the conjugates of f at the corresponding
  translates by \(-[64]G,-[64]Q_i\), with k=1.
* \(L_i-L_i'\), with
  \(L_i=\ell(U_i)/\ell(H)\) and
  \(L_i'=\overline{\ell(U_i-[64]Q_i)/\ell(H-[64]G)}\),
  at \(k=k_*\). Use Sun v5 Lemma 3.2 truncation at k_*.
* \(L_n-\gamma\) and
  \((L_m+L_z)(L_m+L_z+2)-2L_n L_z(L_m+L_z+1)+L_z^2\)
  at \(k=k_*\).

Use three copies of the scalar tests
\[
 f(H),\quad q_s^{-2N} x(H)f(Q_z),\quad x(Q_z)f(Q_m)
\]
with precisions \(1,2b,1\), respectively. N is specified in parameters.md.
For each ordinary test use the gate
\[
 L_o=(3C^2 F-J)^2/((3C^2 F)^2+J^2).
\]
For scalar copy i use the gate
\[
 L_{s,i}=\left[\frac{\prod_{j\ne i}(w-a_j)}{1+w^2}
                   \frac{G_i(t_i)}{(t_i-e_i)^7}
                   \frac{(F c_l-R_l^2)^2}{(F c_l)^2+R_l^4}\right]^{4k+2},
\quad
 R_l=(u_l/u_0)(t_0/t_l)^3,\quad c_l=q_a q_0/q_l,
\]
where \(l=i\) for \(i=1,2\), and \(l=1\) for i=0.
Choose \(e_i\) distinct from every root in the i-th list.
At the fixed primes specified below avoid the denominators.
For each raw test E of tag k with gate L' put
\[
 C_J(E)=E^4/(1+J^2 E^4),\quad
 U_J=(1-4J)/(1+4J),\quad
 W=\prod_{E}\left(1+J^{1-8k}
       (C_* U_J L' C_J(E))^2\right),\quad
 \Theta=\operatorname{Tr}(W^{-1}),\quad e=J/\Theta^2 .
\]
Here \(C_*\) is supported on the same primes as C.
All divisions are guarded, as are J and \(U_J\).
Impose BB with two free rational variables and one finite root,
\[
 Z^2=(1-e)(s^4-e^2)(v^4-e^2).
\]

## Soundness

At each unexcluded prime with some \(F G_i\) of odd valuation, the
cover forces either just one such index, with w reducing to its root,
or all three, with w polar. Hence J has odd valuation. At both slots
all inverse factors of W are integral, since correction valuations
are odd. BB forbids a negative odd valuation of e, so
\(d_J=v(J)>0\). Some slot therefore has every inverse factor of
depth strictly smaller than \(d_J/2\), since otherwise the trace
depth is greater than half this odd number. At that slot,
\[
 v(L'C_J(E))>(4k-3/4)d_J,
 \qquad v(C_J(E))=\max(4v(E),-2d_J)
\]
since \(U_J\) and \(C_*\) are units. Any gate of valuation at
most zero recovers \(v(E)\ge k\).

For odd F-valuation choose an argument with even negative valuation.
Its product F G_i is odd in valuation, the first scalar factor has nonpositive valuation,
the second is a unit by the equal degrees, and the last is a unit
by the odd valuation of \(F c_l\). The scalar tests imply H and
both growth points formal, with depths
\(a_z\ge a_H+b+N\mathbf1_{p=q_s}\), \(a_m>a_z\).
Taking logarithms of multiples of the same generator gives
\[
 q_s^N M^b\mid z,m,\qquad v_p(m/z)>0
\]
at all scalar primes, including the anchor. At a prime of even
F-valuation with \(G_i(t_i)\) odd, the ordinary gate is a unit.
The exact formal logarithm ratios are \(j_i/h,(j_i-64i)/(h-64)\).
One denominator is a unit, so by the truncation lemma that ratio and
its truncation are integral and agree to the requested precision.
The difference test implies the other truncation is integral, hence
its ratio is integral too and also agrees. Subtracting the identities
recovers \(L_i\equiv i\bmod p^{k_*}\). Formal nonidentity excludes
zero labels. If R is the product of these ordinary primes, excluding
all fixed exceptions and the anchor, then
\[
 R^{k_*}\mid \Delta=(m+z)(m+z+2)-2nz(m+z+1)+z^2,
 \quad R^{k_*}\mid\operatorname{num}(n-\gamma).
\]
The five-contact estimates and the already established comparisons give
an effective \(B^2\le C_0(M R)^4\). Indeed at each ordinary
contact outside the fixed set G is odd, including at a pole because
its degree is seven. All constants here are independent of N.
If \(\Delta\ne0\), then \(R^{64}\le 20B^3\),
\(M\le B^{1/16}\), contradicting the last estimate for all
sufficiently large N since \(B\ge q_s^N\).

If \(\Delta=0\), then \(y=m+1+(1-n)z\) satisfies
\(y^2-(n^2-1)z^2=1\). At every scalar prime \(y\equiv1\)
and \((y-1)/z=(n^2-1)z/(y+1)\) shows \(n\equiv1\).
The labels 0 and −1 are excluded thereby, and n=1 would give
m=0 or −2, both impossible. For \(a=|n|\), all Pell solutions
satisfy \(|z|=U_j(a)\) for \(j\ge1\), powers of
\(a+\sqrt{a^2-1}\), by descent using the least unit.
At an odd prime dividing \(n-1\), \(v_p(U_j(a))=v_p(j)\)
for \(p>3\) by the binomial expansion, since terms beyond the
first gain \(r-v_p(2r+1)>0\) in the term indexed by r.
Thus \(\log B\ge (q_s^N M^{16}-1)\log2\).
If \(n\ne\gamma\), then
\(64\log R\le\log(2B)+C_1 M^4\), so
\(2\log B\le \log C_0+4\log M+(\log(2B)+C_1M^4)/16\).
These are incompatible for a computable N. Use \(\log M\le M^4\)
to choose it once and for all. Therefore X is integral.

## Literal compilation

Use the fourteen rational signed slope components of the seven preimages,
X,T,w,s,v and one selector. Adjoin the rank-four point blocks of the
direct duplication snapshot, compute all doubles and additions by the
ordinary chord and tangent formulas, keeping division guards. For the
finite lists of additions of fixed-length multiples use doubling and
addition of a distinct smaller multiple. At \(U_i-[64]Q_i\)
and \(H-[64]G\) the ordinary distinct-abscissa guards suffice, since
true h avoids finitely many indices. Adjoin three cover roots and one
terminal root, clearing denominators by replacing each equation
\(u^2=A/B\) with \(u_*^2=AB\), \(u=u_*/B\). Keep every
division guard including all slope and normalization guards.
Apply the [localized trace selector](../localized_trace_selector_20261210/README.md) with rank \(4^7\cdot16\), the product basis and product of cleared guards. It works on nonreduced fibers, allowing \(Z=0\). The [degree ledger](degree.py) gives total degree below \(2^{150}\). A rational zero therefore gives exactly a guarded rational character and conversely.

## Verification and provenance

The Astra 6.3 terminal agent developed the common cover, rank argument, pole preparation, prime lemma and degree certificate. The carrier and source agents independently reviewed the weighted pattern and local arguments. The [support audit](support_review.md) examines the full witness order. The verifier checked the grouped graph, the scalar gates and the finite reduction. In particular the [local proof](local.md) includes the correction for inert extensions where a rational nonsquare can become a square. The lead checked the hypotheses, rational branches and effective estimates. See [review scope](review.md).

Run the three commands in this folder with Python 3.12.

~~~sh
python3 -B check.py
python3 -B audit_local.py
python3 -B audit20.py
~~~

The [receipt](receipt.txt) gives the finite checks. The analytic estimates and the arithmetic inputs require the cited proofs.
