# A ramified norm test for common denominator support

Use $E:y^2=x^3-2x$, $R=(2,2)$, $P=2R=(9/4,-21/8)$, $W_n=[n]P$
and $g_n^2=x(W_n)$, $n\ne0$. These are the square-root abscissas already
available on the [shared scalar reference](../shared_scalar_reference_20261206/README.md).
Let $B_n$ be the positive reduced denominator of $g_n$, and define
$$
 I(n)=\{p\equiv5,7\pmod8:\ v_p(B_n)\text{ is odd}\}.
$$
This includes every odd prime inert in $\mathbb Q(\sqrt{-2})$.
Signs of the square roots are immaterial in the following finite menu:
$$
                u^2+2v^2=\pm g_j/g_c.                         \tag{1}
$$

**Exact equivalence.** Equation (1) has rational witnesses if and only if
$I(c)=I(j)$. At an inert odd prime, $v_p(g_n)>0$ is impossible:
$\eta_n=y(W_n)/g_n$ satisfies $\eta_n^2=g_n^4-2$, and $-2$ is
nonsquare in the residue field. Thus the parity of $v_p(g_n)$ is exactly
the denominator-depth parity. A positive rational number is a norm from
$\mathbb Q(\sqrt{-2})$ exactly when every inert prime has even valuation.
Indeed $\mathbb Z[\sqrt{-2}]$ is norm-Euclidean (round in its two
coordinates), split primes are norms of prime elements, 2 is the norm
of $\sqrt{-2}$, and even exponents at inert primes come from rational
factors. The sign menu supplies the positive representative. This proves
both directions including numerator primes, denominators, and the place
over 2. The conic uses two affine rational witnesses; it can use one new
ordinary variable plus a finite square root if the existing encoder
imposes rationality of that root.

For every $p\in I(c)=I(j)$, the reduction order of $P$ at $p$ divides
$\gcd(|c|,|j|)$. All such odd primes are good for this integral model.
Thus (1) forces the full least common multiple of these orders into the
common index, without requiring additional depth gain in $B_j$.

