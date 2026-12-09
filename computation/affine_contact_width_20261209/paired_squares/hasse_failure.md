# An everywhere locally soluble paired-square fiber with no rational point

Take \(b=112/1521=7(4/39)^2\) in the paired-square test
\[
 Y^2=1+b(s^2-1),\qquad Z^2=1+b(s^2-4).
\]
Then \(0<b<1/4\), its reduced denominator is \(39^2\), its dyadic valuation is four, and its dyadic unit squareclass is seven. The curve has a point over every completion of \(\mathbf Q\), but no rational point. This is a counterexample to the assertion that these class-seven preparations together with everywhere-local solubility suffice. This scalar does not meet the stronger sufficient preparation \(v_p(b)>0\) for all odd \(p\le37\); no assertion is made that it occurs for an actual source integer.

## Local points

At the real place and at two, \(s=0\) works by positivity and the dyadic congruence modulo eight, respectively. At seven the same choice gives two units congruent to one. At three, \(b\) is a square in \(\mathbf Q_3\) because its squareclass is seven; take \(s\) of sufficiently negative valuation so that each right side is \(bs^2\) times a unit congruent to one. For the other odd primes up to 37 the following triples are nonsingular solutions modulo \(p\), in coordinates \((s,39Y,39Z)\):

| \(p\) | 5 | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 |
|---|---|---|---|---|---|---|---|---|---|
| Triple | (1,4,0) | (2,8,6) | (3,8,12) | (0,10,11) | (1,18,11) | (1,16,14) | (1,19,24) | (0,18,22) | (1,35,36) |

Use the two equations with right sides \(39^2+112(s^2-i)\), \(i=1,4\). At least one of the Jacobian minors \(4(39Y)(39Z),448s(39Y),448s(39Z)\) is nonzero in each row. Smooth lifting applies even at five, where the residual second ordinate vanishes. It may be varied in its residue class there to give a nonzero lifted ordinate. The scaled chart lifts at 13 as well.

Above 37, \(b\) always has valuation zero. If its residue is \(1\) or \(1/4\), it is a local square, and the sufficiently negative \(s\) argument works. Otherwise the two branch quadratics are separable with distinct roots and disjoint branch sets. Their smooth projective double-square cover has genus one over the residue field and at least \(p+1-2\sqrt p>20\) points. At most 20 lie above the four roots and infinity. An affine point with nonzero ordinates lifts. At infinity in the projective curve over \(\mathbf Q\), a point would give \(\sqrt b\in\mathbf Q\), impossible.

## Rational map to a rank-zero elliptic curve

Set \(A=7(39^2-112)=9863\), \(B=7(39^2-448)=7511\). Any affine rational solution gives
\[
 x=(28s)^2,\quad x+A=7\cdot39^2Y^2,\quad x+B=7\cdot39^2Z^2.
\]
Thus \((x,28\cdot7\cdot39^2sYZ)\) belongs to \(E:y^2=x(x+A)(x+B)\). Since \(x\ge0\), the only possible point of order two has \(x=0\). This would give \(s=0\) and \(39^2Y^2=1409\), impossible since \(37^2<1409<38^2\). The other two roots \(-A,-B\) are negative. The affine map gives no point at infinity. It remains to certify \(E(\mathbf Q)=E[2](\mathbf Q)\).

The discriminant in the displayed model is \(16 A^2B^2(A-B)^2\). Here \(A=7\cdot1409,\ B=7\cdot29\cdot37,\ A-B=2^4\cdot3\cdot7^2\). At two translate to \(x'=x+A\) and set \(x'=4X,\ y=8Y+4X\). The resulting integral model has \(a_1=1,\ a_2=(-2A+B-1)/4,\ a_4=A(A-B)/16\), \(a_3=a_6=0\), and odd discriminant. At each of \(3,29,37,1409\) exactly two of the three roots coincide modulo the prime, so the reduction is multiplicative and the conductor exponent is one. At seven, \(E\) is the ramified quadratic twist by seven of \(y^2=x(x+1409)(x+1073)\), which has multiplicative reduction. The local representation is a Steinberg representation twisted by a tamely ramified quadratic character; its inertial invariants vanish and its Swan conductor is zero. Hence the conductor exponent is two. All remaining primes have good reduction. Consequently
\[
 N=3\cdot7^2\cdot29\cdot37\cdot1409=222242979.
\]
The multiplicative Euler coefficients are \(1,-1,1,-1\) in the displayed order, by direct finite-field point counting (the local signs are their negatives). The additive potentially multiplicative root number at seven is \(({-1}/7)=-1\), canceling the sign at infinity. The global sign is positive. See [the published local root-number classification, Theorem 2.3 of *Root numbers and parity phenomena*](https://doi.org/10.1112/blms.12931) for the local classification.

## Exact central-value enclosure

Modularity of elliptic curves over \(\mathbf Q\) and the sign-positive functional equation give
\[
 L(E,1)=2\sum_{n\ge1}\frac{a_n}{n}\exp(-2\pi n/\sqrt N).
\]
This is the formula in [Cohen, §7.5.3, as documented in Sage's L-series reference](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/lseries_ell.html). The verifier `python check_kummer_fiber.py` computes all \(a_p\) for primes \(p\le30000\) by counting residues and uses the Euler-factor recurrences to obtain all required \(a_n\). At the additive prime \(a_7=0\); at the good prime 2 use the integral good model above. Hasse and the Euler factors give \(|a_n|\le d(n)\sqrt n\le2n\). With \(q=\exp(-2\pi/\sqrt N)\), the absolute tail is therefore bounded by \(4q^{30001}/(1-q)\).

All comparisons use integers and fractions. Machin’s formula and the alternating arctangent series enclose \(\pi\); integer square root encloses \(\sqrt N\). Alternating exponential sums of orders eight and nine enclose \(q\). Recursive lower floors and upper ceilings at scale \(10^{23}\) enclose the 30,000 partial terms and geometric tail. The resulting exact rational bounds prove
\[
 2.13<L(E,1)<2.20.
\]
As a separate informal decimal check, increasing to 50,000 terms gives a floating partial sum \(2.16471032385\). The rank conclusion uses the exact enclosure. The [Gross–Zagier–Kolyvagin theorem for elliptic curves over \(\mathbf Q\), Darmon, Theorem 3.22](https://math.mcgill.ca/darmon/pub/Articles/Research/36.NSF-CBMS/chapter.pdf) now gives algebraic rank zero. Finally \(\#E(\mathbf F_5)=4\) and \(\#E(\mathbf F_{11})=12\). The first reduction bounds the prime-to-five torsion by four and the second excludes any five-primary torsion. All three nontrivial rational two-torsion points are visible. This proves \(E(\mathbf Q)=E[2](\mathbf Q)\) and the claimed Hasse failure.
