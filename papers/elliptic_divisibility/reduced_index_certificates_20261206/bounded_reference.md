# Uniformly bounded reference indices on two classes of certificate fibre

Use the rational carrier $E:y^2=x^3-2x$, its point
$P=(9/4,-21/8)$ and $W_j=[j]P$ from the
[shared-reference reduction](../shared_scalar_reference_20261206/README.md).
The argument applies to any fixed nontorsion rational point on an elliptic
curve over $\mathbb Q$. For $Q=W_c$ and $T=W_j$, write
$d=\gcd(|c|,|j|)$ and $r=|c|/d$, for nonzero $c,j$. A sufficient
standalone growth predicate for that reduction would imply, for some
fixed $K,\eta>0$ and all sufficiently large $r$,
$$
         \log\max(|c|,|j|)\ge K r^\eta.
$$
The intended application takes $\eta>7/(3k)$ with fixed scalar precision
$k$. The following obstructions apply for every positive $\eta$ and also
to the sufficient variant $\log d\ge K r^\eta$.

**Bounded-index observation.** If arbitrarily large $|c|$ admit an
accepted $j$ with $0<|j|\le J$ for one fixed $J$, then
$r\ge |c|/J$, $d\le J$ and the left side of the displayed bound is
$\log|c|$ once $|c|>J$. Such a predicate cannot furnish that inequality on
all of its accepted pairs. We prove this bounded-index conclusion in two
settings. External requirements on $T$ that are absent from the predicate
must not be silently added to either statement.

## Curve fibres finite over the reference

Fix $c$. Suppose a smooth, projective, geometrically integral curve
$C/\mathbb Q$ has a map $f:C\to E$ of degree $e\le D$, and accepts all
rational points on $C$ outside a set of at most $L$ geometric points. If
infinitely many different cyclic targets $W_j$ are accepted on this curve,
then it already accepts some $W_j$ with
$$
                      1\le j\le D(L+1).
$$
Indeed Riemann--Hurwitz gives $g(C)\ge1$ and Faltings gives $g(C)=1$.
Choose a rational point above one accepted $W_{j_0}$ as origin. Then
$f= W_{j_0}+\varphi$, with $\varphi:C\to E$ an isogeny of degree $e$.
The dual isogeny shows that $W_{j_0+en}$ has a rational preimage for every
integer $n$. Each removed point affects at most one distinct target.
The first $L+1$ positive members of this residue class have largest index
at most $e(L+1)$. One therefore survives. The argument takes account of
the translation $j_0$ even if a first available witness has very large
index. See the underlying [finite-cover argument and references](../all_depth_growth_tradeoff_20261125/finite_cover_obstruction.md).

The constants $D,L$ must be uniform for the unbounded sequence of $c$.
Fixed-degree algebraic guards provide a uniform bound on their zero and
pole divisors **on the chosen normalized curves**, when no guard removes
the whole component; alternatively include the uniform omitted-point bound
as an explicit hypothesis. In a fixed finite presentation with bounded
projective degrees, intersection with the equations of the boundaries
bounds these lengths by Bézout, with singular and boundary branches also
included before passing to the normalization. Among finitely many
components carrying infinitely many cyclic targets there is one with
infinitely many rational lifts. Distinct conjugate geometric components
intersect only in a finite set on a curve fibre. Components constant over
$T$ contribute only finitely many targets. If a special fibre instead
acquires a positive-dimensional generic fibre over $T$, this conclusion
does not apply to it. A fixed finite exceptional set of $Q$ removes only
finitely many cyclic indices, since $P$ is nontorsion.

## Unramified conic fibres, including a bounded pullback

Fix $Q=W_c$. Suppose the only required witnesses over each eligible
$T=W_j$ are rational points in nonempty open subsets of nonsingular
conics whose classes extend to $\alpha_i\in\operatorname{Br}(E)[2]$ on
the **entire** $T$-curve. Allow a finite list of such tests and at most $L$
excluded cyclic target points in this branch. If one cyclic target is
accepted, then some $W_j$ with $1\le j\le 2(L+1)$ is accepted.

In fact proper Brauer evaluation factors through rational equivalence of
zero-cycles. On $E$, the map $T\mapsto[T]-[O]$ is a group homomorphism
into $\operatorname{CH}_0(E)$. It follows that
$$
  b_i(T)=\alpha_i(T)-\alpha_i(O): E(\mathbb Q)\longrightarrow
          \operatorname{Br}(\mathbb Q)[2]
$$
is a homomorphism. Thus the entire vector of conic classes at $W_j$ depends
only on the parity of $j$. A nonsingular conic with zero class is a rational
projective line over $\mathbb Q$, and each of its nonempty opens has a rational
point. Choosing the first $L+1$ positive indices in the parity of a
simultaneously soluble specialization proves the assertion. This uses the
pairing over $\mathbb Q$ itself, without a local-to-global assumption on
any further witnesses. [Colliot-Thélène and Skorobogatov, *The Brauer–Grothendieck Group*, Proposition 5.3.2](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf)

The same conclusion holds with a bigger uniform bound when the original
conic classes *are ramified* but after substituting
$T=W_a+[m]V$ they extend unramified to the entire $V$-curve. Here
$1\le m\le D$ and at least one accepted target comes from a cyclic
$V=W_n$ on this substitution. Evaluation on it depends only on
$n\bmod2$. The projected indices comprise one residue class modulo $2m$,
apart from at most $L$ removed **target** indices. An accepted positive
$j\le2D(L+1)$ follows. The translating index $a$ need not be bounded.
Likewise a rational section of the pulled-back conic is sufficient to
make its generic Brauer class zero, an instance of the same result.
This rules out using a fixed menu of bounded division charts to construct
all witnesses algebraically while simultaneously forcing the growth test.

To apply the result after specializing $Q$, explicitly check smoothness
and absence of residue at **all horizontal closed points in $T$**, including
infinity and nonrational closed points. A horizontal residue can become
trivial at a particular $Q$; a vertical degeneration can instead make the
conic singular or undefined on a whole fibre. The theorem concerns those
specializations satisfying its hypotheses, or an unbounded sequence of
them. It makes no assertion about a different branch living on exceptional
fibres with unboundedly many $Q$. Likewise, constraints coupling the actual
conic coordinates to the scalar comparison circuit are outside the product
of open soluble conics considered here.

## Single-input specialization and a ramified comparison

[Single-input conic menus](one_input_conics.md) treats substitution of the actual rational input into all the conic coefficients, including clearing projective denominators. An [exact inert-depth norm comparison](ramified_norm.md) has genuine horizontal ramification and a positive-density prime-index consequence.
