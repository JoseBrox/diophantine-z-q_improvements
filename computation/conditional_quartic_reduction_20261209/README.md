# Local cancellation on actual elliptic points in the two-linear detector

## Theorem and scope

A proposed simplification of the reciprocal detector replaces its squared
primary reciprocal term by a second linear term at the same scalar power:

\[
 W_{\rm lin}=1+cC^4-c^3\overline I^{\,4}
                  +c^2(J+\overline K),
\]

where, over \(K=\mathbf Q(\sqrt2)\),

\[
 C=X S_U-S_H,\quad I=X S_V-S_{H-R_0},\quad
 J=X^2 f(H)f(U),\quad K=X^2 f(H-R_0)f(V),
 \qquad f(Q)=1/x(Q),\quad S_Q=y(Q)/x(Q).
\]

Both reciprocal products have existing quadratic expressions in the joint
chart, so this is a tempting way to delete the primary reciprocal-square
register. The original local extraction argument does not survive. Its
failure occurs on genuine local elliptic points at arbitrary prescribed
depth, while the reference, comparison, norm, reciprocal-gate and local
pole equations are still soluble. This is stronger than an unconstrained
valuation-vector example. It is not a global rational false input and
gives no lower bound for arbitrary quartic definitions.

**Local theorem.** For every prime \(p\equiv1\pmod8\), every
\(X\in\mathbf Z_p^{\times}\) and integer \(d\ge1\), there are
local points in the original reference and translated-pair chart such
that, in one slot,

\[
 C=\overline I=0,\qquad J+\overline K=0,
 \qquad v_p(J)=v_p(\overline K)=-4d.
\]

Thus \(W_{\rm lin}=1\) in that slot for every \(c\). In particular,
take \(c=p^{-\mu}\) for any positive odd integer \(\mu\), a consumed
scalar valuation. The successful-slot condition \(v_p(W)>-\mu/2\)
holds, but both reciprocal
products are poles, and the corresponding points approach the nonzero
two-torsion point rather than the identity. One may take the noninteger
rational input \(X=1/2\).

There is a stronger version at \(c=p^{-\mu}\): one can instead arrange
\(\overline I=0\), \(C=-3/(4p^d)\), and
\(J+\overline K=-p^\mu C^4\), still with both reciprocal valuations
equal to \(-4d\). Then \(W_{\rm lin}=1\) although a slope error is
a pole. This second version rules out repairing the original local
argument merely by accepting points near two-torsion as well as points
near the identity. Since infinitely many primes are 1 modulo 8, enlarging
a fixed finite exceptional set cannot remove this obstruction.

We first give the concrete proof at 17 and \(\mu=1\), then its uniform
extension to every prime and valuation asserted above.

## Actual local curve points

Use the source curve and translating point

\[
 E:y^2=x^3-Dx,\quad D=11-6\sqrt2,\quad
 R_0=(a,ab),\quad a=1+\sqrt2,\quad b=4-2\sqrt2.
\]

The two embeddings into \(\mathbf Q_{17}\) send \(\sqrt2\) to
\(r,-r\), where \(r\equiv6\pmod {17}\). Write
\(D_+=11-6r\), \(D_-=11+6r\). Then

\[
 D_+D_-=49,\qquad D_+\equiv9,\quad D_-\equiv13\pmod {17}.
\]

Let \(T=(0,0)\). For a formal point \(Q\) at the identity, put
\(z=-x(Q)/y(Q)\). Direct substitution into the curve equation gives

\[
 x_D(z)=z^{-2}v_D(z),\quad
 v_D(z)^2-v_D(z)-Dz^4=0,\quad v_D(z)\equiv1\pmod {17}.
\]

The derivative \(2v_D-1\) is a unit. Consequently
\(v_D(z)\in1+z^4\mathbf Z_{17}[[z]]\), giving the unique formal
point for each nonzero sufficiently small \(z\). Adding \(T\) has the
exact formulas

