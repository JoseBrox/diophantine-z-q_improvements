# Both translated signs and all ordinate contacts at width 107

Date: 2026-12-07. **Conditional family only, not a defining-polynomial record.** Parent: the translated-amplifier system at [66c8e26d](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/66c8e26d3ef2b127df2cc28133c32d5ff4cd8c86/computation/mixed_growth107_ordinate_amplifier_20261207/README.md), system JSON blob e4db0dbd3e7553a46b0d990d23c3c26015329a28. Retain the parent's carrier, ordinary comparison, prime supplier, height and native-pole premises. Credit the parent for the two register savings, the signed and translated contact tests and the ordinate-amplifier alternatives. The new device here is division by a source factor in a quadratic norm row: it modifies a quaternion squareclass without introducing a register for the product of two source factors.

## 1. Literal quadrics, one register reallocation

Keep the rational carrier E_r:y^2=x^3-2x, P=(9/4,-21/8), W_i=[i]P, x_i=g_i^2, eta_i^2=x_i^2-2 (i=h,j,c). All indices are nonzero integers by the retained rational-carrier premise. Put x=x_j, g=g_j, eta=eta_j and d=4x-9. Replace the Dpow256 coordinate by L and use Dpow128 in the two scalar tags instead of Dpow256. In particular with C=193^N, N positive even, the new tags are

    C^2 x_c Z_c = D^128 x_j,
    tag_odd = c_s D^128,
    C^2 x_j Z_j = tag_odd x_h.

The unchanged scalar is S=1+T_h^2+c_s(Z_c^2+Z_j^2), x_h T_h=c_s. Retain all other scalar and ordinary rows. Use the row freed by Dpow256 and the shared K row for

    eta L = (4x-9)^2,
    g_c K = L^2+6561.

For a=-1,5, set

    eta Q_a = V_a^2-a W_a^2,
    (t_a x+K)^2-4x^2 = a U_a^2+g Q_a,

where t_-1=0 and t_5=-3. For a=-2, set

    d Q_-2 = 4(V_-2^2+2W_-2^2),
    (2L+3K)^2-36L^2 = -18U_-2^2+9g Q_-2.

All rows are integral quadrics. The latter trace is equivalently (2L/3+K)^2-4L^2=-2U_-2^2+g Q_-2. The norm row for -2 thus has multiplier d/4, i.e. x-9/4. There are exactly eight replacements relative to the parent (the two unchanged trace rows for -1 and 5 are not replacements).

The literal polynomial is the sum of squares of all 87 residuals in this precise integral normalization (the eight replacement rows are specified by build.mjs); the same 107 coordinates include the distinguished input x1. The degree is four, and the x1^4 coefficient is one. At N=20 the exact expanded polynomial has 1024 nonzero monomials, full coordinate support, maximum coefficient 608 bits and content one. This is a coefficient fixture, **not an assertion that N=20 is sufficient**. No rational denominator is silently cleared: the polynomial uses the quadratic rows themselves.

## 2. Scalar anchor, including the zero scale

The parent cover, masks and native-pole comparison give at the consumed odd scalar places v(c_s)=-e, e>=delta>0 odd, v(D)=-|mu| with mu=v(F) odd nonzero, and v(S)>-delta/2 in a successful slot (as in the parent). Write a_i=-v_p(g_i), k=v_p(C)+64|mu|. The valuations of the four scalar terms are

    0,
    -2e+4a_h,
    -e-4k+4(a_c-a_j),
    -3e-4k+4(a_j-a_h).

They are distinct modulo 4. In particular all four exceed -delta/2. Hence a_h>0, a_c-a_j>=k+1 and a_j-a_h>=k+1, using strict inequalities and e>=delta. The good-prime formal logarithm cancels the common entry depth at the now formal points. Thus with r=|c|/gcd(|c|,|j|) and M the parent's exterior scalar radical,

    193^(N+65) M^65 divides both |j| and r.

