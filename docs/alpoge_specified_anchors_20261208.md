# Specified anchors for the Alpöge-conditional 49/47/11 constructions

## Scope

Assume the owner's "conditional on Alpöge's" package as defined in [the regime note](alpoge_regime_20261208.md), specifically its explicit rational abc and EffectiveMordell.Plane/PlaneGenus components for this transfer. Retain the source group, formal comparison, prime supplier and BB pole inputs unchanged. This note gives a terminating fixed-coefficient recipe for the existing 49-variable quartic, the 47-variable sextic and the 11-variable degree-at-most-137729 family. It does not claim that the smaller Vojta-dependent 48/46 or degree-96513 families have an effective cutoff. It also does not claim that an enormous polynomial has been expanded or that the conjectures have been proved.

The preceding [effective trace note](alpoge_effective_trace_20261208.md) proves the necessary effective trace-index bounds for all allowed finite points and the effective binary-form contact estimate. The following bounds turn those into explicit anchor recipes. Integer ceilings and crude upper bounds can be used throughout. All logarithms in the inequalities are natural. The construction recipes use integer operations or terminating exact algebraic-arithmetic algorithms on fixed data; they do not search for a sufficient defining polynomial by testing its rational projection.

## 1. Common coefficient constants

For each root list of size n=6 or 8, take C0 by the constructive Belyi algorithm in the trace note, with eps=1/1000 for n=6 and eps=1/100 for n=8. To remove implementation choices, at each step select the least interior rational value of the current finite set in that algorithm. Use primitive integer polynomial factors and positive denominator q; any certified integer upper bounds specified there can be taken by increasing them, or by replacing log of a positive integer by the integer itself. Use C_S as the sum of the primes in the fixed soundness exclusion set S, and C_N=sum(1+|r|) over the roots r. One can use the union of the parent fixed soundness exceptions, primes <=17 and the primes of the fixed root differences and coefficients. This is a fixed finite set, not the input-dependent temporary avoidance set in the completeness proof. For the two detector transfers the local proof uses good unramified p>5, p!=7, the fixed root differences and 3; primes <=17 already contain these. If reproducing with a larger fixed exclusion set from the parent, use that finite set instead.

Put C_J=C0+C_S+C_N and C_T=2(C0+C_S)+C_N. At a nonzero contact value G(t), log weight of its exterior multiple primes is <=(1+eps)h(t)+d_t+C_J; its simple weight is >=(n-2-2eps)h(t)-2d_t-C_T. These follow by subtracting the exterior radical from log|num G| (the numerator before reduction is already coprime to the denominator for monic G), then subtracting the resulting upper bound for the multiple-prime weight. These constants are independent of all witnesses and B.

Let K=tower(3,12078) (the explicit rational-abc constant at n=999, exponent 1001/1000). The exact exponent calculation is 12*999+90=12078. Set C_X=K+3. This overestimates the additive constant of both the signed mixed-power and positive sixth-power bounds of the pinned v58 proof, including h((M-B)/8)<=h(M)+log 8 in the quartic and sextic route.

For the effective index bound in each trace chart, let M_f or M_s be the explicit integer index constant of Section 3 of the effective trace note: m²<=M_f(1+h(t)) for the abscissa trace, or m²<=M_s(1+h(T)) for signed slope. The duplication height constant is obtained by the homogeneous resultant/Bezout algorithm of that note. Take the first doubling satisfying its certified lower-bound criterion, using increasingly accurate height enclosures if necessary; to avoid stalling at a possible equality, it is equally valid to test each doubling with an absolute error bound 1/4 and accept when its lower bound exceeds the criterion. All relevant heights and finite coefficient-polynomial operations are on fixed data. In particular these algorithms terminate without relying on the desired definition of Z.

## 2. Forty-nine and forty-seven variables

Use the unchanged eight-by-eight contacts and point charts of the [49-variable quartic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/computation/abc_projective49_20261208/README.md) or [47-variable sextic](../computation/abc_sextic47_20261208/README.md).

Let H=h(M), M=B+8(X^8+Tsc²). The exact height inequalities give h(X)<=(501/997)H+C_X and 2h(Tsc)<=H+8h(X)+4. For X!=0, t=Tsc/X², so h(t)<=4H+6C_X+2. The index bound then gives m²<=C_m(H+1), with C_m=M_f(6C_X+7)+1. For X=0 soundness is immediate.

