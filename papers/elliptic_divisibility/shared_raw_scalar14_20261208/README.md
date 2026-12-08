# Fourteen-coordinate simultaneous parity exclusion and full odd-depth charge

## Statement and scope

Continue the [14-coordinate odd-mass receiver](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/papers/elliptic_divisibility/scalar_odd_mass_20261207/README.md), itself using the mixed-carrier architecture (credit Carbon), the shared reference, and the simultaneous mixed-class pole theorem. The new normalization uses the *existing* two rational-carrier points. No new ordinary coordinate or finite root is needed. Retain all original group, ordinary comparison, aggregate and modular height, Gaussian prime supplier, simultaneous mixed-class and guarded finite-algebra encoder inputs with their original qualifications. No abc, OM, WM, or new uniform odd-mass lower bound is invoked.

For every fixed delta>0 there is a fourteen-coordinate polynomial (input included, unrestricted degree), admitting all integers, such that every accepted rational input a/b in reduced form has even denominator depth outside a fixed finite set E, and the number of accepted nonintegers of naive height at most H is O_delta(H^delta). The exceptional set E is fixed after choosing the parameters, not input-dependent. In fact the false inputs obey the full odd-depth charge below. Appending the independent finite-place Chatelet predicate, with two ordinary variables and one finite root, gives a sixteen-coordinate polynomial for which b is a square and coprime to every prime of any specified finite set S. These are simultaneous properties on the same polynomial projection, not a union of separate partial theorems. Neither polynomial is a global definition of Z.

## 1. Raw versus physical scalar

Keep x=a/b (b>0), G(x)=product_{i=0}^{465}(x-i), tau=1+G(x)^2=A/b^932, beta=1632*tau+845; gcd(A,b)=1. Use the original zero-product branch. Set

    T=(1224*(67^2+1))^2,
    q=T*beta*(beta-1)/((beta-2401)*(32*beta+343)),
    rho0=(7/9)^2*102^2*67^3*7*q/(1+7*q)^2,
    P=2*3*7*17*67*113*233, K0=P^8.

First clear the variable scalar denominator by a *square*, without introducing new finite-place defects. Write

    d(beta)=(beta-2401)*(32*beta+343)+7*T*beta*(beta-1),
    d0=d(2477)=1296672213985935496532,
    h=least positive inverse of d0/4 modulo P^3,
    R0=rho0*(h*d(beta)/4)^2
      =lambda*beta*(beta-1)*(beta-2401)*(32*beta+343),
    lambda=(7/9)^2*102^2*67^3*7*T*h^2/16.

Here d0/4 is an integer coprime to P, and lambda is a positive integer by the factors of T. In particular R0 is a positive integer for every integer x, not merely a rational number with square denominator. At every p in P the quantity h*d(beta)/4 is a unit congruent to 1 modulo p^3 on integer inputs: v_p(1632*(466!)^2)-v_p(d0)>=4, and d has integer coefficients. The exact seven margins, in the displayed order of P, are 925,459,152,57,12,8,4. This preserves the original scalar squareclass and required local preparations. Multiplying rho0 directly by an integral multiplier would be invalid in general: a positive odd valuation of the multiplier could change a negative even valuation of rho0 into a negative odd valuation. The square denominator clearing above repairs that defect before any raw scalar is used.

Fix an odd integer m>=5 and integer k>=3. For each of two sign branches sigma=+/-1 use ell_i=1+K0*(i+sigma*x), i=1,...,m. Define

    R=R0*tau*product_i ell_i,
    M=g_j^2/g_c,
    rho=R*(1-M^2/R^(2*k+1))^2,
    alpha_0=1, alpha_1=1+R*psi(V)^2, psi(V)=V/(1+7*V^2).

Here x(W_i)=g_i^2 on the original rational carrier, with g_j,g_c nonzero, and V is the unchanged mixed positive aggregate. The indices j,c and n are arithmetic labels, not quantified ordinary variables. The physical scalar is rho in the two mixed-pole factors and six ordinary tests; the raw scalar R is used only in the scale alpha_1. Keep the three scalar tests 1/x(W_j),1/x(W_c),z(W_c)/z(W_j) with tags 1,1,k+1. Retain all original denominators, guards, six ordinary tests, the two ten-contact lists and the three shared pole parameters. Also guard the ell_i, R, 1-M^2/R^(2*k+1) and alpha_1. The new formulas are rational expressions in existing coordinates, not new coordinates. For integer x use sigma*x>=0; for soundness both signs are permitted, with R possibly negative. The real positivity assumption is used only for the canonical integer witnesses.

