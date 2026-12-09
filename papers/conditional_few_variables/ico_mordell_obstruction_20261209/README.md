# The supplied effective Mordell statement excludes the small-coefficient ico caps

## Result and scope

Assume the fixed-degree plane-curve height statement in the authenticated
`EffectiveMordell.lean` from Alpöge's supplied archive. Then the
[eight-coordinate ico coefficient anchor](../../elliptic_divisibility/ico_coefficient_anchor_20261125/README.md)
and its [seven-coordinate single-invariant restrictions](../../elliptic_divisibility/ico_single_invariant_20261125/README.md)
cannot have true multiplication witnesses for unbounded integer inputs.
This applies even when one chooses a single reference separately for each
integer. It does not require the separate generalized Szpiro conjecture
used in the [earlier obstruction](../../../negative_results/papers/elliptic_divisibility/ico_szpiro_obstruction_20261125.md).

The new point is a uniform **linear** height estimate for every fiber of
the actual fixed-degree coefficient family. Singular and reducible fibers
are included. A fiberwise finiteness assertion alone would not prove the
result.

This is an obstruction to those specified cap constructions. It neither
rules out definitions with seven, eight or nine variables nor improves a
current defining-polynomial count. The supplied statement is a
conjectural input, not a proved theorem or a Lean-verified proof.

## 1. The two exact inputs

The archive identity is recorded in the
[source recovery audit](../../../docs/audits/alpoge_source_recovery_20261209.md).
The file used here has SHA-256

```text
ce2d991133cb7bb241af7d03752acc94153e3a9bbf44dcb7d242ba00b6bf226a  EffectiveMordell.lean
```

Its components `Arithmetic.CurveHeights.Plane` and
`Arithmetic.SmoothCurve.PlaneGenus` imply the following specialization to
the rational field. If an absolutely irreducible polynomial
\(G\in\mathbf Q[W,T]\) has total degree at most \(D\), its
smooth projective normalization has genus at least two, and each of its
coefficients has logarithmic height at most \(H\), then every rational
zero satisfies

\[
 \max\{h(W),h(T)\}
 \le A_D(1+H)+B_D,\qquad
 A_D=(15D)^{2\cdot10^9},\quad
 B_D=(15D)^{4\cdot10^{16}}.                                      \tag{1}
\]

The source's number-field discriminant term vanishes over
\(\mathbf Q\). This formulation concerns all points of the affine
plane model, including its singular points. The very large constants
cause no problem here: they are fixed before the input integer and the
reference are chosen.

