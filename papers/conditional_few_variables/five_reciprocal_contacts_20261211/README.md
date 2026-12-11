# Five reciprocal contacts with exact squareclass support

**Conditional result.** Retain the hypotheses, elliptic comparison and BB receiver of the [signed eleven-coordinate construction](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/papers/conditional_few_variables/denominator_discard_degree_20261209/README.md). Under truncated Vojta for rational points on the fixed surface below, one can replace its contact scalar by the reciprocal of five split linear factors, with a completed eleven-variable unrestricted definition. On the canonical witnesses the physical BB scalar has squarefree part exactly \(7p_1\cdots p_5\), where \(p_1,\dots,p_5\) are the five contact primes. No information about the squareclass of \(1-e\) is asserted.

## 1. Contact product and height

Use the [signed source](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/computation/affine_contact_width_20261209/signed_anchor.md), \(H=h(M)\), \(a=M+16\). It gives \(h(a)=H+O(1)\), \(h(X)\le(100/97)H+O(1)\), \(m^2=O(H+1)\), and a uniform lower bound on \(H\) tending to infinity with the fixed integer anchor \(B\). Set
\[
 s=\left(\frac{2a}{1+a^2}\right)^2,\qquad
 x=s/2-z,\qquad y=s/2+z,\qquad
 c=\frac1{A(x)C(y)},
\]
where \(A\) is a fixed monic polynomial with two distinct integral roots and \(C\) has three. Take all roots at least 2, so no sum of one root from each family equals 0 or 1. All five positions in \(z\) are distinct away from finitely many values of \(s\). Both \(s\) and \(1-s=((1-a^2)/(1+a^2))^2\) are squares. The fixed degree-four morphism gives \(h(s)=4H+O(1)\). For \(a=P/Q\) reduced the denominator of \(s\) divides \((P^2+Q^2)^2\); hence its log radical is at most \(2H+O(1)\).

In \(\mathbb P^1_x\times\mathbb P^1_y\) take as boundary the five contact fibers, both infinity fibers, and the diagonals \(x+y=0,1\). Blow up all component crossings. At \((\infty,\infty)\) blow up the four-component meeting, then the common point of the two remaining strict diagonal transforms. Indeed, writing \(u=1/x\), \(v=1/y=ut\), the strict diagonal equations are \(1+t=rut\) for \(r=0,1\); they are transverse at \((u,t)=(0,-1)\). This yields a reduced boundary \(D\) of disjoint strict transforms, with no exceptional divisor in the boundary. All other centers are two-component crossings, since none of the five contact crossings lies on a diagonal.

The boundary has base class \((5,6)\), so \(2(K+D)-D\) has base class \((1,2)\). In total-transform exceptional classes, a blowup where \(b\) components pass through the center makes an exceptional coefficient \(2-b\) in \(2(K+D)-D\). The only nonzero contribution here is \(-2E_\infty\), from the first blowup at \((\infty,\infty)\). Truncated Vojta off its fixed proper exceptional set, and \(N(D)\le h_D+O(1)\) for the untruncated count at good primes, therefore give a lower bound for simple strict hits:
\[
 \sum_{v_p(D)=1}\log p
 \ \ge\ h(x)+2h(y)-2h_{E_\infty}-2\epsilon(h(x)+h(y))-O(1).
 \tag{1}
\]
Here the local counting inequality is \(1_{w=1}\ge 2\,1_{w>0}-w\) for integral nonnegative multiplicity \(w\). The ample error may be expressed as a small multiple of \(h(x)+h(y)\), by taking the ample class to be a sufficiently large pullback from the base minus a suitable positive exceptional combination. The actual affine points avoid its exceptional support.

On the affine chart \(h_{E_\infty}=F+O(1)\), where \(F=\sum_v\min(\log^+|x|_v,\log^+|y|_v)\), including the real place. Since \(F\le\min(h(x),h(y))\), (1) is at least
\[
 (1-4\epsilon)(h(x)+h(y)-F)-O(1)\ \ge\ (1-4\epsilon)h(s)-O(1).
\]
The last inequality follows from the all-place height triangle inequality for \(x+y=s\).

## 2. Turning simple hits into odd contact primes

Discard the primes of the reduced denominator of \(s\), at cost at most \(2H+O(1)\), and the fixed bad primes. The remaining simple strict hits give \(v_p(A(x)C(y))>0\) odd, as follows.

