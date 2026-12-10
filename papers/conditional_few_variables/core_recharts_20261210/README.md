# Core recharts and an unequal-weight two-linear detector

## Status

The 44-coordinate quartic's 39-coordinate carrier/comparison/pole
core admits the exact width-neutral ratio chart and the following
all-depth local replacement. These isolate two possible routes
to deleting helper registers. Neither is yet a 38-coordinate
compiler. In particular a field-level rational formula is not a
quadratic residual, and none of the rational formulae below is
being counted as a free quadratic computation.

## 1. Six-field ratio chart for the numerator pair

Use the translated-secant chart of the
[50-coordinate parent, Section 1](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/README.md)
before the reference-product scaling. Here \(K=\mathbf Q(\sqrt2)\),
\(D=11-6\sqrt2\), \(E:y^2=x^3-Dx\), and \(X_2=X^2\)
is an existing scalar register. The six field coordinates
\(s,t,F,G,h,d\) satisfy, with \(p=h+s+t\),
\[
 d=pF=hG,\quad D(F+G)=(s-t)h-t^2,\quad
 X_2^2=d(s-t)-DFG.                                      \tag{1}
\]
The complete parent chart recovers the distinct numerator
points with \(s=X S_U,\ t=X S_V,\ F=X^2/x(U),\
G=X^2/x(V)\) and the scaled difference abscissa \(hp\).

For \(X\ne0\), replace \(G,d\) by \(r,L\) and use
\[
 p=rh,\quad DF(1+r)=(s-t)h-t^2,\quad L=sF,\quad
 X_2^2=DF^2+sL.                                         \tag{2}
\]
This is again four field quadrics in six field witnesses
\(s,t,F,r,h,L\), without an inverse register. Indeed the last
row excludes \(F=0\). If \(r=0\), then \(p=0\),
\(h=-s-t\), and \(DF=-s^2\); the last row gives \(X_2^2=0\),
a contradiction. Set \(G=rF,\ d=pF=hG\). From the
secant row,
\[
 p(s-t)-DrF=s^2+DF,
\]
which proves the last old row as well. Conversely the
old chart has \(F,G\ne0\) for nonzero \(X\), so use
\(r=G/F,\ L=sF\); the same identity proves (2).
No tangency or finite two-torsion difference is lost.

At \(X=0\), use the original explicit reference \(H=2R_0\),
\(s=S_H,\ t=S_{H-R_0}\), \(h=t^2/(s-t)\), \(F=L=0\),
\(r=(h+s+t)/h\). Here \(t=4-2\sqrt2\ne0\) and
\(s-t\ne0\) by the parent fixture, so the four equations
hold. This claims the needed zero-input chart witness,
not equality of all the degenerate zero fibers.

The ratio chart replaces two field helpers rather than
deleting one, and has no extra \(\mathbf Q\)-coordinates.
Its scaled reciprocal products are not the two old
quadratic expressions in reference-scaled \(Y,Z\).
That compatibility has to be proved before using this
chart as part of a defining quartic.

## 2. Two linear reciprocal tests with different weights

The previously rejected two-linear detector
\(1+cC^4-c^3\bar I^4+c^2(J+\bar K)\)
admits genuine local cancellations. It is not safe to delete
the primary squared reciprocal register in that expression.

There is, however, an all-odd-depth alternative using two
*linear* reciprocal products. Keep the four physical tests
\[
 C=XS_U-S_H,\quad I=XS_V-S_{H-R_0},\quad
 J=X^2 f_H f_U,\quad K=X^2 f_{H-R_0}f_V
\]
where \(f_P=1/x(P)\) and \(S_P=y(P)/x(P)\).
Conjugation refers to the other embedding of \(K\).
Use the new field-valued rational function
\[
 W=1+c^3 C^4-c^5\bar I^4+c^2 J+c^4\bar K.              \tag{3}
\]
At a consumed good odd prime let \(v(c)=-\mu\) with
\(\mu>0\) odd and suppose \(v(X)=0\). As in the
parent unit-input lemma, reciprocal-product valuations
are even. If \(v(J)\equiv2\bmod4\), the two point
depths differ in parity and the unique slope minimum gives
\[
 4v(C)\le -|v(J)|-2,
\]
with the identical statement for \((\bar I,\bar K)\).
This is the parent's local elliptic identity, not a
generic noncancellation assumption.

