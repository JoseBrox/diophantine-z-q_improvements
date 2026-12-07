# One definite quaternion with guaranteed semilocal integrality and moving-prime growth

2026-12-07. Extend the [definite contact receiver](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/66c8e26d3ef2b127df2cc28133c32d5ff4cd8c86/papers/elliptic_divisibility/definite_contact_receiver_20261207/README.md) on the same [14-coordinate high-precision base](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e5f487d52362004a8e08d50c88d489b663c5bc78/papers/elliptic_divisibility/high_precision_receiver_20261207/README.md). **Partial exactness, not a global 16-variable definition.** All retained arithmetic premises apply; no new conjecture is used for the following local and restricted statements.

## 1. Guarantee the coefficient at an arbitrary finite set

Fix any finite set S of rational primes before the input. Take a negative integer a which is a nonsquare unit at each odd p in S and satisfies a=5 mod 8 if 2 is in S. CRT supplies such a. Put b0=-product_{p in S} p. Then the quaternion (a,b0) is definite and division at all p in S, by the unramified quadratic norm criterion (also at 2). It may ramify elsewhere.

For fixed positive integers M,L, let q_m=x([m]P+(0,0))<0, m=1,...,M, using the rational carrier E:y^2=x^3-2x, P=(9/4,-21/8). Let S0 contain S,2 and the prime supports of a,b0. Choose a fixed positive integer m0 so divisible that [m0]W_j is in an arbitrarily deep prescribed formal disk at each p in S0, for **every** nonzero j. Such an m0 exists because E(Q_p) is compact, a sufficiently small formal disk is an open subgroup of finite index, and multiplication by the exponent of the quotient sends the entire cyclic subgroup there. The same holds for all the finitely many doubles. This is a fixed multiplication, not a new quantified index.

Set x_k=x([2^k m0]W_j), and put
$$b=b_0\prod_{m=1}^M(1-q_m/x_0)\prod_{k=0}^{L-1}(1+2/x_k^2).$$
All x_k are nonzero squares over Q and positive over R. Thus b<0, and fixed multiplications are rational functions of x(W_j) (division polynomials), with no new ordinary coordinates. Every factor is arbitrarily close to 1 uniformly in j at S0 by increasing m0. Require in particular that b/b0 be a local square, v_p(b)=v_p(b0), and v_p(1+b^2)=v_p(1+b0^2) at S0. These finite open conditions are possible because b0 and 1+b0^2 are nonzero. The quaternion (a,b) is therefore division at every p in S for every rational cyclic witness, and definite at infinity. Unlike the unnormalized contact product, the actual coefficient has *fixed depth one* at S, not merely its squareclass.

## 2. A single trace with an odd/even separation

Choose a positive rational square ell supported at S0 with sufficiently large even valuations there. Define
$$t_a=\frac{2(1+a)}{1-a},\quad \lambda=\frac{-\ell b}{1+b^2}>0,\quad \tau_a=1-aX^2,$$
$$\mathcal F=K_0\tau_a^D(b^2+b^{-2})(g_j^2-a),\qquad
T=t_a+\lambda X^{2d}-(\mathcal F/g_c)^2.$$
Here d,D,K_0 are positive fixed integers. The central discriminant t_a^2-4=16a/(1-a)^2 is nonzero of class a. At S0 its class persists under sufficiently small local perturbations. Choose ell so large locally that for all j and each integer X, lambda X^{2d} lies in such a neighborhood, with room for an additional sufficiently small term. The valuation of lambda at S is the fixed odd positive integer v_p(ell)+1. Choose d so that 2d>max_{p in S}(v_p(ell)+1), and D>=d. If S is empty the maximum condition is vacuous. The archimedean constant K_0 can be increased freely.

Append just
$$T^2-4=a U^2+b V^2-ab W^2.$$
With U as one monic finite quadratic root and V,W as the two added ordinary coordinates, the finite-root selector of the base has rank at most 4096 per main branch. All rational expressions are guarded by the usual denominator localization; x_k,b,g_c,1+b^2 and 1-a are nonzero. No additional ordinary witness is required for fixed multiplications, lambda or the trace. All finite coefficients are fixed before the input.

At every division place the norm-one trace T and its central value t_a are integral. The perturbation term -(mathcal F/g_c)^2 has even valuation. At p in S, if X is polar then v(lambda X^(2d))=v(lambda)-2d(-v(X)) is negative odd. Its minimum with the square term is negative and cannot tie. This is impossible. We obtain **exact p-integrality at every prescribed prime in S**, with no height comparison, uniformly in all rational witnesses.

## 3. Moving contact charge, including even input depths

Outside a fixed exceptional set containing S0, the parent exceptions, prime divisors of m0, and the finite contact collision set, a moving division prime has a nonsquare unit and v_p(b) odd. Indeed the odd-prime Hilbert symbol is determined by (a|p)^v_p(b). At such a prime v_p(lambda)=|v_p(b)| is odd. Hence the same separation forces both perturbation terms integral; writing t=(-v_p(X))_+, one obtains
$$|v_p(b)|\ge 2dt,\qquad -v_p(g_c)\ge -v_p(\mathcal F)\ge 2Dt+2|v_p(b)|.$$
Here 1-aX^2 is a norm with valuation -2t, and g_j^2-a has valuation 2min(v_p(g_j),0)<=0 since a is a nonsquare unit. The b^2,b^-2 terms have unequal valuations. Thus there is no missing unit-cancellation case. This inequality includes even input pole depths.

