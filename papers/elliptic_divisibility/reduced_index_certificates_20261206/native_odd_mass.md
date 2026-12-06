# One native surface detects odd numerator and denominator exponents

Write the reduced input as $X_0=a/b$, with $b>0$, and use the fourteen-coordinate receiver with $X=G(X_0)=\prod_{i=0}^{465}(X_0-i)$, $\tau=1+X^2=A/Q$, $W_j=[j]P_r$, and $W_c=[c]P_r$ on $y^2=x^3-2x$. The nonzero indices and square abscissas $g_i^2=x(W_i)\ne0$ belong to its existing main branch. For a positive integer $n$ set $O(n)=\prod_{v_p(n)\text{ odd}}p^{v_p(n)}$, retaining the full valuations. [Shared receiver and ordered witnesses](../shared_scalar_reference_20261206/README.md)

For every fixed $D\ge1$ a polynomial in sixteen rational variables accepts every integer and enforces, on its main branch,
$$
 [O(A)O(b)^{1865}]^D\mid |c|/\gcd(|c|,|j|).
$$
The two factors are coprime. For every fixed $\epsilon>0$, choosing $D$ and then the parent anchor makes every accepted noninteger satisfy $\log O(A)+1865\log O(b)<\epsilon h(\tau)$. This allows every residue characteristic and both signs of $X_0$. The estimate leaves the positive even valuations uncontrolled. [False-comparison height bound](input_height.md)

## Rational predicate and coordinate count

Take either sign in $R=\tau(1\pm16X_0\tau)$, and write
$$
 H=\frac R{R^2+26R+1},\quad t=4D+15,\quad
 W=\left(1+H^{-t}/g_j^2\right)\left(1+H^{-t}g_j^2/g_c^2\right),\quad
 B_0=\frac{2^{12}}{H(1+1/(HW))^2}.
$$
Retain the open chart where the displayed expressions are defined and nonzero. The quadratic denominator of $H$ has nonsquare discriminant $672$. Add two rational coordinates $e,U$, with $U\ne0$, put $V=e(1-B_0)/U$, and require rational square roots $p,q$ of
$$
 (1-e^2)/B_0,\qquad (U^2-V^2)/B_0.
$$
These are the actual three equations of the native pole lemma. Both squares use finite roots with nonzero leading coefficient, which the receiver's existing **common** rational-root selector accepts on its chosen branch. The displayed functions of $g_j,g_c$ use only the physical abscissas. The sign union, denominator guards and inherited exceptional input branches use the same clearing and encoding as the parent. The two ordinary coordinates increase the total, including $X_0$, from fourteen to sixteen. [Native pole lemma and proof, Glazer v22, lines 181–236](https://github.com/elliotglazer/diophantine-z-q/blob/ebc772961adcfd9f0df0dbc5af719f7d3fa4860a/manuscripts/quartic_v22.tex#L181-L236) · [Finite selector and coordinate ledger](../shared_scalar_reference_20261206/README.md)

## Extraction at all contributing primes

Fix a prime with $\mu=v_p(H)>0$ odd. Write $u=1/g_j$, $v=g_j/g_c$; these rational square roots exist on the retained elliptic points. Each factor $1+H^{-t}w^2$ for $w=u,v$ has valuation $\min(0,2v_p(w)-t\mu)$, since the two arguments have different parity. Therefore the two valuations are nonpositive, and each is at least $v_p(W)$. Set $\delta=v_p(2^{12})$ and suppose $\mu>\delta$. The native equations exclude negative odd valuations of $B_0$. Since $v_p(B_0)=\delta-\mu-2v_p(1+1/(HW))$ is odd, it is positive. This forces $v_p(1+1/(HW))<0$, hence it equals $-\mu-v_p(W)$, and
$$
 v_p(W)>-(\mu+\delta)/2,\qquad
 v_p(w)>\tfrac12(t-\tfrac12)\mu-\delta/4\ \ge\ 2D\mu
 \quad(w=u,v).
