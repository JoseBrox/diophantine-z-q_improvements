# Forty-seven variables, degree six, under ordinary rational abc

## Scope

Retain exactly the arithmetic hypotheses of the [49-variable projective quartic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/computation/abc_projective49_20261208/README.md) and its [50-variable parent](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/README.md), including ordinary rational abc. The following explicit family has 47 total variables, including the input, and is a sum of squares of 34 quadratic and 3 cubic residuals, hence has exact degree six. Every sufficiently large fixed positive B=1 mod 8 defines the literal integers. The cutoff is still ineffective. This improves the [48-variable degree-eight tradeoff](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a90471a146aabf305f6e538fd239bbad6ecac264/computation/homogeneous_gate_20261127/README.md) in both coordinates and degree, not the quartic or unrestricted-minimum record.

## 1. Replace the detector, packing and normalizer

Keep every reference, scaled secant, trace, height and contact row of the 49 parent, its unit cu=1, and its seven-coordinate projective pole. In the 49-parent index space delete x21,x22 (L=cJ), and the two primaryReciprocal rows. Rename the two field comparison registers P,Q but keep their four rational coordinates. Use

    P+Q=2 C²,    u(P-Q)=2 bar(I)².

Then P=C²+c bar(I)², Q=C²-c bar(I)² and PQ=C⁴-c² bar(I)⁴ exactly. Both equations are quadratic. Set

    W=1+c² C⁴-c⁴ bar(I)⁴+c J+c³ bar(K'),
    W_s=u W,
    D_s=u D_g, D_g Tr W=Nm(W-1).

The replacement detector is

    u W_s=u²+PQ+u J+c bar(K').

Use the original definitions J=E_r Y/D, K'=E_r Z/D, with D=11-6 rho, Nm(D)=49, E_r=-A-T-b. The cleared field row has degree three, not four: J,K' are quadratic field expressions in retained coordinates. The norm row is unchanged, and Tr W cannot vanish on a rational solution since that would imply Nm(W-1)=0, hence W=1, a contradiction.

Replace only the reciprocal gate row by

    (t0-1)(D_s²+u)=1.

This cubic is exactly t0=1+c²/(D_g²+c), using cu=1. In particular it realizes the homogeneous normalizer of the old degree-eight proof without its extra scaled-field multiplication. Keep the 49-parent five projective rows, with R=7c:

    RP0=p0², RZ0=q0², L0=1-P0 Z0,
    U0 V0=t0²-R, (L0+P0-Z0)U0=(L0-P0+Z0)V0.

The complete altered system is in system-47.json; no guard or inverse witness is omitted. Only the two field components of detector.twoLinear and gate.squareReciprocal have degree three.

## 2. Soundness including zero cases

As in the 49 parent, the contact radical lower bound independently supplies a consumed odd good prime for sufficiently large B. At any such prime let mu=v_p(u)>0 odd. The project's factorization of the last pole row into (1+P0)(1-Z0)U0=(1-P0)(1+Z0)V0 works without any nonzero hypothesis: a nonzero P0 or Z0 has odd valuation, so its plus/minus one factors are nonzero and of equal valuation. If 2v(t0)>v(R) (also t0=0), U0V0 is nonzero of odd valuation but the last row forces equal valuations, contradiction. Equality is impossible by parity. Thus v(t0)<-mu/2.

By the new reciprocal gate v(D_s²+u)=-v(t0)>mu/2. Because the two summands have distinct valuation parity, v(D_s)>mu/4, hence v(D_g)>-3mu/4. The inherited norm estimate selects a slot with v(W)>-3mu/4. The physical W is literally that of the pinned 48-variable homogeneous gate. At unit X, its error terms are in distinct even classes modulo four, its reciprocal terms odd. An equality of reciprocal-term valuations forces one product to have valuation 2 modulo four. The unit-input lemma in the 50-parent gives 4v(error)<=-|v(product)|-2 for that pair. The associated error term has contact exponent one larger than the linear reciprocal term and strictly smaller valuation than the tie. Consequently a negative minimum cannot cancel. The selected slot forces

    v(C)>5mu/16, v(bar I)>13mu/16,
    v(J)>mu/4, v(bar K')>9mu/4.

All four valuations are positive, both pairs formal at their respective slots with equal depth, and the formal logarithm argument in the pinned 48 proof gives v_p(m-X)>=2. No assertion is required at the discarded nonunit X primes. If X!=0,m, the height argument is exactly that proof: R_u<=5 h(X)/2+log(1+|m|)/2, whereas R_u>=(347/200)h(M)-(3/4)h(X)-O(1) and h(X)<=(501/997)h(M)+O(1). The strict margin is 20309/199400, and the old index bound m²=O(1+h(M)) completes the uniform contradiction to M>=B. The input X=0 is already integral. The projective obstruction also excludes degenerate t0=0 at all consumed primes without division.

## 3. Integer completeness

Use the identical parent canonical reference and point neighborhoods, contact prime supplier and order of choices. The fixed trace is set before selecting primes. At each selected simple contact the good-slot errors have depth at least 3, reciprocal products depth at least 4, so W=1 modulo p. For nonzero X, the opposite-slot reciprocal products are units in the pinned homogeneous-gate preparation, giving a pole in that slot by the same noncancellation proof. Consequently v(D_g)>0; for the X=0 canonical family W=1 and D_g=0. As v(u)=1, the new gate has denominator of valuation one, t0 has valuation -1 and b=7c/t0² has valuation one. At any foreign good odd positive valuation of c, u has negative odd valuation, so v(D_s²+u)<=v(u)<0; t0 is a unit and b has positive valuation. This is independent of the behavior of either W slot. At even c valuation b retains even parity outside 7. The unchanged contact factorization excludes all other unprepared negative odd c valuations. At the fixed prepared places and positive real slope infinity, c tends to zero, the raw tests stay bounded, W-1=O(c), D_g=O(c²), D_s=O(c). Therefore t0=1+O(c) and b~7c. The parent preparation yields 0<b<1, square reduced denominator, class seven and even depth at least four over Q_2. Apply exactly the old native BB theorem at this actual b. The explicit projective lift of the 49 parent then gives every pole coordinate, including zero p or q. No new rational realization premise is used.

## 4. Replay and limitations

Run node build.mjs /path/to/49-parent/quadrics.json --write. The pinned parent blob is 3db157041a76d54b5e80f1a245f7c00dfb467ff5. Executed independent symmetric and ordered-pair expansions at B=1,9,65,257 give 1128 monomials, exact degree six, support all 47 variables and maximum coefficient length 33 bits at these fixtures; the coefficient of X⁴ is one. None of these B values is certified sufficient. The proof is a relative transfer; the inherited arithmetic supplies, global repository CI and the lower quartic count remain outstanding. Direct container git access failed DNS. Credit the source coauthors and earlier homogeneous gate and projective pole constructions; the new weighted comparison difference packing and unscaled square-reciprocal gate are this continuation.
