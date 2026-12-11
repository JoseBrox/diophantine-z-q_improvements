# Primitive denominator mass and Diophantine gcd on rank-one elliptic curves

We prove a Jordan-totient asymptotic for the logarithmic mass of primitive denominator primes of depth one. We then give a Diophantine test for \(\gcd(|h|,|u|)\mid g\) on the indices of three points of a fixed rational rank-one elliptic curve. The test uses no prime-pattern supplier. It does not identify an external rational input with an elliptic index.

## 1. Primitive primes of depth one

Let \(E/\mathbb Q\) be an elliptic curve in an integral short Weierstrass model, \(R\in E(\mathbb Q)\) a point of infinite order, \(O\) the identity, and \(S\) any fixed finite set containing the bad primes. Write \(x([n]R)=A_n/B_n^2\) in lowest terms, \(B_n>0\). At \(p\notin S\), \(v_p(B_n)>0\) exactly when the reduction order \(r_p\) of \(R\) divides \(n\), and then \(v_p(B_n)\) is the valuation of the formal parameter \(-x/y\) at \([n]R\). A prime is primitive at \(n\) if \(r_p=n\).

Normalize the canonical height by \(h(x(Q))=2\widehat h(Q)+O_E(1)\). Assume the rational-point truncated Vojta inequality on \((E,O)\), in the following precise form: for every \(\epsilon>0\) there is a constant \(C_\epsilon\) with
\[
  \sum_{\substack{p\notin S\\v_p(B_n)>0}}\log p
  \ge (1-\epsilon)n^2\widehat h(R)-C_\epsilon .             \tag{1}
\]
Indeed, \(K_E\) is trivial and the height associated with \(O\) is \(\widehat h+O_E(1)\); away from \(S\) the truncated count is the radical of the formal denominator. The ample error can be taken arbitrarily small. A proper exceptional subset on a curve meets the nontorsion orbit only finitely, so it only changes the constant.

**Proposition.** With \(J_2(n)=n^2\prod_{\ell\mid n,\ \ell\ {\rm prime}}(1-\ell^{-2})\),
\[
 \sum_{\substack{p\notin S,\ r_p=n\\v_p(B_n)=1}}\log p
   = \widehat h(R)J_2(n)+o(n^2)\qquad(n\to\infty).          \tag{2}
\]
In particular every sufficiently large \(n\) has such a prime outside \(S\).

**Proof.** Let \(L(n)\) denote the left side of (1). The upper bound \(L(n)\le\log B_n\le n^2\widehat h(R)+O_E(1)\) follows from the abscissa height. Thus \(L(n)=n^2\widehat h(R)+o(n^2)\), and \(\log B_n-L(n)=o(n^2)\). The logarithmic mass of good primes of depth at least two is at most \(\log B_n-L(n)\).

Writing \(Q(n)=\sum_{p\notin S,\ r_p=n}\log p\), we have \(L(n)=\sum_{d\mid n}Q(d)\). Möbius inversion gives
\[
 Q(n)=\sum_{d\mid n}\mu(d)L(n/d)
     =\widehat h(R) J_2(n)+o(n^2).
\]
For the error, given \(\epsilon>0\) bound the error in \(L(j)\) by \(\epsilon j^2+C_\epsilon'\) for every \(j\). The inverted error is at most \(\epsilon\zeta(2)n^2+C_\epsilon'\tau(n)\); now let \(\epsilon\) tend to zero. Discarding higher depths changes the mass by \(o(n^2)\). Since \(J_2(n)\ge n^2/\zeta(2)\), the last assertion follows. \(\square\)

The proof of (2) uses only \(L(n)=n^2\widehat h(R)+o(n^2)\), not its derivation from Vojta. For the square-abscissa carrier in the [prepared EDS construction](../prepared_eds_divisibility_20261120_v82.tex), one obtains the same asymptotic under its ordinary \(abc\) hypothesis. In its notation \(C_n^2+2B_n^4=A_n^4\), \(A_n>B_n\), and \(\log A_n=n^2\widehat h(R)+O(1)\). For arbitrary \(\epsilon>0\), \(abc\) bounds \(\log\operatorname{rad}(B_n)\) below by \((4/(1+\epsilon)-3)\log A_n-O_\epsilon(1)\), using \(|C_n|\le A_n^2\); the fixed prime 2 only affects the constant. This is the same input estimate with a free error, sharpening the fixed lower constant used there. The exact gcd of the integer denominators is standard and is not the Diophantine predicate below.

