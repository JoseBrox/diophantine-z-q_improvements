# Direct index models without integer-value extraction

**Theorem (2 December 2026).** Subject to the inherited rank-one, compatible prime-pattern/recurrence, modular contact-height, aggregate height and Bhargava–Burungale pole inputs specified below, the ring of integers has a dimension-two Diophantine model with ambient relation widths at most **20** (ineffective general parameters) and **22** (computably specified parameters), unrestricted degree. Neither ordinary abc nor the additional odd-mass conjecture is used. This is a new application of the direct-index tester v111, not a proof of its arithmetic premises.

## 1. Signed, zero-safe domain

Write \(K=\mathbb Q(\rho)\), \(\rho^2=2\), \(a=3-\rho\), \(D=a^2\), \(E:y^2=x^3-Dx\), \(R=(1+\rho,2\rho)\), \(P=2R\). Retain the group description \(E(K)=\mathbb Z R+E[2](K)\) of the [v65/v131 source](../../undecidability/shared_comparison_v131/README.md). For \(n\in\mathbb Z\) set
\[
 A(n)=[2n+1]R,\qquad \iota(n)=(y_0(A(n)),y_1(A(n))),\quad y=y_0+\rho y_1.
\]
Every such point is finite and non-torsion. Unlike the encoding by \([n]P\), zero needs no exceptional chart. The coset \(R+2E(K)\) is exactly this collection, not the collection including torsion translates.

For a proposed \(y\in K\) take the monic equations
\[
 x^3-Dx-y^2=0,\qquad \alpha^2=x/x(R),\qquad
 \beta^2=(x-a)/(x(R)-a).
\]
The usual two-coordinate Kummer map for \(y^2=x(x-a)(x+a)\), off the two-torsion, is \((x,x-a)\) modulo squares, with kernel \(2E(K)\). The equations themselves exclude all affine two-torsion: \(x=0\) makes the second ratio negative at \(\rho=+\sqrt2\); \(x=-a\) makes the first ratio negative there; \(x=a\) makes the first ratio have rational norm \(-7\), not a square. Thus the equations characterize exactly \(R+2E(K)\). At the distinguished real embedding both ratios being squares imply \(x\ge a>0\). The function \(x\mapsto x^3-Dx\) is strictly increasing on \([a,\infty)\). Hence a fixed signed \(y\) has at most one possible point of the coset. This proves injectivity, including negative labels. Constants are the two fixed rational components of the ordinates of \(R,3R\). Equality is coordinate equality on the domain.

The ambient domain has unrestricted width **3**: the two free rational coordinates of \(y\), and one finite-algebra encoder (Section 5). Without that encoder its quartic width is **10** by taking the additional fields \(x,x^2,\alpha,\beta\) (8 coordinates) with the cubic rewritten using \(x^2\). See the quartic continuation for a smaller chart.

## 2. Shared local comparison of three labels

For three free ordinates reconstruct the points \(A_i\) by Section 1. Set \(m_i=2n_i+1\), so the two desired residuals are
\[
 \Psi_+(m)=m_1+m_2-m_3-1,\qquad
 \Psi_\times(m)=(m_1-1)(m_2-1)-2(m_3-1).
\]
They vanish exactly for addition and multiplication of the represented integers. If \(B=\max(1,|m_1|,|m_2|,|m_3|)\), both absolute values are at most \(10B^2\).

Use one reference \(H\) and three numerator points \(U_i\) on \(E(K)\), each given by its two ordinary ordinate components and a finite monic cubic for its abscissa. Set \(H'=H-P,\ V_i=U_i-A_i\) by the guarded affine difference formulas. Require every point used in the comparisons finite with nonzero abscissa and ordinate, and guard the chord denominators and logarithm denominators. These guards are realizable by Section 4. Put \(f(Q)=1/x(Q)\), \(z(Q)=-x(Q)/y(Q)\). Take the truncated relative formal logarithm \(\ell=\ell_4\) defined in [v111, §3](../../undecidability/direct_index_transfer_v111/README.md). For odd unramified good primes outside the fixed coefficient exclusions it agrees with the actual formal log to relative precision \(p^4\) on the formal subgroup. Define
\[
 r_i=\ell(z(U_i))/\ell(z(H)),\quad
 r'_i=\overline{\ell(z(V_i))/\ell(z(H'))}.
\]
We use the full half-index \(\nu([j]R+T)=j/2\), with \(T\in E[2](K)\).

