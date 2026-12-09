# Fourth-power polar surplus on the carrier

**Partial result toward 45, conditional on Alpöge's.**
The following unconditional divisor inequality removes the global
height-margin obstruction for every contact point outside the fixed
contact exceptional curves. Its arithmetic transfer uses exactly
the retained local unit-input detector of the 45-coordinate candidate.
There is no need to impose the high-power progression on this part of
the soundness proof. The contact-curve case remains open; see the
[direct product log lemma](direct_log_product.md) for a separate
stronger inequality off a new exceptional family on those branches.

## 1. Geometric inequality

Let S=E_d x E_d' be the original carrier over a fixed number field,
and r=t+6 the trace abscissa plus six. Resolve the trace pencil to
a morphism r:S'->P1 by the fixed blowups of the preceding carrier
proofs. The reduced polar support is SNC and all pole multiplicities
are at most two. To check the last point: away from the simultaneous
abscissa pole the two trace pole fibres have order two. Near the
simultaneous pole write the elliptic parameters as u,v, with abscissas
u^(-2)+O(u^2), v^(-2)+O(v^2). Blow up (u,v). On the chart v=u w
the first exceptional pole has order two, and its two residual
indeterminacies are the simple zeros w=+/-i of 1+w^(-2).
At each such point the pencil has local expression q/u^2
with q a smooth transverse coordinate, because the coefficient
has a simple zero there. Resolving (q,u^2) by the two point
blowups gives one exceptional pole of order one and a final
exceptional divisor on which r is a morphism with finite generic
value. Strict transforms and the new pole components have SNC
support; adding the constant six does not alter this analysis.
The other chart of the first blowup exchanges the factors.
The pullback omega of the invariant two-form of S is regular
on S'.

On S' x P1_X fix a nonzero constant a and put

    s=a X^4+r X^2.

Resolve the pencil of s on this smooth projective threefold to
a morphism on V, preserving the regular finite-value open.
Let D_s=s^*{infinity}, Q_s=(D_s)_red and
D_X=pi_X^*{infinity}. Use the rational top form
eta=omega wedge dX for K_V, rather than an arbitrary
representative of the canonical class.

**Divisor inequality:**

    D_s-Q_s+(3/4)K_V >= (3/2)D_X.                (1)

The assertion is coefficientwise for these divisors. Multiplying
by four gives an integral effective divisor. It is not a
claim that the two rational functions have disjoint pole support.

### Proof of (1)

At a prime divisor E of V use integer order valuation v_E.
If X is finite, eta is regular, K_V has nonnegative
coefficient, and D_s-Q_s is effective. Suppose instead
d=-v_E(X)>=1, and set e=max(0,-v_E(s)).

If e>=4d, write dX=-X dZ/Z, Z=1/X.
Since omega is regular, its wedge with the logarithmic
dZ/Z has at worst a simple pole at E, and K_V has
coefficient at least -d-1. Thus the left side in (1)
has coefficient at least

    e-1-(3/4)(d+1)
      >= (13/4)d-7/4 >= (3/2)d.

Here the last inequality uses integer d>=1.

If e<4d, leading cancellation of the X^4 term requires
v_E(r)=-2d and leading residue r/X^2=-a.
Consequently

    s_X=2X(2a X^2+r),    v_E(s_X)=-3d.

On S' the polar support of r is reduced SNC with each
multiplicity at most two. If w_i are its local equations
at the centre of E on S', then

    2d=-v_E(r)=sum_i m_i v_E(w_i), m_i<=2,
    sum_i v_E(w_i)>=d.

The regular form omega is the product of the w_i
times a logarithmic two-form (possibly with extra zeros).
This shows explicitly where the additional vanishing
order d comes from even at an intersection of poles.
In the full wedge omega wedge ds=s_X omega wedge dX,
since dr wedges to zero with the top form on the base.
Use eta=omega wedge ds/s_X.
When e>=1, write ds=s ds/s; the coefficient of K_V
is at least 4d-e-1. Indeed the scalar factors have order
at least d+3d-e and a wedge of logarithmic forms has
at worst a simple pole at E. The resulting coefficient
on the left of (1) is at least

    e-1+(3/4)(4d-e-1)
      =3d+e/4-7/4 >= 3d-3/2 >= (3/2)d.

When e=0, ds is regular and the same log estimate gives
K_V coefficient at least 4d-1. Thus the left side is
at least 3d-3/4 >= (3/2)d. This proves (1) for
all divisorial valuations. On the finite open of the
actual elliptic charts, the effective difference in (1)
is absent: the invariant form does not vanish there,
and all pencil poles and resolution centres are omitted.
This last support fact will permit a uniform height
lower bound on the actual tuples.

## 2. Arithmetic margin outside two exceptional loci

Take the actual fourth-power anchor of the 45-coordinate
candidate, X!=0, a a fixed positive integer:

    s=a X^4+X^2(t+6), M=B+8s, H=h(M), U=h(X),
    d_M=log rad(den(M)).

As in the previous proofs, s>0, H>=log B for positive
integral B, h(s)<=H+O(1), and

    h(t)<= H+4U+O(1),    m^2<=C(1+H+U).           (2)

The second inequality is the retained trace-index
estimate, with computable C in the explicit regime.
The actual points on the carrier and input line are
over one fixed field. A fixed ample height on V is
O(1+H+U) by (2), canonical elliptic heights and
the polynomial chart expressions for the fixed inverse
of the resolution on the finite open.

