# A third terminal and its four conics

**13 December 2026.** The aligned Bhargava–Burungale classes give a seven-variable terminal with three diagonal quadrics. Its zero section has different incidences from the two [earlier tests](curve.md). The same proposed saving to six witnesses still fails, even with arbitrary coefficients in the linear row over the contact curve. This proof uses the second intersection of a pair of conics to recover their partners and a derivative of the moving hyperplane to determine its coefficients.

## 1. The arithmetic test

Let \(A,B\) be nonzero rational values, \(\zeta=AB,\ r=A/B\), and use a quadratic score \(\mathscr H\). Take seven variables \(U,V,W,p,p',q,q'\), with
\[
  Bp'=Ap,\quad Bq'=Aq,\quad
  U^2-V^2=pp',\quad U^2-W^2=qq',\quad
  \mathscr H=V^2+W^2-U^2.                                      \tag{1}
\]
Every row is quadratic in the complete coordinate list when A and B are affine. At an odd prime of odd order of \(\zeta\), the first four rows give equal orders of \(U,V,W\) by parity, including the case when all three vanish. In the finite case the three squares have the same leading residue. Thus \(\mathscr H/U^2\equiv1\) at this prime and the score is a nonzero local square.

Conversely, suppose \(\mathscr H\ne0\) and there are rational \(s,t\) with
\[
 (s^2+\zeta)(t^2+\zeta)\in\mathbf Q^{\times2},\qquad
 [(s^2-\zeta)(t^2-\zeta)]=[\mathscr H].
\]
The brackets are rational squareclasses. The [aligned class calculation](../../../../../papers/pole_parameters/aligned_bb_pole_20261210/README.md) supplies these on the prepared data of [Center 35 §4](../../../../../papers/conditional_few_variables/center35_20261212/README.md#4-every-integer-is-represented). Indeed for nontrivial squarefree representative of the score the two BB points there have the same plus class by the calculation of the second Kummer vector. Rescaling the abscissa square factor from the squarefree representative of \(\zeta\) to \(\zeta\) scales both BB parameters by the same rational and preserves the asserted classes. For a square score use \(s=t=0\).

Choose \(U_0^2=(s^2+\zeta)(t^2+\zeta)\), put
\[
 V_0=\zeta-st,\quad W_0=\zeta+st,\quad
 p_0=B(s+t),\quad q_0=B(s-t).
\]
Then \(U_0^2-V_0^2=r p_0^2,\ U_0^2-W_0^2=r q_0^2\), and \(V_0^2+W_0^2-U_0^2=(s^2-\zeta)(t^2-\zeta)\). Scale all five by a rational square root of the quotient \(\mathscr H/((s^2-\zeta)(t^2-\zeta))\), and supply the two copies. For zero score take all witnesses zero. This change of terminal leaves the total at 35 in the centered construction.

## 2. A restriction on six homogeneous witnesses

Use the notation of [the contact-curve argument](curve.md). Let \(k\) be algebraically closed of characteristic zero, \(K=k(B_0)\) the function field of a smooth projective integral curve and \(r\in K^\times\) nonsquare. Three fixed quadrics on \(\mathbf P^5_k\) cannot have a hyperplane section over K projectively linearly isomorphic over K to
\[
          V^2=r q^2,\qquad W^2=r p^2,\qquad U^2=V^2+W^2 .          \tag{2}
\]
These equations are exactly the zero-score section of (1) after eliminating the two copies. It suffices to ask for equality of geometric zero sets. This does not address inhomogeneous charts or quadrics with coefficients variable on the zero-score fiber.

Suppose otherwise. There is no K-point of (2), so there is no common point of the section family over k. Over \(K(a)\), \(a^2=r\), the four conics have the indicated signs of \(V/(a q),W/(a p)\), interpreted via the linear equations:
\[
    C_+=(+,+),\quad C_-=(-,-),\quad
    D_+=(+,-),\quad D_-=(-,+).
\]
The two C's are disjoint, as are the two D's. Each C meets each D in exactly two distinct points. For equal subscripts these have \(W=p=0,\ U=\pm V\); for opposite subscripts \(V=q=0,\ U=\pm W\). There are no triple points. The conics span the whole hyperplane, as follows also by taking the span of their four planes.

The argument of [§§2–3 of the contact-curve proof](curve.md#2-intersections-of-the-two-conic-families) through the construction of the bidegree \((2,2)\) system applies here. For clarity, at independent general parameters a fixed conic cuts the other hyperplane in two conjugate points avoiding the nodes. If these meet the same kind of conic as the fixed one, the intersection of two such general conics is a unique point, symmetric in their parameters. The resulting map on the symmetric square of the double cover specializes at a general pair exchanged by the involution and gives a K-point, impossible. Thus at independent parameters a C meets each D once and misses the other C, with the analogous statement for D. This uses independent parameters only.

Consequently both families sweep the same surface. Distinct general members of one family are disjoint, so the pairs of distinct members that do intersect have dimension at most one. A general surface point lies on only one conic of each kind. Intersection gives a birational map from the product of the two curves of distinct conics, and fixing a general conic identifies the other parameter curve birationally with it. Both parameter curves are projective lines. After clearing and canceling common factors, the six coordinates of the map are sections of bidegree \((2,2)\), since they parametrize a conic birationally on each general fiber. They are independent since the hyperplanes vary and their conics span them. Denote their span by \(\mathcal E\).

## 3. Recovering the partners

The pullback of a general hyperplane of our family is exactly the product of two distinct horizontal and two distinct vertical factors. They already exhaust the bidegree. There are no base points, since any fixed point of the parameter product misses all four fibers at a general parameter. The resulting morphism is an embedding on each general horizontal or vertical fiber.

Take a general section. Its four grid intersections give four distinct image points since there are no triple points. Each horizontal and vertical pair has one more image point in common. This second point has exactly two preimages on the product, one on each of the two fibers. Indeed every preimage must be on the union of the four fibers, and the two embeddings have just one common point in their domains. The first intersection has just one preimage.

Thus on a fixed general horizontal fiber there are precisely two points whose images have a second preimage, and the vertical coordinates of those second preimages specify the two vertical fibers of the section. These data are intrinsic to the fixed morphism. The same holds with the roles reversed. In particular any one of the four fibers determines the other three, even if the original parameter curve covers the curve of sections with degree greater than one.

The other horizontal fiber is therefore a rational involution of the horizontal parameter line. In fact the correspondence of partners is algebraic and generically single-valued, and the characteristic is zero. Likewise on the vertical line. Choose parameters \(s,t\) so the involutions are negation. On the quotient lines a general horizontal pair determines a unique vertical pair and conversely. This gives a fractional linear function \(v=\varphi(u)\) over k, with the sections of our family represented up to scale by
\[
                       (s^2-u)(t^2-v).
\]
Here \(u,v\in K\) vary nontrivially. On extending to \(K(a)\) let \(s_0^2=u,\ t_0^2=v\) be the parameters of \(C_+,D_+\), with the negative roots giving \(C_-,D_-\). These square roots are exchanged with their negatives by the involution.

## 4. A derivative determines the relation of the two parameters

Work in \(x=s/s_0,\ y=t/t_0\) for the chosen general section. Lift the five coordinates \(U,V,W,p,q\) linearly from the hyperplane to the ambient space. At the four intersections of \(x=\pm1,\ y=\pm1\), change the signs of \(V,q\) and of \(W,p\) in pairs if needed, so that \(U=V\) on the two equal-sign intersections and \(U=W\) on the other two. This is possible since the two equal-sign intersections are conjugate, as are the other two. The four images are linearly independent as vectors up to scaling. The unique linear form up to multiples vanishing on them inside the hyperplane is \(U-V-W\).

On \(x=1\), with \(l=y+1,\ m=y-1\), the restriction is
\[
       U=h l^2+k_1 m^2+c lm,\quad
       V=h l^2+c lm,\quad W=k_1 m^2+c lm,\qquad
       c^2=2h k_1.                                              \tag{3}
\]
Indeed the values at \(y=\pm1\) fix the pure-square terms with \(h k_1\ne0\). Comparing the two odd coefficients of \(U^2-V^2-W^2\) makes the three mixed coefficients equal, and the remaining coefficient gives the identity. Use the same convention on \(x=-1\) with \(y\) replaced by \(-y\), and on \(y=\pm1\) with the other coordinate given the corresponding sign. In each case the pure-square coefficients are the values of U at the adjacent equal-sign and opposite-sign intersections divided by four.

Differentiate the family of sections with respect to \(u\) at fixed \(s,t\). This gives an element of \(\mathcal E\otimes K\), since the coefficient vectors of the family lie in a fixed linear subspace. Its value
\[
                -(t^2-v)-\varphi'(u)(s^2-u)
\]
vanishes at all four intersections and does not vanish identically on the union. Its restriction is therefore a single nonzero multiple of \(U-V-W\). On the two horizontal fibers it is \(-v(y^2-1)\) and on the two vertical fibers it is \(-u\varphi'(u)(x^2-1)\). Hence the two horizontal mixed coefficients coincide, as do the two vertical ones, and their vertical to horizontal ratio is \(u\varphi'(u)/v\).

Let the four U values divided by four be \(h_+,h_-\) at the equal-sign intersections and \(k_+,k_-\) at the other two, indexed by horizontal sign. The mixed-coefficient identities imply
\[
      h_+ k_+=h_- k_-,\qquad h_+ k_-=h_- k_+ .
\]
Thus \(k_-/k_+=\pm1\), and \((u\varphi'/v)^2=k_-/k_+\). A nonconstant rational function with constant logarithmic derivative \(u\varphi'/\varphi\) is a constant times an integral power of u, by its zeros and poles. Since \(\varphi\) is fractional linear, this exponent is \(1\) or \(-1\). After scaling t and inverting it if necessary, the family is \((s^2-u)(t^2-u)\). In these new coordinates repeat the derivative calculation, now with ratio 1. All four mixed coefficients are the same \(c\), both \(h\)'s agree and both \(k_1\)'s agree. We choose the sign of t so that \(t_0=s_0\).

## 5. The contradiction

The full family gives the independent directions \(1,s^2+t^2,s^2t^2\) in \(\mathcal E\). The restrictions of (3) on the four fibers interpolate to
\[
 V=(h+c)(x^2+y^2)-2c+2hxy,\qquad
 W=(k_1+c)(x^2+y^2)-2c-2k_1xy .
\]
An interpolant of this bidegree belongs to the extended linear system since any two differ by a multiple of the hyperplane. This supplies \(st\) as a fourth direction. Likewise \(a q,a p\) interpolate to
\[
 \begin{aligned}
 &(h+c)(xy^2+x^2y)+(h-c)(x+y),\\
 &(k_1+c)(xy^2-x^2y)+(k_1-c)(x-y).
 \end{aligned}
\]
These last two are in disjoint two-dimensional spaces in the \(s,t\) coordinates, symmetric and antisymmetric respectively, both disjoint from the preceding four directions in the direct sum of the monomial spaces. Each can therefore supply just one direction over k. In particular
\[
           [h+c:u(h-c)],\qquad [k_1+c:u(k_1-c)]
\]
must be constant projective points. Thus \(h/c\) has the form \((u+\lambda)/(u-\lambda)\) for constant \(\lambda\), or is \(-1\) if the first entry vanishes. The same holds for \(k_1/c\). Their product tends to \(1\) or \(-1\) at infinity, contradicting \(h k_1/c^2=1/2\). This proves the restriction for arbitrary contact-curve hyperplanes.

The [exact check](check_pythagorean.py) verifies the arithmetic identities, the intersection ranks, the derivative and interpolation formulas and the last dimension calculation. The surface and family arguments are lead work with independent review pending. Run from the parent directory.

```sh
python -B quadratic_pencil/check_pythagorean.py | diff -u quadratic_pencil/pythagorean.json -
```
