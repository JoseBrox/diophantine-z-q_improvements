# Cubic Pell amplifier, terminal specialization obstruction and reciprocal transfer

This continuation of [the nine-contact source](README.md) keeps its arithmetic premises, seven point bases and ineffective fixed M. The new Pell discrepancy has degree three, and ordinary comparison precision 37 suffices. We also prove an exact obstruction to the most direct one-parameter terminal specialization, and a complete simpler reciprocal gate in the existing eleven-variable ordinary-abc source. The local shared-cover transfer to the earlier general circuit is stated separately from its unproved global realization.

## 1. Encode the Pell coefficient, not its argument

Keep the input beta = X^2, the scalar contact coordinate b = 2401+343 beta, and the same three-factor r0, normalization, finite branch lists and nine-contact Selmer construction. Set

$$
g(Y)=21952Y^2+307950Y+1080001,\qquad \gamma=g(X^2).
$$

For every rational X, gamma is integral if and only if X is integral. Indeed, at a denominator prime p put e=-v_p(X)>=1. For p other than 2 and 7 the leading term has valuation -4e, strictly smaller than the other two. At p=2 the two nonconstant valuations are 6-4e and 1-2e; they cannot tie (2e=5 has no integral solution), and their minimum is negative. At p=7 the valuations are 3-4e and -2e; they cannot tie and the minimum is again negative. The constant term is integral. Thus at every denominator prime gamma is nonintegral. The converse follows from the integer coefficients.

Use the same root points N,T,Z, but replace the intended index n=beta by n=gamma. Exclude n=0,1,-1 (three fixed point exclusions, replacing the former exceptional labels). Put

$$
\begin{aligned}
D(n)&=n^2-1,\qquad u=t-nz+1,\\
\Delta_3(n,t,z)&=(t+1)^2-2nz(t+1)+z^2-1\\
&=u^2-D(n)z^2-1.
\end{aligned}
$$

The latter equality is a polynomial identity, including negative n,t,z. The new discrepancy is an integer polynomial of total degree three, with no change in point count. In the scalar list replace only z_E(T)/z_E(Z)-beta by z_E(T)/z_E(Z)-gamma. In the ordinary list replace the Pell residual by Delta_3(L_1,L_2,L_3), the input residual by L_1-gamma, and the former tag 73 by 37 wherever it occurs, including the logarithm truncation. Keep scalar tag 25 and input tag 13. The core retains all original exceptional primes; reducing tags does not require deleting any of them.

For a positive odd scalar contact of b, beta is p-integral and b is congruent to 0,1 or -343/32 outside the fixed coefficient/difference primes. The identities of the parent imply g(beta)=1 or -1 modulo p at each of these three contacts. Neither this assertion nor the height estimate requires gamma to be integral globally.

## 2. Soundness and completeness

Use B=max(1,|n|,|t|,|z|), z in MZ minus zero. The initial scalar extraction gives h(beta) << 1+|z|^(24/25). Each ordinary contact of either slope supplies both residual divisibilities with the new tags. The same trace-height and scale-height inequalities as in the parent imply, if Delta_3 is nonzero,

$$B^2\ll 1+B^{72/37}+B^{24/25}.$$

Both exponents are strictly below 2. As all constants are independent of X,M, the fixed sufficiently large M forces Delta_3=0. The guarded integer D=n^2-1 is positive nonsquare, so the Pell lemma with a0=|n| gives a positive exponent j with |z|>=2^(j-1), and v_p(z)=v_p(j) at p>=5 dividing D.

At any odd scalar contact outside the fixed height exceptions the revised scalar test gives t/z integral and congruent to gamma modulo p, and p^25 divides z. Hence u congruent to 1 modulo p and u+1 a unit. The identity

$$
\frac{t}{z}-n=\frac{u-1}{z}=\frac{(n^2-1)z}{u+1}
$$

shows n congruent to gamma modulo p. Since gamma is congruent to plus or minus one at this contact, p divides D. Consequently the scalar contact radical to power 25 divides j. The same five-contact height bound yields h(beta) << 1+j^(24/25), and h(gamma) <= 2 h(beta)+O(1).