## 2. A prepared test for a square denominator

A nonzero \(b\in\mathbb Q\) has a square denominator if every negative valuation is even. We require this test only for scalars known to be integral at the fixed set \(S\) in the true case, and for which errors exhibit a negative odd valuation outside \(S\). Enlarge \(S\) to include \(2,3,5,7\).

Choose \(k\) from the signed palette
\[
  \{\pm1,\pm3,\pm5,\pm7,\pm2,\pm6,\pm10,\pm14\}.
\]
Adjoin one rational \(w\), put \(e=7kb(1-kbw^2)^2\), require \(e\ne0\), and test
\[
  Z^2=(1-e)(s^4-e^2)(t^4-e^2).                             \tag{3}
\]
By [Bhargava–Burungale, Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2), a solution gives a square denominator for \(e\); the converse holds if in addition \(0<e<1\), \(v_2(e)\ge3\), and the signed squarefree part is \(7\bmod 8\).

For a true \(b\), choose the sign and 2-adic class of \(k\) so \(kb>0\) and \(kb\) is a square in \(\mathbb Q_2\). The positive members of the palette represent every 2-adic squareclass. Weak approximation makes \(w\) close to inverse square roots at \(\mathbb R\) and \(\mathbb Q_2\), and integral at the odd primes of \(S\) and all odd primes where \(v_p(kb)\) is positive odd. Avoid exact zeros of \(1-kbw^2\). The real and dyadic preparations follow; away from 2 every negative valuation of \(e\) is even. In particular at 7 integrality of \(b\) and \(w\) ensures the fixed factor 7 causes no bad negative odd depth. Thus (3) has rational witnesses. Conversely if \(v_p(b)<0\) is odd at \(p\notin S\), then \(v_p(kbw^2)\) cannot be zero, so \(v_p(1-kbw^2)\le0\) for any rational \(w\), including \(w=0\). The valuation of \(e\) remains negative odd and (3) cannot hold.

## 3. Exact index predicates

Assume now \(E(\mathbb Q)\) has rank one and \(R\) generates the free quotient. All labels below are free indices, ignoring torsion. Fix one positive integer \(M\) that kills rational torsion, is beyond the threshold of (2), and sends the rational points into sufficiently deep formal subgroups at every \(p\in S\). Such an \(M\) exists since the formal groups are open of finite index in the compact local point groups; choose them deep enough that the formal logarithm is isometric. All point multiplications by \(M\) are fixed algebraic maps. We use \([Mh]R,[Mu]R,[Mg]R\) for the corresponding prepared points \(H,U,P\). A point of nonzero free index is nonidentity and has nonzero ordinate after preparation.

For reference, the scalar
\[
  b(H,U)=\frac{A}{(1+m_S B^4/A)^2},\qquad A=y(H),\ B=y(U),
  \quad m_S=\prod_{p\in S}p                                  \tag{4}
\]
tests \(h\mid u\) via (3). At \(p\notin S\) with \(v_p(A)\) odd, the two denominator terms have distinct valuations, 0 and odd. If \(A\) is integral then \(v_p(b(H,U))\ge v_p(A)\). If \(H\) is formal of depth \(a\) and \(h\mid u\), then \(U\) has depth \(b\ge a\), and the second term gives \(v_p(b(H,U))\ge24b-9a>0\). For even \(v_p(A)\), any negative valuation of (4) is even. At \(p\in S\), all points are formal and the second term has valuation \(1\bmod3\), so the denominator is nonzero and the same bound loses only 2. For false divisibility a depth-one prime of full reduction order \(M|h|\) from (2) has \(H\) formal and \(U\) nonformal. The second term has positive valuation there and \(v_p(b(H,U))=-3\). This is an all-pairs preparation of an intrinsic divisibility test. It is not a claim that elliptic index divisibility itself is new; see [v82](../prepared_eds_divisibility_20261120_v82.tex) and the [simultaneous prepared test](../joint_divisibility_one_pole_20261124/README.md).

