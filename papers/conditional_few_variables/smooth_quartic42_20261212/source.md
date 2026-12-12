# The joint odd-denominator and input-pole estimate

Use the [43-variable dimension-three source argument](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a78bc0925dc40ea09694dff03778d8dd17f74a30/papers/conditional_few_variables/compact_six_line_43_dimension_three_20261211/README.md)
with the same dimension-three and surface Vojta inputs.
Let \(S=\operatorname{Res}_{K/\mathbb Q}E\) and on the cyclic subgroup
and its torsion translates use the [chosen constants](README.md)
\[
 \kappa=(qq')^2,\quad t_\lambda=\operatorname{Tr}(\lambda x(A)),\quad
 G=8\kappa\big(X^4+T X^2(t_\lambda/\kappa+6)\big),\quad
 F=(B+G)/(q^2q').
\]
Here \(X\ne0\), and the positive square \(T\) is already fixed. All
height constants may depend on it. Relative to the parent the
effective trace weight in the cancellation term is \(T\lambda/\kappa\).
The square factor preserves both the asymmetric Kummer condition
and the leading squareclasses. The constant shift is now \(6T\).
The source remains positive since \(6+t_\lambda/\kappa>0\). The
trace estimates are unchanged up to bounded height errors under
fixed nonzero scaling and translation. At the two inert primes use
the local argument in the main proof. All other new coefficient
primes belong to the fixed support. This proof uses \(G\) only
for the source function, and \(U\) only for the input height.

For \(H=h(F)\) and \(U=h(X)\), put
\[
 D_{\rm odd}=\sum_{\substack{v_p(F)<0\\v_p(F)\ {\rm odd}}}\log p,\qquad
 D_0=\sum_{\substack{v_p(X)<0\\v_p(F)\ge0}}\log p.
\]
Then for every \(\epsilon>0\), uniformly in \(B\),
\[
 \boxed{\quad H-D_{\rm odd}-D_0\ge
             2U-\epsilon(H+U)-O_\epsilon(1).\quad}               \tag{1}
\]
Moreover \(D_{\rm odd}+D_0\le 2U+\epsilon(H+U)+O_\epsilon(1)\).
Together these bounds give a strict height margin against a further
cost \(\tfrac32 U+O(\log(2+H))\), even after subtracting a sufficiently
small fixed multiple of \(H\) from the left.

Here is the proof. The parent gives \(H\ge\log B-O(1)\),
\(h(t_\lambda)\le H+4U+O(1)\), and a fixed ample height on \(S\)
is \(O(H+U+1)\). Outside fixed primes write
\(d=(-v_p(X))_+\), \(f=(-v_p(t_\lambda))_+\),
\(g=(-v_p(G))_+=(-v_p(F))_+\), and
\(\mathcal L_p=(4d-g)_+\). At \(d>0\) a loss requires
\(f=2d\). At every prime with no such tie, an odd value of \(g\)
requires an odd value of \(f\), since the candidate pole depths
are \(4d\) at an input pole and \(f-2v_p(X)\) at a trace pole.
For integral input only the latter can give a pole.
An odd trace pole requires simultaneous polar slots because each
individual negative abscissa valuation is even, outside fixed primes.
The retained surface estimate makes this total radical
\(\le\eta(H+U)+O_\eta(1)\) with arbitrarily small \(\eta>0\).
Fixed primes cost only a constant for the two radicals.
For height loss use the parent's fixed-place estimate as before,
since any unbounded such loss forces an unbounded trace pole
at a tie. The same parent excess and simultaneous-pole estimates
pay for ties of depth \(d\ge2\) and ties at simultaneous poles:
in the first case \(4d\le4(f-2)\), and in the remaining
simultaneous case \(4d=4\).

At a clean tie the crucial combined charge is
\[
 \mathcal L_p+\mathbf1_{g\ {\rm odd}}+\mathbf1_{g=0}
             \le \mathcal L_p+d.                                \tag{2}
\]
The two indicators are disjoint, and the first blowup already
pays \(d\log p\). Indeed the parent's blowup of
\((1/X,u_0)\), followed by four cancellation blowups, gives
the bound
\[
  \sum_{\rm clean\ ties}(d+\mathcal L_p)\log p
            \le 2U+\eta(H+U)+O_\eta(1)
\]
off its proper source exception. This uses exactly its canonical
class calculation and no additional boundary.
Writing \(\mathcal L=\sum_p\mathcal L_p\log p\), including the
corresponding fixed-place losses for \(G\), gives
\[
 \mathcal L+D_{\rm odd}+D_0
    \le2U+\epsilon(H+U)+O_\epsilon(1).
\]
Since \(G\ge8X^4\) at the real place and \(h(G)\le H+O(1)\),
we have \(H\ge4U-\mathcal L-O(1)\). These inequalities prove both
claims off the source exception.

On source components whose projection is not dominant, the parent
reduces to finitely many fixed carrier points by Mordell–Lang.
For each such point \(G\) is a fixed quartic in \(X\), so
\(H\ge4U-O(1)\). Odd \(F\) poles and \(F\)-integral input poles
can occur only in fixed support. The same reduction applies to the
lower-dimensional loci from normalization, geometric components or
birational modifications. On a dominant component the parent
argument by simplicity, the Iitaka fibration, surface Vojta and
the characterization of abelian varieties reduces the only remaining
case to a translated étale isogeny. By the same asymmetric
\(\ell\)-adic Kummer choice, the polar divisors on the abelian
surface upstairs satisfy \(D_G\ge4D_X\).

On the simultaneous resolution let
\(\mathcal E=\pi^*D_G-G^*\infty\), where \(G^*\infty\) refers
to the resolved map and \(D_G\) to the polar divisor downstairs.
The parent's surface argument gives
\(h_{\mathcal E}\le\eta(H+U)+O_\eta(1)\) and
\(H\ge 4U-\eta(H+U)-O_\eta(1)\). At a good prime with \(d>0\)
the local multiplicity of \(\mathcal E\) is at least
\((4d-g)_+\): indeed \(\pi^*D_G\ge4\pi^*D_X\ge4X^*\infty\),
and \(\mathcal E\) is effective. If \(g=0\) this pays the input
pole. If \(g\) is odd at a tie, then \(g\le4d-1\), so it pays
the odd denominator prime as well. The indicators remain disjoint.
Every other odd denominator prime is covered by the simultaneous
trace-pole radical or the fixed support. Thus this case gives
\(D_{\rm odd}+D_0\le\epsilon(H+U)+O_\epsilon(1)\). This finishes
the treatment of all source exceptions with constants independent
of the final choice of \(B\).

For example choose the errors in each proved estimate at most
\(0.01(H+U)+O(1)\). If \(H\le5U\), (1) gives at least \(1.94U-O(1)\).
If \(H>5U\), the second inequality gives at least
\(H-2U-0.01(H+U)-O(1)\). Both have a strictly positive margin
proportional to \(H\) even after subtracting
\(1.5U+0.01H+O(\log(2+H))\).