$$
The final inequality uses $t=4D+15$ and $\mu>\delta$. Both points are formal, with $-v_p(g_j)=v_p(u)$ and $-v_p(g_c)=v_p(u)+v_p(v)$. On $y^2=x^3-2x$ the parameter $-x/y$ has these valuations at points of negative abscissa valuation. For odd $p$ the integral formal logarithm is valuation preserving on parameter depth at least one; at $2$ depth at least two suffices, including on this integral model with bad reduction. Indeed the logarithm starts $z+\sum_{n\ge2}c_n z^n/n$ with integral $c_n$, by the integral invariant differential. Take a cyclic generator of the preimage in $\mathbf Z$ of this open logarithm subgroup. The ratio of the two nonzero logarithms is $c/j$. Therefore $v_p(c)-v_p(j)=v_p(v)>2D\mu$. This exact subtraction cancels the initial formal depth even at a varying prime. [Cyclic local logarithm argument](moving_places.md)

In lowest terms $Q=b^{932}$ and $A=\bigl(\prod_{i=0}^{465}(a-ib)\bigr)^2+b^{932}$. In particular $(A,b)=1$ and $A$ is always odd: for $b$ odd the product has an even factor, and for $b$ even that product is odd. At $p\mid A$ the parameter $X_0$ is integral and $1\pm16X_0\tau$ is a unit, so $v_p(R)=v_p(A)$. At $p\mid b$ with $k=v_p(b)$ one has $v_p(\tau)=-932k$ and $v_p(R)=-1865k+v_p(16)$. The leading and constant coefficients of $R^2+26R+1$ are one, so $v_p(H)=|v_p(R)|$ whenever $v_p(R)\ne0$. Every odd valuation targeted at an odd prime therefore meets the extraction with $\delta=0$. When $p=2$ divides $b$ to odd order, $\mu=1865k-4\ge1861>12$ and $2\mu\ge1865k$. Multiplying the resulting prime powers gives the stated divisibility. In particular this includes $p=7$. Combining $\log B\ge D(\log O(A)+1865\log O(b))$ with $\log B\le (21/8)h(\tau)+O(1)$ on false comparisons proves the exclusion: first take $D$ with strict coefficient margin, then use the growing fixed anchor to absorb the constant. Here $B=\max(1,|n|,|c|,|j|)$ is the original index bound.

## Integer witnesses

The inherited explicit branch covers $G(X_0)=0$. At any other integer $x=X_0$ choose the sign such that $1\pm16x\tau>0$. Then $R\ge\tau>2^{12}$ since $|G(x)|\ge466!$, and $0<H<1/R$. At each prime of positive odd $v_p(H)$ choose $W_j$ deep in the formal subgroup and $c=mj$ with $m$ sufficiently divisible to make both $1/g_j$ and $g_j/g_c$ arbitrarily small. This is a finite list for fixed $x$; include all parent preparations. At the real place take $m$ sufficiently large, approach a nonidentity real $m$-torsion point as close to the origin as needed, and then perturb so its $m$-multiple is much closer still. The parent recurrence within the finite progression realizes an actual $j$. Thus $W$ can be made arbitrarily close to one at every prepared place, including the real place, while retaining all parent scalar conditions. The ordinary prime patterns are prepared afterwards. [Ordered multiple construction](../shared_scalar_reference_20261206/README.md)

At a place with positive odd $v_p(H)$ this gives $v_p(B_0)=v_p(2^{12})+v_p(H)>0$. At a place with negative odd $v_p(H)$ both factors of $W$ again have nonpositive valuations by parity, so $1/(HW)$ has positive valuation and $v_p(B_0)=v_p(2^{12})-v_p(H)>0$. At all remaining primes $v_p(B_0)$ is even. Thus the reduced denominator is a square. For the dyadic class use $G(x)\equiv0\bmod 4$, $\tau\equiv R\equiv1\bmod16$, and $R^2+26R+1\equiv28\bmod32$, whence $v_2(H)=-2$ and $4H\equiv7\bmod8$. Include the place $2$ in the preparation, so $W$ is a unit there and $1+1/(HW)$ is a unit. This gives $B_0\in7\mathbf Q_2^{\times2}$ and $v_2(B_0)=14$. In the real limit $W\to1$ we have $B_0\to 2^{12}H/(1+H)^2<1$, with $B_0>0$. All denominator guards hold on a sufficiently small neighborhood. The native pole lemma now gives rational $e,p,U,V,q$; its constructive witnesses have $U\ne0$ in both squarefree cases of its proof. These witnesses give the advertised rational square roots in the two-coordinate chart. [Native realization and its Bhargava–Burungale input](../../pole_parameters/projective_native_20261206/README.md)

The [standard-library checker](check_native_odd_mass.py) verifies the normalization on exact rational inputs, both dyadic classes and the local valuation thresholds on finite test ranges.

