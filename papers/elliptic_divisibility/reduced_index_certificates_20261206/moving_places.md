# A sixteen-variable comparison detecting moving numerator primes

Use the [fourteen-coordinate mixed receiver](../shared_scalar_reference_20261206/README.md). Its input is $X_0$, with $X=G(X_0)=\prod_{a=0}^{465}(X_0-a)$ and $\tau=1+X^2=A/Q\ge1$ in lowest terms. Its nonzero cyclic points are $W_j=[j]P_r$ and $W_c=[c]P_r$ on $E_r:y^2=x^3-2x$, with $g_m^2=x(W_m)$ and $P_r=(9/4,-21/8)$. Set
$$
 M_5(\tau)=\prod_{\substack{p\equiv5\bmod8\\v_p(A)\ \mathrm{odd}}}p^{v_p(A)}.
$$
For any fixed $\epsilon>0$ there is a polynomial in sixteen rational variables whose input projection contains all the integers. Every noninteger it accepts satisfies
$$
                \log \tau+\log M_5(\tau)<\epsilon\,h(\tau).
$$
The quaternion algebra below varies with the input. The detected primes form an unbounded set, even for this particular $G$.

**Two-coordinate test.** Fix an integer $D\ge1$ and impose the norm-one trace condition for the quaternion algebra $(-2,-\tau)$ with
$$
 T=-\tfrac23+(\tau^{2D}+\tau^{-2D})
                 \left(g_j^{-2}+2g_j^2/g_c^2\right),\qquad
 T^2-4=-2u^2-\tau v^2-2\tau w^2.
$$
The formula comes from the norm of $(T+ui+vj+wij)/2$. Two of $u,v,w$ are new rational coordinates. The remaining one is a finite quadratic root, with fixed nonzero leading coefficient if that coordinate is $u$. The receiver's common finite selector enforces rationality on its chosen branch, including any choices of $g_j,g_c$; in fact only their squares occur. All displayed denominators are nonzero on the retained main branch. Keep the old explicit zero-product and exceptional branches. Clearing denominators and applying the source selector gives sixteen ordinary variables in total.

**Forced divisibility.** Every odd prime dividing $A$ is $1\bmod4$: writing $X=a/b$ in lowest terms gives $A=a^2+b^2$ and $Q=b^2$. At an odd prime $p$, the Hilbert symbol of $(-2,-\tau)$ is $(-2\mid p)^{v_p(\tau)}$, since $-2$ is a unit. Its odd ramified primes are therefore exactly the primes of $M_5(\tau)$. This uses the even denominator valuations, and the residue symbol $(-2\mid p)=-1$ when $p\equiv5\bmod8$.

At such a prime a norm-one element in a division quaternion algebra has integral trace: a negative valuation of its trace would give two distinct roots in $\mathbb Q_p$ of its characteristic polynomial by Newton polygon and Hensel's lemma. Hence $v_p(T+2/3)\ge0$. Because $-2$ is nonsquare, $v_p(x^2+2y^2)=2\min(v_p(x),v_p(y))$. Since $v_p(\tau^{2D}+\tau^{-2D})=-2D v_p(A)$, we deduce
$$
 v_p(1/g_j)\ge Dv_p(A),\qquad v_p(g_j/g_c)\ge Dv_p(A).
$$
Both elliptic points are consequently in the formal group. The curve has good reduction at every such $p$. Let $e_p$ be the order of the reduction of $P_r$ and use the formal parameter $-x/y$. For a nonzero formal cyclic point the valuation of this parameter is $-v_p(g_m)$ and equals the valuation of its formal logarithm. By additivity, the logarithms of $W_j,W_c$ are respectively $(j/e_p)$ and $(c/e_p)$ times the logarithm of $[e_p]P_r$. Subtraction of valuations cancels the place-dependent term exactly. Thus
$$
                    M_5(\tau)^D\ \bigm|\ \frac{|c|}{\gcd(|c|,|j|)}.