For gamma != n set J=|num(gamma-n)|. The two ordinary contact estimates give

$$
B^2\ll 1+J^{24/13}+B^{24/25}.
$$

Absorption for sufficiently large B and J <= (1+B) exp(h(gamma)) yield log B << 1+h(gamma) << 1+j^(24/25). Together with log B >= (j-1)log 2 this bounds j and then B by fixed constants. A final fixed increase of M forces n=gamma, and the integrality-reflecting substitution proves X integral.

For every nonzero integer X, set n=gamma>=2. Choose arbitrarily deep Pell witnesses using the positive norm-one unit n+sqrt(n^2-1), with u=1 and z=0 modulo the inherited preparation modulus K0. Set t=nz+u-1; then t,z positive, and the same ratio identity prepares the new scalar quotient at every required finite place, including the bad and ramified places by deep formal logarithms. All three roots are fixed before the nine contact primes. Their unbounded aggregate height supplies the same Faltings choice of scale. The nine-contact graph depends only on the scalar squareclass support, scale and contact positions, not on the choice of index encoding. The remaining ordered witness proof and the one terminal BB equation are unchanged, with the smaller formal tags. The input factor handles X=0 as before.

The exact finite prescription is the parent compiler with these replacements; no additional ordinary coordinate or extra finite root is introduced. There are still 20 total variables. This is a degree-three *source discrepancy*, not a degree-three defining polynomial. The final determinant degree and coefficient height have not been optimized. All inherited arithmetic qualifications remain.

## 3. Why direct merging of two Pell comparison numerators fails

The three-way ordinary comparison is simultaneous. A fixed nontrivial word

$$[a]U_1+[b]U_2+[c]U_3+[d]H=D_0$$

with at least one of a,b,c nonzero and with D0 fixed after the three roots are fixed cannot preserve the original cofinal prime-selection preparation for arbitrarily large integer inputs. At each selected primary place all four points on the left are formal; a fixed nonidentity D0 is formal at only finitely many places. Thus cofinality forces D0=O. At the conjugate places use the shifted points V_i=U_i-[64]P_i, V0=H-[64]P. Cofinality then forces [64](aN+bT+cZ+dP)=O. The carrier is torsion-free, hence an+bt+cz+d=0.

If b is nonzero, eliminate t in Delta_3 and multiply by b^2. The leading coefficient of z^2 is c^2+b^2+2nbc, a nonzero polynomial in n (including c=0). Outside its finitely many roots, all coefficients have polynomial size in n and the integer leading coefficient has absolute value at least one. Cauchy's bound gives |z| <= C(1+|n|)^D for fixed C,D. If b=0,c nonzero, z is already affine in n. If both vanish, n is fixed. But in canonical complete witnesses n=g(X^2) and the scalar conditions with Delta_3=0 give h(beta) << 1+j^(24/25). As |X| tends to infinity, h(beta)=2 log|X| and log n=4 log|X|+O(1). Thus j >> (log n)^(25/24), and log|z| >= (j-1)log 2 exceeds every fixed multiple of log n. This contradicts the polynomial bound. The same argument applies to a fixed finite menu of such words by choosing a cofinal subfamily.

This excludes literal identification and fixed-word reconstruction of a Pell numerator within the inherited cofinal preparation, without assuming that arbitrary accepted numerators are global multiplication points. It does not exclude nonlinear correspondences, a different prime-selection order or a different two-label amplifier. No point coordinate is deleted.

## 4. One terminal parameter: exact criterion and counterexample

The BB v2 terminal equation with its second parameter specialized to zero is equivalent to

$$Y^2=(1-b)(b^2-s^4),$$

