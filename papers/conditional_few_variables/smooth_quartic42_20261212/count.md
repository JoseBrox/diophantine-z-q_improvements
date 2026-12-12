# A uniform count for the primes dividing the denominator

Use the prime scale \(\Lambda\), with \(X'=\sqrt\Lambda\,X\), \(X=a/b\ne0\) in lowest terms, \(b>0\). Put \(y=\tfrac12\log\Lambda\), \(V=h(X')\). In this section \(\Lambda\mid b\), so
\[
                 V=\max(\log|a|,\log b-y).
\]
We count prime scales, allowing arbitrary integer exponents of \(\Lambda\) in \(b\).

**Counting lemma.** Fix a constant \(C\ge1\). Suppose
\[
    1.7y\le V\le3.1y,\qquad h(t)\le 9V+C,
\]
where the nonzero rational trace parameter \(t\) ranges over at most \(C(1+\sqrt{\log(2M)})\) choices for \(M\le\Lambda\le2M\), independently of the particular prime in this interval. Suppose that a set \(D\) of ordinary primes \(p\ne\Lambda\) satisfies
\[
  v_p(b)=1,\qquad v_p(t)=-2,\qquad
  v_p(X'^2+t)\ge s_p-2,\qquad 0\le s_p\le4,\quad s_p\in\mathbf Z,
\]
and
\[
      \sum_{p\in D}(s_p+1)\log p \ge 2.49 V-0.5 y.                  \tag{1}
\]
Then the number of such prime scales in the interval is
\(\ll_C M^{0.97}\), with an effective constant. In the application \(s_p=(4-g_p)_+\) on the good depth-one ties, where \(g_p\) is the pole depth of \(F\), taken to be zero if \(F\) is integral. Indeed the formula for \(F\) at an ordinary prime is a constant integral term plus a unit times \(X'^2(X'^2+t)\), and \(v_p(X'^2)=-2\). The trace range bound follows from a fixed finite set of torsion translates and \(m=O(\sqrt{\log(2M)})\). The estimate \(h(t)\le H+4V+O(1)\) suffices when \(H\le5V\).

**Proof.** Write
\[
   b=\Lambda b_D b_f,\qquad b_D=\prod_{p\in D}p,\qquad
   Q=\prod_{p\in D}p^{s_p},\qquad
   d=\log b_D,\qquad \mu=\log Q.
\]
The congruences give
\[
        a^2\equiv c r \pmod Q,\qquad
        r=\Lambda b_f^2,\qquad c=-b_D^2 t.                        \tag{2}
\]
The rational \(c\) is a unit at every prime of \(Q\), so it defines a fixed invertible class given \(t,D,(s_p)\). The positive integer \(r\) determines the prime \(\Lambda\) by its squarefree part.

Fix these data and a unit interval \(\nu\le V<\nu+1\) with \(\nu\) integral. Put \(Y=\tfrac12\log M\), so \(Y\le y\le Y+\frac12\log2\). The box is
\[
        1\le |a|\le A=e^{\nu+1},\qquad 1\le r\le R=e^{2(\nu+1-d)}.
\]
Use \(\mu\le4d\) and (1) to obtain
\[
 \mu\ge2.49\nu-0.5Y-d-1,\qquad
 d\ge0.498\nu-0.1Y-0.2.
\]
Consequently \(\mu-\log R\ge0.988\nu-0.6Y-3.2>0\) for \(Y\ge 5\), since \(\nu\ge1.7Y-1\). Thus each positive \(u=|a|\) determines at most one \(r\) in the box.

Let \(N\) count distinct pairs \((u,r)\) in this box satisfying (2). Assume \(R\ge1\), as otherwise the box is empty. Each unordered pair of distinct solutions gives, after ordering by \(u_1>u_2\), a nonzero integer
\[
   n=u_1^2-u_2^2\equiv c(r_1-r_2)\pmod Q,\qquad 0<n\le A^2 .
\]
There are at most \(3R\) possible differences \(r_1-r_2\), each allowing at most \(1+A^2/Q\) integers \(n\). For any fixed \(n\), each choice of a positive divisor \(u_1-u_2\) determines \(u_1+u_2\), hence both \(u_i\) and then both \(r_i\). It follows that
\[
        \binom{N}{2}\le 3R(1+A^2/Q)\max_{n\le A^2}\tau(n).          \tag{3}
\]
This elementary difference-of-squares bound is uniform in \(c\) and \(Q\).

For the principal factor in (3),
\[
\begin{aligned}
 \log\sqrt{R\max(1,A^2/Q)}
 &\le\nu+1-d+\tfrac12\max(0,d-0.49\nu+0.5Y+3)\\
 &\le0.506\nu+0.3Y+2.6\\
 &\le1.8686Y+4 .
\end{aligned}
\]
Here \(d\ge0.498\nu-0.1Y-0.2\) makes the second argument of the maximum positive. The last bound uses \(\nu\le3.1(Y+\tfrac12\log2)\).

For explicit effectiveness one may use
\[
 \delta=10^{-4},\qquad
 C_\delta=\prod_{p^\delta<2}(1-p^{-\delta})^{-2},\qquad
 \tau(n)\le C_\delta n^\delta.
\]
Indeed \(j+1\le2^j\) and \(\sum_{j\ge0}(j+1)x^j=(1-x)^{-2}\). Thus the extra factor from the square root of the divisor bound in (3) is \(\le C_\delta^{1/2} e^{\delta(3.1Y+3)}\). For fixed \(t\), with reduced denominator \(T\), the number of choices of \(D,(s_p)\) is at most \(6^{\omega(T)}\le\tau(T)^3\). Since \(\log T\le27.9Y+C+10\), these choices contribute at most \(C_\delta^3 e^{3\delta(27.9Y+C+10)}\). The number of unit bins and trace choices contributes \(O_C((1+Y)^2)\). Altogether the prime count is bounded by
\[
    \ll_C (1+Y)^2\exp\{(1.8686+0.00031+0.00837)Y\}
    \ll_C \exp(1.94Y)= M^{0.97}.
\]
All constants are effective given \(C\). The finitely bounded range \(Y<5\) is covered by the trivial estimate. The same proof allows any effective fixed additive constant subtracted on the right of (1), by increasing the initial threshold and final bound.
