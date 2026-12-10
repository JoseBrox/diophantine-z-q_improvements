# Integral-centre contact mass and a 33-variable sextic

**Theorem, conditional on Alpöge's and the retained arithmetic and effective inputs.**
There is an integer polynomial of exact degree six in **33 total rational
variables** defining the literal integers in the rationals. It has a
terminating coefficient recipe relative to the explicit conjectures and
the retained effective arithmetic inputs. No numerical defining
specialization is evaluated. This improves the 35-variable conditional
sextic, NOT the 44-variable quartic or the eleven-variable unrestricted
width. It uses a different terminal chart and contact choice from the
35 parent.

Retain the arithmetic assumptions of the
[35-coordinate sextic](../../../computation/affine_contact_width_20261209/sextics/README.md)
and of the [44-coordinate direct-product quartic](../ramified_counting44_20261210/README.md),
pinned at b4839555d8f27c94c58b9f162fcd640c4df35aab.
In particular assume the supplied fixed-degree Vojta inequality
(with the normalized truncated count and discriminant), the certified
elliptic group and trace-height inputs, the compatible fixed-list
prime supplier and the BB global pole theorem. The quantitative
degree-six transfer uses all the indicated explicit inputs if a
specified coefficient recipe is desired. None is newly proved here.

## 1. A stronger global contact budget

Use the contact roots and the two independent elliptic coefficients of
the 44 theorem:
\[
 u=A(x)B_c(y),\quad M=(x+y)/2-16,\quad
 M=B_n+8(X^4+X^2(t+6+c_\ell)).
\]
Here \(t=\operatorname{Tr}x(U-V)\) when \(X\ne0\), with \(U,V\)
the genuine ordered finite elliptic points in the source;
\(B_n,c_\ell\) are the fixed eventual coefficients, which move
on the two independent elliptic grids during their selection.
Write \(H=h(M), U_X=h(X)\).

Let \(S_0\) be the fixed set of good-prime exclusions in the 44 proof.
Define
\[
 R_0=\sum_{\substack{p\notin S_0,\ v_p(M)\ge0\\v_p(u)>0\ {\rm odd}}}\log p .
\]
This deliberately omits **every** denominator prime of \(M\),
even when \(u\) has positive odd valuation there.

The entire 44 proof transfers with \(R_0\) in place of its consumed
radical \(R\). This is a statement about its height and exceptional-set
argument, independently of the precise local detector. In particular
it suffices that at each prime of \(R_0\) where \(X\) is a unit the
detector forces \(X-m\in p^2\mathbb Z_p\), where \(m\) is the
integer free label of the finite difference \(U-V\).

Here are all changes to that argument.

* Outside the fixed bad primes, if \(M\) is integral and either
  contact coordinate has a pole then both have poles of the same
  order. Monicity and degree four imply \(v_p(u)\) is even.
  Thus all odd valuations of \(u\) at integral \(M\) are positive.
* On the quadratic lift \(F=L(\sqrt u)\), with \(L\) any of the
  fixed coefficient fields, a prime with odd \(v_p(u)\) has
  ramification index two, outside the fixed ramified primes of \(L\).
  Its normalized logarithmic discriminant weight is
  \(\tfrac12\log p\); its total normalized truncated pole
  counting weight is at most \(\tfrac12\log p\).
  At an even-depth prime the combined weight is at most \(\log p\)
  if \(M\) has a pole, and zero otherwise. Consequently the **joint**
  upper bound is
  \[
     \Delta_F+N_{D_\mu}^{(1)}
       \le d_M+R_0/2+O(1).
  \]
  The half charge includes positive odd as well as negative odd
  contact values. At good primes where \(M\) is integral the
  reduced pole boundary contributes zero. The same models,
  normalizations and proper exceptions as in the 44 proof apply.
* For the higher projected-degree exceptional curves, the direct
  logarithmic two-fibre estimate in Section 4 of the 44 proof
  is unchanged: the logarithmic radical of ALL additional odd
  \(u\)-valuations at denominator primes of \(M\) is at most \(d_M\).
  Thus the upper bound on the discriminant used there becomes
  \(\Delta_F\le(R_0+d_M)/2+O(1)\). Inequalities (7)--(9)
  of that proof and the entire independent-grid procedure apply.
* On the projected-degree-one curves, \(u\) is a nonzero fixed
  rational function of \(M\) over a fixed field. At a pole of \(M\),
  outside the finitely many coefficient primes, its valuation
  is a fixed integer multiple of \(v_p(M)\), by the leading terms
  of the reduced numerator and denominator. Thus every omitted
  **odd** \(u\)-valuation at a pole of \(M\) implies an odd pole
  depth of \(M\), regardless of the sign of \(v_p(u)\).
  The charge (11) in the 44 proof therefore holds with \(R_0\):
  primes in the denominator of \(X\) or \(B_n\) pay at most
  one log-prime in the combined lost-discriminant and truncated
  pole count. Where both are integral the trace-contact
  gcd exceptional divisor pays the pole count, and any omitted
  odd discriminant is charged to odd poles of the trace plus
  the now-fixed shift. The latter have arbitrarily small
  radical cost by the prior Vojta trace estimate. No new
  exceptional component or change to the choice order of \(k\)
  is introduced.

