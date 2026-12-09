# A degree-one sum section with nonisogenous elliptic factors

**Result.** Nonisogeny of the two elliptic double covers does not exclude
a rational section of the sum map on their Kummer surface. This gives an
explicit obstruction to removing the exceptional set in Section 3 of
[the contact note](contact_followup.md) by that hypothesis alone. It
does not rule out more carefully chosen quartics or an argument using
the additional receiver equations.

Take

    A(x)=(x^2-1)(x^2-64),
    B_0(y)=(y^2-961)(y^2-1024).

Both quartics have four distinct rational roots. On the double cover

    Y: q^2=A(x)B_0(y)

set, for t!=0,

    x=t-240/t,       y=t+240/t,       q=A(x).

The identity x^2-y^2=-960 gives

    x^2-1=y^2-961,       x^2-64=y^2-1024,
    A(x)=B_0(y).

These formulas define a rational curve on Y away from the finite set
where A(x)=0. Its normalization is P^1_t because (x+y)/2=t recovers
the parameter. Thus the sum map has degree one on the curve. With the
contact normalization M=(x+y)/2-16, it is the section M=t-16.

Every rational M>4 is realized on its nonzero contact open: take
t=M+16>20, so x>8 and y>32 and both quartic values are positive and
nonzero. Thus these contact points can be paired with every sufficiently
large actual value of the receiver's scalar M, whatever carrier and
input produced that value. This does not by itself supply the other
detector or pole witnesses.

In particular, at positive integral t outside a finite set,

    u=A(x)B_0(y)=A(x)^2!=0,
    R_sf(u)=0,       d_M=0,       h(M) -> infinity.

The lower bound R_sf(u)>=2(1-epsilon)h(M)-2d_M-O(1), for any fixed
epsilon<1, therefore cannot hold on this curve. Its exclusion from
the Vojta estimate is necessary, rather than a bookkeeping artifact.

## The elliptic factors are not geometrically isogenous

Let E_A and E_B be the smooth projective genus-one curves
w^2=A(x) and w^2=B_0(y), with either rational point at infinity as
origin. Both have good reduction at 13: the four finite branch roots
remain distinct and their monic leading coefficient is a square.
Exact enumeration, including the two points at infinity, gives

    #E_A(F_13)=8,       trace_A=6,
    #E_B(F_13)=16,      trace_B=-2.

Both reductions are ordinary. Their Frobenius fields are respectively

    Q(sqrt(6^2-4*13)) = Q(i),
    Q(sqrt((-2)^2-4*13)) = Q(sqrt(-3)).

For an ordinary elliptic curve over a finite field, this is its
geometric endomorphism algebra. These different quadratic fields
exclude an isogeny over the algebraic closure of F_13. An isogeny
over Qbar would be defined over a finite number field and specialize,
at a prime over 13 with both curves of good reduction, to a nonzero
isogeny of their reductions. This is impossible. Hence E_A and E_B
are not isogenous over Qbar.

One can also see the finite-field contradiction directly. The
Frobenius roots are 3+/-2i and -1+/-2sqrt(-3). If the curves became
isogenous over F_(13^r), an r-th power of a root from each pair would
coincide. It would lie in Q(i) cap Q(sqrt(-3))=Q. But no positive
power of 3+2i is rational, since

    (3+2i)/(3-2i)=(5+12i)/13

is not one of the four roots of unity in Q(i).

The finite-field facts used here are, for example, Theorem 13.3,
Theorem 13.6 and Corollary 13.20 in Andrew Sutherland's
[18.783 lecture 13](https://math.mit.edu/classes/18.783/2021/LectureNotes13.pdf).
The distinction between an endomorphism ring over the finite base
field and the geometric endomorphism ring is essential; ordinarity
is why their rational algebras agree here.

## General form and scope

The same rational-section mechanism works whenever

    A(x)=(x^2-a)(x^2-b),
    B_0(y)=(y^2-a+4gamma)(y^2-b+4gamma),

by setting x=t+gamma/t and y=t-gamma/t. Thus merely taking
different symmetric root sets is insufficient. The explicit example
above chooses gamma=-240 and keeps all eight branch roots rational.
It is a counterexample to a proposed geometric exclusion criterion,
not an actual false witness for any defining polynomial in the
repository.

The exact checker verifies the rational identities by Laurent
polynomial arithmetic, computes both point counts in two ways,
and checks the resulting Frobenius data:

    python -B papers/conditional_few_variables/alpoge_new_routes_20261209/check_kummer_section.py