Using the proof in denominator_radical52_20261125, average the two simple-contact estimates with the opposite multiple-prime cost. This gives
 R >= (5/2-3eps/2) S_h - 3(d_x+d_y)/2 - C_T-C_J.
From x+y=2(M+16) we have d_x+d_y<=d_M+S_h-H+35, S_h>=H-35. Indeed d_(x+y)<=d_M and h(x+y)>=H-log 33. Outside 2 and den(X), nonzero negative depth of M is even. Consequently d_M<=H/2+h(X)/2+1. Substitution gives
 R >= (347/200)H-3h(X)/4-C_R,
where C_R=C_T+C_J+100 suffices.

If X!=0,m, the retained comparison at unit-input primes and the discard of nonunit primes give R<=(5/2)h(X)+(1/2)log(1+|m|). The absorption margin is 20309/199400>1/10. The lower contact bound also proves that at least one consumed prime exists, independently of the pole, whenever H>10(4C_X+C_R+C_m+1); thus the local extraction is not circular.

Define C=4C_X+C_R+C_m+1. Then any false tuple above that threshold satisfies
 H/10 <= C + (1/2)log(1+H),
using 1+|m|<=2C_m(H+1), log(2C_m)<=2C_m. Since log(1+H)<=sqrt(H) and H>=100 implies sqrt(H)/2<=H/20, it follows that H<=max(100,20C). Choose the explicit integer
 L=2(100+20C)+10, B=1+2^L.
Then B=1 mod 8 and H>=log B>L/2, a contradiction. Integer completeness is unchanged. This gives specified coefficient recipes under the explicit bundle inputs at 49 variables (degree four, 39 rows) and 47 variables (degree six, 37 rows), respectively. A literal decimal expansion of B is neither necessary nor attempted.

## 3. Eleven variables

Use the unchanged [degree-137729 construction](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/papers/conditional_few_variables/six_test_sum_20261125/linear_slope_anchor_20261208.md), with M=B+X^6+T^6, signed slope T, and the six-by-six contacts. Here h(X),h(T)<=(1001/2997)H+C_X, from the positive power lemma, also when a summand is zero. Thus m²<=C_m(H+1) with C_m=M_s(C_X+2)+1.

Using the n=6 constants from Section 1, the two lower bounds from symmetric_six_degree can be taken with errors C_a=C_T+C_J+53 and C_b=C_T+555:
 R >= (3/2)(H-d_M)-(3eps/2) S_h-C_a,
 R >= (1-eps) S_h-12H-d_M-C_b.
Indeed every lost simple prime in the second inequality divides the numerator of one of thirteen fixed translates 2M+32+k (-6<=k<=6), each of log size at most H+40. Apply d_x+d_y<=d_M+S_h-H+35 as before. With delta=1/666 the two inequalities give
 (1+delta)R >= (3/2-12delta)H-(3/2+delta)d_M-C_a-delta C_b.
Here d_M<=H/6+(5/6)h(X) exactly, as outside den(X) all nonzero pole depths are multiples of six. In particular, the lower contact bound is positive for H>10(4C_X+C_a+C_b+C_m+1), since its coefficient of H after the input bound is larger than 1/10. For false tuples the paired comparison gives R<=h(X)+log(1+|m|), even without using its full p² precision. Substitution yields the exact positive margin 1435058/2994003>1/10.

With C=4C_X+C_a+C_b+4C_m+10, we obtain
 H/10 <= C + 2 log(1+H).
For H>=1600, 2 sqrt(H)<=H/20, so H<=max(1600,20C). Take
 L=2(1600+20C)+10, B=2^L.
Then B=0 mod 8 and H>=log B>L/2. This supplies a specified fixed-coefficient eleven-variable polynomial of degree at most 137729 via the exact determinant recipe of the pinned source. Its zero-input factor, dyadic preparation, all inherited realization and guard arguments remain unchanged.

## 4. Status

The rational constants, branch-set genus argument, explicit abc normalization and anchor inequalities are proved above or in the linked effective trace note. The constructive Belyi polynomial can have an impractically enormous degree and the resulting anchor is even larger. These are specified recipes conditional on the explicit statements, not numerical small-coefficient bounds, not evaluated huge expansions, and not a verified implementation of the entire coefficient-generation algorithm. No claim is made that the Vojta exceptional-set constants in the 48-variable quartic, 46-variable sextic or 96513-degree determinant have become effective. No ordinary-abc-only effective bound is claimed. The 9/10-variable realization remains unresolved. Full repository verification was blocked by local DNS failure. 
