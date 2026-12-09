# Common-scale sextics in 35 and 37 variables

The [40- and 42-coordinate systems](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/0c05a15b68a615a2e01435e334f586a35a4d588d/computation/common_scale_sextics_20261209/README.md) admit isomorphic rational fibers at the same fixed input and anchor with five fewer variables. Counts include the input. The first gives 35 variables conditional on Alpöge's statements and the arithmetic premises of that parent. The second gives 37 variables under ordinary rational abc and its parent's retained premises. The sufficient anchor and the relative effectivity of each parent transfer with no change.

## Comparison

Over K=Q(√2), the parent sum row determines the field register Q=2C²−P from the linear slope difference C. Substitute its rational components in comparison.difference and detector.twoLinear, the only other rows with Q. They multiply Q respectively by u and by components of P. Thus all substitutions have degree at most three. The reconstruction is unique for every rational common zero.

## Carrier and reciprocal

Write A for the stored reference field element, B_r=A+S+T, a=1+√2, and δ=−23+17√2. The reference equations include A B_r=a. In the parent chart p=h+s+t, and the original equations for d,Y,Z include

    A d=pY,        B_r d=hZ,
    δ(B_rY+AZ)=(s−t)h−t²,
    X_4=d(s−t)−δYZ.

Here X_4 is X_2² in the 40 parent and a stored fourth-power coordinate in the 42 parent. Introduce a new field coordinate G in place of Z, with Z=B_r u G. Delete d and use

    B_r pY = a h u G,
    δ(B_r Y + a u G) = (s−t)h−t²,
    A X_4 + δ a u Y G = pY(s−t).

These six rational equations have degree at most three. The middle equation is the original secant after substitution, and the last results from multiplying the original scale identity by A. In the detector the term c E_r Z becomes E_r B_r G because cu=1. The other linear reciprocal u E_r Y stays cubic. The conjugation in the detector commutes with the rational scalar u.

Eliminate the rational coordinate c by c=1/u. For the common-scale pole write p_old=u p_new, q_old=u q_new, and use the exact three rows

    u(VW−t₀²)+7 = 0,
    U²−V² = 7u p_new²,
    U²−W² = 7u q_new².

The first forces u≠0 over Q including when t₀=0. Thus every rational solution lifts with c=1/u, Z=B_r uG, d=pY/A, and the old pole coordinates u p_new, u q_new. Every old solution has u and B_r nonzero and therefore gives the inverse transformations. The original shared norm, contact, height and other gate equations retain their original meaning. All changes preserve every fixed rational fiber, including zero and exceptional inputs, independently of the inherited global hypotheses.

## Reproduction

The Python generator authenticates both inputs, checks the degree cap and absence of deleted variables, and produces the integral sextic as the sum of squares. Run

```sh
python build.py /path/to/parent/system-40.json /path/to/parent/system-42.json --write .
```

The two replay algorithms collect identical parameter-polynomial coefficients. At B=1,9,65,257 each of the 35- and 37-variable systems has 4,168 nonzero coordinate monomials and all coordinates occur. The 35-variable system has eight quadratic and seventeen cubic rows. The 37-variable system has ten quadratic and seventeen cubic rows. The coefficient of the input fourth power is 1. The top-degree forms of the cubics are independent of B, giving exact degree six in the real sum of squares for all B. The four measured fixture coefficient heights are 25 bits. These fixtures verify the algebraic change of coordinates, and their B values are not certified defining anchors.


## Returning to degree four

The [height of the leading cubic ideal](leading_cubics/README.md) is exactly ten in both systems. The [component and syzygy argument](leading_cubics/twelve_helpers.md) shows that reproducing each residual by a quadratic polynomial using auxiliary coordinates that are quadratic polynomials in the old coordinates costs at least twelve such coordinates. The lower bounds of 47 and 49 total variables apply only to this direct conversion.


Even if the individual rows may change, a [quartic expression reproducing the entire sextic polynomial](leading_cubics/ambient_quartic.md) using quadratic auxiliary coordinates needs at least ten such coordinates. A rational ten-dimensional linear section whose reduction modulo five is smooth gives the bound.
