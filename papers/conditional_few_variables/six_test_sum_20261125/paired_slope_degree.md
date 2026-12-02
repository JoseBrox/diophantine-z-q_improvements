# Five-factor slope detector: eleven variables, degree at most 192769

This continuation of [the six-by-six construction](symmetric_six_degree.md) replaces the six independent raw-test factors by four paired-comparison factors and one shared rational guard factor. It retains exactly the preceding arithmetic premises, including ordinary rational abc, and the same sufficiently large fixed \(B\equiv7\bmod8\) convention. The resulting bound is **192769** in eleven rational variables, including the input. No new pole-realization hypothesis or extra ordinary coordinate is introduced.

## 1. Paired formal-group test

Retain the three reciprocal-slope point charts of the preceding manuscripts, their nonzero-abscissa guards, primitive reference step, scalar height anchor and the six-by-six contact weight \(c=P_c/Q_c,\ u=1/c\). For nonzero input \(X\), put \(b=1+X^2\) and \(g=(b/X)^2\). For the reference/numerator pairs \(H,U\) and \(H-R,U-A\) define the four tests
\[
 J_1=g f(H)f(U),\quad J_2=g\,\overline{f(H-R)f(U-A)},\quad
 E_1=XS_U-S_H,\quad E_2=X\overline{S_{U-A}}-\overline{S_{H-R}},
\]
where \(f(Q)=1/x(Q)\), \(S_Q=y(Q)/x(Q)\). Use
\[
 G=1+u/b^6,\qquad
 W=G(1+cJ_1)(1+cJ_2)(1+cE_1^2)(1+cE_2^2).
\]
The shared factor is essential. Merely using the product of reciprocal abscissas can admit a formal point paired with a point reducing to \((0,0)\), and a numerator \(1+X^2\) can vanish locally even for a unit input.

At an unramified good odd prime with \(v(u)=\mu>0\) odd, every nonconstant factor term has odd valuation if nonzero. Indeed finite nonzero reciprocal abscissas have even valuation, and \(g\) and the errors are squared. The shared rational factor has nonconstant term of valuation \(\mu-6v(b)\). Every factor therefore has nonpositive valuation and residue one whenever integral. This is exactly the hypothesis used by the reciprocal normalizer of [final.md](final.md):
\[
 t=1+c\operatorname{Tr}(W)/(\operatorname{Nm}(W)+1),\qquad e=7c/t^2 .
\]
The same argument excludes \(\operatorname{Nm}(W)+1=0\) at a consumed prime. The terminal square equation described below excludes \(t=0\). The BB pole obstruction then gives a slot with \(v(W)>-\mu/2\), hence the same strict lower bound for each of its five factors. In particular
\[
 v(J_1),v(J_2)>\mu/2,\qquad v(E_1),v(E_2)>\mu/4,\qquad
 v(b)<\mu/4 .
\]
The last inequality follows from \(\mu-6v(b)>-\mu/2\), including the case in which the shared factor is integral. Write \(e_X=v(X)\). If \(e_X\ne0\), the unequal valuations of \(1,X^2\) give \(v(g)=-2|e_X|\). If \(e_X=0\), the shared factor gives \(v(g)=2v(b)<\mu/2\). In all cases \(v(g)<\mu/2\).

