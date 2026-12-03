# Clipped all-depth charge with one rational coefficient (3 December 2026)

## Result and scope

This note gives a globally realizable, denominator-only charge for the
[full-depth growth tradeoff](../all_depth_growth_tradeoff_20261125/README.md).
It does not use (OM), (WM), abc, or a conjecture about primitive
denominator multiplicities. It uses one rational coefficient and three
joint integer-membership conditions. The cost of implementing those
conditions over the rationals is not included in the one-coordinate
count. In particular, this is **not** a new 17-, 18-, or 19-variable
rational defining-polynomial record.

Use the project's fixed carrier
\[
 K=\mathbb Q(\sqrt2),\quad \mathcal O_K=\mathbb Z[\sqrt2],\qquad
 E:y^2=x^3-(3-\sqrt2)^2x,
\]
with \(P=2R,\ R=(1+\sqrt2,2\sqrt2)\), and \(q=\widehat h(P)>0\).
For nonzero integral indices \(c,j\) put \(Q=[c]P,\ T=[j]P\).
The retained rank-one chart is needed when transferring the result
to a defining source, not for the lemma on these specified multiples.
Write
\[
 S=x(Q)^2,\quad Y=x(T),\quad b\in\mathbb Q,\qquad
 A=\frac{S(S-bY)}{S+Y}=A_0+A_1\sqrt2.
\]
Both abscissas are strictly positive at both real embeddings: these
nonidentity doubled points belong to the real identity component.
Thus \(S,Y,S+Y\ne0\).

The mixed-domain condition is exactly
\[
 b\in\mathbb Z,\qquad A_0,A_1\in\mathbb Z. \tag{I}
\]
The two components of \(A\) are computed rational functions, not
independent coordinates. The only new ordinary parameter is \(b\).

## 1. Quantitative soundness for arbitrary rational coefficients

Normalize the valuations by \(v_{\mathfrak p}(p)=1\). For any
\(\xi\in\mathbb Q\), let \(\operatorname{den}(\xi)\) be its positive
reduced denominator, including \(\operatorname{den}(0)=1\). Define the
mathematical invariant
\[
 C=\operatorname{lcm}\bigl(\operatorname{den}(b),
       \operatorname{den}(A_0),\operatorname{den}(A_1)\bigr).
\]
There is no assertion here that this invariant has a cheap
Diophantine representation.

At any finite place write \(s=v_{\mathfrak p}(S)\),
\(y=v_{\mathfrak p}(Y)\). The elementary inequality is
\[
 v_p(C)\ \ge\ \max(0,\min(0,y)-\min(0,s)). \tag{1}
\]
It suffices to consider \(s<0,\ y>s\). If
\(v_p(b)\le s-y\), then the denominator of \(b\) contributes at least
\(y-s\). Otherwise \(v(S-bY)=v(S+Y)=s\), by distinct valuations,
and hence \(v(A)=s\). Since the basis \(1,\sqrt2\) is integral at
every finite place, \(\min(v_p(A_0),v_p(A_1))\le v(A)\). The denominator
of a component therefore contributes at least \(-s\). Either case
proves (1). This argument includes zero components and \(b=0\),
with the usual infinite-valuation convention.

Exclude a fixed finite set \(\mathcal S\) containing 2 and the
bad or ramified primes. At the retained primes set
\[
 a_{\mathfrak p}=\max(0,-v_{\mathfrak p}(x(Q))/2),\quad
 t_{\mathfrak p}=\max(0,-v_{\mathfrak p}(x(T))/2),\quad
 \delta_p=\max_{\mathfrak p\mid p}\max(0,2a_{\mathfrak p}-t_{\mathfrak p}).
\]
Then (1) gives \(v_p(C)\ge2\delta_p\). With
\(D(c,j)=\sum_{p\notin\mathcal S}\delta_p\log p\), we have the exact
denominator-only bound
\[
 D(c,j)\le\tfrac12\log C. \tag{2}
\]
In particular (I) forces \(t_{\mathfrak p}\ge2a_{\mathfrak p}\)
at every retained place, regardless of the parity or size of \(a\).
This does not require the two valuations to be distinct when
\(t_{\mathfrak p}\ge2a_{\mathfrak p}\).

For completeness of the growth argument, at a place with \(a>0\)
and \(t>0\), the formal logarithm is isometric since the local field
is unramified and of odd residue characteristic. Applying it to
\([c]T=[j]Q\) gives \(t-a=v_p(j)-v_p(c)\).
Thus \(a\le v_p(j)+\max(0,2a-t)\); for \(t=0\) the same inequality
is immediate. Taking the maximum over places above \(p\) and summing,
\[
 \log|j|+D(c,j)\ge
 \sum_{p\notin\mathcal S}\max_{\mathfrak p\mid p}a_{\mathfrak p}\log p
 \ge qc^2-o(c^2).
\]
The last step is the full denominator-height asymptotic, with
absolute heights: \(h(x([c]P))=2qc^2+O(1)\), and its finite-place
contribution divided by two is \(qc^2-o(c^2)\). The finitely many
excluded places contribute only \(O(1+\log|c|)\), and the maximum
over slots bounds the normalized weighted average. See Streng,
*Divisibility sequences for elliptic curves with complex multiplication*,
Algebra & Number Theory 2 (2008), pp. 197--198, equation (3.10)
and the ensuing Siegel estimate
([primary source](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf)).
The error term is independent of \(j,b\).

