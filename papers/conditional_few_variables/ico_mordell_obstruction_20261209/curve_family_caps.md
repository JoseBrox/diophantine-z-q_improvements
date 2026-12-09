# Effective Mordell closes the remaining higher-genus curve-cap case

## Result and exact setting

This continues the
[coupled curve-cap obstruction](../../../negative_results/papers/elliptic_divisibility/coupled_curve_cap_obstructions_20261125.md).
Its last unresolved curve case was a genuinely nonisotrivial family of
genus at least two over the input and reference. The supplied
`EffectiveMordell.lean` excludes that case under the hypotheses below.
It does so even if completeness asks for only one reference at each
integer. The argument does not classify higher-dimensional fibers or
supply a smaller Diophantine definition.

Retain the six-coordinate rational quotient source on

\[
 E:y^2=x^3-2x,\qquad P=(9/4,-21/8),\qquad q=\widehat h(P)>0.
\]

Its reference is \(H=[h]P\), with \(h\ne0\). The fixed
square-abscissa chart is the genus-one curve

\[
 E^{\mathrm{sq}}:\quad \eta_H^2=g_H^4-2,
 \qquad H=(g_H^2,g_H\eta_H).
\]

Let \(\mathcal B\) be a nonempty open subset of
\(\mathbf A^1_X\times E^{\mathrm{sq}}\), with a fixed
projective-coordinate height \(h_{\mathcal B}\). The source has

\[
 h_{\mathcal B}(X,H)\ll1+h(X)+qh^2,
 \qquad h(X)\ll1+qh^2.                                      \tag{1}
\]

The second inequality is a retained property of the original anchored
source. It is used below to dispose of exceptional base curves with
constant reference. A true multiplication witness has

\[
          X=m\in\mathbf Z\setminus\{0\},\qquad U=[mh]P.       \tag{2}
\]

Consider a **fixed** smooth projective family
\(\pi:\mathcal C\to\mathcal B\) of geometrically connected
curves of fixed genus \(g\ge2\), and finitely many fixed rational
functions on \(\mathcal C\), evaluated only on a specified open
where they are defined. A cap witness is required to give a rational
point of the corresponding fiber. Two applications are covered:

1. The physical numerator coordinate \(g_U\), with
   \(g_U^2=x(U)\), is one of those rational functions. The curve
   may simultaneously contain the charge and other algebraic data.
2. A nonzero charge \(s\) is one of those functions, and the
   separate retained charge equation
   \[
          r^2=1+(g_U/g_H^2)s^2
   \]
   holds. In this application retain the ordinary-abc charge lower
   bound of the cited coupled-curve note.

These are geometric hypotheses on the cap subsystem, not a conclusion
from its number of displayed coordinates. In particular we do not
assume that every construction with one, two or three extra ordinary
coordinates has curve fibers.

**Theorem.** Under the supplied effective Mordell statement, neither
application above can provide the cap witnesses (2) for unbounded
integer \(m\), even with a separately chosen reference at each
integer. A fixed finite menu of such families has the same obstruction.

The proof uses the precise plane-curve statement and its authenticated
source identity recorded in the [companion note](README.md). No
isotriviality or Jacobian-rank restriction is imposed in genus at least
two.

## 1. Uniform height bound for a fixed curve family

**Lemma.** For the fixed family above and any fixed finite list of
rational functions \(s_i\), there are a nonempty open
\(\mathcal B_0\subseteq\mathcal B\) and a constant \(C\)
such that, for every \(b\in\mathcal B_0(\mathbf Q)\) and
every rational fiber point \(Q\) in the stated domains,

\[
                       h(s_i(Q))\le C(1+h_{\mathcal B}(b)).      \tag{3}
\]

All data in this assertion are fixed before \(b\) or \(Q\).

### A bounded-degree plane model over the base

Choose a relative projective embedding of the family. Over
\(\mathbf Q(\mathcal B)\), a general linear projection of the
smooth embedded curve to \(\mathbf P^2\) is finite and
birational onto its image. This is the usual plane-model construction
for a projective curve in characteristic zero; the projection center
can be chosen over this infinite field. Its coefficients are finitely
many rational functions on \(\mathcal B\).

