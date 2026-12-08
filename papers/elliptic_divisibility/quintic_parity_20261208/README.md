# One-register signed quintic parity gate (103–107 quartic coordinates)

## Scope and provenance

Audit continuation of [PR #2](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/2), in particular the variable-bounds chat's [denominator-parity checkpoint](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/be3f7cb7675a27a4f8723d00108f33b8a64bfa80/papers/elliptic_divisibility/denominator_parity_20261208). This is a **partial detector**, not an integer definition. It inherits the elliptic group/comparison, modular and aggregate heights, Gaussian prime supplier and Bhargava–Burungale native-converse inputs of the pinned parent. It adds no mass hypothesis. The sufficient fixed anchor is ineffective. The earlier 104–107 parity circuits and the all-depth finite-place circuits are distinct alternatives; neither their intersection nor global exactness follows automatically.

Fix any finite set S of primes. For every sufficiently large fixed even anchor exponent N, the new quartic accepts every integer and forces each prime p of the reduced denominator to have depth l satisfying l mod 2 = 1_{p in S}. In particular S empty implies square denominators, **not** integrality. At the same amplifier length a it uses one fewer rational coordinate and one fewer quadratic residual than the prior signed-septic gate. At a=6,...,10 the widths are 103,...,107 and the row counts are 86,...,90 (input included). At width 107 one can now take a=10 instead of 9, improving the false-input exponent from 112/3855 to 112/7695 (up to a fixed logarithmic factor).

## 1. One-register quadratic normalization

Use the restored scalar circuit of [the parent](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/c6b98a4c8a5a6fff3c381c2537ec84f075a07fb0/computation/paired_scalar_twists_20261208). Write X=x1, s=X²=x37, A=2401, B=2268945*2^20, Y2=(A+B*s)^2. The retained degree-six scalar F is the cubic f(s):

    f(s)=2731722*(A+B*s)*(A-1+B*s)*(32*(A+B*s)+343).

Put H(s)=s*(s-1)^2*(s-4)^2. Polynomial pseudodivision gives L*H=f*Q+V with L=f_3^3 nonzero, Q,V integral of degree at most two, and f_3 the leading coefficient. For P=P0+P1*s+P2*s² put

    lin(P)=(B²*P0-A²*P2)+(B²*P1-2*A*B*P2)*s+P2*Y2.

On the retained rows lin(P)=B²*P(s). Add just one coordinate Z with the quadratic residual

    L*B²*Z²-F*lin(Q)-lin(V)=0.

This is equivalent on every rational parent fiber, including zero, to Z=+/-P5(X), where P5=X*(X²-1)*(X²-4). The compiler performs integer pseudodivision and independently checks the exact identity; primitive normalization divides by the fixed nonzero gcd only.

Set K=product of the odd primes in S, e=1 if 2 is in S and 0 otherwise, and choose the unique r in {1,3,5,7} such that K*r=7 mod 8. Use the affine expression

    R=4*K*(2^e*Z+r).

No register for R is needed. For any integer X, P5 is divisible by 8 (among five consecutive integers there is a multiple of 4 and another even number). Choose Z=abs(P5). Then R>0, v2(R)=2, and R/4=7 mod 8, for either e. For a nonintegral X with v_p(X)=-l<0, all five factors of P5 have valuation -l. The constant r cannot cancel the strictly negative valuation of 2^e*Z. Thus

    v_p(R)=1_{p in S}-5*l     (p odd),
    v_2(R)=2+e-5*l.

Both are negative, and odd exactly when the desired parity condition fails. In particular R never vanishes on a rational fiber, integral or not.

## 2. Native pole and both projection directions

Use the exact seven quadratic native projective rows, with ten coordinates M,K0,T,P0,Z0,p0,q0,X0,U0,V0:

    R*K0=M²
    T*(1-K0)=1
    R*P0=p0²
    R*Z0=q0²
    X0=1-P0*Z0
    U0*V0=T²-R
    (X0+P0-Z0)*U0=(X0-P0+Z0)*V0.

Every occurrence of R is affine in Z, so these rows remain quadratic. Suppose v_p(R)<0 is odd. Then K0=0 or has odd valuation, and v_p(1-K0)<=0, hence v_p(T)>=0. Consequently U0*V0 has finite odd valuation. Each of P0,Z0 is zero or has odd valuation, and the valuations of 1+P0 and 1-P0 agree and are finite; the same holds for Z0. Factor the last row as (1+P0)*(1-Z0)*U0=(1-P0)*(1+Z0)*V0. It forces equal valuations of the two nonzero coordinates U0,V0, a contradiction. This proves exclusion at every prime and depth, including all projective zero branches, without a converse theorem.

For an integer choose the positive R above. Put P=product of p^(floor(v_p(R)/2)+1) over odd primes of positive odd depth in R, L0=4P, d0=4L0+1. Let m be the largest integer <=sqrt(R)*d0 congruent to 2P mod L0. It is positive and the inequality is strict since R is a dyadic nonsquare. Set M=m/d0, K0=M²/R, T=1/(1-K0), b0=R/T². Then

    0<b0=(R-M²)^2/R<4L0²/d0²<1.

At odd primes of odd R-depth, K0 has positive valuation. Every other prime of odd denominator depth of b0 is impossible since v_p(b0)=v_p(R)+2v_p(1-K0). At 2, M has depth 1, K0 is a unit of class 7, and 1-K0 has depth 1. Thus b0 has square reduced denominator, v2(b0)=4, and squareclass 7 over Q_2.

Apply exactly the retained [native lemma](https://github.com/elliotglazer/diophantine-z-q/blob/ebc772961adcfd9f0df0dbc5af719f7d3fa4860a/manuscripts/quartic_v22.tex#L181-L236), which gives e0,p,u,v,q with e0²+b0*p²=1, u*v=e0*(1-b0), u²-v²=b0*q². Since b0 is nonsquare, e0 is nonzero, and then u,v are nonzero. Sign choices allow e0,u,v positive. Use

    P0=(1-e0)/(1+e0), Z0=(u-v)/(u+v),
    p0=R*p/(T*(1+e0)), q0=R*q/(T*(u+v)),
    U0=T*u, V0=T*v/e0, X0=1-P0*Z0.

Substitution verifies all seven rows even if p or q vanishes. The gate is independent of the retained mixed comparison preparation, so combine the integer lifts. No new integer-membership test is used.

## 3. Count and verification

The original scalar and comparison rows are unchanged. At amplifier length a>=6, k=2^(a-1), the pure sparse base has width 86+a. Adding Z and the ten native coordinates yields 97+a. The uniform false-input estimate is the [twist-height-gap estimate](https://github.com/JoseBrox/diophantine-z-q_improvements/tree/4c9fe33c3490483b4d0acfad722ebc9e289f5bc2/papers/elliptic_divisibility/twist_height_gap_20261208): O(H^(112/(15*(k+1)))*(1+log H)^s0) for some fixed s0, where H is the naive height and the count is of distinct inputs, not witnesses. No change to its hypotheses or proof is needed. Width 103 gives exponent 112/495; width 107 gives 112/7695. Neither estimate implies absence or finiteness of false inputs.

The exact compiler consumes the pinned JSON computation/input_twist_scalar107_20261207/system-semilocal-107.json at d1060d35b43a0a907825aa48eabbcf5c3b18fa0e, Git blob db6f826392d6798c2df26e00bf00bb502c0d563a. Run:

    node build.mjs /path/to/system-semilocal-107.json 20 1 0 --write
    node build.mjs /path/to/system-semilocal-107.json 20 1055 1
    python3 check.py

All 20 fixtures (K=1,1055; e=0,1; a=6..10) were expanded by two independent exact coefficient algorithms. Every expansion has degree four, full coordinate support, content one, maximum coefficient 608 bits; the monomial counts are 1021,1024,1027,1030,1033. N=20 is a coefficient fixture, **not** a certified sufficient anchor. The local checker passed 12,012 integer normalizations, 57,024 rational pole profiles, and 492 exact rational native preparations. These are finite checks of the altered interfaces, not an independent proof of the inherited global arithmetic inputs. Full local checkout/repository verification and PDF rebuild were unavailable (DNS failure). The global 107 and 16 targets are not established by this package.

Credit the variable-bounds chat for the previous parity circuit and the twist-height proof, Carbon for the mixed-carrier architecture, and the lead review for the one-register pseudodivision compression and verification.
