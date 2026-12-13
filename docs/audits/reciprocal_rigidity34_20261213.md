# Reciprocal-free affine norm matrices: a rigidity theorem

13 December 2026. **A scoped obstruction, not a 34-variable definition.**
Retain the twenty-coordinate scaled carrier and the three contact slots of
[Center 35](../../papers/conditional_few_variables/center35_20261212/README.md)
(two contact rows). The four proposed comparison
coordinates are the two outputs and the two linear-system unknowns. This
note excludes deleting the reciprocal T by *any fixed affine rechoice*
of the four matrix coefficients in the existing carrier and contact
coordinates, provided the old quadratic score, the single-square norm
identity for AB, and the standalone two-output pressure are retained.
The obstruction is algebraic; it does not use Vojta.

## 1. A fixed scaled-center slice

Fix a genuine nonzero odd center label and two genuine reference/moving
point choices. Allow the rational input W=2X+1 to vary while these points
are fixed. The carrier rows are still satisfied: the scalar a and field
entries D,E_c,s,t,L scale as W^2, and lambda,f,g,Z as W. This follows
directly from Center 35, Carrier (1)-(3), or by substituting the scaling
in each row. In particular Q=-Nm(D)=q_0^2 with q_0=c W^2 for a fixed
nonzero rational c. No square-root coordinate is added. Work over
F=Q(W). Write

    K=(ell^2-q_0^2)/4, P=K/A,
    r_{i,+/-}=(-ell +/- q_0)/(2 alpha_i), alpha_i=1,3,7,
    U=product of the four marks with i=1,2,
    D_3=product of the two marks with i=3,
    B=chi U/(A D_3).

Here the products mean products of (A-r); ell,chi are fixed nonzero
rationals. The six marks are distinct, finite, and nonzero over F.
The tested class AB=chi U/D_3 is odd precisely at the six marks,
and even at A=0 and infinity. K is nonsquare, even in C(W), since its
four roots there are nonzero and simple.

Every fixed affine coefficient in all the retained public coordinates
has the following form on this slice:

    L = l_A A + l_P P + l_B B + h(W),

where the three l's are rational constants and h is in F. Our lemma
actually allows arbitrary h(W). The constants cannot depend on W.
This is the only use of the particular scaled carrier. A candidate
whose determinant is nonzero at some such genuine slice has nonzero
generic determinant there. The hypotheses below apply on every slice
where the claimed norm identity and nonsingular matrix are valid.

## 2. Squareclass rigidity of two affine coefficients

**Lemma.** Let L,L' be nonzero forms of the preceding shape. If
LL'/(AB) is a square in F(A), then, up to interchanging them, L=bB
and L'=aA with nonzero rational constants a,b and ab a rational
square.

Proof. At each of the four numerator marks both forms are regular.
The non-B part is a polynomial of degree at most two divided by A.
If a form is not proportional to B, it can vanish at no more than
two of these four marks. If neither is proportional to B, each
must vanish at exactly two disjoint marks, with odd multiplicity.

At each denominator mark every form with nonzero B coefficient has
a simple pole. If both have such coefficient the product is even
there, contrary to the tested class. If neither has it, each already
uses both its numerator zeros at its assigned pair, so neither
vanishes or has a pole at either denominator mark. Hence exactly one
has nonzero B coefficient. Let its assigned numerator pair be P_1
and the other pair P_2 (monic quadratics in A). They give U=P_1 P_2.
Then the two forms necessarily have the shape

    L = u P_1/A + b B,   L' = v P_2/A,

where u,v,b are nonzero and u,v can even be allowed in F.
Consequently

    LL'/(AB) = v (u D_3+b chi P_2)/(chi A^2).

Thus the degree-at-most-two polynomial u D_3+b chi P_2 must be
a scalar times a polynomial square. In particular it must have
zero discriminant as a binary quadratic (including a constant
polynomial; a nonzero linear polynomial cannot be a square).
The discriminant in the pencil parameter z of
disc_A(D_3+z P_2) is 16 Res_A(D_3,P_2). This identity follows by
expansion of two binary quadratics or by taking their roots.

Normalize A by ell and put f=q_0/ell. The resultants for all six
possibilities for P_2 have the following nonconstant factors,
up to nonzero rational constants:

    (1-,1+) : (f-1)(f+1)(4f-3)(4f+3)
    (1-,3-) : (f+1)^2(4f+3)(5f+2)
    (1-,3+) : (f-1)(f+1)(4f+3)(5f-2)
    (1+,3-) : (f-1)(f+1)(4f-3)(5f+2)
    (1+,3+) : (f-1)^2(4f-3)(5f-2)
    (3-,3+) : (f-1)(f+1)(5f-2)(5f+2).

Each has a simple nonzero root as a polynomial in f. Since
f=(c/ell)W^2, this gives a simple root over C in W, and the
resultant is nonsquare even over C(W). The quadratic polynomial in
z has nonzero leading coefficient (disc P_2 is nonzero), hence
has no zero over F. This contradicts the required pencil member.

Therefore one form, say L, is bB. Its partner must have no B
coefficient since it cannot have an odd pole at a denominator
mark. Write L'=a A+h+d K/A. The condition bL'/A square forces
b(a A^2+h A+d K) to be a square polynomial in F[A], up to the
square denominator A^2. If a and d are both nonzero, its
discriminant requires h^2=4adK, impossible because K has simple
roots and a,d are nonzero constants. If a=0, then h=0 by degree
parity, and the remaining constant bdK is nonsquare. Thus d=0,
a nonzero, h=0, and ab is square in F, hence in Q. This proves
the lemma.

## 3. Classification of the norm matrix

Write the proposed four-slot system as

    a_1 G+b_1 Y=R^2,   c_1 G+d_1 Y=V^2,
    H=C^2-2RV+GY.

