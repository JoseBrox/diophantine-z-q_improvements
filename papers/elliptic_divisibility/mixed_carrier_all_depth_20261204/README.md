# Mixed-carrier compression of the clipped all-depth charge (4 December 2026)

## Result and scope

The [clipped all-depth charge](../clipped_all_depth_20261203/README.md)
uses a quadratic-field source point and growth point and three rational
integer-membership conditions. In the two-scale mixed-class construction,
move the growth points **and the scalar reference** to the rational
elliptic curve

\[
 E_r:y^2=x^3-2x,\qquad P_r=2(2,2)=(9/4,-21/8).
\]

This reduces the mixed-domain count from 17 to **16**, including the CRT
coefficient and the original finite-algebra selector, and reduces the
number of required rational integer-membership conditions from three to
**two**. The two conditions are not compiled into two ordinary rational
witnesses here. A certificate costing at most two additional ordinary
rational coordinates, with the same completeness, would now give 18
total variables; three would give 19. These are targets, not new
rational defining-polynomial records.

The proof uses the retained two-scale mixed-class arithmetic inputs of
[the 18/20-variable OM source](../mixed_pole_odd_mass_20261125/README.md),
except that its OM assumption and amplifier are deleted. The rational
carrier has the known group
\(E_r(\mathbb Q)=\mathbb Z(2,2)\oplus\langle(0,0)\rangle\)
([LMFDB 256.b1](https://www.lmfdb.org/EllipticCurve/Q/256/b/1),
also used in [v82](../prepared_eds_divisibility_20261120_v82.tex)).
The square-abscissa chart is exactly the nonidentity doubled subgroup:
write \(x=g^2,y=g\eta,\eta^2=g^4-2,g\ne0\). It costs one ordinary
rational coordinate and one finite root. The two-descent map has values
2 and -2 on the generator and torsion point, so its kernel is precisely
\(\mathbb ZP_r\). The rational carrier does not introduce a mass conjecture.
The mixed trace-height estimate below is ineffective, as is the sufficient
fixed coefficient of the two-scale route. No effective three-scale
specialization or numerical determinant degree is claimed.

## 1. Mixed-carrier aggregate height

Keep the original quadratic carrier
\[
 K=\mathbb Q(\sqrt2),\quad d=3-\sqrt2,\quad
 E:y^2=x^3-d^2x,\quad P=2(1+\sqrt2,2\sqrt2).
\]
Write \(N=[n]P\), and on the rational carrier use
\(Q=[c]P_r\), \(T=[j]P_r\), with all three indices nonzero.
The appropriate positive aggregate is
\[
 V=\operatorname{Tr}_{K/\mathbb Q}x(N)+x(Q)+x(T),\qquad
 B=\max(1,|n|,|c|,|j|).
\]
We claim the uniform estimate
\[
 B^2\ll1+h(V). \tag{1}
\]

Here is the check of the new height input. Over an algebraic extension,
identify the three curves \(E,E^\sigma,E_r\) with
\(E_*:Y^2=X^3-X\), using the scale parameters
\(d,d'=3+\sqrt2,d_r=\sqrt2\), respectively:
\((x,y)\mapsto(x/d_i,y/(d_i\sqrt{d_i}))\).
Their three squareclasses are independent in \(K(i)^\times/K(i)^{\times2}\).
Indeed, d and d' are totally positive, each has norm 7, and their product
is 7, which is not a square in K. A square in K(i) lying in K is either
a square or the negative of a square in K, as seen by writing its square
root as a+ib. Thus the two positive classes are independent. Every product
of sqrt(2) with powers of d and d' has opposite signs at the two real
embeddings of K, so cannot be a square in K(i). This gives independence
of all three classes.

After adjoining their three square roots to K(i), the independent sign
changes fix the endomorphism ring \(\mathbb Z[i]\) of \(E_*\). Each changes
the sign of exactly one of the three images of the fixed generators.
Applying a sign change and subtracting from any endomorphism relation
modulo torsion proves that its corresponding coefficient is zero.
All three generators are nontorsion. They are consequently pairwise
independent over the endomorphism ring, modulo torsion.

Now apply the several-block sum theorem and its linear height corollary
in [v9](../../trace_heights/aggregate_trace_height_20261108_v9.tex),
which use Von Buhren's family height theorem. The aggregate on \(E_*^4\)
is the sum of three blocks: one coordinate scaled by d, one scaled by d',
and the sum of two coordinates scaled by sqrt(2). Within each block the
weights are positive rational numbers. The just-checked independence
hypotheses exclude any positive-dimensional abelian translate contained
in an aggregate fiber through the indicated cyclic tuple. The v9 linear
height estimate therefore bounds the sum of the four canonical heights
by a fixed multiple of \(1+h(V)\). Pointed isomorphisms preserve canonical
height, so (1) follows. This is the general-route, ineffective height
bound, **not** the effective same-cyclic-group estimate of v63. No
new uniform bound for sums on arbitrary collections of curves is assumed.

## 2. Two integer tests and a localized denominator budget

Use the rational growth points from Section 1. Put
\[
 S=x(Q)^2,\quad Y=x(T),\quad b\in\mathbb Q,\qquad
 \alpha=\frac{S^2}{S+Y},\quad \gamma=\frac{SY}{S+Y},\quad
 A=\alpha-b\gamma=S-(b+1)\gamma .
\]
Since the nonidentity doubled points have positive abscissas,
all divisions are defined. The proposed mixed-domain certificate is simply
\[
                       b,A\in\mathbb Z. \tag{I_r}
\]
There is only one ordinary coefficient b; A is computed, not a new
coordinate. It suffices to certify their denominators at source primes.

For clarity let \(B_c\) be the reduced denominator of the square root
of \(x([c]P_r)\) and \(a_p=v_p(B_c)\); this notation is an arithmetic
invariant and is not an ordinary coordinate. Write \(t_p\) for the
corresponding depth of T. On the good odd primes the same formal
logarithm identity as in the original all-depth tradeoff holds whenever
both points are formal. At a prime with a_p>0 and t_p<2a_p,
\(s=v_p(S)=-4a_p<y=v_p(Y)\). If \(v_p(b)\le s-y\), the denominator
of b charges at least y-s; otherwise \(v_p(A)=s\). This proves
\[
 2\max(0,2a_p-t_p)\le\max(0,-v_p(b),-v_p(A)). \tag{2}
\]
The calculation includes b=0 or A=0. It is just the original clipped
valuation argument with one rational slot rather than two.

Fix a finite set of excluded primes \(\mathcal S\) containing 2. Let
\[
 L_c(b,A)=\sum_{\substack{p\notin\mathcal S\\a_p>0}}
             \max(0,-v_p(b),-v_p(A))\log p.
\]
For every nonzero c,j, the proof of the
[full-depth tradeoff](../all_depth_growth_tradeoff_20261125/README.md)
on this rational curve gives
\[
 \boxed{\log|j|+\tfrac12 L_c(b,A)\ge
       q_r c^2-o(c^2),\qquad q_r=\widehat h(P_r)>0.} \tag{3}
\]
Indeed a_p is at most v_p(j)+max(0,2a_p-t_p), and the full denominator
mass away from the fixed set is \(q_r c^2-o(c^2)\) by the same full
height asymptotic (Siegel's theorem in height form). The error depends
only on the fixed carrier, generator and excluded set, not j or b.

In particular (I_r) implies the desired all-depth growth. A useful
relaxation is that it is enough to bound **just the localized denominator
mass** by
\[
 L_c(b,A)\le (2q_r-\delta)c^2 \tag{4}
\]
for some fixed \(0<\delta<2q_r\), once c is sufficiently large.
The previously requested bound o(c²) is stronger than needed, and no
bound on the height or denominator at foreign primes is needed for
soundness. Equation (4) would give \(\log|j|\ge\delta c^2/2-o(c^2)\).
Neither (4) nor (I_r) has been certified by an inexpensive rational
polynomial predicate here.

Completeness of the mixed-domain certificate is exact. Fix Q, take T
sufficiently deep at every prime in the finite support of B_c so that
\(v_p(Y)\le2v_p(S)\) and \(v_p(Y)<v_p(S)\). Then alpha is integral
there; choose integral b divisible by p^{-v_p(S)} to make A integral
there as well. At every other prime S is integral. At the finitely many
remaining poles of gamma choose b congruent to -1 modulo the requisite
prime powers. CRT gives an integer b satisfying both demands. No new
pole appears at a foreign prime. The choice of T can be cofinal in a
single index progression, and additional finite open conditions can be
retained. In particular all these preparations can be performed before
the comparison scale and contact primes are fixed.

## 3. Transfer to the shared mixed comparison poles

Use precisely the two-scale source and notation of
[mixed_pole_odd_mass_20261125](../mixed_pole_odd_mass_20261125/README.md),
including its fixed input substitution, beta, tau, rho, contact lists,
marker menus, mixed-class predicate, and fixed exponent progression
\(L\equiv3\pmod{171033184}\). Keep the three quadratic-field points
\(N=[n]P,H=[h]P,U=[u]P\). Delete its old S,T point roles and its
separate odd-mass amplifier. Use the three rational point charts
\(Q=[c]P_r,T=[j]P_r,H_r=[h_r]P_r\). The rational scalar reference H_r
is independent of H. Set \(\alpha_0=1\),
\[ \alpha_1=1+\rho\psi(V)^2,\qquad\psi(v)=\frac{v}{1+7v^2},\]
with V of Section 1. The source seven-integral rechart still gives
\(\alpha_1\equiv1\pmod{49}\) on canonical integer data. Retain the six
ordinary K-valued comparison tests of the parent (with N in place of its
root A). Replace only the six scalar component tests by the **three**
rational tests
\[
 f(H_r),\quad f(Q),\quad z_r(Q)/z_r(H_r),\qquad
 f(W)=1/x(W),\quad z_r(W)=-x(W)/y(W),
\]
of tags \(1,1,k\), respectively, with fixed k>=3. They enter the same
physical product formula in the parent, with the same rational clipping
\(G_{i,l}=R_i^{\kappa_l}R_i S_l/(1+R_i S_l)\) for each scalar test S_l.
All divisions and the same applicable source guards are retained.
No integral index is treated as an ordinary rational variable.

### Soundness of the unchanged comparison circuit

At an odd valuation \(\mu=v_p(\rho)\) outside the fixed exceptions
(including the separately retained forced prime 67), the parent's
scalar-unit argument provides an R_i which is a unit. The pole exclusion
forces \(\mu>0\), and the inverse trace product has valuation less than
\(\mu/2\) in at least one slot. Every factor's inverse has nonnegative
valuation, since its nonconstant term has odd valuation if nonzero.
Consequently a scalar factor of tag kappa satisfies
\[
 2v_p(G_{i,l})>(2\kappa_l-3/2)\mu .
\]
Since R_i is a unit, positive v(G) is equivalent to positive v(S_l),
and the valuations agree. The two reciprocal tests put Q,H_r in the
formal subgroup of the rational curve. The ratio's valuation is exactly
\(v_p(c)-v_p(h_r)\), by its isometric logarithm. In particular
\(v_p(c)>(k-3/4)\mu\). The rational curve is good at every odd prime;
this argument uses no two-slot property for its scalar points.
The original required scalar divisibilities follow, including the forced
67 contribution. With the parent's notation for the reduced radicals,
\[
 67^{(k-1)L+1}M_\beta^k\mid c,\qquad M_i\mid Nc\quad
 \text{if }N=\operatorname{num}(\tau-n)\ne0.
\]
In the second formula N denotes the discrepancy numerator, not the
root point in Section 1. Indeed, odd scalar primes supply p|c as before;
at the remaining ordinary contact primes the six K-valued tests and their
local successful-slot comparison proof are exactly those of the parent.
No change to the original two-slot extraction of n is made.

The parent's modular height estimates and (1), together with
\(4h(V)\le h(\alpha_1)+h(\rho)+O(1)\) and
\(h(\alpha_1)\le h(t_0)+h(t_1)\), give
\[
 h(\beta)\ll |c|^{7/(3k)},\qquad
 B^2\ll |Nc|^{7/6}+|c|^{7/(3k)}+\log|c|+1\quad(N\ne0).
\]
Here the bound on h(rho) and the forced prime at 67 absorb the fixed
coefficient term exactly as in the parent. Constants do not depend on L,
inputs or varying indices. Since B>=|c| and
\(|Nc|\le 2(B+1)|c|\exp(h(\beta)+O(1))\), absorption of the lower
terms and logarithms yield
\[
                   \log B\ll 1+|c|^{7/(3k)}+\log|c|\quad(N\ne0).
\]
This contradicts (3) under (I_r), or under the weaker uniform (4), for
sufficiently large |c| already with k=3. Increasing fixed L in its
progression forces every c beyond the threshold. Thus N=0, and the
unchanged integrality-reflecting input substitution proves the input
integral. There is no WM or OM invocation.

### Ordered integer completeness

Fix an integer input, n=tau and rho. Choose H_r sufficiently deep at the
finite scalar support and the fixed preparation primes, and near the
identity at the real place. Choose Q still deeper there relative to H_r,
so the three rational scalar tests have the same arbitrarily small values
required by the parent's scalar preparation. Such choices exist by the
compact local groups, formal multiplication and recurrence of integer
multiples at the real place. The scalar points and all three scalar tests
are now **fixed**, rather than being moved after selecting ordinary
comparison primes. Choose T deep at all denominator primes of Q and
choose b by the exact CRT of Section 2; retain all fixed-place conditions.
The aggregate V and both scales are now fixed.

Retain the parent's K-reference preparation independently, with
U=[n]H in the final witnesses. At the scalar-support and fixed preparation
primes choose the ordinary slope polar deeply enough that R_i tends to
1 and the ordinary normalized field tests tend to zero; the already
fixed scalar tests are small enough for the scalar factors. This is the
same finite-place preparation as in the parent, with no restriction
linking H_r to H. In applying its fixed-length prime supplier include
the numerator and denominator supports of the three fixed nonzero
rational scalar tests in the finite avoidance (away from the already
separately handled preparation primes). This is permitted by that
supplier. At each newly selected contact prime R_i has depth one and
rho is a unit. The new scalar tests are units there. Thus
\(R_i S_l/(1+R_i S_l)\) has depth one, the scalar factor's nonconstant
term has valuation 3, and the entire scalar part passes in both slots.
This replaces the previous need to arrange extra p-divisibility of the
moving K-reference index for the scalar tests. The six ordinary field
tests still pass in the designated slot by the original simultaneous
reference CRT. All local neighborhood and real limits required for the
mixed-class preparation are preserved. In particular the 7-adic shifted
position differences, the ten-prime squareclass factorizations, foreign
prime parity, the 113/233 marker menus and the simultaneous rank-one
realization are unchanged. The two physical mixed comparison poles have
actual rational realizations under the parent's retained criterion.
The two integer-membership conditions are unaffected by any subsequent
choice of slope, H,U or pole witnesses. This is a complete **mixed-domain**
witness proof, conditional on the retained arithmetic premises and with
(I_r) tested as integer membership. It is not a rational implementation
of the latter conditions.

### Census and remaining cost

| Component | Ordinary coordinates |
|:--|--:|
| External input | 1 |
| Three quadratic-carrier point charts N,H,U | 6 |
| Three rational-carrier charts Q,T,H_r | 3 |
| Slope | 1 |
| Existing simultaneous mixed poles | 3 |
| CRT coefficient b | 1 |
| Finite-algebra selector | 1 |
| Base total | **16** |

Before a denominator certificate is added the finite point and pole
algebra has rank at most \(4^3 2^3 2^3=4096\) per fixed branch. Guarded
root rescalings, finite menus and selector are those of the parent.
The rational carrier saves two components for its two growth points,
but requires its own reference of width one, so the net saving is one,
not two. If a certificate for (I_r), or a sufficient weaker budget,
costs J ordinary coordinates beyond the retained selector and has the
required ordered completeness, the total is **16+J**. The goal J<=2
would give 18 variables; even J=3 would give 19. No proof of either
budget is supplied by the point compression. A cheap implementation
would need to share the existing comparison poles while controlling
localized denominators, rather than total heights of b and A.

## 4. A global obstruction to one-norm packing, even with square denominators

An attractive way to try to merge the two integer tests is
\[
                         b^2+A^2\in\mathbb Z . \tag{N}
\]
At an odd prime p=3 mod 4 this implies b and A are both p-integral:
when their valuations are equal and negative, the leading square units
cannot cancel, and unequal valuations have a unique minimum. At 2 the
same holds because the sum of two odd unit squares has valuation one,
so two equal negative depths still give a negative valuation. Thus (N)
does detect every deficit at these nonsplit primes, including even depths.

But the following is an actual global failure of (N) as an all-depth
certificate, even if it is supplemented with the requirement that both
b and A have square reduced denominators.

**Theorem.** For every nonzero c fix any subset P_split of the primes
p=1 mod 4 dividing B_c. There are an actual cyclic growth point T=[j]P_r
and rational b with
\[
 t_p=a_p\ (p\in P_{\rm split}),\qquad
 t_p\ge4a_p\ (p\mid B_c,\ p\notin P_{\rm split}),
\]
\[
 b^2+A^2\in\mathbb Z,\qquad
 \operatorname{den}(b)=\operatorname{den}(A)
     =\prod_{p\in P_{\rm split}}p^{2a_p}.
\]
In fact take \(j=c\prod_{p\mid B_c,\ p\notin P_{\rm split}}p^{3a_p}\).
At every source prime Q is formal, and the depth of [m]Q grows by
v_p(m). For p odd this is the usual isometric formal logarithm. At 2 it
also holds here: the integral short Weierstrass equation has a formal
logarithm with odd powers and odd denominators (v63, formal-expansion
lemma); it is an isometry at depth at least one. P_r has z=6/7 and
formal depth one at 2. Thus the displayed j has precisely the desired
depths, and no prime in P_split is deepened.

For a hidden p in P_split put a=a_p and m=2a. Then \(v_p(S)=-2m\),
\(v_p(Y)=-m\), so \(v_p(\alpha)=-2m\), \(v_p(\gamma)=-m\).
Choose an integer \(\lambda_p\) with \(1+\lambda_p^2\equiv0\pmod{p^{2m}}\)
by Hensel. The rational center
\[
 b_p=\frac{\alpha}{\gamma+\lambda_p},\qquad A_p=\lambda_p b_p
\]
has both valuations -m and satisfies \(v_p(b_p^2+A_p^2)\ge0\).
If \(v_p(b-b_p)\ge2m\), the difference
\[
 b^2+A^2-(b_p^2+A_p^2)
 =2(b_p-A_p\gamma)(b-b_p)+(1+\gamma^2)(b-b_p)^2
\]
is integral at p; both pole depths remain m. Let
\(D=\prod_{p\in P_{\rm split}}p^{2a_p}\) and write b=N/D. At these
hidden primes impose \(N\equiv Db_p\pmod{p^{3m}}\), where the rational
right-hand side is p-integral. At the other source primes impose
\(N\equiv0\pmod{p^{4a_p}}\). At every foreign pole of gamma impose
\(N\equiv-D\) modulo the requisite power. The moduli are pairwise coprime
(the foreign powers can be combined into one composite modulus).
CRT supplies N. At the nonhidden and foreign primes both b,A are
integral by the clipped-completeness proof, while at the hidden primes
(N) holds by the last calculation. This proves the claimed integer norm
and the exact square denominators. There are infinitely many such b for
each fixed prepared Q,T by adding multiples of the combined modulus to N.

In particular choose all split denominator primes to be hidden. Writing
\(M_{-}(c)=\sum_{p\mid B_c,\ p=2\ {\rm or}\ p\equiv3\ (4)}a_p\log p\),
the norm condition forces \(\log|j|\ge M_{-}(c)\) by the formal-logarithm
identity, whereas the constructed witnesses have
\[
                   \log|j|=\log|c|+3M_{-}(c).
\]
Thus a single norm condition reduces the growth problem to denominator
mass on the nonsplit support, even when both reduced denominators are
required to be squares. No positive-power lower bound for that support
is proved here. This does not disprove such a mass bound, nor give a
counterexample to the full input-definition circuit. It proves that
one-norm packing plus mere negative-odd-valuation exclusions cannot
provide the desired **per-prime** all-depth implication. This is more
than a synthetic valuation profile: the growth points are actual
multiples of the fixed rational generator, and all the norm and
square-denominator conditions hold globally. It does not assert that
arbitrary shared BB/mixed-class equations with additional constraints
are solvable on those tuples.

A small actual local fixture is Q=T=[5]P_r at p=5. The square-root
denominator has depth two there. The exact Hensel construction gives
b,A of valuation -4 with integral norm at p=5, while the growth depth
is two rather than the required four. The globally realizable theorem
uses the other-prime preparation; it is not inferred from this fixture.

## 5. Restriction on eliminating the CRT coefficient by finite choices

For the rational carrier, cofinal exact (I_r) cannot be realized by
replacing b with only a fixed finite collection of algebraic root
choices over T, at a fixed Q with S nonintegral. This is a separate
scope restriction, not a lower bound for general rational predicates.

Indeed, normalize and complete any nonconstant curve component finite
over the T-curve; its genus is at least one by Riemann--Hurwitz. If b
is nonconstant on this component, Siegel's theorem applied to the open
curve obtained by removing the poles of b gives only finitely many
rational points with b integral. (A nonconstant map to the affine line
is finite after deleting its poles, so integral values are integral
points on a fixed affine model outside finitely many primes.) If b is
constant, the function A=S-(b+1)gamma is nonconstant except at b=-1.
The same Siegel argument applies to A. At b=-1, A=S is not integral.
Constant components over T contribute only finitely many T. Thus no
finite menu of such curves can furnish cofinal exact integral witnesses
at fixed Q. The full denominator asymptotic ensures S is nonintegral
for all sufficiently large |c|. The argument also allows extra scalar
parameters whose heights are bounded for this fixed Q: by Northcott
there are finitely many parameter tuples and one applies the same
argument after fixing them. This is a concrete restriction on absorbing
b into finite stages or bounded charges. Free moving comparison slopes
and genuinely higher-dimensional coupled covers are not covered by it.

## 6. Reproduction and status

Run `python -B check.py` in this directory. The standard-library checker
verifies 27,500 exact local denominator and anisotropic-norm inequalities,
80 complete rational global CRT norm-packing constructions with selected
split-prime deficits, 40 exact actual cyclic formal-depth identities,
the p=5 actual point fixture, and the coordinate census. The global
cyclic-point theorem follows from the uniform formal-logarithm and CRT
argument, not from generating the enormous global T coordinates in the
checker. No new rational defining-polynomial count or proof of a mass
conjecture is asserted. The remaining work is a complete shared
rational certificate of (4) or (I_r), using at most two additional
ordinary rational witnesses beyond the retained encoder.
