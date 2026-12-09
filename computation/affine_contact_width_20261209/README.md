# Signed contact coordinates and lower-width sextics

All widths count every rational variable, including the input. The constructions define the literal integers in the rationals under the indicated arithmetic hypotheses. This package retains the corresponding source's elliptic rank, height comparison, compatible prime-pattern and prepared Bhargava–Burungale pole inputs. The supplied Alpöge statements are conjectural assumptions. The ordinary-abc-only column does not use them beyond ordinary abc itself.

| Restriction | Ordinary rational abc and retained inputs | Conditional on Alpöge's and retained inputs |
|---|---|---|
| Unrestricted | 11 variables, degree ≤63,745 | 11 variables, degree ≤26,369 |
| Quartic | 49 variables | 47 variables |
| Sextic | 37 variables | 35 variables |

The [denominator-prime discard](../../papers/conditional_few_variables/denominator_discard_degree_20261209/README.md) improves the signed unrestricted degree ceiling to 26,369. The earlier [three-term paired detector](../../papers/conditional_few_variables/reduction_under10_20261209/three_term_pair.md) gave 30,465. The parent separator note and its checker retain their earlier, valid upper bound.

The [signed quadratic height anchor](signed_anchor.md), [two free contact positions](two_contacts.md), [ordinary fourth-power anchor and comparison modulo p³](ordinary_fourth_powers.md), and [separator at 23](separator_23.md) give the unrestricted coefficient prescriptions. The signed anchor gives a terminating choice of coefficients under the explicit hypotheses. The ordinary-abc threshold remains ineffective. The determinant has not been expanded.

The [quartic coefficient systems](quartics/linear_height/README.md) at widths 47 and 49 both have exact maximum coefficient 9B+151 for B=T⁴−16, with T=63S and T=9S respectively and odd S≥3. The original maxima grow quadratically at the same anchors. The [sextic coefficient systems](sextics/README.md) eliminate five coordinates from each parent and preserve every rational fiber at its original anchor. The 47- and 35-variable fixed-anchor recipes inherit their parents' explicit inputs. No numerical defining threshold was computed.

## What prevents a nine-variable conclusion here

The [explicit strongly prepared counterexample](paired_squares/strong_preparation.md) has positive valuation at every odd prime up to 37 and satisfies all the published dyadic, denominator and real conditions. Its two-square curve has points over every completion and no rational point. This disproves sufficiency of that full list of preparation conditions. The counterexample has not been placed on the actual integer detector. Run `python paired_squares/verify_prepared.py` for the integer certificate.

For **every positive squarefree integer d≡7 mod 8**, these failures occur in the squareclass d at arbitrarily deep prescribed finite local preparations. The [general proof](paired_squares/all_classes.md) produces a sequence tending to zero simultaneously over the reals and in every prescribed finite set of completions. All of its curves are everywhere locally soluble and have no rational point. In class seven the [explicit deep sequence](paired_squares/explicit_deep/README.md) increases every valuation at primes up to 37 by exactly four at each step. Its [checker](paired_squares/explicit_deep/check.py) uses only integer arithmetic. The [class-seven proof for arbitrary sets of primes](paired_squares/all_depths.md) and a [family at fixed dyadic valuation four](paired_squares/infinite_prepared.md) give additional verifications.

The [canonical pole theorem](canonical_pole.md) proves index two on the actual generic comparison locus and genus at least six for every curve over the chosen contact line carrying both pole witnesses. The [paired-square theorem](fixed_squareclass_index.md) proves index two even on a fixed prepared squareclass pencil and exhibits infinitely many rational fibers on a quadratic base change. Neither argument proves existence of rational points on the individual fibers chosen for every input. The [density of canonical triples](canonical_density.md) excludes constraining the three existing point roles to a proper algebraic subvariety, even when only one canonical lift is chosen per integer, under the stated Vojta hypothesis. A further [height comparison](height_hierarchy.md) includes the input among the coordinates under the indicated higher-dimensional inequalities. These are restrictions on particular methods. Neither of the requested widths 9 and 19 follows.

## Reproduction

The following three checks require only the Python standard library. The degree and valuation arguments in the notes apply on all fibers. These scripts replay their finite certificates.

    python degree.py
    python check_selector.py
    python check_bounds.py

Extract the four original coefficient files from their pinned commits in a clone containing those commits. The following commands assume the shell's working directory is this package and the repository is the enclosing Git worktree. The absolute variable paths passed to the checkers may point to a temporary directory.

    srcdir=$(mktemp -d)
    git show 2b6030a9d58e9f1e6ec63a0914a709f4e29245e3:computation/alpoge_exceptional47_20261208/system-47.json > "$srcdir/47.json"
    git show 1d39d9c48805e02d64073c06376a94c7af0ad939:computation/abc_projective49_20261208/quadrics.json > "$srcdir/49.json"
    git show 0c05a15b68a615a2e01435e334f586a35a4d588d:computation/common_scale_sextics_20261209/system-40.json > "$srcdir/40.json"
    git show 0c05a15b68a615a2e01435e334f586a35a4d588d:computation/common_scale_sextics_20261209/system-42.json > "$srcdir/42.json"
    python quartics/build.py "$srcdir/47.json" "$srcdir/49.json"
    python sextics/build.py "$srcdir/40.json" "$srcdir/42.json"
    python independent_check.py "$srcdir/47.json" "$srcdir/49.json" "$srcdir/40.json" "$srcdir/42.json" .

If a shallow clone lacks a source object, fetch its pinned SHA from the repository. The two generators authenticate the input bytes, support optional output via `--write DIRECTORY`, and expand the systems by two exact multiplication orders. The independent checker reconstructs the original coordinates and evaluates every row at exact rational tuples, including the field-basis change in the sextic secant. The proofs of the invertible transformations are in the linked notes.
