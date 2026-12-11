# A Hasse failure for the one-factor pole test

Consider the proposed one-parameter replacement for the Bhargava–Burungale terminal,
\[
                     y^2=e\bigl(s^4-(1-e)^2\bigr).                 \tag{1}
\]
It uses one freely chosen rational parameter \(s\) and a finite square-root choice. If \(e\) has any negative odd valuation, (1) has no rational point: the two terms in parentheses have distinct valuations modulo four, with even minimum, and multiplication by \(e\) produces an odd valuation.

**Theorem.** For every \(0<e<1\) with square denominator, \(v_2(e)\ge3\), and positive squarefree representative \(7\bmod8\), (1) has a point over every completion of \(\mathbb Q\). It need not have a rational point. In particular \(e=112/225\) is a counterexample.

The hypotheses are exactly the preparation used for the converse in [Bhargava–Burungale, Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2), so the original two-factor equation has rational witnesses at the counterexample. The result is not an assertion that \(112/225\) lies on any particular detector image.

## Local points

Over \(\mathbb R\) take \(|s|\) large. Over \(\mathbb Q_2\), \(-e\) is a square by the specified squareclass and \(s=0\) works. At an odd prime where \(-e\) is square use \(s=0\); if \(e\) is square take \(s\) with sufficiently large \(p\)-adic absolute value.

At an odd prime where \(v_p(e)>0\) is odd, \(\delta=1-e\) is a square unit. At \(s=\sqrt\delta\) the quartic is zero with nonzero derivative. By the local inverse function theorem, nearby nonzero quartic values can have any prescribed squareclass. This produces points with a nonzero right side as well.

For the remaining primes \(e\) is nonsquare of even depth, and \(p\equiv1\bmod4\) (otherwise one of \(e,-e\) is square). The valuation of \(\delta\) is even: positive depth of \(\delta\) would make \(e\) a square unit. Take \(s=p^{v_p(\delta)/2}t\) and put \(\nu=p^{-v_p(\delta)}\delta\). If \(\nu\) is a square, there is a simple quartic root and the preceding local argument applies. Otherwise \(t^4-\nu^2\) has no zero modulo \(p\), since \(-1\) is a square there. The squarefree-quartic [Weil bound](https://doi.org/10.1073/pnas.34.5.204) gives a nonsquare value for \(p>9\); for \(p=5\), \(\nu\equiv\pm2\) and \(t=1\) works. The right side in (1) has even valuation and square leading unit for such \(t\), and is therefore a square.

## A rational obstruction at \(e=112/225\)

This \(e=7(4/15)^2\) has square denominator, class \(7\), \(v_2(e)=4\), and \(1-e=113/225\). Set \(s=v/15,\ y=4w/3375\). Equation (1) becomes \(w^2=7(v^4-113^2)\). A rational point would give
\[
        (x,y_E)=(7v^2,7vw),\qquad
        E_{791}: y_E^2=x^3-791^2x .
\]
This point is nontorsion and has first Kummer coordinate \(7\bmod\mathbb Q^{\times2}\): \(v\ne0\), and \(w=0\) would give \(v^2=\pm113\), both impossible.

On \(E_{791}\) the good reductions at 3 and 5 have orders 4 and 8. The only rational torsion is therefore the full two-torsion. The point \(P=(-784,-2940)\) has Kummer pair \((-1,-7)\), as \(-784=-28^2\) and \(-784-791=-7\cdot15^2\). The two-torsion images for the \((x,x-791)\) Kummer map are \((1,1),(-1,-791),(791,2),(-791,-2\cdot791)\), so \(P\) represents a nonzero class modulo \(2E_{791}(\mathbb Q)+E_{791}[2]\). The curve has rank one by the certificate below. Thus this class generates the one-dimensional quotient and the first Kummer coordinates of all rational points lie in \(\{1,-1,791,-791\}\). The required class \(7\) is absent.

## Exact rank certificate

The curve is the twist by \(-791\) of \(y^2=x^3-x\), whose level is \(32\) and sign \(+1\) (its newform is \(\eta(4z)^2\eta(8z)^2\)). The odd primitive character of discriminant \(-791\) is prime to the level and is \(+1\) at \(2\). The standard coprime quadratic-twist formulas give conductor \(N=32\cdot791^2\) and root number \(\chi_{-791}(-32)=-1\).

Write \(c=2\pi/\sqrt N\) and \(E_1(v)=\int_v^\infty e^{-t}\,dt/t\). Splitting the Mellin integral at \(1\) in the scaled variable, using root number \(-1\) and integrating the logarithm by parts gives
\[
                L'(E_{791},1)=2\sum_{n\ge1}\frac{a_n}{n}\,E_1(cn).
\]
The exact integer computation in [\(\texttt{check.mjs}\)](check.mjs) encloses this derivative strictly between \(6.1365549791017731044445\) and \(9.2945875872423758770945\). It enumerates the coefficients through \(5000\) by finite-field point counts and the Euler recurrence, bounds \(E_1\) by monotone rectangles through 12000 with a one-sided integral tail, and bounds the rest of the Dirichlet series using \(|a_n|\le d(n)\sqrt n\le2n\). The fixed-scale arithmetic rounds outward. Thus the analytic rank is one and Gross–Zagier–Kolyvagin gives algebraic rank one. This is not a rank assertion inferred from the size or generic root number.

The checker runs with Node.js alone. References: [Atkin–Li, *Twists of newforms and pseudo-eigenvalues of \(W\)-operators*](https://doi.org/10.1007/BF01390245) for the twist formulas; [Gross–Zagier, *Heegner points and derivatives of \(L\)-series*](https://doi.org/10.1007/BF01388809) and [Kolyvagin](https://www.mathnet.ru/eng/im1191) for rank one; [Silverman, *The Arithmetic of Elliptic Curves*](https://link.springer.com/book/10.1007/978-0-387-09494-6), Chapters VII and X, for torsion reduction and the Kummer map.

A different one-parameter substitute is excluded by the [square-coordinate Möbius counterexample](../mobius_genus_one_hasse_failure_20261211/README.md).
