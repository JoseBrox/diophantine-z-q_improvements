# Reduced polar support and a four-by-four contact estimate

**Status.** This note proves a new geometric inequality on the actual finite
étale branches of the receiver and its uniform-in-B height consequence. It
also proves the four-by-four contact estimate outside the proper exceptional
set supplied by fixed-degree Vojta. The two results have a positive joint
absorption margin. They do **not** settle the contact exceptional curves,
supply a revised integer-witness construction, or establish a smaller
defining polynomial. No variable record is claimed here.

The new inequality concerns reduced pole support, rather than the total
polar degree studied in [the companion note](README.md). That distinction
matters: the companion's sharp factor-three examples still have enough
multiple poles to satisfy the stronger support estimate below.

## 1. The geometric support inequality

Retain the product surface and trace function from the
[triple-polar theorem](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/0c05a15b68a615a2e01435e334f586a35a4d588d/docs/exceptional47_triple_polar_20261209.md).
Thus, over an algebraically closed characteristic-zero field,

    S = E_1 x E_2,
    r = r_1 + r_2 + 6,
    g = f^4 + f^2 r,

where each r_i has n distinct double poles and, at each of them, a local
parameter u with r_i=u^(-2)+O(u^2). Let D_f=(f)_infty,
D_g=(g)_infty and Q_g=(D_g)_red. Write d_i,p_i,q_i for their degrees on a
generic copy of factor i, and d=d_1+d_2, p=p_1+p_2, q=q_1+q_2.

**Reduced-support theorem.** For every rational function f,

    p - q >= 2 d.                                      (1)

In addition, the componentwise divisor inequality

    2 Q_g <= D_g + D_f                                (2)

holds. Consequently

    2(p-q) - (5/2)d >= (3/10)p.                        (3)

These are geometric statements. They do not use abc, Vojta, or an
assumption about which branches actually occur in an exceptional set.

### 1.1 Local pole accounting

At a pole of f of order a, g has order 4a unless this is a trace-pole
fiber, a=1, and the leading terms of f^2+r cancel. At such a fiber write

    f=A/u+a_0+a_1 u+...,       A^2=-1.

In direction i let e_i count these leading cancellations, let a_i count
the ones with a_0=0, and let b_i count the ones where g has pole order at
most one, including no pole. These are counts of fibers, not Laurent
coefficients. Thus

    0 <= b_i <= a_i <= e_i <= min(d_i,n).

Let l_i count the trace-pole fibers on which f is regular and generically
nonzero. Such a fiber is a new double pole of g. A trace-pole fiber on
which f vanishes identically is not a pole of g.

For a prime divisor where g has pole order j, its contribution to
D_g-Q_g is max(j-1,0). A pole of f of order a without leading cancellation
therefore contributes 4a-1>=3a. A leading-cancellation fiber contributes
at least two; a strong one with a_0=0 contributes at least one; a severe
one contributes at least zero. The new double poles contribute one.
It follows that

    p_i-q_i >= 3d_i-e_i-a_i-b_i+l_i.                   (4)

This estimate includes oblique and multiple polar components. Their
generic orders give the ordinary contribution 4a-1; no transversality
assumption is made.

### 1.2 Three transverse constraints

For distinct i,j, the following constraints hold:

    e_j>0  implies  d_i >= e_i+a_i;                    (5)
    b_j>0  implies  d_i >= 2n+a_i;                     (6)
    e_j>0  implies  d_i+l_i >= n.                      (7)

The first two are weaker forms of the local-intersection constraints in
the triple-polar theorem. Here is enough detail to identify their exact
content. At intersecting leading-cancellation fibers u=0,v=0 write

    f=A/u+B/v+h/w,        A^2=B^2=-1,

where h is regular, w is a local equation of the remaining polar divisor,
and neither u nor v divides w. If u=0 is strong, its constant Laurent
coefficient vanishes, so h(0,v)/w(0,v)=-B/v. The residual polar divisor
meets both fibers at this intersection. Fixing a leading fiber in
direction j and summing these intersections with all strong fibers in
direction i proves (5).

If u=0 is severe, the coefficient of u is

    a_1=-(r_2+6)/(2A).

