# Nonthin low-radical prepared scalars and a log-general-type obstruction

**New scoped obstruction to one-parameter pole compression,
conditional on Alpöge's for the arithmetic conclusion.**
This is a continuation of the
[uniform pole geometric obstructions](../../pole_parameters/uniform_pole_geometric_obstructions_20261124/README.md).
The new nonthinness theorem is unconditional. Using the supplied
fixed-degree Vojta statement, it rules out uniform standalone
rationally sound and prepared-complete one-parameter pole menus
whose dominating surface branches are log general type for the
two scalar fibres 0,infinity. It does not require local soundness.
It neither excludes all genus-one poles nor proves anything
about rational realization on the actual detector image.

## 1. Prepared inputs of arbitrarily small radical ratio are nonthin

Recall that a prepared rational scalar b satisfies
0<b<1, has square reduced denominator, v2(b)>=4, and is
in 7 Q_2^(times 2). For any eta>0 the set

    P_eta={prepared b: log rad(num(b) den(b)) <= eta h(b)}

is not thin in Q. Here num(b)>0 and den(b)>0 are reduced
integers. This is stronger than ordinary nonthinness of
the prepared set.

Proof. Given any proposed finite thin covering menu of
generically finite integral curves over the b-line of
degrees d_i>=2, plus finitely many scalars, choose an
integer k so large that 2k>max_i d_i and 1/k<eta.
Fix a positive integer c divisible by 14 and consider

    b(t)=112 t/(1+c t)^(2k).

For positive integers t=1 mod 8, its numerator and
denominator are coprime: 1+ct is odd, prime to seven,
and prime to t. Its denominator is a square, its
2-adic valuation is four, and its local squareclass
is seven, since t=1 mod 8 and the denominator is a
square. For sufficiently large t, 0<b(t)<1 and

    h(b(t))=2k log t+O(1),
    log rad(num(b(t)) den(b(t)))<=2 log t+O(1).

Thus all sufficiently large progression values belong
to P_eta.

The extension Q(t)/Q(b) has degree 2k and has no proper
nontrivial intermediate field even geometrically. In
coordinate w=(1+ct)^(-1) the map is the polynomial
(112/c)(1-w)w^(2k-1). A nontrivial decomposition into
rational maps would be a polynomial decomposition
after a Mobius change of the intermediate coordinate,
because the original polynomial has a unique pole.
Suppose both polynomial degrees exceed one. The outer
polynomial cannot have a single distinct zero, since
then every zero multiplicity of the composition would
be divisible by its degree, whereas w=1 is a simple
zero. If it has at least two distinct zeros, it has
exactly two because the composition has only two
distinct zeros. Each of the corresponding fibres of
the inner polynomial must then be supported at one
point. Their multiplicities in the composition are
multiples of the inner degree, again contradicting
the simple zero. Thus no such decomposition exists.
Lueroth's theorem proves the intermediate-field claim.
In particular no one of the proposed function fields
of degree d_i<2k embeds over Q(b) into Q(t).

It follows that the fibre product of each proposed
cover with the t-line has no generically degree-one
component over Q(t): such a component would give
exactly an embedding of the corresponding function
field. Normalize the components and omit the finite
bad specializations. Hilbert irreducibility in its
integral form, simultaneously on these finitely many
covers, after t=8n+1, supplies arbitrarily large
positive integers n for which none of them has a
rational point. The finitely many exceptional scalar
values also have finite inverse images. Hence some
b(t) in P_eta is outside the proposed thin menu.
This proves the assertion. Notice the quantifiers:
k depends on the proposed finite thin menu; the
image of a SINGLE fixed k-map is itself thin.

The same proof works after requiring arbitrarily deep
fixed-place preparation at any finite list of odd
primes, as well as an arbitrary positive lower
bound at two. Replace 112 by a fixed positive
constant A=112 times an integral square divisible
by the required primes, and take c divisible by
all primes of A. Then the denominator is prime to A,
and t=1 mod 8 ensures the required dyadic class.
Take t in a fixed progression prime to the prepared
odd primes (one may take t=1 modulo their product).
All the degree, indecomposability, height and Hilbert
arguments are unchanged. The real bound may be
made arbitrarily small.

## 2. Vojta obstructs log-general-type one-parameter poles

A standalone pole branch is a locally closed variety
over Q with a scalar map to the b-line. Require
rational soundness: every rational solution has no
negative odd scalar valuation outside a fixed finite
set. Require uniform prepared completeness: every
prepared scalar has a rational solution in some
branch. Assume a finite menu with relative dimension
at most one. Stratify into normal integral components
on dense smooth opens and lower-dimensional boundary
pieces, preserving the original guards; non-dominating
pieces have finite scalar images.