The normalized contacts give the same odd-depth support as before because the removed x factors are global squares. More explicitly, on a translate contact there is exactly one factor of positive odd depth d_p, and x_0 is a unit. The reduction of [m0]W_j is epsilon([m]P+(0,0)), with epsilon determined by the ordinate. Exclude the finitely many primes at which such fixed translated points collide, have zero ordinate, or their fixed doubles reduce to zero, infinity, or a torsion contact. Then the other factors are units and v_p(b)=d_p. Doubling the difference and comparing its formal logarithm with W_c gives
$$v_p(c)-v_p(m_0j-\epsilon m)\ge 2Dt+2|v_p(b)|-d_p.$$
The difference index is nonzero: otherwise the difference would be the rational nonzero 2-torsion, which is not formal at an odd good prime.

On a torsion contact at level k, d_p=v_p(x_k^2+2)>0. Earlier factors are units, the next x_{k+1} has depth 2d_p at zero, and all later x coordinates have valuation -2d_p. The normalized torsion factors have valuations d_p at k, -4d_p at k+1 if that level occurs, and zero otherwise. The translate factors are units on this contact after excluding the finite collisions. Hence v_p(b)=d_p or -3d_p, in particular |v_p(b)|>=d_p. The point [2^(k+2)m0]W_j is formal of depth d_p, so comparison with the same multiple of W_c gives v_p(r)>=2Dt+2|v_p(b)|-d_p. When there is no contact all valuations of the factors are even, so there is no other moving ramified case. This proves, in both cases,
$$\log|c|\ge (2D+2d)L_R,\qquad L_R=\sum_{p\in R}(-v_p(X))_+\log p,$$
where R is the actual exterior division-contact set. This uses the full depths, not the radical, and is supplemented by the unconditional integrality at S.

## 4. Real bound and ordered completeness

At the real division place |T|<=2 and |t_a|<2. Since 0<lambda<=ell/2, mathcal F is positive and its factors b^2+b^-2 and g_j^2-a are bounded below by positive constants. Therefore
$$|g_c|\gg (1+X^2)^{D-d/2}.$$
The constant depends only on the fixed parameters, not on j,c,X. By the same fixed CM elliptic-logarithm bound as in the prior receiver this gives (D-d/2) log(1+X^2) <= K_E log B+O(1).

For integer completeness take the prepared input X and scalar first. Choose W_j sufficiently deep at the required finite places and arbitrarily near the real identity as permitted by the original diagonal preparation. This can be done in a fixed divisible progression. Fix W_j and hence b,lambda,mathcal F. At S0 the chosen ell makes the first perturbation small. At every exterior odd division prime lambda X^(2d) has positive valuation (or is zero) and the central discriminant is a unit, so it too preserves the nonsquare class there. Now choose W_c among divisible multiples of W_j, arbitrarily deep at all the finitely many division places and the old scalar places, and satisfy the following real neighborhood. For X nonzero, the real target x_c=mathcal F^2/(lambda X^(2d)) makes T=t_a; take a sufficiently small open neighborhood of that target. As W_j approaches the real identity, b tends to b0, lambda tends to its fixed positive value, and mathcal F is asymptotic to a positive constant times g_j^2 for this fixed input. Thus x_c is arbitrarily large, with |g_c/g_j| arbitrarily large. This verifies the inherited real smallness requirements for the scalar tests simultaneously; the target lies strictly on the positive identity component above sqrt(2). For X=0 one can instead take c arbitrarily near the real identity. Density of a nonzero integer multiple of P on the real identity circle, along with the finite congruence progression, realizes the neighborhood with strict |T|<2. The square perturbation is as small as desired at the finitely many finite division places. The discriminant of the actual trace is consequently nonsquare at every division place. The quadratic embedding theorem gives actual rational U,V,W. Proceed to aggregate, ordinary prime choices and mixed pole realization after both carrier points have been fixed. This is the ordered completeness under the original assumptions; the finite root compiler is the existing guarded rational-character construction.

## 5. Exact scope of the gain

The same 16 coordinates now give exact semilocal integrality on **any prescribed finite S**, without consuming a second quaternion or increasing the free-witness count; moreover actual moving division places still charge the full even or odd input depth. For a false main-branch tuple the high-precision comparison bounds log B by an arbitrarily small fixed positive coefficient times H=h(1+X^2), plus O(log(2+H)). The two real/finite charges prove exclusion of all sufficiently large false tuples whenever log(1+X^2)+2L_R>=theta H, for any chosen theta>0 after fixing sufficiently large D and ordinary precision. The finite deletion of bounded-height nonintegers is the inherited unrestricted-degree guard. In particular every false input with denominator supported in S is rejected outright (also when the archimedean contribution is small). No global moving-prime fraction is proved. The pointwise local obstruction in the companion note explains why a proof of universal coverage must use global information on actual rational witnesses, not just local squareclass implications. No promotion to an unconditional 16-variable record is made.

A fixed algebraic expression for the additional two-coordinate test, with its finite choices, is specified above; the full finite-root polynomial has not been expanded. The proof is symbolic. The checker verifies the exact parity/minimum and normalized-contact valuation identities on integer profiles; it does not assert global soundness. See the accompanying check.py. 
