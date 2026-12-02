# Unequal contact degrees: eleven variables, degree at most 304001

This transfer of [the final six-test construction](final.md) retains its ordinary rational abc, elliptic comparison, trace-height, compatible prime-supplier and BB pole premises. The fixed positive odd shift still has an ineffective sufficient threshold. No new ordinary variable is introduced. We replace the equal-degree contact polynomials by degrees eight and six and use the denominator-sensitive radical estimate of the [52-variable source](../../../computation/denominator_radical52_20261125/README.md).

## Contact weight and height inequality

Keep the original three point blocks, six raw tests, twelve pre-contact norm guards and outer input factor. In the notation of the parent let
\[
 \beta=X^2+B,\quad T=\operatorname{Tr}x(A),\quad M=\beta^4+T^4,\quad
 a=M+16,\quad x=a-z,\quad y=a+z .
\]
Put
\[
 A_0=\prod_{r=1,4,7,8}(x^2-r^2),\quad
 H_0=\prod_{r=1,2,3}(y^2-r^2),\quad
 c=H_0/A_0+3/H_0=P_c/Q_c,\quad u=1/c,
\]
where \(P_c=H_0^2+3A_0,\ Q_c=A_0H_0\). Guard \(P_cQ_c\ne0\).

For a reduced rational \(t\), write \(d_t=\log\operatorname{rad}(\operatorname{den}(t))\), \(h_t=h(t)\). For a fixed split monic polynomial \(G_l\) of degree \(l\) with distinct integral roots, outside the fixed coefficient/difference exceptions, the abc binary-form estimate applied to the form consisting of its \(l\) linear factors **and the denominator factor** gives
\[
 \log\operatorname{rad}\bigl(\operatorname{num}G_l(t)\bigr)
 \ge(l-1-\epsilon)h_t-d_t-O(1).
\]
Its numerator has logarithmic size at most \(l h_t+O(1)\). Hence the log weight of primes of valuation at least two is at most \((1+\epsilon)h_t+d_t+O(1)\), and the weight of simple primes is at least \((l-2-2\epsilon)h_t-2d_t-O(1)\). These statements also hold for constant-sized reduced fractions, with the same fixed constants.

At a simple \(x\)-contact, writing \(k=v_p(H_0)\), the two terms in \(c\) have valuations \(k-1,-k\). If \(k\le0\), it is even (the second contact polynomial has even degree), and the first term is uniquely minimal negative odd. If \(k\ge1\), the second dominates and is negative odd unless \(k\) is even. Thus the loss is contained in the multiple-prime set of the \(y\)-polynomial. At a simple \(y\)-contact the valuation of \(H_0\) is one; if \(v_p(A_0)\le1\), the second term uniquely dominates with valuation -1. Discard only the multiple primes of the \(x\)-polynomial there. Include 3 in the fixed exceptions.

For \(R=\log r^+_{\mathrm{odd},S}(u)\), these give
\[
\begin{split}
 R&\ge(6-2\epsilon)h_x-(1+\epsilon)h_y-2d_x-d_y-O(1),\\
 R&\ge(4-2\epsilon)h_y-(1+\epsilon)h_x-d_x-2d_y-O(1).
\end{split}
\]
Take their weighted average with weights \(2/5,3/5\) and \(\epsilon=1/100\). Then
\[
 R\ge(893/500)h_x+(248/125)h_y-(7/5)d_x-(8/5)d_y-O(1).
\]
Write \(H=h(M)\). Since \(x+y=2(M+16)\), denominator cancellation, prime by prime, gives
\[
 d_x+d_y\le d_M+h_x+h_y-H+O(1),\qquad h_x+h_y\ge H-O(1).
\]
Indeed, put \(b_x=\operatorname{den}(x), b_y=\operatorname{den}(y)\), \(b=\operatorname{lcm}(b_x,b_y)\), and \(g=\gcd(b,b(x+y))\). The radical denominator sum is bounded by the radical of the reduced sum denominator plus \(\log(b_xb_y/\operatorname{den}(x+y))\). The latter logarithm is at most \(h_x+h_y-h(x+y)+\log2\), from the numerator triangle inequality. Multiplication by 2 and translation by 16 cost only fixed constants. Both coefficients left on \(h_x,h_y\) after using \(8/5\) times this bound are **positive**. Consequently \(R\ge(893/500)H-(8/5)d_M-O(1)\).

