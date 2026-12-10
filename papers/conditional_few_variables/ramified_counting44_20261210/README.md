# A 44-variable quartic by ramification-sensitive counting

**Theorem, conditional on Alpöge's and the retained arithmetic and effective inputs.**
There is a single integer polynomial of exact degree four in **44 total
rational variables**, including the input, defining the literal integers.
It is the sum of 34 integral quadratic residuals. The coefficient selection
has a terminating recipe relative to the explicit conjectures and effective
inputs of the specified 45-variable parent. No numerical defining specialization
is evaluated here.

The parent is the [two-independent-elliptic-coefficient theorem](../two_elliptic_anchors45_20261209/README.md)
and its [specified transfer](../effective_grid45_20261209/README.md), at
f9157735a7d41a349498bdd9154c3bc48b59d354 and
220df41949d7e55cfa086e91e5e2b0eb463fa0e0 respectively.
Retain precisely their carrier, prime-pattern, BB-pole, fixed-degree Vojta
and effective hypotheses. The transfer uses the usual absolute normalized truncated
count in that Vojta statement:
\[
N_D^{(1)}(P)=\frac{1}{[F:\mathbf Q]}
\sum_{\mathfrak p}\min\{1,\operatorname{ord}_{\mathfrak p}(D(P))\}
\log N\mathfrak p
\]
outside finitely many model primes. The logarithmic discriminant is
\(\Delta_F=[F:\mathbf Q]^{-1}\log|\operatorname{disc} F|\).
The argument uses the half weight at a ramified prime for the truncated
count, not for the untruncated height. All conjectures remain assumptions.

## 1. Five-register direct contact product

Write \(A(x)=\prod_{i=1}^4(x-a_i)\), \(B_c(y)=\prod_{i=1}^4(y-b_i)\)
for the monic integral split quartics with distinct roots selected by
the parent's moving-pole construction. (The subscript distinguishes
the right polynomial from the fixed anchor.) Put
\[
 u=A(x)B_c(y),\qquad c=1/u,\qquad M=(x+y)/2-16.
\]
Use the parent's 39-coordinate core, including its nonzero inverse
row \(cu=1\). Replace the six old contact coordinates by exactly five:
\[
 x,\ y,\ T,\ V_1,\ V_2.
\]
Define the affine-linear forms in these coordinates
\(L_i=T-b_i x-a_i y+a_i b_i\).
The four new quadratic rows are
\[
 T-xy=0,\quad V_1-L_1L_2=0,\quad V_2-L_3L_4=0,\quad
 u-V_1V_2=0.
\]
They recover precisely the displayed product; every old physical tuple
with this new scalar and nonzero product has the unique lift. No relation
between the left and right root lists is needed. The generic nonisogenous
Kummer and moving-pole choices are therefore unchanged.

Keep the parent's height row with its fixed rational shift \(c_\ell\)
and anchor \(B_n\), namely
\[
 x+y-32=2B_n+16(X^4+X^2(t+6+c_\ell)).
\]
Here \(t=\operatorname{Tr}x(A_{\rm carrier})\) when \(X\ne0\).
The literal row uses the previously stored input square and scaled trace,
so is quadratic. Keep all other core rows, including the projective pole.
The old local implication needs only \(v_p(u)>0\) odd and a unit input at
a retained good prime. It therefore applies without change. Write
\[
 U=h(X),\ H=h(M),\quad
 R=\sum_{v_p(u)>0\ {\rm odd}}\log p,\qquad
 R_-=\sum_{v_p(u)<0\ {\rm odd}}\log p
\]
outside a fixed finite set of primes. As in the parent, for false
\(X\ne0,m\), where \(m\) is the integral free label of the difference
point,
\[
 R/2\le (5/4)U+(1/4)\log(1+|m|). \tag{1}
\]
This follows by discarding at most \(2U\) of nonunit-input prime mass
and using \(p^2\mid m-X\) at the remaining consumed primes. It also
holds when the consumed set is empty. No claim is made about the
local comparison at primes of negative odd valuation of \(u\).

The parent's square-ratio scalar counted both signs of odd product
valuation. The essential arithmetic issue for this cheaper contact is
therefore the loss of \(R_-\). The next sections resolve that loss,
including all the exceptional curves.

## 2. Normalized ramification and truncated counting

For a good prime \(p\) at which \(M\) is integral, either both
\(x,y\) are integral or they have equal strictly negative valuations,
because \(x+y=2(M+16)\) and \(p\ne2\). In the second case the two
monic quartic leading terms give even valuation of their product.
Thus every prime in \(R_-\) is a denominator prime of \(M\):
\[
 R_-\le d_M,\qquad d_M=\log\operatorname{rad}(\operatorname{den}M). \tag{2}
\]
Here and throughout, a rational denominator is reduced and positive.

