# A scalar-norm primary reciprocal test

**Scope.** This is a complete physical detector under the hypotheses
of the [44-variable quartic](../ramified_counting44_20261210/README.md)
and the [integral-centre prime budget](README.md), but not a smaller
quartic compiler. In its immediate implementation one field register
becomes a rational register at the cost of a cubic equation.

Work in the old carrier chart of the
[50-variable proof](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/README.md).
Use the same errors C,I and reciprocal products J,K' as there. Put
N=Nm(J), a rational scalar, and replace the old detector by
\[
 W=1+cC^4-c^3\bar I^4+c^4 N^2+c^2\bar K'.
\]
Keep the old norm relation and reciprocal gate, and use the direct
contact product and the height proof of the 44 construction.

## 1. Soundness on a sufficient prime set

Use only the primes of the integral-centre budget at which X is a
unit and A_carrier=U-V is not formal at either slot. The preceding
note proves that this restricted prime set suffices, including
uniformity in the moving coefficients and all exceptional curves.
Exclude also the fixed primes at which the translating point R0
reduces to the identity.

Let v(c)=-mu for positive odd mu. At a consumed good prime the
reciprocal-product valuations are even. The valuation of the rational
norm N is even too (at an inert unramified prime it is twice the
valuation of J). For nonzero X all J,K' are nonzero. The four valuations
of the nonconstant terms of W at either slot are
\[
 -\mu+4v(C),\quad -3\mu+4v(\bar I),\quad
 -4\mu+2v(N),\quad -2\mu+v(\bar K').
\]
Zero errors are simply omitted. The first two valuations are in
different odd classes modulo four. An equality between the last two
forces v(bar K') congruent to 2 modulo 4. The inherited unit-input
lemma then gives
\[
 -3\mu+4v(\bar I)\le -3\mu-|v(\bar K')|-2
                      <-2\mu+v(\bar K').
\]
Thus every negative minimum is unique. The old gate ensures a slot
with v(W)>-mu/2. In this slot the four inequalities are therefore
\[
 v(C)>\mu/8,\quad v(\bar I)>5\mu/8,\quad
 v(N)>7\mu/4,\quad v(\bar K')>3\mu/2.
\]
At the conjugate slot the unit-input lemma makes H-R0 and V formal,
of equal positive depth. Consequently H is not formal there, because
R0 is not formal. Also U is not formal there, because U-V is not
formal. If the prime is inert, this already contradicts positivity
of v(N). At a split prime it gives v(bar J)<=0, hence
\[
 v(J)=v(N)-v(\bar J)\ge v(N)>7\mu/4
\]
in the successful slot. Now the unit-input lemma for C,J gives the
other two formal points H,U, of equal positive depth. We have
recovered all the inequalities used in the original comparison,
so X-m is divisible by p^2 in the local integers. No rational
square or class assumption on N was used.

The prime losses have been paid before the local argument:
at the excluded formal-difference primes, either the simultaneous
carrier pole bound or the two pairwise Vojta gcd bounds applies.
This matters because the new test is not asserted to force the
comparison at those primes.

## 2. Global witnesses

For integer input n nonzero take the same canonical multiplication
witnesses and ordered direct-product prime packet. At a selected
prime the wrong-slot reciprocal products can be required to be
units by excluding the finitely many primes of the fixed points
R0 and [n]R0. The successful-slot J and bar K' have depth at least
four, while the two errors have depth at least three. In particular
the norm N has valuation at least four, and W is 1 modulo p in
the successful slot. In the wrong slot the alternate reciprocal
term is a pole. The uniqueness-of-negative-minimum argument in
Section 1 applies to that slot as well, so W has a pole there.
This implies positive valuation of the old D_g normalizer.
The old local class-seven and real preparation is unchanged:
all raw quantities including N stay bounded on the prescribed
neighborhoods, and c tends to zero. Outside the selected and
fixed-prepared primes the direct-product factorization gives
even depth, so there is no unprepared foreign odd valuation
of c. Hence the same BB theorem supplies the actual rational
pole witnesses. At zero input all four tests, and therefore N,
vanish in the canonical chart.

## 3. Exact obstruction to counting this as a quadratic saving

In the joint field chart, J=Y/(a V_r), a=1+sqrt(2), Nm(a)=-1.
One may delete the two rational components of the old field
register L=cJ, and store the single rational register L_N=c N.
Its exact defining equation is
\[
 L_N\,\operatorname{Nm}(V_r)=-c\,\operatorname{Nm}(Y).
\]
The right and left sides are cubic in the existing scalar and
field coordinates. Since V_r is nonzero, this has precisely the
required recovery; the old detector row remains quadratic with
L^2 replaced by the scalar L_N^2. The remaining rows are unchanged.
This yields a 43-coordinate **degree-at-most-six** variant of
the 44 system, already dominated by the 33-coordinate sextic
record. Introducing one more norm-product register may cost
back the apparent one-coordinate quartic saving; a purely
quadratic reformulation using existing quantities is still needed.

This is a new conditional use of the integral-centre estimate,
not a new proof of a carrier-height theorem, not a 43-variable
quartic, and not a one-parameter pole realization.
