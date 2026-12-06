# One conic for arbitrarily many five-contact lists

For each even $k\ge2$ there are $k$ rational fractional-linear modular
parameters $y_j(t)$, with pairwise disjoint sets of five labelled positions,
and a single rational conic whose solubility forces all $5k$ prescribed
splitting characters at exterior primes of odd contact. Its coefficient
in one square is quadratic in $t$. Its other coefficient has degree $5k$.
For odd $k$, one additional finite position suffices. The construction below
uses a rational split basepoint at $t=\infty$. The
[standard-library checker](common_check.py) verifies the interpolation,
the disjointness and the common conic for several explicit configurations.
The [implementation](implementation.md) handles the project-specific preparation
and quadratic compilation.

## Interpolation and a common quadratic extension

Set $D=13213266721$, $L(y)=576y-115537$ and take
$$
 g(y)=\frac{210}{192^2}\bigl(D-L(y)^2\bigr)
   =-210\left(9y^2-\frac{115537}{32}y+\frac{117649}{32}\right).
$$
The following are exact evaluations. At infinity the entry is the leading
coefficient, the value after dividing by $y^2$.

| $b$ | $g(b)$ or its value after normalization |
|---|---|
| $0$ | $-105(343/4)^2$ |
| $1$ | $-70(15)^2$ |
| $2401$ | $-42(14700)^2$ |
| $-343/32$ | $-30(2205/4)^2$ |
| $\infty$ | $-210(3)^2$ |

Both ramification points of the double cover $z^2=g(y)$ are irrational,
since $D$ lies strictly between successive squares. The rational
$y_0=1169/48$ lifts to the cover, because $L(y_0)=-101509$ and
$101509^2+210(3722)^2=D$. If needed the auxiliary point $b_*=-11659/96$
has $g(b_*)$ equal to a negative nonzero square, since $L(b_*)=-185491$
and $185491^2-210(10046)^2=D$.

Use the rational transformations $\phi_v$ acting on the $L$ coordinate by
$$
 L\longmapsto \frac{aL+bD}{bL+a},\qquad
 a=1+Dv^2,\quad b=2v,\quad a^2-Db^2=(1-Dv^2)^2,\quad v\in\mathbf Q .
$$
Their pullbacks satisfy
$g(\phi_v(y))/g(y)=(1-Dv^2)^2/(bL+a)^2$ as rational functions.
The family is infinite, as $b/a$ takes infinitely many values. For
any fixed rational $u,w\in\mathbf P^1$, the condition $\phi_v(u)=w$
imposes a nonzero linear condition in $a,b$: otherwise $u=w$ would be
one of the two ramification points. At most finitely many $v$ satisfy it.
Choose each new transformation to avoid the finitely many coincidences
with previously chosen labelled positions and to send $y_0$ outside the
labelled sections. For odd $k$ include the auxiliary section on just one
copy and exclude its collisions as well. Within each individual copy distinct
sections already have distinct preimages.

Put $y=y_0+1/t$, $y_j=\phi_{v_j}(y)$ and
$$
 G(t)=t^2g(y_0+1/t)=\frac{210}{192^2}
       \bigl(Dt^2-(L(y_0)t+576)^2\bigr).
$$
Its leading coefficient $c=g(y_0)$ is a nonzero rational square. Every
selected position $t_i$ is finite and disjoint from the two irrational roots
of $G$. Its value $G(t_i)$ has the required squareclass $s_i$. This follows
also at parameters where a displayed affine formula has a pole: the
projective value of the binary quadratic form is well-defined up to
multiplication by a nonzero square, including at infinity. For the optional
extra position $s_i=-1$.

## Removing unintended ramification

Let $S$ consist of the $5k$ original positions, together with the one
auxiliary position when $k$ is odd, and put $F_0(T)=\prod_{i\in S}(T-t_i)$.
Let $\xi,\xi'$ be the roots of $G$ and set $z=F_0(\xi)$ in
$\mathbf Q(\sqrt D)$. Then
$$
 N(z)=\prod_{i\in S} G(t_i)/c^{|S|},
$$
where the numerator means the product of the individual $G(t_i)$.
The product of the five labelled classes in each copy is $-1$ modulo
squares: each of $2,3,5,7$ occurs four times, and there are five minus
signs. Thus $N(z)=n^2$ with $n\in\mathbf Q^\times$. Choose its sign so
$\kappa=\operatorname{Tr}(z)+2n\ne0$. Cayley–Hamilton gives the exact identity
$$
                     \kappa z=(z+n)^2.
$$
Consequently $F=\kappa F_0$ has nonzero square value in the residue field
at the entire branch pair of $G$. This scaling prevents any additional
local condition at primes where a variable input meets that branch pair.

Impose the single conic $U^2-G(t)V^2=F(t)$ and guard $F(t)\ne0$.
The two witnesses $U,V$ are rational. Omit the following finite set of
primes from the local splitting implication: 2, primes supporting the
fixed coefficients or roots' denominators, primes of collision or bad
reduction of the maps and sections, and primes where the branch-square
identity loses its nonzero reduction. All are independent of $t$.
At a remaining prime $p$ of odd contact with a labelled position $t_i$,
$G(t)$ is a unit of class $s_i$ in the residue field, while $v_p(F(t))$
is the contact depth. For the quaternion $(G(t),F(t))$ the local Hilbert
symbol is therefore $(s_i/p)$ at odd depth. Solubility of the conic makes
it $+1$. Distinct reduced positions ensure that the same argument works
separately for all lists, including the labels $y_j=\infty$.

Conversely, outside the omitted fixed set, these are the only potential
obstructions (also include the auxiliary position if present). At a root of
$G$ modulo $p$, the branch-square identity makes $F(t)$ a nonzero square
modulo $p$, hence a local square. If $v_p(t)<0$, then $G(t)/t^2$ reduces to
$c$, a nonzero square. At other integral $t$ both entries are units. Thus
the fixed good-prime calculation gives every local condition on prepared
specializations. At the finitely many exceptional primes $G(t)/t^2$ tends
to the rational square $c$ as $t$ tends to infinity in the corresponding
completion. The real specialization near that same point has $G(t)>0$.
These open conditions are compatible with the preparation by taking the
square denominator of $t$ sufficiently divisible, as detailed in the
companion implementation. Hasse–Minkowski gives the rational conic once
all places have been prepared. If $G(t)$ is square globally, the split norm
form represents every nonzero right side directly.

The construction replaces the arithmetic conic tests for all lists with
one norm equation. The [full quartic circuit](../../../computation/norm31_first_order_20261206/README.md) implements the degree-twenty case with nine new rational coordinates per slope when the slope is already given and retained.
