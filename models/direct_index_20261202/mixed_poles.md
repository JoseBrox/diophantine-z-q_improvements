# Norm descent and three-parameter simultaneous poles (2 December 2026)

This continuation improves the [20/22 direct-index models](README.md) to **19/21 total variables** at unrestricted degree, under the same arithmetic interfaces and the simultaneous mixed-class theorem of the current 22/24 integer definitions. It also simplifies the finite coset chart for the quartic compiler. Both improvements use the same signed injective code, including zero.

## 1. Two rational norm squares identify the entire odd coset

Retain \(K=\mathbb Q(\rho),\rho^2=2,a=3-\rho,E:y^2=x(x-a)(x+a),R=(1+\rho,2\rho)\). On the finite non-torsion locus replace the two field-square equations of the previous domain by
\[
 \operatorname{Nm}_{K/\mathbb Q}(x)=-b_1^2,\qquad
 \operatorname{Nm}_{K/\mathbb Q}(x-a)=-b_2^2,\qquad b_i\in\mathbb Q.
\]
These are two quadratic rational equations. The conditions exclude all finite two-torsion: for \(x=0\) the second norm is \(7>0\); for \(x=\pm a\) the first norm is \(7>0\). Neither norm can be zero on a surviving point.

To see why no torsion translates or even indices survive, compose the two-coordinate Kummer map \((x,x-a)\) with the two rational norms, modulo rational squares. On the generators of \(E(K)/2E(K)\) this gives the following exact squareclasses:
\[
\begin{array}{c|cc}
 O&1&1\\
 (0,0)&1&7\\
 (a,0)&7&1\\
 (-a,0)&7&7\\
 R&-1&-1
\end{array}
\]
Indeed at a root the Kummer entry for its own factor is the product of the other two factors (the usual regularized Kummer map), so the row for \(0\) uses \(-a^2,-a\), that for \(a\) uses \(a,2a^2\), and that for \(-a\) uses \(-a,-2a\). The norms of \(a,x(R),x(R)-a\) are \(7,-1,-4\), respectively. The two independent torsion bits 7 and the sign bit from \(R\) make the norm Kummer map injective on the eight classes, by the retained group description. The requested class is precisely \(R+2E(K)\). The domain is unchanged and the signed ordinate still determines the point uniquely.

The unrestricted finite algebra now needs only two rational quadratic stages rather than two rank-four field-square stages per label. In the literal quadratic compiler the two rational roots cost two coordinates, saving two per label. The domain alone has quartic width 8: the two free ordinate components, fields \(x,x^2\) and the two norm roots, with rows \(x^2=X_2,\ x X_2-Dx=y^2\) and the two norm constraints.

## 2. A constant common squareclass with no extra scalar point

The existing [simultaneous mixed-class theorem, §§1–2.5](../../papers/pole_parameters/mixed_class_simultaneous_20261125/README.md) gives a three-parameter pole predicate for two inputs \(d_1,d_2\). It excludes negative odd valuations of either input at odd primes, and is complete on the prepared classes described there. The 20/22 model's two first contact lists can be prepared for that theorem without adding an integer-value scalar or any ordinary coordinate.

Use the same translated contacts, shifts \(s_1,s_2\) and function \(\phi(b)=b/(1+b^2)\) as in the direct-index manuscript. At 7, \(\phi(b)\) is integral for every rational \(b\): for an integral \(b\), \(-1\) is a nonsquare modulo 7; for a nonintegral \(b\), \(v_7(\phi(b))=-v_7(b)>0\). All ten fixed contacts are 7-integral. The difference of positions from two distinct lists has negative even 7-adic valuation, equal to \(-2\) or \(-4\), because the shifts have those distinct negative valuations. Real separation is already ensured by the fixed shifts and \(|\phi|\le1/2\).

