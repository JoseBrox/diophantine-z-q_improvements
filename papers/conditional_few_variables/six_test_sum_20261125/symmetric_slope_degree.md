# Symmetric six-contact slope construction: eleven variables, degree at most 215041

This is a continuation of [the reciprocal-slope construction](slope_field_denominators.md), retaining ordinary rational abc, the rank-one carrier, finite-point aggregate trace estimate, compatible Gaussian prime supply and recurrence, and the prepared Bhargava--Burungale pole theorem. The new shift is any sufficiently large fixed positive integer \(B\equiv7\pmod8\); the threshold is ineffective as before. No new arithmetic premise or ordinary coordinate is used. The result is a degree upper bound, not an expanded polynomial.

## 1. Shorter cleared tests and height anchor

Use the identical three rank-four reciprocal-slope algebras of the parent (including the fixed scaling by \(5+\sqrt2\)), the same points \(A,H,U\), the primitive step \(R=(1+\sqrt2,2\sqrt2)\), and \(D=(3-\sqrt2)^2\).

For points with slopes \(s,t\) and reciprocal abscissas \(F,G\), impose \(s^2\ne t^2\). The parent's difference formulas then become
\[
 f(Q_1-Q_2)=\frac{2DFG+Ft^2+Gs^2-2}{(s+t)^2},\qquad
 S_{Q_1-Q_2}=-\frac{st(s+t)+2D(Gs+Ft)}{s^2-t^2}.
\]
Indeed \(1/F=s^2+DF,\ 1/G=t^2+DG\), and \(s^2-t^2=(G-F)(D+1/(FG))\). Substitution into the preceding exact secant formulas proves both identities; the guard excludes every vanishing displayed denominator. For the slope identity, multiplication of its numerator by \(FG\) gives \((sF+tG)(s+t)+D(G-F)^2\) multiplied by \((1+DFG)/(s+t)\), or equivalently one can expand using the two curve equations.

Replace the two ratio tests by cleared errors. The six tests, with respective powers \(1,1,1,1,2,2\), are
\[
 f(H), f(U), \overline{f(H-R)},\overline{f(U-A)},
 \quad XS_U-S_H,\quad \overline{XS_{U-A}-S_{H-R}}.
\]
At a consumed prime all six pass at a single slot. The four reciprocal tests give the two formal groups; dividing the errors by the corresponding formal slopes gives \(X\equiv S_H/S_U\) and \(X\equiv\overline{S_{H-R}/S_{U-A}}\pmod p\) in the sense of positive valuation of the differences. Multiplication by the respective integer reference indices \(h,h-1\), followed by the retained relative formal logarithm congruences, yields \(hX\equiv j\), \((h-1)X\equiv j-m\), where \(m,j\) are the free indices of \(A,U\). Subtraction gives \(X\equiv m\pmod p\), including integrality, without assuming it beforehand. The successful-slot argument therefore needs neither a guard on \(S_U\) nor a guard on the alternate difference slope. Use only
\[
 G_0=\operatorname{Nm}(S_H^2-S_R^2)\operatorname{Nm}(S_U^2-S_A^2).
\]
Its degree is at most eight. It is independent of every finite root choice.

For the height anchor take
\[
 \beta=X^2+B,\quad T=\operatorname{Tr}(S_A^2),\quad M=\beta^4+T^4.
\]
Here \(T\ge0\), with \(T=0\) allowed, and \(m^2\ll1+h(T)\) by the same finite-point trace estimate applied to \(A,A+(0,0)\), whose abscissa sum is \(S_A^2\). The binary positive fourth-power height bound gives \(h(1:\beta:T)\le\gamma h(M)+O(1)\), \(\gamma=1001/997\). In the case \(T=0\) this is immediate from \(M=\beta^4\). Also \(2h(X)\le h(\beta)\), since \(B>0\). As in the preceding denominator-sensitive contact proof, writing \(d_M=\log\operatorname{rad}(\operatorname{den}M)\) gives \(d_M\le h(M)/4+3h(X)/4\). These constants are uniform in the positive integer \(B\).

## 2. Symmetric contacts: the overlap bound that removes the slope loss