Suppose that every dominating surface component
admits a smooth projective resolution V of its
compactification on which b is a morphism to P1,
with SNC reduced boundary D=b^*{0,infinity}_red
and K_V+D big. Require this property only of the
surface components; dominating curve strata are
handled below. Then conditional on the supplied
fixed-degree Vojta inequality this menu cannot be
uniformly complete and rationally sound.

For a dominating surface, choose an ample height
h_A. Kodaira's lemma gives m>0 and an effective
divisor linearly equivalent to m(K_V+D)-A.
Off its support, h_(K_V+D)>=h_A/m-O(1).
On the actual guarded open rational points lift
over Q (or a fixed field for geometric components);
birational boundaries are lower-dimensional strata.
The scalar function gives h(b)<=C h_A+O(1) for a
fixed C>0. Vojta with epsilon<1/(2m) gives off a
fixed proper closed subset

    h_A/(2m) <= N_D^(1)+O(1).

The field discriminant term is constant. By the
reduced fibre support and spreading out,
N_D^(1)<=log rad(num(b) den(b))+O(1). Thus for
eta<1/(4m C) and b in P_eta, the inequality
bounds h_A and hence h(b). More directly substitute
h_A>=(h(b)-O(1))/C to obtain a positive coefficient
of h(b) on the left. The bounded-height rational
scalar set is finite by Northcott.

So, apart from finitely many scalars, any P_eta input
of this branch has its rational solution on a fixed
proper closed subset of the surface, which is a
finite union of curves and points. The guards on
each nonempty remaining curve branch persist on its
generic open. A dominating curve with function-field
degree one has a rational section of the scalar map
on a nonempty open of the b-line. Specialize at
b=1/p for a sufficiently large prime outside the
fixed exclusions and all finitely many forbidden
values. This would give a rational solution with
negative odd scalar valuation, contradicting rational
soundness. Thus every remaining dominating curve
has degree>=2, and its rational scalar image is
thin. The same argument applies to the original
dimension-one strata, without using Vojta there.
There are only finitely many surface components,
so choose a common positive eta below all their
thresholds. Completeness would put the nonthin set
P_eta into a finite thin menu plus finitely many
scalar values, contradicting Section 1.

Only the fixed-field Vojta inequality is needed.
The statement also works if a fixed proper closed
exception is removed from each surface before the
log-bigness height comparison, with the same
lower-dimensional treatment. For non-geometrically
integral components one can first separate their
geometric components over a fixed extension; if
a component is not defined over Q, rational points
lie in its intersections with conjugates, which
are again lower-dimensional. No uniformity of Vojta
over varying surfaces is used.

The hypothesis K_V+D big is substantive: a generic
fibre of genus >=2 alone does not imply it, because
the total surface may be rational or isotrivial.
In particular we do not claim a general obstruction
to every genus>=2 pole from this theorem. For a
nonisotrivial relatively minimal semistable fibration
of genus>=2 over P1 whose fibres at 0,infinity are
reduced SNC, the logarithmic canonical class is the
relative canonical class, which is nef and big
(the classical positivity of its self-intersection).
Such a case is covered. For nonreduced fibres one
must compute the reduced-boundary correction rather
than assume that positivity. The genus-one two-square
criterion remains outside the asserted obstruction
unless its actual surface satisfies the stated
log-bigness condition.

## 3. Consequence for the eleven-variable project

The latest eleven-variable receiver has input, six
point-slope components, one contact slope, two free
BB pole parameters, and one finite-algebra selector.
A uniform one-parameter substitute would save a
coordinate. This theorem restricts that strategy
to non-log-general-type branches, or to a construction
whose completeness is proved on the actual scalar
image rather than the whole prepared set. No claim
is made that the actual image contains P_eta, or a
nonthin subset of it. The BB theorem remains useful
precisely because it uses two independently selected
congruent-curve points: Theorem 2.3 supplies common
squareclasses on E_n and E_nk, not a rational
one-parameter specialization with the required class
(see [Bhargava--Burungale, arXiv:2611.16130v2, Section 2](https://arxiv.org/html/2611.16130v2)).
The two-square actual-fibre criterion and nine-variable
single-cover problem remain open. No new count or
degree record follows here.

The new nonthinness proof is elementary apart from
Hilbert irreducibility and Lueroth's theorem; the
arithmetic obstruction uses the explicitly stated
fixed-degree Vojta assumption. The companion checker
checks finite preparation and exact map degrees as
regressions, not Hilbert irreducibility or conjectures.