where here b denotes the positive prepared terminal input, not the scalar contact coordinate. Let 0<b<1, with square reduced denominator, v2(b)>=3 and positive squarefree part j congruent to 7 modulo 8, as in [Bhargava–Burungale v2, Lemma 2.2](https://arxiv.org/abs/2611.16130v2). Write b=j q^2 and 1-b=k r^2 with j,k positive squarefree and q,r rational nonzero. If k=1, s=0 works. Otherwise gcd(j,k)=1 by the valuation argument of that lemma. The specialized equation has a rational solution if and only if the congruent-number curve

$$E_{jk}: y^2=x(x-jk)(x+jk)$$

has a nontorsion-or-nonzero-ordinate point with x in -k Q^times^2 (equivalently, a point with x in k Q^times^2 and y nonzero, by translation by (0,0)). Indeed put Y'=Y/r. Then Y'^2=k(b^2-s^4), so x=-k s^2/q^2 and y=k s Y'/q^3 satisfy the displayed elliptic equation. Conversely these formulas reconstruct s,Y from the indicated squareclass. When k>1, s=0 cannot solve the equation; y=0 at s nonzero would force s^2=b, impossible since j is nonsquare.

The criterion need not hold on the entire BB prepared domain. Take

$$b=\frac{2160}{5041}=15(12/71)^2,\quad 1-b=\frac{2881}{5041},\quad jk=15\cdot43\cdot67=43215.$$

This has all BB preparations: denominator 71^2, v2(b)=4, j=15 congruent to 7 modulo 8, and k=2881=43*67. To exclude the positive x-class k on E_43215, translate by (D,0), D=43215, if necessary to make the valuation of x-D at 2 even. This switches x-class k and j, preserves x>D, and flips that valuation parity because x'-D=2D^2/(x-D). Then the positive classes of x and x-D are products of primes of D: odd primes outside D have even valuations by the three-factor equation, and the 2-adic parities are even. For the latter, x has odd squarefree class already and x-D was normalized.

The necessary normalized equations at the four primes p=3,5,43,67, with row-sum-zero additive Legendre matrix A and y_p=[-1/p], z_p=[2/p], are

$$Au=\operatorname{diag}(y)v,\qquad Av=\operatorname{diag}(y)v+\operatorname{diag}(z)u.$$

These are obtained by local torsion translations to even valuations and the residue unit conditions, exactly the local argument in BB v2 Lemma 2.4; that argument at odd primes does not require D congruent to 5 modulo 8. In detail the translated x and x-D have unit squareclasses d(u)D^{u_p}(-1)^{v_p} and d(v)D^{v_p}(-1)^{v_p}2^{u_p}, respectively; taking their unit Legendre bits gives the equations. We use only necessity, not a rank assertion. The exact data are

$$
A=\begin{pmatrix}1&1&0&0\\1&1&1&1\\1&1&0&0\\1&1&1&1\end{pmatrix},
\quad y=(1,0,1,1),\quad z=(1,1,1,1).
$$

For either u=(0,0,1,1) or u=(1,1,0,0), Au=0, so v_3=v_43=v_67=0. Then Av is either the zero or all-one vector, while the second right side equals u. Neither is possible. This proves the claimed absence of rational witnesses when one terminal BB parameter is zero, despite the full two-parameter BB equation being soluble. The counterexample is not claimed to be an actual input of the shared-cover detector. It excludes a universal use of that specialization, not all one-parameter poles. A proof on the actual prepared family, or a different pole predicate, is needed for 19 total variables.

## 5. Completed abc reciprocal transfer without a cover coordinate

Use exactly the existing [eleven-variable asymmetric source](../../conditional_few_variables/six_test_sum_20261125/asymmetric_degree.md), including its contact weight c=P_c/Q_c, u=1/c, six tests C_i and exponents m_i. Keep its nonzero guards. In place of its reciprocal normalizer with Nm(W)+1, put

$$
W=\prod_i(1+c C_i^{m_i}),\qquad \Theta=\operatorname{Tr}(W^{-1}),\qquad
e'=7u/(u+\Theta)^2.
$$

This is the direct shifted reciprocal-trace mechanism of the shared-cover method with the foreign negative-odd-u case explicitly repaired. No additional genus-one cover is needed for this already single-source abc circuit.

At every good prime where v_p(u)=nu is odd, all factors of W have nonpositive valuation at either slot and the inverses are integral with residue 0 or 1. This is because each nonzero c C_i^{m_i} has odd valuation, by the parent even-valuation proof. If nu>0, the terminal exclusion of negative odd e' gives v_p(u+Theta)<nu/2. Hence v_p(Theta)<nu/2, and one slot has v(W^{-1})<nu/2. Since every inverse factor has nonnegative valuation, each does so there. Thus m_i v(C_i)>nu/2 for every test, precisely the original local implication. The same denominator-sensitive abc height argument gives X integral.

For canonical witnesses at selected simple contacts, nu=1 and all six tests pass in one slot with v(c C_i^{m_i})>0. The inverse product there is 1 modulo p, the other is 0 or 1, so Theta is a unit at the selected odd split prime. Consequently e' has positive odd valuation. At a foreign prime with nu<0 odd, the integral Theta cannot cancel u, so v_p(e')=-nu>0. At an even-valuation prime outside the fixed exceptions the parity of e' is even. At fixed places and at real infinity c tends to zero, W tends to 1 and e'=7c/(1+c Theta)^2 is asymptotic to 7c. The parent dyadic squareclass and positivity preparations persist. Therefore the exact same BB theorem proves completeness, without any extra arithmetic assumption. The old contact estimate guarantees existence of a consumed prime uniformly, independent of the terminal equation, so all denominators W and u+Theta are nonzero on any accepted character: W nonzero by odd parity at that prime; u+Theta=0 is excluded by the cleared equation below.

