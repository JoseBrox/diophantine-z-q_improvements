# Discarding input-denominator primes: degree 26,369 in eleven variables

**Theorem, conditional on Alpöge's and the retained inputs.** The signed
quadratic-anchor literal definition admits an integer-polynomial coefficient
prescription in **eleven total rational variables**, of total degree at
most **26,369**. This improves the degree ceiling 30,465 while retaining
the variable count, arithmetic hypotheses, and terminating fixed-anchor
convention. It is an upper bound for a finite coefficient prescription;
no expanded determinant, evaluated defining anchor, or numerical coefficient
height is claimed.

The improvement deletes the factors involving `1+X^2` and the shared scalar
guard. Its arithmetic cost is the loss of the consumed primes dividing the
input denominator. The signed-anchor radical bound has enough margin to
absorb that entire loss. No additional rational-point existence assumption
is introduced.

We retain the [signed anchor](../../../computation/affine_contact_width_20261209/signed_anchor.md),
[affine rechart](../../../computation/affine_contact_width_20261209/two_contacts.md),
[23-adic separator](../../../computation/affine_contact_width_20261209/separator_23.md),
and all their stated carrier, Vojta, effective-abc, compatible prime-supplier,
and prepared BB pole assumptions. The normalizer simplification is also
proved in the [arbitrary-precision continuation](../arbitrary_precision_pair_20261209/README.md).
The present smaller degree uses the original slope error and precision p^2,
not its more expensive jets.

## 1. Four simple factors, with no shared scalar guard

Let the two pairs be `(H_1,U_1)=(H,U)` and
`(H_2,U_2)=(H-R,U-A)`, the second evaluated in the opposite embedding
as in the source. Write

    F_Q=1/x(Q),       S_Q=y(Q)/x(Q),
    J_i=F_(H_i) F_(U_i)/X^2,
    E_i=X S_(U_i)-S_(H_i),
    W=(1+cJ_1)(1+cJ_2)(1+cE_1^2)(1+cE_2^2),
    t=1+c Tr(W)/(Nm(W)+1),       e=7c/t^2.            (1)

All original point and difference guards remain. Here X is nonzero;
the same exterior input factor supplies zero. Compared with the parent,
`g=((1+X^2)/X)^2` is replaced by `X^(-2)` and the entire shared factor
`G=1+1/(c(1+X^2)^6)` is removed.

At every good odd prime, abscissas have even valuation. Each nonconstant
term in a factor of W therefore has odd valuation when v(c) is odd.
Every factor has nonpositive valuation and residue one whenever integral;
zero errors give the factor one. This statement does not require the
input to be locally integral.

For slot valuations `w_1,w_2<=0`, the norm denominator has valuation
`w_1+w_2` when one is negative, and residue two when both are zero. Thus
it is nonzero and

    v(Tr(W)/(Nm(W)+1))>=-max(w_1,w_2)>=0.             (2)

At a consumed prime `v(c)=-mu`, mu positive odd, the physical pole's
negative-odd-denominator obstruction gives `v(t)<-mu/2` and therefore
`max(w_1,w_2)>-mu/2`. Every factor in that passing slot satisfies the
same strict bound. Hence

    v(J_i)>mu/2,       v(E_i)>mu/4.                  (3)

The zero-normalizer case is excluded directly by the cleared terminal
parity argument in Section 4 before division by t; no undefined pole
value is used in this deduction.

## 2. Compare only at primes where the input is integral

Retain from the consumed set just those primes with `e_X=v_p(X)>=0`.
At these primes (3) gives

    v(F_H F_U)>2e_X+mu/2>0,

so at least one member of each pair is formal. A formal point of depth
a has abscissa valuation -2a and slope valuation -a. A nonformal point
with unit abscissa has integral slope. A point reducing to `(0,0)` has
abscissa valuation 2b and slope valuation -b, with b>0.

All four mixed cases contradict the positive slope error:

* H formal of depth a and U with unit abscissa give
  `v(XS_U)>=0>-a`, so `v(E)=-a<0`.
* H with unit abscissa and U formal of depth b give
  `2b-2e_X>mu/2`, hence `e_X-b<0` and `v(E)=e_X-b<0`.
* H formal of depth a and U reducing to `(0,0)` with depth b give
  `a-b>e_X>=0`, hence `v(E)=-a<0`.
* H reducing to `(0,0)` with depth a and U formal of depth b give
  `b-a>e_X`, hence `v(E)=e_X-b<-a<0`.

