# Arbitrary fixed local precision without another ordinary coordinate

**Theorem, under the retained receiver inputs.** For every fixed integer
`N>=0`, the eleven-variable paired-comparison construction can replace its
local tests by rational functions of the same point and input coordinates
so that every retained consumed good prime satisfies

    X-m in p^(4N+4) Z_p.

The integer completeness construction and prepared pole theorem remain
valid after enlarging the fixed finite exceptional set. The shared scalar
guard is deleted; the simpler norm/trace gate is verified below. No ordinary coordinate is added. This is a local
precision theorem, not a smaller defining-variable count or a smaller
degree: rational-function degrees and the cost of a quartic compilation
can grow with N.

The starting receiver and notation are those of the
[fourth-order paired comparison](../reduction_under10_20261209/fourth_order_pair.md)
and its linked sources. The same replacement also works with the other
established anchors employing the same paired gate. All arithmetic
existence assumptions are retained. The local formal-series calculations
below are independent of abc and Vojta.

## 1. A rational jet for the reciprocal formal logarithm

On `E:y^2=x^3-Dx` put `S=y/x`, `F=1/x`, and `w=D/x^2`. Define rational
numbers

    a_k=binom(2k,k)/4^k,        b_k=a_k/(4k+1),
    c_0=1,
    c_n=a_n-sum_{k=1}^n b_k c_{n-k},
    P_N(w)=sum_{n=0}^N c_n w^n,
    Lambda_N(Q)=S_Q P_N(D/x(Q)^2).                     (1)

Thus `P_N` is the degree-N truncation of

    (1-w)^(-1/2) / B(w),     B(w)=sum_{k>=0} b_k w^k.

In particular `P_0=1`, `P_1=1+2w/5`, and
`P_2=1+2w/5+22w^2/75`. These are rational functions of the original
point charts, with no new rational parameter. Their only possible point
poles are already among the old identity and zero-abscissa exclusions.

Let p be a good odd unramified prime, with D a unit, and exclude all
`p<=4N+5`. For a point Q formal at depth d, put `z=-x/y=-1/S`.
The formal auxiliary parameter

    t=z sqrt(1-w)

has depth d and satisfies `x=t^(-2)`, `y=-t^(-3)sqrt(1-Dt^4)`.
It is only a power-series parameter in the proof, not another coordinate.
The invariant differential and its normalized integral give

    dx/(2y)=dt/sqrt(1-Dt^4),
    log_E(Q)=t B(w),       w=Dt^4.

Every coefficient of `P_N` is p-integral: the recursion has denominators
supported among 2 and the integers `4k+1`, `k<=N`. The omitted terms
of `B(w)` have valuation at least `4(N+1)d`. To check the only
possible denominator loss, write `k=N+1+s`. At `s=0`,
`p>4N+5` gives `v_p(4k+1)=0`. For `s>=1`,
`p^(s+1)>4N+4s+5`, hence `v_p(4k+1)<=s` and

    4kd-v_p(4k+1) >= 4(N+1)d+(4d-1)s.

The other series `(1-w)^(-1/2)` is p-integral. Truncation and the
unit constant term of B therefore give

    Lambda_N(Q)=(-1/log_E(Q))(1+epsilon_Q),
    v(epsilon_Q)>=4(N+1)d,
    v(Lambda_N(Q))=-d.                                (2)

This statement is valid over either unramified local slot of the carrier.
It uses convergent formal-group series, with the denominator estimate
covering the entire infinite tail, not just finitely many coefficients.

## 2. First force both points to be formal

For each reference/numerator pair `(H_i,U_i)`, replace its old reciprocal
product factor by the asymmetric factor

    A_i=1+c F_(H_i)+c^2 F_(U_i)^2.                    (3)

There is no factor `g=((1+X^2)/X)^2` and no shared factor
`G=1+1/(c(1+X^2)^6)` in this construction. Both reciprocals have even
valuation at every retained good prime. For any odd `v(c)`, the three
summands in (3) have respective valuations

    0,       v(c)+v(F_H) (odd),
    2v(c)+2v(F_U) (2 modulo 4).