The four valuations of the terms of (3) are
\[
 -3\mu+4v(C),\quad -5\mu+4v(\bar I),\quad
 -2\mu+v(J),\quad -4\mu+v(\bar K).
\]
The first two are odd and distinct modulo four. The
last two are even, and a tie between them implies
\(v(\bar K)-v(J)=2\mu\equiv2\bmod4\). Exactly one
of \(v(J),v(\bar K)\) is then \(2\bmod4\).
Its own paired slope term is strictly smaller than the
tied value: for example
\[
 -3\mu+4v(C)\le -3\mu-|v(J)|-2<-2\mu+v(J).
\]
The alternate inequality has exponents \(5,4\) instead
of \(3,2\). Thus a negative minimum among the four
nonconstant terms is unique. Zero errors can be omitted.

Consequently any successful slot with \(v(W)>-\mu/2\)
satisfies
\[
 v(C)>5\mu/8,\quad v(\bar I)>9\mu/8,\quad
 v(J)>3\mu/2,\quad v(\bar K)>7\mu/2.                    \tag{4}
\]
The original unit-input lemma forces the two reference/
numerator pairs into the formal groups in their respective
slots. Both slope errors have positive integral valuation,
and the formal depths are positive. Dividing by the pole
slopes and using the parent formal logarithm estimate
therefore gives the original comparison \(X\equiv m\bmod p^2\).
At an inert prime the two slots coincide; the incompatible
reference formality conditions exclude that possibility at
a passing consumed prime.

Use exactly the old norm relation and reciprocal gate,
which do not require a specific expression for \(W\).
They imply the successful-slot inequality whenever the
old pole excludes a negative odd denominator. The old
contact-height proof with its unit-input prime discard
then gives the same soundness for this physical receiver.
This reasoning applies to every positive odd \(\mu\), not
only simple contact primes.

## 3. Integer completeness for the physical direct-product receiver

Use (3) with the
[44-coordinate direct-product contact](../ramified_counting44_20261210/README.md)
and retain its ordered canonical point choices. At selected
primes, \(\mu=1\), \(X=m\) is a unit, the passing slope
errors have valuations at least three, and both reciprocal
products have valuations at least four. Thus \(W\) is
integral in the passing slot, even though its residue need
not equal one (the last term can have valuation zero).

At the opposite slot, both reference points reduce to
the appropriate fixed nonzero step or its negative, and
the numerator points reduce to the corresponding fixed
\([m]R_0\) or its negative. Enlarge the temporary
avoidance set by the finitely many primes of the abscissas
and coordinates of these fixed nonidentity points, as
permitted by the retained prime-pattern hypothesis.
Both wrong-slot reciprocal products are units, so the
term \(c^4\bar K\) has valuation \(-4\). By Section 2
the wrong slot has a unique negative minimum and is a pole.
No residue-one assertion about the passing slot is needed.

Indeed write \(w\ge0\) for the passing valuation and
\(v<0\) for the other valuation. The trace has valuation
\(v\). If \(v+w<0\), the valuation of
\(\operatorname{Tr}W/(\operatorname{Nm}W+1)\) is \(-w\).
If \(v+w\ge0\), it is at most \(v\), provided the
denominator is nonzero. The same bound in the second
case applies when the passing slot is zero. In either
case the quotient has valuation at most zero. Hence the
normalizer \(t_0=1+c\operatorname{Tr}W/(\operatorname{Nm}W+1)\)
has valuation at most \(-1\), and \(7c/t_0^2\) has
positive odd valuation at every selected prime.

For this **direct-product contact**, every other good
prime has even valuation of \(c\) in the constructed
integer witness, since the entire numerator factorization
consists of the selected primes. No foreign positive-odd
valuation of \(c\) has to be treated. This last assertion
would not be justified for an arbitrary rational contact
formula. At the finitely prepared places and over the
reals all physical tests remain bounded and \(c\to0\);
therefore \(W\to1\), its trace and its norm plus one are
nonzero by real preparation, and \(t_0\to1\).
The old BB preparation transfers, so the original
two-parameter pole, or the new aligned BB pole, has a
rational witness. At zero input retain the original
zero chart with all four tests zero and \(W=1\).

Thus (3) is a complete **physical rational-function
receiver** under the 44-parent's conditional hypotheses,
with the same height and local comparison conclusion.
It has not been compiled to fewer quadratic coordinates.

## 4. Remaining compilation obligation

With the old hyperbolic helpers \(P,Q\),
\(PQ=uC^4-c\bar I^4\), \(u=1/c\), expression (3) gives
\[
 u^4W=u^4+PQ+u^2J+\bar K.
\]
This shows the precise extra-weight problem: representing
\(u^2J\), the powers of \(u\), and the new norm scaling
quadratically may cost as many or more registers than
the old squared reciprocal term. The expression is not
a license to count the old field register \(L=cJ\) as
deleted. Seek a jointly rescaled point chart or a genuinely
new determinant/norm representation. The ratio chart
in Section 1 offers another set of variables for that
search, not a proof of the required saving.

The original 44 and 11 bounds are unchanged.