Combining with (2) proves
\[
 \boxed{\log|j|+\tfrac12\log C\ge qc^2-o(c^2).} \tag{3}
\]
In particular (I) gives the required quadratic-in-index logarithmic
growth. Even the weaker, uniform denominator bound
\(\log C=o(c^2)\) would suffice.

## 2. Global cofinal completeness, including foreign primes

Fix \(Q\). Let \(F\) be the finite set of rational primes where
\(S\) has a pole at some place. Choose \(T=[j]P\) so deep at
**every** place over every prime in \(F\) that
\[
 v_{\mathfrak p}(Y)<\min(v_{\mathfrak p}(S),0),\qquad
 v_{\mathfrak p}(Y)\le2\min(v_{\mathfrak p}(S),0). \tag{4}
\]
This is possible simultaneously, including at the bad and ramified
places, by entering sufficiently deep formal subgroups of the
compact local elliptic groups and taking a common integer multiple
of the entry orders. Every nonzero multiple of a sufficiently
divisible index works. Additional finite deep-formal requirements
and real recurrence near the identity can be imposed in the same
way. In particular \(j\) can be arbitrarily large.

For \(p\in F\), prescribe the integer \(b\) divisible by a sufficiently
large power of \(p\), ensuring \(v_p(b)+v_{\mathfrak p}(Y)\ge
v_{\mathfrak p}(S)\) at all places above \(p\). Equation (4) implies
\[
 v(A)\ge2v(S)-v(Y)\ge0
\]
at all such places.

For all other primes, use the alternative identity
\[
 A=S-(b+1)G,\qquad G=\frac{SY}{S+Y}.
\]
Here \(S\) is integral at every place. The set of remaining rational
primes at which \(G\) has any pole is finite. At each of these
prescribe \(b\equiv-1\) modulo a sufficiently large rational prime
power. At all other places integrality is automatic. The two sets
of congruences are disjoint, so the ordinary Chinese remainder
theorem gives a single integer \(b\) satisfying all of them.
Consequently \(A\in\mathcal O_K\) and \(C=1\).

This is a global existence proof, not a local solvability heuristic.
It handles both places above a split prime using the same \(b\).
It also handles every new prime where \(S+Y\) has unexpected
cancellation. Condition (4) is deliberately stronger than the
necessary doubled-depth inequality of Section 1.

There is an exact finite algorithm for a fixed rational pair
\(S,Y\). Write \(A=\alpha-b\gamma\), where
\(\alpha=S^2/(S+Y),\ \gamma=SY/(S+Y)\).
For component \(i\) put \(d_i=\operatorname{lcm}(
\operatorname{den}(\alpha_i),\operatorname{den}(\gamma_i))\).
Condition (I) is equivalent to the two ordinary congruences
\((d_i\gamma_i)b\equiv d_i\alpha_i\pmod{d_i}\) for integral \(b\).
The gcd test and generalized CRT decide their simultaneous
solvability and describe all possible \(b\). The weak necessary
inequality of Section 1 is not sufficient for arbitrary pairs:
at \(p=17\), the example \(S=1/17^2,\ Y=(2+\sqrt2)/17^2\)
has equal depths but imposes incompatible residues for \(b\)
in the two split slots (the residues of \(2+\sqrt2\) are 8 and 13).

The argument extends to any fixed number field, using its integral
basis, with a single rational coefficient and one membership
test per component plus the test on \(b\).

## 3. Why the earlier total-height anchor cannot certify this charge

The unbounded numerator of the coefficient is essential, not a
defect in the CRT construction. For (I), with \(|c|\) sufficiently
large, \(S\notin\mathcal O_K\) by the full denominator asymptotic.
Hence \(b\ne-1\), since that choice would give \(A=S\).
Solving for \(Y\) gives
\[
 Y=\frac{S(S-A)}{A+bS}.
\]
The denominator is nonzero: its vanishing would force \(A=S\)
and \(b=-1\).