**Theorem.** Under (1), the relation \(\gcd(|h|,|u|)\mid g\) is Diophantine on the three elliptic point arguments. Consequently the gcd up to sign and coprimality are Diophantine on the index carrier.

**Proof.** For nonzero \(h,u,g\), put \(A=y(H), B=y(U), C=y(P)\). Define
\[
  D_A=1+\frac{A^3}{m_S^2 B^4}+\frac{C^4}{m_S A^2},\qquad
  b_A=\frac{A}{D_A^2}.                                     \tag{5}
\]
Define \(b_B\) by swapping \(A,B\). Impose (3) on each scalar separately. With formal depths \(a,b,c\ge1\) for \(H,U,P\) at \(p\in S\), the three valuations in \(D_A\) are \(0,1,2\bmod3\). Consequently \(D_A,D_B\) cannot be zero. All other divisions in (5) are guarded or by nonzero values on the charts.

Let \(d=\gcd(|h|,|u|)\). At a good prime outside \(S\), write \(v=v_p\). If \(v(A)\) is even, \(v(b_A)\) is even. If \(v(A)\) is odd, the three denominator terms have distinct valuations modulo 4: \(0\), an odd class, and \(2\). Their minimum is then \(v(D_A)\). If \(A\) is integral, the first term gives \(v(b_A)\ge v(A)\). If \(A\) is formal and \(B\) integral, the second gives \(v(b_A)\ge-5v(A)+8v(B)>0\).

For true divisibility \(d\mid g\), in the remaining case both \(H,U\) are formal, and \(P\) is formal of depth \(c\ge\min(a,b)\). Indeed their common rank of apparition divides \(Md\), and the formal logarithm shows that \([Md]R\) has depth \(\min(a,b)\): the ratios \(h/d,u/d\) are coprime. The second and third denominator terms give, respectively,
\[
  v(b_A)\ \ge\ 15a-24b,\qquad v(b_A)\ \ge\ 24c-15a .
\]
Use the first when \(5a\ge8b\), and the second otherwise. The first is nonnegative in its range. In the second range, if \(a\le b\) the bound is at least \(9a\); if \(b<a<8b/5\) it is strictly positive. At \(p\in S\), all points are formal and the same depth-minimum argument applies within the chosen logarithm disk (the multiple \([Md]R\) belongs to that disk). No cancellation occurs by the modulo-3 test above. The displayed lower bounds increase by 4 and 2 respectively. Thus both scalars have square denominators and are integral at \(S\); Section 2 gives the terminal witnesses.

If \(d\nmid g\), choose a good primitive depth-one prime of \([Md]R\) outside \(S\). Its reduction order is \(M d\), so \(P\) is nonformal there. One of \(H,U\) has depth one; orient \(A\) to be that point. With \(b\ge1\) the depth of \(U\) in this orientation, the second and third terms of \(D_A\) have valuations \(12b-9>0\) and \(6+4v(C)>0\). Thus \(v(b_A)=v(A)=-3\). Section 2 rejects this orientation, proving soundness.

Zero labels are identified by \([M]Q=O\). If \(g=0\), the gcd divides \(g\) for all \(h,u\) (using \(0\mid0\)). If exactly one of \(h,u\) vanishes, use (4) and its identity branches for the other; if both vanish, accept only \(g=0\). Exact gcd up to sign follows by imposing also \(g\mid h\) and \(g\mid u\), with the same conventions. Taking \(g=1\) gives coprimality. These are finite disjunctions of guarded rational equations on charts, hence Diophantine over \(\mathbb Q\): clear denominators with inverse guards, use sum of squares for conjunctions and products for disjunctions. No low-width expansion or effective value of \(M\) is asserted. \(\square\)

Index addition with ordinary divisibility already gives an existential gcd-divides test by Bézout: write \(g=v+w\) with \(h\mid v\) and \(u\mid w\). Formula (5) avoids those two auxiliary elliptic points; no total-coordinate saving is asserted without compiling the scalar tests. The essential encoding in (5) is a three-term denominator whose valuations separate on odd inputs without a sign assumption. It certifies divisibility by the common index without ranging over common divisors. Unlike the [localized denominator gcd charge](../localized_gcd_20261204/README.md), it concerns ordinary indices of points on one curve; it does not implement that paper's localized all-depth budget.

