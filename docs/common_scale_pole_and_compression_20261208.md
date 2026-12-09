# Alternative common-scale pole and remaining compression barriers

## 1. A different seven-witness quadratic pole

Use the same prepared BB product-pole theorem as the [49-coordinate projective chart](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/computation/abc_projective49_20261208/README.md). Given inputs R,t (R=7c in the receiver), set D=t^2-R. A different seven-coordinate subsystem, with witnesses U,V,W,P,Q,p,q, consists of these five quadrics:

    V W = t^2-R,
    U^2-V^2 = R P,
    U^2-W^2 = R Q,
    P=p^2,
    Q=q^2.

Soundness at any consumed prime with v(R) negative odd: if t=0 or 2v(t)>v(R), then D has odd valuation, is nonzero, and hence V,W are nonzero. The two difference-of-squares equations force U nonzero and v(U)=v(V)=v(W). Indeed unequal valuations give an even valuation on the difference, impossible for R times a nonzero square, and a zero difference already forces equal valuations. This contradicts odd v(VW). Thus t!=0 and 2v(t)<v(R), exactly the pole's required inequality (equality cannot occur). This proof also covers p=0 or q=0.

Completeness for every prepared input b=R/t^2 in (0,1), of nonsquare dyadic class seven and with square reduced denominator: by the retained BB product-pole theorem choose v,w,z with

    z^2=(1-b)(v^4-b^2)(w^4-b^2).

The nonsquare b prevents zero factors. Put e_v=(v^2-b)/(v^2+b), a_v=2v/(v^2+b), and analogously for w. Then e_v^2+b a_v^2=1 and (1-b)e_v e_w is a nonzero rational square. Choose U with U^2=t^2(1-b)/(e_v e_w), a rational square; set V=U e_v, W=U e_w, p=U a_v/t, q=U a_w/t, P=p^2,Q=q^2. These satisfy the five quadrics. All divisions have nonzero denominators. No fixed bridge is imposed. This is a viable replacement at the SAME cost, not a six-coordinate result.

## 2. Exact obstruction to merging the two square tests

Replacing P=p^2 and Q=q^2 by a single P Q=p^2 looks like a saving of one coordinate. It destroys soundness even at good odd primes. For every R!=0,D!=0 set

    U=0, V=1, W=D, P=-1/R, Q=-D^2/R, p=D/R.

All four proposed quadrics hold identically, but for R=1/41,t=1 we have v_41(R)=-1 and v_41(t)=0, the forbidden pole valuation. This negative result concerns this merger, not arbitrary six-witness charts, nor the actual detector image. Together with the previous fixed-bridge obstruction, it identifies two different failed compressions. The independent square-class constraints cannot simply be replaced by a constraint on their product.

## 3. Kummer realization and sub-20 architecture

The [two-square one-parameter criterion](../papers/pole_parameters/two_square_one_parameter_20261208.md) still requires a genuine actual rational point in the specified Kummer class, not local solubility, a positive rank statement on an unspecified class, nor the existence of many points on the two-parameter BB surface. A rational section over Q(b) of its universal family would specialize at generic rational b of negative odd valuation, contradicting the already proved local obstruction. This observation does not exclude sections on a restricted actual-detector locus, a finite algebraic reparametrization compatible with that locus, or a new pole family. No actual realization theorem or nine/ten-variable polynomial is claimed.

The present quartic receiver uses the expanded three point roles over the quadratic field before the height, contact and pole coordinates are counted. The new effectivity proof uses no variable but does not reduce these charts. A promising structural alternative is to combine the prepared two-point elliptic-divisibility receiver with a genuinely uniform input-identification comparison on that same orbit: avoid requiring a second independent reference or multiplying the height budget by the quotient. The missing uniform comparison and integer completeness are substantive, not algebraic bookkeeping. For the existing three-point detector, the improved off-exceptional height margin does not control every etale component at a stronger ratio, and six-contact replacement still lacks a global radical/height proof. Neither this note nor the effectivity theorem claims a lower bound excluding <20 variables.

Next: investigate a coupled Kummer realization or new pole architecture, preserve the two parity tests while removing a common-scale register, and seek an input-identification receiver with fewer independent point roles. The common-scale algebra is independently symbolically checked; the merged-test counterexample is exact.
