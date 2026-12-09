# A square-ratio contact with six quadratic coordinates

**Latest followup:** [Two independent elliptic coefficients](../two_elliptic_anchors45_20261209/README.md) prove existence of a defining fourth-power 45-coordinate member conditional on Alpöge's and the retained inputs. The original single-parameter fourth-power candidate below is a historical partial construction; the new member changes the coefficient of X^2 as well as the anchor.

**Followup (9 December 2026):** the [46-variable eighth-power theorem](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e4f0ee5459e155b2e9e44858bee93d13973c6074/papers/conditional_few_variables/ramified_contact46_20261209/README.md) supplies global conditional soundness for that member with an ineffective pole and anchor choice. This earlier package proves the algebra and ordered witnesses; its numerical fixtures are not defining polynomials. The [effective followup](../effective_moving_contacts_20261209/README.md) specifies the 46-variable member. The 45-variable fourth-power member remains open globally, but its [polar-surplus proof](../effective_moving_contacts_20261209/fourth_power_surplus.md) now eliminates false tuples off the fixed contact curves, including the source exceptions.

**Completed local and algebraic result; global soundness remains open.**
Let A and B be fixed monic quartics with distinct integer roots. There is
a six-coordinate quadratic contact chart for

    c=(A(x)-B(y))^2/(A(x)B(y)),
    M=(x+y)/2-16.                                    (1)

It uses the retained coordinates c,u and their existing row `cu=1`.
It needs no new inverse. Its consumed negative-odd c primes are exactly
the odd-valuation primes of `A(x)B(y)`, including its denominator primes.
It preserves the ordered canonical integer preparation under the same
finite-list prime supplier and native pole theorem.

Replacing the eight-coordinate contact of the pinned 47 source gives
an explicitly prescribed **45-coordinate system of 35 quadrics**.
The known X^8 height anchor instead gives **46 coordinates and 36
quadrics**. Their sums of squares have exact degree four. These systems
have the inherited integer lifts for sufficiently large anchors, but a
complete soundness proof for the new contacts has not been supplied.
They are not new defining-variable records.

The contact quartics can be chosen by the new
[low-pole-support theorem](../universal_low_pole_contacts_20261209/README.md).
That geometric choice excludes rational contact curves with at most
two poles. It does not by itself prove the global radical estimate
needed by these two candidate systems.

## 1. Literal quadrics, projection, and zero fibers

Write

    A(T)=T^4+a_3 T^3+a_2 T^2+a_1 T+a_0,
    B(T)=T^4+b_3 T^3+b_2 T^2+b_1 T+b_0.

The six rational contact coordinates are

    x, y, r_x, r_y, V, F.

Their five residuals are

    r_x-x^2,
    r_y-y^2,
    V-(r_y^2+b_3 y r_y+b_2 r_y+b_1 y+b_0),
    FV-(r_x^2+a_3 x r_x+a_2 r_x+a_1 x+a_0),
    cF-(F-1)^2.                                      (2)

Every residual has degree at most two. The pre-existing row `cu=1`
forces c nonzero. The last row of (2) forces F nonzero, and then forces
F different from one. The only possible value-chart degeneration is

    V=0,    A(x)=B(y)=0.                              (3)

If the root lists are `r_i,s_j`, (3) forces
`M=(r_i+s_j)/2-16`, a member of a fixed finite set. For

    M > max_(i,j) ((r_i+s_j)/2-16),                   (4)

it is impossible. On (4), the rows therefore recover exactly

    V=B(y)!=0,    F=A(x)/B(y),
    A(x)B(y)(A(x)-B(y))!=0,
    c=(A(x)-B(y))^2/(A(x)B(y)),    u=1/c.

Conversely these formulas supply all six contact coordinates and
residuals for every physical contact satisfying the three nonzero
conditions. No division in this lift is omitted from the accounting.

For a nonzero input the retained elliptic chart and positive anchor
give `M>=B_anchor`, so a sufficiently large fixed anchor enforces (4).
Zero is already an intended input; its canonical witness is discussed
below. We do not assert that every degenerate zero-input fiber obeys
`M>=B_anchor`.

## 2. Exact parity and radical identity

