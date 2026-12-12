# Excluding a single orbit of odd simultaneous marks

Use the normalization parameter of a fixed rational curve
in the contact plane, and let
\[
  f=F/G,\qquad
  \mathcal D=\prod_{i,\sigma}(G+2\alpha_i x-\sigma F)
\]
where the second expression is evaluated in a rational frame, up
to a nonzero sixth power. The orders of both functions modulo two
are intrinsic. The same proof applies to \(1/f\), and replacing
\(\mathcal D\) by the product in the two ruling coordinates changes
it only by a rational square.

Consider the geometric points where **both** orders are odd. If
these points form a single transitive orbit of degree three or
any positive even degree, one can exclude this curve at a fresh
prime. An empty set of such points is already excluded at
\(\Lambda\). The construction can be performed simultaneously for
any fixed finite list of curves. All the polynomials, orbit sets,
shifts and incidence data are fixed before the new primes. The
condition on the cover graphs uses a separate fresh prime.

## 1. Available primes

Three types suffice. Always take q larger than the fixed lower
bounds and outside the support of bad models and incidences, and
different from every earlier prime.

1. Any prime \(q\equiv3\bmod8\) is allowed, with no restriction
   on \((7/q)\).
2. In \(q\equiv5\bmod8\) use the Frobenius class of 29 in the
   finite Galois field below.
3. In \(q\equiv7\bmod8\) use the Frobenius class of 31 in that field.

Let \(M\) contain \(\mathbf Q(\mu_8)=\mathbf Q(\sqrt2,i)\)
and be generated over it by the splitting fields of the torsion
\(E[32]\) and the preimages under \([32]\) of \([2]R_{\rm ell}\),
and the conjugate data for the other embedding of K. This finite
extension is Galois over the rationals. It is a 2-extension since
all of \(E[2]\) is rational over K, so the Galois image on the
32-torsion lies in the kernel of reduction modulo two. Adjoining
the preimages after the torsion gives a subgroup of the translation
group \(E[32]\). The same applies to the conjugate curve. This
field is unramified outside 2 and 7 by good reduction and the
finite étale maps at the other primes.

The following computations are reproduced by the accompanying
finite checker. The middle column lists the residue field and the
root of two where applicable.
\[
\begin{array}{c|c|c|c}
 q&\text{slot}&\# E&\operatorname{ord}(R_{\rm ell})\\ \hline
 29&\mathbf F_{29^2}&800&20\\
 31&\mathbf F_{31},\ \rho=8&32&8\\
 31&\mathbf F_{31},\ \rho=23&32&16
\end{array}
\]
In each slot \([2]R_{\rm ell}\) is not divisible by 32, since
its order is even and the 2-primary subgroup is killed by 32.
This is the absence of a fixed point on the preimage set under
the residue-field Frobenius. Use the square of the rational
Frobenius for the inert prime. At a split prime use both conjugate
preimage sets. The assertion is invariant under conjugacy. Thus
at types 2 and 3 the order of the reduction of \(R_{\rm ell}\)
is always divisible by four in every slot. Otherwise its double
would have odd order and would be divisible by 32.

## 2. Local consequence

Include q in \(\Theta_0\) with exponent one and impose
\[
      \nu_q(k_*)=\nu_q(\chi)=1,\qquad
                  (-10c/q)=-1 ,
\]
using \(\gamma\) a unit and \(\alpha,\beta\) integral there.
Here \(c\) is the positive integer in the correction
\(1+\Theta_0^2\operatorname{Nm}(E_c)+10c a^2\).
The character prescription on c is possible independently at
each such q by the Chinese remainder theorem. One may keep
\(c\equiv1\bmod12\), coprime to 35, and keep it 1 at primes
where the coefficient need not change. At the final prime
\(\Lambda\equiv1\bmod c\), reciprocity gives
\((c/\Lambda)=1\) since \(c\equiv1\bmod4\).

