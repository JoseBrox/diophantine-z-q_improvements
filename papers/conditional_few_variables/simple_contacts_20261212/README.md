# The compact six-line packet needs comparison only at simple contacts

**Conditional lemma.** Use the compact six-line system of
`a78bc0925dc40ea09694dff03778d8dd17f74a30`, in
`papers/conditional_few_variables/compact_six_line_44_20261211` or
`compact_six_line_43_dimension_three_20261211`. Assume reduced-boundary,
truncated Vojta for rational points on the fixed smooth projective
surface below, conditional on Alpöge's. The geometric estimate on the
contact side uses no discriminant estimate for degree-two points. The
positive-odd comparison-prime bounds of those constructions hold, with
the same leading constants, for the smaller set of surviving primes with
**exactly** \(v_p(u)=1\). All the other hypotheses in the applications,
including the source estimates, rank and carrier data, compatible
prime-packet supplier, exceptional-set guard and actual BB realization,
are retained. The change to the fixed exceptional set is made before
choosing the guard parameters.

## Height inequality on the blowup

Fix the same three positive rational constants \(c_i\), pairwise
distinct and with \(c_i+c_j>1\) for all \(i,j\), including \(i=j\).
On the projective plane in coordinates \([z:m:r]\), with affine
\(M=m/z, x=r/z\), take the reduced union \(D_0\) of the six lines
\[
 r+c_i z=0,\qquad r-m-c_i z=0
\]
and the two lines \(m=\pm z\). The two triples of parallel lines give
ordinary triple points \([0:1:0]\) and \([0:1:1]\) on the line at infinity.
The last two lines meet one another at \([0:0:1]\). All other
intersections are ordinary nodes, since a finite collision of the first
two triples has \(M=-c_i-c_j\), outside \(\{1,-1\}\).

Let \(\pi:S\to\mathbb P^2\) blow up the two triple points. Write \(H\)
for the pullback of a line, \(E=E_1+E_2\) for the exceptional divisor and
\(D=(\pi^*D_0)_{\rm red}\) for the reduced inverse image. The smooth
surface and all boundary components are defined over \(\mathbb Q\).
The boundary has simple normal crossings. In particular at the old
triples the strict transforms meet the exceptional line at distinct
points. We have
\[
 \pi^*D_0\sim 8H,\qquad D=\pi^*D_0-2E,\qquad
 K_S\sim-3H+E,\qquad K_S+D\sim5H-E.
\]
In particular \(D\) contains each exceptional divisor once. Apply
Vojta for this reduced boundary with any small error. On the finite
affine chart its ample-height error can be taken to be \(\eta h_H\)
for any \(\eta>0\), after changing the bounded term. Indeed
\(kH-E\) is ample for sufficiently large fixed \(k\), and the height
of \(E\) is bounded below away from its support. For a rational affine
point with \(D_0\) avoided and away from the fixed proper exceptional
set the resulting inequality gives
\[
 (2-2\eta)h([1:M:x])
 \le 2N^{(1)}_D-h_{\pi^*D_0}+2h_E+O_\eta(1).                   \tag{1}
\]
Here the finite counting function truncates the multiplicity of the
**whole** reduced boundary at one per prime. In fact (1) follows by
doubling \(N^{(1)}_D\ge(5-\eta)h_H-h_E-O_\eta(1)\) and subtracting
\(8h_H-2h_E\). If the applicable Vojta statement uses an auxiliary
exceptional set for the ample inequality, include its image in the
fixed proper exceptional set as well.

Fix a finite set of places containing infinity and the bad primes for
these lines and models. For a remaining prime let \(w_p\) be the
multiplicity of \(\pi^*D_0\) and \(e_p\) that of \(E\) at the integral
section of the rational point, using primitive projective coordinates.
These are nonnegative integers. Since \(D\) has the same support as
\(\pi^*D_0\), the good-prime summand of the right side of (1), divided
by \(\log p\), is
\[
               2\mathbf1_{w_p>0}-w_p+2e_p.                    \tag{2}
\]
The contribution at fixed places is bounded above by a constant because
\(\pi^*D_0-2E=D\) is effective, and any fixed-place truncated summand
is bounded. If \(e_p>0\), then \(w_p\ge3e_p\) by total transform
multiplicity at either triple, so (2) is at most one. These primes
necessarily have \(M\) polar because both old triple points have
\(z=0,m\ne0\). If \(e_p=0\), (2) is nonpositive unless \(w_p=1\),
when it equals one. In particular simultaneous finite contact hits,
even when their total depth is odd, need not be used.

## Transfer to the compact source

Use the original compact parametrization with \(a^2+b^2=1\),
\(a\ne\pm1\), and the good inert prime \(q\):
\[
 D_F=F^2+1,\quad M=\frac{a(F^2-1)+2bF}{D_F},\quad
 P_6=\prod_{i=1}^3(x+c_i)(x-M-c_i),\quad
 u=5qD_F P_6 .
\]
The excluded fixed set can now contain the coefficient primes and
\(2,5,7,q\), since new omissions change only the bounded term in (1).
The map \(F\mapsto M\) has degree two since its numerator and
denominator have no common root in characteristic zero. Also
\[
 1-M^2=\left(\frac{b(F^2-1)-2aF}{D_F}\right)^2 .
\]
The finitely many \(F\) giving \(M=\pm1\) are excluded by increasing
the anchor \(B\) at the original final step. For nonzero input the
old guard excludes \(u=0\), so all six contact lines are avoided.

