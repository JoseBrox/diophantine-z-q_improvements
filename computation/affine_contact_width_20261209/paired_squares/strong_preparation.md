# A strongly prepared, everywhere locally soluble paired-square fiber has no rational point

The one-parameter proposal for the eleven-variable receiver requires an affine rational point on

    Y² = 1+b(s²−1),       Z² = 1+b(s²−4).

Even the full published small-prime preparation and a prescribed positive squareclass do not imply this. Take

    K = 14,841,476,269,620 = 4·3·5·7·11·13·17·19·23·29·31·37,
    N = 89,048,865,688,163,     b = 7K²/N².

Then 0<b<1/4, the reduced denominator is square, its dyadic valuation is four and its dyadic unit has squareclass seven. Every odd prime ≤37 has positive valuation. The smooth projective curve has points over every completion of Q and has no rational point. This does not decide which scalars occur on the actual selectable prime-pattern and elliptic witnesses of each input. The [previous criterion](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/2b6030a9d58e9f1e6ec63a0914a709f4e29245e3/papers/pole_parameters/two_square_one_parameter_20261208.md) verifies that soundness alone would lower the count to ten only after that additional realization theorem.

## Integral squareclasses

Put A=N²−7K². The certificate proves A is prime. At a hypothetical rational point clear denominators to get a primitive integral quadruple (x,y,z,t) with

    x² = 7y²−7A t²,       z² = y²−21K²t².

For affine input these are x/t=7Ks, y/t=NY, z/t=NZ. At infinity t=0 would require x²=7y², forcing the zero tuple, so this also treats the projective boundary. Form

    F± = 5y−2z ± 21Kt,       G± = Ny−Kx ± A t.

Directly using the equations gives F₊F₋=(2y−5z)² and G₊G₋=(Nx−7Ky)²/7. In each pair choose any nonzero mate, and denote their product by H. Both mates cannot vanish since t≠0. At an odd prime p outside 3·7·K·A, the two F mates cannot both vanish modulo p: this would force t=0 and z=±y, whence 3y=0 or 7y=0, contradicting primitivity. Both G mates vanishing would force t=0, Ny=Kx and x²=7y² modulo p, hence Ay²=0, again impossible. Thus every such prime occurs in H with even valuation. If one mate is zero as an integer, the nonzero mate is a unit at all these primes by the same argument.

At two, t must be odd: for even t the first equation modulo four excludes odd y, and the whole tuple would then be even. If y is odd, both F mates are odd; the two G mates are even and their difference has valuation one, so one has valuation one. The two nonzero G mates have the same valuation parity by their product identity (when one is zero the other has valuation one). If y is even, y≡2 mod 4 is impossible in the first equation modulo eight. Thus y=4u, z=4v and u²−v²=21(K/4)²t²≡5 mod 8. This forces u odd and v even. Both G mates are odd, and F±/4=5u−2v±21(K/4)t are even with minimum valuation one. The same product argument makes the valuation of either nonzero F odd. In both cases the rational squareclass of H belongs to

    ±2 · ⟨prime divisors of 3·7·K·A⟩ modulo Q×².

## Contradiction at a single prime

Use the prime ℓ=300,301, and write all residues below in F_ℓ. Every odd prime dividing 3·7·K·A is a nonzero square, as is −1. The number 2 is a nonsquare. The unit part of H after removing its (even) ℓ-adic valuation must consequently be a nonsquare. The constants also satisfy N=2K r, r²=7, with r a square. Thus N/2, 3, 7 and 21 are nonzero squares.

At ℓ the reduced solution satisfies x=±(N/(2K))z. The conic y²−z²=21(Kt)² is nondegenerate. Its nonzero homogeneous points have the parametrization

    y=λ(a²+21b₁²),    z=λ(a²−21b₁²),    Kt=2λab₁

for λ≠0 and (a,b₁)≠(0,0), including t=0. This follows by taking the ratio of y+z to Kt on the open chart and using a=0 or b₁=0 at the two remaining points. Primitivity ensures the reduction gives such a point. Now F±=3λ(a±7b₁)². On the positive x branch the other pair is G±=(Nλ/2)(a±42Kb₁/N)². On the negative branch it is G±=(3Nλ/2)(a±14Kb₁/N)². In each pair at least one mate is nonzero modulo ℓ. The product of two such mates is a nonzero square modulo ℓ. Replacing either by another nonzero rational mate preserves its ℓ-adic unit squareclass, by the two product identities and because 7 is a square modulo ℓ. This contradicts the preceding nonsquare conclusion.

## Local points and exact computation

At the real place and primes p≤37 take s=0. At two both right sides are units congruent to one modulo eight. At odd p≤37 both are one modulo p. For p>37 dividing N the negative valuation of b is even. Rescale the ordinates by p to the power −v_p(b)/2; more explicitly if b=p^(−2e)b₀ use the new ordinates p^eY,p^eZ. The reduced equations have right sides b₀(s²−1), b₀(s²−4). They give a smooth projective genus-one biquadratic cover of the s-line with four distinct simple branch points. The same argument applies when b is a unit with b≠1,1/4 modulo p, using the original equations. The Hasse bound p+1−2√p exceeds 20. At most 20 geometric points lie over the branch values and infinity, so one can choose an affine nonsingular point with both ordinates nonzero and lift by Hensel. If b≡1 or 1/4, then b is a square p-adic unit and taking s of sufficiently negative valuation makes both right sides nonzero squares. These cases exhaust the places since every prime in the numerator of b is ≤37.

The standard-library [certificate](verify_prepared.py) verifies the preparation, all residue characters, and the primality of the auxiliary primes. In particular A=6,387,814,555,316,638,507,013,703,769 and A−1=2³·3²·17·127·1091·11383·35573·93017611189. The Lucas certificate uses base 67 and trial division for the listed prime factors.

The smaller example b=112/1521 has an [elementary descent](paired_square_obstruction.md) and an independent [analytic rank certificate](hasse_failure.md).