Since M is obtained from s by multiplication by eight
and addition of an integer, d_M<=h_(Q_s)+O(1).
The good-place proof uses the reduced support of the
pencil pole divisor; fixed bad places are absorbed
in an additive constant. Taking heights in (1) and
using h(s)<=H+O(1) gives

    H-d_M >= (3/2)U-(3/4)h_(K_V)-O(1).

Apply fixed-degree Vojta with EMPTY boundary on V.
Taking its epsilon sufficiently small bounds the
subtracted term by (H+U)/400+O(1), off a proper
exceptional set on this threefold. This is a fixed
model and exceptional set, independent of B.
The contact inequality from the
[fixed four-by-four calculation](../alpoge_new_routes_20261209/contact_followup.md)
is, outside its fixed proper contact exceptional set,

    R >= 2(1-epsilon_c)H-2d_M-O(1).

Choose epsilon_c<=1/400. The preceding surplus
therefore gives the first lower bound

    R >= 3U-(H+U)/100-O(1).                      (3)

There is also a complementary elementary lower bound,
valid without the source Vojta exception. At primes
away from the fixed coefficients, if X is integral
and M has denominator depth one, the trace has an odd
positive denominator depth: the X^4 term is integral,
so v_p(t+6)+2v_p(X)=-1. At the other depth-one poles
charge log rad(den X)<=U. Every pole of depth at
least two contributes at most half its denominator
height. Using the retained odd trace pole estimate
with coefficient 1/1000 and then (2) gives

    d_M <= H/2+U/2+(H+4U)/2000+O(1).

Consequently the same contact inequality with
epsilon_c<=1/400 gives

    R >= (99/100)H-(101/100)U-O(1).               (4)

Combine nine tenths of (3) and one tenth of (4):

    R >= (9/100)H+(259/100)U-O(1).

The original unit-input detector and nonunit discard
bound for X!=0,m is R<=(5/2)U+(1/2)log(1+|m|).
Thus the strict margin is

    (9/100)(H+U) <= (1/2)log(1+|m|)+O(1).         (5)

By (2) the right-hand side grows only logarithmically
in H+U. Hence H+U is uniformly bounded in B for
these false inputs. No separate contraction U<=gamma H
is needed. All constants are computable using explicit
fixed-degree Vojta as in the
[effectivity transfer](README.md).

## 3. Eliminate the source exceptions, but not the contact curves

Project the proper exceptional set of the source
threefold to S x P1_X. Components with proper image
on S have only bounded carrier indices by the
dense cyclic orbit bound. Dominating components
give finite normal covers of S; ramified ones reduce
to bounded carrier indices by the fixed-field
effective Kawamata--Vojta argument of the preceding
46 proof. The actual points here are over the
fixed carrier field, unlike the contact quadratic lift.

At a fixed remaining carrier index r is fixed rational.
Then s=aX^4+rX^2 has h(s)=4U+O_r,a(1), by the
fixed morphism degree height formula, and its
denominator has depth 4 v_p(den X) away from
the finite coefficient primes. Thus U<=H/4+O(1)
and d_M<=H/4+O(1), and the unchanged contact bound
off its own exception gives a large positive margin
against (5/2)U. Enlarge constants over the computed
finite index list. The argument does not assume
finitely many X at a fixed index.

Every remaining etale component is covered by the
finite splitting into translated multiplication
sequences of the previous effective proof. Its X
coordinate is a fixed rational function f on S.
Put g=a f^4+f^2 r. On such branches use the
[reduced-pole-support theorem](../alpoge_new_routes_20261209/contact_followup.md),
which supplies p-q>=2d and 2Q_g<=D_g+D_f
in its bidegree notation. It applies for any a>0:
replace f by sqrt(a) f over a fixed extension, and
g by a g, which changes neither polar divisor.
The effective conjugate CM height formula and
resolved-pencil correction apply to these fixed
functions on the actual split sequence, as in
that note. Together with its uniform denominator
bound and the same contact inequality, they give
the positive quadratic margin (3/10-2epsilon_c)p.
If p=0, then d=0; a nonzero constant f makes g
nonconstant because r is nonconstant on these
translated multiplication branches. Thus p=0 only
leaves the already integral X=0 case. Bounded
remaining indices give bounded h(X), d_M and m,
and the contact bound then bounds H independently
of B. The fixed-field orbit and finite-cover
arguments make these exclusions effective.

We have now excluded false tuples for sufficiently
large fixed B **on the entire part of the fourth-power
candidate for which the contact lies outside its fixed
proper exceptional set**. This is stronger than a
height bound merely outside a source threefold
exception: the source exceptions have been disposed
of by the previously available finite-cover machinery.
One may choose the moving contact pair by the
effective selection of the companion proof, keeping
the finite normalized contact-curve menu of positive
logarithmic degree. The above proof works after any
such fixed choice.

The outstanding case is that the contact point lies
on one of those curves. The direct log lemma on
S' x C x P1_X gives a strict margin there outside a
proper exceptional set, but the dominating components
of that new set may have curve fibres over S.
The source finite-cover argument alone does not
handle these. No claim is made that the entire
45-coordinate polynomial is sound, and no new
rational realization or growth cap for the
nine-variable target follows merely from (1).