Spread the projection out and shrink the base once. It is then a
morphism on every fiber. It is finite onto its image: the fibers are
integral projective curves, the map is nonconstant on each, and a
proper quasi-finite morphism is finite. Shrink further to retain
degree one onto the image and constant image degree. These conditions
hold on the generic fiber and persist on an open by generic
flatness and the birational open. The resulting plane fibers have
equations

\[
              F_b(Y_0,Y_1,Y_2)=0
\]

of one fixed degree \(D\), with coefficients obtained by evaluating
fixed rational functions of \(b\). Their common normalization is
chosen on an open where a fixed nonzero coefficient remains nonzero.
The coefficient heights are consequently

\[
                      O(1+h_{\mathcal B}(b)).                    \tag{4}
\]

Every fiber image is geometrically integral, and its normalization is
\(\mathcal C_b\), of genus \(g\ge2\). No assertion that the
plane image is nonsingular is needed.

Use the three standard affine charts of \(\mathbf P^2\).
Each nonempty affine plane model is absolutely irreducible of genus
at least two, of degree at most \(D\), and has the coefficient
bound (4). The supplied plane Mordell inequality over
\(\mathbf Q\) therefore bounds both affine coordinates by
\(O(1+h_{\mathcal B}(b))\), uniformly on all three charts.
It applies to singular points of those plane models as well. Hence
the projective height of every image point satisfies the same bound.
The constants depend on the fixed family and degree, not on the
height of a particular fiber equation.

### Transfer back to the original functions

The finite morphism to the plane image pulls back
\(\mathcal O(1)\) to a relatively ample line bundle on
\(\mathcal C\). Comparing a fixed projective embedding with a
sufficient power of this bundle gives

\[
 h_{\mathcal C}(Q)
 \ll h_{\mathbf P^2}(\pi_{\mathrm{pl}}(Q))
                  +h_{\mathcal B}(b)+1.                         \tag{5}
\]

This is the relative finite-map height comparison proved in §2,
equation (5), of the cited coupled-curve note. Its uniformity can also
be seen by choosing the requisite sections over the generic base,
clearing their finitely many coefficient denominators, and shrinking
the base. Their coefficient heights are again bounded by (4).

Each fixed rational function \(s_i\) has an upper height bound
by a fixed multiple of \(h_{\mathcal C}(Q)+h_{\mathcal B}(b)+1\)
where it is defined. Combining this with (4), the plane Mordell
bound and (5) proves (3). Nonzero guards only restrict the points to
which the estimate applies; they do not change its constant.

This construction makes clear why the fixed-degree **linear**
coefficient-height hypothesis matters. An unspecified bound for each
individual fiber, or merely its finiteness of rational points, would
not establish (3).

## 2. Proper exceptional base loci do not carry unbounded integer inputs

The plane-model construction removed one fixed proper closed subset
of the two-dimensional input/reference base. Such a subset contains
only finitely many input values of source witnesses with
\(X\in\mathbf Z\), under (1).

To prove this, decompose it into finitely many curves and points. On
a curve where \(X\) is constant there is only one possible input.
On a curve where the reference is constant, (1) bounds the height
of the integer input and hence the input itself.

For every remaining component, both the reference map and \(X\)
are nonconstant. Its smooth projective normalization maps
nonconstantly to \(E^{\mathrm{sq}}\), so has genus at least
one by Riemann--Hurwitz. The function \(X\) has a nonempty
polar divisor. Siegel's theorem gives only finitely many points where
\(X\) is an integer. More explicitly, removing the poles makes
the normalization finite over the affine \(X\)-line; after
inverting fixed model primes, an integer \(X\)-value gives an
integral point for that affine model. Thus the usual integral-point
form of Siegel applies, without requiring the reference coordinates
themselves to be ordinary integers.

