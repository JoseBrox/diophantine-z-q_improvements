# A squared reciprocal correction: 46 total variables, degree eight

**Theorem.** Under exactly the arithmetic hypotheses of the [48-coordinate degree-eight parent](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a90471a146aabf305f6e538fd239bbad6ecac264/computation/homogeneous_gate_20261127/README.md), including ordinary rational abc, the sum of squares of system46.json has rational input projection Z for every sufficiently large fixed positive B congruent to 1 modulo 8. The sufficient cutoff remains ineffective. There are 46 total rational coordinates, including the input, 36 residuals of degree at most four, and exact total degree eight. This is NOT a quartic reduction.

## 1. Replacement of the gate and pole

Keep the physical detector, height, contact and point charts of the pinned parent:
    
    W=1+c^2 C^4-c^4 bar(I)^4+c J+c^3 bar(K'),
    u=1/c, W_s=r W.

In particular the two old quartic detector components are unchanged. Remove the scalar registers K_s and D_s, the old three homogeneous gate equations, and the five old native pole equations. Replace the eight old pole registers (including K_s) with the seven projective registers P,Z,p,q,L,U,V. The new norm equation and five pole equations are

    Nm(W_s-r)^2 = r(1-r)*(Tr W_s)^2,
    R P=p^2, R Z=q^2, L=1-PZ,
    U V=(u+r^2)^2-R,
    (L+P-Z)U=(L-P+Z)V,

where R=7u is an affine expression, not a coordinate. The physical denominator is T=u+r^2 and b_pole=R/T^2, equivalently b_pole=7c/(1+c r^2)^2. The norm and product rows have degree four; the other pole rows are quadratic. The scalar c and u retain their unit equation.

## 2. Soundness including zero cases

For sufficiently large fixed B the parent contact-height estimate forces a consumed good odd prime, independently of the pole. At any such prime v(u)=mu>0 odd, p!=7, the projective pole parity proof gives

    2v(T)<mu.

Indeed P,Z have odd valuation or are zero, so 1+P and 1-P are both nonzero and of equal valuation, and likewise for Z. The ratio row factors as (1+P)(1-Z)U=(1-P)(1+Z)V. If 2v(T)>mu, UV has valuation mu odd, hence U,V are nonzero and their valuations equal by the factored row, contradiction. Equality is impossible. In particular T is nonzero and r cannot vanish, since T=u at r=0.

The detector rows therefore give exactly W_s=rW. The new norm equation excludes Tr W_s=0: this would give Nm(W_s-r)=0 in the field K, so W_s=r and Tr W_s=2r!=0. Define D_g=Nm(W-1)/Tr W; the norm equation gives

    r^2 D_g^2=r(1-r),   r=1/(1+D_g^2).

As 2v(T)<mu and T=u+r^2, parity implies 2v(r)<mu/2. If v(D_g)<0 then v(r)=-2v(D_g), so in all cases v(D_g)>-mu/8. The parent norm/trace estimate gives a slot with v(W)>-mu/8, stronger than its required -3mu/4. Use exactly the parent's noncancellation proof and p^2 comparison at unit-input primes. Its height margin 20309/199400 survives unchanged. Therefore every rational zero has integer input. In particular zero pole coordinates do not create an unguarded rational fiber.

## 3. Integer completeness

Use the identical parent canonical witness preparation, including X=0. At selected simple contacts, the successful slot has W=1 mod p, while the other slot is a pole or is integral with W=1 mod p (the former for nonzero integer X under the parent's opposite-slot unit preparation). Thus Tr W!=0 and v(D_g)>0 at selected primes. Put r=1/(1+D_g^2)>0 and W_s=rW. At each selected prime r is a unit, v(u)=1, and v(u+r^2)=0, giving v(b_pole)=1.

The crucial squared correction works at every foreign odd negative valuation v(u)=j<0, regardless of the value of D_g: the valuations j and 2v(r) are distinct, so v(u+r^2)<=j, hence v(b_pole)=j-2v(u+r^2)>=-j>0 outside 7. Equivalently t=1+c r^2 cannot vanish or have positive valuation there. At even valuations of u, b_pole has even valuation outside 7. The parent's prime factorization and finite preparation handle all other primes. At fixed places and positive real slope infinity, c tends to zero, W tends to one, D_g tends to zero and r tends to one; consequently b_pole=7c/(1+c r^2)^2 is asymptotic to 7c. The parent real interval, dyadic class seven and positive even depth, and seven-adic preparation persist. Thus the actual b_pole is positive, less than one, and has square reduced denominator.

Apply the same retained class-seven BB native realization to b_pole. With native witnesses e,p_n,U_n,V_n,q_n and the signs chosen as in the [49-coordinate projective transfer](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/computation/abc_projective49_20261208/README.md), lift via

    P=(1-e)/(1+e), Z=(U_n-V_n)/(U_n+V_n),
    p=R p_n/(T(1+e)), q=R q_n/(T(U_n+V_n)),
    U=T U_n, V=T V_n/e, L=1-PZ.

The denominators are nonzero: b_pole is a dyadic nonsquare and 0<b_pole<1. The five equations follow from the three native equations, including zero p_n or q_n. This proves completeness without imposing any relation on the two ordinary BB parameters.

## 4. Replay

Pinned parent Git blob 6d8a962b7163f84229b39c805e8bcb67afc50a57. Run node build.mjs /path/to/parent/system48.json --write. Two exact coefficient expansion algorithms agree at B=1,9,65: 46 coordinates, 36 residuals, 1149 monomials, exact degree 8, content one, maximum coefficient 5531402752 in these fixtures. The coefficient of X^4 is one. No fixture is certified defining. This is a relative transfer; the inherited arithmetic inputs remain as in the parent and full repository verification is outstanding.

The earlier 49-coordinate quartic stays separate. Squared correction is a new way to avoid cancellation for *both signs* of odd scalar valuation. It does not by itself replace its higher-degree residuals with quadratic ones. Credit the source projective pole, Conant/Astra point charts and the 27 November homogeneous detector; the norm elimination and squared correction are new.