\[
 x(Q+T)=-D/x(Q),\qquad S_{Q+T}=-S_Q=1/z,
 \qquad f(Q+T)=-x_D(z)/D.
\]

Set \(z_+=17^d\). In the plus slot take

\[
 H_+=T+Q_{D_+}(z_+),\qquad U_+=T+Q_{D_+}(Xz_+).
\]

Then \(C_+=0\) identically, and

\[
 J_+=\frac{V_+(z_+)}{D_+^2z_+^4},\qquad
 V_+(z)=v_{D_+}(z)v_{D_+}(Xz)\in1+z^4\mathbf Z_{17}[[z]].
\]

In the minus slot prescribe

\[
 H_-=R_{0,-}+T+Q_{D_-}(z_-),\qquad
 V_-=T+Q_{D_-}(Xz_-).
\]

Thus \((H-R_0)_-=T+Q_{D_-}(z_-)\), so \(I_-=0\) and
\(K_-=V_-(z_-)/(D_-^2z_-^4)\). These choices of \(H_+\) and
\(H_-\) are compatible: at a split prime the local points of
\(\operatorname{Res}_{K/\mathbf Q}E\) are exactly the product of
the two local elliptic curves. No global cyclic-subgroup membership is
asserted or needed for the counterexample to the local lemma.

Put \(z_-=tz_+\). Exact cancellation is equivalent to

\[
 D_+^2 V_-(tz_+)+D_-^2t^4V_+(z_+)=0.                 \tag{1}
\]

Modulo 17 this is \(D_+^2+D_-^2t^4=0\), with root \(t=5\).
Indeed \(t=2D_+/7\) modulo 17, and \(2^4=-1\) there.
The derivative is \(4D_-^2t^3\ne0\pmod {17}\); the contributions
from derivatives of \(V_-\) vanish modulo 17. Hensel's lemma gives
a unique solution \(t\equiv5\pmod {17}\) of (1). Both reciprocal
products have valuation \(-4d\), proving the claim.

## Hiding a negative slope valuation

Keep the reference choices but replace the plus endpoint by
\(U_+=T+Q_{D_+}(4Xz_+)\). Then

\[
 C_+=-\frac{3}{4z_+},\qquad
 z_+^4J_+=\frac{A_+(z_+)}{D_+^2},\qquad
 A_+(z)=\frac1{16}v_{D_+}(z)v_{D_+}(4Xz).
\]

Keep \(V_-=T+Q_{D_-}(Xz_-)\), so \(I_-=0\). For \(c=1/17\),
the equation \(J_++K_-=-17C_+^4\) is

\[
 D_-^2t^4A_+(z_+)+D_+^2V_-(tz_+)
 +17\frac{81}{256}D_+^2D_-^2t^4=0.                 \tag{2}
\]

Modulo 17 the final term vanishes and \(A_+\equiv1/16\).
Equation (2) has the root \(t=10\), twice the previous root, with
nonzero derivative \(4D_-^2t^3/16\). Hensel again gives an exact
solution at every depth. Its substitution gives

\[
 1+cC_+^4+c^2(J_++K_-)=1,
 \qquad v_{17}(C_+)=-d<0.
\]

The chart-guard and norm/pole arguments below apply unchanged.

## Every prime 1 modulo 8 and every consumed odd depth

For a prime \(p\equiv1\pmod8\), choose a square root of 2 in
\(\mathbf Q_p\) and a residue \(\xi\) with
\(\xi^4=-1\pmod p\). These exist by the quadratic character of 2
and cyclicity of the multiplicative group of the residue field. The
identities \(D_+D_-=49\) and \(D_\pm\in\mathbf Z_p^\times\) hold.
The leading root of (1) is \(t=\xi D_+/7\), and that of (2) is
\(t=2\xi D_+/7\). Both derivatives are units.