They are pairwise distinct. Thus A_i never vanishes, has nonpositive
valuation, and has residue one whenever integral, for either sign of
the odd valuation of c.

At a consumed prime write `v(c)=-mu`, with mu positive and odd.
The passing-slot argument proved in the next section gives
`v(A_i)>-mu/2`. Its two nonconstant summands imply

    v(F_H)>mu/2,       v(F_U)>3mu/4.

Both points are therefore formal at the identity, without any condition
on the input's valuation and without testing the jet at a nonformal point.
No exceptional treatment of primes dividing `1+X^2` is needed.

## 3. The jet comparison and primitive-index subtraction

For the same pair define

    E_N=X Lambda_N(U_i)-Lambda_N(H_i),
    C_N=E_N^2 (x(H_i)x(U_i))^(2N+1).                 (4)

Use the additional factor `1+c C_N`. Since every nonzero abscissa
has even valuation, C_N has even valuation whenever nonzero, at all
good primes; zero errors are permitted. Thus this factor has the same
nonpositive-valuation/residue-one property as in the source.

The new product W consists of (3) and `1+c C_N` for each of the two
pairs `(H,U)` and `(H-R,U-A)`, the latter in the opposite embedding
as before. Use the simplified normalizer and physical pole

    t_0=1+c Tr(W)/(Nm(W)+1),       e=7c/t_0^2.         (4a)

Here t_0 is separate from the formal parameter t in Section 1. To verify
the gate, write `w_1,w_2<=0` for the two local slot valuations of W.
When either is negative, `v(Nm(W)+1)=w_1+w_2`. When both are zero,
both slots have residue one, so that denominator has residue two and is
a unit. Thus `Nm(W)+1` cannot vanish at an odd-valuation place, and

    v(Tr(W)/(Nm(W)+1))>=-max(w_1,w_2)>=0.             (4b)

The cleared terminal parity argument in Section 4 excludes `t_0=0`
before dividing by it. At a consumed prime, the pole's exclusion of
negative odd denominator depth then gives `v(t_0)<-mu/2`. In (4a) this implies that the trace quotient
has valuation `<mu/2`; in particular it is nonzero. Equation (4b)
therefore yields a passing slot with `w_i>-mu/2`. Every factor of W
has nonpositive valuation there, so each satisfies the same strict bound.
This proves both formality conclusions above and

    v(C_N)>mu/2.

Write the two positive formal depths as a,b. Using (2), (4) gives

    v(E_N)>(2N+1)(a+b)+mu/4,
    v(X-Lambda_N(H_i)/Lambda_N(U_i))
       >(2N+1)a+(2N+2)b+mu/4 >=4N+3+1/4.

Since valuations are integral, the last difference belongs to
`p^(4N+4) Z_p`. Infinite error valuation is included.

Let h,j,m be the free indices of H,U,A. The retained torsion-killing
logarithm identity is `j log(H)=h log(U)`. Formula (2), without
dividing a congruence by h, yields

    h Lambda_N(H)/Lambda_N(U)=j(1+theta),
    v(theta)>=4(N+1)min(a,b)>=4N+4.

Multiplication of the ratio congruence by the integer h therefore gives
`hX-j in p^(4N+4) Z_p`, including when p divides h or j. Nonidentity
formal points cannot have zero free index at the retained good primes.
The difference pair gives
`(h-1)X-(j-m) in p^(4N+4) Z_p`. Subtract to obtain

    X-m in p^(4N+4) Z_p.                              (5)

In particular local integrality is deduced rather than assumed. The
fixed torsion and the two local embeddings are handled exactly as in the
fourth-order source. All reference and difference-point guards remain.

## 4. Ordered integer realization and all foreign primes

For a nonzero integer input X=m, use the same canonical points
`A=[m]R`, `H=[h]R`, `U=[mh]R`. Before selecting primes enlarge the
fixed avoidance set by the finitely many primes `p<=4N+5` and any
new fixed coefficient supports; the temporary set avoids the divisors
of m. Retaining the source's larger avoidance set is harmless. This is within the existing supplier's
fixed-exclusion allowance.

