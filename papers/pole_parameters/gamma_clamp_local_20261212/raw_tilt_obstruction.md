# A norm-curve obstruction in the raw tilt image

The [six-prime counterexample](hasse_counterexamples.md) can also be made with the exact scalar transformation \(c=(u-1)^2/u\). This removes one possible explanation for the local-to-global failure of the norm receiver. It does not impose the full affine relation on \(u\) or construct a carrier-forced score \(W\).

Use the same six [Gaussian ray and separated-order primes](../frozen_one_pole_BB_descents_20261212/affine_packet_descent.md) as in the earlier counterexample, and put
\[
\begin{gathered}
 n=194608861506132882412816326313769820769
   =A^2-2B^2,\\
 A=131261697194717030129,\qquad B=92290368644110019544,\\
 r=8621715060440375053,\qquad a=n-r^2,\qquad D=nr^2,\\
 p=D-a^2=1162776232247038148837498975684629811059967420145739974360728521 .
\end{gathered}
\]
Here \(r\) and \(p\) are primes, and
\[
 u=n/r^2,\qquad c=a^2/D=(u-1)^2/u .
\]
The scalar is positive and less than one. It has depth \(-1\) at each of the six prescribed primes and square depths \(6,2\) at \(2,7\), respectively. The exterior prime \(r\equiv5\bmod8\) is inert in \(K=\mathbf Q(\sqrt2)\), with \(c\) square of depth \(-2\) by \((n/r)=1\). This last place is not in the tightened fourth-power preparation of the actual affine source.

## Local points and failure over \(\mathbf Q\)

The second descent of the [earlier certificate](hasse_counterexamples.md) applies with \(D\) in place of its squarefree coefficient \(n\), on
\[
 E:\quad y^2=x(x+2a^2)(x+2D).
\]
The norm-and-square genus-one curve is the Kummer \((1,2,2)\) cover. For the test tuple \((1,p,p)\), the prime \(p\) is square locally at \(2\) and at all odd primes dividing \(aD\): at a prime of \(n\) we have \(p\equiv-r^4\), at \(r\) we have \(p\equiv-n^2\), and at a prime of \(a\) we have \(p\equiv nr^2\equiv r^4\). The negative signs in the first two congruences are harmless because those primes are \(1\bmod4\). The same unramified and real tests apply, and at \(p\) take \(x=-2a^2+p/4\). Use \(rA+rB\sqrt2\) for the norm generator of \(D\). The only potentially nontrivial Cassels factor is at \(p\), and the tangent calculation in the earlier certificate gives
\[
       \left(\frac{rA+a}{p}\right)=-1.
\]
Thus no rational \(\gamma\) exists, for any score.

Nevertheless the full clamp can be made locally soluble with nonzero \(V=(W-1)^M/W^{M-1}\), for each fixed \(M\ge1\). At \(r\), take a rational local \(\gamma=\sqrt c\) of depth \(-1\), and choose \(V\) of positive depth, so \(U\) is close to \(V^2\) and the first square is near one. The norm-square equation is automatic for this rational local \(\gamma\). At the six selected primes prescribe the opposite slot polarities as before. At the other finitely many small places choose \(W\) close to one and use the local point of the norm-and-square curve: at \(2\) take \(\sqrt c\); at split primes use the simple zero of the norm test; at remaining inert primes the genus-one reduction is smooth because \(c,c-1\) are units (\(c-1=-p/D\) and \(p\) splits). Weak approximation on \(K\) imposes these finite conditions. At all larger unit primes the [local theorem](README.md) applies for arbitrary \(V\), and positive real slots give the real point.

Run `node papers/pole_parameters/gamma_clamp_local_20261212/check_raw_tilt.mjs` to verify the primality certificates, the norm identity, the valuations and the quadratic sign by exact arithmetic.

## Why this test does not transfer directly to the affine source

In the actual six-affine contact chart, put \(n_1=Yq_0q_{-a_0}\) and \(n_2=q_{a_0}q_{c_0}q_{-c_0}\), where \(a_0\) denotes the positive contact root. If the denominator preparation uses \(D_0=b d\), the actual tilt is
\[
       u=\frac{n_2}{d^2 n_1}
        =\frac{n_1n_2}{(d n_1)^2}.
\]
Thus the denominator variable \(r\) in the form \(u=n/r^2\) is \(d n_1\) and is \(1\bmod8\), unlike the exterior prime in the example. Write \(a=n_2-d^2n_1,\ D=d^2n,\ P=D-a^2,\ n=n_1n_2\). Suppose \(P\) is a positive prime distinct from the fixed and selected support; this is a provisional hypothesis, not a prime-supplier conclusion. It is \(1\bmod8\) on the dyadically prepared branch.

There is a simple arithmetic reason the preceding quadratic sign cannot be negative in this prime-complement regime. For a selected Gaussian prime of norm \(q\), the imaginary part is divisible by 16, so \((2/q)_4=1\) by Gauss's quartic supplement (see [Berndt and Evans, Theorem 3.17 and its consequence](https://mathweb.ucsd.edu/~revans/GaussJacobi1979.pdf)). For a positive norm generator \(q=A_q^2-2B_q^2\), quadratic reciprocity gives
\[
 \left(\frac{1+\sqrt2}{q}\right)
   =\left(\frac{A_q+B_q}{q}\right)\left(\frac{B_q}{q}\right)
   =\left(\frac{-1}{A_q+B_q}\right)
   =\left(\frac{-2}{A_q}\right).
\]
Here \((B_q/q)=1\) from \(q\equiv A_q^2\bmod B_q\), and the last equality follows from \(q\equiv17\bmod32\): for \(B_q\equiv0\bmod4\) the odd \(A_q\) is \(1,7\bmod8\), and for \(B_q\equiv2\bmod4\) it is \(3,5\bmod8\). The norm generators may be taken with \(B_q>0\). Also \(\zeta_8\) is square modulo \(q\) and \((1+\zeta_8)^2=\zeta_8(2+\sqrt2)\) for \(\sqrt2=\zeta_8+\zeta_8^{-1}\), so \((1+\sqrt2)/q\) has character \((\sqrt2/q)=(2/q)_4=1\). Hence \(A_q\equiv1\) or \(3\bmod8\). The rational part \(A\) of their product also has this property, since all \(B_q\) are even.

For the partner \((1,P,P)\), its putative Cassels contribution at \(P\) is \((dA\pm a)/P\), choosing a sign for which the argument is nonzero modulo \(P\). Both arguments are positive since \((dA)^2\ge D>a^2\). Moreover \(P\equiv-2(dB)^2\bmod (dA\pm a)\); a common prime of the latter argument and \(dB\) would divide \(P\), which is excluded by the sign choice. Reciprocity therefore identifies the symbol with \((-2/(dA\pm a))\). Since \(d\equiv1\bmod8\) and \(a\equiv0\bmod8\), this is \(+1\). This calculation concerns the contribution at \(P\); it does not assert local admissibility or evaluate the other factors of that partner.

The alternative partner \((-2,-2P,P)\) cannot help: it is the target class \((1,2,2)\) multiplied by the Kummer class of the rational two-torsion point \((-2a^2,0)\), whose tuple is \((-2,-P,2P)\). Its pairing with the target is identically trivial by alternation and the radical property of the Mordell–Weil image. These two observations are not a proof of rational realization; in particular they leave composite complements and other Selmer partners open.
