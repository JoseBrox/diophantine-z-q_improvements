# A restriction on compressing elliptic carriers

12 December 2026. This concerns presentations over the geometric generic input field. It supplies a geometric cost bound for some kinds of carrier, with no assertion for all defining polynomials.

## A low-degree presentation lemma

Work over an algebraically closed field of characteristic zero. In affine N-space suppose there is a component of dimension m at least two of the common zero locus of c=N−m polynomials of degrees e_i. Suppose it maps dominantly to an m-dimensional abelian variety. Either of the following additional conditions suffices.

* The homogenized equations form a projective complete intersection of the expected dimension.
* The Jacobian of the given c equations has rank c generically on the indicated component.

Then
\[
                     \sum e_i \ge N+2.
\]
The first alternative permits generically nonreduced components. The second permits extraneous components of excess dimension at infinity. The statement also works for a dominant generically finite map to a smooth projective target admitting both a nonzero regular top form and a nonzero regular one-form.

Here is a proof. Write Z for the projective common zero scheme and Y for the indicated projective component with its reduced structure. Put \(a=\sum e_i-N-1\). A smooth resolution \(\pi:\widetilde Y\to Y\) has nonzero regular top forms and one-forms, by pulling back the forms on the target through a resolution of the rational map. A regular top form maps by trace to the dualizing sheaf of Y, nontrivially at its generic point. For an integral projective scheme of codimension c this sheaf is \(\mathcal Ext^c(\mathcal O_Y,\omega_{\mathbf P^N})\). This description of the top dualizing sheaf and the trace are the usual projective duality statements. The argument does not require Y to be smooth or Cohen–Macaulay at this stage.

Under the first assumption, the inclusion \(Y\to Z\) induces an injection of the dualizing sheaf of Y into \(\omega_Z=\mathcal O_Z(a)\). Indeed by finite duality it is the subsheaf annihilated by the ideal of Y in Z. The Koszul resolution gives \(H^0(Z,\mathcal O_Z(a))=0\) for a negative, and the constants for a zero. Thus in the remaining case a=0, the trace gives a nonzero constant, so the ideal sheaf vanishes. We obtain \(Z=Y\) and the canonical trace onto \(\omega_Y\) is surjective, since the nonzero constant is a local generator everywhere.

Under the second assumption, use the augmentation of the Koszul complex of the homogenized equations to \(\mathcal O_Y\). Dualizing the complex and taking cohomology sheaves in degree c gives a morphism
\[
 \mathcal Ext^c(\mathcal O_Y,\omega_{\mathbf P^N})
        \longrightarrow \mathcal O_Z(a)
        \longrightarrow \mathcal O_Y(a).
\]
The first map uses the derived dual of the augmentation. The final cohomology of the dual Koszul complex is exactly the indicated twist of \(\mathcal O_Z\), even without regularity. At the generic point of Y the equations are a regular sequence cutting out Y and the composition is an isomorphism. The trace now gives a nonzero global section of \(\mathcal O_Y(a)\). This excludes a negative and for a=0 gives a nonzero constant on Y. Its lift to \(\mathcal O_Z\) is therefore a unit near every point of Y. As the first map has image killed by the ideal of Y in Z, the schemes agree near Y. In particular Y is an open and closed component of Z. The connectedness theorem for intersections of c hypersurfaces in projective N-space with c less than N gives Z connected, including in the case of excess dimension. Equivalently apply Grothendieck connectedness to the punctured spectrum at the vertex of the affine cone. Thus \(Z=Y\), and again the canonical trace is surjective.

In both cases with a=0 the trace \(\pi_*\omega_{\widetilde Y}\to\omega_Y\) is injective by generic injectivity and torsion-freeness of the source. It is an isomorphism as just proved. By Grauert–Riemenschneider vanishing and proper duality this implies
\[
               \mathcal O_Y \simeq R\pi_*\mathcal O_{\widetilde Y}.
\]
In particular \(H^1(\widetilde Y,\mathcal O)=H^1(Y,\mathcal O)=0\), the latter vanishing by the Koszul resolution since m is at least two. This contradicts the nonzero regular one-form by Hodge symmetry. These standard characteristic-zero results may be applied over the complex numbers after choosing a finitely generated field of definition and an embedding. This proves the claimed bound.

## Consequences for one-slot carriers

At the geometric generic input, three independent elliptic point labels give a three-dimensional abelian variety in one geometric slot. A presentation as a generically reduced component of two cubics in five affine coordinates is impossible, since \(3+3=5+1\). The same holds for any two elliptic labels with three quadrics in five affine coordinates. Thus an attempt to reduce the usual three distinct three-coordinate quadratic elliptic blocks to eight coordinates in one slot must also change the splitting into one independent three-coordinate block and another five-coordinate block. The lemma applies to the latter after fixing the former generically, when the two remaining labels are still independent and the remaining equations meet the stated hypotheses.

For a cubic carrier with three independent labels in each of two slots, a presentation keeping two *independent* geometric charts must under the same hypotheses use at least six coordinates per slot, hence at least thirteen rational coordinates including the input. A prospective twelve-coordinate presentation could instead mix the slots through essential additional relations. In particular the lemma does not rule out five cubics in eleven affine coordinates with six independent elliptic labels. It does not impose an abelian target on quotients such as a simultaneous inversion quotient of two elliptic curves, and it does not exclude arguments which dispense with point labels altogether.