The geometric input is Fan–von Känel,
[*Rational points and rational moduli spaces*, arXiv:2501.17155v2](https://arxiv.org/html/2501.17155v2),
Corollary 7.1(ii), together with the definition in footnote 2 and its proof
in §6.2: **every geometric irreducible component of a nondegenerate ico
curve has geometric genus at least two.** This statement is not restricted
to generic, smooth or geometrically irreducible members of a family. The
explicit ico criterion and its equivalence with this geometric notion
are given in §1.3 and Lemma 7.7.

For

\[
 S=\{\sigma_2=\sigma_4=0\}\subset\mathbf P^4,
\]

nondegeneracy of an ico hypersurface section means that it avoids the
five coordinate points. Both forms

\[
 f_{a,b}=\sigma_1^{15}+a\sigma_3^5+b\sigma_5^3,
 \qquad f_v=\sigma_1^3-v\sigma_3                              \tag{2}
\]

have all five pure diagonal coefficients equal to one, for every
\(a,b,v\in\mathbf Q\). They therefore define nondegenerate
curves on \(S\), including all degenerate coefficient choices.
In particular neither form vanishes identically on \(S\), as can
also be seen by evaluating it at a coordinate point. The reduced
hypersurface section of the integral surface is a curve; repeated
components cause no change to the geometric genus assertion.

## 2. A fixed-degree plane lemma, including reducible fibers

Here \(h(x)\) denotes logarithmic Weil height, with \(h(0)=0\).

**Lemma.** Fix \(D\ge1\). Let
\(F\in\mathbf Z[W,T]\setminus\{0\}\) have total degree at
most \(D\), and let \(\mathcal U\) be an open subset of the
affine plane. Suppose that each geometric component of \(V(F)\)
meeting \(\mathcal U\) has geometric genus at least two. Under
(1), every \((w,t)\in V(F)(\mathbf Q)\cap\mathcal U\)
satisfies

\[
 \max\{h(w),h(t)\}
 \le C_D\bigl(1+\log\max(1,\|F\|_\infty)\bigr),             \tag{3}
\]

for an effective constant depending only on \(D\).

**Proof.** Divide out the content of \(F\), and choose a primitive
irreducible factor \(G\in\mathbf Z[W,T]\) vanishing at the
point. It is enough to bound its coefficient height uniformly. Under the
Kronecker substitution

\[
                    W=Z,\qquad T=Z^{D+1},
\]

the coefficients of every polynomial of total degree at most \(D\)
are preserved individually: the exponents \(i+(D+1)j\) are distinct
for \(i+j\le D\). The substituted \(G\) is an integral
factor of the substituted \(F\), whose degree is at most
\(D(D+1)\). The elementary univariate Mahler-measure bound for a
factor gives

\[
 \log\max(1,\|G\|_\infty)
 \le \log\max(1,\|F\|_\infty)
       +D(D+1)\log2+\tfrac12\log\binom{D+2}{2}.                 \tag{4}
\]

Indeed the coefficients of a polynomial of degree \(n\) are bounded
by \(2^n\) times its Mahler measure, Mahler measure is multiplicative,
the complementary nonzero integral factor has measure at least one, and
the measure of the substituted \(F\) is at most its coefficient
Euclidean norm. This also handles repeated factors of \(F\).

If \(G\) is absolutely irreducible, its geometric component meets
\(\mathcal U\), so (1) and (4) prove (3). Its coordinate functions
are nonconstant, as a plane component of genus at least two cannot be a
line on which either coordinate is constant.

Otherwise the distinct geometric factors of the irreducible
characteristic-zero polynomial \(G\) are permuted transitively by
Galois. A rational point on one factor lies on all its conjugates, hence
is a singular point of \(G=0\). In particular

\[
                 G(w,t)=G_W(w,t)=G_T(w,t)=0.                     \tag{5}
\]

The factor \(G\) is squarefree; the possible repetitions in the
original \(F\) have already been removed by choosing this irreducible
factor. Both coordinates occur in \(G\). For example an irreducible
polynomial in \(W\) alone with a rational zero would be linear and
absolutely irreducible, contrary to this case.

Irreducibility and characteristic zero therefore imply that both

\[
 R_W(W)=\operatorname{Res}_T(G,G_T),\qquad
 R_T(T)=\operatorname{Res}_W(G,G_W)
\]

are nonzero integral polynomials. By (5), they vanish at \(w,t\)
respectively. Their Sylvester determinants have at most \(2D\)
rows. If \(H_G=\log\max(1,\|G\|_\infty)\), the determinant
expansion gives the uniform bound

\[
 \log\max\{1,\|R_W\|_1,\|R_T\|_1\}
 \le 2D H_G+\log((2D)!)+2D\log(D(D+1)).                         \tag{6}
\]

An integral polynomial's rational root has height at most the logarithm
of its maximum coefficient, by the rational root theorem; remove an
initial power of its variable if the constant coefficient vanishes.
The root zero already has height zero. Equations (4) and (6) prove (3)
also in this case. This proves the lemma without enlarging the ground
field, so no unaccounted varying discriminant appears. \(\square\)

## 3. Application to the actual ico chart

Use the chart of the
[original ico cap](../../elliptic_divisibility/ico_exponential_cap_20261125/README.md),
which is Fan–von Känel's map (8.3). Its polynomials are

\[
\begin{aligned}
 a_0&=(t-1)(wt+w-1),& a_1&=w+t-w^2t-1,\\
 a_2&=w(1-t^2-w),& a_3&=t-w+w^2-t^2,\\
 A&=\sum_{i=0}^3a_i,& T_0&=\prod_{i=0}^3a_i,\\
 Z_i&=-A\prod_{\substack{0\le l\le3\\l\ne i}}a_l
       \quad(0\le i\le3),& Z_4&=T_0.
\end{aligned}
\]

Each \(Z_i\) has total degree at most twelve. The guard is
\(A T_0 a_0(a_0+a_2)\ne0\). On this open set the inverse map
(8.4) is defined and its composition with \(Z(w,t)\) is exactly
\((w:t:1)\), as verified by the explicit identities in the original
note. Consequently no component meeting the guard is collapsed to a
point or hidden in a base locus. Its image has the same function field
as the component.

Write \(a=A_1/d\), \(b=B_1/d\) using the positive least common
denominator, and set

\[
 L=h(a)+h(b),\qquad
 F_{a,b}(W,T)=d\,\sigma_1(Z)^{15}
            +A_1\sigma_3(Z)^5+B_1\sigma_5(Z)^3.                  \tag{7}
\]

Then \(d,|A_1|,|B_1|\le e^L\). The fixed chart has

\[
 \deg F_{a,b}\le180,
 \qquad \log\max(1,\|F_{a,b}\|_\infty)\le L+c_0,             \tag{8}
\]

with a fixed effectively computable \(c_0\). The polynomial is
nonzero, because the chart is dominant onto \(S\) and the form in
(2) does not vanish identically on \(S\).

Every geometric component of (7) meeting the guarded chart maps
birationally to a component of the nondegenerate ico curve
\(S\cap V(f_{a,b})\). Corollary 7.1(ii) verifies the genus
hypothesis of the plane lemma for **every** coefficient pair. It follows
that fixed effective constants \(C_1,C_2\) satisfy

\[
              \max\{h(w),h(t)\}\le C_1\bigl(h(a)+h(b)\bigr)+C_2
                                                                    \tag{9}
\]

at every guarded rational zero. This includes \(a=0\), \(b=0\),
reducible members, singular members and intersections of components.

For \(f_v\), the identical argument has degree at most 36 and gives

\[
                  \max\{h(w),h(t)\}\le C_3h(v)+C_4.             \tag{10}
\]

This is the promised uniform estimate. It is much stronger than the
exponential-in-boundary estimate used to motivate the cap, precisely
because the supplied Mordell statement is linear in logarithmic
coefficient height at fixed degree.

## 4. The completeness contradiction

Retain the fixed positive-rank elliptic curve and point of the old source,

\[
 E:y^2=x^3-2x,\qquad P=(9/4,-21/8),\qquad q=\widehat h(P)>0.
\]

On a true multiplication witness,

\[
 H=[r]P,\quad U=[mr]P,\quad r,m\in\mathbf Z\setminus\{0\},
 \quad w=g_U,\quad g_U^2=x(U),
\]

so the fixed canonical-height comparison gives

\[
                         h(w)=q m^2r^2+O(1).                    \tag{11}
\]

The eight-coordinate relation proves for every actual solution the
coefficient budget

\[
                    h(a)+h(b)\le q r^2/100+O(1),                 \tag{12}
\]

with constants independent of both indices. Equations (9)–(12) imply

\[
              q m^2r^2\le (C_1/100)q r^2+C_5,
 \qquad
              m^2\le C_1/100+C_5/q,                            \tag{13}
\]

after enlarging the nonnegative constant \(C_5\), since
\(|r|\ge1\). Thus only bounded true multipliers can occur, even
when \(r\) and the lift are chosen independently at each integer.
No assertion that there are infinitely many reference choices for a
fixed input was used.

The seven-coordinate substitution \(a=-v^5,b=0\) inherits this
contradiction as a restriction. The alternative anchor using the
arguments \((X,v)\) proves \(h(v)\le q r^2/100+O(1)\), so
(10) and (11) give the same conclusion directly. Adding finitely many
integer roots cannot repair failure at unbounded integer inputs.

**Finite-projection corollary.** Also retain the original arithmetic
hypotheses under which the eight-coordinate relation is sound, including
its fixed reference cutoff. That soundness theorem says that every
actual solution has \(X=m\in\mathbf Z\) with the true
multiplication relation used in (11). Equation (13) therefore bounds
every input in the relation's rational projection. The projection is
finite. The same holds for either sound seven-coordinate restriction,
and remains true after adjoining any finite set of exceptional integer
inputs. This corollary uses both the old soundness theorem and the new
effective Mordell hypothesis; effective Mordell alone is not being
asserted to identify the inputs.

There is a useful broader version. Suppose a fixed-degree ico cap uses
coefficients that are fixed rational functions of the earlier data
\((X,H)\), on a fixed guarded chart. Their total logarithmic height
on a true witness is

\[
                         O(1+\log(1+|m|)+q r^2).
\]

As long as the resulting ico section is nondegenerate at every retained
witness, the same fixed-degree plane argument gives

\[
        q m^2r^2\ll1+\log(1+|m|)+q r^2.
\]

Dividing by \(q r^2\ge q\) bounds \(|m|\). This also closes the
one-reference-per-integer loophole for the original direct ico cap whose
hyperplane coefficient is a fixed rational function of the reference.
It does not cover arbitrary coefficient choices constrained only by
small denominator support: their numerators may have arbitrarily large
height, and (9) then supplies no contradiction.

## Disposition

Under the supplied effective Mordell hypothesis, the specified
small-coefficient ico route cannot supply the missing unrestricted
variable reduction. The previous ordinary-abc-only notes retain their
stated scope; this new obstruction uses an additional conjectural input
already available in the user's requested bundle. It does not claim that
ordinary rational abc alone excludes the remaining single-invariant
branch. The proof is mathematical; no finite computation is being
presented as evidence for the conjectural input or for an asymptotic
existence statement.