Put
\[
 a=M+16,\quad x=a-z,\quad y=a+z,\quad
 G_6(t)=\prod_{r=1,2,3}(t^2-r^2),\quad A_c=G_6(x),\ H_c=G_6(y),
\]
\[
 c=P_c/Q_c=(H_c/A_c-1+3/H_c)/3,\qquad
 P_c=H_c(H_c-A_c)+3A_c,\quad Q_c=3A_cH_c,\quad u=1/c.
\]
Guard \(P_cQ_c\ne0\). All primes below are outside a fixed exceptional set containing the bad curve primes, 2,3,7 and the contact differences.

At an \(x\)-simple contact, if \(k=v_p(H_c)\le0\), then \(k\) is even and \(H_c/A_c\) uniquely gives a negative odd valuation. If \(k\ge1\), \(3/H_c\) uniquely dominates, with negative odd valuation unless \(k\) is even. At a \(y\)-simple contact, \(3/H_c\) uniquely dominates whenever \(v_p(A_c)\le1\). In both calculations the constant term cannot cancel the unique negative minimum. Thus the only possible lost simple primes divide the opposite multiple-prime set, and in particular divide both integral contact values.

Set \(H=h(M), S=h(x)+h(y), d_t=\log\operatorname{rad}(\operatorname{den}t)\), and let \(R_c\) be the log product of primes at which \(u\) has positive odd valuation, excluding the fixed set. The degree-six binary-form consequence of abc including the denominator factor gives simple support at least \((4-2\epsilon)h(t)-2d_t-O(1)\) and multiple support at most \((1+\epsilon)h(t)+d_t+O(1)\) as in [asymmetric_degree.md](asymmetric_degree.md). Average the two resulting estimates:
\[
 R_c\ge(3/2-3\epsilon/2)S-\tfrac32(d_x+d_y)-O(1).
\]
The denominator cancellation inequality \(d_x+d_y\le d_M+S-H+O(1)\) proves
\[
 R_c\ge\tfrac32H-\tfrac32d_M-\tfrac{3\epsilon}{2}S-O(1).
\]
The last negative term is precisely the difficulty in the earlier symmetric attempt.

Every lost simple prime divides the numerator of one of the thirteen numbers \(2M+32-j\), \(-6\le j\le6\): its two integral contact residues sum to \(x+y=2M+32\). None vanishes because \(M>0\). Their combined log radical is at most \(13H+O(1)\). Using this bound instead of the opposite multiple support gives separately
\[
 R_c\ge (2-2\epsilon)h(x)-13H-O(1),\qquad
 R_c\ge (2-2\epsilon)h(y)-13H-O(1).
\]
Consequently \(S\le(R_c+13H)/(1-\epsilon)+O(1)\). With \(\delta=3\epsilon/[2(1-\epsilon)]\), the previous estimates combine to
\[
 (1+\delta)R_c\ge(9/8-13\delta)H-(9/8)h(X)-O(1).
\]
For \(\epsilon=1/1000\) this proves existence of a consumed prime for every sufficiently large \(B\), independently of the pole, because \(h(X)\le\gamma H/2+O(1)\) and \(H\ge4\log B\). If \(X\ne m\), the successful-slot implication gives \(R_c\le h(X)+\log(1+|m|)+O(1)\). The strictly positive absorption margin is
\[
 9/8-13\delta-(17/8+\delta)\gamma/2
   =201665/5312016.
\]
Hence \(H\ll1+\log(1+|m|)\), and the trace-index and binary-power bounds give \(m^2\ll1+H\). Thus \(H\) is uniformly bounded, contradicting \(H\ge4\log B\) for all sufficiently large fixed \(B\).

## 3. Completeness, including the dyadic squareclass

For nonzero integral \(X=m\) take \(A=[m]R\). Use the retained simultaneous prime supplier for the twelve distinct positions \(a\pm1,a\pm2,a\pm3,-a\pm1,-a\pm2,-a\pm3\); include the fixed position data and the support of \(a\) in the temporary preparation set. The same primitive reference preparation gives \(H=[h]R,U=[hm]R\), with synchronized formal depths at the two intended slots. The relative formal logarithm errors give positive cleared comparison errors there (at depth \(d\), slope errors have valuation at least \(3d\)). At a selected simple prime \(v_p(c)=-1\). Avoid the two slope-square equalities in preliminary point neighborhoods, as they are finite fibers of nonconstant multiplication maps. The guard then holds at every point-prefix character.