The height h(R) is O_{m}(1+h(tau)), because R is a fixed rational function of x and 932h(x)=h(tau)+O(1). The potentially very high height of rho does **not** enter this estimate or the scale. This separation is necessary.

## 2. Local implication at every odd raw depth

Let E contain the fixed exceptional primes of the parent (including 2) and the extra primes in section 3. At p outside E with odd mu=v_p(R), put nu=v_p(M), s=2k+1. The two summands in 1-M^2/R^s have distinct valuations, since 2nu-s*mu is odd. Hence

    mu'=v_p(rho)=mu+2*min(0,2nu-s*mu) <= mu,
    mu' is odd.

R and rho have the same squareclass. When mu' is odd the scalar-unit argument uses only that alpha_1 has negative valuation or is 1 mod p, which follows from odd v_p(R). The disjoint contact/pole sets therefore give a unit contact weight R_i in at least one of the two scales. The mixed-class negative-odd pole exclusion forces mu'>0. In particular **every negative odd valuation of R is excluded**, independently of the depth or sign of M. No new exceptional moving primes are used.

At positive odd mu the parent's same successful-slot argument puts both rational points in the formal group and gives, with a_i=-v_p(g_i)>0 and r=|c|/gcd(|c|,|j|),

    v_p(r)=a_c-a_j>(k+1/4)*mu',
    nu=a_c-2*a_j.

Entry depths cancel in the isometric formal logarithm as in the parent. If 2nu-s*mu>0 then mu'=mu, and v_p(r)>k*mu. Otherwise mu'>0 forces 4nu>(2s-1)*mu, i.e. nu>(k+1/4)*mu. Since a_j>0, again v_p(r)=nu+a_j>k*mu. The normalization thus retains **full** odd-depth charge even when its physical valuation decreases. This is stronger than merely retaining the odd radical; increasing the exponent of R in the normalizer is essential.

At an ordinary contact prime with even v_p(rho), the old six ordinary comparison tests apply unchanged. With N0=num(tau-n) !=0 and Bmax=max(1,|n|,|c|,|j|), the old squarefree ordinary radicals M_i satisfy M_i<=|N0|*r^(1/(k+1)), since the physical odd primes still give v_p(r)>(k+1/4)*mu'>k, and hence v_p(r)>=k+1. (Only the weaker r^(1/k) is needed.) The mixed aggregate and ten-contact height estimates give Bmax^2 << 1+h(V) and h(t_i)<<1+M_i^(7/6). The new scale uses R:

    4 h(V) <= h(alpha_1)+h(R)+O(1),
    h(alpha_1)<=h(t_0)+h(t_1).

Thus on every noninteger input (so N0!=0),

    Bmax^2 << 1+h(tau)+(|N0|*r^(1/k))^(7/6).
    log Bmax <= (7k/(5k-7))*h(tau)+O(1)
             <= (21/8)*h(tau)+O(1).

The last follows from r<=Bmax, |N0|<=2*Bmax*exp(h(tau)) by absorption. All constants are fixed for the chosen parameters. We neither require uniformity in an anchor nor bound h(rho) by h(tau).

## 3. Fixed exceptions, exact parity and sparse count

Besides the parent's fixed exclusions and primes of P, T, 1632, 32 and lambda, include the prime factors of the nonzero four beta factors at beta=845. Include the primes of the nonzero pairwise root differences for each sign, and of the values of tau and R0 at each fixed root of ell_i. These evaluations are nonzero: beta>=2477 on the rational real axis, while tau>=1. All primes of numerators and denominators of these nonzero constants may be included without effective factoring in the mathematical specification. The resulting E is finite and independent of all witnesses and inputs.

