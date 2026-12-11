# A uniform off-exception height margin for the fixed-slope quartic candidate

This is a conditional soundness estimate away from two specified Vojta exceptional sets. It is not a definition of \(\mathbb Z\) and does not settle the ordered packet or exceptional components.

Use the fixed slope
\[
 F=x+y=B+C(X^4+X^2T),\qquad C=C_0\ell,
\]
where \(B,C_0>0\) are fixed rational constants, \(\ell\) is one fresh prime in a fixed preparation progression, and \(T\) is the fixed weighted elliptic trace plus a constant. Assume \(T\ge0\) on the real carrier, \(X\ne0\), and the retained rank-one, weighted trace, and reciprocal comparison hypotheses from the paired receiver. Its comparison at a retained good prime gives \(X-m\in p^2\mathbb Z_p\). The source is nondegenerate: \(F>B\) at real points.

The trace input used below is the fixed-source Vojta cancellation estimate: at a good prime where \(X\) has pole depth \(d\) and \(T\) has tied pole depth \(2d\), put \(L_p=\min(4d,v_p(1+X^{-2}T))\) for the lost depth before multiplying by \(C\). Off a fixed proper source exception,
\[
 \sum L_p\log p\ \le\ (8/5)h(X)+\epsilon(h(X)+h_A)+O_\epsilon(1).
\]
Here the weighted trace pole-depth excess and simultaneous trace proximity estimates are used as in the [dimension-three source argument](../compact_six_line_43_dimension_three_20261211/README.md). Equivalently, one can retain clean single-pole ties in this sum and pay the others by those trace estimates. The constants and source model must be fixed before \(\ell\). At fixed preparation places assume trace polar local heights \(O(1+\log(1+|m|))\) on the cyclic carrier, as supplied by the fixed-place formal logarithm estimate, including the archimedean proximity estimate where needed. We use \(h_A\ll 1+h(T)\) on the ray.

## A fixed logarithmic model

On the smooth Kummer contact surface, resolve \(F=x+y\) by the two blowups at its simple base points. Denote the resulting surface by \(K\) and the two new exceptional sections by \(E_\pm\); the canonical divisor is \(E_++E_-\). Use the product of \(K\) with the abelian trace surface. The reduced boundary consists of the trace pole support, the reduced inverse image of the contact infinity divisors, and the smooth fibre \(F=B\), choosing \(B\) away from the finite singular pencil values. Its contact-infinity part dominates half the sum of the two pulled-back infinity divisors (at mixed finite/infinite nodes the reduced coefficient is larger). The infinity boundary remains SNC after the two simple blowups; the finite fibre meets the new sections transversely and does not meet the vertical poles. If \(x,y\) have a common pole of depth \(d\) and \(F\) has pole depth \(n<d\), let \(n=0\) when \(F\) is integral. On the chart \(F=(1+c^{-2})/a\) at the common infinity node, the ideal of a base point is \((a,1+c^{-2})\); its exceptional local height is \(d-n\). Hence the canonical term also detects common poles which cancel in \(F\).