Let \(F\) be the field of a contact lift, enlarged by any fixed
coefficient field \(L\) required in the parent. Away from the fixed
singular image values (excluded by \(M\) large), it suffices to take
\(F=L(\sqrt u)\). At a rational prime outside the fixed ramification
and bad-model set, if \(v_p(u)\) is odd, this is a tame quadratic
ramification at every place of \(L\) over \(p\). Consequently
\(\Delta_F\) contributes exactly \(\tfrac12\log p\), while the sum of
normalized truncated weights of places over \(p\) is
\[
 \frac{\sum_{\mathfrak p\mid p} f(\mathfrak p/p)}{[F:\mathbf Q]}
 \log p=\tfrac12\log p.
\]
If \(v_p(u)\) is even, there is no new discriminant contribution and
the sum of truncated weights is at most \(\log p\).
These assertions include the split and inert cases and the case
where \(u\) is already a square. At fixed bad rational primes the
absolute normalized discriminant contribution is bounded in the
fixed bounded degree (use the local different bound), and so are
the truncated weights. On a good model with the morphism \(\mu=M\),
meeting the reduced polar boundary requires a pole of \(M\).
It follows by adding the two contributions prime by prime, using
(2), that on the parent contact fourfold and its fixed fibers
\[
 \Delta_F+N_{D_\mu}^{(1)}\le d_M+R/2+O_L(1). \tag{3}
\]
Indeed an odd negative prime contributes at most one \(\log p\)
in total, already paid by \(d_M\). A positive odd prime contributes
at most its \(R/2\) weight plus its full \(d_M\) weight, if present.
The estimate is not the separate inequality
\(\Delta_F\le R/2+O(1)\), which can fail.

Use the very same moving-contact fourfold, reduced polar boundary,
normal-crossings resolution, ample error and Vojta exception as
Section 2 of the [46 proof](../ramified_contact46_20261209/README.md),
at the parent's loss \(1/1000\). Its canonical/logarithmic height
lower bound and (3) give
\[
 R\ge 2(1-1/1000)H-2d_M-O(1) \tag{4}
\]
off that exception. Thus the entire off-contact proof of the
[parent two-anchor theorem, Section 6](../two_elliptic_anchors45_20261209/README.md)
and the [single-anchor proof, Section 3](../elliptic_anchor45_20261209/README.md)
transfers, including all its projected source exceptions and the
finite-carrier and etale-carrier cases. In particular its strict
\(9(H+U)/100\) surplus against the right side of (1) is unchanged.
The geometric contact exception itself, the full generic pole
conditions and the normalized contact-curve menu are unchanged.

## 3. Uniform control of the lost odd radical before selecting coefficients

Retain the parent's notations
\[
 r=t+6+c_\ell,\quad s=X^4+rX^2,\quad
 M=B_n+8s,\quad B_n=b_0+\xi(T_n)^k
\]
and its actual three-index grid of the carrier and the two independent
elliptic coefficient points. The indices \(\ell,n\) are to be fixed
only after the exception calculations. As in Section 2 of the
two-anchor theorem,
\[
 \max(h(s),h(B_n))\le (1+\eta)H+\eta U+O_{\eta,k}(1),
 \quad d_{B_n}\le h(B_n)/k+O_k(1),
 \quad m^2+\ell^2\ll H+U+1. \tag{5}
\]
Use \(\eta=1/1000\) and \(k>10000\). The leading coefficients are
uniform before choosing \(\ell,n\); constants may depend on fixed \(k\).
In particular \(h(t)\ll H+U+1\), by the retained trace height bound
and the index estimate in (5).

For any \(\delta>0\), the logarithmic radical of odd denominator
depths of \(r\) is at most
\[
 \delta(H+U)+O_{\delta,k}(1). \tag{6}
\]
To see this, outside fixed bad primes a pole of the independent
elliptic coordinate \(c_\ell\) has even order. An odd pole of the
sum can occur only at an odd pole of \(t\), or at a common pole of
\(t,c_\ell\). The reduced trace polar estimate of the parent bounds
the first radical by any prescribed positive multiple of \(h(t)\)
plus a fixed constant; the pairwise Vojta gcd estimate in Section 2
of the two-anchor theorem bounds the second by any prescribed positive
multiple of \(m^2+\ell^2\) plus a constant. Choose those multiples
sufficiently small, using (5). This does not discard moving
coefficient denominator primes from the detector.