The upper bound for a false comparison is therefore still
\(R_0\le(5/2)U_X+\tfrac12\log(1+|m|)\) when the stated
local congruence holds: nonunit-input primes cost at most
\(2U_X\), and the rest divide the nonzero numerator of \(m-X\)
to second order. The 44 proof's margins and all exceptional
branches apply. The conclusion is relative to that proof,
including its earlier independence and effective-grid steps.

There is a further useful refinement: one may omit, with an
arbitrarily small extra charge \(\delta(H+U_X)+O(1)\), the
primes of \(R_0\) with unit \(X\) at which the difference point
\(U-V\) is formal in either slot of the carrier. The constants
must be uniform during the anchor selection, so one must NOT
silently discard the moving coefficient denominator primes.

Indeed, where the difference point is formal in both slots,
the carrier's simultaneous-pole blowup and empty-boundary
Vojta charge the radical by \(\epsilon h(t)+O(1)\);
its proper exceptional image meets the dense cyclic carrier
orbit in finitely many indices. This is the identical
codimension-two blowup used in the 42/41 sextic trace proofs.
If just one slot is formal, \(t\) has a pole. Since \(M\)
and \(X\) are integral and \(X\) is a unit, the height row
forces either the moving shift or the moving anchor to have a
pole at that prime. Its radical is bounded by
\[
 \log\gcd(\operatorname{den}t,\operatorname{den}c_\ell)
 +\log\gcd(\operatorname{den}t,\operatorname{den}B_n).
\]
The two pairwise Vojta gcd bounds in Section 2 of the two-anchor
theorem bound this by
\(\epsilon(m^2+\ell^2+n^2)+O_k(1)\).
All three quadratic index heights, and \(h(t)\), are
\(O(H+U_X+1)\) with fixed coefficients (the earlier leading
bounds are uniform in \(k\ge1\)). Take the arbitrarily small
errors accordingly. At fixed bad primes only a constant is lost.
This proves the claimed uniform refinement.

For clarity this further refinement can also be used in the
complete soundness transfer. Put its extra cost on the
false-input upper bound, rather than redefining the contact
models. For example take \(\delta=1/1000\): the off-contact
\(9(H+U_X)/100\) margin remains positive, and the higher-degree
curve inequality (9) of the 44 proof remains strict. In
its degree-one inequality (12), subtract the extra
\(\delta(H+U_X)/2\); the margin \(61/2500\) is still positive
after using \(H\ge 239U_X/100-O(1)\). On the source etale
exceptions the coefficient of \(h(s)\) can still be taken
greater than \(199/100-1/1000\) using (5) of that proof,
and the input-height loss less than \(1/100+1/1000\).
The polar surplus \(3p/10\), with \(d\le p/3\), absorbs
these smaller losses. Reserve a small positive coefficient
of \(H\) if needed; bounded carrier indices then bound
\(H\) from the original contact inequality. Fixed-index
slices use \(h(s)=4U_X+O(1)\) and \(d_s\le U_X+O(1)\),
with ample margin. All added height estimates use the
already chosen \(k\) or fixed models; they create no new
pencil exceptional menu. The explicit-constant version
uses the previous effective gcd/coset algorithms.

This prime-budget refinement is not by itself a coordinate
deletion. Its use below does not require the last optional
simultaneous-pole discard.

## 2. Keep the 35-variable core, change the normalizer and rescale the pole

Use the 35 parent's first thirty coordinates, with
\(X_2=X^2\), \(s,t_{\rm pair},Y,G,h\) its reparametrized
joint chart and \(p_{\rm sec}=h+s+t_{\rm pair}\).
Use \(A,B_r,E_r,V_r,a,\delta,D_{\rm curve}\) for its
reference chart as in the 50-parent:
\(AB_r=a\ne0\), \(D_{\rm curve}=a\delta\).
The old scalar \(c=1/u\) is not stored. In the 35 system
the joint chart uses \(Z=B_r uG\) in place of the old
alternate reciprocal coordinate and eliminates \(d\).
Its three field rows are
\[
 B_r p_{\rm sec}Y=a h uG,\qquad
 \delta(B_rY+a uG)=(s-t_{\rm pair})h-t_{\rm pair}^2,\qquad
 A X_2^2+\delta a uYG=p_{\rm sec}Y(s-t_{\rm pair}).
\]
The rest of the core recovers the original point chart
and the 47-sextic's physical detector for \(u\ne0\):
\[
 W=1+c^2 C^4-c^4\overline I^{\,4}+cJ+c^3\overline K,\qquad
 W_s=uW,\quad D_s=uD_g,\quad
 D_g\operatorname{Tr}W=\operatorname{Nm}(W-1).
\]
Here \(C,I,J,K\) are the physical tests of the 50 parent,
and all field quantities use \(K_0=\mathbb Q(\sqrt2)\).
The detector and comparison packing are the old
[two-linear sextic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/5d0c1cdd0dd066c5d9106d617cee59565241e32a/computation/abc_sextic47_20261208/README.md).
The 35 parent's reconstruction identities are retained
for \(u\ne0\). The normalizer and pole rows are the only
changes to this core.

