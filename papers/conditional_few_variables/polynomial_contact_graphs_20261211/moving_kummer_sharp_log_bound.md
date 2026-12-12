# Sharp logarithmic bounds for the split cubic Kummer pencil

Let \(k\) be algebraically closed of characteristic zero, and let \(A,B\in k[T]\) be separable cubics. Let \(Y\) be the smooth projective resolution described below of the Kummer double cover
\[
  w^2=A(x)B(y),
\]
on which the pencil \(F=x+y\) is a morphism to \(\mathbf P^1\). Suppose a family of curves has smooth geometrically integral generic fibre \(C\) and its total space maps dominantly to \(Y\). Write \(f=F|_C\) for the induced map and \(d=\deg(f)>0\). For any fixed finite value \(b\in k\), let
\[
 \Delta=(f^{-1}(b)+f^{-1}(\infty))_{\mathrm{red}}
\]
on the geometric generic fibre. Then
\[
 \boxed{\quad \deg(K_C+\Delta)\ \ge\ d+\sum_{Q\mid\infty}
            \left\lceil\frac{e_Q(f)}2\right\rceil
          \ \ge\ \frac32d .\quad}
\]
The bound does not require the fibre \(F=b\) to be smooth. It is sharp even when \(F=b\) is smooth. There is also a global divisor inequality for moving components in an abelian carrier product. It supplies a global logarithmic height lower bound, but not a bound for the truncated prime count.

## The finite and infinite fibres

Resolve first the ordinary double points of the double cover. The regular two-form on the Kummer surface is the descent of the product of the two elliptic differentials; it extends across these crepant resolutions. Its pullback remains regular and nonzero after resolving the pencil. This is the same two-form as in the [moving-family genus estimate](moving_family_genus_bound.md).

At a finite point where at most one coordinate is a branch value, \(F\) is smooth. If both are branch values \(a_0,b_0\), the completed local double cover, after absorbing square units, has equation \(w_0^2=uv\), where \(u=x-a_0,\ v=y-b_0\). In the resolution chart \(u=s,\ v=st^2\) one has
\[
 F-(a_0+b_0)=s(1+t^2).
\]
The two roots of \(1+t^2\) are distinct, and the other chart covers \(t=\infty\). The fibre is reduced with simple normal crossings, including at the crossings of its proper transform with the exceptional curve.

The polar support over \(x=\infty\) or \(y=\infty\) alone has multiplicity two on the proper transform of a branch line, and multiplicity one on an exceptional curve from a crossing with another branch line. Indeed, the local coordinate \(1/x\), or \(1/y\), has this divisor on the resolution of \(w_0^2=uv\), and the other affine coordinate does not affect its polar order. Over \((\infty,\infty)\), in the chart \(1/x=s,\ 1/y=st^2\),
\[
 F=\frac{1+t^{-2}}{s}.
\]
There are two base points, where \(s=0\) and \(1+t^{-2}=0\). At each put \(h=1+t^{-2}\) and blow up the ideal \((s,h)\). The charts \(h=sv\) and \(s=hv\) give \(F=v\) and \(F=1/v\). The new exceptional curves map isomorphically to the pencil base. In particular every finite fibre is smooth in these charts, and the polar divisor still has simple normal crossings with multiplicities at most two. The two charts of the ordinary double point resolution account for both original lines at infinity.

## The degree estimate

We may work over a curve in the parameter space. If the base has higher dimension, at a general point choose a curve in the base with a tangent direction that, together with the fibre tangent, still maps to rank two on \(Y\). Restricting to such a curve preserves the generic degrees and genus. Resolve the map from the resulting surface to \(Y\); this leaves the smooth generic curve unchanged. Pulling back the nonzero regular two-form on \(Y\) gives a nonzero regular two-form on the source by dominance and characteristic zero. Along the geometric generic curve its horizontal zero orders sum to \(\deg K_C\), by restricting the canonical bundle of the surface to a smooth fibre. In particular all these orders are nonnegative.

At a horizontal prime let local target parameters \(u,v\) have pullback orders \(i,j\ge0\), taking the unused parameter to have order at least zero when there is only one divisor. The wedge of their pullback differentials has order at least \(i+j-1\): in differentiating two powers of the same local uniformizer, the only term that could lower both orders vanishes in the wedge. The regular coefficient of the target two-form cannot reduce this bound. This uses parameters at the image point even for a contracted horizontal prime.

At a point above \(b\), the multiplicity \(e_Q(f)\) is the sum of orders along one or two local components of the reduced finite fibre. Thus the vanishing order is at least \(e_Q(f)-1\). Above \(\infty\), its multiplicity is a sum of the same orders with coefficients at most two, giving vanishing order at least \(\lceil e_Q(f)/2\rceil-1\). Adding the one point of reduced boundary at each such place proves the estimate, since the total multiplicity over either value is \(d\).

## A global bound over an abelian carrier