For an exact integral finite prescription, retain L,N from the parent so W=N/L, but use J'=Nm(N) instead of J=Nm(N)+L^2 and K'=Q_c J'+P_c L Tr(N). Use the same terminal radicand with J',K' replacing J,K0. Indeed e'=7P_c Q_c J'^2/K'^2. At a consumed prime J' nonzero, and if K'=0 the first radicand factor has odd valuation while the two quartic factors have finite even valuation, so the terminal square cannot exist. The converse is by the same scaling of the terminal parameters as in the parent. The bounds for J',K' and the finite envelope, guard and selector weights are no larger than before, hence 304001 is still a valid degree ceiling. This removes the L^2 term in the norm normalizer and the need for its separate nonzero proof, but does not reduce the variable count or claim a smaller numerical degree bound.

## 6. General two-scale transfer: exact local interface

For the [22-variable selective general source](../mixed_class_simultaneous_20261125/selective.md) keep its raw scalar rho, contact factors R_0,R_1 and actual old physical inputs e_i=4 rho R_i/Tr(W_i^{-1})^2. All old guards are retained. The source squareclasses satisfy [e_i]=[rho R_i]. Consider the Sun–Li cover with a_s=rho, a_0=-R_0, a_1=-5R_1 and its local merger (8.1)–(8.7). As tests take e_0,e_1 with tag one in the scalar source and e_i with tag one in the corresponding ordinary source, all group gates 1.

Outside the fixed exceptions (including 5), an odd valuation of e_i forces precisely one of rho,R_i to have odd valuation. Proposition 8.1 then forces v_p(e_i)>=1, using the scalar or ordinary test respectively. Therefore the single terminal square-denominator equation for the merger implies all old exterior negative-odd exclusions. This is a universal local implication for arbitrary rational guarded cover points, including simultaneous odd patterns, and the old integer soundness argument applies. The merger is an exact rational-function interface, not a claim that the cover itself has rational points.

On old canonical data the odd supports of rho and R_i are disjoint, and the old preparation gives positive odd e_i at all the indicated active odd primes. This supplies the correct odd-support sign, but not all the quantitative active-test depths of Section 8.2; these, the core constraints and global rational covering class still need proof. Deep movement only suppresses inactive clipped tests. The old prime pattern uses even-degree contact products with square denominator and prescribed common avoidance characters, unlike the new graph's distinguished nonsquare denominator support and independently chosen cross bits. In particular R_0 is a dyadic square in that old preparation, whereas the new Selmer graph explicitly requires its dyadic class 6. The prescribed coefficient-five graph cannot simply be substituted on those witnesses. Both a redesigned normalization/prime pattern and an ordered core preparation are necessary for complete transfer. Also, the current two-scale mixed-class pole already uses three ordinary parameters; a merger with one cover and two terminal parameters would tie that count, not beat it. A three-scale extension would require a further genus or a different grouping and has not been proved.

The proved reciprocal transfer in Section 5 and local interface above are independent of any proposed 19-variable record. The original 22/24 and 11-variable results retain their premises and counts.