At foreign integral slope primes outside the preparation set both contact polynomials are units and \(c\) integral. At negative slope valuation outside that set,
\[
 G_6(a+z)-G_6(a-z)\sim12az^5,\qquad c\sim 4a/z.
\]
Its valuation is positive even, using the actual square-denominator prime-pattern slope and the temporary support exclusions (not a general assumption on witnesses). The same asymptotic holds at all fixed prepared places and positive real infinity.

At the dyadic place of \(K\) normalize \(v_\rho(\rho)=1\). The [odd-coset dyadic calculation](../../../models/compression_20261202/README.md) gives \(v_\rho(x(A))=0,\ v_\rho(y(A))=3\) for odd \(m\); for even nonzero \(m\), \(A\) lies in the formal group of depth at least three, since \(2R\) has depth three. Writing \(s=S_A=s_0+s_1\rho\), the unequal parity of the valuations of \(s_0^2,2s_1^2\) gives \(v_2(T)=1+v_\rho(s)\). Thus in the odd case \(v_2(T)=4\); since \(B\equiv7\bmod8\), \(\beta\) is divisible by eight and \(a=16+\beta^4+T^4\) is a dyadic square. In the even case \(v_2(T)\le-2\), so \(a=T^4(1+(\beta^4+16)/T^4)\) is again a dyadic square. As in [final.md](final.md), selected primes are \(1\bmod8\), and the deep prescribed square denominator makes \(z\) a dyadic square. It follows that \(c\sim4a/z\) is a dyadic square of arbitrarily deep even valuation.

Use the even-valuation product, reciprocal gate and exact field-denominator clearing of the parent. At the prepared places the bounded raw tests give \(W\to1\), normalizer \(t\to1\) and physical pole \(e\sim7c\). At the foreign primes the parent's parity argument applies. The physical pole has positive real interval, square reduced denominator and squareclass seven at the required dyadic depth. The retained BB theorem supplies its two ordinary parameters and finite terminal root. Zero is handled by the outer factor \(X\).

## 4. Exact degree prescription

Use exactly the three slope point blocks, weighted filtration, rank-four algebra, nonzero point generators and bounded-prefix selector of the parent. The six field numerator/denominator pairs in the displayed order have weight bounds
\[
 (2,0),(2,0),(2,2),(4,2),(2,0),(6,4).
\]
The last pair is obtained by clearing the two alternate slope denominators, each of weight two. Retain the formulas
\[
 L=Q_c^6\prod d_i^{m_i},\quad
 N=\prod(Q_cd_i^{m_i}+P_cN_i^{m_i}),\quad
 J=\operatorname{Nm}N+\operatorname{Nm}L,\quad
 K_0=Q_cJ+P_c\operatorname{Tr}(N\bar L),
\]
\[
 q^2=\mathcal R=(K_0^2-7P_cQ_cJ^2)(Q_c^2v^4-49P_c^2)(Q_c^2w^4-49P_c^2).
\]
The parent's consumed-prime argument excludes \(J=0\) and \(K_0=0\) at a rational character with a terminal root; no new guard is needed. The polynomial \(H_c-A_c\) is odd in \(z\), with weight at most \(5\cdot8+1=41\). Hence \(P_c,Q_c\) have weights at most 89,96. The product bounds give
\[
 L,N:588,\quad J:1176,\quad K_0:1272,\quad
 \mathcal R:2936,\quad q:1468.
\]
Take the terminal envelope \(L_0r_0^{734}\) by the parent rule. The other six envelopes have total weight 18, so the separator weight is 1486. The guard \(G=G_0P_cQ_c\) has weight at most 193. With rank 128 the exact determinant \(X\det(I-YG M_\Omega)\) therefore has degree at most
\[
 \boxed{1+128(1+193+1486)=215041}.
\]
Clear fixed rational coefficients and divide by content. The count is unchanged: input, six slope coordinates, one contact slope, two pole parameters and one selector. The construction is an exact finite prescription; the coefficients and sufficient numerical shift have not been evaluated.

The [exact replay](verify_symmetric_slope.mjs) checks 320 difference identities (including torsion translates), ten canonical dyadic slope cases, twelve field-clearing cases and both degree ledgers. These checks supplement, but do not establish, the inherited arithmetic theorems. All references and source qualifications are those explicitly identified in the parent and [final.md](final.md).