This remains stronger than the signed parent's 33-power bound, so the same height absorption gives the retained false-comparison upper bound log B << 1+M log(2M) uniformly in N. The earlier smaller-weight and ordered-preparation arguments still apply: the Z_c term has first power in c_s and the Z_j term has third power. The larger fixed D power just changes how deep the scalar points must be prepared.

The source g and eta are nonzero over Q: g=0 would give eta^2=-2 and eta=0 would give x^2=2. Also d=0 implies W_j=+/-P and j=+/-1, contradicting the scalar anchor at 193. This is why the possible zero-scale stratum L=0 in the bare growth rows does not cause a false inference in the full circuit. No cancellation of d or L is used before the anchor. The target g_c is nonzero for the same carrier reason.

## 3. Full local mass, with no root-sign quantifier

The three trace rows, after division by their nonzero scales squared, are exactly the norm-one trace conditions in (a,b_a) with

    b_-1=b_5=g/eta,     b_-2=4g/d,
    T_-1=t_-1+K/x,     T_5=t_5+K/x,
    T_-2=t_-2+K/L.

Indeed the norm multiplier d_a in d_a Q=V^2-aW^2 is absorbed by replacing the second quaternion coefficient with g/d_a. The private U,V,W are divided by the corresponding trace scale. This is a reversible identity of rational quadrics, not merely a necessary local test.

Work outside the parent's fixed exceptions and {2,3,5,7}; only odd good primes are used. At a division place the reduced trace of a norm-one element is integral. For fixed unit a, the odd-prime Hilbert symbol is (a|p)^v_p(b_a). The four supports below are pairwise disjoint.

* **Old denominator mass.** If v_p(g)=-b<0, b odd, then v_p(eta)=v_p(d)=-2b, v_p(L)=-2b and v_p(L^2+6561)=-4b. All three quaternion coefficients have valuation b, so every old detected denominator prime is still detected. Either trace scale has valuation -2b, hence integrality forces -v_p(g_c)>=2b.
* **Old numerator mass.** If v_p(g)=b>0, b odd, then eta,d,L are units, (-2|p)=1 by the curve equation, and L^2+6561 reduces to 6561/2, a unit. Thus -1 and 5 preserve every old detected numerator prime and their scale x has valuation 2b. Again -v_p(g_c)>=2b. The constant 6561 was chosen precisely to avoid additional exceptional numerator primes.
* **All odd-depth ordinate contacts.** If v_p(eta)=b>0, b odd, then g and d are units, L has valuation -b and L^2+6561 has valuation -2b. At these places (2|p)=1, so if (-2|p)=-1 then (-1|p)=-1. Consequently -1 and 5 alone detect every ordinate contact previously detected by any of -1,-2,5. Their coefficients have valuation -b and their scale x is a unit. Thus -v_p(g_c)>=2b.
* **Both translated signs.** If v_p(d)=b>0, b odd and (-2|p)=-1, g and eta are units (eta^2 reduces to 49/16). Now v_p(L)=2b, L^2+6561 is a unit, and b_-2 has valuation -b. The trace forces -v_p(g_c)>=2b. The contact is at either sign of g=3/2 modulo p, regardless of the sign of the chosen rational square root. In fact x-x(P) has depth b.

For the first three supports, [2]W_j is formal of depth b. In the first case this follows by formal-group multiplication by 2. In the other two cases W_j reduces to a simple two-torsion point: the duplication formula x(2W_j)=((3x^2-2)/(2g eta))^2-2x shows depth b, since the numerator of the slope is a unit at such points. The formal logarithm of [2]W_c and [2]W_j cancels the common entry depth, proving v_p(c)-v_p(j)>=b. In the translated case W_j reduces to epsilon P for a unique epsilon in {+1,-1}; the chord slope for W_j-epsilon P has unit numerator and denominator of depth b, hence the formal depth is b. The same cancellation on W_c and W_j-epsilon P gives v_p(c)-v_p(j-epsilon)>=b, so v_p(c)>=b. The translated charge is absolute, not reduced-index. In both arguments one may take [f]P as the common formal base, where f is the reduction order of P, and cancel its logarithm; no bound on f or on its entry depth is assumed.

