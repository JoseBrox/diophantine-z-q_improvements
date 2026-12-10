# Intrinsic Eisenstein divisibility from three rational carrier points

## Result and assumptions

There is a second intrinsic architecture which does not need a simultaneous
prime supplier. Retain the certified group input \(E(\mathbb Q)=\mathbb ZG\),
\(E:y^2=x^3-4,\ G=(2,2)\) (432b1), and the class-seven pole theorem
[BB v2, Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2).
In addition use abc over the fixed field \(K=\mathbb Q(\omega)\),
\(\omega^2+\omega+1=0\), with exponent \(101/100\).
This is a fixed-field specialization of the relative-abc statement
in the authorized Alpöge bundle; see the
[primary-source audit](../../../docs/audits/alpoge_source_recovery_20261209.md)
(use base \(\mathbb Q\), relative degree 2, \(n=99\); the discriminant
and base terms are constants).

For nonzero rational carrier labels
\[
 H=[h]G,\quad U=[j]G,\quad A=[n]G
\]
and all sufficiently large \(|h|\), we give an exact six-coordinate
unrestricted-degree relation for
\[
 h+\omega\mid j+n\omega\quad\text{in }\mathbb Z[\omega],
 \qquad\text{equivalently}\qquad
 h^2-h+1\mid j-hn\quad\text{in }\mathbb Z.
\]
Every divisible pair has a globally realized rational pole witness.
This is exact **modular multiplication of the labels**, not exact
multiplication or a literal definition of \(\mathbb Z\) in \(\mathbb Q\).
There is no claim of a smaller literal-definition record.

The use of a rational rank-one carrier with a fixed CM translation
is different from the conjugate-reference prime supplier. Its reference
mass comes from a compact archimedean translate of the rational curve
inside its complexification.

## 1. CM reference and bounded archimedean coordinates

Use the CM action \([\omega](x,y)=(\omega x,y)\) and put
\[
 P=H+[\omega]G=[h+\omega]G,\qquad
 Q=U+[\omega]A=[j+n\omega]G.
\]
These points are nonidentity and nontorsion, because a nonzero
CM endomorphism is an isogeny and \(G\) is nontorsion.
Their abscissae and ordinates are nonzero (zero abscissa and zero
ordinate would be torsion). The rational point abscissae exceed 1;
the two chord addition formulas above never have a zero denominator,
since one summand has real abscissa and the other nonreal abscissa.
Only the three rational carrier points are independently chosen.

The conjugate difference is the fixed nonzero point
\[
 D=P-\bar P=[\omega-\omega^2]G
    =\bigl(2/3,\,10(1+2\omega)/9\bigr),
 \qquad x([2]D)=-109/75.
\]
The real locus \(E(\mathbb R)\) is compact in the projective curve.
Its translate by \([\omega]G\) in \(E(\mathbb C)\) does not contain
the identity (otherwise \([\omega]G\) would be real).
It contains no 2-torsion point either: subtracting conjugates
would express the nontorsion \(D\) as a torsion difference.
Consequently \(x(P)\) and \(y(P)\) are uniformly bounded in complex
absolute value as the real point \(H\) varies, and \(y(P)\ne0\).

Fix \(S=\{2,3,5,7\}\). It includes the bad primes and all rational
primes at which the fixed point \([2]D\) can be formal, using its
displayed abscissa. At a good prime \(p\notin S\) where \(P\) is formal,
\(p\) must split in \(K\): at an inert prime conjugation preserves the
formal subgroup, so \(D\) would be formal too. At a split prime
only one slot can be formal. Moreover in the other slot \(\bar P\)
cannot reduce to a point with zero ordinate, since that would imply
\([2]D\) is formal. Hence, if the formal depth in the first slot is \(d\),
\[
 v_p(\operatorname{Nm}_{K/\mathbb Q} y(P))=-3d.
\]
Conversely a negative valuation of that norm outside \(S\) requires
a formal slot. These assertions are uniform in \(H\).