It has double poles at all n opposite trace positions. The restriction of
(uf-A)/u^2 to u=0 is a section whose poles are bounded by
(D_f-{u=0}) restricted to that fiber. At an opposite strong fiber the
residual intersection multiplicity is at least two, in addition to the
one contributed by that opposite fiber. For completeness, if those two
residual multiplicities were one, writing
w(0,v)=w_01 v+... and w(u,0)=w_10 u+... would give

    w_10=A w_01/(2B),
    h_00=-A w_10=w_01/(2B),
    h_00=-B w_01=w_01/B,

a contradiction. If the first multiplicity is at least two, the same
coefficient identity forces w_10=0, so the other is also at least two.
Each strong opposite fiber therefore contributes at least three, and
each remaining trace position at least two. This proves (6).

For (7), fix a leading fiber F in direction j. Let k_i be the number of
opposite trace fibers that are poles of f, and z_i the number on which f
vanishes identically. Each of the k_i polar fibers contributes at least
one to D_f.F. At a zero fiber H, subtract the constant principal part
A/u along F. If the remaining polar divisor did not pass through F cap H,
the restriction of f to H would retain that pole, contradicting f|_H=0.
The residual polar divisor thus contributes at least one at every one
of these distinct z_i intersections. Hence d_i>=k_i+z_i. Since
l_i=n-k_i-z_i, this gives (7). This is the slightly stronger form of the
zero-fiber count already proved in the prose of the parent theorem.

### 1.3 Proof of (1)--(3)

Subtract 2d_i from (4). The quantity to sum is bounded below by

    d_i-e_i-a_i-b_i+l_i.                               (8)

If b_1,b_2 are both positive, (6) makes each expression at least
2n-e_i-b_i+l_i>=0. If b_1>0,b_2=0,e_2>0, (5) bounds the first
expression below by -b_1>=-n, and (6) bounds the second below by
2n-e_2>=n. If b_1>0,e_2=0, the first is at least
-a_1-b_1>=-2n and the second is at least 2n. Interchange the factors
for the symmetric cases.

If both severe counts vanish and both leading counts are positive, use
(5) in each direction. If only e_1 is positive, the first expression is
at least -a_1>=-n, whereas (7) makes the second at least n. The symmetric
case is identical. If both leading counts vanish, (8) is nonnegative
term by term. This proves (1), including zero-degree cases.

A simple pole of g can occur only at a simple pole of f. At every other
pole of g its multiplicity is at least two. Comparing coefficients of
prime divisors proves (2). Set v=p-q. Equations (1) and (2) give

    d <= v/2,       p <= 2v+d <= (5/2)v.

Therefore

    2v-(5/2)d >= (3/4)v >= (3/10)p,

which proves (3). The support constant two in (1) is sharp as an
infimum: the rational functions in the companion note have
d=2e, p=2(2n+e), q=2n, and e/n tends to one. Thus
(p-q)/d=1+n/e tends to two.

## 2. Denominator support on the actual orbit, uniformly in B

Now use the actual Weil restriction and cyclic point from the receiver.
After the rational descent in the companion note, each surviving branch
has f,g over Q and values at [k]G. The translated trace poles and finite
residue classes are retained. The parent's CM orthogonality identity
gives, for every fixed divisor D with fiber degrees D_1,D_2,

    h_D([k]G)=kappa(D_1+D_2)k^2+O_D(|k|+1),

where kappa>0. Define

    X=f([k]G),       s=g([k]G),       M=B+8s,
    H=h(M),         d_M=log rad(den(M)),

with B a positive integer and the rational denominator positive and
reduced. All constants in this section are independent of B.

**Uniform denominator lemma.** Away from the finitely many indices where
the functions are undefined,

    d_M <= kappa q k^2 + O(|k|+1).                     (9)

Indeed, addition of an integer does not change a reduced denominator,
and multiplication by 8 can only remove its prime factors. At a good
prime, a negative valuation of g([k]G) implies that the point reduces
onto the fixed effective Cartier divisor Q_g. Choose an integral model
and local equations away from its finite set of bad primes. The
corresponding local height of Q_g is then at least log p. Local heights
of an effective divisor are bounded below at the remaining places, so

    d_M <= h_{Q_g}([k]G)+O(1).

This proves (9). It does not replace Q_g by the total pole divisor and
does not insert B into an implied constant. Indeterminacy points of the
rational function do not invalidate this upper bound: poles in a
specialization still require the local denominator section to vanish.