Put `a=v_p(A(x))`, `b=v_p(B(y))`, for nonzero A(x),B(y).
If a and b differ, the two valuations cannot cancel in their
difference, and

    v_p(c)=2min(a,b)-a-b=-|a-b|.                      (5)

If a=b, then

    v_p(c)=2(v_p(A(x)-B(y))-a),                       (6)

which is a nonnegative even integer. Thus, at every rational prime,

    v_p(c) is negative odd  <=>  v_p(A(x)B(y)) is odd. (7)

In particular c has no positive odd valuation at any prime. Both
positive and negative odd valuations of the product on the right
are counted. This is the radical occurring in the quadratic field
`Q(sqrt(A(x)B(y)))`; there is no loss for contact-denominator primes.
The proof permits all valuation depths and works also at two.

## 3. Real and finite-place preparation

Fix a canonical center `a=M+16` and put `x=a-z`, `y=a+z`. Then

    A(a-z)-B(a+z)=L(a) z^3+O_a(z^2),
    L(a)=-8a-a_3-b_3=sum_i r_i+sum_j s_j-8a.         (8)

For a sufficiently large positive center L(a) is nonzero. Monicity
gives `A(a-z)B(a+z)=z^8(1+O_a(1/z))`, so

    c=(L(a)/z)^2(1+O_a(1/z)).                        (9)

In particular c is positive and tends to zero as the real slope
tends to positive infinity. The finite set where the numerator in
(1) vanishes is avoided by taking that slope sufficiently large.

The same expansion is valid at each fixed finite place once the
denominator of z is sufficiently deep relative to the already fixed
center, coefficients, and nonzero L(a). Explicitly,

    A(a-z)=z^4 U_A,       B(a+z)=z^4 U_B,
    A(a-z)-B(a+z)=L(a) z^3 U_D,

where all three units are as close to one as prescribed. Therefore

    c=(L(a)/z)^2 U_D^2/(U_AU_B).

Its valuation is positive even at sufficiently deep prescribed
denominators. At two, take the three units to be 1 modulo eight;
then c is a square in Q_2 and has arbitrarily large positive even
valuation. At seven the same preparation gives positive valuation.
These requirements are fixed before the prime supplier is applied.

## 4. The actual eight-position packet and ordered integer lifts

For an integer input n, choose the same canonical elliptic family as
the source: its difference is `[n]R_0`, hence the center a is fixed
before contact-prime selection. The eight offsets are

    a-r_i,       s_j-a.

They are distinct once `2a>max_(i,j)(r_i+s_j)`. Include their fixed
denominators, pairwise differences, the coefficient supports and
L(a) in the temporary preparation set. Choose a fixed denominator
dilation D_0 with all the necessary divisibilities. For

    z=N/(D_0^2 L^2),

the eight exact prime numerators are

    p_i=N-D_0^2(a-r_i)L^2,
    q_j=N-D_0^2(s_j-a)L^2.                           (10)

This is the retained supplier's fixed finite integer-coefficient list
`N+c_i L^2`. Its arbitrary finite-list and fixed-dilation scope is
stated in
[prime_selection_20261109_v12.tex](../../prime_selection/prime_selection_20261109_v12.tex),
and the compatible canonical-point use is explicit in the completeness
section of
[paired_contact56_20261119_v81.tex](../../quartic_existence/paired_contact56_20261119_v81.tex).
All coefficients and avoidance data above are fixed before the
asymptotic selection parameter. The theorem supplies eight distinct
positive primes, their Gaussian ray and conjugate-order conditions,
arbitrarily deep prescribed slope denominators, and arbitrarily large
real slope. No assertion about prime values of an input-dependent
list after prime selection is made.

There are four signs on the left, so their product is positive. Put
`P=prod_i p_i`, `Q=prod_j q_j`. Exactly,

    A(a-z)=P/(D_0^2 L^2)^4,
    B(a+z)=Q/(D_0^2 L^2)^4,
    c=(P-Q)^2/(PQ).                                 (11)

At every selected prime the corresponding product has valuation one
and the other is a unit. Thus `v_p(c)=-1`. At every other prime the
valuation of c is even. This exhausts the foreign-prime issue for c;
it is stronger than merely controlling its negative odd valuations
at a prescribed finite set. The global c=0 case is impossible here
because P and Q have disjoint nonempty prime supports.