We prove that either passing pair, with slopes \(S,S'\), reciprocal abscissas \(F,F'\) and error \(XS'-S\), consists of two formal points at \(O\). Since \(v(gFF')>\mu/2\), we have \(v(FF')>0\). At least one point is formal, because a positive reciprocal valuation is exactly formality. For good odd unramified places the curve equation \(Df^2+S^2f=1\) gives the following possibilities:
* a formal point has \(v(f)=2d,\ v(S)=-d\), \(d\ge1\);
* a point reducing to \((0,0)\) has \(v(f)=-2d,\ v(S)=-d\), \(d\ge1\);
* a point of unit abscissa has integral slope, including zero slope.

Suppose precisely one of the two points is formal. If the other reduces to \((0,0)\), both slopes have negative valuation, and positivity of the error gives equality of the valuations of \(XS'\) and \(S\). Writing their positive depths as \(d,d'\), this gives \(e_X=d'-d\). The reciprocal product then has valuation either \(2(d-d')\) or \(2(d'-d)\), at most \(2|e_X|\). If the other point has unit abscissa, the same error implies \(|e_X|\) is at least the formal point's depth: when the first point is formal, \(e_X+v(S')=-d\); when the second is formal, \(e_X-d'\ge0\). A zero slope in the first case cannot satisfy the error inequality. Again \(v(FF')\le2|e_X|\). If \(e_X\ne0\), multiplication by \(g\) gives \(v(gFF')\le0\), contradiction. If \(e_X=0\), then \(v(FF')\le0\) and \(v(gFF')<\mu/2\), also contradiction. Thus both points in each passing pair are formal.

Dividing the passing errors by their numerator slopes yields congruences to the ratios modulo \(p^2\). The old relative formal-logarithm proof, multiplying by the integral reference indices before subtraction, gives
\[
 hX\equiv j,\quad (h-1)X\equiv j-m\pmod{p^2},\qquad
 X\equiv m\pmod{p^2}.
\]
No prior integrality of \(X\) is used. This is stronger than the congruence required for the existing six-by-six height contradiction. The consumed-prime lower bound, including existence of such a prime for sufficiently large \(B\) independently of the pole, is unchanged. The exterior input factor supplies \(X=0\).

## 2. Canonical completeness, all foreign primes included

For nonzero integer \(X=m\) take the same canonical \(A=[m]R,\ H=[h]R,\ U=[hm]R\) and the previous contact/point preparation, including the dyadic center and the positive real slope. Enlarge the temporary finite avoidance set by the support of \(m(1+m^2)\) before choosing the selected primes. This is not a change to the fixed soundness exclusions. At each selected simple contact \(v(u)=1\) and \(g,b\) are units. In the successful slot each reciprocal product has valuation at least four, and each cleared error has valuation at least three, by the canonical formal-depth synchronization. The shared factor and all four test factors are \(1\bmod p\). In the other slot each factor has residue one if integral, otherwise is a pole. Thus the usual reciprocal-gate calculation yields \(v(t)=-1,\ v(e)=1\).

At any nonselected unprepared prime with negative odd valuation of \(u\), the scalar \(b=1+m^2\) is integral. The shared factor \(G\) has valuation \(v(u)-6v(b)<0\) in both slots. Each of the four other factors has nonpositive valuation by the same parity argument. Hence both slot valuations of \(W\) are negative. The norm dominates the added one, and
\[
 v\bigl(\operatorname{Tr}W/(\operatorname{Nm}W+1)\bigr)
 \ge -\max_{\rm slots}v(W)>0.
\]
Since \(v(c)>0\), \(t\) is a unit and \(v(e)>0\). At even valuations of \(u\) the pole square multiplier preserves evenness outside seven. The exact contact factorization of the parent excludes other unprepared positive odd valuations of \(u\). This handles the foreign denominator primes of the new detector without any assumption that \(W\) is close to one at them.

At every fixed prepared place and real infinity, \(c\to0\) and the point functions stay bounded. The four test factors tend to one, whereas \(G\sim u/b^6\). Thus \(W\sim u/b^6\) in both slots, \(\operatorname{Nm}(W)+1\sim u^2/b^{12}\), and \(t=1+O(c^2)\to1\). These limits hold for the fixed nonzero integer \(m\), including if \(b\) has positive valuation at a prepared place. Consequently \(e\sim7c\) and all the previous BB preparation conditions hold, including class seven and positive even depth at two. The chosen prime-pattern slope may be prepared sufficiently deeply for these asymptotics. The actual scalar \(e\) has square reduced denominator and lies in \((0,1)\); the same BB product-pole theorem supplies both ordinary pole witnesses and its terminal square root. No new arithmetic premise has been used.

## 3. Exact denominator clearing and degree

Use the identical rank-four slope point tables, field arithmetic, and whole-character guard of [slope_field_denominators.md](slope_field_denominators.md) and its six-by-six continuation. The two squared-slope guards have degree eight. The scalar guards \(P_c Q_c\ne0\) have weights at most 89 and 96. The denominator \(b=1+X^2\) never vanishes at a rational tuple; \(X\ne0\) is automatic on every nonzero-input fiber, since the final polynomial retains its exterior factor \(X\).

Keep all numerators and denominators in the two-component field algebra. The raw weight pairs for \(J_1,J_2,E_1,E_2\) are respectively
\[
 (8,2),\quad(10,6),\quad(2,0),\quad(6,4).
\]
For instance the first two use numerator multiplier \(b^2\) of weight four and denominator \(X^2\) of weight two, times the respective reciprocal products. The exponents in the four factors are \(1,1,2,2\). Their cleared numerator/denominator weights are at most \(98,102,96,104\), by taking the maximum of \(96+m_iw(d_i)\) and \(89+m_iw(N_i)\). The shared factor has numerator \(P_cb^6+Q_c\), denominator \(P_cb^6\), both of weight at most 101. Thus the numerator and denominator \(N,L\) of \(W\) have weights at most 501.

Set \(J_0=\operatorname{Nm}N+\operatorname{Nm}L,\ K_0=Q_cJ_0+P_c\operatorname{Tr}(N\bar L)\). Use the same cleared terminal root
\[
 q^2=(K_0^2-7P_cQ_cJ_0^2)(Q_c^2v^4-49P_c^2)(Q_c^2w^4-49P_c^2).
\]
At a consumed prime the guard and reciprocal-gate residue argument give \(J_0\ne0\). If \(K_0=0\), the first factor has finite odd valuation and the two other factors finite even valuation. This contradicts rationality of the root. Hence the local argument above uses the genuine nonzero physical pole, with no excluded zero strata.

The exact weight majorants are
\[
 w(N),w(L)\le501,\quad w(J_0)\le1002,\quad w(K_0)\le1098,\quad
 w(\mathcal R)\le2196+2\cdot196=2588,\quad w(q)\le1294 .
\]
Use the preceding positive matrix envelope \(M_q=L_0r_0^{647}\), of degree 1294, and the unchanged six point envelopes of total degree 18. The bounded-prefix separator has weight at most 1312, the guard degree is at most 193, and the rank is 128. Therefore the exact finite prescription \(X\det(I-YG_{\rm whole} M_\Omega)\), with fixed coefficient denominators cleared and content removed, has degree at most
\[
 \boxed{1+128(1+193+1312)=192769}.
\]
All eleven ordinary coordinates and the sufficient-coefficient regime are unchanged. This is a degree ceiling, not an expanded polynomial or a certified numerical coefficient bound.

The [replay](verify_paired_slope.mjs) checks the finite valuation-profile implications and exact integer degree ledger. The local argument above is uniform in all depths, and the arithmetic hypotheses and prime supplier are not established by finite testing. All references and attribution in the two preceding slope manuscripts are retained.