At 2, which is inert and unramified in \(K\), \(P\) cannot be formal:
conjugation would imply that \(D\) is formal, whereas \(x(D)=2/3\)
is integral. This argument uses the formal subgroup at the identity
of the integral Weierstrass equation, also at bad reduction.
Thus \(v_2(y(P))\ge0\), so the rational norm has nonnegative even
valuation at 2.

## 2. Relative abc gives the required intrinsic mass

Since the Eisenstein ring is a PID, write
\[
 x(P)=B_1/B_0^2,\quad y(P)=B_2/B_0^3,\qquad
 B_2^2+4B_0^6=B_1^3
\]
with integral \(B_i\in\mathbb Z[\omega]\), \((B_0,B_1)=1\).
Here \(B_0\) generates the denominator ideal square root, and
\(B_2\ne0\). Write \(b=\log|\operatorname{Nm} B_0|\).
The compact translate gives
\[
 \log|\operatorname{Nm} B_1|\le2b+O(1),\qquad
 \log|\operatorname{Nm} B_2|\le3b+O(1).
\]
In the abc triple the common gcd ideal divides \((4)\):
away from 2 the triple has no common prime, and the bound at 2
follows from \((B_0,B_1)=1\).
Apply fixed-field abc with \(\kappa=101/100\) to the normalized
triple, multiplying the absolute height inequality by \([K:\mathbb Q]=2\).
The fixed discriminant, the factor 4, and the gcd contribute only
bounded terms. Using \(4B_0^6\) in the projective height and the
bounds on \(B_1,B_2\) gives
\[
 6b\le \kappa\big(5b+\log\operatorname{rad}_K(B_0)\big)+O(1),
\]
where \(\operatorname{rad}_K\) is the absolute norm of the ideal
radical. The norm of the product of exponent-one prime ideals is
at least \(\operatorname{rad}_K(B_0)^2/|\operatorname{Nm}B_0|\).
Thus
\[
 \sum_{v_{\mathfrak p}(B_0)=1,\ \mathfrak p\nmid S}\log\operatorname{Nm}\mathfrak p
 \ge (12/\kappa-11)b-O(1)={89\over101}b-O(1).
\]
The archimedean contribution to \(h(x(P))\) is bounded; its finite
contribution, with absolute height normalization, is exactly \(b\).
For \(q=\widehat h_E(G)>0\) the CM height formula therefore gives
\[
 b=2q\,N(h+\omega)+O(1),\qquad N(h+\omega)=h^2-h+1.
\]
All mass in the sum outside \(S\) comes from distinct split rational
primes, one slot at a time, of depth one. In particular it is genuine
odd mass, not a radical estimate that silently discards high depths.

## 3. Shared pole and finite preparation menu

Choose a fixed inert prime \(q_0=47\), and the finite menu
\[
 \lambda=2^8 r\,3^{\epsilon_3}5^{\epsilon_5}7^{\epsilon_7}/47^{2L},
 \qquad r\in\{1,11,29,23,2,22,58,46\},\quad
 \epsilon_3,\epsilon_5,\epsilon_7\in\{0,1\}.
\]
Fix a positive integer \(L\) sufficiently large that
\(c=\lambda\operatorname{Nm} y(P)<1/8\) for all menu members and
all real rational-curve points \(H\). Compactness proves existence.
A terminating choice of \(L\) follows also from real quantifier
elimination on the explicit chord formulas: the condition is a
rational semialgebraic inequality on \(a,\eta\) with
\(\eta^2=a^3-4\), and it eventually holds. No numerical \(L\) is claimed.

