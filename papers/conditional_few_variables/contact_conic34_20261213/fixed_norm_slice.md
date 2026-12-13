# The matrix's known norm cannot simply replace a BB norm pair

13 December 2026. A local obstruction on prepared rational norm data,
including an exact example on the original six-mark contact and matrix.
This is not a general six-witness terminal obstruction.

## 1. The proposed specialization

In the aligned Pythagorean terminal of
[the earlier audit](../../../docs/audits/conditional_fibers_20261212/quartic_routes_20261213/quadratic_pencil/pythagorean.md),
put r=A/B and zeta=AB. After removing the two coefficient copies,
the three equations read

    U^2-V^2=r p^2,
    U^2-W_t^2=r q^2,
    H=V^2+W_t^2-U^2.

The existing matrix supplies a norm representation
H=c_0^2-zeta d_0^2, with

    C=A-S, Delta=A^2-S^2,
    c_0=(C^2-R_g V_g)/C,
    d_0=(Y_g+S G/B)/C
        =(V_g^2+(S/B)R_g^2)/Delta.

These are quantities in the proof, not extra polynomial coordinates.
The tempting way to eliminate a terminal witness is to set
V=c_0, q=B d_0, q'=A d_0 in the physical terminal. However the
remaining curve requires

    U^2=c_0^2+r p^2,
    W_t^2=H+r p^2.                                    (1)

Having a rational point on the norm conic for H does not
establish a rational point on (1).

## 2. A local obstruction

Suppose l is an odd prime with l=1 mod 4, r a nonsquare unit,
v_l(c_0)>0 and d_0,B units. Then H reduces to -zeta d_0^2,
a nonsquare unit because zeta and r have the same unit
squareclass and -1 is square.

Homogenize (1) with Z. Any projective Q_l point can be scaled
to integral coordinates U,W_t,p,Z with at least one unit.
Reduction modulo l of the first row forces U=p=0, since r
is nonsquare. The second forces W_t=Z=0, since H is nonsquare.
This is a contradiction. It excludes the entire projective
curve, including possible points at infinity.

The obstruction is compatible with every BB preparation
condition. For example take zeta=r=7, B=1, c_0=20, d_0=1 and
H=393=3*131. Its positive squarefree class is 1 mod 8,
prime to 7, and square modulo 7. The number 7 is square
modulo both 3 and 131, the latter by 20^2=7 mod 131.
The prime l=5 obstructs (1). Thus the retained
[BB v2 Theorem 2.3](https://arxiv.org/html/2611.16130v2#S2)
does give the unrestricted two-parameter terminal, but the
specialization to the given norm pair has no local point.

## 3. Exact example with the old contacts and actual matrix identity

For the true integer input X=0 use W=1, C_ell=R_ell, q_0=1/8
from Center 35. Use illustrative ell=227, chi=15ell, and
its exact gamma=7^10/(1+120*7^10). Choose

    A=-99/8, P=(ell^2-1/64)/(4A)=-99935/96,
    N_i=alpha_i A+P/alpha_i+ell, alpha_i=1,3,7,
    B=chi*(7/3)*N_1*N_2/N_3
      =-199647120809815/1613664,
    zeta=2196118328907965/1434368.

Its positive squarefree representative is

    j=5124885879579895
      =5*11*13*37*227*431*1223*1619 = 7 mod 8.

Put m_*=2j, R_g=m_*/(1+17012 m_*), V_g=4R_g.
Take T=gamma^2 A^2/B, S=gamma A, and the original rational
inverse formulas for G,Y_g. The resulting score H is positive,
and H is a nonzero local square at 2 and at every prime of j.
The exact norm identity gives the other reciprocal conditions,
so the original seven-variable terminal has rational witnesses
by BB. The checker verifies these assertions with fractions,
including the prime factorization and valuation/residue tests.

At l=17 the reductions of A,B,S,C,Delta are 11,9,13,15,3,
respectively. The ratio r=A/B is nonsquare; equivalently
zeta is nonsquare. R_g=1, V_g=4 modulo 17, so C^2=R_g V_g
there. The norm second numerator V_g^2+(S/B)R_g^2=8 mod 17.
Hence v_17(c_0)>0 and d_0 is a unit. Section 2 excludes the
fixed-norm specialization even over Q_17.

This example uses the genuine contact rows and the exact matrix
norm representation at a genuine centered point. The two
trace comparison equations are NOT imposed. Its illustrative
constants are not defining coefficients, and its j contains
an auxiliary prime that would be excluded by the full locks.
We therefore do not claim a counterexample to the complete
35-variable definition or to every possible choice of its
integer witnesses.

## 4. Consequence and open route

A theorem that merely uses H>0, the original prepared BB
classes and the presence of the matrix norm representation
cannot justify fixing that representation in the aligned
terminal. One must allow a norm rotation (or an entirely
different joint parameterization), and give a literal
quadratic circuit accounting for its coordinates. This
obstruction rules out the proposed fixed-norm reuse, not
arbitrary six-variable receivers or norm rotations adapted
to the actual comparison equations. A local obstruction is
stronger here than just failure to find rational points.

Run python -B scripts/check_contact_conic34.py for the
exact arithmetic replay of both examples.
