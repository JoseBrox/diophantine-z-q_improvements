# An independent elliptic point pair requires six field coordinates in a quadratic surface chart

**Proposition.** Let $k$ be an algebraically closed field of characteristic zero. Let $V\subset\mathbb A^5_k$ be the common zero set of finitely many polynomials of total degree at most two. Assume $\dim V\le2$. No irreducible surface component of $V$ admits a dominant rational map to an abelian surface. This includes any product of two elliptic curves. The same conclusion holds after restricting a component to a dense open chart or adding affine coordinates fixed equal to zero to reach five.

Write each row as $F_i=q_i+\ell_i+a_i$, where $q_i$ is homogeneous quadratic, $\ell_i$ is linear and $a_i$ is constant. Allow $q_i=0$. Homogenize every row to degree two, using $q_i+X_0\ell_i+X_0^2a_i$. Let $B$ be the full projective base locus in $\mathbb P^5$. For a chosen surface component $S$ let $D$ be its reduced projective closure. There are two possibilities for $\dim B$.

## A surface base locus

Suppose $\dim B=2$. Three general members of the linear system spanned by the homogenized rows form a regular sequence. Indeed, at each of the three successive cuts one can avoid vanishing on every component of the preceding intersection of dimension greater than two. The result is a projective complete intersection $Y$ of type $(2,2,2)$, containing $D$ as a component. Adjunction and the Koszul resolution give

$$
\omega_Y\simeq\mathcal O_Y,\qquad H^0(Y,\mathcal O_Y)=k,\qquad H^1(Y,\mathcal O_Y)=0.
$$

These identities also hold for reducible and nonreduced complete intersections. For the cohomology, the Koszul terms before $\mathcal O_{\mathbb P^5}$ are $\mathcal O(-2)^3$, $\mathcal O(-4)^3$ and $\mathcal O(-6)$, with possible top cohomology contributing first in degree two on $Y$.

Suppose $D$ dominates an abelian surface $A$. Factor a projective resolution through the finite normalization $D^\nu\to D$. Take the resolution $M$ smooth so that the rational map to $A$ also extends to a morphism. Pulling back an invariant volume form on $A$ gives a nonzero regular two-form on $M$, since the dominant map is generically finite and separable. Write $\rho:M\to D^\nu$, $\eta:D^\nu\to D$ and $i:D\hookrightarrow Y$.

This form gives a nonzero section of $\omega_Y$ by the following three injections, with pushforwards to the indicated targets understood.

