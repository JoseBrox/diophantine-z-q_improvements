# Arbitrarily precise local comparison on a rational rank-one elliptic curve

A single square-denominator test forces exact divisibility of two elliptic indices and compares their quotient with an external rational input at every odd denominator depth of the first point. The comparison precision can be increased without adding rational variables, and the resulting certificate uses six variables at unrestricted degree, including that input. **It does not define the integers:** the last section gives actual noninteger rational solutions at every prepared fixed anchor.

## Hypotheses and fixed choices

Take \(D>0\) integral and \(E:y^2=x^3-D^2x\) of rank one over \(\mathbb Q\), with \(P\) a generator modulo torsion. For example, [Bhargava–Burungale, Theorem 2.3](https://arxiv.org/html/2611.16130v2#S2) with \(j=7,k=1\) supplies such curves. Use their [Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2): for \(e\ne0\) a rational zero of
\[
 Z^2=(1-e)(s^4-e^2)(t^4-e^2)
\]
implies that \(e\) has square denominator. Conversely such zeros exist if \(e\) has square denominator, \(0<e<1\), \(v_2(e)\ge3\), and its positive square-free representative is \(7\bmod 8\). The converse uses their Theorem 2.3. We also assume either ordinary rational \(abc\) or rational-point truncated Vojta on \((E,O)\), where \(O\) denotes the identity. No simultaneous prime-pattern hypothesis is used.

Fix \(r\ge3\) with \(r\equiv3\bmod4\) and an integer \(J\ge\lceil3r/4\rceil\). Write \(\Lambda_J\) for the truncation through degree \(J\) of the formal logarithm in \(z=-x/y\). Fix a finite prime set \(S\) containing \(2,3,5,7\), all primes \(\le J+1\), and the divisors of \(2D\). Choose \(L\) even, killing rational torsion and putting \(R=[L]P\) in sufficiently deep formal subgroups at \(S\). These subgroups are open of finite index in the compact local point groups. Then \([L]E(\mathbb Q)=\mathbb ZR\), lying in the real identity component.

For \(n\ne0\) let \(a_{n,p}\) be the denominator depth of \(x([n]R)\): if \(x([n]R)=A_n/B_n^2\) is reduced with \(B_n>0\), it is \(v_p(B_n)\). Put \(H_n=h(x([n]R))\) and
\[
 L_n=\sum_{p\notin S,\ a_{n,p}>0}\log p .
\]
Under truncated Vojta, \(L_n=n^2\widehat h(R)+o(n^2)\), as in the [primitive denominator mass lemma](../primitive_index_gcd_20261211/README.md#1-primitive-primes-of-depth-one). On this model ordinary \(abc\) also suffices. Indeed \(C_n^2=A_n(A_n-DB_n^2)(A_n+DB_n^2)\) for \(y([n]R)=C_n/B_n^3\). The three factors are nonzero and pairwise coprime outside \(2D\), so each has even valuation there; the logarithm of the radical of their product is at most \(3H_n/2+O_D(1)\). Apply \(abc\) to \(A_n^2-D^2B_n^4=(A_n-DB_n^2)(A_n+DB_n^2)\), moving any negative term to the other side and dividing by the bounded common gcd. Its maximum size has logarithm \(2H_n+O_D(1)\) and its radical has logarithm at most \(L_n+3H_n/2+O_{D,S}(1)\). Therefore \(L_n\ge(2/(1+\epsilon)-3/2)H_n-O_{D,S,\epsilon}(1)\). The upper bound \(L_n\le \log B_n\le H_n/2\), the canonical-height identity and arbitrary \(\epsilon>0\) give the asserted asymptotic. Under either hypothesis
\[
 \sum_{p\notin S,\ a_{n,p}>1}(a_{n,p}-1)\log p=o(n^2).
\]
Möbius inversion of \(L_n=\sum_{d\mid |n|}\sum_{p\notin S,\ \mathrm{ord}(\overline R)=d}\log p\) gives primitive depth-one mass \(\widehat h(R)J_2(|n|)+o(n^2)\), with \(J_2(m)\ge m^2/\zeta(2)\): the inverted error is \(o(n^2)\) because \(\sum_{d\mid m}d^2\le\zeta(2)m^2\); the higher-depth mass is \(o(n^2)\) by the displayed estimate. In particular every sufficiently large \(|n|\) has a primitive prime of depth one outside \(S\).

Choose \(h_0>0\) beyond that fixed threshold and coprime to every prime of \(S\). Fix \(M>2h_0\) divisible by all primes of \(S\). In the progression \(h\equiv h_0\bmod M\), the depth of \(H=[h]R\) at each prime of \(S\) equals that of \(R\), by the formal logarithm. By making \(M\) more divisible by 2, the square class of \(y(H)\) at 2 is constant: multiplication on the deep formal group is continuous in the integer index and \(y([h_0]R)\ne0\). Fix \(K>0\) supported on \(S\) so \(c=K y(H)\) has positive valuation at every prime in \(S\), valuation at 2 at least 3, and class \(7\) in \(\mathbb Q_2^\times/\mathbb Q_2^{\times2}\). Such \(K\) is obtained by adjusting the powers of \(2,3,5,7\) for the specified class, then increasing all exponents by even amounts. These choices precede the input. No effective value of the primitive-prime threshold is claimed here.

## The comparison

Use witnesses \(T,V\in E(\mathbb Q)\) and form \(H=[ML]T+[h_0]R\), \(U=[L]V\). Then \(H=[h]R,\ U=[u]R\) for integers \(h,u\), and \(|h|\ge h_0\). Exclude \(U=O\); both \(H,U\) are then nontorsion. For \(X\in\mathbb Q\) let
\[
 F=1/x(U),\qquad \Delta=X-\frac{\Lambda_J(z(U))}{\Lambda_J(z(H))},\qquad
 W=1+cF^2+c^r\Delta^4,\qquad
 \tau=1+c/W,\qquad e=c/\tau^2 .
\]
Require all divisions to be defined and impose the square-denominator equation with scalar \(e\).

**Soundness.** If the certificate has rational witnesses then \(h\mid u\). Moreover, for every \(p\notin S\) with odd depth \(a=a_{h,p}>0\),
\[
 v_p(X-u/h)>\lambda_r a,\qquad \lambda_r=(3r-3/2)/4 .
\]
Indeed \(v_p(c)=-3a\) at such a prime. At all good primes in question \(v_p(x(U))\) is even: a negative valuation follows from the leading cubic term, a positive one from the linear term with unit coefficient, and valuation zero is even. The three terms of \(W\) thus have pairwise different valuations modulo 4 when present, represented by \(0,v_p(c),-v_p(c)\). Consequently \(v_p(W)\) is their minimum. Since \(v_p(e)=-3a-2v_p(\tau)\) is odd, it is positive by soundness of the test. Then \(v_p(\tau)<-3a/2\), so \(v_p(W)=-3a-v_p(\tau)>-3a/2\). The two nonconstant terms give
\[
 v_p(F)>3a/4,\qquad v_p(\Delta)>\lambda_r a.
\]
At a primitive depth-one prime of \(H\), the first inequality puts \(U\) in the formal kernel, so the exact reduction order \(|h|\) divides \(u\). Now write \(k=u/h\). At each odd depth of \(H\), formal logarithms give \(\log_E(U)=k\log_E(H)\). The truncation errors are at least \((J+1)a\): the coefficient of degree \(j\) has valuation at least \(-v_p(j)\) by integrating the invariant differential, and \(j-(J+1)\ge v_p(j)\) for \(j\ge J+1,\ p>J+1\). The denominator \(\Lambda_J(z(H))\) has valuation \(a\), so the ratio differs from \(k\) by an element of valuation at least \(Ja>\lambda_r a\). This proves the claim, with the convention \(v_p(0)=+\infty\).

**Ordered completeness.** For any nonzero integer \(k\) take \(X=k,\ T=[n]P,\ V=[k(h_0+Mn)]P\) and choose \(n\) so \(H\) approaches \((D,0)\) from the side \(y(H)>0\) in the real identity component. The infinite-order rotation by \([M]R\) is dense there, so \(c\) can be arbitrarily small and positive. Here \(W\ge1\) and \(\tau>1\), giving \(0<e<1\). At \(S\), all the points are formal, \(F\) and the logarithm ratio are integral, and \(W,\tau\) are units. For the ratio assertion choose the initial formal disk deep enough that \(\Lambda_J\) is isometric there; the depth of \(U=[k]H\) is at least that of \(H\). Thus the valuation and class requirements on \(e\) at 2 follow from those on \(c\) (division by a square does not change the class). At any odd depth \(a\) of \(H\) outside \(S\), the first nonconstant term of \(W\) has valuation at least \(a\), and the second at least \((4J-3r)a>0\). Hence \(W\) is a unit and \(v_p(e)=3a\). Where \(v_p(c)\) is even the valuation of \(e\) is even. Where \(v_p(c)\) is positive odd the same residue-class argument for \(W\) gives \(v_p(W)\le0\), hence \(\tau\) is a unit. These exhaust all primes, so \(e\) has square denominator and the global converse supplies \(s,t,Z\).

## Six variables for the certificate

The free variables are \(X\), one slope for each of \(T,V\), and \(s,t\). For a nonzero affine preimage with \(x\ne0\), its slope \(\sigma=y/x\) leaves only \(x^2-\sigma^2x-D^2=0,\ y=\sigma x\). These quadratics are monic and separable for rational slopes. We may restrict both preimages to \(x\ne0\): all soundness arguments remain valid and the completeness lifts use nonzero indices (omit \(n=0\)). On the finitely many rational charts for the fixed elliptic operations, every other quantity is a guarded rational expression in the five free variables and the two quadratic roots. All charts can be computed by finite branching on the usual line addition and doubling formulas, treating \(O\) separately. The remaining variable \(Z\) is also a finite square-root choice; a zero right-hand side gives the singleton \(Z=0\).

For clarity, the one-variable finite-algebra reduction here follows [Sun, §10](https://arxiv.org/html/2610.20691v2#S10). On each chart start with the rank-four algebra of the two monic quadratics. Cut out chart equalities by quotienting and invert the product of chart inequations and denominators to delete bad geometric factors. Over a rational specialization this is a finite reduced algebra, possibly zero. For the last square condition separate the factors where the radicand vanishes from those where it is invertible, adjoining \(Z=0\) or the separable quadratic respectively. There are at most eight geometric tuples. Finite pivot and zero tests give a uniform finite branching algorithm by linear algebra (one can localize by taking the stabilized image of multiplication by the product of inequations). All pivot and denominator conditions are recorded. For the resulting finite reduced algebra, a linear form \(x(T)+b x(V)+b^2 Z\) separates the tuples for some integer \(1\le b\le57\): each pair excludes at most two values. Use only separating choices, as tested by the nonzero discriminant of the characteristic polynomial. Its rational roots correspond to rational tuples, because a uniquely selected geometric tuple is fixed by Galois. A constant shift of 0 or 1 allows a nonzero rational root. If the monic polynomial is \(P(Y)=Y^d+\sum_{j=1}^d(N_j/B)Y^{d-j}\) and \(G\) is the product of remaining inequation numerators, the polynomial
\[
 1+\sum_{j=1}^dN_j B^{2j-1}G^j q^j
\]
is 1 when \(BG=0\); otherwise its roots correspond to nonzero roots of \(P\) via \(Y=(B^2Gq)^{-1}\). Encode branch equations by a sum of squares with this polynomial and take the product over branches, ignoring zero algebras. This uses the same sixth variable \(q\) throughout. Clear numerical denominators. No quartic degree is asserted.

## Height cost and the remaining obstruction

If \(X=A/B\ne k\) in lowest terms, the comparison implies
\[
 \log|A-Bk|\ \ge\ \lambda_r\sum_{p\notin S,\ a_{h,p}\ \mathrm{odd}}a_{h,p}\log p
             \ =\ \lambda_r\widehat h(R)h^2+o(h^2).
\]
Indeed each positive local valuation of \(X-k\) divides its reduced numerator, and the sum over odd depths differs from \(L_h\) by \(o(h^2)\) by the excess-depth bound. The error depends only on the fixed carrier, not \(X,k\).

There is no uniform upper bound for this numerator in the certificate. Fix any nonzero-index anchor as in completeness with \(0<c<1\). For every \(X\) integral at \(S\) and at the finitely many good odd-depth primes of this anchor, choose a nonzero integer \(k\) by CRT with \(v_p(X-k)\ge Ja_{h,p}\) at those odd-depth primes. The identical completeness calculation gives rational witnesses for this \(X\): only integrality was used at \(S\), and only depth \(Ja_{h,p}\) at each odd-depth prime outside \(S\). For example \(X=1/q\) passes for all prime \(q\) away from that finite set. Congruences at two independently fixed anchors have the same limitation, by applying CRT to the union of their finite prime sets. Any use of this comparison to recognize the integers needs an additional global restriction; the six variables above implement only the stated certificate.

References: Bhargava and Burungale, [*A Diophantine definition of \(\mathbb Z\) in \(\mathbb Q\)*, v2](https://arxiv.org/html/2611.16130v2), Lemma 2.2 and Theorem 2.3; Sun, [*86 unknowns for Hilbert's tenth problem over the rationals*, v2](https://arxiv.org/html/2610.20691v2), §§2 and 10; Silverman, [*The Arithmetic of Elliptic Curves*](https://doi.org/10.1007/978-0-387-09494-6), Chapters IV and VIII; Vojta, [*A more general abc conjecture*](https://arxiv.org/abs/math/9806171).

### The projection can be all of \(\mathbb Q\)

The parameters may be chosen so the projection of the six-variable certificate onto \(X\) is exactly \(\mathbb Q\). In fact for each fixed anchor with \(0<c<1\), its projection, under the soundness hypothesis, is precisely the set of rationals integral at the good odd-depth primes of that anchor. The first claim uses only the completeness input of Bhargava–Burungale, not \(abc\) or Vojta.

To arrange this, after choosing \(R\) add to \(S\) all primes of the reduced denominator of \(x(R)\). These are either in the original set or good primes \(>J+1\) at which \(R\) is already formal to adequate depth. Then choose \(h_0\) coprime to this enlarged set and choose \(M\) supported on it. In selecting \(K\), also require \(v_p(c)\not\equiv0\bmod4\) for each \(p\in S\). The depths are constant in the progression. After fixing the parities of the exponents of \(K\) for its square class at 2, addition of suitable even increments meets the new requirement at every \(p\); at 2 this gives \(v_2(c)\equiv2\bmod4\). For any \(X\), even a pole at \(S\), the first nonconstant term of \(W\) has strictly positive valuation there since \(U=[k]H\) is formal. The valuation of the second, if present, is \(r v_p(c)+4v_p(\Delta)\ne0\). Thus \(\tau\) is a unit at \(S\): \(W\) is either a unit or has negative valuation, and \(v_p(c)>0\). This removes the need for integrality at the fixed set in the completeness proof. Soundness gives the stated necessity at the odd-depth primes of each anchor; CRT on \(k\) gives sufficiency.

For any rational \(X\), let \(p\) range over the prime divisors of its denominator outside \(S\). The reduction order \(r_p\) of \(R\) is greater than one: \(R\) is not formal there by construction of \(S\). Impose \(h\equiv1\bmod\ell\) for each prime \(\ell\notin S\) dividing some such \(r_p\), in addition to \(h\equiv h_0\bmod M\). This is compatible by CRT because \(M\) is supported on \(S\). At primes \(\ell\in S\) the original progression already makes \(h\) a unit. Thus \(h\) is coprime to each \(r_p>1\), so \(H=[h]R\) is not formal at any of the denominator primes of \(X\) outside \(S\). The refined arithmetic progression of indices is still dense on the real identity circle, so \(H\) can be chosen with \(0<c<1\). Then \(X\) is integral at every good odd-depth prime of \(H\), and the preceding fixed-anchor lift supplies actual rational witnesses. Increasing the local comparison precision cannot by itself narrow the projection, even though it pushes every false quotient farther away in height.
