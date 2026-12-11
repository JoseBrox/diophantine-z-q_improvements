# Two further exclusions for the unequal split cubics

Let the source and target finite branch triples be \(\{-1,0,1\}\) and \(\{0,1,3\}\), in either order. The fourth branch in each case is infinity. In addition to the [genus-zero polynomial and Möbius classifications](README.md), the following hold over \(\mathbb Q\).

1. No rational map of degree two gives a connected genus-zero lift of \(w^2=A(x)B(R(x))\).
2. A polynomial giving a connected genus-one lift has degree at most three. The exclusions of degrees four and five are specific to this unequal pair; the universal bounds for split cubics remain sharp.

## Degree two, with poles allowed

Write \(b\) for the number of odd preimages of the four target branch values and \(\ell\) for their overlap with the four source branches. Genus zero gives \(b=2\ell-2\). Riemann–Hurwitz over the four target values gives \(b\ge4\), so the possibilities are \((b,\ell)=(4,3),(6,4)\).

In the first case \(v^2=B(R(x))\) is a genus-one double cover with four rational branch places: three are given and the fourth is Galois-invariant. With a branch point as origin its natural degree-two map to \(u^2=B(y)\) is a rational isogeny after translation. Its dual would be a quotient of the target elliptic curve with full rational two-torsion. For a curve written \(u^2=y(y^2+\alpha y+\beta)\), the standard quotient by \((0,0)\) has quadratic factor of discriminant \(16\beta\), so full rational two-torsion requires \(\beta\) square. Translate each of the three target roots to zero; the possible \(\beta\)'s are \(-1,2,2\) in the first triple and \(3,-2,6\) in the second, none square.

In the second case precisely one critical value is among the four target values, so the deck involution has a rational fixed point (the unique preimage of that rational critical value). The four given source branches map to three noncritical target values. Place two source branches with common image at \(0,\infty\). Their involution now has the form \(z\mapsto s^2/z\) with \(s\in\mathbb Q^\times\), since it has a rational fixed point. Its quotient coordinate is \(z+s^2/z\); denote the other two source branches by \(a,b\). If they have equal image, \(ab=s^2\), contrary to the fact that their cross-ratio \(a/b\) is nonsquare. Otherwise in the quotient the target branches are \(\infty,\ a+s^2/a,\ b+s^2/b,\ 2s\), after choosing the sign of \(s\). The ratio of differences from \(2s\) is
\[
 \frac{b}{a}\left(\frac{a-s}{b-s}\right)^2.
\]
It must have the squareclass of \(b/a\). But the cross-ratio squareclass sets of the source and target four-point configurations, \(\{-1,2\}\) and \(\{3,-2,6\}\) in some order, are disjoint. This is impossible in either direction.

## Genus one, polynomial degree four

The [polynomial bound](README.md#1-sharp-polynomial-degree-bound) leaves only degrees four and five to exclude. At either degree, equality in its proof forces all finite ramification onto the three target roots, all odd places there to have local degree one, all even places to have local degree two, and all three finite source roots to be odd. In degree four the numbers of double points over the three levels, up to order, are \((1,1,1)\) or \((2,1,0)\).

In the first pattern the three distinct critical points are rational, because over each rational critical value the double point is unique. Normalize them in their real order to \(0,1,1+d\) with \(d>0\). Integrating a constant times \(z(z-1)(z-1-d)\) between successive critical points gives the ratio of the two differences from the middle extremum as \(d^3(d+2)/(2d+1)\). Interchanging outer points replaces \(d\) and this ratio by their reciprocals. The positive possible ratios up to reciprocal are \(2,3,3/2\) from the two target triples. The equation for ratio \(p/q\) is
\[
 qd^4+2qd^3-2pd-p=0 .
\]
The rational-root test in [the exact replay](check_unequal_pair.mjs) excludes all positive rational solutions.

In the second pattern, over the double-double level \(C_0\) the polynomial is \(C_0+k((z-h)^2-a)^2\) with rational \(h,a,k\), \(ak\ne0\). The remaining critical value is \(C_0+ka^2\). A rational point over the third target level \(C_1\) requires \((C_1-C_0)/(ka^2)\) to be square, outside both cross-ratio orbits. The other two levels can supply at most two rational odd lifts in total, not the required three.

## Genus one, polynomial degree five

The double counts are \((2,2,0)\) or \((2,1,1)\). In the first pattern normalize the two unique simple points on the critical fibers to \(-1,1\) and the two critical values to \(-1,1\). These simple points are rational by uniqueness. The polynomial \(R\) satisfies \(R^2-1=(z^2-1)(R')^2/25\) by equality of the full root divisors and the leading terms. Differentiating gives the Chebyshev differential equation \((z^2-1)R''+zR'-25R=0\); comparison of coefficients gives \(R=\pm T_5\).

The map \(T_5\) is injective on \(\mathbb Q\). Write \(z=(u+u^{-1})/2\) with \(u\) in a quadratic extension (possibly trivial), and another input similarly using \(v\). Equal images give \(v=\zeta_5^i u^{\pm1}\). If \(i\ne0\), the compositum of the two extensions would contain the cyclic quartic field \(\mathbb Q(\zeta_5)\), impossible in a multiquadratic field. Thus the endpoints must be two of the three required rational source lifts; the remaining source coordinate normalizes to one of \(0,\pm3\) for the first triple or \(\pm5,\pm1/3,\pm2\) for the second. The target's third level ranges over the opposite list. But \(T_5(0)=0,\ T_5(3)=3363,\ T_5(5)=47525,\ T_5(1/3)=241/243,\ T_5(2)=362\), and \(T_5\) is odd. None yields an opposite-list match.

For \((2,1,1)\), the polynomial is \(C_0+k(x-p)Q(x)^2\) with \(Q\) monic quadratic and \(p\) rational. The two critical points above the other levels are rational by uniqueness. Normalize \(p\) to \(0\) and those critical points to \(1,z\). The derivative gives
\[
 Q(x)=x^2-\tfrac53(1+z)x+5z .
\]
The ratio of the differences of those critical values from \(C_0\) is \(z^3(5-z)^2/(5z-1)^2\); switching the critical points in normalization replaces both by reciprocals. For possible ratios \(p/q\in\{-1,2,-2,3,3/2\}\), the rational-root test of
\[
 qz^5-10qz^4+25qz^3-25pz^2+10pz-p
\]
gives only \(z=-1,\ p/q=-1\); see [the exact replay](check_unequal_pair.mjs). Then \(R=C_0+kx(x^2-5)^2\). The other levels are \(C_0\pm16k\); the odd roots over them are those of \(x^3+2x^2-7x-16\) and its reflection, neither with a rational root (the monic cubic has no root modulo \(3\)). At \(C_0\) only \(x=0\) is an odd lift. This excludes the last degree-five case.

For the elliptic two-isogeny formula see [Silverman, *The Arithmetic of Elliptic Curves*](https://doi.org/10.1007/978-0-387-09494-6).