Choose the fixed avoidance modulus in the simultaneous Gaussian supplier to include every non-7 prime dividing the fixed-for-this-tuple nonzero position differences and denominators, and all fixed exclusions below. The exact all-sign supplier used in the mixed-class source §3 gives each rational selected prime \(p\equiv1\bmod8,\ p\equiv3\bmod7,\ p\equiv1\bmod M_1\) for the coprime-to-7 avoidance modulus \(M_1\). Its exact linear factorization gives \(p'-p=\pm(c_p-c_{p'})D_0^2w^2\) at positions \(c_p,c_{p'}\). As in that source, quadratic reciprocity now gives \((p'/p)=(-1)^{v_7(c_p-c_{p'})}=1\) across different lists. No condition on within-list symbols is required. Write \(A,B\) for the products of the ten distinct selected primes of lists 0 and 1. They are coprime, \(>1\), and all factors are \(1\bmod8\).

Write \(e_0,e_1\) for the *physical* product-pole arguments of the direct-index manuscript, not just for their contact rational functions. Their exact squareclasses are \(7A,7B\): the ten linear factors supply exactly their assigned primes times a square, the tenth power denominator is a square, and all detector scaling is a square. The real and fixed-place limiting value of each physical argument is \(112/10201\). Prepare the inputs to the simultaneous predicate as
\[
 d_1=(33/7)e_0(m/H)^2,\qquad d_2=(33/7)e_1(n/H)^2 .
\]
Here \(H=101^4=104060401\) and \(m,n\) are selected from the fixed menus below. The desired common class is \(J=33=3\cdot11\), with \(J\equiv1\bmod8\) and both factors \(3\bmod8\). The squarefree classes are exactly \(JA,JB\). Include 3 and 11 in the avoidance modulus, so mutual symbols between \(J,A,B\) are all positive by reciprocity and the cross-list calculation. At 3 and 11 the physical prepared \(d_i\) have positive odd valuation; at 7 the division by 7 is harmless (the limit of the physical \(e_i\) has valuation one); at 2 the inputs have class 1 and positive even depth at least four. At every other fixed preparation prime the limit and the square multipliers give no negative odd valuation. At nonselected unprepared primes the squareclass/valuation calculation from the preceding proof applies. The inputs have square reduced denominators, and both are real in \((0,1)\).

## 3. Fixed exclusive-marker menus

Take \(q_1=17,q_2=41\) and \(M=q_1^2q_2^2=485809\). Use
\[
 m_\ell=13448+\ell M,\qquad n_\ell=2890+\ell M,\qquad0\le\ell\le10.
\]
Both menus are strictly between 0 and \(H\). At the fixed limiting input \(d_*=528/10201=(33/7)(112/10201)\), direct integer modular arithmetic gives, for every \(\ell\),
\[
 \begin{split}
 v_{17}(1-d_*(m_\ell/H)^2)&=1,&v_{41}(1-d_*(m_\ell/H)^2)&=0,\\
 v_{41}(1+d_*(n_\ell/H)^2)&=1,&v_{17}(1+d_*(n_\ell/H)^2)&=0.
 \end{split}
\]
The two marker places can be prepared simultaneously to sufficient depth before the prime choices. This persists for the actual \(d_i\). All numerators, \(H\), their nonzero within-menu squared differences, and the marker primes are in the fixed exclusions. Consequently the 11 squares in either menu are pairwise distinct and nonzero modulo every selected prime.

At each opposite-list prime the corresponding \(d_i\) has even valuation. If negative its complement has even valuation; if positive its complement is a unit. If zero at most one menu member makes that complement nonunit, by the distinct squared residues. Ten opposite-list primes therefore exclude at most ten menu choices. Choose a remaining \(m,n\); both exclusive marker conditions still hold.

Now let \(k_1,k_2\) be the positive squarefree representatives of \(1-d_1,1+d_2\), respectively. They are odd and \(1\bmod8\) by dyadic preparation. They are coprime to \(JAB\), because at every own-class prime the input has positive odd valuation and its complement is a unit, and the opposite classes were removed by the menus. The markers give a prime exclusive to each complement. For \(p\mid j_i\) with \(j_1=JA,j_2=JB\), the complement is congruent to 1, so \((k_i/p)=1\). At a prime \(q\mid k_i\) the input is a unit: negative valuation of an input is even and positive valuation would make the complement a unit. Thus \(d_1\equiv1\bmod q\) or \(d_2\equiv-1\bmod q\), giving the required symbols \((j_1/q)=1\) or \((j_2/q)=(-1/q)\). This verifies *all* the mixed-class theorem's hypotheses for the actual physical inputs. Its §2.5 supplies the three ordinary parameters \(r,a,b\) and three finite quadratic roots.

## 4. Soundness, fixed coefficients and counts

For arbitrary rational solutions take the finite disjunction over the 121 menu pairs. Use the three-parameter predicate of mixed-class §1 with the displayed \(d_1,d_2\), instead of the two independent product poles. Its local obstruction excludes negative odd valuations of each \(e_i\) outside the fixed support of its nonzero multiplier. Enlarge the consumed-prime exclusions by all such fixed supports, **not** by any variable-dependent denominators. The local comparison of the direct-index proof and its height contradiction are literally unchanged. Choose \(H\) in the *height estimate* of the preceding manuscript sufficiently large for the enlarged fixed exclusions (it is unrelated to the menu denominator denoted by \(H\) here), and specify its fixed coefficient \(C\) by §3 of that manuscript. The specified route is still effective under the same effective height inputs. No dependence of \(C\) on the represented tuple or menu branch is allowed.

For each branch adjoin the three finite square roots of mixed-class §1, instead of two independent terminal roots; guard its denominators and nonzero conditions. Apply the same finite-algebra encoder to the norm-domain stages, point stages and pole stages. For the three-contact version the third independent product pole is unchanged. The product of the 121 branch polynomials is one integer polynomial on the same coordinates (no new branch-selection variable). The ledger is
\[
 6\text{ free}+8\text{ private point}+1\text{ slope}
 +3\text{ simultaneous pole}+[0\text{ or }2]\text{ independent pole}
 +1\text{ encoder}=\boxed{19\text{ or }21}.
\]
Thus the auxiliary widths are 13 and 15 for either operation. The domain width remains 3. The 20/22 version with independent Bhargava–Burungale poles is retained separately if the additional simultaneous-class rank criterion is not used. No new abc or OM assumption is added. Neither variant numerically optimizes degree.

The new simultaneous-pole step uses the existing mixed-class theorem's analytic rank criterion (Tian–Yuan–Zhang genus sums / Smith determinant formulation, with the exact source audit linked there). Its status is inherited, not independently upgraded. The original pole arguments still use Bhargava–Burungale v2. The exact menu computation is replayable by the following self-contained Python code (only integer arithmetic).

    H = 101**4
    M = 17**2 * 41**2
    for p,q,sign,r in [(17,41,-1,13448),(41,17,1,2890)]:
        for i in range(11):
            m = r+i*M
            N = 10201*H**2+sign*528*m*m
            assert 0 < m < H
            assert N % p == 0 and N % (p*p) != 0 and N % q != 0

The 22 marker checks were executed using independent exact BigInt arithmetic. These checks are finite; the mathematical argument, not the checks, establishes completeness and soundness under the retained arithmetic premises.