1. The birational trace $\rho_*\omega_M\hookrightarrow\omega_{D^\nu}$ identifies regular two-forms using the common function field. The resolution agrees with the normal surface at the generic points of its divisors and $\omega_{D^\nu}$ is reflexive.
2. Finite duality identifies $\eta_*\omega_{D^\nu}$ with $\mathcal Hom_D(\eta_*\mathcal O_{D^\nu},\omega_D)$. Evaluation at one is injective. It is the identity at the generic point, and the source is torsion free on the integral surface $D$.
3. Finite duality for $i$ identifies $i_*\omega_D$ with $\mathcal Hom_Y(\mathcal O_D,\omega_Y)$. Evaluation at one identifies this sheaf with the annihilator of the ideal of $D$ acting on $\omega_Y$. In both finite steps the formula for the canonical sheaf follows by taking degree $-2$ in the finite duality formula for the dualizing complex. [Stacks Project, Duality for Schemes, §48.11](https://stacks.math.columbia.edu/tag/0AWZ)

The image section is a nonzero constant under $\omega_Y\simeq\mathcal O_Y$. Its annihilator is zero. Step 3 therefore forces $Y=D$ scheme-theoretically, including at the generic point and along the boundary. With $Y$ now integral and $\omega_Y$ trivial, the image of step 2 is the conductor of the normalization. Locally, for a finite birational inclusion $R\subset R'$, every $R$-linear map $R'\to R$ is multiplication by its value at one inside the common fraction field. A unit in the conductor forces $R'=R$. Thus $Y$ is normal.

The global generator of $\omega_Y$ now pulls back to the regular two-form on $M$ up to a nonzero scalar. Its divisor on $M$ is effective and supported on exceptional curves. It computes the discrepancies of the normal Gorenstein surface $Y$. One can take $M$ to be a log resolution, so $Y$ has canonical singularities. Elkik's theorem gives rational singularities in characteristic zero. Consequently $\rho_*\mathcal O_M=\mathcal O_Y$ and $R^1\rho_*\mathcal O_M=0$. Leray and the Koszul calculation yield $h^1(M,\mathcal O_M)=0$. The morphism $M\to A$ induces a surjection $\operatorname{Alb}(M)\to A$, which gives $h^1(M,\mathcal O_M)\ge2$. This proves the contradiction. [R. Elkik, *Rationalité des singularités canoniques*, Invent. Math. 64 (1981), 1–6](https://doi.org/10.1007/BF01393930) · [J. Kollár and S. Mori, *Birational Geometry of Algebraic Varieties*, Theorem 5.22](https://www.cambridge.org/core/books/abs/birational-geometry-of-algebraic-varieties/singularities-of-the-minimal-model-program/12C833582BD42D6DFD60633A794D37C8)

## Excess dimension at infinity

Suppose $\dim B\ge3$. The affine dimension hypothesis puts every component of dimension at least three in the hyperplane $X_0=0$, which is $\mathbb P^4$. If all $q_i$ vanish identically the affine system is linear. Otherwise the boundary contains an irreducible hypersurface of $\mathbb P^4$ given by a common irreducible factor $g$ of the nonzero $q_i$. A zero leading form imposes no restriction on $g$. Its corresponding affine linear row is retained in each case below.

* If $\deg g=2$, all quadratic leading forms are scalar multiples of $g$. Subtract multiples of one row to reduce to one quadratic and affine linear equations. Their common locus is a quadric in an affine linear space, or that linear space itself. Every positive-dimensional component is rational over $k$. For an integral quadric one projects from a smooth point of its projective closure. A cone has such a point off the vertex, and the remaining reducible and double hyperplane cases have linear reduced components.
* If $\deg g=1$, make a linear coordinate change to $s=g$. At each fixed $s$ all the equations are affine linear in the other four coordinates. A vertical surface component lies in one such fibre, which is a single affine linear space if nonempty. Maximality of the component makes it equal to this fibre. A horizontal component has nonempty generic fibre over $k(s)$. Gaussian elimination identifies the entire generic fibre with an affine space over $k(s)$, hence there is a unique horizontal component and it is rational. For a surface its generic fibre is an affine line.

A rational surface cannot dominate $A$. A rational map from projective space to an abelian variety is constant on general lines, since any morphism from $\mathbb P^1$ to an abelian variety is constant. This finishes the proof.

## Application to the quartic count

Over the project's quadratic field $K$, the [three-label point-pair equations](../../computation/three_label_abscissa_20261206/README.md) use $s,t,F,G,h,d$ per pair. Write the nonzero elliptic coefficient as $D_E$. The equations imply $Fs^2+D_E F^2=Gt^2+D_E G^2=1$. On $F\ne G$, the ordered pair $U=(1/F,s/F)$, $V=(1/G,t/G)$ recovers the remaining coordinates uniquely by $h=F(s+t)/(G-F)$ and $d=hG$. The secant formulas give the converse on a dense open set. On $F=G$ one has $F\ne0$, $s=-t$, and $2D_E F=-2th-t^2$, forcing $t\ne0$ and determining $h,d$ from the one point. The entire affine chart therefore has dimension two and dominates $E\times E$.

Apply the proposition after base change to $\overline K$. An independent quadratic surface chart with the same dominant recovery takes at least six $K$-coordinates. Three separate copies of this type take at least eighteen $K$-coordinates, which the present basis represents by 36 rational coordinates.

This bound concerns separate charts typed over $K$ and assumes that the entire affine quadratic zero set of each chart has dimension at most two before open restrictions. Sharing variables across point pairs or receiver equations, working directly in rational coordinates, and representing a smaller arithmetic subset require separate arguments. A larger discarded affine component also falls outside the dimension hypothesis.