The supplied fixed-degree Vojta hypothesis, applied with empty boundary
to the resolved pencil of g as in the pinned étale theorem, gives

    h(s)=kappa p k^2+o(k^2),
    h(X)<=kappa d k^2+O(|k|+1).                        (10)

The first statement uses the parent's base-point discrepancy argument;
it is not an unconditional equality between function height and divisor
height. The dense-orbit property removes the proper exceptional images.

There is a source-specific reason that h(s) also gives a lower bound
for H uniformly in B. On a real elliptic curve
y^2=x^3-delta^2 x with delta>0, every real point has x>=-delta. The two
conjugate curve parameters are 3-sqrt(2) and 3+sqrt(2), whose sum is six,
so the actual trace obeys t+6>=0. Thus

    s=X^4+X^2(t+6)>0       when X!=0.

If s=a/b>0 in lowest terms, gcd(Bb+8a,b) divides 8 and
Bb+8a>=max(a,b). Consequently

    H >= h(s)-log 8.                                  (11)

This proof uses B>0 and the actual real source. For unrelated rational
functions with no sign condition, (11) would not follow merely from
height functoriality.

### A strict absorption implication

Suppose a contact argument on an actual branch supplies, for some fixed
0<epsilon<3/20,

    R >= 2(1-epsilon)H-2d_M-O(1),                     (12)

and retain the actual false-input comparison bound

    R <= (5/2)h(X)+(1/2)log(1+|m|),                  (13)

where m=m_0+Nk on the fixed residue class. All constants in (12) must
be independent of B. Combining (9)--(13) and (3), a false branch with
p>0 satisfies

    0 >= kappa[(3/10)-2epsilon]p k^2 + o(k^2).

Its indices k are therefore bounded independently of B. The finitely
many remaining indices then have bounded h(X), d_M and m, and (12)--(13)
bound H independently of B. This contradicts H>=log B when B is
sufficiently large. For epsilon=1/100 the displayed quadratic margin is
at least (7/25)kappa p k^2.

If f is nonconstant, (1) ensures p>0. If f is a nonzero constant, g
still has all 2n trace double poles, so p=4n>0. The remaining case
f=0 has X=0 and is already an integer. Thus this argument covers all
étale branch types. It uses no improvement of the sharp one-third
input-height contraction.

This is an implication from the precisely stated contact estimate, not
an assertion that (12) holds on every contact tuple. The next section
proves its four-by-four version off a proper exceptional set and states
the outstanding restriction explicitly.

## 3. The four-by-four contact bound outside its exceptional set

Let A and B_0 be fixed separable quartic polynomials over Q, and let
lambda be a fixed nonzero rational number. For rational x,y with
A(x)B_0(y)!=0 put

    u=lambda A(x)B_0(y),
    M=(x+y)/2-16,
    R=log product_{p: v_p(u) odd} p.

Here negative odd valuations are included. Under the supplied
fixed-degree Vojta inequality there is, for every epsilon>0, a proper
closed subset Z of P^1 x P^1 such that, outside Z,

    R >= 2(1-epsilon)(h(x)+h(y))-2d_M-O(1)
      >= 2(1-epsilon)h(M)-2d_M-O(1).                  (14)

The constant and Z depend on the fixed quartics, lambda and epsilon.
They do not depend on a later integer translation B used to choose M.

### 3.1 Resolving the sum pencil

Let Y be the minimal resolution of the double cover

    q^2=lambda A(x)B_0(y)

of P^1 x P^1. Its sixteen branch-crossing singularities are ordinary
double points, and the canonical bundle of Y is trivial: the double
cover has branch class (4,4), and the resolution is crepant. Put
L=pi^*O(1,1). The inverse images of x=infinity and y=infinity form a
reduced divisor D_0 in class L. They are smooth and meet transversely
at the two geometric points above (infinity,infinity). These points
are away from the sixteen singularities.

The pencil for M has two consecutive simple base points at each of
those two points. Locally set a=1/x,b=1/y. Its coordinates are

    [a+b-32ab : 2ab].

After a=bt and cancellation of b they are

    [t+1-32bt : 2bt],

with remaining base point b=0,t=-1. After t=-1+bv and cancellation
of b they become

    [v+32-32bv : 2(-1+bv)],