**A positive proportion of prime indices.** There is a set of primes
$\ell$ of positive lower relative density such that, for each of them,
some $p_\ell\in I(\ell)$ has reduction order $\ell$. Apply Proposition
3.19 of Bhakta, Loughran, Myerson and Nakahara to the fixed generator
$P$ and the quadratic character of conductor eight attached to $-2$.
In their Definition 3.1 the signed sequence has
$|\beta_n|=B_n/B_1=B_n/2$. Their index $\alpha=1$ is coprime to the
period, $\beta_1=1$, the character satisfies $\chi(-1)=-1$, and $P$ is
in $E(\mathbb R)^0$ (it is a double). Thus their third hypothesis holds.
The proposition gives an odd inert $p_\ell$ with $v_{p_\ell}(B_\ell)$
odd for a positive lower proportion of prime $\ell$. It cannot divide
$B_1=2$, so its reduction order is exactly $\ell$.
[Bhakta–Loughran–Myerson–Nakahara, *The elliptic sieve and Brauer groups*, Definition 3.1 and Proposition 3.19](https://doi.org/10.1112/plms.12520)

Any solution of (1) with $c=\ell$ for one of these primes therefore
satisfies $\ell\mid j$. More generally, if $c=m\ell$ and
$p_\ell\nmid m$, the formal logarithm at this good odd prime gives
$v_{p_\ell}(B_{m\ell})=v_{p_\ell}(B_\ell)+v_{p_\ell}(m)$, again odd.
Thus $\ell\mid d=\gcd(|c|,|j|)$ and $r=|c|/d\le |m|$. For a fixed
nonzero $m$ the coprimality holds for all sufficiently large such
$\ell$: the finitely many primes dividing $m$ have fixed reduction
orders. For arbitrarily large fixed upper bound on $|m|$, or even
slowly growing $m$ with $p_\ell\nmid m$ and $|m|^\eta\le K^{-1}\log\ell$,
this gives $\log d\ge K r^\eta$ on that restricted family.
The diagonal $j=c$ always admits a rational witness to (1), but fails
the scalar depth separation of the integrated system.

**Ramification and ordered completeness.** On the original elliptic curve
with cyclic parameter $S=[j]R$ put
$$
                    G(S)=\frac{x(S)^2+2}{2y(S)}.
$$
Duplication gives $G(S)^2=x(2S)=x(W_j)$. At $O$ this rational function
has a simple pole, since the coordinate pole orders are two and three.
For fixed $c$ and either fixed sign, the norm conic with right hand side
$\pm G(S)/g_c$ therefore has a nonsplit fibre above $O$, with splitting
field $\mathbb Q(\sqrt{-2})$. One can see this in a regular local model
by multiplying by the square of a uniformizer: the resulting right-hand
side has a simple zero times a unit and the special conic consists of two
conjugate lines. A smooth conic-bundle model is obtained in the same way
at all zeros and poles, removing square powers of the uniformizers (equivalently
use the quaternion's regular relatively minimal conic-bundle model).
Since $R=(2,2)$ has infinite order and belongs to $E(\mathbb R)^0$
($x(R)>\sqrt2$), Theorem 1.2 of the same paper applied at $O=[0]R$
shows
$$
 \#\{1\le j\le H: I(c)=I(j)\}\ll_c H/(\log H)^{\omega_c}
 \quad\text{for some }\omega_c>0.
$$
The finite sign menu does not change this conclusion. This contrasts with
the parity progressions of [unramified tests](bounded_reference.md).
In particular an entire arithmetic progression of reference indices for
fixed $c$ cannot be certified by (1), even without any other equations.
A thin set can still meet a required progression. No theorem here produces
such a point with the ordered scalar and real conditions for every integer
input, or controls $r$ for all accepted composite source indices.
The positive-density prime-index conclusion alone does not change the
general variable record.

## How many source indices force a large common factor?

Write $\Lambda$ for the good prime indices furnished above. Each sufficiently
large $\ell\in\Lambda$ has $p_\ell>\ell$: its reduction group has order
divisible by the odd prime $\ell$ and by 2, from the fixed rational
two-torsion. Hasse gives $2\ell\le(\sqrt{p_\ell}+1)^2$, which implies
the assertion for large $\ell$.

Fix any $K,\eta>0$. For all sufficiently large $X$, at least
$\gg_{K,\eta} X\log\log X/\log X$ distinct $c\in[1,X]$ have the following
property: **every** $j$ satisfying (1) obeys $\log d\ge K r^\eta$.
Indeed for some $\delta>0$ the count of $\ell\in\Lambda$ up to $z$ exceeds
$\delta z/\log z$ for large $z$. Choose a sufficiently large fixed $H$
so that the count of all primes up to $z/H$ is at most
$\delta z/(2\log z)$. For $1\le m\le(\log X)^a$, with $0<a<1/\eta$,
take $c=m\ell$ with $X/(Hm)<\ell\le X/m$ and $\ell\in\Lambda$. Then
$\ell>\sqrt X$, $p_\ell>m$, $d\ge\ell$ and $r\le m$. Thus
$\log d\ge \log X-O(\log\log X)>K(\log X)^{a\eta}$. The prime
factor $\ell>\sqrt X$ is unique, so the lower bounds
$\gg X/(m\log X)$ sum without overcounting.

One also obtains a density-one statement with a weaker conclusion. For
$X$ large take $y=X^{1/\log\log X}$, $z=X^{1/4}$ and
$S_X=\sum_{y<\ell\le z,\,\ell\in\Lambda}1/\ell$. Partial summation and
the lower bound for the good-prime count give
$S_X\gg\log\log z-\log\log y-O(1)\to\infty$. For $c$ uniform in
$[1,X]$, the number of these primes dividing $c$ has mean
$S_X+O(z/X)$ and variance $O(S_X+z^2/X+1)$, by expanding the square
and using $\lfloor X/(\ell q)\rfloor=X/(\ell q)+O(1)$ for distinct
primes. Chebyshev bounds the probability of none by $o(1)$. The fraction
of integers divisible by some $\ell p_\ell$ in this range is at most
$\sum_{\ell>y}1/\ell^2=o(1)$. For every other $c$ with such a prime
factor, $d\ge\ell>y$ for **all** accepted $j$. It follows, after discarding
the negligible $c<\sqrt X$ if desired and using monotonicity of
$\log c/\log\log c$, that for a density-one set of $c$ every accepted $j$
satisfies $\log d\ge \log c/\log\log c$. This alone is weaker than the
required positive power of $r$.

[The quaternion trace variant](quaternion_trace.md) charges the whole
selected odd depth into $j/d$ and explains the additional CRT issue.
The [integer-arithmetic checker](check_norm.py) verifies the local
interpretation and several specific primitive witnesses.