Run `node check.mjs` to check the valuation arithmetic on exact finite boxes. The check is not a proof of (1) or of the global rational-point theorem behind (3).

## 4. A single terminal square test for the gcd condition

The two orientation tests of (5) can share one instance of (3). This uses the two scalar valuations at a false primitive witness, not a general operation on arbitrary parity predicates.

Use the names \(x=b_A\), \(y=b_B\) in this section only. Allow the signs of \(A\) and \(B\) independently; the denominator proofs and all valuations are unaffected, while the signs of \(x,y\) are the signs of \(A,B\). Choose \(q\in\{1,2\}\) and use one rational parameter \(z\) in
\[
  F=x\left(\frac{1+xz^2}{1+q^2 y z^2}\right)^2-y^3.        \tag{6}
\]
Guard the denominator and \(F\ne0\). For \(k\) in the **positive** palette \(\{1,3,5,7,2,6,10,14\}\), test (3) directly at \(e=kF\), without the additional rescaling parameter of Section 2.

For soundness take the false prime of Section 3 and write the two valuations of \(x,y\). If both depths are one they are \((-3,-3)\). Otherwise they are \((-3,15b-24)\), or the swapped pair, where \(b\ge2\) is the greater formal depth. Indeed in the reversed orientation of (5) the second denominator term has valuation \(12-9b<0\), uniquely minimal. At this prime \(q,k\) are units. In the first case the quotient in (6) has valuation zero: the two odd terms \(xz^2,q^2 yz^2\) have equal valuation, and neither can tie with 1. Thus \(y^3\) dominates with valuation \(-9\). If \(v(x)=-3\) and \(v(y)\ge6\), the numerator valuation of the quotient is \(\min(0,v(x)+2v(z))\), at most the denominator valuation. The first term remains a negative odd pole and dominates the integral second term. If \(v(y)=-3\) and \(v(x)\ge6\), the quotient's valuation is nonnegative, so \(y^3\) dominates with valuation \(-9\). These arguments also apply to \(z=0\). In all cases \(e\) has a negative odd pole and (3) rejects.

For completeness choose both \(x,y<0\), and choose \(q\) so \(x\ne q^2 y\). Their valuations are integral at \(S\) and either nonnegative or negative even at every other prime. At each prime of \(S\), choose \(z\) sufficiently small. In fact (5) in the true case has valuation at least 4 at every such prime: the first bound of Section 3 is nonnegative before the added 4, and in the second range the second bound is a strictly positive multiple of 3 before the added 2. Thus \(v_2(F)\ge4\) for the stated local choice. Choose a sufficiently small 2-adic ball with \(F\ne0\) and constant squareclass; this is possible since (6) is not identically zero. Select \(k\) so \(kF\) has 2-adic squareclass seven throughout that ball. At the real place \(F\) is positive at the positive zero of \(1+xz^2\), and tends to negative infinity on the side of the positive denominator root facing that zero. The roots are distinct by the choice of \(q\). Thus some open interval has \(0<F<1/14\).

Outside \(S\), at the finitely many places where \(v(x)\) or \(v(y)\) is nonzero, choose \(z\) sufficiently small unless \(v(x)=3v(y)<0\). With the small choice the quotient is a unit and negative depths cannot cancel. In the exceptional tie choose \(z\) sufficiently polar. Then the quotient has valuation \(v(x)-v(y)\), and the first term has valuation \(3v(x)-2v(y)=7v(y)<3v(y)\), which is negative even. At every remaining prime both \(x,y\) are units, so a pole of the quotient gives a negative even valuation of the first term, while otherwise \(F\) is integral. Weak approximation realizes these finite-place choices and the real interval simultaneously. Consequently \(kF\) satisfies the prepared sufficient conditions for (3).

Thus the rational scalar stage for nonzero indices needs one parameter \(z\) and the three terminal variables \(s,t,Z\), rather than two wrappers with four variables each. Finite choices cost no coordinates in an unrestricted-degree disjunction. This accounts only for the scalar stage; it is not a degree-four compiler or a count for a literal definition of \(\mathbb Z\).