which is a morphism near the second exceptional divisor. Let
rho:V->Y be these four point blowups over Q, allowing conjugate centers.
Over each original base point write E_1 for the strict transform of
the first exceptional curve and E_2 for the second. The reduced polar
fiber D of the resulting morphism M:V->P^1 is

    D=D_0,strict + sum E_1,

and it is simple normal crossings. Meanwhile

    K_V=sum(E_1+2E_2),
    rho^*D_0=D_0,strict+sum(2E_1+2E_2).

Consequently

    K_V+D=rho^*D_0                                  (15)

as divisor classes. In particular its height is h(x)+h(y)+O(1).

### 3.2 Applying fixed-degree Vojta

The rational pair (x,y) lifts to a point of V over
F=Q(sqrt(u)), a field of degree at most two. If sf(u) denotes its
signed integral squarefree representative, the elementary quadratic
discriminant formula gives

    d(F)=log|Disc(F)|/[F:Q] <= R/2+O(1).

The morphism M has reduced polar fiber D, so its normalized truncated
counting function obeys

    N_D^(1) <= d_M+O(1).

At a ramified prime the normalized contribution only decreases. Any
fixed ample height on V is bounded by a fixed constant times
h(x)+h(y)+1 on this open: the finite double cover bounds the height
of q, and the inverse birational map to its resolution has the usual
polynomial height bound. Thus the epsilon term can be absorbed into
an arbitrarily small multiple of h(x)+h(y).

Apply the fixed-degree inequality

    h_{K_V+D} <= N_D^(1)+d(F)+epsilon h_ample+O(1)

and use (15). Multiplying by two proves the first inequality of (14).
The elementary height bound h(M)<=h(x)+h(y)+O(1) proves the second.
Enlarge the exceptional set by its deck conjugate and push it down
to P^1 x P^1 to obtain the stated fixed proper Z.

This is a fixed-variety, degree-at-most-two application of the same
Vojta form already used by the receiver. It does not assume a
uniformity theorem for an unbounded family of varying surfaces.

## 4. What is still needed for a smaller receiver

The inequalities now leave a strict positive margin on the existing
étale branches whenever their contact points avoid Z. The previous
need for an input-height contraction below two sevenths was an
artifact of bounding d_M by total scalar heights; (9) removes that
particular obstruction.

The contact exceptional curves have not been removed. On such a
curve the ambient inequality (14) is unavailable. Applying Vojta to
its normalization gives a different canonical-and-boundary divisor;
its coefficient must be computed. Nonisogeny of the two elliptic
double covers does not, by itself, justify declaring all rational
curves on their Kummer surface absent. A proof must either classify
the relevant exceptional curves and bound the actual receiver tuples
on them, or prove a suitable inequality that includes them. Merely
calling a relative-abc statement does not check these hypotheses.

For exact source scope, the retained statement-bundle audit mentions
`AbcInequalityRelative` but does not reproduce its full mathematical
statement. The original source archive is not present in this
checkout. No additional consequence of that named statement is used
here.

A revised pole weight would also need its complete ordered integer
realization, including the prime-packet congruences, real and dyadic
preparation, all source guards, and the final low-degree circuit.
For example the elementary identity

    c=(u+1)^2/u,    u(u+1)!=0,

has v_p(c)=-|v_p(u)| when v_p(u)!=0, and
v_p(c)=2v_p(u+1)>=0 otherwise. Its negative odd valuations are exactly
the odd valuations counted by R, and it has the same square class
as u. These local facts alone do not provide the required global
witnesses or justify a variable count. No such revised construction
is asserted in this note.

## 5. Reproduction and attribution

Run the companion exact checker from the repository root:

    python -B papers/conditional_few_variables/alpoge_new_routes_20261209/check_contact_followup.py

It checks the finite relaxation of the local count inequalities,
the rational strict-margin identity, the two blowup substitutions,
and uniform-denominator/positive-height examples by exact arithmetic.
The proofs above, rather than those finite checks, establish the
universal statements.

The trace setup, CM height formula and Vojta pencil argument are
inherited from the pinned étale and triple-polar notes. The reduced
support inequality, its uniform denominator transfer and strict margin,
and the resolved four-by-four contact calculation are new deductions
in this continuation. No unproved point-existence assertion has been
added to the hypothesis bundle.