Let \(d=\operatorname{lcm}(\operatorname{den}(S_0),
\operatorname{den}(S_1))\), \(S'=dS\in\mathcal O_K\).
At each real embedding, \(S,Y>0\), and the defining expression
for \(A\) is a convex combination of \(S\) and \(-bS\).
Thus \(|A^\sigma|\le |S^\sigma|\max(1,|b|)\). The homogeneous
coordinates
\([S'(S'-dA):d(dA+bS')]\) for \(Y\) are integral. At every
archimedean place their maximum absolute value is bounded by
\(2d^2\max(1,|b|)\max(1,|S^\sigma|)^2\); finite-place contributions
are nonpositive. Write \(h=h_\infty+h_{\rm fin}\) for absolute
logarithmic heights. We have \(\log d\le2h_{\rm fin}(S)\):
at a split prime the maximum pole depth is at most twice its
weighted average; at an inert prime it equals the average;
at the ramified prime the ceiling of a positive depth is at
most twice that depth. Hence
\[
 h(Y)\le h(b)+2\log d+2h_\infty(S)+\log2
       \le h(b)+4h(S)+\log2.
\]
Using \(h(Y)=2qj^2+O(1)\) and \(h(S)=4qc^2+O(1)\) gives
\[
 \boxed{h(b)\ge 2qj^2-16qc^2-O(1).} \tag{5}
\]
All constants are fixed. In combination with (3), this forbids
a subquadratic (indeed any fixed polynomial-in-\(|c|\)) total-height
cap on \(b\) in canonical witnesses for unbounded \(c\).
The earlier recursively anchored small-height scalar cannot
simply be applied to this coefficient. Only its denominator
must be small; the size of its numerator must remain unrestricted.
The free, unbounded coefficient also lies outside the fixed
bounded-degree finite-cover obstruction for bounded-height charges.

## 4. Transfer and precise remaining cost

In the [18/20 mixed-pole source](../mixed_pole_odd_mass_20261125/README.md),
keep the five point blocks, the input substitution, the scalar
comparison precisions, the bounded-at-seven scale rechart, the
two or three comparison poles and their original arithmetic
premises. Write \(Q=S_{\rm root}-P=[a-1]P\) in the notation
of that source. Delete the odd-mass amplifier and its two free
BB parameters. Replace it by (I) with the computed quantities
above and one new rational \(b\). The field symbol \(S\) in
this note is not the old point symbol \(S_{\rm root}\).

The old comparison proof, independently of the amplifier,
gives, for \(N=\operatorname{num}(\tau-n)\ne0\),
\[
 \log B_0=O(|a-1|^{3/k}+\log|a-1|+1),\qquad
 B_0=\max(1,|n|,|a|,|j|).
\]
The new inequality (3) contradicts this for sufficiently large
\(|a-1|\) already with \(k=3\). The same forced scalar valuation
at 67 permits the required ineffective fixed threshold. No
odd-mass hypothesis is used in this argument. Canonical choice
order is unchanged: choose \(Q\) in the scalar-reference
preparation, then \(T\) using (4), then \(b\) by CRT, then fix
the comparison scales and select the comparison primes. The
bounded-at-seven rechart remains available. The growth predicate
depends on neither the subsequently chosen slope nor the
comparison numerator points.

The mixed-domain counts are therefore
\[
 1+10+1+3+1+1=17,\qquad 1+10+1+5+1+1=19,
\]
including \(b\) and the existing finite-algebra encoder, **but
excluding the cost of certifying (I)**. If a joint certificate on
the three computed rational expressions requires \(J\) additional
ordinary rational witnesses beyond that encoder, the counts
become \(17+J\) and \(19+J\), subject to preserving all the
source guards and completeness. Thus \(J\le2\) suffices to beat
20 in the two-scale route. This is a target, not a bound for a
known cheap joint certificate.

For comparison only, under the retained premises of the existing
22-variable defining family, three independent copies supply
(I) using at most \(3(22-1)=63\) further ordinary witnesses.
Substitute the three computed inputs into those polynomials,
clear their guarded denominators inside the joint finite algebra,
and use the existing encoder. This gives a noncompetitive
upper bound of 80 total coordinates, and illustrates why the
mixed-domain theorem is not a new low-width rational definition.
It adds no new arithmetic assumption but does not reduce the
existing record. No final degree or coefficient-height bound
is evaluated here.

The folded 16-variable research-branch construction is not
silently promoted to a non-WM record. A shared denominator-only
certificate compatible with its precise cover and prime
preparation, or an alternative amplifier, is still needed.

## 5. Reproduction

Run

```sh
python -B papers/elliptic_divisibility/clipped_all_depth_20261203/check.py
```

The standard-library checker uses exact quadratic-field arithmetic,
split-place Hensel lifts, generalized CRT, independent exhaustive
residue searches and actual elliptic point multiples. It checks
12,210 local inequalities, 960 exhaustive CRT periods, 160
prepared synthetic examples, and 17 cyclic-point cases including
an actual even-depth deficit. Four of the cyclic fixtures have
integral solutions and eleven have a certified deficit rejection.
The remaining two are not included in either of those reported
categories. The incompatible split-slot tie is also checked.
These finite computations test the stated identities and algorithms;
the universal growth estimate and completeness follow from the
proof, not extrapolation. They do not prove WM or a cheap
joint integer-membership predicate.