For components not geometrically integral over \(\mathbf Q\),
work over one fixed field defining their finitely many geometric
components; the finite singular and intersection sets may be removed.
The same fixed-field Siegel argument applies to the lifts of the
rational base points. This is exactly the base-locus argument of §1
of the earlier coupled-curve note, and it does not require infinitely
many references at any one integer.

A fixed finite menu contributes only a finite union of these
exceptional loci and constants. Thus it suffices to treat the common
nonempty base open of the height lemma.

## 3. Contradiction on true multiplication witnesses

In the numerator-coordinate application, (1) and (3) give

\[
                h(g_U)\ll 1+h(X)+qh^2.
\]

For (2), canonical-height comparison on the fixed elliptic curve gives

\[
                  h(g_U)=q m^2h^2+O(1),
                  \qquad h(X)=\log\max(1,|m|).
\]

Hence

\[
        q m^2h^2\le C\bigl(1+\log(1+|m|)+qh^2\bigr).           \tag{6}
\]

Since \(|h|\ge1\) and \(q>0\), dividing by \(qh^2\)
shows that \(m^2\ll1+\log(1+|m|)\). This bounds \(|m|\).

In the charge application, the retained doubled-point mass theorem
and ordinary rational abc give the uniform lower bound

\[
                 h(s)\ge\tfrac12 q m^2h^2-qh^2-O(1)
\]

at true witnesses. Combining it with (1) and (3) gives the same
conclusion. This includes a curve constraint on the charge alone,
as well as one that simultaneously parametrizes \(U\) and the
charge.

Section 2 handles the finitely many exceptional input values. This
proves the theorem. The conclusion is qualitative: neither an
evaluated numerical cutoff nor an effective version of the invoked
Siegel theorem is asserted.

## 4. A concrete surface test and the surviving scope

A natural one-coordinate surface candidate is the product-Kummer
condition

\[
              z^2=(g_U^4-2)\,B_b(s),\qquad b=(X,H),              \tag{7}
\]

where \(B_b\) is a fixed polynomial family, \(s\) is an
additional ordinary coordinate and the square roots are intended for
the retained finite-character encoder. The physical numerator chart
already supplies a nonzero rational \(\eta_U\) with

\[
                         \eta_U^2=g_U^4-2.
\]

Thus (7) is equivalent to \(B_b(s)\) being a rational square:
set \(t=z/\eta_U\). At a fixed base admitting one guarded pair
\((s_0,t_0)\), every allowed numerator point lifts by
\(z=\eta_Ut_0\). Here the extra guards are fixed rational functions
of the base, numerator and \((s,z)\) chart coordinates; they impose
no new restriction on the terminal old BB witnesses. Ordinary nonzero
guards that hold at the
known witness remove only finitely many points on this resulting
numerator curve, unless a genuinely new equation is imposed.
The original prepared BB recurrence argument in §4 of the earlier
coupled-curve note leaves arbitrarily large numerator labels on the
fixed base. Therefore this product-Kummer condition cannot bound
their growth. If it has no guarded pair at that base, it cannot
supply the required integer witness there either.

Adding the foreign-charge relation to (7), or using a branch
polynomial that does not split by the already rational
\(\eta_U\), restores genuine coupling. The resulting subsystem
can have surface fibers, and the curve theorem above does not apply
to them merely because they use few displayed coordinates. At
present there is no verified rational realization for the prescribed
points \(U=[mh]P\) on such a new coupled surface. The supplied
height conjectures do not assert that realization.

The earlier genus-zero/genus-one exclusions also retain their precise
hypotheses. Positive-rank recurrence excludes a cap when the old BB
preparation remains open along the varied curve, or when all the
retained equations are already satisfied on that curve. Rank-zero
Jacobian fibers have the linear torsion-height bound proved there.
We do not extend those statements here to additional coupled pole
predicates whose prepared rational realization need not persist.

Accordingly the new result closes the nonisotrivial genus-at-least-two
curve case identified in that earlier note. It leaves genuinely
higher-dimensional coupled fibers, a changed local extractor, and
new global pole-realization mechanisms outside its scope. It is not
a lower bound for all Diophantine definitions with at most nine
ordinary rational variables.
