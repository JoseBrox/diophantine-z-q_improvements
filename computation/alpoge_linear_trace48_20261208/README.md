# A stronger linear-trace anchor at 48 quartic variables

**Status.** Complete conditional transfer at the existing quartic width, not a new record in variable count. Retain the hypotheses of the [49-coordinate projective quartic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d39d9c48805e02d64073c06376a94c7af0ad939/computation/abc_projective49_20261208/README.md) and fixed-degree Vojta from the supplied Alpöge bundle. Use the [reduced polar divisor and simultaneous-pole bounds](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/ff58c5a5a71c216596ad83016102ad4c1a3d43d0/computation/alpoge_linear_trace41_20261208/README.md), for the same actual finite difference point A=U−V=[m]R0+T0. For every sufficiently large fixed B=1 mod8 the squared sum of system-48.json defines Z in Q, has exact degree four and 48 variables. Unlike the preceding 48-variable proof, keep the X4 register and eliminate the half-trace. This substantially improves the height margin, but uses 20 more monomials at the tested fixtures.

## 1. Replacement of the height and half-trace rows

Use the parent's two powers X2=X² and X4=X2². For X!=0 put t=Tr x(A), r=t+6. By the real lower bounds on both elliptic abscissas r>=0. Replace the old two height and half-trace rows by the single quadric

    M=B+8(X4²+2 Re(hp)+6 X2),

where h,p=h+s+t_pair are affine in retained field coordinates. The pair-chart identity 2 Re(hp)=X² t remains unchanged. Thus s=X^8+X² r>0 and M=B+8s>=B. The input X=0 is already integral. Every other row, including the eight-by-eight contacts, comparison and projective pole, is unchanged. The deleted half-trace x8 has no other consumer.

## 2. Denominator-depth bound and exact height absorption

For eps=1/1000 the 41-sextic reduced-polar argument, applied to the same actual t, gives

    sum_{p: f>=3}(f-2) log p <=3 eps h(t)+O(1),
    sum_{p: f odd>0} log p <=eps h(t)+O(1),

where f=v_p(den(t))=v_p(den(r)). Both constants are uniform on the actual cyclic group and its finitely many torsion cosets. These use fixed-degree Vojta, the reduced SNC polar fiber, the blowup of (O,O), and Mordell–Lang. No archimedean lower bound on |t| is assumed.

Write X=A_1/D and r=C/F in lowest terms, positive D,F, with r>0 (the case r=0 is s=X^8). Let g=gcd(D^6,F). Then

    s=A_1²(A_1^6 F/g+C D^6/g)/(D^8 F/g).

All numerator terms are nonnegative. At primes dividing D, cancellation can occur only when f=6d, d=v_p(D)>0, and its exponent is at most 8d<=2(f-2). Outside D, the cancellation is entirely from A_1² and divides F/g. Thus

    h(s)>=8h(X)-6 eps h(t)-O(1).

Also t=s/X²-X^6-6 gives h(t)<=h(s)+8h(X)+O(1). Since multiplication by 8 and addition of positive B reduce h(s) by at most log8, H=h(M)>=log B and

    h(X)<=gamma H+O(1), gamma=(1+6eps)/(8-48eps)=503/3976,
    h(t)<=lambda H+O(1), lambda=1+8gamma=1000/497,
    m²=O(1+H).

At a prime outside 2 not dividing den(X), a denominator of M has the depth of t unless a nonnegative valuation of X attenuates it by an even number. Therefore depth one implies odd f. At a prime dividing den(X), a pole depth below two is possible only at equal summand depths f=6d, hence f>=6. From the two bounds above,

    d_M=log rad den(M)
       <=H/2 + (1/2) sum_{f odd>0} log p + (1/2) sum_{f>=6} log p +O(1)
       <=H/2+(7/8)eps h(t)+O(1).

The [eight-contact estimate](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/denominator_radical52_20261125/README.md) before its specialization of d_M is

    R_u >= (5/2-3/200) H - (3/2)d_M -O(1).

Thus R_u>=alpha H-O(1), alpha=347/200-(21/16)eps lambda. On a false nonzero-input tuple the unchanged projective pole and unit-input comparison give R_u<=5 h(X)/2+(1/2)log(1+|m|). The positive exact margin alpha−5gamma/2 is about 1.416. The lower bound supplies a consumed prime independently of the pole for sufficiently large B. The index bound then forces H bounded on every false tuple, contradicting H>=log B.

## 3. Integer completeness

For integer n!=0 the canonical multiplication family has A=[n]R0, so M depends only on n and is fixed before contact prime selection. It is positive. The old dyadic integrality lemma gives Tsc=n² Tr x([n]R0) integral at two, so M=1 mod8. For X=0 use the old explicit zero-input chart, whose scaled trace is fixed and dyadically integral; M is positive for sufficiently large B. The eight-by-eight contacts and their original asymptotic c~4/z^4 are unchanged. The original Gaussian prime supplier, true-multiplication preparation, foreign-prime calculation, and actual BB pole realization therefore supply all remaining witnesses in the original order, without the half-trace coordinate. No new rational realization premise is used.

## 4. Replay and effectivity

The pinned parent Git blob is 3db157041a76d54b5e80f1a245f7c00dfb467ff5. Run node build.mjs /path/to/parent/quadrics.json --write. Independent triangular sparse and ordered-pair expansions agree at B=1,9,65,257: 38 quadrics, 1047 monomials, exact degree four, full support and content one by coefficient of X⁴; maximum coefficient bit length 33 at these fixtures. No fixture is certified defining.

The [effective exceptional-locus algorithm](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/ff58c5a5a71c216596ad83016102ad4c1a3d43d0/docs/alpoge_effective_exception_loci_20261208.md), with the reduced polar divisor added as in the 41 proof, gives a terminating fixed B recipe under the full explicit Alpöge statements. No giant coefficients or full algebraic geometry pipeline have been evaluated. The arithmetic suppliers of the pinned parent remain inherited. This alternative has the same width and degree as the existing 48 record and is not promoted over it merely for a larger absorption margin.

Next use the improved margin to investigate lower-degree asymmetric contacts. A six-register contact circuit still needs a genuine radical proof on all rational tuples; a smaller algebraic count alone is insufficient.