Discard primes with \(v_p(F)<0\) or \(v_p(D_F)>0\). These include
every pole of \(M\), so their total positive contribution to (1)
is bounded by the sum of their logarithmic radicals. At each remaining
good prime \(M\) is integral. If \(x\) has a pole then its projective
reduction is \([0:0:1]\), meeting both vertical lines and giving
\(w_p\ge2\), \(e_p=0\). If \(x\) is integral, both vertical lines
together contribute \(v_p(1-M^2)\), a nonnegative even number.
Consequently \(w_p=1\) gives precisely one simple contact, the other
five and both vertical factors units. The scalar \(u\) has depth one
there.

Let \(R_1\) be the sum of \(\log p\) over the remaining good primes
where \(v_p(u)=1\), \(d_F\) the logarithmic denominator radical of
\(F\), and \(H_F=h(F)\). Since \(h([1:M:x])\ge h(M)=2H_F+O(1)\)
and the numerator radical of \(D_F\) costs at most \(2H_F+O(1)\),
(1) gives
\[
                  R_1\ge (2-4\eta)H_F-d_F-O_\eta(1).           \tag{3}
\]
For compact 44 the old source bound
\(d_F\le(1/2+\eta')H_F+O_{\eta'}(1)\) gives leading constant
arbitrarily close to \(3/2\). For compact 43 even the trivial
\(d_F\le H_F\) gives leading constant arbitrarily close to one.
These are the old constants. In particular the old unit-input comparison
and its nonunit charges apply directly. In the 43 proof the leading
comparison bound \(1.9h(X)\) divided by the off-exceptional height
lower bound \((12/5)h(X)\) is \(19/24<1\). The stronger exceptional
source estimates are unchanged. In compact 44 the old leading upper
bound \(0.375H_F\) is strictly below \(1.5H_F\).

## Exceptional set and remaining guards

The surface and its Vojta exceptional set depend only on the fixed lines
and the chosen error. Project the proper exceptional set to the affine
plane, omit branch components and take closures of the other components
in \(\mathbb P^1_M\times\mathbb P^1_x\). Exactly as for the original
compact octic, one can pick a rational rotation and the inert-prime
locks so the selected base fibres avoid vertical exceptional components
and no remaining exceptional point above them meets a contact or
\(x=\infty\). Indeed each of the relevant intersections has finite
image in the base, and the locks can avoid that finite set in
characteristic zero before excluding finitely many bad reductions. The
preexisting inert-prime argument therefore removes this new exceptional
set in the same coefficient-selection order. Its proof for negative odd
depths, and for positive odd depths if the unit lock is used, remains
necessary. Likewise the guard at 3 and the zero-input witness must be
retained. The changed argument relaxes only the ordinary-prime
comparison step. A replacement detector must still prove those other
guards and give the ordered lifts. The original packets already give
simple selected depths, so using (3) makes no additional demand on
the supplier. The lemma alone changes neither coordinate count nor
effectivity.

## If truncation is specified component by component

The same bound with arbitrarily small extra loss also follows from
component-truncated Vojta on smooth projective surfaces, so the precise
truncation convention does not obstruct this application. Before taking
the exceptional set, perform three more rounds of blowing up every
crossing of the reduced boundary, including the new exceptional divisors
in the boundary each time. The crossings on these surfaces are ordinary
and rational, disjoint at each round. Each such blowup is log crepant
because two boundary components meet transversely. In particular
\(K+D\) on the new surface is the pullback of its original class and
the ample error is still bounded by \(\eta h_H+O_\eta(1)\) off the
boundary. For the latter assertion one may choose the ample class
iteratively as a sufficiently large multiple of the preceding ample
pullback minus the sum of the new exceptional divisors. Use the same
\(w_p,e_p\) from the original plane and the first two triple blowups.

At a good prime where two components still meet the lifted section
after these three rounds, the section necessarily reduced to a crossing
before each round. For a pair of positive meeting depths \((i,j)\),
a blowup sends the two depths to \((\min(i,j),|i-j|)\), with zero
meaning no further crossing. Their sum decreases by at least one.
Thus at the original surface the multiplicity
\(w_p-2e_p\) of \(D\) was at least \(2+3=5\).
Even the component-truncated term now contributes at most
\(4-w_p+2e_p\le-1\). At all other places it counts at most one
component and the preceding proof applies verbatim. This argument in
fact leaves the same leading constant. It uses only finitely many
additional fixed models and the same exceptional-set selection order.

## The hypothesis actually used

Equation (2) uses the single minimum in `LocalHeight.truncatedCount`
of the supplied `VojtaConjecture` statement. Take the base and point
fields both equal to the rationals. At a good prime a model metric gives
the full local boundary multiplicity times the logarithm of the prime.
Truncation therefore counts a crossing just once. Use the big divisor
\(H\) itself, with the pullback projective metric. Its height is the
displayed plane height. Its support, the chosen canonical representative
and the additional chart exclusions can all be included in the fixed
exceptional set. The properness and normalization assumptions are the
ones in the [review of the compact quartics](../../../docs/audits/compact_quartics_20261212/README.md).

The trace surfaces and the auxiliary threefold of the compact 43 proof
also use only rational points. For the weighted trace, take the
restriction-of-scalars surface over the rationals, the sum of the two
conjugate polar fibres, and blow up the full Galois orbits of centres.
The first blowup separates the two conjugate components.
The later centres are in the open exceptional directions away from
either strict transform. This gives a reduced normal crossings divisor
over the rationals, with the same multiplicities and prime counts.
Thus the two compact existence proofs can use the rational-point
inequality throughout, of maximum dimension two and three respectively.
This statement concerns the Vojta input only. It retains the external
prime-pattern and elliptic realization theorems.

Run `python -B papers/conditional_few_variables/simple_contacts_20261212/check.py`.
The checker verifies the incidences for the compiler constants, the
bounded local charges, the blowup divisor arithmetic and the strict
margins. The inequalities above cover arbitrary depths.