Let \(S\) be an abelian variety. Take a smooth projective model \(Z\) of an integral subvariety of \(S\times Y\) that dominates \(Y\), with maps \(q:Z\to S\), \(p:Z\to Y\) resolved. Continue writing \(f=F\circ p\). In place of one fixed finite value, let \(\mathcal B\) be any fixed finite set of distinct finite values, and let \(\Delta_Z\) be the reduced inverse image of \(\mathcal B\cup\{\infty\}\). Then \(Z\) has an effective canonical representative \(K_Z\) for which
\[
 K_Z+\Delta_Z\ \ge\ \sum_{b\in\mathcal B} f^*[b]+\tfrac12 f^*[\infty]
 \tag{1}
\]
as \(\mathbf Q\)-divisors.

To see this, write \(\eta\) for the regular Kummer two-form. At the generic point, the two Kummer cotangent directions extend to a basis of the cotangent space of \(Z\) by using invariant one-forms from \(S\): the joint map to the product is generically immersive, and invariant forms generate the abelian cotangent space. Choose a fixed set of such forms \(\alpha_1,\ldots,\alpha_{\dim Z-2}\) with
\[
 \omega=p^*\eta\wedge q^*\alpha_1\wedge\cdots\wedge q^*\alpha_{\dim Z-2}
\]
nonzero and put \(K_Z=\operatorname{div}(\omega)\). On every prime of \(Z\) above the specified fibres, the same local wedge calculation applies; wedging with additional regular one-forms cannot reduce the lower bound. Adding the reduced boundary therefore proves (1), including for primes contracted to crossings. The other primes contribute a nonnegative order of \(\omega\).

If the objects are defined over a number field, effectivity and functoriality give
\[
 h_{K_Z}+h_{\Delta_Z}\ \ge\ (|\mathcal B|+\tfrac12)h(f)-O(1)
\]
away from the support of the residual effective divisor in (1). There is no negative carrier height term. For use with logarithmic Vojta one can resolve the full reduced boundary and apply (1) on the new model with its full reduced inverse boundary. The bound by itself neither estimates that boundary's truncated counting function nor disposes of exceptional sets.

### Including two conjugate carrier axes

Suppose \(S\) is the restriction of scalars of an elliptic curve over a quadratic field, so over that field \(S=E_1\times E_2\). Write \(T_i\) for the divisor on which the coordinate in \(E_i\) is the identity, and let \(T=T_1+T_2\). Suppose the data and the geometrically integral \(Z\) are defined over the ground field, \(\dim Z=3\) or \(4\), and the image of \(q\) is not contained in the axes. Enlarge \(\Delta_Z\) to include the full reduced inverse image of \(T\). Then, for an effective representative of the canonical class as a \(\mathbf Q\)-divisor, (1) strengthens to
\[
 K_Z+\Delta_Z\ \ge\ \sum_{b\in\mathcal B} f^*[b]+\tfrac12 f^*[\infty]
       +\frac{\dim Z-2}{2}\,q^*T .
 \tag{2}
\]
The rightmost class is ample on the carrier before pullback.

For dimension three, the forms \(p^*\eta\wedge q^*\alpha_i\), with \(\alpha_i\) the invariant differential from factor \(i\), can be chosen conjugate. At least one is nonzero by the generic cotangent argument, hence both are nonzero. Near a point of \(T_i\), that one-form is a unit times \(dt_i\), with \(t_i\) a local equation of \(T_i\). When a prime in \(Z\) also lies above a prescribed fibre of \(F\), apply the wedge calculation to all the relevant local parameters together: the differential wedge loses at most one power of a local uniformizer, even when both trace and contact terms contribute. Thus \(\operatorname{div}(p^*\eta\wedge q^*\alpha_i)+\Delta_Z\) dominates the right side of (1) plus \(q^*T_i\). Take the average of these conjugate effective canonical divisors. For dimension four, wedge with both invariant forms and apply the same simultaneous calculation; the additional divisor is \(q^*T\). This estimate does not remove the need to pay for the added trace boundary in a truncated count.

## Equality in a moving family

Take
\[
 A(x)=(x^2-4)(x-3),\quad B(y)=y(y-1)(y-4),\quad
 x=z+z^{-1},\quad
 y=M_r(z)=\frac{(r^3-3r)z+3r^2-1}{z-r^3}.
\]
The determinant of \(M_r\) is \(-(r^2-1)^3\). A generic \(r\) gives
\[
 F(z)=\frac{(z-r)^3}{z(z-r^3)} .
\]
The four odd branch places of \(A(x)\) are \(0,\infty\), and the two roots of \(z^2-3z+1\), since \(x^2-4=(z-z^{-1})^2\). The other four are the inverse images under \(M_r\) of \(0,1,4,\infty\). They are generically disjoint from the first four: at \(r=2\) they are \(-11/2,-19,43/2,8\). The normalization of the contact double cover of the \(z\)-line therefore has genus three. The family sweeps the Kummer surface: \(x\) is nonconstant in \(z\), and \(y\) varies with \(r\) for a fixed \(z\).

Use \(b=0\). This is a smooth fibre on the Kummer surface because no root of \(A\) is the negative of a root of \(B\). On the \(z\)-line \(F=0\) has just the triple root \(z=r\), where the contact cover is generically unbranched (at \(r=2\), \(x=5/2,\ y=-5/2\)). Its poles \(0,\infty,r^3\) are simple and all are contact branch points. The pullback of \(F\) has degree six, and the reduced boundary has two points over \(0\) and three over \(\infty\). Hence \(\deg(K_C+\Delta)=4+2+3=9\).
