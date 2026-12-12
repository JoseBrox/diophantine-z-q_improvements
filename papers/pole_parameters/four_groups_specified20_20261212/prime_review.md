# Independent review of the unequal-multiplier prime lemma

The Astra 6.3 carrier agent checked [the proof](prime.md) against [Sun v5](https://arxiv.org/abs/2610.20691v5), §§7–10 and Appendix A. The extension to unequal multipliers uses the proof of the published estimates cited below and of Sun's preprint. The two-position insertion step is a direct use of Proposition 10.2.

The review also covered the following primary sources.

- Tao–Ziegler, *Polynomial patterns in the primes*,
  [arXiv 1603.07817](https://arxiv.org/abs/1603.07817), §§3–4 and Appendix A.
- Frei–Tinková, [arXiv 2408.17441v3](https://arxiv.org/abs/2408.17441v3),
  Theorem 1.4 and (1.9)–(1.15).
- Browning–Loughran, [arXiv 1705.01999v2](https://arxiv.org/abs/1705.01999v2),
  (4.1) and Theorem 4.1.
- Browning–Heath-Brown, [arXiv 2003.09593v1](https://arxiv.org/abs/2003.09593v1),
  Lemmas 2.1 and 4.1.

The following details may help readers audit the adaptations.

1. For a fixed progression label (a,b), the affine cube uses linear forms
   with x-coefficient aV. Their linear parts are nonproportional because
   the x-coefficients agree, and the step coefficients distinguish vertices.
   The finite conductor divides aV. Equation (1.15), including all ordinary
   factors outside the conductor, gives exactly the desired conditional
   normalization because rad(aV)=rad(V). The conductor, coefficient bound
   and field are all fixed before invoking the uniformity in Theorem 1.4.
2. The mixed-label case is needed in the PET part of Tao–Ziegler. Their
   Definition 4.3 already assigns the majorants to individual nodes.
   The box-norm reduction depends on this assignment through domination
   and the polynomial-forms estimates of their Appendix A. Outside V,
   reduction of each prime argument by (aV)^{-1} restores coefficient 1
   on x with a changed constant. Positive-degree coefficients of shift
   differences are unchanged. The ordinary dense model of Corollary 3.9
   only needs one label at a time. Thus the proof admits these labels
   with the same two choices of majorant scale as in Sun.
3. On changing from V to the pair of strides KV, K^2V, the sum over
   each admissible pair has scale Nmax*T/(K^3 V^2). At the originally
   fixed modulus D0 the K^3 refinements cancel the corresponding
   denominator. Outside D0, a new unramified prime contributes exactly
   the usual factor (p/(p-1))^k(1-k/p+(k-1)/p^2) whenever the c's are
   distinct mod p. The product converges absolutely and stays positive.
   For a ray cutoff L the extra conditional density loss at each new
   prime is bounded by the k-th power of 1−4/(p−1). One can choose
   the cutoff after fixing all coefficients. The sieve tail discards
   all supplementary ray conditions before estimating.
4. The rank-five cone is isotropic over Q by Meyer. Browning–Loughran
   Theorem 4.1 requires nonempty residue subsets of nonzero vectors,
   modulus prime to twice the discriminant, and gradient bounded away
   from zero on the fixed smooth support. These hold here. Any inert
   residue subset that is empty has contribution zero directly.
5. The four shifted intersection components are each isomorphic to
   the affine plane via free coordinates (b,W), since d is determined
   by a nonzero linear coefficient. They need not be linear planes in
   ambient coordinates. Requiring the two polar functionals to vary
   on each component is enough to exclude common factors on every
   nonzero slice. Leading quartics are fixed nonzero multiples of R^2.
   After the lattice substitution the only possible new content primes
   divide t, and after dividing contents there are no common factors
   in Z[x,y,z] as required by Browning–Heath-Brown Lemma 2.1. In rank
   three their Lemma 4.1 does give determinant q^2 and the claimed
   exceptional lattice bound, for odd good primes.
6. In the 2-adic rays, a congruent to 1,5,9,13 modulo 16 and b congruent
   to 4 modulo 16 give norms 17,9,1,25 modulo 32. The two order
   valuations are 2 and either 4 or 5. At 3, Gaussian residues i and
   1+i lift both norm classes and avoid both order zeros. At 5, i and
   2 lift the two square classes. At larger odd primes the norm fiber
   has at least 6 points with at most 4 excluded.
7. For inserted primes, the original 9 mod 16 and 1+3i mod 7 rays
   give the exact dyadic valuations 2 and 6. The two-position dummy
   argument really is an instance of Sun Proposition 10.2. The original
   and fresh dyadic conditions are compatible with 64 in the index CRT.

Run python audit_local.py for the finite arithmetic samples. They check
all dyadic lifts modulo 128, the odd-prime fibers up to 251 and 100
unequal-multiplier cone counts. The infinite estimates rest on the
arguments and primary sources above.