At a prime where \(X\) is integral and \(s\) has denominator depth
one, the term \(X^4\) is integral and \(X^2r\) must have depth one.
Hence the pole depth of \(r\) is odd. At the other depth-one primes
charge \(\log p\) to \(d_X\le U\). All depth at least two contributes
at most half its denominator logarithm to the radical. Therefore
\[
 d_s\le \tfrac12h(s)+\tfrac12 U+
                 \delta(H+U)+O_{\delta,k}(1).
\]
Since \(d_M\le d_s+d_{B_n}+O(1)\), (5) with sufficiently small
\(\delta\) gives the convenient uniform bound
\[
 R_-\le d_M\le (51/100)(H+U)+O_k(1). \tag{7}
\]
The stronger separate estimates in the parent remain available on
fixed-shift slices.

## 4. Every exceptional curve of projected degree at least two

Let \(C\) be one of the finite normalized nonboundary contact curves
in Section 3 of the two-anchor theorem, and \(C_0\) its normalization
in the rational contact coordinates. Set aside the curves whose
projected \(\mu\)-degree is one. All other curves have logarithmic
ratio \(\lambda=(2g(C)-2+q_\mu)/\deg\mu\ge1/3\).
Use the same direct-log-product resolution over the abelian base
\(S\times E_2\), with \(F_{\rm pencil}=\mu-8(X^4+rX^2)\) and reduced
two-fiber boundary over \(b_0,\infty\), as in that Section 3.
No new model or smaller error depending on \(k\) is required.
The lower bound for its log canonical height can use
\[
 h_{K+D}\ge (8/25)H+2U-O(1) \tag{8}
\]
instead of the weaker \(1/4\) coefficient written in the parent:
\(8/25<1/3\), and the height on a fixed normalized curve is controlled
by the positive-degree map \(\mu\). This is precisely the same
divisor inequality and height comparison in the parent
[direct log-product theorem](../effective_moving_contacts_20261209/direct_log_product.md).

The truncated two-fiber count is at most
\(2h(B_n)/k+O_k(1)\). Here the boundary is NOT the polar divisor
of \(M\), so use \(\Delta_F\le(R+R_-)/2+O(1)\), with (7).
With the parent's ample error at most \((H+U)/100+O_k(1)\),
(5), (7) and (8) give
\[
 \begin{split}
 R/2\ge{}&
 \left(\frac8{25}-\frac{51}{200}-\frac1{100}
                    -\frac{2(1+\eta)}k\right)H\\
 &+\left(2-\frac{51}{200}-\frac1{100}
                    -\frac{2\eta}k\right)U-O_k(1)\\
 \ge{}&H/20+17U/10-O_k(1). \tag{9}
 \end{split}
\]
Both numerical inequalities are strict for \(k>10000\).
This gives a strict \(H+U\) margin over (1); the label term is
logarithmic in \(H+U+1\) by (5). Hence false tuples outside the
same fixed proper exception have bounded \(H+U\), uniformly in
the two coefficient indices. For \(B_n\) sufficiently large
they cannot occur.

The remainder of Sections 3--5 of the two-anchor theorem is
geometric and unchanged: project to the normalized rational
contact curve; process all fixed-index fibers with the same bound
(9); obtain the bounded F-degree before choosing \(k\); rule out
degree-one sections over etale abelian carrier covers by the
nonconstant independently varying \(r\); apply the parent's
prime-degree base change to all degree-at-least-two branches.
Ramified finite covers have proper fixed-field rational images
by Kawamata, proper etale Chevalley--Weil and the assumed
fixed-degree Vojta statement, as in the parent. The independent
grid then excludes finitely many shift/anchor indices and fixed
carrier slices, with all fixed-carrier slices treated before the
final choice of coefficients. None of these geometric procedures
uses the value of the detector scalar. In particular the fixed
proper exceptions and the fiber degree bound used to choose \(k\)
can be computed in exactly the dependency order of the specified
45 proof. The ramified count correction introduces no new
exceptional family.

## 5. All projected degree-one contact curves