Take the quadratic contact lift at a witness, and use bounded-degree truncated [Vojta](https://arxiv.org/abs/math/9806171) on this fixed product with this reduced boundary \(D\). At a good prime the normalized discriminant is at most \(\tfrac12\log p\) if the raw contact order is odd and zero otherwise. To bound the mass of usable odd primes from below, double the log-height inequality and charge discarded odd primes at \(X\)-zeros, \(X\)-poles and trace poles. All these primes hit \(D\). For \(X\)-zeros outside trace poles, this uses \(F-B=C X^2(X^2+T)\); for \(X\)-poles outside trace poles it uses the positive pole depth of \(F\), even at \(\ell\). If the discarded prime ramifies, its normalized truncated count is at most \(\tfrac12\log p\), so twice that count plus the discarded \(\log p\) costs at most \(2\log p\). If it does not ramify, twice the count alone costs at most \(2\log p\). Thus at good primes hitting the boundary, the local lower bound for the useful mass is twice the \(K+D\) local height minus \(2\log p\). At usable places \(X\) is a unit and the trace and hence \(F\) are integral. Two cancelling contact poles have equal depth and even raw order; otherwise any odd contact order is positive and the reciprocal gate applies.

## The new coefficient prime

Measure local quantities in units of \(\log p\). Away from \(\ell\), an \(X\)-pole of depth \(d\) gives a baseline \(4d-2\). At a tied single trace pole the trace boundary adds \(2d\) and \(F\) has pole depth \(n=4d-L_p\). Thus the loss from that baseline is at most \(\max(0,L_p-2d)\le L_p/2\), and also at most \(2d\). At simultaneous trace poles use the actual trace depth: ties with \(d\ge2\) are bounded by a fixed multiple of weighted pole-depth excess, since the trace pole depth is \(2d\ge4\); ties with \(d=1\) are paid by the simultaneous-pole proximity estimate. One need not bound a large tied depth by the smaller individual trace depth.

At \(\ell\), the valuation of \(C\) is one. An untied \(X\)-pole loses at most one unit from baseline. In a clean tie the pole depth is \(n=\max(0,4d-1-L_\ell)\), and the lower bound is \(2d+n-2\). The loss is at most
\[
 \min\{2d,\max(1,L_\ell+1-2d)\}.
\]
If \(L_\ell\ge1\) this is at most \(L_\ell/2+1/2\), so the total loss (including other ties) is at most \((.8+.5)h(X)\) up to the small trace errors. If there is no tie at \(\ell\), or \(L_\ell=0\), write \(\alpha=d\log\ell/h(X)\), taking \(\alpha=0\) when \(X\) is integral there. The loss is at most
\[
 [\alpha+\min\{.8,\,2(1-\alpha)\}] h(X)\le1.4h(X).
\]
The two bounds on other ties used here are respectively the global cancellation estimate and the sum of their local \(2d\) bounds. Non-clean ties at \(\ell\) can be charged to trace excess/proximity as above, including the unit decrement in \(C\), since a bad tie has positive trace depth. There is no need to discard \(\ell\) from prime comparison by virtue of varying this source coefficient alone.

At fixed bad primes only the lost **radicals and truncation counts** are bounded outright. Their denominator heights can be unbounded. Here \(v_p(C)\) is fixed, the local Weil comparisons on the fixed model have bounded constants, and the fixed-place cyclic estimate gives trace pole depth \(O(1+\log(1+|m|))\). An \(X\)-pole deeper than this range is governed by \(X^4\), giving the same baseline up to a fixed error; otherwise charge its depth to \(O(1+\log(1+|m|))\). The analogous fixed-place comparisons control the other local heights. These errors are absorbed using \(h_A\asymp m^2+O(1)\). At infinity \(F\ge C|X|^4\) and the finite-fibre part of the boundary contributes \(2\log^+|F|-O(1)\). The resulting useful lower expression \(L\) is at least
\[
 .6 h(X)-\epsilon(h_A+h(X))-O_\epsilon(1)
\]
uniformly in \(\ell\), before the ample error of the product Vojta inequality.

## Absorbing the ample error and fixing the coefficient

At a good \(F\)-pole of depth \(n\), the contact boundary already contributes at least \(n\) to the doubled height. With trace support present, its doubled contribution pays the subtracted two units; otherwise \(n\ge3\), even at \(\ell\), giving \(n-2\ge n/3\). Archimedean height is controlled by \(F=B\)'s boundary. Thus \(h(F)\ll L+O(1+\log(1+|m|))\). For two contact poles of equal depth \(d\), the local bound \(2d+2(d-n)-2\) pays a positive multiple of \(d\) except when \(d=n=1\); that case requires trace support, which pays it. At unequal poles the larger pole depth is \(F\)-depth. This bounds \(h(x)+h(y)\) by a constant times \(L+h(X)+h_A\), with the simultaneous-pole cases actually paid by \(L\) itself and fixed-place errors as above.

For trace poles with depth larger than \(|v_p(X)|\), the doubled trace contribution with the \(F\) term pays a positive multiple of their depth. The other trace poles can be charged to the numerator and denominator height of \(X\), and simultaneous poles to the weighted trace estimates. At the real place \(CX^2T\le F\) gives \(\log^+|T|\le\log^+F+2h(X)+O(1)\). Hence \(h_A\ll L+h(X)+O(1+\log(1+|m|))\) after absorbing the trace errors. Together these bounds control an ample height on the fixed product by a constant times \(L+h(X)+1\). Take a sufficiently small Vojta error and a small fraction of \(L\) for this control; the remaining bound still strictly exceeds \(\tfrac12 h(X)\), and retains a positive fraction controlling the other heights.

For \(X\ne m\), the comparison gives a useful mass at most \(\tfrac12(h(X)+\log(1+|m|))+O(1)\). Thus \(h(X),h(F),h_A\) are bounded uniformly on false witnesses outside the two fixed exceptions. But \(\log C\le\log^+ F+4h(X)\) for \(X\ne0\). Taking the fresh prime sufficiently large rules out these witnesses without changing the product or source model. The fixed progression of \(\ell\) must preserve all fixed-place coefficient congruences, and the receiver must not exclude \(\ell\) merely because it divides \(C\); these are explicit arithmetic hypotheses. This argument makes no assertion about points on either exceptional set.