At a selected simple prime, c has valuation -1 and each pair has
synchronized depth d>=1. The two nonconstant terms of (3)
have valuations at least `2d-1` and `4d-2`. The exact relation
`log(U_i)=m log(H_i)` and (2) give

    v(E_N)>=(4N+3)d,
    v(C_N)>=2(4N+3)d-4(2N+1)d=2d.

Thus every new gate factor is congruent to one on the intended slot.
No increase of selected-prime formal depth is needed. At a selected
prime, one slot of W has residue one. If the opposite slot is a pole,
the quotient `Tr(W)/(Nm(W)+1)` reduces to the reciprocal of the passing
slot, hence to one. If both slots are units, its residue is 2/2=1.
Thus this quotient is a unit, `v(t_0)=-1`, and `v(e)=1` as required.

At every foreign prime with odd v(c), the parity arguments for (3) and
(4) hold for arbitrary actual point data, including nonformal points.
They give precisely the old residue-one/nonpositive alternative.
At a foreign prime with positive odd v(c), (4b) shows that the trace
quotient is integral, so t_0 is a unit and e has positive odd valuation.
At even v(c), multiplication by the normalizer's inverse square preserves
the physical parity. The prime of the fixed coefficient seven and all
small or bad primes remain in the prepared set.

At those finitely prepared places, and over the reals, the point
neighborhoods can avoid the old finite poles of the new rational functions.
Their higher orders do not add a new pole locus. The supplier still makes
c tend to zero while these functions stay bounded. Consequently W tends to one and `t_0=1+O(c)` tends to one. The actual scalar has
the same positive real interval, square reduced denominator, and deep
dyadic class seven as in the source. The two ordinary BB parameters and
the finite terminal root are then supplied after the point and contact
choices, in the same order as before.

The zero norm denominator is excluded by (4b). For an explicit clearing,
write `c=P/Q`, `W=N/L` on the retained guards, and set

    J=Nm(N)+Nm(L),
    K=QJ+P Tr(N conjugate(L)),
    R=(K^2-7PQJ^2)(Q^2-49P^2 v^4)(Q^2-49P^2 w^4).

The monic terminal equation is `q^2=R`, with the same invertible pole
parameter change as in the source. Its exact physical identity is

    R=(Q^3J)^2 (t_0^2-d_0)(1-d_0^2 v^4)(1-d_0^2 w^4),
    d_0=7P/Q.

At a consumed prime K cannot vanish: otherwise the first factor has
odd valuation, while each of the other factors has even valuation,
contradicting the square equation. The latter even valuations follow
because `v(P/Q)` is odd, so the two summand valuations in each factor
are distinct even integers. Zero terminal roots are still admitted on
the valid nonzero-normalizer locus. No new global local-to-global
assertion is used. Zero input is handled by the same
exterior input factor.

## 5. Consequence and limitations

For a false input-label equality the stronger discrepancy estimate is

    (4N+4)R <= h(X)+log(1+|m|)+O(1).                  (6)

Every N here is a fixed coefficient choice. The original source has
already fixed a contact scheme whose radical is large enough independently
of the terminal equation; the replacement therefore preserves its
soundness. Equation (6) may also help a different contact scheme, but only
after both its positive radical bound and its complete ordered realization
have been proved. A radical lower bound that can vanish on unbounded
witnesses cannot be repaired merely by increasing N.

All new expressions are rational functions of existing ordinary and finite
point coordinates. They may be cleared, guarded, and adjoined to the
same finite-algebra compiler without an additional ordinary variable.
The relevant polynomial degrees and coefficient bounds must be recomputed
for each new receiver; no improved degree or quartic variable ledger is
claimed here.

## 6. Reproduction

Run from the repository root:

    python -B papers/conditional_few_variables/arbitrary_precision_pair_20261209/check.py

The standard-library checker verifies exact jet convolution identities,
both signs of the parity detector at rational fixtures, all-depth
integer-rounding profiles, and exact rational elliptic multiples with
several jet orders. The infinite-tail estimate and global supplier
transfer are proved above, not inferred from those finite computations.