## Exact comparison on reduced squarefree fractions

There is also a single sixteen-variable polynomial that accepts every integer and rejects every reduced noninteger $a/b$ for which $b$ and at least one of $|a|,|a-b|,\ldots,|a-465b|$ are squarefree. This includes the whole domain with squarefree numerator and denominator, with either sign and no exclusion of small primes. The polynomial can use $D=3000$ and a sufficiently large permitted fixed anchor.

Use the same native surface, $H,W,B_0,t$ and two coordinates. In a finite union of branches replace its $R$ by
$$
 R=\kappa J\tau(1\pm16X_0 J\tau),\qquad J=G(X_0),\qquad
 \kappa=2^i s,\quad i\in\{0,1\},\quad s\in\{1,3,5,7\}.
$$
At a nonexceptional integer $x$, $J>0$ and $v_2(J)\ge1$. Choose the sign making $R>0$, take $i$ making $v_2(R)$ even and at least two, then choose $s$ so that the dyadic odd unit of $R$ is $7\bmod8$. The denominator $R^2+26R+1$ is now $1\bmod8$, hence $H$ has the same squareclass and the same even valuation. Include $2$ among the places where $W$ approaches one. At $2$ we have $v_2(B_0)=12+v_2(H)\ge 14$ and squareclass $7$. The odd denominator valuations are handled exactly as in the first construction, including all primes dividing $\kappa$. The real limit remains positive and below one because $R\ge\tau>2^{12}$. This proves integer completeness.

Let $S$ contain the primes at most 465, and denote by $O_S$ the previous odd-exponent factor with these primes omitted. Outside $S$ the nonzero integers $a-ib$ have pairwise disjoint prime supports since $(a,b)=1$. Their primes are disjoint from those of $A$ and $b$. Indeed at $p\mid a-ib$ the factor $J$ vanishes modulo $p$, so $\tau\equiv1\bmod p$, $1\pm16X_0J\tau\equiv1\bmod p$, and $v_p(R)=v_p(a-ib)$. At $p\mid A$, $J$ is a unit and $v_p(R)=v_p(A)$. At $p\mid b$, put $k=v_p(b)$; then $v_p(J)=-466k$, $v_p(\tau)=-932k$, and $v_p(R)=-(466+932+1399)k=-2797k$. All signs and constants in the finite menu have the same implications outside $S$. Thus every accepted main-branch tuple satisfies
$$
 \left[ O_S(A)\,O_S(b)^{2797}\prod_{i=0}^{465}O_S(|a-ib|)\right]^D
 \mid |c|/\gcd(|c|,|j|).
$$
A zero translated numerator already means the input is the corresponding integer. In the squarefree domain write $h=\log\max(|a-ib|,b)$ for a qualifying $i$. The omitted primes cost at most a fixed constant in each of the two squarefree factors, so $\log B\ge D h-O_D(1)$. Directly from $A=(\prod(a-ib))^2+b^{932}$ and $\max(|a|,b)\le466\max(|a-ib|,b)$ one gets $h(\tau)\le932h+O(1)$, uniformly in $i$. A noninteger acceptance would give $\log B\le(21/8)932h+O(1)$ by the parent comparison. Since $3000>(21/8)932$, both $h$ and $B$ would be bounded independently of the anchor. A sufficiently large fixed anchor contradicts its required divisor of $|c|/\gcd(|c|,|j|)$. [Parent uniform bound and fixed-anchor contradiction](input_height.md)

For just the unshifted squarefree numerator and denominator one can instead take $R=\kappa X_0(X_0-1)\tau(1\pm16X_0\tau)$. The same normalization applies, with $v_p(R)=v_p(a)$ for $p\mid a$, $v_p(R)=v_p(A)$ for $p\mid A$, and $v_p(R)=-1867v_p(b)$ for $p\mid b$, outside $2,3,5,7$. This gives the smaller set of fixed exclusions for that domain and the same sixteen-coordinate count.

The same single polynomial also rejects every noninteger for which **two distinct translated numerators** $|a-ib|,|a-kb|$ are squarefree, with arbitrary denominator. Indeed $|i-k|b\le |a-ib|+|a-kb|$, so the larger translated numerator controls both $b$ and $|a|$ up to fixed factors. Their odd-exponent contributions give the same lower bound on $\log B$ with $h=\log\max(|a-ib|,|a-kb|)$.
