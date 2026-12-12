# The canonical estimate in dimension three

For the quadratic points below, the [sign involution](sign.md) gives the needed inequality from rational-point Vojta alone, including the explicit version. The direct bounded-degree statement also suffices.

Use the degree-at-most-two form of the supplied Vojta inequality
over \(\mathbf Q\), conditional on Alpöge's. The geometric model in this
estimate is fixed before choosing the prime \(\Lambda\).

Let \(f:C\to\mathbf P^1\) be one of the retained maps
\(f=q^2q' F\) on a smooth projective geometrically integral normalized
exceptional curve, of degree \(m\ge2\) with at least one pole of odd order.
All choices below can be made simultaneously for finitely many such maps.
As in the [main proof](README.md), take the carrier
\(S=\operatorname{Res}_{K/\mathbf Q} E\), \(K=\mathbf Q(\sqrt2)\), with
elliptic coordinates \(A_i\) over the splitting field. Put
\[
 k=(qq')^2,\qquad t_0(A)=6+\frac{\lambda_1 x(A_1)+\lambda_2 x(A_2)}{k},
 \qquad g=8k\big((X')^4+t_0(A)(X')^2\big).
\]
We use the chart on which both elliptic points are finite. The same
argument treats a fixed rational carrier point in this chart, with
\(S\) replaced by a point and \(t_0\) by the resulting constant.

## Uniform choice of the translation

The finite-chart critical values of \(t_0\) in the moving case form a
finite list since both abscissa differentials must vanish. Choose a
positive integer \(B_0\) such that for each finite critical value \(b\)
of any retained \(f\)
\[
          B_0\ne b,\qquad B_0-2k t^2\ne b
\]
for every critical value \(t\) on that list and every rational \(t\).
Only rational \(b\) matter for the latter requirement. For each such
\(b\), prescribe a nonzero nonsquare residue of \((B_0-b)/(2k)\)
at a fresh odd prime avoiding the coefficient denominators, \(2k\),
and the prior congruence moduli. Take the resulting arithmetic
progression by the Chinese remainder theorem and omit the finitely
many other forbidden values. This choice works before the fixed
rational carrier points are known.

Consider the variety on the finite chart of \(A_i,X',f(z)\)
\[
                    \mathcal Y:\quad f(z)=g+B_0 .
\]
Here \(z\) is a point of \(C\). The variety is smooth. Simultaneous
vanishing of the differentials of \(f\) and \(g\) requires a finite
critical value of \(f\) at \(X'=0\), or at \((X')^2=-t_0/2\) with
\(t_0\) critical or fixed, contrary to the choice of \(B_0\).

The projection to the finite chart of \((A,X')\) is finite flat,
being pulled back from the finite flat map of curves \(f\).
Over the algebraic closure of the function field of \(S\), the maps
\(f\) and \(X'\mapsto g+B_0\) have disjoint finite branch loci.
Indeed the second has finite branch values among \(B_0,B_0-2kt_0^2\),
and \(t_0\) is nonconstant in the moving case. Their Galois closures
have trivial intersection since a connected cover of the projective
line unramified outside infinity in characteristic zero has degree
one by Riemann–Hurwitz. This proves geometric integrality, also for
fixed \(A\), since flatness precludes extra vertical components.
Take a smooth projective model \(Y\) by resolving the closure in the
product of \(S,\mathbf P^1,C\), preserving the chart and the projection
morphisms. Its dimension is three in the moving case and one for fixed
\(A\). Write \(D_{X'}\) for the pullback of infinity by \(X'\).

## A canonical divisor with controlled multiplicity

We show that \(K_Y\) is big and that
\[
                       K_Y-\tfrac43D_{X'}
                 \quad\text{is }\mathbf Q\text{-effective}.             \tag{1}
\]
Work first over an algebraic closure. In positive genus let \(\eta\)
be a nonzero holomorphic differential on \(C\). In genus zero with at
least two poles of \(f\), take a logarithmic differential with simple
poles at two of them. In genus zero with a single pole, take the
differential of an affine coordinate having that point at infinity,
with a double pole there. Only in this last case put \(\rho=1/m\),
and otherwise put \(\rho=0\). In particular \(\rho\le 1/3\), since
a single pole must have odd order \(m\ge3\).

Let \(\omega_A\) be the exterior product of the two elliptic invariant
differentials, or \(1\) for fixed \(A\). Use the nonzero rational top
form on \(Y\)
\[
                    \Omega=\frac{\eta}{df}\,\omega_A\wedge dX' .
\]
Differentiating \(f=g+B_0\), one may replace \(dX'\) by \(\eta\)
and the prefactor by \(1/g_{X'}\) up to sign. Similarly one may
replace the invariant differential in either elliptic coordinate by
\(\eta\), using the reciprocal derivative of \(g\) in the corresponding
invariant vector field. At every finite-chart point one such formula
is regular by smoothness and the regularity of \(\eta\) at finite \(f\).

Let \(v\) be a divisorial valuation on \(Y\) with integer normalization.
Allowing a simple pole at the divisor temporarily, write
\(\operatorname{ord}_{\log}\Omega=v(\Omega)+1\). In the local logarithmic
cotangent lattice, \(dh=h\,d\log h\) has order at least \(v(h)\).
Set
\[
 a=-v(X')\quad\text{(signed)},\qquad c=\max(0,-v(f)),\qquad
 d=\max_i d_i,\qquad d_\Sigma=\sum_i d_i,
\]
where \(d_i\) is the local depth of \(A_i\) at the identity, zero away
from it. Take \(d=d_\Sigma=0\) in the fixed case. Each elliptic invariant
differential has log order at least \(d_i\), and \(\eta\) has log order
at least \(-\rho c\). For \(c>0\), \(v(\eta/df)\ge c-\rho c\).
Indeed the only loss occurs for the single double pole of \(\eta\),
where a parameter \(r\) has \(v(r)=c/m\) and \(dr/r^2\) has log order
at least \(-c/m\).

Put \(M=\max(0,4a,2a+2d,c)\). If \(M>0\), then
\[
 \operatorname{ord}_{\log}\Omega\ \ge\ M-a+d_\Sigma-\rho c
                        \ \ge\ \tfrac5{12} M+d_\Sigma .              \tag{2}
\]
For \(M=c>0\) use the formula with \(\eta/df\).
If \(M=4a>2a+2d\), the quartic derivative dominates and
\(-v(g_{X'})=3a\), giving the bound by omitting \(dX'\).
In all remaining cases \(M=2a+2d\) and \(d>0\). Omit the invariant
differential in a coordinate with \(d_i=d\). Its derivative of \(g\)
is \(8(X')^2\lambda_i\) times the invariant derivative of the abscissa,
which has a triple pole at the identity. This gives
\(2a+3d-a+(d_\Sigma-d)-\rho c\), even when the abscissae cancel
in the trace. The last inequality uses \(a\le M/4\) and
\(\rho c\le M/3\).

If \(M=0\) at a missing divisor then \(d>0\) and \(a\le-d\).
For \(a=-d\) the same single-coordinate formula gives log order
at least \(d_\Sigma-a\). For \(a<-d\) the reduction of \(g\) vanishes,
so \(f\) reduces to \(B_0\), where \(df\) is a unit in a local
parameter. The original formula gives the same bound.
Thus at every missing divisor with \(d>0\) the **ordinary** order
is at least \(d_\Sigma\), by (2) and integrality when \(M>0\),
and by \(d_\Sigma-a-1\ge d_\Sigma\) when \(M=0\).
For \(d>0\) and \(a>0\), (2) also gives ordinary order at least
\(5a/3+d_\Sigma-1\ge5a/3\).

At a missing divisor with \(d=0\) we must have \(a>0\) and \(c=4a\).
When \(\rho=0\) the ordinary order is at least \(3a-1\ge2a\).
Otherwise \(m\mid 4a\) at the single pole and \(m\) is odd,
so \(a\ge m\). The ordinary order is at least
\[
                 (3-4/m)a-1\ \ge\ (3-5/m)a\ \ge\ 4a/3 .
\]
This proves (1), with effectivity of \(3K_Y-4D_{X'}\) descending
by base change for global sections. Moreover \(\Omega\) vanishes
to order at least half the respective pole depth of each of the
algebraically independent functions \(x(A_1),x(A_2),X'\), omitting
the abscissae for fixed \(A\). Their independence follows from the
finite surjective projection above. Multiplying \(\Omega^{2N}\) by
every monomial in them of total degree at most \(N\) proves bigness,
which also descends.

## A uniform proper exceptional set

Take \(X'=\sqrt \Lambda X\) with \(\Lambda\) a positive prime and
\(X\in\mathbf Q^\times\), and take \(A,z\) rational.
The point field is \(\mathbf Q(\sqrt \Lambda)\) and its normalized
log discriminant is at most \(\tfrac12\log \Lambda+O(1)\).
Also \(2h(X')=h(\Lambda X^2)\ge\log \Lambda\), because the \(\Lambda\)-valuation
of \(\Lambda X^2\) is odd. By (1), outside a fixed proper closed subset,
\[
                    h_{K_Y}\ \ge\ \tfrac43h(X')-O(1)
                                \ \ge\ \tfrac23\log \Lambda-O(1).
\]
Use bounded-degree Vojta with empty boundary, big class \(K_Y\)
and \(0<\epsilon<1/4\). Off another fixed proper closed subset,
\[
                     (1-\epsilon)h_{K_Y}
                              \le \tfrac12\log \Lambda+O(1).
\]
These bounds are incompatible for large \(\Lambda\). Thus every such
point for all large primes \(\Lambda\) lies in a single fixed proper
closed subset of \(Y\). Apply the argument separately for each fixed rational \(A\). The proper
subset on the curve is finite and each finite nonzero value of
\(X'\) can arise for at most one prime \(\Lambda\), by squareclasses.
Consequently any finite list of fixed carrier points costs only
finitely many forbidden primes. This last assertion needs no
uniformity as the fixed carrier point varies.

## Counting primes on dominant exceptional surfaces

We record a reduction also applicable to any fixed proper closed
exceptional subset of \(S\times\mathbf P^1_{X'}\). In either
threefold the relevant points lie in the finite chart, have rational
\(A\), and have field exactly \(\mathbf Q(\sqrt\Lambda)\), detected
by \(X'\ne0,\infty\). All the proper subsets are fixed independently
of \(\Lambda\). Apart from finitely many fixed carrier points, the
number of possible primes in \([M,2M]\) is
\[
                           O(\sqrt{1+\log M}).                     \tag{3}
\]
For the exceptional subsets of \(Y\), the fixed carrier points
have already been handled by the curve argument above.

Decompose into geometric components over a finite normal extension.
Discard the finitely many primes ramifying in this extension. Then
\(\mathbf Q(\sqrt\Lambda)\) and the extension are linearly disjoint,
so a candidate on a component not defined over \(\mathbf Q\) lies
on the intersection with a distinct conjugate. Such intersections
have dimension at most one. Every proper image closure on \(S\)
has only finitely many rational carrier points, by the
[carrier procedure](../../../docs/audits/compact_quartics_20261212/effective.md)
§2, taking the union of conjugates when needed. This deals with
all components not dominating \(S\).

Each remaining component \(W\) is a geometrically integral
\(\mathbf Q\)-surface generically finite over \(S\). Let \(Z\) be
the finite normalization of \(S\) in its function field. Work on
the common open under birational identification, also restricting
to the smooth locus. Omitted subsets of \(W\) have dimension at
most one and hence give further finite lists of carrier points.
On the common open all identifications preserve the point field.

If \(Z\to S\) is étale, spread it out as finite étale over a
proper model of \(S\) outside a fixed finite set of primes.
By properness every rational \(A\) extends over this base. Pullback
along its section shows that the fields of the lifts are unramified
outside that fixed set. Thus all sufficiently large \(\Lambda\)
are excluded by ramification in \(\mathbf Q(\sqrt\Lambda)\).

Otherwise a smooth projective resolution \(V\) of \(Z\) is of
general type. We recall the
[dimension-three carrier argument](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a78bc0925dc40ea09694dff03778d8dd17f74a30/papers/conditional_few_variables/compact_six_line_43_dimension_three_20261211/README.md#source-exceptional-components).
Pulling back an invariant volume form gives \(\kappa(V)\ge0\).
For \(\kappa=0\), maximal Albanese dimension gives a birational
abelian model over an algebraic closure by
[Kawamata](https://numdam.org/item/CM_1981__43_2_253_0/).
The map from that model to \(S\) extends to a translated isogeny,
so the finite normalization would be étale. For \(\kappa=1\),
the canonical Iitaka fibration has genus-one geometric generic
fibre mapping nontrivially to \(S\). The elliptic direction of its
image is constant. Indeed on a connected smooth complex base open,
the images of the integral homology of the fibres, after saturation
in \(H_1(S,\mathbf Z)\), are locally constant and determine the
elliptic subvariety. This unique direction is Galois invariant
because the canonical fibration is defined over \(\mathbf Q\).
It would give a rational elliptic subvariety, contrary to the
\(\mathbf Q\)-simplicity of \(S\).

Apply degree-two Vojta on \(V\) with empty boundary, big class
\(K_V\) and error \(1/2\). Off a fixed proper subset,
\[
                    h_{K_V}\le\log\Lambda+O(1).
\]
Let \(P\) be the sum of the abscissa polar divisors on the carrier
and \(\pi:V\to S\) the projection. As \(K_V\) is big, one can take
\(b\ge1\) with a nonzero section of \(bK_V-\pi^*P\). Removing its
zero locus gives \(h_P(A)\le b\log\Lambda+O(1)\). All added proper
subsets again give finitely many fixed carrier points. For a point
with free label \(j\) the carrier estimate \(j^2\ll1+h_P(A)\)
holds by the quadratic canonical height and bounded torsion.
Thus only \(O(\sqrt{1+\log M})\) rational carrier points occur
in this case. Each one has a bounded number of geometric lifts
to \(Z\) by finiteness. Each lift in the common open determines
\(X'\) and hence at most one prime \(\Lambda\), proving (3).

## Effectivity under the explicit statement

The [explicit height procedure](../../../docs/audits/compact_quartics_20261212/effective.md)
§§1–2 and §4 applies over \(\mathbf Q\), with degree bound two
in both displayed uses above. One may search for nonzero sections
in (1) after clearing denominators and in the comparison with
\(\pi^*P\), and include their zero loci in the computed proper
sets. All additive height errors are computable by the same
procedure, giving a computable threshold in the threefold and
fixed-curve steps. Test étaleness on each finite normalization.
For the étale case compute the primes required to spread out
the proper model and finite étale map by clearing denominators
in the presentations and certificates. For the other case the
section search terminates by the general-type proof.

To tabulate a superset of the excluded primes in (3), take an
explicit upper bound on \(j^2\) using \(\log(2M)\) and the carrier
duplication bound. Enumerate these multiples and all torsion
translates, then compute the geometric fibres of each finite map
over them. Retain the lifts in the common open. Squareclasses of
the rational nonzero values of \((X')^2\) on these finite fibres
give the candidate primes by factorization. Equivalently bound
the number of lifts per fibre by the maximum number of module
generators on a finite affine cover of the base. For any finite
fixed-carrier lists required on \(Y\), use the curve version,
enumerating its finite exceptional set and bounding all smaller
primes by its height threshold. There is no need for an effective
prime number theorem. Count actual primes in the required
invertible congruence class in successive dyadic intervals
and compare with these computable bounds and any additional
exclusions. The ordinary prime number theorem in arithmetic
progressions guarantees termination when the combined exclusion
bound is \(o(M/\log M)\).