At p outside E dividing b, with e=v_p(b)>0, v_p(tau)=-932e and v_p(beta)=-932e. Each of the four beta factors has that same valuation, so v_p(R0)=-3728e. Thus v_p(R)=-(4660+m)e, which is negative odd for odd e. Section 2 excludes these e completely. The earlier normalization q'/(1+7*q')^2 instead made such a negative valuation positive; it cannot give this exclusion by itself.

At exterior p dividing the numerator A or a linear numerator D_i=sigma*K0*a+(1+K0*i)*b, all the other factors and R0 are units, using the fixed exclusions and gcd(A,b)=1. In particular the supports of A,b,D_1,...,D_m are disjoint outside E, and v_p(R) is v_p(A) or v_p(D_i) there. Write O_E(d) for the product of p^v_p(d) over p outside E of positive odd depth in a nonzero integer d (absolute value for signed d). Section 2 gives the combined full-depth divisibility

    [O_E(A)*product_i O_E(D_i)]^k | r.

At false inputs it implies k*sum_i log O_E(D_i) <= (21/8)h(tau)+O(1). Also the signed squarefree representative of b is bounded by the fixed product of the primes of E.

Use the twist-dependent packing lemma of [the variable-bounds chat](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c9fe33c3490483b4d0acfad722ebc9e289f5bc2/papers/elliptic_divisibility/twist_height_gap_20261208/README.md). Each i occurs three times among the m cyclic windows of length three; a window W has at most 3/m of the total charge. For u=-sigma*x-1/K0, ell_i=-K0*(u-i), and the class of product_{i in W} ell_i is the class of b*product_{i in W}D_i. The bounded denominator squareclass and fixed exceptions therefore give

    |sf(product_{i in W}(u-i))| << H^(14679/(2*m*k)).

Here H=max(|a|,b), h(tau)<=932 log H+O(1); the factor -K0^3 changes the class only by a sign because K0 is a square. The m cubics are fixed split cubics with distinct roots, and h(u)<=log H+O(1). Apply the cited twist lemma to the finite union. The number of false inputs is O(H^(14679/(2*m*k))*(1+log H)^t) for a fixed t. Fix m,k large enough for the asserted delta. Window selection is purely an external argument, not an existential variable. No uniformity of t or implied constants as m,k vary is claimed.

## 4. Ordered integer realization

For any integer x, choose sigma*x>=0. The multiplier tau*product ell_i is a positive integer congruent to 1 at the fixed scalar places to the precision of the parent (at least p^2 and at least 2^3). This follows from G(x) divisible by 466! and K0=P^8. Thus R is a positive integer by the square-cleared integral polynomial R0, and v_p(R)=v_p(rho0) at the fixed scalar places. It preserves the dyadic class/depth, 3-depth 2, 7-depth 3, 67-depth 3, and both marker residues. In particular it has no negative valuations. The squareclass J of R/7 is the parent positive odd class congruent to 1 mod 8, prime to 7, containing 67.

Fix the input and R, and fix the root label n=tau. Prepare all finite places of odd R-depth together with the old finite preparation set and the marker places. Choose W_j along a divisible index progression sufficiently deep at these places. With j fixed, choose c a sufficiently divisible multiple of j; W_c can be made so deep that M=g_j^2/g_c is arbitrarily small at the prescribed places, and the scalar ratio z(W_c)/z(W_j) arbitrarily small. Then rho/R is arbitrarily close to 1 there, so all specified local scalar conditions are preserved. For clarity the needed smallness can be chosen using the fixed R and a compact/open neighborhood of R in each local field. The power 2*k+1 is fixed.

The real place must not use a limit M->0, since R can be large. Choose a fixed target rho_*=min(R/4,1/1000)>0, and let M_*=R^((2*k+1)/2)*sqrt(1-sqrt(rho_*/R))>0 in R. Choose j, still on its finite progression, sufficiently near the real identity with g_j positive and arbitrarily large. After fixing j, choose c on its required divisible progression with g_c near g_j^2/M_* (positive). This is an open real arc of the identity component once g_j is large enough; density of non-torsion multiples on that circle, also on any fixed congruence progression, gives the required c. The values of the three scalar tests then tend to zero in the large-g_j preparation, since g_c grows quadratically with g_j and z(W_c)/z(W_j) is asymptotic in absolute value to g_j/g_c. The target rho_* lies strictly between 0 and 1/167, and rho remains in a compact interval within that range. The finite preparation for c is compatible with the real arc. This meets the original smallness conditions at the real place uniformly for rho in that interval. Both points, rho and the aggregate are fixed before the comparison slope.

