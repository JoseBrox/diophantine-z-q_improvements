# Comparison with a varying prime coefficient

For the quadratic points below, the [sign involution](sign.md) gives the needed inequality from rational-point Vojta alone, including the explicit version. The direct bounded-degree statement also suffices.

Here \(X=a/b\ne0\) is reduced, \(b>0\), \(X'=\sqrt\Lambda X\)
and \(\Lambda\) is the positive prime used in [the construction](three.md).
The prime is outside all fixed support. Use
\[
 R_0=\Lambda X^2,\quad V=h(X')=\tfrac12 h(R_0),\quad
 y=\tfrac12\log\Lambda,\quad H=h(F),\qquad
 G=8\kappa(R_0^2+t_0(A) R_0),\qquad q^2q' F=B_0+G .
\]
All additive constants in this note are independent of \(\Lambda\).
The letter \(m\) denotes the signed free label of the difference
point \(A\). The trace notation is that of [the canonical estimate](log3.md).
We consider only tuples surviving the contact exceptions, so the
[contact inequality](chart.md) applies with its error parameter
chosen sufficiently small, say \(10^{-5}\).

## Heights and the loss at a tie

We have \(y\le V\), \(G\ge8\kappa R_0^2\) over the reals and
\(h(G)\le H+O(1)\). Also
\[
 h(t_0)\le H+4V+O(1),\qquad
 1+m^2\ll 1+H+V .
\]
The first follows from \(t_0=G/(8\kappa R_0)-R_0\). The second
uses the [surface estimates](../../../docs/audits/compact_quartics_20261212/README.md)
on the rational carrier. In particular with \(f_p\) the denominator
depth of \(t_0\), the logarithmic radical of simultaneous elliptic
poles and the excess \(\sum_{f_p>2}(f_p-2)\log p\) are each
\(\le\eta(H+V)+O_\eta(1)\) for every fixed \(\eta>0\).
An odd pole of \(t_0\) outside fixed support requires simultaneous
poles because every individual abscissa pole has even depth.

Let \(D_1\) count primes of denominator depth **one** of \(F\),
and \(D_0\) primes dividing \(b\) at which \(F\) is integral.
All counts have weight \(\log p\) once per prime.
At good \(p\ne\Lambda\) put \(d=v_p(b)\), \(g_p\) the pole
depth of \(F\) (zero for integral values). For \(d>0\) a
loss \((4d-g_p)_+\) is possible only if \(f_p=2d\).
Call a tie clean if \(d=1\) and only one elliptic slot is polar.
Define the sum
\[
       J=\sum_{\rm clean}(1+\ell_p)\log p,\qquad
                        \ell_p=(4-g_p)_+ .
\]
Include in this sum only good primes other than \(\Lambda\).
At a clean tie the extra one pays both counts together, since
\(g_p=1\) and \(g_p=0\) are disjoint. At ties of depth \(d\ge2\)
the loss and counts together cost at most \(4d+1\le 5(f_p-2)\).
Simultaneous ties of depth one cost at most five times the
simultaneous radical. Away from ties a depth-one pole of \(F\)
requires an odd trace pole, and a pole of \(X\) forces
\(g_p\ge4d\). At the fixed primes the only unbounded losses can
come from trace ties. They are bounded by a fixed multiple of
the trace excess plus a constant, since \(\Lambda\) is a unit.
These are the same local arguments as in [the joint estimate](source.md).

At \(\Lambda\), if \(\Lambda\mid b\), the pole depth of
\(R_0\) is \(r=2v_\Lambda(b)-1\), odd. Away from a tie,
\(g_\Lambda\ge2r\), so neither count is charged. A tie requires
\(f_\Lambda=r\) odd. The loss plus counts at this prime is at
most \((2r+1)\log\Lambda\), covered by the simultaneous radical
and the trace excess. If \(\Lambda\nmid b\), \(R_0\) is integral
and any depth-one pole of \(F\) at \(\Lambda\) contributes its
full cost to the height **in addition** to the contribution
from \(R_0\). This follows by using the real positive part and
the finite pole depths in \(h(G)\), since \(g_\Lambda\) is also
the pole depth of \(G\).

Consequently, for \(\delta=10^{-4}\), taking the trace errors
sufficiently small,
\[
       H-D_1-D_0\ge4V-J-\delta(H+V)-O(1).                         \tag{1}
\]
The same bookkeeping without the height terms gives
\[
       D_1+D_0\le \log b_{\rm out}+2y+\delta(H+V)+O(1),
       \quad b_{\rm out}= b/\Lambda^{v_\Lambda(b)} .               \tag{2}
\]
Here the entire \(\Lambda\)-cost was allowed once, and each
other clean tie uses a distinct prime of \(b_{\rm out}\).

## The degree-two threefold estimate

Outside a fixed proper closed subset in the \((A,X')\) space,
\[
                        J\le 2V+y+\delta(H+V)+O(1).                \tag{3}
\]
Indeed use the five cancellation blowups of the
[threefold proof](../compact_six_line_43_dimension_three_20261211/README.md)
on \(S\times\mathbf P^1_{X'}\), with the fixed trace \(t_0\)
in the expression \((X')^4+t_0(X')^2\). At a clean tie,
\(s=1/X'\) and the unique polar parameter \(u_0\) have valuation
one. The blowup of \((s,u_0)\) pays one. The next four successive
blowups measure the cancellation in
\(1+(s/u_0)^2(u_0^2 t_0)\), clipped at four. The discrepancy
therefore pays at least \(1+\ell_p\). These identities hold at
every place over that prime in the quadratic field. Absolute
height normalization sums the resulting local weights to \(\log p\).
The prime \(\Lambda\) is already excluded. Global completions
and resolution add effective discrepancies. The base canonical
height is \(-2V+O(1)\) and the pulled-back product polarization
has height \(O(1+H+V)\). Apply the degree-two Vojta inequality
with empty boundary. Its discriminant term is at most
\(y+\log2\), giving (3).

Apply the [dominant component argument](log3.md) to this proper
exception projected back to \(S\times\mathbf P^1\). On discarding
the sparse set of primes there described, only finitely many
fixed carrier points need separate attention. For each of these
the trace is fixed. The clean ties lie in its fixed pole support
and \(J=O(1)\), so (3) still holds. No exceptional set in this
step is chosen after \(\Lambda\).

## The range left for counting

The ambient contact calculation and the receiver are independent
of \(\Lambda\). In particular \(\Lambda\) **stays in** the
comparison if it is a surviving contact prime and \(X\) is a unit.
It is added to the prepared set only in the construction of integer
witnesses.

Suppose \(X\ne m\). The usable simple-contact mass is at least
\((1-\delta)H-D_1-O(1)\). The primes dividing the numerator
cost at most \(\log |a|\). The denominator discard costs at
most \(D_0\), and the remaining unit comparisons cost at most
\(\tfrac12\log|a-mb|\) by the congruence modulo \(p^2\).
Consequently
\[
 (1-\delta)H-D_1-D_0
 \le \log|a|+\tfrac12h(X)+O(\log(2+H+V)).                          \tag{4}
\]
If \(\Lambda\nmid b\), then \(V=\max(y+\log|a|,\log b)\).
If \(\Lambda\mid b\), then \(V=\max(\log|a|,\log b-y)\)
and \(\log b_{\rm out}\le V-y\). Thus the first two terms on
the right of (4) are bounded respectively by
\(1.5V-y\) and \(1.5V+0.5y\). In both cases (2) and (4)
give \(H\le5V\) for large \(y\). Indeed before absorbing the
logarithmic error their combined right side is at most
\(4V+\delta V+O(\log(2+H+V))\) with coefficient
\(1-2\delta\) on the left.

Combine (1) and (4). In the first case this gives
\(J\ge2.49V+y\) for large \(y\), impossible by (3). In the
second case it gives
\[
 J\ge2.49V-0.5y,\qquad
 J\le\min(5(V-y),\,2.001V+y).
\]
Here \(J\le5\log b_{\rm out}\) directly, and the logarithmic
and constant costs in all the preceding estimates have been
absorbed using \(V\ge y\to\infty\). It follows that
\[
                 1.7y\le V\le3.1y,\qquad H\le5V .                \tag{5}
\]
This is the input to the [count of possible primes](count.md).