This is a distinct case and (9) alone does not dispose of its
degree-one sections. Use the fixed-shift procedure of Sections
6--7 of the two-anchor theorem. Select an allowed \(\ell\) and
fix \(c_\ell>0\). The set-aside curves have \(\lambda\ge1\)
by the full generic pole conditions of that proof. Since
\(\mu:C_0\to\mathbf P^1\) has degree one, over a fixed field
\(L\) the contact coordinates are rational functions of \(M\).
Thus \(u=A(x(M))B_c(y(M))\) is a nonzero rational function of
\(M\). At any good rational prime where \(M\) has a pole, its
valuation equals a fixed integer (the degree of the numerator
minus that of the denominator) times \(v_p(M)\): exclude only
the fixed primes of the coefficients and leading terms.
Consequently
\[
 p\text{ counted in }R_-\ \Longrightarrow\
 v_p(M)<0\text{ is odd}. \tag{10}
\]
This assertion includes either degree of \(C\to C_0\) and all
leading-coefficient cancellations, which are handled by first
reducing the rational function. One may enlarge \(L\) once to
define every rational function; good rational primes are
unramified there, so their valuation calculations are unchanged.

Use the parent's trace-contact gcd blowup of \(S\times C\):
reduced boundary \(D'\) over the polar divisor of \(M\),
effective exceptional divisor \(E\) with local height the
minimum of the reduced trace and contact polar heights, and
\[
 K_V+D'=\operatorname{pr}_C^*(K_C+D_C)+E.
\]
At good rational primes \(p\) where \(M\) has a pole and
both \(X,B_n\) are integral, the finite fixed shift can have
its denominator primes excluded; the trace \(t\) then has a
pole. At every place of \(F=L(\sqrt u)\) above \(p\), the
local height of \(E\) pays the truncated weight of \(D'\).
The usual blowup estimate from the parent therefore holds
locally over the enlarged field.

To account also for the lost discriminant, partition the good
primes as follows.

* At primes in the denominator of \(X\) or \(B_n\), use the
  full weight \(\log p\) for the corresponding denominator
  radical. The combined truncated count and lost discriminant
  cost is at most this weight by the same normalized ramification
  calculation as (3). No charge from \(E\) is necessary.
* Where both \(X,B_n\) are integral, the only possible uncharged
  lost contribution is at a prime of (10). There \(X^4\) and
  \(B_n\) are integral, so a pole of \(M\) has depth given by
  \(X^2r\), and odd depth implies an odd pole of \(r\).
  The fixed-shift version of (6), with arbitrarily small
  \(\delta\), bounds the remaining half-logarithmic charge.
* At every other prime there is either no truncated pole count,
  or its cost is paid by \(E\), and the discriminant of the
  retained positive odd product primes is at most \(R/2\).

Since local heights of \(E\) are nonnegative away from the
fixed model primes (whose contribution is bounded below), this
proves
\[
 \Delta_F+N_{D'}^{(1)}-h_E
 \le R/2+d_X+d_{B_n}+\delta(H+U)+O_{\delta,k,\ell}(1).
 \tag{11}
\]
We have not subtracted the discriminant of a ramified prime
twice. In the first class only the truncated weight is halved;
in the second class any residual discriminant is charged
separately. The same calculation works on each fixed carrier
slice without the gcd blowup, because outside fixed primes
there can be no pole of \(M\) when \(X,B_n\) and the fixed trace
are all integral.

Use the parent's Vojta application on this blowup with its
usual height error choices. Its full-polar contraction and
high-ratio lower bound are now
\[
 H\ge (239/100)U-O(1),\qquad
 R/2\ge (96/100)H-(102/100)U-O(1), \tag{12}
\]
off a fixed proper exception. In detail the old
\(97H/100-101U/100\) bound used precisely
\(\Delta_F+N_{D'}^{(1)}-h_E\le R/2+d_X+d_{B_n}+O(1)\).
Replace that estimate by (11), take \(\delta\le1/100\),
and retain all other height and counting estimates. The
contraction is a statement only about the source anchor, hence
unchanged. Constants are uniform in the remaining anchor index.
The parent proof of (12) on fixed-carrier slices uses
\(h(s)=4U+O(1)\) there, and transfers with (11) too.

The margin is still positive, because
\[
 \frac{96}{100}\frac{239}{100}
       -\left(\frac{102}{100}+\frac54\right)
     =\frac{61}{2500}>0.
\]
The two inequalities (12) and (1) give a positive coefficient
on \(H+U\) (use a sufficiently small part of the strict first
coefficient to retain an \(H\)-term). Since \(m^2\ll H+U+1\),
this bounds \(H+U\) off the proper exception.
Its geometric removal follows verbatim from Section 7 of the
two-anchor theorem: projected proper exceptions on \(S\times C_0\)
reduce to fixed carrier indices or etale graphs \(M=g(P_m)\).
For the latter, and for all fixed-index specializations,
\(B_n=g(P_m)-8(X^4+(t(P_m)+6+c_\ell)X^2)\) has degree four
in \(X\). The prime-degree anchor base change already chosen
ramifies every such degree-four map, so the fixed-field
ramified-cover and fixed-index genus-at-least-two exclusions
dispose of them by the parent's grid argument. The new
estimates do not require a new \(k\) or change its choice order.
Constant contact values and omitted singular image points
are excluded by the large positive anchor.

This completes soundness on all contact curves, not only
off the moving-contact exception.

## 6. Global witnesses and the exact variable census

Choose the final anchor \(B_n\) with the parent's local preparations
and sufficiently large positive real value after the preceding
finite exclusions. Its coefficients and the shift \(c_\ell\)
are fixed for all inputs.

For an integer \(X\), keep the canonical difference \([X]R_0\)
and the other ordered point choices of the parent, including
its zero-input chart. The center \(a=M+16\) is fixed before
selecting the eight contact primes. It can be made so large
by the fixed anchor that all eight offsets are distinct,
including the zero-input center. Use the very same fixed-list
prime supplier of the square-ratio proof, with its common
square denominator \(D_0^2 w^2\), finite avoidance and
compatible reduction-order conditions. Thus for
\(z=N/(D_0^2 w^2)\), \(x=a-z,y=a+z\), the two quartic
numerators \(P,Q\) are products of four distinct selected
primes each, the two lists disjoint. Since both degrees are
even, there is no minus sign, and
\[
 u=\frac{PQ}{(D_0^2w^2)^8},\qquad
 c=\frac{(D_0^2w^2)^8}{PQ}.
\]
At the selected good primes \(v_p(c)=-1\); away from them
the valuation is even, with the original fixed places
prepared separately. At real infinity \(c\sim z^{-8}>0\)
and tends to zero; at any fixed prepared place sufficiently
deep denominator of \(z\) gives the same asymptotic with
unit factor tending to one. In particular the required
class-seven dyadic preparation follows because \(z^{-8}\)
is a rational square. The actual tests stay bounded on
the parent's prescribed local and real point neighborhoods,
so the original gate normalizer tends to one there.
The selected-prime local proof is unchanged, with the same
\(v_p(c)=-1\) and comparison depths. It gives the same positive
odd depth for the physical BB scalar at the selected primes.
All remaining good primes have even depth after its
square normalizer, and the prescribed fixed places satisfy
the old preparations. Hence the actual scalar is positive
less than one, of square denominator and the required
deep dyadic class seven. The inherited BB theorem gives
rational pole witnesses, after all preceding choices, by
exactly the parent's projective-pole lift. No additional
rank or rational-point hypothesis is used.

The 39-coordinate core is literally unchanged. The five
new contact coordinates replace six, and the four contact
rows replace five. There are exactly 44 total rational
coordinates and 34 quadratic residuals. Only the height
row needs the fixed anchor and shift denominators cleared;
the coefficient of \(X^4\) in the squared sum is one from
the unchanged input-square residual. Its degree is exactly
four and its integer content is one. The companion generator
accepts arbitrary distinct integral root lists and rational
anchor/shift; its default values are algebraic fixtures,
not asserted defining values.

All choices in the specified 45 recipe transfer: the universal
contact exception, the direct-log exceptions and all projected
fiber degrees are unchanged; (7) and (11) require only the
already effective trace and pairwise gcd bounds plus explicit
fixed-model prime constants. The leading inequalities have
strict rational margins (9), (12), so the explicit constants
can be enlarged and the final height cutoff solved as in
the parent. The additional fixed primes in (10) can be
computed from the rational function on each of finitely
many degree-one projected curves. No change of geometric
models depending on the eventual input or coefficient is
needed. The qualitative existence proof and this relative
terminating coefficient recipe are distinct from an evaluated
numerical defining polynomial.

## 7. Scope and verification

Run `node papers/conditional_few_variables/ramified_counting44_20261210/check.mjs` from the repository root. It builds
the actual 44-coordinate row table, independently expands the
sum of squares, checks the exact contact lifts, parity and
local normalized counting bounds in finite fixtures, and
checks the strict rational margins. The parent proof and
all of its retained inputs are explicitly linked above.
The computation does not certify the conjectures or find a
numerical defining anchor.

The result saves one coordinate from the complete specified
45-variable quartic. It does not reach 38 and does not by
itself change the eleven-variable unrestricted count. The
new contact block has no special symmetry constraints, and
therefore really preserves the generic pole choices, unlike
a proposed even-quartic compression requiring new geometry.