A useful boundary fact was not needed in the 35 parent:
**if \(u=0\), the three displayed joint rows force \(X=0\)**.
Indeed \(B_r p_{\rm sec}Y=0\) gives \(p_{\rm sec}Y=0\)
in the field, and the scale row then gives \(A X_2^2=0\).
The reference product row gives \(A,B_r\ne0\).
Thus the altered pole no longer needs to force \(u\ne0\)
separately on the zero-input fibre.

Write \(L=u+D_s\) (a linear expression, not a coordinate).
Delete the old coordinate \(t_0\), the cubic row
\((t_0-1)(D_s^2+u)=1\), and the old common-scale pole
rows. Store five rational coordinates \(U_p,V_p,W_p,p_p,q_p\)
in the same five old pole slots. The three new residuals are
\[
 \begin{split}
 u\big(V_p W_p-(L+1)^2\big)+7L^2&=0,\\
 U_p^2-V_p^2-7u p_p^2&=0,\\
 U_p^2-W_p^2-7u q_p^2&=0 .
 \end{split}                                                    \tag{13}
\]
They have degree at most three. No inverse, \(L\), or
normalizer register is introduced.

## 3. Soundness of (13), including \(L=0\)

Suppose \(X\ne0\), so \(u\ne0\) by Section 2.
At a consumed good odd prime write \(\mu=v_p(u)>0\) odd.
If \(v_p(L)\le\mu/2\) (equality cannot occur), then
\[
 v_p(7L^2/u)=2v_p(L)-\mu<0
\]
is odd, and the other term \((L+1)^2\) has strictly larger
valuation: if \(v_p(L)<0\) it has valuation \(2v_p(L)\),
otherwise it is integral. Hence the first row makes
\(V_pW_p\) nonzero with odd valuation. Each of the last
two rows forces \(U_p\) nonzero and
\(v_p(U_p)=v_p(V_p)=v_p(W_p)\), since a nonzero
difference of unequal-valuation squares has even
valuation whereas \(7u\) times a nonzero square has odd
valuation. A zero square on the right already forces
equal valuations. This is a contradiction.

Thus \(v_p(L)>\mu/2\), including \(L=0\) under the convention
\(v(0)=+\infty\). We do NOT divide by \(L\) in soundness.
The retained shared norm row gives
\[
 (L/u)\operatorname{Tr}W=\operatorname{Nm}W+1.
\]
If \(\operatorname{Tr}W=0\), the original norm row forces
\(\operatorname{Nm}(W-1)=0\), i.e. \(W=1\) in the field,
contradiction. If both slot valuations of \(W\) were
at most \(-\mu/2\), they would be negative, and the
valuation of the ratio on the right would be at most
their maximum. That contradicts \(v_p(L/u)>-\mu/2\).
There is therefore a slot satisfying
\[
                   v(W)>-\mu/2 .                              \tag{14}
\]
The same proof with repeated valuation works at inert
primes. This is stronger than the old square-reciprocal
threshold \(-3\mu/4\).

For every unit input at such a prime the old two-linear
detector proof applies verbatim (the valuation of the
two reciprocal terms is odd, the two fourth-power
error terms are distinct even classes mod four; any
tie of the reciprocal terms forces one reciprocal
product to have valuation 2 mod four and its own
error term to strictly dominate that tie).
The stronger threshold (14) implies the old four
positive-valuation bounds, formal pairs in opposite
slots and their formal-log comparison
\(X-m\in p^2\mathbb Z_p\).
No assertion is needed at nonunit-input primes.
The complete height proof of the 44 parent, or Section 1
with its stronger retained prime budget, proves literal
integer soundness for sufficiently large chosen coefficients.

## 4. Integer completeness without an extra pole hypothesis

