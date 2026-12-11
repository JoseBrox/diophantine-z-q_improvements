# Two Hasse failures for the four-branch Möbius pole curve

The [four-branch construction](../shared_elliptic_minimum_branch_20261211/README.md) reaches the minimum ramification for the nonisogenous twists. Its normalized genus-one equation, with \(e=d/\tau^2\), is
\[
 C_e:\quad Y^2=(1+es^2)\big[(1+e)(1+es^2)+4es\big].
\]
Write \(C_e\) for the smooth projective double cover of the \(s\)-line as well. **For \(e=112/361\) and for \(e=1904/2209\), \(C_e\) has points over every completion of \(\mathbb Q\) but no rational point.** The second score has squarefree class \(7\cdot17\) with \(17\equiv1\bmod8\), and its foreign denominator prime satisfies the local square condition. Neither score is asserted to arise from a complete prime packet.

## Local points

Both scores satisfy \(0<e<1\) and \(v_2(e)=4\); thus \(s=0\) gives a real point and a \(2\)-adic point (\(1+e\) is a square at \(2\)). At every odd prime with \(v_p(e)>0\) the same specialization works by Hensel. At the denominator primes, \(19\) and \(47\) respectively, \(e\) is itself a local square: its unit squareclasses are \(7\bmod19\) and \(119\equiv25\bmod47\) respectively, and its valuation is \(-2\). Taking \(s=0\) again works, since \((1+e)/e\in1+p\mathbb Z_p\). At an odd prime where \(e\equiv1\bmod p\), use \(s=1\), where the right side is \(16\bmod p\). At all other odd primes \(e\) and \(1-e\) are units. The two binary quadratics have distinct roots and no common root: the first has discriminant \(-4e\), the second \(-4e(1-e)^2\); at a root of the first factor the second is \(4es\), which is nonzero (the first does not vanish at infinity). The cover therefore has smooth genus-one reduction, including when a root of the second factor is at infinity. The Hasse bound guarantees a point over the residue field and smoothness lifts it.

## The elliptic obstruction

On \(s\ne0,\infty\) set
\[
 U=(1+es^2)/s,\quad W=es-1/s,\quad V=Y/s,\quad x=1/U,\quad z=VW/U^2.
\]
Then \(W^2=U^2-4e\), \(V^2=U[(1+e)U+4e]\), and
\[
 E'_e:\quad z^2=[(1+e)+4ex](1-4ex^2).
\]
Here \(U\) and \(V\) are nonzero: the original quadratic factors are strictly positive over \(\mathbb R\) (the second has negative discriminant and positive leading coefficient). Also \(W\ne0\) since \(e\) is nonsquare. Thus \(x,z\) are finite with \(z\ne0\). For \(r=-(1+e)/(4e)\), the change \(X=-4e^2(x-r),\,Z=-2e^2z\) gives
\[
 Z^2=X[X^2+2e(1+e)X+e^2(1-e)^2].
\]
This is the quotient by \((0,0)\) of \(y^2=x(x-e)(x-e^2)\), by the standard degree-two isogeny formula.

The rank of each isogeny class is zero by the certificate below. The counts at good primes on \(E'_e\) are \(4,12\) at \(p=5,11\) for the first score, and \(4,8\) at \(p=3,11\) for the second score. Injectivity on prime-to-\(p\) torsion at good primes gives torsion order dividing \(4\) in each case. The only rational point of order two has \(x=r\), since \(e\) is nonsquare, and cannot be an image because \(z\ne0\). A point of order four doubles to that point. On the transformed model the doubling formula forces \(X^2=e^2(1-e)^2\), so the original \(x\) is \(-1/2\) or \(-1/(2e)\). These would force respectively \(W^2=4(1-e)\) or \(W^2=4e(e-1)\). The former is a nonsquare for both scores (numerators \(249\) and \(305\)); the latter is negative. The identity of \(E'_e\) cannot be such a finite image either. Finally, points of \(C_e\) above \(s=0\) or infinity require \(1+e\) to be square, and its numerators \(473,4113\) are nonsquare. This excludes every chart.

## Certified rank-zero computation

For the two scores \(e=j/k\), rescaling the roots \(e,e^2\) by \((k/4)^2\) gives the integral model \(E:y^2=x(x-A)(x-B)\) with \(A=j^2/16\) and \(B=jk/16\).

| \(e\) | \(A,B\) | Split multiplicative | Nonsplit multiplicative | Additive, potentially multiplicative | Conductor |
|---|---|---|---|---|---:|
| \(112/361\) | \(784,2527\) | \(3,83\) | \(19\) | \(7\) | \(231819\) |
| \(1904/2209\) | \(226576,262871\) | \(5,61\) | \(47\) | \(7,17\) | \(202997935\) |

Indeed \(A-B=-7\cdot3\cdot83\) or \(-7\cdot17\cdot5\cdot61\). At the split places the two nonzero roots collide and their common value is a nonzero square. At \(19\) or \(47\) it is \(B\) that collides with zero; the tangent coefficient \(-A\) is nonsquare. At each additive place \(p\), twisting by \(p\) replaces the two roots by \(A/p,B/p\) up to rational square scaling, giving a multiplicative model. The resulting tame ramified quadratic twist has conductor exponent two and local root number \(\left(\frac{-1}{p}\right)\), as in the potentially multiplicative formula of [Cowland Kellock–Dokchitser](https://arxiv.org/abs/2303.07883). The substitution \(x=4x_2,\ y=8y_2+4x_2\) gives the integral model
\[
 y_2^2+x_2 y_2=x_2^3-(A+B+1)x_2^2/4+(AB/16)x_2,
\]
with good reduction and **\(a_2=-1\)** in both cases (four points over \(\mathbb F_2\)). All other primes are good. The product of local signs, including \(-1\) at infinity, is \(+1\) in each case.

For root number \(+1\), modularity and the Mellin transform give
\[
 L(E,1)=2\sum_{n\ge1}\frac{a_n}{n}\exp(-2\pi n/\sqrt N).
\]
The following outward-rounded bounds include the infinite tail. The displayed integers are in units of \(10^{-20}\).

| \(N\) | terms | lower bound | upper bound |
|---:|---:|---:|---:|
| \(231819\) | 3500 | 218971906899539490448 | 218972390624968433144 |
| \(202997935\) | 30000 | 119570617059020432729 | 122829783863046185454 |

Run [the integer certificate](check.mjs) with Node.js. It counts points at the good primes used in the recurrences and verifies the small-prime torsion counts. It encloses \(\pi\) by alternating sums in Machin's identity, verifies the square-root brackets by squaring, and encloses the exponential with alternating Taylor sums. The recurrence for \(a_n\) is evaluated exactly, and all divisions in the exponential sum are rounded outward. The omitted tail is at most \(4q^{M+1}/(1-q)\) for \(q=\exp(-2\pi/\sqrt N)\), since \(|a_n|/n\le d(n)/\sqrt n\le2\); the checker uses the weaker bound with \(q^M\). Positivity therefore proves analytic rank zero, and Kolyvagin's theorem gives algebraic rank zero. See [Kolyvagin, *On the Mordell–Weil and Shafarevich–Tate groups for Weil elliptic curves*](https://www.mathnet.ru/eng/im1225) and [Silverman's elliptic curve text](https://doi.org/10.1007/978-0-387-09494-6) for the rank theorem and standard isogeny and reduction formulas.

These failures rule out a general local-to-global argument for the specific four-branch specialization. They do not rule out a construction restricted to the actual paired prime packets, a different four-branch tether, or a smaller variable count by another method.