$$
No uniform bound on the initial formal depth at a moving prime is used. [Local norm-one trace criterion, Poonen, §2](https://math.mit.edu/~poonen/papers/ae.pdf) · [Cyclic formal-group formula](../shared_scalar_reference_20261206/README.md)

**Height exclusion.** The real algebra is definite, so $|T|\le2$. Positivity gives $\tau^{2D}/g_j^2\le8/3$. On this fixed CM curve the [real logarithm estimate](finite_places.md) gives $\log^+|g_j|\le K\log(2+|j|)+O(1)$, with fixed $K$, by Ably, Corollary 2.2. Together with divisibility, for $B=\max(1,|n|,|c|,|j|)$ this gives
$$
 D(\log\tau+\log M_5(\tau))\le (K+1)\log(2+B)+O(1).
$$
For a false input comparison the [tag-three bound](input_height.md) is $\log B\le(21/8)h(\tau)+O(1)$ uniformly in the permitted anchor exponent $L$. Choose $D>(K+1)21/(8\epsilon)$ first. The receiver forces $67^{2L+1}\mid |c|/\gcd(|c|,|j|)$, so $h(\tau)$ on false comparisons tends uniformly to infinity as the fixed permitted $L$ increases. This absorbs the additive constants with strict margin. Integrality reflection implies the comparison is false for every noninteger accepted on the main branch. [Ably, *Formes linéaires de logarithmes de points algébriques sur une courbe elliptique de type CM*](https://www.numdam.org/item/10.5802/aif.1745.pdf)

**Integer witnesses.** For each fixed integer input there are only finitely many ramified places. Include all ramified finite primes in the parent’s index preparation, including 2 if ramified there. Choose $W_j$ deep there and choose a sufficiently divisible multiplier $m$ so that $W_c=[m]W_j$ is still deeper. Thus both $1/g_j$ and $g_j/g_c$ are arbitrarily small simultaneously; at 2 work in a sufficiently deep logarithm subgroup. Preserve all previous strict scalar and fixed conditions. For the real condition let the reference approach a nonidentity real $m$-torsion point near the origin. Increasing $m$ first makes $1/g_j$ as small as required on a neighborhood of this point, and approaching it sufficiently closely makes $g_j/g_c$ arbitrarily small. The parent’s real recurrence within the finite progression supplies actual indices. Thus $T$ approaches $t_0=-2/3$ at all ramified places. Keep $|T|<2$ over the reals. At each ramified finite place the fixed quadratic field $\mathbb Q(\sqrt{-2})$ is a field locally, since it embeds in this quaternion algebra. As $t_0^2-4=-2(4/3)^2$, the discriminant $T^2-4$ remains nonsquare in each of these completions, including the dyadic completion when ramified. The local-global embedding theorem supplies a global embedding of $\mathbb Q(\sqrt{T^2-4})$ into $(-2,-\tau)$. The root of $x^2-Tx+1$ has the required norm and trace. The resulting smooth rational quadric admits a dense set of rational points, so the finite branch can avoid any auxiliary proper coordinate hyperplanes. Complete the parent’s ordinary prime preparation after these choices as before. [Ordered multiple construction](../shared_scalar_reference_20261206/README.md) · [Quaternion trace and local-global realization](finite_places.md)

**Unbounded new primes.** For $f=1+G^2$, exact calculation modulo 661 gives $G(491)=106$, $f(491)=0$ and $f'(491)=419$. A root $\alpha\in\mathbb Q_{661}$ exists by Hensel. Its number field contains $i$ since $G(\alpha)^2=-1$, and does not contain $\sqrt2$ since 2 is nonsquare at 661. In a finite normal extension containing its normal closure and $\sqrt2$, some automorphism fixes $\alpha$ and negates $\sqrt2$. Chebotarev gives a positive density of primes whose Frobenius belongs to this conjugacy class. Such primes split in $\mathbb Q(i)$, are inert in $\mathbb Q(\sqrt2)$, and give a linear factor of the polynomial of $\alpha$, hence a root of $f$. They are $5\bmod8$. Outside finitely many primes the roots are simple: $G'$ has only real roots by Rolle’s theorem and so cannot vanish at a root of $1+G^2$.

For any such simple-root prime $q$ and any large odd $k$, choose a prime $\ell$ between $2q^{k+1}$ and $4q^{k+1}$. Take $0<a<q^{k+1}$ with $a/\ell$ reducing to the root modulo $q^k$ and failing to lift it modulo $q^{k+1}$. This exists by the simple-root property. The reduced rational input $X_0=a/\ell$ lies in $(0,1)$ and $v_q(A)=k$. The reduced denominator of $\tau$ is $\ell^{932}$ because $G$ is monic of degree 466, while $\tau$ is bounded on $[0,1]$. Hence $\log M_5/h(\tau)\ge1/932-o(1)$ and the real logarithm stays bounded. The denominator prime $\ell$ eventually avoids every preassigned finite set. For $\epsilon<1/932$ these inputs are excluded by the moving-prime estimate. No positive lower density of the detected **height fraction for all rational inputs** has been proved; such a uniform estimate or another argument on the complementary inputs would be needed for a global sixteen-variable theorem. [Exact modular calculation](check_moving_places.py)

## Moving denominator primes in the same width

A second sixteen-variable polynomial uses $(-2,-\tau X_0)$ in the same trace equation, retaining the multiplier $\tau^{2D}+\tau^{-2D}$. Remove $X_0=0$ on this branch; zero already belongs to the explicit branch. For $X_0=a/b$ reduced, $b>0$, set
$$
 D_{5,7}(b)=\prod_{\substack{p\equiv5,7\bmod8\\v_p(b)\ \mathrm{odd}}}p^{v_p(b)}.
$$
At any odd $p\mid A$, necessarily $v_p(X_0)=0$: a denominator prime divides $Q$, whereas $p$ dividing $a$ divides $G(X_0)$ since 0 is one of its roots. Thus all primes of $M_5(\tau)$ still ramify. At a prime of $D_{5,7}(b)$ one has $v_p(\tau)=-932v_p(b)$, by monicity of $G$. Therefore $v_p(\tau X_0)=-933v_p(b)$ is odd. Since $(-2\mid p)=-1$, this prime also ramifies. For either sign of $v_p(\tau)$ the multiplier has valuation $-2D|v_p(\tau)|$. The same anisotropic binary form and two formal logarithms now give the simultaneous divisibility
$$
 \bigl[M_5(\tau)\,D_{5,7}(b)^{932}\bigr]^D
       \ \bigm|\ |c|/\gcd(|c|,|j|).
$$
The two products are coprime because $A$ and $b$ are coprime. For every $\epsilon>0$, choosing $D$ and then the anchor as above excludes every noninteger with
$$
 \log M_5(\tau)+932\log D_{5,7}(b)\ \ge\ \epsilon h(\tau).
$$
For $X_0>0$ one may also add $\log\tau$ to the left. For $X_0<0$ the algebra is split at the real place and the finite divisibility proof still applies. At any additional finite ramification place of this new algebra, integer witnesses can again take $T$ arbitrarily close to $-2/3$ using their fixed progression. The field $\mathbb Q(\sqrt{-2})$ embeds there and the same nonsplit-discriminant and global embedding argument applies. Thus all integers of either sign are represented.

In particular, choose $\epsilon<1$. On nonnegative rationals whose reduced denominator has only primes $5$ or $7\bmod8$, each to an odd exponent, this single second polynomial has integer projection exactly. Indeed $D_{5,7}(b)=b$ and $h(\tau)=\log\tau+932\log b$, including $b=1$. Every positive noninteger in the stated domain violates the necessary strict inequality, and zero and the nonnegative integers have the witnesses already described. This covers arbitrary unprescribed primes and products of them.
