# A six-coordinate fixed-bridge obstruction for the projective pole

This is a negative result for a particular chart, not a lower bound for all quartic representations. It does not assert a counterexample on the actual detector image.

The [seven-coordinate projective pole](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/computation/abc_projective49_20261208/README.md) uses R=7c, t0, P,Z,p,q,L,U,V. Replace L=1-PZ and the last cross-product equation by a single bridge J and two quadrics:

    R P=p², R Z=q², UV=t0²-R,
    (1+P)U=(1-P)J, (1-Z)J=(1+Z)V.

This still costs seven witnesses P,Z,p,q,J,U,V. On prepared positive nonsquare R the factors 1±P,1±Z are nonzero; the new bridge equations are equivalent to the original factored projective relation. At a consumed prime of odd negative R valuation, the same valuation argument gives v(U)=v(J)=v(V) if 2v(t0)>v(R), contradicting v(UV) odd. This also handles t0=0: UV nonzero, and hence J nonzero in this case.

The tempting saving is to set J=lambda*t0 for a fixed nonzero rational lambda, leaving six coordinates. At a nonzero prepared input b=R/t0², with 0<b<1/4 and dyadic squareclass seven, define e=U/J=(1-P)/(1+P), f=V/J=(1-Z)/(1+Z). These satisfy

    e²+b a²=1, f²+b a'²=1, ef=(1-b)/lambda²

for rational a=2p/(b*t0*(1+P)), a'=2q/(b*t0*(1+Z)). Conversely these equations are necessary for the proposed six-coordinate chart, which is all the obstruction needs.

If v_l(b)<0 is even and -b is not a square in Q_l, any solution to e²+b a²=1 has e integral at l. For if e had negative valuation, the two nonconstant terms would have equal negative valuations and cancellation would imply -b is a square in Q_l (divide by a² and apply Hensel at an odd l). The same applies to f. But v_l((1-b)/lambda²)=v_l(b)<0 if l does not divide lambda's numerator or denominator. Thus the fixed bridge has no local point at such an l.

For lambda=1 an exact prepared counterexample is

    b = 16*7*(3*5*7*11*13*17*19*23*29*31*37)^2 / 41^18.

It is positive and less than 1/4, has square reduced denominator, v2=4 and dyadic squareclass seven, and positive valuation at every odd prime <=37. At 41 its valuation is -18 and -7 is nonsquare mod 41 (7^20=-1 mod 41, and -1 is square), so it fails the proposed chart. The same obstruction works for every fixed lambda: choose an odd prime l>37 not dividing lambda and a positive numerator in dyadic class seven with prescribed nonsquare -b unit at l, via CRT, then divide by a sufficiently high even power of l. Choose the numerator also divisible by the required small primes. This produces arbitrarily small prepared inputs.

This does not show failure on the actual chosen detector fibers. It does show that a generic prepared-input existence theorem for this fixed-bridge compression is false. A successful six-coordinate rechart must either vary the bridge without spending a coordinate, using some genuine relation with existing witnesses, or impose a stronger preparation proven compatible with all integer witnesses, or use a different geometry.

The ten-variable double-square criterion is different. Its local-solubility proof does not give a rational point; the equivalent prescribed Kummer class on E_b must lie in the actual Kummer image rather than merely the Selmer group. The supplied Alpöge archive includes height, counting and non-density statements, not an assertion that such locally soluble genus-one torsors have rational points. This continuation does not resolve that additional existence assertion.