After selecting the packet, use the same compatible index refinement
and real/finite point neighborhoods as in the retained source. Its
selected-prime raw comparison depths are unchanged. Consequently the
existing comparison, shifted-norm and reciprocal-normalizer argument
gives positive odd valuation of the actual pole input
`b_pole=7c/t_0^2` at each selected prime. At other primes outside seven
the valuation is even, because c has even valuation and the normalizer
is squared. At the fixed prepared places and over the reals the point
tests remain bounded, so the existing detector has `W->1`, `D_g->0`,
and `t_0->1` as c tends to zero. Equations (9) and the finite-place
preparation give

    0<b_pole<1,
    b_pole in 7 Q_2^(times 2),    v_2(b_pole)>=4,
    square reduced denominator of b_pole.

The same BB native-pole theorem therefore supplies the pole witnesses
last, at the actual already chosen scalar. No new rational realization
premise is used.

For n=0 retain the source's explicit zero chart: its raw tests vanish,
so `W=1`, `D_g=0`, and `t_0=1+c`. Its scaled trace is a fixed rational
number. A sufficiently large anchor makes its center satisfy (4) and
(8). The same packet, preparation and final native pole then give the
zero-input lift. This does not multiply the defining polynomial by X
and does not increase its degree.

## 5. Exact candidate ledgers and the remaining acceptance gate

The pinned source is

    2b6030a9d58e9f1e6ec63a0914a709f4e29245e3:
    computation/alpoge_exceptional47_20261208/system-47.json
    SHA-256 1e4f38193e2bdd1801b2c6413a3088ebf735d37caf499000b0d4920df7e70586.

Keep its coordinates 1 through 39. In particular these include input
X, the full reference and pair charts, X_2, comparison registers,
norm/normalizer, all seven projective pole witnesses, and c,u. Replace
coordinates 40 through 47 by

    40=x, 41=y, 42=r_x, 43=r_y, 44=V, 45=F.

Remove precisely the seven `contact.*` rows and insert the five rows
(2). In the height row replace `M` by `(x+y)/2-16` and multiply by
two. No other old row consumes the removed coordinates. This gives
45 coordinates and 35 integral quadratic residuals.

For the X^8 version add coordinate `46=X_4`, with the row
`X_4-X_2^2=0`, and replace `X_2^2` in the height row by `X_4^2`.
This gives 46 coordinates and 36 quadratic residuals. The point-scale
row is unchanged. The resulting physical anchor is the previously
proved alternative `M=B_anchor+8(X^8+X^2(t+6))`.

For either system take the sum of the squares of all residuals.
The input-square row remains `X_2-X^2`; no other new row contains X.
Thus the coefficient of X^4 is one, proving exact degree four and
primitive integer content. The script below gives the complete
coefficient generator and checks both row counts and all used indices.

The missing step is global soundness for this contact map. In particular
the old eight-by-eight radical bound cannot be reused after replacing
its scalar. A complete proof must establish enough positive radical
mass on the entire new contact variety, including its exceptional
curves, with constants uniform in the anchor. The local arithmetic,
integer realization and smaller quadratic circuit above do not by
themselves establish that step. At this checkpoint the record stayed at 47; the separate eighth-power followup now gives 46 conditionally.

## Reproduction

Run from the repository root:

    python -B papers/conditional_few_variables/square_ratio_contacts_20261209/check.py

The standard-library checker authenticates the bundled copy of the pinned
source at `source-system-47.json`, generates
both systems for fixed numerical root fixtures, independently expands
their squared sums in two ways, checks the exact counts/degree/content,
and checks rational contact lifts, parity at all prime divisors of the
tested numerators and denominators, the leading coefficient (8), and
deep dyadic/finite preparation. The numerical root fixtures are not
asserted to be the selected low-pole-support quartics or defining
members. The arbitrary-list supplier and universal statements are
proved above, not inferred from finite testing.

Credit: the retained elliptic chart and pole circuit are those of the
pinned source and its cited earlier work. The square-ratio scalar,
its six-coordinate chart, exact all-prime radical identity and ordered
eight-contact transfer are the new contributions here.