Thus both pairs are formal in their intended slots. In particular E=0
cannot occur in any mixed case. On a formal pair, `v(E)>mu/4` implies
`v(E)>=1`; dividing by the numerator-point slope gives

    X-S_H/S_U in p^2 Z_p.

The same order-four relative formal logarithm estimate as in the source,
multiplied by the integral reference indices h and h-1 before subtracting,
gives

    X-m in p^2 Z_p                                  (4)

at every retained consumed prime. It does not divide a congruence by an
index divisible by p. Fixed torsion and the opposite embedding are
handled exactly as in the source comparison.

## 3. The signed height margin pays for all discarded primes

Write `R` for the logarithmic radical of all consumed primes and `R_0`
for the retained part. If `D_X` is the positive reduced denominator of X,

    R-R_0<=log rad(D_X)<=h(X).                        (5)

Let `H=h(M)` for `M=B+X^2+T`, with `T=2s_A,1`. The signed-anchor proof,
with epsilon=1/100, gives constants independent of B and all witnesses,

    R>=alpha H+(8/5)h(X)-C_1,
    m^2<=C_2(1+H),
    alpha=93/500-24/485=6621/48500>0.                (6)

Consequently

    R_0>=alpha H+(3/5)h(X)-C_1.                     (7)

For a sufficiently large fixed B, the source's uniform lower bound on H
makes (7) positive independently of the terminal equation. Thus the
restricted comparison set is nonempty; we have not assumed the very
congruence whose soundness is being proved.

If `X!=m`, (4) and numerator divisibility give

    2R_0<=h(X)+log(1+|m|)+O(1).

Combining with (5),

    R<=(3/2)h(X)+(1/2)log(1+|m|)+O(1).              (8)

Equations (6) and (8) yield

    alpha H+(1/10)h(X)<=(1/2)log(1+|m|)+O(1).

The index bound in (6) forces H to be bounded independently of B, a
contradiction for a sufficiently large fixed B. This proves soundness.

The same effective-anchor method from the signed source applies: take
computable nonnegative upper bounds for the fixed constants, choose H_*
beyond the positive-radical and logarithmic thresholds, and then choose B
so that the source's lower bound on H exceeds H_*. The discarded-prime
bound (5) has no new ineffective constant. After taking common upper
bounds for the fixed constants, the same H_* threshold formula works:
both the old and new contradictions drop a remaining positive multiple
of h(X) to give `alpha H<=(1/2)log(1+|m|)+C`. The supplied conjectural
statements remain assumptions, not established theorems.

## 4. Integer completeness, zero strata, and exact clearing

For a nonzero integer X=m, use the same canonical points
`A=[m]R`, `H=[h]R`, `U=[mh]R` and the same ordered fourteen-prime
supplier. Its temporary avoidance set includes primes dividing m.
Every selected prime is retained in R_0. At its successful slot each
pair has synchronized positive formal depth d; `v(J_i)>=4d` and
`v(E_i)>=3d`. Thus W has residue one in that slot.

If the other slot is a pole, the trace quotient in (1) reduces to the
reciprocal of the passing slot, hence to one. If both slots are units,
it reduces to 2/2=1. The trace quotient is therefore a unit at every
selected prime, giving `v(t)=-1` and `v(e)=1`.

The unchanged contact factorization puts every unprepared negative odd
valuation of c at a selected contact. At a nonselected prime with
nonintegral contact slope it gives positive even v(c). Thus the following
foreign-prime cases exhaust the remaining places. At foreign primes with
positive odd v(c), (2) makes the trace quotient integral, so t is a unit. At even v(c), the inverse square of t preserves
the physical parity. The fixed coefficient-seven prime and all bad primes
remain prepared. At the finitely prepared places and over the reals the
point functions are bounded, X=m is fixed nonzero, and c tends to zero.
Hence W tends to one, `t=1+O(c)` tends to one, and `e~7c` has exactly
the former real interval, square reduced denominator, and deep dyadic
class seven. The same BB theorem supplies the two ordinary pole parameters
and finite terminal root after the point and contact choices.

Here is the complete polynomial clearing. In the signed affine rechart
`deg(P)<=12`, `deg(Q)<=14`. Write the conjugate-pair functions as

    J_2=A_2/B_2,       E_2=A_3/B_3,