Since alpha_1=1+R*psi(V)^2>0 and alpha_1=1 mod49 (v_7(R)=3 and psi(V) is 7-integral), the two scaled lists retain the parent distinctness and even negative 7-adic cross-list difference valuations. Their real positivity also retains the old choice of positive large slope. The only required relation between alpha_1 and rho for the integer preparation is these scale properties: the local weights tend to 1 at polar slopes, with fixed scales, and the distinct-position Gaussian supplier is used after they are fixed.

Apply the parent's ordinary prime supplier and comparison preparations, including the supports of the fixed rho and scalar tests in the avoidance (with seven handled separately). The selected-prime terms and six ordinary tests are unchanged. At the old fixed places and every odd-depth scalar place use the parent's polar slope and reference CRT, so e_i=4*rho*R_i/Tr(W_i^(-1))^2 has the prescribed local class/depth and marker residues. Any newly created prime of rho with even valuation requires no scalar-depth preparation: away from the selected contact primes the exact factorization makes R_i even-valuation, and the trace denominator is a square. Thus those new primes cannot contribute a negative odd valuation to e_i. The odd support of rho is exactly that of R, and the two ten-prime classes remain disjoint and mutually residue-compatible with J. The positive small real scalar and the parent's real ordinary limits give 0<e_i<1. The parent simultaneous rank-one realization with the eleven-entry marker menus supplies both poles on the actual prepared pair. This ordering introduces no assumption of approximation on an auxiliary elliptic cover.

## 5. Polynomial ledger and finite-place conjunction

Use the original selected-character finite algebra and nonzero guards with the literal substitutions of section 1, for each fixed sign and original menu pair. Rescale finite roots to monic equations after clearing denominators and use the same common rational-character selector. Products of the finitely many branch polynomials, with shared ordinary coordinates, implement their union, with the old exceptional integer factors. The rank remains at most 4^3*2^2*2^3=2048, and the ledger is input 1 + three quadratic carrier points 6 + two rational carrier points 2 + slope 1 + shared poles 3 + selector 1 = **14**. There is no degree optimization or explicit expanded polynomial in this package.

For a prescribed finite S, take the auxiliary four-variable quartic of [the lead's finite-place checkpoint](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/2#issuecomment-7477050814) for S union E:

    (1+Nx^2)Y^2 + (C+Bx^2)Z^2 = c0*(u^2-a0)*(b0-u^2).

Use the coefficient algorithm and unconditional semilocal theorem there; the capital letters here are its own fixed coefficients, not the height bound or elliptic points. Append the monic finite quadratic for Y (division by 1+Nx^2>0), with new ordinary coordinates u,Z, in the same selector. Rank at most 4096. Its actual rational realization is independent of the other points and exists for every integer. The product branches and integer-only exceptional factors are retained. The result has **16** variables, forces integrality at S union E, hence forces an entirely square reduced denominator prime to S, and preserves the same sparse count. The auxiliary Chatelet theorem uses the classical Brauer-Manin criterion for these surfaces (CTCS80 Theorem B); see the corrected Poonen paper, Lemmas 3.1–3.2 and section 4, https://math.mit.edu/~poonen/papers/nonsquares.pdf. The finite-place statement is not a moving-prime theorem.

## 6. Verification and limits

The independent checker checks the repaired raw scalar fixed-place preparations and integer coefficient, exact polar input examples, the full-depth valuation implication for arbitrary bounded integer profiles (including both signs), and exact rational normalizations. See check.py for the executed counts. This checks arithmetic interfaces, not the inherited global group/prime-pattern/height/pole-realization proofs. Full repository verification was not available because direct git failed DNS. The square-denominator, moving even-depth obstruction is not eliminated. This is not a record-table promotion.

Credit the variable-bounds chat for the previous 14-variable odd-mass receiver, its parity checkpoints and twist-height argument; Carbon for mixed carriers; lead continuation for the separated raw/physical scalar and the higher-power coupled normalization.