Let L_pm be the parent's signed mass. Define L_eta as the sum of b log p on the ordinate support, and L_both as the sum of b log p on the translated support just described. All three quantities depend only on j, not on the signs of g or eta. Disjointness gives

    log B >= log |c| >= M_new(j) := L_pm(j)+L_eta(j)+L_both(j).

The old ordinate variant's L_ord is at most 5(L_pm+L_eta) (its denominator charge is 5b instead of b; other charges are b). The new mass also contains the old single-sign translated charge, for either sign of g. Thus this variant trades the 129-power anchor for a 65-power anchor while incorporating both full ordinate support and sign-independent translation. Compared with the earlier ordinate variant it strictly relaxes the sufficient exponent threshold from 1/33 to 1/65, even when only L_ord is used in the hypothesis. It is not claimed to dominate the separate 129-power translated variant in the exponent.

## 4. Integer projection and conditional reverse projection

Prepare h then j with the inherited relative scalar depths. Fix x_j, with d nonzero by the intended anchor. Choose the sign of j so that y(W_j)>0 (changing sign does not change any base scalar or ordinary requirement, which uses the rational carrier abscissa). Take g and eta with the same sign as d; their product is then the chosen positive ordinate, and all three quaternion coefficients are strictly positive. Thus every algebra is split over R. The source and its L are fixed before preparing c.

Deepen W_c at the finite ramification set of these fixed algebras and at the scalar and inherited preparation places. This is possible in one divisible index progression. The shared K tends to zero locally. The central discriminants t_a^2-4 are nonzero square multiples of a, so at every finite division place they remain nonsquare after a sufficiently small perturbation, including dyadic places. Apply the local-global embedding theorem for quadratic algebras in quaternion algebras (Voight, Quaternion Algebras, Prop. 14.6.7, https://doi.org/10.1007/978-3-030-56694-4_14), or use a determinant-one companion matrix in a split algebra. This produces the three independent rational trace witnesses simultaneously for the fixed source/target. Rescale their coordinates and set Q using the nonzero multipliers, proving precisely the new growth rows. Complete the old aggregate, masks, ordinary prime choices and native realization in the parent's order. There is no requirement to choose c before fixing j or to approximate later source points. All inherited arithmetic inputs remain as qualifications.

For soundness the scalar and ordinary transfer is the same as the signed parent, with the increased D power. On a false comparison, log B <= K_0(1+M log(2M)) for some fixed K_0 independent of N, on the retained height premises. It would now suffice to establish

    M_new(j) >= kappa |j|^theta
    for all sufficiently large |j|, kappa>0, theta>1/65.

Indeed |j|>=193^(N+65) M^65, so the right-hand side is at least kappa 193^((N+65)theta) M^(65theta). Since 65theta>1, choose sufficiently large even N once for all M>=1. This contradicts the false-comparison upper bound and gives exactly the integers. A uniform bound only on scalar-admissible j also suffices. **No such mass theorem has been established and no effective sufficient N follows from the present work.** This remains a conditional family with an ineffective threshold. The 16-variable unrestricted target is not closed.

## 5. Verification

The parent blob was fetched by its pinned commit, and two independent integer coefficient multiplication schedules (upper triangular pairs and full ordered pairs in exponent-vector keys) agreed at N=20: 107 variables, 87 quadrics, 1024 nonzero monomials, degree four, maximum coefficient 608 bits, full support and content one. Replay using node build.mjs (optionally --write for the literal row table). The exact local checker check.py uses Fraction arithmetic for [j]P, both root signs and all primes 11 through 5000. It verified 14630 profiles, including 100 detected denominator, 38 numerator, 48 ordinate, and 96 translated profiles (48 for each root sign), 3982 associated trace-depth profiles and 451584 strict scalar-boundary profiles. For example [2]P has an ordinate contact at 31 and a translated contact at 13; these are local contacts, not globally admissible false witnesses. The algebraic/local proofs above, not finite tests, justify the transfer. Full repository verification and document rebuilding were not performed (local DNS prevents checkout); the contribution workflow requires them before promotion. No shared published table or paper has been changed.