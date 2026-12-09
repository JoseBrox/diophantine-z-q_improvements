# Fourth-order congruences from two abscissas in each paired test

## Scope

This note strengthens the local comparison in the [ordinary fourth-power
construction](../../../computation/affine_contact_width_20261209/ordinary_fourth_powers.md)
from modulo `p^3` to modulo `p^4`, without an additional ordinary
coordinate. It retains that construction's two paired elliptic tests,
shared scalar guard, norm/trace gate, prime supplier, and prepared pole
realization. It can also be used with the other anchors employing those
same tests. **No smaller defining-variable count or global degree bound
is claimed here.** Multiplication by the second abscissa changes the
clearing degrees, and the stronger congruence alone does not establish a
smaller contact construction.

Let the good short model be `E: y^2=x^3-Dx`, with `D` a unit at the
retained odd prime. All the original point and difference guards remain.
In a paired test write

\[
 F_Q=1/x(Q),\qquad S_Q=y(Q)/x(Q),\qquad
 g=((1+X^2)/X)^2,\qquad E=XS_U-S_H.
\]

The input is nonzero here; the original exterior factor supplies zero.
Keep the formality test `J=g F_H F_U`. Replace the old error test by

\[
 \boxed{C=E^2 x(H)x(U).}                                      \tag{1}
\]

Thus the two gate factors are `1+cJ` and `1+cC`. Use (1) on both
pairs `(H,U)` and `(H-R,U-A)`, the latter in the opposite embedding as
in the source. These are rational functions of the existing points.
Their denominators are nonzero under the same point guards.

At every good odd prime, every nonzero abscissa has even valuation.
For negative valuation this follows from the leading cubic term; for
positive valuation the unit linear term gives `v(x)=2v(y)`. Consequently
both `J` and `C` have even valuation whenever nonzero. A zero error is
allowed and means `C=0`.

## 1. Paired formality for arbitrary rational inputs

Suppose a consumed prime has `v(c)=-mu`, where `mu` is positive and odd.
The inherited gate and scalar extraction, using only the preceding
parities, give on the passing slot

\[
 v(J)>\mu/2,\qquad v(C)>\mu/2,\qquad v(g)<\mu/2.               \tag{2}
\]

The last inequality and the first imply `v(F_H F_U)>0`, so at least one
point is formal at the identity. Write `e=v(X)`. If `e` is nonzero then
`v(g)=-2|e|`; if `e=0`, only `0<=v(g)<mu/2` is needed. The unit-input
case includes primes dividing `1+X^2`.

A formal point of depth `a>0` has `v(x)=-2a` and `v(S)=-a`. A
nonformal point with unit abscissa has integral slope. The remaining
possibility is reduction to `(0,0)`; write its positive depth `b` so
that `v(x)=2b` and `v(S)=-b`.

There are four mixed cases, and in each the first bound of (2) forces
a unique least term in `E`:

* If `H` is formal of depth `a` and `U` has unit abscissa, then
  `a>|e|` for `e` nonzero, and `a>0` for `e=0`. Thus `v(E)=-a`
  and `v(C)=-4a<0`.
* If `H` has unit abscissa and `U` is formal of depth `b`, then
  `b>|e|` (or `b>0` for `e=0`). Thus `v(E)=e-b` and
  `v(C)=2e-4b<0`.
* If `H` is formal of depth `a` and `U` reduces to `(0,0)` with
  depth `b`, then `a-b>|e|` (or `a>b` for `e=0`). Thus
  `v(E)=-a` and `v(C)=-4a+2b<0`.
* If `H` reduces to `(0,0)` with depth `a` and `U` is formal of
  depth `b`, then `b-a>|e|` (or `b>a` for `e=0`). Thus
  `v(E)=e-b` and `v(C)=2e+2a-4b<0`.

These inequalities contradict (2), so both points are formal. This
argument assumes neither integrality of `X` nor a unit value of `g`.
It also excludes `E=0` on a mixed pair, since the two possible summands
then have unequal valuations.

## 2. Four powers of the consumed prime

Let the two formal depths now be `a,b>=1`. The error inequality gives

\[
 2v(E)-2a-2b>\mu/2,
 \qquad v(E)>a+b+\mu/4.
\]

Since `v(S_U)=-b`,

\[
 v\bigl(X-S_H/S_U\bigr)=v(E)+b
       >a+2b+\mu/4\ge 13/4.
\]

In particular