If a denominator prime of \(M\) is not in the denominator of \(X\), then \(\beta\) is integral there and \(T^4\) supplies its entire negative valuation, of depth divisible by four. For primes in the denominator of \(X\), use \(1\le e/4+3/4\) for any positive depth \(e\). Summing gives
\[
 d_M\le H/4+3h(X)/4,\qquad
 R\ge(693/500)H-(6/5)h(X)-O(1).
\]
The unchanged binary-power estimate with \(\kappa=1001/1000\) gives \(E=h(1:\beta:T)\le(1001/997)H+O(1)\), and \(2h(X)\le E\). In particular there is a consumed prime for every sufficiently large fixed \(B\), independently of the terminal equation, since \(M\ge B^4\).

Use exactly the even-valuation product and reciprocal gate of [final.md](final.md). Their local implication at consumed primes is unchanged. For \(X\ne n\), the consumed primes divide the reduced numerator of \(X-n\); thus \(R\le h(X)+\log(1+|n|)+O(1)\). The resulting absorption coefficient is
\[
 \frac{693}{500}-\frac{11}{10}\frac{1001}{997}
 =\frac{140371}{498500}>0 .
\]
As \(n^2\ll E+1\), this bounds \(H\), then \(B\), independently of the rational tuple. This proves soundness for sufficiently large fixed odd \(B\). The constants of all height estimates are uniform in \(B\).

## Completeness

For canonical integer witnesses retain the identical elliptic point and index preparation. For fixed \(a\), the eight positions \(a\pm1,a\pm4,a\pm7,a\pm8\) and six positions \(-a\pm1,-a\pm2,-a\pm3\) are distinct. Apply the retained simultaneous prime supplier with these fourteen positions; include their fixed denominator/difference data, and the denominator of \(a\), in the temporary preparation set. At each selected prime exactly one factor vanishes simply, so \(v_p(c)=-1\); the compatible index refinement gives precisely the old successful-slot raw tests. At nonselected primes outside the preparation set with integral slope the two contact polynomials are units, so \(c\) is integral. With nonintegral slope, monicity and the two even degrees give \(c\sim z^{-2}\), with leading coefficient 1; the second summand \(3/H_0\) has higher positive valuation. Thus the valuation of \(c\) is positive even. The parent foreign negative-odd-u argument works without change. At the finitely prepared places and positive real infinity, \(c\sim z^{-2}\to0\), \(W\to1\), \(t\to1\), \(e=7c/t^2\sim7z^{-2}\). In particular the dyadic squareclass is seven at arbitrarily deep even depth, and the reduced denominator is square. The same BB theorem supplies the two ordinary pole parameters and finite terminal root. Neither a squareclass constraint on \(a\) nor an extra ordinary coordinate is needed. The input factor handles zero as in the parent.

## Exact degree ledger

Use the identical integral terminal equation, point algebra, pre-contact guard of weight 288, and bounded-prefix determinant specification from [final.md](final.md), changing only \(P_c,Q_c\). The retained weighted degree of \(a\) is at most eight, so \(\deg P_c\le96,\deg Q_c\le112\). With the same \(m=(1,1,1,1,2,2)\) and denominator pairs in degree.json, the certified majorants are
\[
 L,N:754,\quad J:1508,\quad K_0:1620,\quad
 \mathcal R:3696,\quad q:1848 .
\]
The two quartic terminal factors have weight at most 228 each, and the first factor at most 3240. Take the positive terminal envelope \(M_q=L_0 r_0^{924}\) by the parent rule; total separator weight is 1878, guard weight 496, and rank 128. Therefore the exact finite prescription has degree at most
\[
 1+128(1+496+1878)=\boxed{304001}.
\]
It has eleven total variables, including its input, and content one. This is a degree **upper bound**, not an expanded polynomial or a numerical coefficient-height bound. The older 339969 variant remains a valid alternative.

The six-contact/six-contact symmetric proposal was not used: its averaged denominator-sensitive bound leaves a negative coefficient of \(h_x+h_y\) after denominator cancellation, so it does not yield a uniform estimate for arbitrary slopes. The unequal degrees avoid that error.

Run verify_asymmetric_degree.py to replay the source and arithmetic ledger. The finite degree and margin calculations are exact; they do not prove the retained arithmetic premises.