Use the canonical ordered prime packet of the direct
product 44 proof, with its point charts reconstructed
as in the 35 parent. The contact value is exactly
\(u=A(x)B_c(y)\).
For a nonzero integer \(n\), the difference point is
\([n]R_0\) and its trace fixes the centre before selecting
the eight primes. At each selected prime \(v_p(u)=1\).
Exclude the fixed-for-\(n\) primes where \([n]R_0\),
\(R_0\) or their nonzero abscissae are nonunit or reduce
to the identity. The compatible reference progression
then gives the same positive depths and unit opposite-slot
reciprocal products as in the two-linear sextic proof.
In particular the successful slot of \(W\) is \(1\bmod p\)
and the other slot is a pole. This is exactly the
47-sextic's established selected-prime argument;
its two-linear local noncancellation proof is unchanged.
Consequently \(v_p(D_g)>0\). For the zero-input
canonical chart all raw tests vanish, \(W=1,D_g=0\).

Now \(L=u(1+D_g)\) has valuation one at every selected
prime, and \(L\ne0\) for the chosen prepared witnesses.
Define the temporary (not stored) scale
\[
                   t_0=1+1/L .
\]
It has valuation \(-1\) at the selected primes, so the
physical BB scalar \(b=7c/t_0^2\) has valuation one.
At every fixed prepared place and over the reals,
the direct-product contact \(c\sim z^{-8}\) tends to zero
while the fixed point tests remain bounded;
\(W\to1,\ D_g\to0,\ t_0\to1\).
In particular all required dyadic, real and seven-adic
preparations hold. Outside the selected and fixed
preparation sets the direct product has even valuation,
by its exact prime-packet factorization. Hence every
remaining valuation of the physical scalar has even
parity. There are no foreign odd \(c\)-valuations needing
the deleted square-reciprocal normalizer. The original
BB hypothesis (square denominator, \(0<b<1\), deep
class seven at two) holds for the actual scalar.

Apply BB and its [five-witness common-scale lift](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/0c05a15b68a615a2e01435e334f586a35a4d588d/computation/common_scale_sextics_20261209/README.md).
In the 35 normalization this gives temporary
\(U,V,W,p',q'\) with
\[
 u(VW-t_0^2)+7=0,\quad
 U^2-V^2=7u(p')^2,\quad U^2-W^2=7u(q')^2.
\]
Multiply all five witnesses by \(L\). Since \(Lt_0=L+1\),
the result satisfies exactly (13). This is a uniform
rational construction for every integer, including the
old zero-input chart. No assertion about a one-parameter
BB slice is involved: both genuine ordinary pole degrees
of freedom are preserved.

## 5. Four-contact-coordinate sextic and exact census

Delete the 35 parent's five contact coordinates
\(M,z,P_x,P_y,F\) (old slots 31--35), its four contact
rows and its height row. Insert exactly four coordinates
\(x,y,T,V_1\) and the three rows
\[
 T=xy,\quad V_1=L_1L_2,\quad u=V_1L_3L_4,\qquad
 L_i=T-b_i x-a_i y+a_i b_i.
\]
Only the last is cubic; it substitutes out the second
pair-product register of the 44 quartic. It recovers the
same direct-product contact exactly, without changing
either root list. Use the height row
\[
 x+y-32=2B_n+16(X_2^2+(6+c_\ell)X_2+
                       2\operatorname{Re}(h p_{\rm sec})).
\]
All terms have degree at most two and the trace is precisely
the source scaled difference trace. Clear fixed rational
coefficient denominators here. No centre register is stored.

The old thirty-coordinate core loses only \(t_0\)
(one coordinate); the five-contact block is replaced by four
(one coordinate). Thus there are **33 total variables**.
All retained residuals have degree at most three, and
(13) supplies genuine cubic terms. Their integral squared
sum has exact degree six, since real sums of squares of
nonzero top-degree forms cannot cancel. The sole use of
the input \(X\) remains the unmodified row \(X^2-X_2\),
so its fourth-power coefficient is one and integer content
is one. There are 23 residuals.

The same choices of the two elliptic coefficients and root
lists, and the complete effectivity argument of the 44 theorem,
apply. In its geometric selection we have changed neither
the centre pencil nor the contact field nor any exceptional
curve normalization. Only local comparisons and a lower-degree
compilation change, with no numerical cutoff claim.

## 6. Reproduction and limits

The companion checker constructs the integer coefficient
system from the pinned 35 parent, with arbitrary integral
distinct root lists and rational anchor and shift fixtures.
It checks both exact expansions, the 33-coordinate and
23-residual ledger, the zero-u chart implication in the
stated algebraic proof, and the scaled-pole identities and
finite valuation regressions. Numerical fixture anchors
are not asserted defining. See the accompanying replay
receipt for actual checks performed.

This saves two sextic coordinates. It does NOT prove a
quartic reduction, or reduce the ordinary eleven-variable
width. A quartic compiler would have to resolve the
remaining cubic terms of the new source, not simply count
their residuals as quadrics.