using the original chord formulas with their original guards. The weighted
numerator/denominator bounds are `(8,8)` and `(8,6)` respectively;
B_2 includes X^2. The first pair has `J_1=F_HF_U/X^2`, and E_1 is
polynomial of weight two. Set

    N=(QX^2+PF_HF_U)(QB_2+PA_2)(Q+PE_1^2)(QB_3^2+PA_3^2),
    L=(QX^2)(QB_2)Q(QB_3^2),
    J=Nm(N)+Nm(L),
    K=QJ+P Tr(N conjugate(L)),
    R_poly=(K^2-7PQJ^2)(Q^2-49P^2v^4)(Q^2-49P^2w^4). (9)

Then W=N/L and t=K/(QJ) on the retained guards, and

    R_poly=(Q^3J)^2 (t^2-d_0)(1-d_0^2v^4)(1-d_0^2w^4),
    d_0=7P/Q.

This is the same prepared BB pole after the parent's invertible change
of its two free parameters. Its nonzero square multiplier is absorbed
in the monic terminal root `q^2=R_poly`, with q=0 allowed.

At a consumed odd prime J cannot vanish, by the valuation/residue proof
of (2). If K vanished, the first factor of R_poly would have odd valuation.
In each remaining factor the two summand valuations are distinct even
integers, since v(P/Q) is odd; its valuation is therefore even. This
contradicts the square equation. Thus K=0 is excluded before recovering
the physical scalar. The old point and contact guards suffice. In
particular no new nonzero error, ordinate, or terminal-root restriction
has been added.

## 5. Degree, separator, and all rational base tuples

The four numerator factor weights in (9) are 16,22,16,28, while their
denominator weights are 16,22,14,26. Therefore the exact upper ledger is

    N:82,   L:78,   J:164,   Tr(N conjugate(L)):160,
    K:178,  R_poly:412,    q:206.                    (10)

Each small terminal factor has weight 28. The old whole-character guard
has degree at most 38. The point-algebra rank is 64 and adjoining the
monic terminal root gives rank 128, as before.

Retain the six point-sign separator T_* and its nonvanishing denominator
D_* from the 23-adic source. In the affine rechart `deg(D_*)<=16`.
For the ten ordinary base coordinates xi_j set

    E_190=1+sum_{j=1}^{10} 23^j xi_j^190,
    N_*=D_* E_190,
    Omega=N_* T_*+23^k q.                            (11)

The summands of E_190 have different valuations modulo 190; hence it is
nonzero at every rational base tuple. As in the source, let V be the
maximum negative 23-adic base-coordinate depth, and let d_i be the six
split slope depths. The attached checker verifies all 64 vertices of
`[0,2]^2 x [0,1]^4` and proves the majorants

    max root weight=206,
    max(root weight-2 sum d_i)=190.

The degree functions use only addition, positive scaling, and maxima of
affine functions. They are convex, including after subtracting twice the
total depth; the vertex bound therefore covers the entire box. The zero
base-depth case is treated by the same coefficient-operation list. It
follows that

    -v_23(q)<=190V+2 sum d_i+C

with a computable fixed coefficient constant C. Taking `k>C+15` gives
exactly the parent's separation of all different point characters and
opposite terminal roots. A zero terminal root is admitted. This argument
holds on every rational base tuple, including where the guard vanishes.
Both terms of Omega have weight at most 206.

Use the parent's matrix-coefficient positive envelope `C_0 r^103`,
`r=1+sum xi_j^2`, and the translated guarded determinant

    X det((G_whole Y+C_0 r^103)I-M_Omega).

Its degree is at most

    1+128 max(206,1+38)=26,369.

The ordinary count remains input, six point slopes, one contact coordinate,
two pole parameters, and one finite-character selector. Clearing fixed
coefficient denominators and dividing by content gives the integer
polynomial prescription. No coefficient or dimension in this ledger is
an additional existential variable.

## 6. Reproduction and scope

Run from the repository root:

    python -B papers/conditional_few_variables/denominator_discard_degree_20261209/check.py

The checker replays exact quadratic-field clearing identities, all four
mixed local branches on finite boxes, the gate valuation rules, the strict
rational absorption margin, and all 64 separator corners. These finite
checks supplement the uniform proofs; they do not prove the retained
arithmetic suppliers or evaluate the defining anchor. The contribution
is the input-denominator loss argument and its smaller complete polynomial
prescription. It does not lower the eleven-variable count or any quartic
variable record.