Work after the restrictions on the torsion class and odd label
n. At type 1, every odd multiple is nonformal by its nonsquare
abscissa, since \(\operatorname{Nm}(\theta)=-1\).
The additional inert prime argument in [Locks](../../../../../papers/conditional_few_variables/center35_20261212/locks.md)
applies verbatim to force \(\nu_q(AB)\) even. That argument did
not need \((7/q)=1\). Also \(\nu_q(t(C))\) is even since the
source is a norm from the unramified quadratic extension.

At types 2 and 3 an odd multiple plus any point of order dividing
two never reduces to a point of order dividing two, by the
order calculation. Hence every unscaled signed root is integral,
both \(S(C)\) and \(x(C)\) are units in every slot, and \(t(C)\)
is a unit. Put \(w=\nu_q(W)\), \(h=\min(0,2w)\). Each
\(\lambda\)-slot has order w and \(E_c\)-slot order \(2w\).
The three correction terms have orders \(0,2+4w,4w\).
The only possible minimal tie is between 1 and \(10c W^4\),
and cancellation is excluded by the prescribed character.
The order of the correction is \(2h\). All four projections
have order at least h. If \(e=\nu_q(B)-\nu_q(A)\) were odd,
writing \(s=\nu_q(A)\) we would have
\[
 t=\nu_q(\Phi)=\min(2s-|e|-1,2h-3)
                 < 2\min(h,s-|e|/4).
\]
The right side of the first comparison row has order t, while
the left side has order strictly larger than \(h+s-|e|/4>t\)
by the matrix inequality. This proves evenness of \(\nu_q(AB)\).
Here the second row has not been used. In particular it causes
no problem that 2 is square at the split primes.

Now \(f=W^2/(k_*\Lambda t(C))\) has odd order at q, and
\[
        \nu_q(AB)\equiv\nu_q(\chi)+\nu_q(\mathcal D)\pmod2
\]
forces odd order of \(\mathcal D\) as well. Choose q away from
the finite bad supports of all the maps and their divisor
incidences on the normalization. An odd valuation of f requires
reduction to a geometric mark of odd order and a parameter hit
of odd order. Distinct geometric marks have distinct reductions.
Thus the same geometric mark must have odd \(\mathcal D\)-order.
Because the argument is rational, the reduction is fixed by
Frobenius. It therefore suffices to realize a permutation
without fixed points on this orbit.

## 3. Realizing a derangement

Let L be the splitting field of the orbit, with group G. In degree
three, G is cyclic of order three or \(S_3\). A three-cycle
restricts trivially to the intersection of L with any Galois
2-extension. For \(G=S_3\) the only possible nontrivial such
intersection is the quadratic field of the discriminant.

First try type 1 with the rational Frobenius 3 modulo eight.
This works by Chebotarev in \(L\mathbf Q(\mu_8)\) unless the
discriminant field is \(\mathbf Q(i)\) or \(\mathbf Q(\sqrt2)\).
Indeed the third quadratic subfield \(\mathbf Q(\sqrt{-2})\)
is fixed by the class 3. In the first exceptional case use type 2
and in the second use type 3. The indicated class on M then
restricts trivially to the discriminant field. The desired pair
of automorphisms is compatible on the intersection \(M\cap L\),
so Chebotarev on \(ML\) realizes it at arbitrarily large primes.

For an even orbit let N be the kernel of
\[
 G\longrightarrow H=\operatorname{Gal}
           (L\cap\mathbf Q(\mu_8)/\mathbf Q).
\]
If N acts transitively, in the coset corresponding to 3 modulo
eight the average number of fixed points is one. Indeed for any
given point the fraction of this coset fixing it is the reciprocal
of the orbit size. The coset contains an element of 2-power order,
obtained by raising any lift to the odd part of its order, since
H has exponent at most two. This element fixes an even number of
points, by its cycle lengths. The average therefore forces a
derangement in the coset. Chebotarev gives type 1.

Otherwise the N-orbits form a nontrivial transitive H-set. The
abelian group H has the same stabilizer for all its blocks.
The two classes 3 and 5 generate \((\mathbf Z/8)^\times\);
one of them must move every block. In class 3 take type 1 and in
class 5 take type 2. Any lift acts without fixed points on the
original orbit, so there is no further compatibility condition
on the torsion field. Chebotarev again gives the required primes.