\[
                  X-S_H/S_U\in p^4\mathbf Z_p.                \tag{3}
\]

The inequality includes `E=0`, with infinite valuation. The ratio
itself has not yet been assumed integral.

For clarity, the index comparison does not divide by an integer that
might be divisible by `p`. Put `tau_Q=-x(Q)/y(Q)=-1/S_Q`. At a good
prime `p>=7`, the short model has

\[
 \log_E(Q)=\tau_Q(1+\theta_Q),\qquad
 v(\theta_Q)\ge4v(\tau_Q).                                   \tag{4}
\]

Indeed the invariant differential is `(1+O(tau^4)) d tau` with integral
coefficients. In the formal logarithm the coefficient of degree `n>=5`
loses at most `v_p(n)`, and `(n-1)d-v_p(n)>=4d` for `d>=1,p>=7`.
The finitely many smaller and bad primes are already permitted fixed
exclusions. This is the order-four logarithm estimate used by the source.

Write the free indices of `H,U,A` as `h,j,m`. Killing their fixed torsion,
which is harmless at these good primes, gives
`j log_E(H)=h log_E(U)`. Nonidentity formal points have nonzero free
index. Formula (4) therefore implies

\[
 h S_H/S_U=j(1+\theta),\qquad
 v(\theta)\ge4\min(a,b)\ge4.
\]

Multiply (3) by the integer `h` to obtain

\[
                         hX-j\in p^4\mathbf Z_p.
\]

On the second pair the same argument gives
`(h-1)X-(j-m) in p^4 Z_p`. The passing-slot mechanism uses the
opposite embedding for this second pair, exactly as in the source;
`X,h,j,m` are rational and their congruences lie in the same `Q_p`.
Subtracting yields

\[
                         \boxed{X-m\in p^4\mathbf Z_p.}       \tag{5}
\]

In particular the input is integral at a consumed prime. This
integrality is an output of the primitive-index subtraction, not a
premise of the paired-formality argument.

## 3. Canonical and foreign-prime preparation

For the source's canonical nonzero integer witnesses, the selected
prime avoids `m`, and `U=[m]H` in the relevant pair. The two formal
depths agree, say `d>=1`. The source's formal logarithm preparation
has `v(E)>=3d`, so the new nonconstant gate term satisfies

\[
 v(cC)\ge -1+6d-4d=2d-1>0.
\]

Both factors are therefore still congruent to one on the intended
slot. The difference pair has the identical estimate. This establishes
the local completeness needed by the compatible supplier, with no
increase of selected-prime precision.

At the fixed prepared places and over the reals the original point
neighborhoods can avoid the finitely many poles of (1). The point
functions are then bounded and the old choice `c -> 0` makes every
new factor tend to one. At any foreign prime with odd `v(c)`, the
valuation of each nonconstant term remains odd. The familiar unique
minimum rule gives either a negative odd valuation of its factor or
a unit factor congruent to one. At even `v(c)`, the original parity
argument for the physical scalar is unchanged. Consequently the
source's real interval, square reduced denominator, and prepared
dyadic squareclass remain valid. Applying its same prepared pole
theorem supplies the same two ordinary pole coordinates and terminal
root. This is a replacement inside the established gate; it asserts
no independent local-to-global principle for arbitrary pole fibers.

## 4. What this does and does not change

The existing eleven-coordinate construction can employ (1), and its
arithmetic implication strengthens to (5). For a nonzero discrepancy
`X-m`, the consumed radical `R` consequently satisfies

\[
               4R\le h(X)+\log(1+|m|)+O(1).                  \tag{6}
\]

This can be useful only alongside a global contact lower bound that
also supplies a consumed prime independently of the terminal equation.
The smaller-contact question therefore remains separate. In particular
(6) alone cannot repair a contact estimate whose right side can be
nonpositive on unbounded-height witnesses.

The second abscissa is a rational function of the same point data, so
there is no extra ordinary coordinate. It can increase clearing
weights or the number of multiplication registers in a quartic
compilation. No smaller degree, smaller quartic count, or sub-ten
literal definition follows without that separate calculation.

Run `python check_fourth_order_pair.py` in this directory. The script
checks all four mixed branches on finite depth/input valuation boxes,
the strict fourth-order integer rounding, the formal-logarithm
coefficient inequality on a finite range, and actual rational multiples
on `y^2=x^3-2x` at three good primes. The finite computations supplement
the uniform proof above; they do not prove the inherited prime supplier
or pole realization theorem.