Each entry is a fixed affine form as above. Assume nonzero
determinant in F(A), and assume the norm identity

    C^2 H=(C^2-RV)^2-AB(lG+mY)^2

holds identically on the matrix rows with C,l,m rational functions
of the public data. In particular the coefficient comparison
is necessary if this is the rational identity used for the old
BB completeness argument. Eliminating R^2,V^2 gives

    a_1 c_1=AB l^2,
    b_1 d_1=AB m^2,
    a_1 d_1+b_1 c_1-C^2=2AB lm.

These follow by comparing the coefficients of G^2,Y^2,GY. The
matrix variety projects dominantly onto the G,Y plane over an
algebraic closure, since square roots exist there, so coefficient
comparison is valid.

First suppose all four entries nonzero. The lemma forces each
column to contain a constant times A and a constant times B.
Furthermore a_1 d_1 must be square: by the three identities,

    C^2 = a_1 d_1 (1-AB lm/(a_1 d_1))^2.

The factor is nonzero, since its vanishing would imply
a_1 d_1=b_1 c_1 and determinant zero. Therefore the two diagonal
entries have the same type (A or B), as a mixed product has
odd order at the six marks. Up to interchanging columns, all
surviving matrices are of the form

    a_1=a_0 A, d_1=d_0 A, b_1=b_0 B, c_1=c_0 B,

with nonzero rational constants, a_0 d_0 and b_0 c_0 rational
squares. Indeed the diagonal product is square and the other
one has the same class. The coefficients l,m are constant
square roots up to signs, so C^2=(u A-v B)^2 for rational
nonzero u,v, u^2=a_0d_0, v^2=b_0c_0, uv=lm.
In particular C is nonzero generically.

If an entry vanishes identically, nonsingularity forces the
other two entries in its row and column nonzero. For example
if a_1=0, take Y=0, R=0, and G=V^2/c_1. The score is exactly
C^2 for arbitrary V. The other zero-entry cases are the same
after interchanging rows or columns, which leaves RV and GY
unchanged. Also C cannot vanish identically in a nonsingular
matrix, since the coefficient identities would imply
(a_1d_1-b_1c_1)^2=0.

## 4. Failure of standalone pressure, in both orientations

At an ordinary odd prime outside the constant coefficient support,
normalize v(A)=0 and let v(B)=e be odd. In the surviving nonzero
matrix take R,V of common sufficiently negative order -N.
For e>0, the determinant has order zero, and

    G ~ R^2/(a_0 A),    Y ~ V^2/(d_0 A).

For e<0 the determinant has order 2e, and

    G ~ V^2/(c_0 B),    Y ~ R^2/(b_0 B).

The notation ~ here means quotient congruent to 1 modulo p.
For N>|e|, the product dominates C^2 and -2RV, and its leading
class is a square because a_0d_0 and b_0c_0 are squares. Thus H
is a nonzero local square by Hensel at every such prime, even
though both outputs have order below -|e|/4. The proof covers
arbitrarily large negative depths in both orientations, not just
simple contacts. In the zero-entry case, the arbitrary remaining
output similarly violates its pressure bound with H=C^2.

This failure is not only the lack of a local parity argument:
on any fixed prepared rational public contact with AB positive,
squarefree class j=7 mod 8, nonzero C and determinant, and a
selected ordinary contact prime as above, there are rational
matrix/terminal witnesses exhibiting it. Choose R,V by rational
weak approximation with the displayed negative orders at that
prime. At every other prime of j, and at 2, take both sufficiently
small that H is a nonzero local square near C^2. At the real
place take them sufficiently small that H>0. The inverse matrix
is rational. The norm identity ensures the mutual residue
conditions at primes dividing the squarefree representative k
of H: a nonsquare unit class of AB at an odd prime dividing k
would force the norm on the right to have even order. The
other conditions hold by preparation, including k=1 mod 8.
If k=1 the original terminal uses zero parameters; otherwise
the retained Bhargava--Burungale v2 Theorem 2.3 supplies the
seven terminal witnesses exactly as in Center 35 section 4.
This is a global counterexample to the standalone matrix-plus-
terminal pressure assertion. It does NOT assert the two original
trace comparison equations also hold; their outputs are not
independent in the full defining system. In the zero-entry case
the square score already supplies rational terminal witnesses
without the BB input.

## 5. Scope and next directions

This rules out a broad family of reciprocal-free affine matrices
with the same score and explicit norm identity, including ones
that use P and arbitrary affine carrier traces in their entries.
It is not a lower bound for all four-variable comparisons or
six-variable terminal blocks. It does not exclude changing the
score, using the comparison equations in the norm identity,
using a different contact geometry, or a terminal whose
soundness is not a standalone valuation implication.

The prior width-neutral 35-variable construction is unchanged.
There is no new coefficient specialization or 34-variable
definition. A different joint comparison/terminal system must
break at least one of the stated hypotheses and prove rational
realization; in particular merely replacing T by a public
affine expression inside the same norm matrix is not sufficient.

Exact checks: run python -B scripts/check_reciprocal_rigidity34.py
with SymPy 1.14.0. The checker verifies the six resultants and
discriminants, the symmetric norm identity and 180 local matrix
examples (three coefficient sets, five primes, both orientations,
three odd orders in each orientation, two output depths).
Additionally, 540 contact-compatible examples use the actual centered point C=R, W=3, q_0=9/8, ell=1, chi=165, all six marks, five primes, three depths, three matrices, and two output depths. The center and input here need not satisfy the defining projection; the comparison equations are not imposed. The fixed constants are illustrative only.
The generic classification and weak-approximation/BB argument
are proofs on paper; the examples do not test complete comparison
or defining witnesses. Independent proof review is pending.
