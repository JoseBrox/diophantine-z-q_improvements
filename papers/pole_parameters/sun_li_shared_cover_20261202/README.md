# Sun–Li shared-cover audit and nine-contact refinement (2 December 2026)

Source: Z.-W. Sun and Y. Li, [Z is Diophantine over Q with 19 unknowns, v1](https://hexagonmath.org/pdf/2612.00115v1), especially §§2–13. Attribution of the shared coefficient-five cover, shifted Pell argument, prime-pattern method and finite compiler remains with the authors. This note proves a replacement of their scalar/Pell circuit and ordinary contact circuit, **relative to precisely the retained arithmetic inputs of that paper**. There is no new abc assumption.

## 1. Audit and scope

The published count is 19 existential coordinates plus X, hence **20 total** in our ledger: fourteen rational components of seven elliptic abscissas, one slope, one cover coordinate, two terminal pole parameters, one guarded finite-algebra selector. The rank of the finite algebra before character elimination is at most 4^7 * 2^2 * 2 = 2^17 per branch. In particular there is no separate integer index, CRT multiplier or inverse coordinate. The reciprocal polynomial of §13 enforces all nonzero base guards using the selector: for a retained monic polynomial with coefficients N_j/D and guard product G, substitute T=(D^2 G W)^(-1), multiply by (D^2 G W)^d and use 1+sum N_j D^(2j-1) G^j W^j. At DG=0 or W=0 this polynomial equals 1. The two root shifts cover the zero-root case. Multiplying the finitely many branch polynomials and clearing constant denominators gives the exact integer polynomial prescription.

We independently checked the eight compressed Selmer matrices of source Lemma 6.4 (ranks 26 and 27 and every target vector equation). The carrier logarithm extraction, Pell norm-one recurrence and prime-index valuation identity, parity soundness of the terminal equation, local cover normalization and ordering of the retained witnesses were checked against §§2, 8–13. No new contradiction was found in those steps. The arithmetic premises are not discharged by this audit: the cyclic carrier and aggregate trace height from Sun [18], Lemmas 3.1–3.2 and §§3,7; the five-contact exponent-24 height bound of §2.2 (including its Shimura geometry and von Känel–Kret input); the fixed-length position-dependent prime theorem of Proposition 4.4, relying on the Artin asymptotic and order-obstruction tail in Sun [18, Proposition 10.2]; the pointwise 2-converse/finiteness implication of source [12, Theorem 1.1] used in Corollary 6.7; and the Bhargava–Burungale v2 square-denominator theorem [1, Lemma 2.2]. Source Theorem 1.1 displays an unqualified conclusion although §§2 and 6.7 explicitly retain these arithmetic inputs. We keep them visible rather than infer an independent unconditional theorem or identify them with the hypotheses of our old mixed-class family. Source [18] was not independently recovered in full in this audit. Faltings and the usual local elliptic facts are used as in the source. The large M remains ineffective; no specified 20-variable coefficient specialization is claimed.

## 2. A quadratic Pell base with a three-factor scalar

Keep K, E, P, the seven point charts Q,N,T,H,U_1,U_2,U_3 and Z=[M]Q from (2.1)–(2.5), with N=[n]P, T=[t]P, Z=[z]P. Keep all nonidentity/reference and logarithm-denominator guards, except replace the exclusions n=1,2401 by n=-7 (the guard n != 0 remains). Handle X=0 by multiplying the final defining polynomial by X; for the nonzero branch guard X != 0. Put

    beta = X^2,
    b = 2401 + 343 beta,
    a(Y) = 21952 Y^2 + 307950 Y + 1080001,
    D_P(Y) = a(Y)^2-1,
    Delta(n,t,z) = (t-nz+1)^2 - D_P(n) z^2 - 1,
    r0 = b(b-1)(32b+343).

Use the same finite scalar normalization r=mu Gamma_0^2 r0, rho=kappa r. Include 2,7 and coefficient/difference primes in the core. The decisive identities are

    a(Y) = 1 + (64/343)(2401+343Y-1)(2401+343Y+343/32),
    a(Y)-1 = 2(32Y+225)(343Y+2400),
    a(Y)+1 = 2(Y+7)(10976Y+77143).

The two factors of a(n)-1 have the same strict sign for integer n <= -8 or n >= -6. Thus a(n)>=3 on the new guarded integer indices, and D_P(n) is positive and nonsquare. The discrepancy has total degree six, rather than twenty-two. For the geometric height argument use the original five points infinity,0,1,2401,-343/32. At a prime outside the fixed exceptional set the depths at infinity and 2401, whenever positive, are even: they come from X^2 and b-2401=343X^2. The remaining positive odd contact depths are exactly those of the three factors of r0; they cannot coincide outside the fixed difference primes. The real b>2401 is never a contact on the nonzero branch. Heights of b and beta differ by a fixed additive constant, and h(rho)<=3h(beta)+O(1). At each consumed scalar prime beta is integral. If n=beta modulo that prime then b evaluated at n is 0,1 or -343/32 modulo the prime, so D_P(n)=0 modulo it by the displayed identities.

Replace the scalar ratio tag 48 by k_s=25; retain the five scalar functions of §2.1, with beta now X^2 (two rational components each). Replace the ordinary truncation and comparison/Pell tags 528 by k_L=73, and the input tag 16 by k_N=13. The ordinary comparison uses the same anchor 64, V_i=U_i-[64]P_i, L_i,L'_i of (2.9)–(2.10). The usual formal truncation proof is valid at these smaller precisions with the original exceptional primes. The monic input beta has the essential property beta in Z implies X in Z: for X=A/B in lowest terms, B^2 divides A^2. Conversely every nonzero integer X gives n=X^2 positive and admissible. There is no large modular shift or extra point chart.

## 3. One five-contact set, both discrepancy tests

Use only the original set T=(0,-1/2,-1,1/2399,-32/407); discard the second translated copy, the extra dummy and all 35 fixed between-copy/dummy primes. Use the same scale A of (2.17)–(2.18), slope t_0=eta, t_1=A eta. Replace (2.21) by

    F5(V)=product_{theta in T}(V-theta), F4=F5/V,
    R0=F5(t_0)/(t_0-3)^6,
    R1=A^(-4) F4(t_1)/(t_1-3)^6.

Retain guards on the slopes, raw sources, normalizers and square scale. Use the common ordinary list consisting of eight formality tests, three L_i-L'_i, Delta(L_1,L_2,L_3), and L_1-beta. Their respective tags are 1, k_L, k_L, k_N. For a test D of tag k write D_j=D/(t_j-3)^(2k+1). In source 0 include D_0 and D_1 for every test; in source 1 include D_1 only. Put every group gate equal to 1. Keep the ten scalar component tests in source s, the cover and the exact local merger (8.1)–(8.7), all its nonzero guards, and the terminal test (2.26). Thus W has 2*13+13+10=49 factors, not 82.

Soundness at ordinary contacts is as follows. At a contact of t_0 or a nonzero contact of t_1 of odd depth, the relevant raw source is odd because its other factors are units at that slope, the normalizing sixth power is even, and A is a square. The corresponding normalized list has unit normalizer. At the zero contact of t_1, let e=v_p(eta), alpha=v_p(A) even. If alpha+e>0 is odd then e is odd. For e>0, R0 has valuation e; for e<0, its five numerator factors and sixth-power denominator give valuation -e. In either case source 0 includes the t_1 list, whose normalizer is a unit. Proposition 8.1 therefore forces the entire common list at one place. Lemma 2.1 yields both divisibilities p^k_L | Delta (if nonzero) and p^k_N | num(beta-n) (if nonzero). No inactive-group hypothesis is needed. Both slopes have the *same* five-contact height theorem, so their two height estimates now use the same prime sets for both discrepancies.

## 4. Nine actual prime positions and exact Selmer certificate

With the source normalization of r, take the same scalar groups B1,...,B4 and denominator D=2 D0 product a over profile-zero auxiliaries as in Theorem 6.6. Use only I0,...,I4,J1,...,J4. The compressed graph has 15 vertices (5, four scalar vertices, D0, five old contacts, four new contacts). All profiles, scalar-scalar, scalar-D0, D0-contact and 5-vertex bits are unchanged. The old block is the original O of (6.16), the new block its minor omitting 0, and the I0/J row is the first row of O with its diagonal omitted. The new scalar-to-contact and four-by-four cross blocks are in [check.py](check.py). This supplies a certificate for every even e, not a random-graph heuristic. Direct GF(2) elimination verifies rank K=14, rank[K|lambda]=15 and every equation of Lemma 6.1 for u=1+1_B, v=1_{D0,I0,...,I4}, delta=epsilon=1.

Here is why this certifies the physical graph, rather than merely a compressed abstract one. The scalar-contact row sums in each compressed scalar row g are t_g+e_g on I and lambda_g+phi_g on J. The columns have even sums over the scalar rows. The cross-block row sums are even; its column sums plus the I0/J row equal one. This is exactly the margin system of §6.4–6.6. Lift each scalar group to its physical vertices using the prescribed row sums t_i+k_i and lambda_i+phi_i and those column sums, using the elementary binary margin construction. The degree-two and degree-three denominator auxiliaries, chosen before the contacts by Dirichlet/CRT, perform exactly the same Schur complements as in Lemma 6.5. The D0 row uses #J=4 in place of 10, both even; the 5 row and scalar equations (6.8)–(6.9) are unchanged. All other contact profiles are zero, hence their row checks follow from the same margins. The rank increases by the number of eliminated vertices in both matrices. Thus the physical ranks are n_phys-1 and n_phys. The 2-,3-,5-adic squareclasses in §6.6 remain (14,6,1), (1,1,1), (3,1,1) for (r,R0,R1) respectively, since all contacts have profile zero; the squarefree representative of 5rR0R1 is still 17 modulo 24. Consequently the target Kummer class is in the 2-Selmer group of dimension three, and Corollary 6.7 gives its nontorsion rational representative **under the retained pointwise implication**.

For actual prime positions use §7 with theta_0,...,theta_4, D and Lambda as there, and

    eta = u/(D Lambda^2 w^2),
    I_i = u-D Lambda^2 theta_i w^2,
    J_j = u-D Lambda^2(theta_j/A)w^2.

The identities now read

    R0 = D product_i I_i * (Lambda*w/(u-3D Lambda^2 w^2)^3)^2,
    R1 = product_j J_j * (D Lambda^2 w^2/(A*u-3D Lambda^2 w^2)^3)^2.

Hence the squareclasses at *every* prime are exactly those required by the smaller graph. The original within-scale difference factorizations (6.18) give O, independently checked in check.py. There are no between-copy differences to prescribe. All nonzero ratios of the smaller set are a subset of the original ratios, with positive ratios <16 and absolute ratios <=2399. The Faltings shift argument of Lemma 4.2, with its finite constant squareclass space, thus gives the same independence assertion for this subset. For a fixed ratio c, positions coincident modulo its private prime form a matching, so Proposition 5.2's proof applies verbatim to four-by-four cross bits. Scalar support uses A=25 modulo p and the nine distinct residues; choose their independent signs by Lemma 4.3. Its elementary character estimate in fact works for p>2^22 with nine positions: (p-1793 sqrt(p))/512-11 >0 there. It suffices to retain the larger source core bound if desired. All finite coefficients, ratios, differences and normalizer exclusions are included before choosing the prime-pattern modulus. The positive candidate for A theta_i=3 remains 7197, not a square, and theta_i/A=3 is impossible for A>25. The two rays at 16 and 7, all small-prime residues, denominator-prime polar preparation and simultaneous order avoidance remain those of §7; the fixed-length Proposition 4.4 is applied with k=9. This uses exactly its general fixed-length statement, not an extrapolation from numerical searches. It supplies arbitrarily large prime values and eta>3 after the coefficients and modulus are fixed.

## 5. Height proof with the reduced precisions

Write B=max(1,|n|,|t|,|z|), with |z|>=M, and J_beta=|num(beta-n)|. The scalar contact divisibility gives M_C(b)^25 | z. The five-contact height bound gives h(beta) << 1+|z|^(24/25). The common ordinary lists and the two height bounds give h(t_i)<<1+|Delta|^(24/73) when Delta !=0 and h(t_i)<<1+J_beta^(24/13) when beta!=n. As in §11 use h(A)<=h(t_0)+h(t_1), 4h(R)<=h(A)+14h(rho)+O(1), the scalar height estimate above, and the retained aggregate trace-height inequality. Thus

    B^2 << 1+B^(144/73)+B^(24/25)    (Delta != 0).

Both exponents are less than 2. The constants are independent of X and M. Take M sufficiently large to force Delta=0. Then u=t-nz+1 has u^2-D_P(n)z^2=1. In Z[sqrt(D_P(n))] the least norm-one unit greater than one is a(n)+sqrt(D_P(n)), since any positive nonzero sqrt coefficient is at least one. Up to sign and inversion the unit is its j-th power, j>=1. The coefficient recurrence gives |z|>=2^(j-1). For p>=5 dividing D_P(n), the binomial expansion of the coefficient of sqrt(D_P(n)) gives v_p(z)=v_p(j): the initial summand has this valuation, and all later terms have valuation at least v_p(j)+m-v_p(2m+1)>v_p(j).

At a scalar contact p, the scalar tests give p^25 | z and t/z=beta modulo p. Hence u=1 modulo p and (u-1)/z=D_P(n)z/(u+1) is zero modulo p. This implies n=beta modulo p and p|D_P(n) by §2. Therefore M_C(b)^25 | j, giving h(beta)<<1+j^(24/25). If beta!=n, the second height estimate yields

    B^2 << 1+J_beta^(24/13)+B^(24/25).

For large B absorb the last and constant terms, and use J_beta <= (1+B) exp(h(beta)) to deduce log B << 1+h(beta) (since 24/13<2). But log B >= (j-1)log 2. This bounds j, then h(beta), then B. One more fixed increase of M excludes the discrepancy. Thus n=beta=X^2 is an integer and X is an integer. The separate X=0 branch is exact.

## 6. Ordered all-integer completeness

For nonzero integer X fix n=X^2, normalize r, and fix the scalar-local progression of h_0 exactly as in §12, with the reduced tags. Choose a sufficiently divisible Pell exponent j in the norm-one group generated by a(n)+sqrt(D_P(n)). Finite order of its integral determinant-one multiplication matrix modulo K0 allows z=0,u=1 modulo K0 and arbitrarily large z; t=nz+u-1 is positive. Take K0 divisible by M and the required scalar moduli. The identity (u-1)/z=D_P(n)z/(u+1) and the deep formal logarithm argument in §12 prepare the five scalar functions with tag 25 in place of 48, uniformly over the prescribed h_0 progression. Thus Q=[z/M]P and T=[t]P can be fixed before A and any contact primes. Their unbounded aggregate trace height permits the Faltings choice of A as above.

Select denominator and private primes, a preliminary reference and local comparison neighborhoods as in §12, then impose polar depths before choosing the nine prime positions. At a polar slope q with nu=-v_q(eta) large and alpha=v_q(A),

    v_q(R0)=nu,  v_q(5R1)=2nu-6alpha+v_q(5),
    v_q(D_j)=v_q(D)+(2k+1)(nu-alpha_j).

The last coefficient 2k+1 dominates the required depth k times either raw-source depth plus k. Hence every retained normalized test has the core and denominator preparation of Lemma 8.2 for sufficiently large nu; no circular choice of a prime after a test occurs. At selected primes both normalizers are units. The same generalized CRT for h_0 with reduction orders and anchor 64 gives H and U_i=[n_i]H, V_i=[n_i]V_0. All thirteen ordinary tests pass simultaneously since the exact Pell relation and exact input relation both hold. In particular the duplicate group gates in the source were unnecessary for completeness. At scalar-support primes the other sources are suppressed by the cover movement (universal clip lower bound -v_p(J)), and all group gates are now 1. At all foreign primes the exact squareclass identities give even valuation of J; its ratio by a squared trace retains even valuation. At the disjoint singleton primes, §8.2 and Lemma 9.1 give positive depth and unit trace; at core primes use Lemma 8.2 with the same uniform preparation. The nontorsion Kummer representative and its odd progression also give the open real arc from §8.4 with 0<112B_Phi<1. The terminal squareclass is 7 modulo 8, its 2-adic depth is at least 3 and its denominator is a square, as in §12. Apply BB [1, Lemma 2.2] to obtain both terminal parameters and the finite square root. All retained guards are handled by the same real arc and finite exclusions. This constructs witnesses for every nonzero integer X.

## 7. Exact prescription and count

The defining polynomial is the source §13 finite-algebra recipe with precisely the replacements in §§2–3 of this note, all inherited guards, finite branches and constants, a sufficiently large fixed M, and a final factor X. The coefficient field is Q before clearing fixed denominators. No expanded polynomial or numerical degree/height ceiling is claimed. The reduction from 22 to 6 is the Pell discrepancy's degree, **not** the final determinant's total degree; the number of ordinary product factors and required truncation tags are lower. The census remains 1+14+1+1+2+1=20 total. In particular this is a source-specific qualified 20-variable existence family, not a fully specified or independently unconditional 20-variable polynomial.

The remaining ordinary variables are the seven point bases, slope, cover parameter and two BB parameters; a further reduction must replace one of those or absorb the final selector without losing rational-character detection. Setting one BB parameter to a fixed value, or simply replacing an elliptic numerator by a multiple whose index is not already known, does not have a completeness proof. Neither the recent quotient interpretations nor their shared residual scaling supplies that missing literal-input bridge. The most direct next problem is rational realization of a one-parameter terminal pole on the **actual** shared-cover fibers; a second is eliminating a full Pell comparison point while retaining both formal slots and an unbounded amplifier. No count below 20 or improvement of the 11-variable ordinary-abc record is asserted here.

Run python -B papers/pole_parameters/sun_li_shared_cover_20261202/check.py for the finite arithmetic certificate. The check is not a proof of the external height, prime-distribution or Selmer-to-rational-point inputs.
