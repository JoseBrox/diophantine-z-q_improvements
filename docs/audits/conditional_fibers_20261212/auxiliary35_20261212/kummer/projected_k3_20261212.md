# A four-coordinate relative cubic presentation of the aligned BB surface

12 December 2026. A local and relative result. Degrees in this note
are over the field of parameters. The total degree after inserting the contact variables remains a separate constraint.

Consider the projective surface over a characteristic-zero field
with fixed parameters $R\ne0,\pm1$ and $D$
\[
 h^2=x^2+Rw^2=y^2+Rk^2,\qquad x^2=Rk^2+Dl^2.                 \tag{1}
\]
This is the aligned surface of the [sign-quotient note](../../../../../papers/conditional_few_variables/bb_curve_images_20261212/sign_quotients.md). The
complementary equality $y^2=Rw^2+Dl^2$ follows by subtraction.
We give an affine open with four coordinates and two cubic equations.
The construction projects from the rational point
$[(1+R)/2:(1-R)/2:0:1:0:0]$ of the first quadric in coordinates
$[h:x:y:w:k:l]$, outside the surface itself.

Define the linear forms $\alpha=h+x-w,\ \beta=h-x-Rw$. On the
open $L=\beta+R\alpha\ne0$ take $L=1$ as affine normalization.
The first quadric gives $w=-\alpha\beta$, hence
\[
  \beta=1-R\alpha,\qquad h+x=R\alpha^2,\qquad h-x=\beta^2.
\]
Conversely these formulas and $w=-\alpha\beta$ give the first
quadric and the normalization.

In the four rational entries $\alpha,y,k,l$ put
\[
 A=\frac{4(y^2+Rk^2)}{(1+R)^2},\qquad
 B=\frac{4(Rk^2+Dl^2)}{(1-R)^2},\qquad c=\frac{1-R^2}{8}.
\]
Let $F,G$ be the expanded univariate polynomials
\[
 P=\left(R\alpha^2+\frac{1-2R\alpha}{1+R}\right)^2,\quad
 Q=\left(R\alpha^2-\frac{1-2R\alpha}{1-R}\right)^2,\quad
 F=P-Q,\quad G=P+c\alpha F .
\]
Both $F$ and $G$ have degree at most three. In fact the quartic
coefficients of $P,Q$ are $R^2$, and the cubic coefficient of $F$
is $-8R^2/(1-R^2)$. The equations are
\[
             A-B=F,\qquad A+c\alpha(A-B)=G.                     \tag{2}
\]
The two residuals are related to $A-P,B-Q$ by a matrix of
determinant one. In particular (2) recovers them in all cases,
including $\alpha=0$ and $\beta=0$. From the formulas for $h,x$
one gets $P=4h^2/(1+R)^2,\ Q=4x^2/(1-R)^2$. This proves both
directions of the chart.

## Arithmetic

At a rational prime of odd $v(R)$, any solution forces $v(D)$
even or infinite. Indeed $v(h)=v(x)=v(y)$ by the first pair of
equalities and parity, with the $R$-weighted squares strictly
deeper. These orders are finite since $h=0$ would force
$x=y=w=k=0$, contrary to $L=1$. Thus
$2v(x)=v(D)+2v(l)$ by the last equality. In particular $D=0$
actually cannot occur at such a prime. For $D=T^2-R$ this implies
$2v(T)<v(R)$.

For the converse in this application assume $T\ne0$, $D=T^2-R$,
and $e=R/T^2$ meeting the same hypotheses as the aligned BB pole:
$0<e<1$, square reduced denominator, $v_2(e)\ge3$, and squarefree
part 7 modulo eight. Then $R$ is positive nonsquare. The aligned
proof gives a point of (1) with $w\ne0$, including when $D$ is
square. Explicitly, in the latter case use $h=y=T$, $x=\sqrt D$,
$w=l=1$, $k=0$. In the nonsquare case the prepared construction
in the sign-quotient note uses $w=1$. Since
$L=(1+R)h+(R-1)x-2Rw$, at least one sign of $w$ has $L\ne0$.
This provides the chart for (2) without a density hypothesis.

No count claim in sextic or quartic total degree is made. For example
for a moving $D=T^2-R$, the cubic $\alpha D l^2$ alone exceeds
degree three. The new presentation only removes a relative coordinate.
