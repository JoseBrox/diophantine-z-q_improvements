# Integral anchors on exceptional curves

Assume the fixed-number-field case of reduced-boundary Vojta in
dimensions at most five, conditional on Alpöge's. Use the same
rank-one surface \(S=\operatorname{Res}_{K/\mathbb Q}E\) as in the
[main proof](README.md), with \(K=\mathbb Q(\sqrt2)\).
The geometric splitting over \(K\) has two elliptic coordinates \(A_i\).
Put
\[
  k=(qq')^2,\qquad
  t_0(A)=6+\frac{\lambda_1 x(A_1)+\lambda_2 x(A_2)}{k},\qquad
  g(X,A,T)=8k\big(X^4+Tt_0(A)X^2\big).
\]
Here \(\lambda_i\) are the conjugates of the chosen trace weight.
Restrict to the chart with both \(A_i\) finite. We also treat any
fixed rational \(A\) in that chart by replacing \(S\) by a point
and \(t_0\) by the resulting constant. In the moving case the
zero locus of \(t_0\) on this chart is smooth. Indeed at a critical
point both abscissa differentials vanish, so both elliptic points
are finite two-torsion. All three roots in each factor are real.
The negative roots are \(-(3\mp\sqrt2)\); these lower bounds and
\(0<\lambda_i/k<1\) give \(t_0>0\) at every real pair, hence at
all those critical points. For a fixed rational carrier point the
same positivity shows \(t_0\ne0\).

Consider a smooth projective geometrically integral curve \(C\)
with nonconstant \(f:C\to\mathbf P^1\) of degree \(m\ge2\)
and at least one pole of odd order. Apply this argument simultaneously
to the finite collection remaining in the [main proof](README.md)
after the all-even exclusion. On such a curve \(f=q^2q' F\), and
the equation is
\[
                           f(z)=g(X,A,T)+B .
\]
Here \(z\) denotes a point of the normalization of the exceptional
curve. The argument gives a common choice of coefficients for all
these maps, using the [no-section lemma](no_section.md).

## 1. Choice of sequence

Choose an integer \(B_0>0\) avoiding all finite critical values
of the finitely many functions \(f\). This only excludes a finite
set, independently of any later specialization of \(A\). Use
two distinct positive primes \(p_w,p_T\) and set
\[
                w=p_w^n,\qquad B=B_0+w,\qquad T=p_T^j .
\]
For a required congruence of \(B\), take the primes prime to the
modulus, prescribe the target minus one for \(B_0\), and restrict
\(n\) to multiples of the corresponding order. Take \(j\) even
and divisible by any required residue periods. Thus \(T\) is a
positive square, and \(w,T\) are units outside a single finite set.
The exponents \(j,n\) vary independently. In Section 4 we first
freeze \(j\), then take \(n\) sufficiently large for that fixed \(j\).

## 2. A logarithmic volume form

Write \(\mathcal G=S\times\mathbb G_m^2\). On the chart where
\(A_i,X,f(z)\) are finite let
\[
     \mathcal Y:\quad f(z)=g(X,A,T)+B_0+w,\qquad T,w\ne0 .
\]
This is smooth and integral by solving for \(w\).
Its dimension is five for the surface and three for fixed \(A\).
Take the closure of its graph in a projective product retaining
the \(A,X,z,T,w\) projections. Resolve with normal crossings
boundary \(\Delta\) given by the reduced preimage of zeros and
poles of \(T,w\) alone. The modification can be made an
isomorphism on the displayed chart. The resulting smooth proper
model is denoted by \(Y\). The map to \((\mathbf P^1)^2\)
extends the two unit coordinates, and the points under consideration
avoid \(\Delta\) outside fixed places by the unit condition.

We show that \(K_Y+\Delta\) is big. Work over an algebraic
closure, descending bigness by invariance under field extension.
Choose a nonzero differential \(\eta\) on \(C\). In positive genus
take it holomorphic, and in genus zero with at least two poles of
\(f\) take a logarithmic differential with simple poles at two of
them. In genus zero with a single pole of \(f\), take a coordinate
on the affine line with that point at infinity and its differential,
having a double pole there. Write \(\omega_A\) for the invariant
abelian volume form, or 1 for fixed \(A\). Use
\[
         \Omega=
        \frac{\omega_A\wedge dX\wedge\eta\wedge d\log T}{w}.
\]
It is nonzero. Differentiating the defining equation, one can
replace \(dX\) by \(d\log w\) and the denominator by \(g_X\),
up to sign. Similarly one can replace \(\eta\) with denominator
\(df/\eta\), or \(d\log T\) with denominator \(8kX^2 Tt_0\).
On the moving surface one can replace an elliptic invariant
differential in \(\omega_A\) by \(d\log w\), dividing instead
by the derivative of \(g\) in the corresponding invariant vector
field. All these identities are in the function field.

Let \(v\) be the valuation at a prime divisor of \(Y\), normalized
to integer values. Initially allow a simple log pole at this divisor
by writing \(\operatorname{ord}_{\log}\Omega=v(\Omega)+1\). Logarithmic
differentials of rational functions are integral in the local
logarithmic cotangent lattice. A function vanishing to order
\(j>0\) has differential of log order at least \(j\) by
\(dh=h\,d\log h\). For poles the same lower bound holds with
their signed order. Products below use exterior multiplication
in this lattice.

Put \(a=-v(X)\), \(e=-v(T)\) (signed), \(c=\max(0,-v(f))\).
Let \(d_i\ge0\) be the local depth of \(A_i\) at its identity,
zero away from it; put \(d=\max d_i\) and \(d_\Sigma=\sum d_i\).
Take both quantities zero for fixed \(A\). An invariant
differential on the \(i\)-th factor has log order at least \(d_i\).
The differential \(\eta\) has log order at least \(-c/m\):
the only possible loss is the double pole in the single-pole
case, where a local parameter \(r\) on \(C\) has
\(v(r)=c/m\) and \(dr/r^2\) has log order at least \(-c/m\).
If \(c>0\), the function \(\eta/df\) has valuation at least
\(c-c/m\) by the same local calculation on the curve, including
the logarithmic and holomorphic cases.

Set
\[
                 M_v=\max(0,4a,2a+e+2d,c,-v(w)).
\]
Whenever \(M_v>0\) the displayed forms give
\[
 \operatorname{ord}_{\log}\Omega\ \ge\
        M_v-a+d_\Sigma-c/m\ \ge\ M_v/4+d_\Sigma .                  \tag{1}
\]
To see this consider each possible maximum.

* For \(M_v=-v(w)\) use the original formula. For \(M_v=c>0\)
  use the formula with \(\eta/df\).
* If \(M_v=4a>2a+e+2d\), then \(-v(g_X)=3a\) since the quartic
  derivative strictly dominates. Omit \(dX\).
* Suppose \(M_v=2a+e+2d\) and \(d>0\). Omit the invariant
  differential for a slot with \(d_i=d\). Its derivative of
  \(g\) is \(8X^2 T\lambda_i\) times the invariant derivative
  of the abscissa, whose pole has order three at the identity.
  This gives log order at least
  \(2a+e+3d-a+(d_\Sigma-d)-c/m\), as required. Even cancellation
  between the two abscissae cannot cancel the single-slot derivative.
* For \(M_v=2a+e\) and \(d=0\), omit \(d\log T\) if \(t_0\)
  is a unit. Otherwise the smoothness of its zero divisor gives
  an invariant derivative of \(t_0\) which is a unit. Omit the
  corresponding elliptic differential. Both give the required
  contribution \(2a+e\) from division by the derivative.
  In the fixed case \(t_0\) is always a unit.

These cases allow ties, and the last bound in (1) uses \(m\ge2\).

If \(M_v=0\) then \(a\le0,\ 2a+e+2d\le0\), and we claim
\(\operatorname{ord}_{\log}\Omega\ge d_\Sigma-a\).
When \(2a+e+2d=0\) use the same last two cases. If
\(2a+e+2d<0\) and \(a=0\), the derivative \(g_X\) is a unit
from its quartic term and we can omit \(dX\).
If \(a<0\) and \(2a+e+2d<0\), then \(g\) vanishes in the residue
field. A unit \(w\) gives the bound immediately; otherwise
\(f\) reduces to \(B_0\) and \(df\) is a unit in a local
parameter, by Section 1. Use the formula omitting \(\eta\).

This verifies regularity of \(\Omega\) as a section of \(K_Y+\Delta\),
including the distinction between the log and ordinary orders.
Outside \(\Delta\) both \(T,w\) are units. In the finite chart
regularity is immediate, and at its missing divisors either
\(M_v>0\) or \(d>0\), giving strictly positive log order.

For bigness, use the algebraically independent functions
\[
                    x(A_1),x(A_2),X,f(z),T,
\]
omitting the abscissae for fixed \(A\). At every pole of any
of these functions the log order calculated above is at least
one quarter of its pole depth. For \(T\) this follows directly
from
\(M_v-a+d_\Sigma-c/m\ge M_v/2-a\ge e/2\),
also using the bound \(d_\Sigma-a\) when \(M_v=0\).
For an abscissa the pole depth is \(2d_i\).

Outside \(\Delta\) one must subtract one from log order.
At a pole of any listed function there, the log order is in
fact at least two. For \(M_v>0,d>0\) this follows by integrality
from (1). For \(M_v=0,d>0\) we have \(a\le-d\) since \(e=0\),
so \(d_\Sigma-a\ge2d\). If \(d=0\) and a pole occurs, then
\(a>0\) and \(c=4a\) since \(T,w\) are units. In this case
the bound is at least \(3a-4a/m>1\) for \(m\ge3\).
For \(m=2\) the odd-pole assumption ensures two simple poles;
\(\eta\) then has at most simple poles, so the \(c/m\) loss
in (1) is absent and the bound is \(3a\).

Consequently as a log-canonical section \(\Omega\) vanishes
to order at least one eighth of each listed pole depth.
Multiplying \(\Omega^{8N}\) by every monomial of total degree
at most \(N\) in the displayed functions gives linearly
independent sections. This proves bigness. The fixed-field
Vojta inequality on \((Y,\Delta)\), applied with \(K_Y+\Delta\)
as big class and small error, confines the unit-coordinate
points in the chart to a proper closed subset. Indeed the
truncated counting function is bounded, a big height bounds
an ample height off another proper set by Kodaira's lemma,
and the remaining bounded-height set is finite by Northcott.

## 3. From proper subsets to isogenies

Suppose the image of the relevant rational points is dense in
\(\mathcal G\). Replace the restricted point set on \(\mathcal Y\)
by a dense subset of an irreducible component of its Zariski
closure which still dominates \(\mathcal G\). Since the constraint
in Section 2 is proper and the generic relative dimension is one,
this component is generically finite over \(\mathcal G\).
Pass to the finite normalization \(Z\) of \(\mathcal G\) in
its function field. On the common dense open there are dense
fixed-field points on \(Z\), integral outside a fixed finite set
with respect to its open model over \(\mathcal G\).
For the latter assertion spread out the finite map and use
properness over every integral point of the semiabelian model.
The finitely many primes required for spreading and good reduction
are harmless. The abelian factor is proper and both torus
coordinates are units there.

Use Kawamata's structure theorem for finite morphisms to semiabelian
varieties, in the form of [Noguchi–Winkelmann–Yamanoi, Theorems
2.12 and 2.13](https://arxiv.org/html/math/0507122#S2.E12).
If \(\bar\kappa(Z)>0\), a finite étale cover \(\widetilde Z\)
admits a surjective morphism to a positive-dimensional normal
variety \(Z_0\) of log general type. The required algebraic data can be taken over
a fixed finite extension. To see this spread the finite étale cover, the dominant morphism and
a smooth log compactification of the target over a finitely
generated extension of that field, and specialize at an algebraic
point in the good open. Retain finitely many plurilogarithmic
sections giving a generically finite linear system, so log
bigness holds after specialization. Finiteness and étaleness
over the fixed source, geometric integrality, dominance,
the open target and its smooth normal-crossings compactification
may all be retained after shrinking by spreading out the finite
presentation data.

Lift the integral points through the finite étale cover. Their
fields of definition have bounded degree and are unramified
outside a fixed finite set by spreading out the cover and pulling
it back over the integral sections. Hermite–Minkowski thus puts
all lifts in one fixed number field. Taking all lifts of the
dense set gives a dense integral set upstairs. Its image in
\(Z_0\) is again dense and integral outside fixed places.
Use a resolution proper over \(Z_0\) and a smooth compactification
with reduced normal-crossings boundary equal to its complement.
On the smooth open where the resolution is an isomorphism, the
rational lifts are still dense and integral by properness.
The fixed-field Vojta argument of Section 2 contradicts this
density since the target is of log general type. The dimension
here is at most \(\dim\mathcal G\). This use of Vojta requires
no uniformity over varying number fields.

Kawamata also gives \(\bar\kappa(Z)\ge0\), and equality implies
that \(Z\) is semiabelian and its finite surjection to \(\mathcal G\)
is étale. After a translation this map is an isogeny. It is
dominated by multiplication by a positive integer \(N\) on
\(\mathcal G\), since a sufficiently divisible multiplication
kills its finite kernel. Over an algebraic closure all translations
can be absorbed in that parametrization. The original component
therefore supplies rational functions \(z,X\) satisfying
\[
 f(z)=8k\big(X^4+t_0([N]A)v^N X^2\big)
           +B_0+u^N
\]
over the function field of \(S\times\mathbb G_m^2\), or the
same with \(t_0\) fixed. The [geometric no-section argument](no_section.md)
excludes both cases over the algebraic closure, without any
fixed-field rationality requirement.

## 4. Choosing the two exponents after nondensity

The relevant image is therefore contained in a proper closed subset
of \(\mathcal G\). All candidate images lie in a fixed finitely
generated subgroup whose abelian projection is the union of
the cyclic subgroup and its finitely many torsion translates,
and whose torus coordinates have the form
\((p_T^j,p_w^n)\).
By Mordell–Lang for semiabelian varieties, intersection with
a proper closed subset consists of finitely many cosets of
subgroups of this finitely generated group.
Each coset lies in one of the conditions
\[
        A=A_{\rm fixed},\qquad j=j_{\rm fixed},\qquad n=n_{\rm fixed},
\]
after splitting off finite torsion. Indeed if all three
exponents (the abelian label, \(j\), and \(n\)) vary on the
subgroup then some element has all three nonzero, since a
lattice is not a finite union of proper rational linear subspaces.
The cyclic subgroup it generates projects densely onto \(S\)
by the carrier's cyclic density, and densely onto the entire
torus by multiplicative independence of the two primes.
A connected algebraic subgroup of a product of an abelian
variety and a torus with both projections surjective is the
whole product. Its intersection with the torus has identity
component a subtorus, and the quotient image gives a morphism
from an abelian variety to a torus, hence is constant. Applying
this to the identity component of the cyclic closure contradicts
properness.

For each of the finitely many remaining carrier values repeat
Sections 2–3 with \(S\) a point. The same Mordell–Lang argument
then gives only finitely many additional forbidden \(j\) or
\(n\). This costs no new coefficient choices by Section 1.
For the finite family of curves take the union of the forbidden
lists. First choose \(j\) outside its finite list in the allowed
progression and freeze \(T\). Apply the ordinary source height
argument at this fixed shift. Finally choose \(n\) outside its
finite list, within its required congruences and sufficiently
large for that fixed height estimate. The square \(T\) preserves the asymmetric
valuation parity in the source comparison and the prescribed
unit class at the inert places. In particular no error
term for a growing shift or a growing exceptional family was
used.
