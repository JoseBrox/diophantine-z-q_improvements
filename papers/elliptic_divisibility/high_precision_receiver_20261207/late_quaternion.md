# A smaller late-coefficient quaternion clipping certificate

Date: 2026-12-07. Independent review and improvement of the Diophantine variable bounds chat [checkpoint 7469805489](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/2#issuecomment-7469805489). Use the [14-coordinate receiver and arbitrary ordinary precision](README.md), retaining all its stated arithmetic inputs and the same common rational-character encoder. The result is a two-coordinate **coupled** all-depth test at its ramified primes, not a proof that every denominator prime ramifies.

## 1. Definition and count

Keep \(\tau\ge1\), \(g_i^2=x([i]P_r)\) for \(i=c,j\ne0\), \(g_i\ne0\), and \(h=g_c/g_j\). Write \(r=|c|/\gcd(|c|,|j|)\). Let \(a,b\) be any fixed nonzero rational functions of the existing ordinary witnesses and their finite roots, independent of the two new quaternion coordinates. They may depend on the *late* slopes, pole parameters and finite roots. Guard their denominators. For nonsquare branches with \(a,b\ne1\), put
\[
 d=\frac{64a}{(1-a)^2},\qquad e=\frac{64b}{(1-b)^2},
 \qquad t_0=\epsilon\,\frac{2(1+a)}{1-a},\qquad
 \phi(z)=\frac{1}{1-d z^2},\quad \epsilon\in\{1,-1\}.
\]
Use the finite sign menu, not a sign variable. The new trace is
\[
 T=t_0+2^8 d^2 e\,\tau^{2D}\bigl(\phi(g_j)^2-d\phi(h)^2\bigr), \tag{1}
\]
for a fixed positive integer \(D\). The previous checkpoint used \(d^3e^2\), without the sign menu. Impose
\[
                  T^2-4=a U^2+b V^2-ab W^2 . \tag{2}
\]
Only \(V,W\) are additional ordinary rational coordinates. The finite root \(U\) is selected in the existing encoder, using the monic quadratic after division by \(a\) and the standard denominator rescaling. If \(a\) or \(b\) is a rational square, use a separate finite-root square branch with no trace requirement, since the algebra is split everywhere. This covers \(a=1,b=1\) and all possible zero denominators \(1-dz^2\), since \(d\) has the class of \(a\). Nonzero coefficient-function guards remain required. Repeated and zero finite-root strata are those of the parent encoder. This costs 16 ordinary coordinates including the input and common selector.

## 2. Finite-place completeness uniformly in late coefficients

Let \(\mathcal A=(a,b)\). At a finite division place both \(a,b\) are local nonsquares. The central value \(t_0\) is the reduced trace, up to sign, of \((1+i)/(1-i)\) with \(i^2=a\), an element of norm one. In particular it is integral, and \(t_0^2-4=d/4\) is nonsquare.

At any odd ramified \(p\), let \(A=v_p(d)=|v_p(a)|\), \(B=v_p(e)=|v_p(b)|\). These identities also hold for nonsquare units because their residues cannot be 1. Both are nonnegative, and \(A+B\ge1\) since two unit coefficients give a split quaternion. Since \(d\) is nonsquare locally, the two nonzero terms of \(1-dz^2\) cannot cancel at tied valuations. Thus
\[
 v_p(\phi(z))=\max(0,-A-2v_p(z)).
\]
For \(N=\phi(g_j)^2-d\phi(h)^2\) the same anisotropic calculation gives
\[
 v_p(N)=\min(2v_p(\phi(g_j)), A+2v_p(\phi(h))).
\]
These equalities follow from parity when \(A\) is odd and the nonsquare unit residue when \(A\) is even. For integral input \(\tau\) is integral. Hence
\[
 v_p(T-t_0)\ge 2A+B\ge A+1.
\]
Consequently \(T^2-4\) has the same nonsquare class as \(d/4\).

At the dyadic division place a nonsquare unit \(z\) has \(v_2(1-z)\le2\). It follows that \(A=v_2(d),B=v_2(e)\ge2\). For any nonzero rational \(z\), comparing unequal valuations and applying the same nonsquare-unit bound in a tie gives \(v_2(\phi(z))\ge-2\). No exact valuation of the dyadic norm expression is needed: \(v_2(N)\ge-4\). The fixed factor \(2^8\) yields
\[
 v_2(T-t_0)\ge 8+2A+B-4\ge A+8.
\]
Since \(t_0\) is integral and \(v_2(d/4)=A-2\), the discriminant ratio is in \(1+8\mathbb Z_2\), so is a square. This is valid for *any* late coefficients, even at previously unknown ramified places, and needs no additional finite-place preparation.

## 3. Real completeness uniformly in late coefficients

At a real division place \(a,b<0\), \(d,e<0\), \(|d|,|e|\le16\). Choose the finite sign so \(0\le t_0<2\). The perturbation in (1) is negative. Since
\[
 |d|\phi(z)\le |z|^{-2},
\]
we have
\[
 |T-t_0|\le 4096\,\tau^{2D}\bigl(|g_j|^{-4}+16|h|^{-4}\bigr).
\]
In the ordered preparation for each integer, choose \(|g_j|\) and \(|g_c/g_j|\) sufficiently large that this bound is strictly less than 1. This is independent of *all* \(a,b<0\). The original multiple preparation \(c=mj\), with \(j\) in its finite progression and \(W_j\) near a nonidentity real \(m\)-torsion point sufficiently close to the identity, does this while preserving all finite scalar conditions. The point \(W_c\) is still closer to the identity. Both points and the aggregate are fixed before the ordinary primes and before \(a,b\) are chosen. Thus \(-2<T<2\). At a real split place no restriction is needed.

After fixing the original witnesses, at each ramified place the discriminant of the actual new trace is nonsquare. The local-global quadratic embedding criterion gives a global element of norm one and trace \(T\), hence rational witnesses of (2). If the algebra is split everywhere, use a companion matrix, including when \(T=\pm2\). The fixed central sign is part of the finite menu. Thus the new certificate preserves the ordered integer completeness whenever the added coefficient functions themselves are defined and nonzero on the prepared old tuples. This is precisely the scope of the submitted late-parameter theorem; no additional assertion about a particular coefficient function's guards is implicit.

## 4. Reduced local penalty, including even depths

At any odd ramified prime \(p\) with \(t=-v_p(\tau)>0\), integrality of \(T,t_0\) and the exact odd-prime norm valuation imply
\[
 2A+B-2Dt+\min(2v_p(\phi(g_j)),A+2v_p(\phi(h)))\ge0. \tag{3}
\]
If \(2Dt>3A+B\), both clipping valuations are positive. Expanding them yields
\[
 4(-v_p(g_j))\ge 2Dt-B,\qquad
 4(-v_p(h))\ge 2Dt-A-B.
\]
Both carrier points are formal there (the second bound is strictly positive). The isometric formal logarithm on the good odd rational carrier cancels the entry depth, giving \(-v_p(h)=v_p(c)-v_p(j)=v_p(r)\). For the complementary case \(2Dt\le3A+B\) charge the coefficient depths instead. In all cases,
\[
 (Dt-(3A+B)/2)_+\le2v_p(r).
\]
Consequently, for the set \(\mathcal R\) of odd ramified input-denominator primes,
\[
 D \sum_{p\in\mathcal R}(-v_p(\tau))\log p
 \le 2\log r+
 \frac12\sum_{p\in\mathcal R}(3|v_p(a)|+|v_p(b)|)\log p. \tag{4}
\]
The right-side coefficient penalty uses **only those primes**, not the full heights. The previous checkpoint's corresponding bound had coefficients \(2A+B\) instead of \((3A+B)/2\). The fixed factor \(2^8\) has no exterior effect. The improvement is uniform in the chosen late coefficients and includes arbitrary even \(t\).

At a real division place use \(|T-t_0|\le4\) and (1) to obtain
\[
 D\log\tau
 \le 2\log^+|g_j| +\log^+|d|^{-1}
                  +\tfrac12\log^+|e|^{-1}+O(1).
\]
Indeed \(2^8|d|^2|e|\tau^{2D}/(1+|d|g_j^2)^2\le4\); take logarithms, using \(|d|\le16\). This real penalty is also local, and it is smaller than the \(3h(a)+2h(b)\) bound of the submitted chart. If preferred, use \(\log^+|d|^{-1}\le h(a)+O(1)\) for \(a<0\), since \(1/|d|=(1+|a|)^2/(64|a|)\); similarly for \(e\).

Combining with the fixed CM real logarithm estimate of the parent and the high-precision false-comparison bound gives the following sufficient criterion. For some fixed coefficients \(a,b<0\) on every false tuple, suppose their actual odd ramification set captures a positive fixed fraction of the remaining denominator height (after the fixed-place and odd-depth charges), and the **local** penalty in (4) and the real penalty are \(O(1+H+U_B)\) with constants independent of \(D\). Then choose \(D\) with sufficient margin and use the finite deletion guard for the bounded-height remaining nonintegers. One can also use any stronger input-height lower bound described in section 4 of the high-precision note. No full global bound on the heights of late witnesses is necessary for this criterion.

For instance, on a set of primes where both rational-carrier points are formal, the choice \(a=-g_c/g_j\) has \(|v_p(a)|=|v_p(c)-v_p(j)|\), so the total local \(a\)-penalty on *any subset of those primes* is bounded by \(\log|c|+\log|j|\le2U_B\); this uses exact cancellation of entry depths. Similar coefficients from ratios of formal points have the same advantage. This observation does not force both points to be formal at all input-denominator primes, nor force the indicated quaternion to ramify there.

## 5. Remaining obstruction and review scope

The late-coefficient construction solves the *witness order* problem for coupled quaternion tests; it does not solve their *coverage* problem. If the chosen algebra is split, its trace predicate alone is vacuous. Rational functions of the input alone, even with fixed finite algebraic choices, cannot ensure coverage of arbitrary moving even-depth denominators by ramification, as shown in the [parity obstruction](../fixed_tag_sieve_20261207/even_depth_obstruction.md). A fixed late coefficient from an elliptic point can have large entry depth when the other point is not formal. No uniform positive fraction of the missing even-depth mass has been proved. Neither the global 16-variable definition nor a new quartic count is claimed.

The exact finite checker in this package audits (1)--(4) on rational local samples with genuine Hilbert-symbol ramification. The proofs above are the general arguments; the finite test does not establish global inherited arithmetic premises. The full repository CI remains outstanding.