For a fixed \(H\) choose a prepared coefficient: at 3,5,7 choose
\(\epsilon_p\) to make \(v_p(c)\) even. The four odd choices
\(1,11,29,23\) represent all four odd residues modulo 8, and their
doubles allow the other valuation parity. The choice of \(r\)
can therefore ensure \(c\in7\mathbb Q_2^{\times2}\).
At 2 we already have \(v_2(c)\ge8\). The odd prime factors of \(r\)
are inert primes outside \(S\) where \(y(P)\) is integral; their
new odd valuations are positive. At 47 the norm valuation is even,
and the fixed negative scaling exponent is even. Set
\(S'=S\cup\{11,23,29,47\}\).
At the added primes no simple denominator prime of \(P\) outside \(S\)
is lost (they are inert), and in any case the mass cost of discarding
a fixed finite set of simple primes is bounded.

With \(F_P=1/x(P),F_Q=1/x(Q)\), compute over \(K\)
\[
 W=(1+2cF_P^2)(1+2cF_Q^2),\quad
 V={\operatorname{Tr}W\over2+\operatorname{Nm}W},\quad
 t=1+cV,\quad e=c/t^2 .
\]
There are no new ordinary coordinates in these rational functions.
Over the complex embedding, \(2+\operatorname{Nm}W>0\) and
\(|V|\le1\) (in fact at most \(1/\sqrt2\)).
Thus \(t>7/8\) and \(0<e<1\) for every rational source tuple
and every menu branch. The constant 2 in the norm denominator
is essential for the dyadic argument below.
Use the same BB equation
\[
 Z_{\rm BB}^2=(1-e)(v^4-e^2)(w^4-e^2).
\]

## 4. Local soundness and exact Eisenstein divisibility

At an odd split prime \(p\notin S'\) with \(v_p(c)=-\mu<0\) odd,
the factor valuations of \(W\) in either slot are nonpositive:
they are \(\min(0,-\mu+2v_p(F_R))\).
If the two slot valuations are \(w_1,w_2\le0\), then
\[
 v_p(V)\ge-\max(w_1,w_2).
\]
When at least one is negative the norm term dominates the denominator.
When both are zero, both slots are 1 modulo \(p\); denominator and
trace are 3 and 2 modulo \(p\), respectively.
The BB square-denominator condition forces
\(v_p(t)<-\mu/2\), hence \(\max(w_1,w_2)>-\mu/2\).
In a passing slot each of the two reciprocal abscissae has
valuation \(>\mu/4\). Both points are formal.
Since the reference has only one formal slot, this is the slot
of \(P\), not the conjugate slot.

In particular every simple denominator prime of \(P\) outside \(S'\)
is also a denominator prime of \(Q\), with the same prime ideal of \(K\).
Let \(\alpha=h+\omega,\ \beta=j+n\omega\), and choose an Eisenstein
gcd \(\gamma\). The Euclidean ring gives a Bezout identity; its fixed
endomorphism combination sends the two formal points to \([\gamma]G\),
which is formal at all those places. All CM endomorphisms are integral
on the good formal subgroup. The denominator ideal square root of
\([\gamma]G\) therefore has logarithmic norm at least the mass in §2,
up to the fixed excluded primes. It has logarithmic norm at most
\(h(x([\gamma]G))\le2q N(\gamma)+O(1)\).
If \(\alpha\nmid\beta\), the nonunit \(\alpha/\gamma\) has norm
at least 3. Consequently the comparison leaves the positive margin
\[
 2q N(\alpha)\left({89\over101}-{1\over3}\right)
   ={332\over303}q N(\alpha).
\]
Choose a single integer cutoff \(h_0\) so large that this exceeds
the fixed additive errors for \(|h|>h_0\). This proves exact
divisibility for every rational witness, independently of \(\beta\).
Explicit relative abc and fixed-curve effective height constants
make the cutoff computable; its numerical value is not evaluated.

## 5. Completeness for every divisible pair

Fix \(|h|>h_0\), \(\beta=\alpha\delta\) with
\(\delta\in\mathbb Z[\omega]\), and use a prepared coefficient
from §3. Every negative odd valuation of \(c\) is outside the fixed
exceptions and arises from a single formal slot of \(P\), of odd depth
\(d\), with \(v_p(c)=-3d\).
Since \(Q=[\delta]P\), the depth of \(Q\) there is at least \(d\).
Both reciprocal abscissae have valuation at least \(2d\).
The factors of \(W\) are units congruent to 1 in that slot.
At the other slot the valuation is nonpositive, so the trace ratio
\(V\) is a unit (if both are units use 2/3 modulo \(p\)).
Therefore \(v_p(t)=-3d\) and \(v_p(e)=3d>0\).

At all primes with \(v_p(c)\) even the scalar \(e\) has even valuation.
At every odd prime with \(v_p(c)>0\) odd, the same factor valuation
rule gives \(v_p(V)\ge0\); this holds also at the inert coefficient
primes, where \(v_p(\operatorname{Nm}W)=2v_{\mathfrak p}(W)\).
The unit case gives denominator 3 modulo \(p\); 3 was prepared
separately. Hence \(t\) is a unit there.
At 2, \(v_2(2c)\) is odd, and \(K_2/\mathbb Q_2\) is unramified.
The factors have nonpositive valuation. If \(W\) is a pole,
the norm term dominates the denominator and the trace has valuation
at least that of \(W\). If \(W\) is a unit, the norm is odd, so
\(2+\operatorname{Nm}W\) is odd. In both cases \(v_2(V)\ge0\).
Thus \(v_2(e)=v_2(c)\ge8\) and \(e\in7\mathbb Q_2^{\times2}\).

The scalar is positive and less than 1, has square reduced denominator,
and is in the required deep dyadic class. BB supplies rational
\(v,w,Z_{\rm BB}\) **for every divisible source pair**, with no
further choice of a prime progression or a rank-jump conjecture.

## 6. Six ordinary coordinates: clearing on the abscissa projection

Use ordinary abscissae \(a,b,d\) of \(H,U,A\), the two free pole
parameters \(v,w\), and one finite-character selector \(Y\).
The three ordinates \(\eta,\theta,\xi\) are monic quadratic roots
with radicands \(a^3-4,b^3-4,d^3-4\), respectively; assign them
weight 2. All base coordinates have weight 1.

Over \(K\) put
\[
 \Delta_P=2\omega-a,\quad L_P=2-\eta,\quad
 C_P=L_P^2-(a+2\omega)\Delta_P^2,\quad
 B_P=L_P(a\Delta_P^2-C_P)-\eta\Delta_P^3 .
\]
Then \(x(P)=C_P/\Delta_P^2,\ y(P)=B_P/\Delta_P^3\).
For \(Q\) take \(\Delta_Q=\omega d-b,\ L_Q=\xi-\theta\),
\(C_Q=L_Q^2-(b+\omega d)\Delta_Q^2\).
Define rational polynomials \(C=\lambda\operatorname{Nm}(B_P)\),
\(D_0=\operatorname{Nm}(\Delta_P)^3\) (the subscript distinguishes
this denominator from the fixed point \(D\)).
Weights are at most 12 and 6 respectively.
With
\[
 N_W=(D_0 C_P^2+2C\Delta_P^4)(D_0 C_Q^2+2C\Delta_Q^4),
 \quad L_W=D_0^2 C_P^2C_Q^2,
\]
the two weights are at most 32 and 28.
Let \(K_W=2\operatorname{Nm}(L_W)+\operatorname{Nm}(N_W)\),
\(T_W=\operatorname{Tr}(N_W\overline{L_W})\).
Their weights are at most 64 and 60.
Set \(A_e=CD_0 K_W^2,\ B_e=(D_0K_W+CT_W)^2\); then \(e=A_e/B_e\)
and their weights are at most 146 and 144.
The terminal monic equation is
\[
 Z^2=R=B_e(B_e-A_e)(B_e^2v^4-A_e^2)(B_e^2w^4-A_e^2),
\]
with \(Z=B_e^3Z_{\rm BB}\) and weight at most 874 for \(R\).
All norm and trace expressions expand over \(\mathbb Q\), using
\(\omega^2=-1-\omega\); \(\omega\) is not a rational existential coordinate.

Assign \(Z\) weight \(M=437\). The finite algebra has rank 16.
Use the scalar guard
\[
 g_0=(a^3-4)(b^3-4)(d^3-4)
 \prod_{k=1}^{h_0}(a-x([k]G))\operatorname{Nm}_8(R)
\]
of degree at most \(9+h_0+16M\), where \(\operatorname{Nm}_8\)
is the norm in the three-ordinate algebra.
All group denominators are nonzero at every choice of rational
ordinate signs, and \(0<e<1\) on every such sign branch.

For completeness, the terminal norm guard can be attained even if
the other sign branches have different scalar squareclasses.
There are only finitely many forbidden values of \(v,w\)
(the fourth roots of the squares of the finitely many scalars).
The proof of BB Lemma 2.2 supplies witnesses avoiding them:
if \(1-e\) is square take \(v=w\) arbitrary outside the finite set.
Otherwise their Theorem 2.3 supplies two positive-rank congruent-number
curves and rational points of prescribed abscissa squareclass and
nonzero ordinate. Translate each independently by twice multiples
of a nontorsion rational point. The abscissa squareclass is unchanged
by the 2-descent homomorphism, and infinitely many abscissae are
obtained. The BB formula \(v^2=e(x+D')/(x-D')\), with fixed nonzero
twist parameter \(D'\), is nonconstant in \(x\).
The two independently varied parameters thus avoid every finite set,
and their quartic squareclasses still give the same BB product square.
This uses the positive-rank assertion of the cited theorem, not
density inferred merely from existence of one point.

Take \(\Omega_l=\eta+l\theta+l^2\xi+l^3 Z\), \(1\le l\le361\).
The 16 geometric characters on the guard are distinct, and each
pair forbids at most three \(l\)'s. Use the same power-basis
determinant \(\Delta_l\) and selector factor
\(\det(g_0\Delta_l(YI-M_l)-I)\) as in the
[intrinsic quotient jet](../intrinsic_quotient_jet_20261210/README.md).
The product over all \(l\) and the 64 coefficient branches recognizes
exactly the guarded abscissa triples for which some choices of ordinate
signs give \(\alpha\mid\beta\). It is not by itself a signed encoding. The guard enforces \(|h|>h_0\);
no small-index or zero-label completion is included.
The selector is the sixth ordinary coordinate, and all other
intermediate quantities are cleared polynomials or finite roots.
The same telescoping weighted-basis argument bounds total degree by
\[
 361\cdot64\cdot16\,\big(h_0+9+137\cdot437\big).
\]
This deliberately coarse degree includes the guard and all branches.
It is not a literal-definition record.

Finally \(\mathbb Z[\omega]/(h+\omega)\cong
\mathbb Z/(h^2-h+1)\), by substituting \(\omega=-h\).
This proves the claimed exact congruence. It is not equality:
for fixed \(h,n\) all \(j=hn+k(h^2-h+1)\), with \(j\ne0\),
are accepted. Thus it cannot be substituted for an integer
multiplication relation without an independent growth bound
or another index constraint. The construction provides a new
small-carrier modular relation, not the missing literal input bridge.


## 7. Exact signed encoding with six ordinary coordinates

The [localized trace selector](../../pole_parameters/localized_trace_selector_20261210/README.md)
removes the sign ambiguity without increasing width. Use the three
ordinary slopes \(u_H,u_U,u_A=y/x\), and adjoin the monic cubics
\(a^3-u_H^2a^2-4=0,\ b^3-u_U^2b^2-4=0,\ d^3-u_A^2d^2-4=0\).
Substitute the ordinates \(\eta=u_Ha,\theta=u_Ub,\xi=u_Ad\).
Each real slope determines exactly one real root of its cubic and
hence at most one rational signed point. The clearing formulas in §6
remain valid. Abscissa weight 2 and ordinate weight 3 are handled
by doubling the earlier weight bounds, so \(R\) has weight at most
1748 and the terminal root weight is \(M'=874\).
The three cubics and terminal quadratic make a free algebra of rank 54.
The only required guard as an algebra element is
\(\prod_{k=1}^{h_0}(a-x([k]G))\), of weight at most \(2h_0\).
All denominators are nonzero at rational characters, by §1 and
the real gate bound. The localized selector admits zero radicands
at other characters and repeated roots, and so the special
parameter-avoidance argument in §6 is no longer needed.
Its degree ledger with \(D=54,\ s=4,\ G_0=2h_0,\ W_g=874,\ W_b=886\),
multiplied by 64 menu members, bounds the integer polynomial.
The six ordinary coordinates \(u_H,u_U,u_A,v,w,Y\) thus recognize
the exact signed modular relation for nonzero labels above the cutoff.
The free pole parameters are still both retained; their rational
existence is fully proved, but neither a one-parameter replacement
nor exact ordinary input linkage follows.
