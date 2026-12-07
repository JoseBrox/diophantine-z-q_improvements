# A shifted Pell norm detects input denominators

Use the input polynomial \(\gamma=\gamma(X)\), the scalar \(R\), and the integer canonical inputs of the [three-label source](README.md). The polynomial \(\gamma\) has degree eight, takes positive values greater than one, is integral on integers, and its integrality implies \(X\in\mathbf Z\). Consider its distinct shifted norm
\[
 F(X,t,z)=(t+\gamma^2)^2-(\gamma^2-1)z^2-1.
\]

**Exact local detector.** If \(t,z\in\mathbf Z\) and \(v_p(\gamma)=-a<0\), the first squared term has valuation \(-4a\), whereas the second has valuation at least \(-2a\) when nonzero. Thus \(v_p(F)=-4a\) and in particular \(F\ne0\). This conclusion holds at 2 as well. Consequently an exact shifted norm suffices for integrality with two integer labels. For each integer input write \(m=\gamma(X)\) and take
\[
 y+z\sqrt{m^2-1}=(m+\sqrt{m^2-1})^j,\qquad t=y-m^2 .
\]
These are integer solutions of \(F=0\) for unbounded \(j\). Selecting powers congruent to one in any prescribed finite quotient of \(\mathbf Z[\sqrt{m^2-1}]\) makes \(z\) arbitrarily divisible and gives \(t\to1-m^2\) at any prescribed finite set. The previous scalar comparison \(t/z\to m\) used a different shift and would need replacement.

**Why an independent polynomial growth relation fails.** Suppose that, in addition to \(F=0\), one imposes a fixed polynomial equation \(P(X,t,z)=0\) with rational coefficients. Assume \(P\) is not divisible by \(F\) in \(\mathbf Q(X)[t,z]\). Put \(a=\deg_t P\) and \(d=\deg_X P\). For all sufficiently large positive integers \(X\), every integral solution with \(z\ne0\) has Pell exponent
\[
 j\le 1+4a+d/4 .
\]
In particular a finite menu of such independent relations cannot supply witnesses for all integers while requiring even \(p\mid z\) whenever \(p\) is a good simple positive scalar contact.

Indeed the homogenization of \(F\) in \(t,z\) is the nonsingular conic \((t+\gamma^2 w)^2-(\gamma^2-1)z^2-w^2=0\). Hence \(F\) is absolutely irreducible over \(\mathbf Q(X)\). Its leading coefficient in \(t\) is one, so \(\operatorname{Res}_t(F,P)=S(X,z)\) is a nonzero polynomial, also if \(a=0\), after clearing fixed rational coefficients. Its degree in \(X\) is at most \(32a+2d\), by bihomogeneity of the resultant and \(\deg_X F=32\). If \(S\) is independent of \(z\), there are no solutions at all large \(X\). Otherwise its leading coefficient in \(z\) is a nonzero integer at all large integer \(X\), and its other coefficients have size \(O(X^{32a+2d})\). Cauchy's root bound then gives
\[
 |z|\ll 1+X^{32a+2d}.
\]
On the other hand \(|t+m^2|+|z|\sqrt{m^2-1}\) is the \(j\)-th power of \(m+\sqrt{m^2-1}\) for some \(j\ge1\), by the elementary least-unit argument in the three-label source. The binomial expansion gives \(|z|\ge m^{j-1}\), and \(m\asymp X^8\). Comparing the exponents and using that \(j\) is an integer gives the asserted bound eventually.

To produce incompatible integer inputs select a scalar prime \(p\ge5\) beyond the bound and all fixed exceptions. There are infinitely many primes dividing integer values of \(Y=2401+105\,2^{20}X^2\) by Schur's elementary theorem. Omit also the finite primes dividing its discriminant, its leading coefficient, the numerator or denominator of \(e\), and \(2\cdot3\cdot7\cdot193\). Every root of \(Y\bmod p\) is then simple. A residue class modulo \(p^2\) can therefore ensure \(v_p(Y)=1\). On this class \(v_p(r)=v_p(R)=1\) and \(m\equiv1\bmod p\). The second coefficient of \((m+\sqrt{m^2-1})^j\) is \(j m^{j-1}\bmod p\), including its possible overall sign for the original \(z\). Thus \(p\mid z\) forces \(p\mid j\), contradicting the uniform bound throughout the progression at large \(X\). A finite menu has a maximum of the bounds, so the same progression works for every member.

The unresolved step is forcing the shifted norm exactly with rational point coordinates. The ordinary radical estimates for a nonzero \(F\) only give an upper bound \(\log B\ll1+h(\gamma)\) when \(B=\max(1,|t|,|z|)\); scalar divisibility alone supplies polynomial growth in the scalar radical. The independent exact polynomial shortcut above cannot close this gap. A certificate involving a further independent lattice index or a genuinely arithmetic condition is outside this obstruction.