For each contact argument \(t\), use exactly v111's ten contacts \(\Theta_0=(2+\Theta)\cup(4+\Theta)\), \(\Theta=\{0,-1/2,-1,1/2399,-32/407\}\), \(\delta=t+1\), \(u=G(t)/\delta^{10}\), \(G=\prod_{\theta\in\Theta_0}(t-\theta)\). Guard \(G,\delta\) and all displayed denominators. The raw tests are
\[
 f(H), f(U_i), \overline{f(H')},\overline{f(V_i)},\quad
 (2r_i-2r'_i)/u^3,\quad\Psi(2r_1,2r_2,2r_3)/u^3 .
\]
Divide each test by \(\delta^2\), calling the results \(C_j\). As in v111, put
\[
 D_j=C_j^2/(1+uC_j^2),\quad W=\prod_j(1+D_j^2/u),\quad
 V_*=\operatorname{Tr}(W^{-1}),\quad d=7u,\quad
 e=d[16/(101(1+u)V_*)]^2.
\]
The independent pole predicate is \(q^2=(1-e)(v^4-d^2)(w^4-d^2)\), with \(v,w\) ordinary rational variables and \(q\) finite. Require the physical \(e\ne0\). All formulas and guards are those of v111 §4, with the displayed changed raw tests.

At a consumed prime \(p\) (positive odd valuation of \(u\) outside the fixed exceptional set), the elementary local argument of v111 forces every raw test positive in the same slot. For clarity: the pole excludes negative odd valuation of \(e\); if \(\mu=v_p(u)>0\) is odd, \(v(D_j)=\max(2v(C_j),-\mu)\) and each factor of \(W\) has valuation \(\le0\). The trace inequality gives \(0<v_p(e)\le\mu+2\max_{\rm slots}v(W)\). In a maximizing slot all \(D_j\), hence all \(C_j\), are positive. Therefore the reciprocal tests place the points in the required formal groups, and the difference and residual tests hold modulo \(p^4\).

Write \(h=\nu(H)\), \(j_i=\nu(U_i)\). The exact formal-logarithm ratios are \(j_i/h\) and \((j_i-m_i/2)/(h-1)\) since multiplication by an integer kills the torsion and puts the generator into the formal group. Nonzero formal points have nonzero half-index. Multiplying the relative precision congruences before assuming any ratio integral gives
\[
 h(2r_i)\equiv2j_i,\quad(h-1)(2r'_i)\equiv 2j_i-m_i\pmod{p^4}.
\]
Here the half-integers are integral at odd primes. Subtract, using the comparison test, to get \(2r_i\equiv m_i\bmod p^4\). Thus each consumed prime satisfies \(p^4\mid\Psi(m)\), even for arbitrary rational solutions with coincident contact primes. If the residual is nonzero, \(M(t)^4\le10B^2\), where \(M\) is the consumed radical.

## 3. Global height gap and fixed coefficient

Use the positive translated unweighted aggregate
\[
 U+\rho V=\sum_{i=1}^3(x(A_i)+a)+20.
\]
Both embeddings are at least 20 even when the conjugate abscissas are negative. The v131 torsion-sum argument applies to three finite points: the two-contact route uses its ineffective trace input \(B^2\le K_0(1+h(U))\); the specified route its effective unweighted torsion-sum theorem \(B^2\le K_0(1+h(U)+h(V))\). This is the general finite-point version, not the positive-square-abscissa specialization of v111. See [v62](../../papers/effective_sums/effective_torsion_sums_20261117_v62.tex) and v131 §4 for the arbitrary-length constants and retained individual duplication bound.

Put \(\phi(b)=b/(1+b^2)\). For reduced \(b=A/B\), its denominator \(A^2+B^2\) is coprime to \(AB\). Hence \(h(\phi(b))=\log(A^2+B^2)\ge2h(b)\), including \(b=0\). Take
\[
 t_0=\lambda,\quad
 t_1=\lambda+s_1+\phi(U+C),\quad
 t_2=\lambda+s_2+\phi(V),\quad
 s_1=20+67/7^2,\quad s_2=40+67/7^4 .
\]
Use the first two or all three arguments. Here \(C>1\) is a fixed positive integer, not a variable. As \(|\phi|\le1/2\) the translated contact lists are disjoint. Since \(U\ge20\), \(\log C\le h(U+C)\) and \(h(U)\le2h(U+C)+\log2\).

The ten-contact input of v111 §2 gives \(h(t)\le H M(t)^3\), with computable \(H\) after enlarging the fixed exceptional set. Write \(L=\max h(t_j)\). From the preceding height identities and the inequality for subtraction, there are fixed integer constants \(K_1,b_1\ge1\) independent of \(C\) such that
\[
 B^2\le K_1(1+L),\qquad \log C\le L+b_1 .
\]
For example \(b_1\) may exceed the heights of the two fixed shifts plus 3, and \(K_1=10K_0(b_1+2)\) suffices. For a nonzero residual, \(L\le H(10B^2)^{3/4}\le10HB^{3/2}\). Consequently \(B^{1/2}\le K_1(1+10H)=J\) and \(L\le10HJ^3\). Take \(C=2^{2(10HJ^3+b_1+1)}\) with all constants rounded upward to integers. This contradicts \(\log C\le L+b_1\) using \(\log2>1/2\). The specified route is thus an explicit finite coefficient recipe, not an unexplained sufficiently large real parameter. No Lucas certificate, external input scalar, or unproved bounded-index condition is introduced.

## 4. Completeness

For any true integer triple choose \(A_i=[m_i]R\). Fix the translated contact positions before using the retained prime-pattern/CRT input. Choose the reference as \(H=[h]P\), numerators \(U_i=[hm_i]R\), hence \(V_i=[(h-1)m_i]R\). The compatible half-generator-annihilation version of the prime supplier and recurrence from v131 §5 ensures simultaneously at the selected primes that \([h]R\) is formal at one slot and \([(h-1)]R\) formal at the other. The fixed-place and real neighborhoods of a preliminary reference can be taken to avoid all finitely many zeros and poles of the rational point, difference and log functions. Since every \(m_i\ne0\), these exceptional points are finite; the group maps in question are nonconstant. The supplier allows the required fixed-place denominator and real preparation, and avoids the prime divisors of all fixed nonzero contact differences, denominators, and \(m_i\). All canonical reference and numerator charts then exist. The log ratios give \(2r_i,2r'_i\equiv m_i\bmod p^4\), so each intended contact has positive tests when \(v_p(u)=1\).

This is exactly the v111 §6 product-pole preparation: at each assigned prime \(W\equiv1\) in the successful slot, the other inverse slot has residue zero or one, \(V_*\) is a unit and \(v_p(e)=1\). Away from assigned and fixed primes the exact ten-linear-factor prime pattern gives even valuation of \(u\), hence of \(e\). At the fixed prepared places and really the slope tends to infinity, \(u\to1\), all tests divided by \(\delta^2\) tend to zero, and \(e\to112/10201\). This limit lies in \((0,1)\), is in the dyadic squareclass of 7 with valuation 4, and has square reduced denominator. The approximation includes 101 and every prepared denominator prime. Thus each independent prepared normalized product-pole theorem supplies \(v,w,q\). No extra variables stand for the selected primes, the coefficient \(C\), or the reference index.

## 5. Exact unrestricted polynomial prescription

For a monic polynomial of degree \(b\) over \(K\) tensored with a rational coefficient algebra, adjoin \(X,Y\) satisfying the polynomial and its conjugate, respectively. Conjugation of \(K\) interchanges \(X,Y\); take the invariant algebra with rational basis
\[
 X^iY^i,\quad X^iY^j+X^jY^i,\quad \rho(X^iY^j-X^jY^i)\quad (0\le i<j<b),
\]
where the diagonal elements have \(0\le i<b\). This is finite free of rank \(b^2\); after extending scalars to \(K\) the basis change is invertible. A rational character is equivalent to a \(K\)-valued root, because after base change \(Y\) is the conjugate of \(X\). This works over each preceding finite algebra, including nonreduced specializations. Clear fixed rational denominators; for a variable denominator in a monic equation use the monic scaling of [the joint finite-algebra encoder](../../undecidability/papers/joint_finite_algebra_encoder.tex), guarding that denominator at the selected character.

Apply this to the seven cubic point equations (three free labels, three numerator points, one reference), the six coset square equations, and the two or three terminal rational square roots. Evaluate all rational tests as guarded numerator-denominator pairs and apply the joint encoder to the product guard. This gives one exact integer polynomial per operation, as a finite determinant prescription, not an expanded expression. The finite roots do not count as ordinary existential coordinates; the encoder does. Ledger:
\[
 6\text{ free label components}+8\text{ auxiliary point components}
 +1\text{ slope}+2c\text{ pole parameters}+1\text{ encoder}
 =16+2c.
\]
For \(c=2,3\) this is 20 and 22; the auxiliary widths are 14 and 16. The degree is finite but not optimized or numerically bounded here. Domain width 3 follows from the same invariant-algebra construction with a single cubic and two square stages. This gives both ambient addition and multiplication and a Diophantine model. It therefore supplies interpretation bounds too.

## Dependencies and limitations

The precise inherited arithmetic interfaces are the full rank-one description, half-generator compatible Gaussian prime supply and recurrence (v131 §5 and its cited v65/v78 sources), the full-domain ten-contact modular estimate (v111 §2), the aggregate trace or effective torsion-sum bounds (v131 §4), and the prepared normalized product pole (v111 §6, v88). In particular the latter invokes M. Bhargava and A. Burungale, [arXiv:2611.16130v2](https://arxiv.org/abs/2611.16130v2), Lemma 2.2/Theorem 2.3. See [audit and bibliography](../README.md). The Kummer kernel assertion is the standard full-rational-two-torsion 2-descent; compare the Kummer coordinates in [the project's simultaneous pole source](../../papers/pole_parameters/mixed_class_simultaneous_20261125/README.md). Neither the external arithmetic theorems nor the full historical construction are independently reproved here. The determinant recipe is not a degree-four compiler. A model does not itself give the subset of actual integer rational numbers: a further Diophantine bridge from an external rational input to its exact signed elliptic index is needed. No new defining-polynomial record follows.
