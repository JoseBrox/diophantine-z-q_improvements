# Two-coordinate late-quaternion simultaneous proximity certificate

Continuation of the [late quaternion test](late_quaternion.md), the
[high precision receiver](README.md), and the variable-bounds chat's
[fixed-place proximity checkpoint](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/2#issuecomment-7472871847).
The new argument treats finitely many rational functions at once, including
their poles of even depth and their zeros, at the actual ramification places
of coefficients chosen after the original elliptic witnesses.
It does not prove that these places capture the necessary global mass.

## Construction and local coefficient normalization

Let \(f_1,\ldots,f_s\in\mathbb Q(X)^\times\) be fixed rational functions,
guarded nonzero and finite on the main branch. Allow the finite integer
exception branches for their zeros and poles. Let \(a,b\) be nonzero rational
functions of the already available ordinary witnesses and their finite roots,
independent of the two new quaternion coordinates. They may be chosen late.
Set
\[
 a'=\frac{64a}{(1-a)^2},\qquad b'=\frac{64b}{(1-b)^2},\qquad
 d_0=a'+b'-a'b',\qquad d=\frac{64d_0}{(1-d_0)^2}.
\]
Square branches for \(a=1,b=1\), or rational-square \(a,b,d_0\) (including
\(d_0=0\)), are handled in the common finite-root selector with no trace
condition, since the algebra is split on those branches. For \(d_0\),
this follows because the noncentral pure quaternion \(i+j+ij\) has square
\(d_0\), for \(i^2=a',j^2=b'\). If its square is zero or a rational square,
the quaternion algebra has a zero divisor. The denominator guards for
\(a,b,f_i\) remain in all branches.

On the nonsquare branch put
\[
 t_0=\pm2(1+d_0)/(1-d_0),\qquad \phi(z)=(1-dz^2)^{-1},
\]
\[
 R=\prod_{i=1}^s(f_i-d/f_i)(1/f_i-d f_i),\qquad
 H=g_c/g_j,\qquad
 T=t_0-2^{12}a'b'R^{2D}\bigl(\phi(g_j)^2-d\phi(H)^2\bigr)
\]
for a fixed positive integer \(D\). The finite sign menu is as before.
Append
\[
 T^2-4=a U^2+b V^2-ab W^2 .
\]
This uses \(V,W\) as two ordinary rational coordinates and one further
monic quadratic root (after clearing denominators) in the existing
selector. The ordinary count is 16. In particular no new rational
coordinate is used for \(R,d_0,d,T\). All formulas are rational functions
and may be cleared at unrestricted degree.

At a division place the pure quaternion \(u=i+j+ij\) is nonzero and
\(d_0=u^2\) is nonsquare. The central value \(t_0\) is the trace, up to sign,
of the norm-one element \((1+u)/(1-u)\); \(t_0^2-4=d/4\).
Write \(A=v_p(a'), B'=v_p(b'), m=\min(A,B')\).
At an odd ramified prime \(A=|v_p(a)|,B'=|v_p(b)|\), both nonnegative,
and \(A+B'\ge m+1\). Then \(v_p(d_0)=v_p(d)=m\).
Here is a short proof of the first equality which also works at 2.
In a local division quaternion algebra use the valuation
\(v_{\mathcal A}(z)=v_p(\operatorname{Nrd}z)/2\).
The triangle inequality gives \(v_p(d_0)\ge m\), since \(A,B'\ge0\).
Conjugation by \(i\) gives \(u+iui^{-1}=2i\), and similarly for \(j\).
Conjugation preserves this valuation, so
\[
 v_p(d_0)\le m+2v_p(2).
\]
At odd \(p\) this gives equality; when \(m=0\) the nonsquare unit \(d_0\)
has \(1-d_0\) a unit. At 2 we have \(A,B'\ge2\) and
\[
 m\le v_2(d_0)\le m+2,\qquad m+6\le v_2(d)\le m+8.
\]
This argument avoids assuming any particular squareclass of the
discriminant of an arbitrary trace witness.

## All-depth soundness on actual ramification places

Let \(l=v_p(d)\), let \(w_i=v_p(f_i(X))\), and write
\(L_p=\sum_i(2|w_i|-l)_+\) where \(z_+=\max(0,z)\).
At an odd ramified place the nonsquare class of \(d\) prevents tied
valuations of the two terms in \(f_i-d/f_i\) from cancelling.
Consequently
\[
 -v_p(R)=L_p,\qquad
 v_p(\phi(z))=\max(0,-l-2v_p(z)).
\]
Indeed the valuations of the two factors for each \(f_i\) are
\(\min(w_i,l-w_i),\min(-w_i,l+w_i)\); their sum is
\(-\max(0,2|w_i|-l)\). The dyadic version allows an increase of at most
two at a tied minimum, so \(-v_2(R)\ge L_2-2s\).
The norm expression \(N=\phi(g_j)^2-d\phi(H)^2\) has valuation
\(\min(2v(\phi(g_j)),l+2v(\phi(H)))\) at odd ramified places;
at 2 this is an upper bound after adding 2, and \(v_2(N)\ge-4\).

At odd ramified places both traces are integral, hence
\[
 A+B'-2D L_p+
       \min(2v(\phi(g_j)),l+2v(\phi(H)))\ge0.
\]
If \(2D L_p>A+B'+l\), both clipping valuations are positive.
Expanding them forces
\(4(-v(g_j))\ge2D L_p-A-B'+2l\) and
\(4(-v(H))\ge2D L_p-A-B'+l\).
In particular both carrier points are formal and their entry depths
cancel, giving \(-v(H)=v_p(c)-v_p(j)\).
In the complementary case the coefficient penalty alone suffices.
With \(r=|c|/\gcd(|c|,|j|)\) this proves
\[
 D L_p\le2v_p(r)+(A+B'+m)/2 \quad(p\text{ odd, ramified}).
\]
At 2 the corresponding inequality is
\[
 D L_2\le2v_2(r)+(14+A+B'+l)/2+2Ds
\]
when 2 ramifies, using the same two clipping implications above the
indicated threshold and the dyadic formal-logarithm isometry.

Thus at odd division places the coefficient penalty for the clipped
height is \((A+B'+\min(A,B'))/2\), rather than the earlier asymmetric
\((3A+B')/2\). The improvement is local, independent of the number of
additional primes. It simultaneously charges absolute valuation of
every \(f_i\) above half the minimal normalized coefficient depth;
when one coefficient is a unit at a ramified odd prime the clipping
charges *all* these absolute depths, including even depths.

At the real division place \(a',b',d_0,d<0\), \(|a'|,|b'|,|d|\le16\).
Each factor pair of \(R\) is
\[
 1+|d|^2+|d|(f_i^2+f_i^{-2})\ge1 .
\]
Thus \(\log R\ge2\sum_i|\log|f_i||-s\log^+|d|^{-1}\).
Using \(|T-t_0|\le4\) and positivity of \(N\) yields
\[
 D\log R\le 2\log^+|g_j|+
       \tfrac12\log^+|a'|^{-1}+
       \tfrac12\log^+|b'|^{-1}+O(1).
\]
The same CM real elliptic-logarithm estimate as in the parent
bounds \(\log^+|g_j|\) by \(K\log(2+B_{\max})+O(1)\).

## Integer completeness, including reciprocal input functions

Fix an integer on the main branch. Only finitely many primes have
some \(v_p(f_i(X))\ne0\); their support is known *before* selecting
the two cyclic points and the late coefficients. At odd division places,
\(-v_p(R)\le C_p=2\sum_i |v_p(f_i(X))|\); outside this finite support
it is zero. At an odd division place with
\(\max(A,B')\ge2D C_p+1\), the perturbation automatically has
valuation at least \(m+1\), since \(N\) is integral and
\(A+B'-m=\max(A,B')\).
Otherwise \(m\le2D C_p\); choose \(-v_p(g_j)\) and \(-v_p(H)\)
at least \(2D C_p+2\) at this finite input support. Both clipping
valuations are then at least \(2D C_p+4\), again making the
perturbation of depth at least \(m+1\).
The discriminant \(T^2-4\) keeps the nonsquare class of \(d/4\).

At the dyadic division place use \(-v_2(R)\le C_2\),
\(v_2(N)\ge-4\) and \(l\le m+8\).
If \(\max(A,B')\ge2D C_2+2\), the perturbation has valuation
at least \(m+10\ge l+2\). Otherwise \(l\le2D C_2+9\), and
making both depths at least \(2D C_2+12\) gives positive clipping
depths so large that the same bound holds. The discriminant ratio
is then in \(1+8\mathbb Z_2\). This verifies integer completeness
uniformly at all possible late ramification primes, not just
a previously fixed ramification set.

At a real division place put \(s_0=|d_0|=|a'|+|b'|+|a'b'|\le288\).
Then \(|a'b'|\le s_0^2/4\), so
\[
 |a'b'|/|d|^2\le 289^4/16384 .
\]
Also \(R\) is bounded by an integer-input-dependent constant
uniformly in \(a',b'<0\) because \(|d|\le16\). Choose the finite
sign of \(t_0\) nonnegative. The perturbation is negative and
\[
 |T-t_0|\ll_X |g_j|^{-4}+16|H|^{-4}.
\]
The parent's multiple and real recurrence preparation can make
this strictly less than 1 uniformly in the late coefficients.
Thus \(-2<T<2\). The finite input supports and real choices are
prepared before the ordinary primes and the late coefficients.
At every actual division place the resulting discriminant is
nonsquare, so the quadratic embedding criterion gives rational
trace witnesses. In the split algebra every trace is possible.
This proves both the count and ordered integer completeness
with the same retained receiver premises.

## Consequences and limits

For fixed definite coefficients ramifying at any fixed finite
set, the preceding inequalities give simultaneous absolute
proximity for a whole list of rational functions, with arbitrarily
small height fraction on false inputs after choosing \(D\) and
the parent's ordinary precision and deleting finitely many small
height nonintegers. This includes the fixed-place localization
image applications of comment 7472871847 by taking the numerator
polynomial vanishing at all the indicated limits. More generally
it permits moving ramification chosen by rational functions of
the existing elliptic and comparison witnesses, without reopening
their preparation even when the \(f_i\) include reciprocal terms.

The still-missing condition is that actual ramification captures
a fixed positive fraction of the undetected input height, with
controlled minimal coefficient-depth and real penalties. In
particular there is no assertion that a rational-function choice
of \(a,b\) meets all arbitrary even-depth moving denominators.
The finite-cover and input-only Chatelet obstructions still apply
in their stated scopes. This is a new two-coordinate clipping
lemma, not a global 16-variable defining polynomial.
