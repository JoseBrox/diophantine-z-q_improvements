# Rank and lifting

Use four sets of original vertices, J0,J1,J2,S. Each J_i has centre
q_i and 7 fresh leaves p_ij. S has centre q_s and as leaves all other
prime divisors of odd order in F. Subdivide each centre-leaf edge by a
new prime 1 mod8 and add five extra bare subdivision vertices at each
J_i centre. All inserted primes have nonsquare links exactly to the
indicated neighbours among the entire graph, symmetric by reciprocity.
Their sets are denoted I_i and I_s. We include these vertices in the
corresponding groups when taking products.

The group residues are (7,3,3,3) mod8, with ordinary fresh leaves
all 1 mod8. Demand the following directed bits [q/p], horizontal
rows indexed by p, with each bit representing the sum over the target
group and diagonal group omitted.

* At the three centres q_i take rows (−,0,1,1),(1,−,0,1),(0,1,−,1).
* At a fresh leaf in J_i take all three exterior sums equal to one
  another. Their actual common value may depend on the leaf.
* At every original scalar vertex take the three exterior sums equal
  to one another, with their aggregate over all S zero.

Consequently total exterior [S/J_i]=1 by reciprocity, hence at all
the fresh leaves of each J_i the sum of common values is zero.
The group-level exterior matrix has binary row masks (12,9,10,0)
(low bit group 0). The Monsky system is BB Lemma 2.4 for
the positive squarefree integer n*=sqf(D_*) of residue 5.
At inserted rows both coordinates of the endpoints are equal, or the
bare vertex is forced equal to its centre. Original leaves recover
the remaining subdivision labels. Summing original rows on each star
cancels the inserted terms, giving the group Monsky system with the
above matrix and residues. Conversely every solution lifts by this rule.
Its rank is 7 in 8 columns, with nonzero vector
(a_i,b_i)=(0,1),(1,0),(1,1),(0,0).
In fact this vector lifts with every inserted vertex having the same
two coordinates as its group. This follows at original leaves since
the sum of differences to the other three labels is zero. For S the
right hand side is zero regardless of y,z. For ordinary leaves both
y,z are zero. Centre rows follow by summation.

For existence use TYZ Theorem 1.4, first sum (not second),
as in the [row 5a proof](../../../sources/hexagon/jaswal_row5a_audit_and_simultaneous_twists_20261113.tex)
lines 183–239, 373–387. For partitions of the prime set into
a single block of product 5 mod8 and any number of unordered blocks
of product 1 mod8, including the one-block partition, sum the
products of g over the blocks, modulo 2. Here g is parity of the
size of the subgroup of squares in the imaginary quadratic class group.
All blocks are 1 mod4, so use the Rédei formula, determinant of the
induced row Laplacian with one column replaced by z=[2/p].
No isolated inserted vertex can occur in a nonzero term (its row
would vanish). With only one neighbour in the block the inserted row
allows deletion without changing g by choosing that neighbour's column
as the replaced one. Toggle the first subdividing vertex whose endpoints
lie separately between those two blocks, giving a fixed-point-free
involution as in BB Theorem 2.3. Bare vertices must accompany their
centre and can be deleted. In the surviving terms the stars are unbroken.

For a surviving block use the equivalent kernel test
A x + z e=0 with one specified centre coordinate set to zero.
Subdividing rows again identify endpoints. Leaf rows determine the
inserted x's, and summing original rows on each star cancels them.
Hence the kernel agrees exactly with that for the grouped matrix with
the same gauge and z summed over each group (induce off-diagonal entries
on the selected groups and recompute diagonals). Thus g is the grouped
determinant. The partitions 12|03, 02|13, 01|23, 0123 have products
1,1,0,1 respectively, by direct calculation in check.py.
TYZ thus supplies analytic rank one, hence positive algebraic rank by
Gross–Zagier. The normalized injection of BB Lemma 2.4 now forces
the nonzero vector computed above to be realized by a point of infinite
order with x>n*. Its x and x−n* classes are J1 J2 and J0 J2
respectively (products including their inserted vertices).
As the positive G_i have squareclasses J_i I_s, and F has
squareclass S/I_s, these are exactly D_* F G_0 and D_* F G_1.
The third class follows by the cubic. For w=x/n* this gives the
three required rational cover roots.

The point can be moved by common odd multiples. At each p|n*, p>3,
translate locally by a_p(n*,0)+b_p(0,0) as in BB. The translated
point has integral-good or polar reduction (v_p x<=0) or equals O.
The nonsingular reduction group at this additive cubic is the
additive group of the residue field. Multiplication by large p powers
therefore takes the translated point arbitrarily close to O, while
preserving the chosen two-torsion translate. The resulting local w
approaches a_i in J_i and infinity in S, including the inserted
vertices. Take products of the required powers and any further odd
multiple. The points remain dense on the real identity circle since
the original point is nontorsion on that circle. Thus any real open
interval of w>1 is compatible with all the finite requests and
avoidance of finitely many bad values.