If \(x,y\) are integral and neither auxiliary diagonal is hit, the strict multiplicity at a simultaneous finite crossing is \(|i-j|\), with \(i,j\) the original two contact depths; if there is only one hit this is its depth. Thus a simple hit gives odd \(i+j\). At an integral diagonal-only hit the depth \(v_p(s-r)\) is even because \(s\) and \(1-s\) are squares. At an integral diagonal–contact crossing there is at most one finite contact family present at good primes. If its depth is \(i\) and the diagonal depth is the even integer \(d\), the strict multiplicity is \(|i-d|\), so a simple hit on **either** strict transform implies \(i\) is odd.

If a coordinate has a pole and \(s\) is integral, both coordinates have the same pole depth \(b>0\). Their strict infinity fibers are not hit. On the first exceptional chart the valuation of \(1+t-rut\) equals \(b+v_p(s-r)\); the second blowup subtracts \(b\), leaving the even depth \(v_p(s-r)\). Thus no simple diagonal hit remains there. A single pole or unequal pole depths entail a pole of \(s\), already discarded.

Consequently the log radical \(R\) of selected-good negative odd valuations of \(c\), here including all such comparison primes rather than only the prepared packet, satisfies
\[
 R\ge(2-16\epsilon)H-O(1).
\]
For \(\epsilon=.01\) the leading coefficient is \(1.84\), strictly greater than \(1.5(100/97)\). The retained receiver and denominator discard give \(R\le1.5h(X)+.5\log(1+|m|)+O(1)\) for false nonzero inputs. Large \(B\) therefore excludes them.

Add a rational polynomial vanishing on the affine Vojta exceptional image to the retained nonzero guard. Its exceptional image is proper because the projection is birational. Exclude the finitely many \(s\) for which an entire line \(x+y=s\) lies in the guard's zero set or the contact positions collide; the uniform large height of \(s\) does so. Each remaining line meets that guard's zero set only finitely, so this constraint is compatible with taking arbitrarily large positive \(z\) in completeness.

## 3. Exact support and compilation

For a fixed canonical integer input, fix the difference point and \(s\) before selecting primes. Translate \(z\) by any one of the five contact positions \(\theta_1\), and use
\[
 z=\theta_1+\frac{N}{(Dw)^2},\qquad
 p_i=N+D^2(\theta_1-\theta_i)w^2 .
\]
Choose \(D\) to clear the fixed rational coefficients and to provide the prescribed local depths. The first prime form is \(N\) itself, not an additional contact. The retained compatible finite-list packet, as in [Sun, Theorem 4.1](https://arxiv.org/html/2610.20691v2#S4), provides the five distinct primes outside the fixed support. None divides \(Dw\). Because the two \(x\)-factors give a positive total sign,
\[
 c=\frac{(Dw)^{10}}{p_1p_2p_3p_4p_5}.
\]
Thus only the selected primes have odd contact valuation, there \(-1\); \(c\) has dyadic squareclass one and can be made arbitrarily small at the prepared finite places and over the reals. The original ordered point lifts and gate yield a BB scalar \(e=7c/t_0^2\) with positive odd depth at selected primes, positive depth at 7, even negative valuations elsewhere, real value in \((0,1)\), and deep dyadic class seven. The original BB theorem gives both pole parameters. In particular \([e]=[7p_1\cdots p_5]\).

Use the same six point slopes, free \(y\) (instead of \(z\)), two pole parameters and finite-character selector with literal input \(X\). The contact substitution is rational in these base coordinates and introduces no coordinates. For the polynomial compilation, use the [bounded-prefix separator](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/1d4becd81628a1e3348c7d16cf0182f4f76f9a5e/computation/affine_contact_width_20261209/signed_anchor.md) with a positive polynomial envelope sized for the new cleared terminal radicand. The [triangular separation argument](../../finite_algebra/triangular_separation_20261113_v24.tex) with one terminal root still applies when that root vanishes: there is then only one geometric root choice over its point character. The extra exceptional guard only multiplies the whole guard: its zero locus gives no rational zero of the translated determinant by the positive spectral envelope. The exterior factor \(X\) retains the original zero-input convention. The rational normalization and the new guard change the degree; no old numerical degree bound or effective choice of the exceptional guard is claimed.