Replace 17 by \(p\) in the formal setup, put \(z_+=p^d\), and
replace the coefficient 17 in (2) by \(p^\mu\). For every positive
\(\mu\), this coefficient vanishes modulo \(p\), so the same
simple-root proof applies. Odd \(\mu\) are the consumed valuations.
Also \(p\ne3\), so \(v_p(-3/(4p^d))=-d\). This proves the asserted
generality. Infinitely many primes are 1 modulo 8 by Dirichlet's theorem,
so any fixed finite exceptional set can be avoided.

## Chart compatibility and guards

The unused slots \(U_-\) and \(V_+\) are free local elliptic points.
Choose them outside the finitely many exclusions of the reference and
translated-pair chart, and define the difference point to be \(U-V\).
There is no separately prescribed value of that difference to satisfy.
In each slot, with one endpoint fixed, coincidences, zero abscissas,
identity differences and any specified finite list of secant/chart
denominators exclude only finitely many choices of the other endpoint.
The local elliptic curve has infinitely many points, so these conditions
can be avoided simultaneously.

The reference pair \(H,H-R_0\) is also in its original open chart.
The specified points near \(T\) have small but nonzero abscissas.
The other two points reduce to \(T-R_0\) and \(T+R_0\), respectively,
whose abscissas are nonzero: \(x(R_0+T)=-D/a\equiv6\pmod {17}\)
in both slots. Since \(R_0\) is neither the identity nor two-torsion,
the reference points are distinct and the excluded identity/zero-abscissa
values are avoided. Equivalently, the inverse maps of the source's
three-coordinate reference theorem are defined for these points. The
joint quadratic equations therefore have the actual local lifts supplied
by their rational inverse chart. This argument uses the parent chart's
proved equivalence, rather than treating its physical tests as independent
variables.

## The norm and pole do not repair the cancellation locally

The free slots can additionally be chosen so \(\operatorname{Tr}W\ne0\).
This is a nonempty open condition: \(W_+=1\), and the other slot is a
nonconstant rational function of the two remaining elliptic variables.
For example varying \(V_+\) gives a fourth-order slope term in
\(I_+\); the remaining reciprocal contribution involving \(V_+\)
has only second-order growth near the identity, so it cannot make that
slot identically \(-1\). Hence

\[
 D_g=\frac{\operatorname{Nm}(W-1)}{\operatorname{Tr}W}=0,
 \qquad t_0=1+c.
\]

At \(c=p^{-\mu}\), the actual pole input is

\[
 b_{\rm pole}=\frac{7p^\mu}{(1+p^\mu)^2},
 \qquad v_p(b_{\rm pole})=\mu.
\]

The native pole is locally soluble: set its conic coordinate \(e=1\),
both square witnesses to zero, and both product coordinates equal to
\(\sqrt{1-b_{\rm pole}}\), which exists because
\(1-b_{\rm pole}\equiv1\pmod p\). The source's projective change
of variables is defined for this witness. Thus the local pole cannot
restore the lost reciprocal-sign information.

This excludes the proposed local extraction lemma. It does not construct
a global rational triple in the retained cyclic subgroup, prove contact
realization of the chosen scalar, or refute every possible global
soundness proof for a modified polynomial. The record counts are unchanged.

## Reproduction and source

Run `python -B check.py`. The checker uses only integer modular arithmetic.
It lifts both embeddings, the actual formal-curve units and equations (1)--(2)
modulo \(p^{16}\), for \(p=17,41,73,97\), at depths 1 through 5
and unit inputs \(1/2,1,2,3,5\), giving 200 cancellation lifts. It checks the curve identities and cancellation after
clearing the explicitly known pole denominator. The analytic Hensel proof
establishes the all-depth assertion; finite checks do not replace it.

The parent formulas and chart equivalence are from
[`linear_reciprocal50_20261127`](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/README.md),
Sections 1--3, and its 47-variable descendants. This package supplies a
new scoped obstruction, not a defining-variable reduction.
