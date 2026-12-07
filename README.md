# Polynomial presentations of the integers over the rationals

[Overview](#overview) · [Contributors and citation](#contributors-and-citation) · [Representations](#current-constructions) · [Undecidability](#fewest-variables-currently-recorded-for-undecidability) · [Models](#current-complexity-records-for-diophantine-models) · [Interpretations](#current-complexity-records-for-diophantine-interpretations) · [Number fields](#number-field-results) · [Research history](#research-history) · [Open problems](#open-problems) · [Reproduction](#reproduction)

## Overview

The project studies four related problems in Diophantine geometry over the rational numbers.

- **Diophantine representation (literal definition):** find an integer polynomial $F$ for which

  $$x\in\mathbb Z\iff\exists y_1,\ldots,y_m\in\mathbb Q:\ F(x,y_1,\ldots,y_m)=0.$$

  This recognizes the actual rational input $x$ as an integer.
- **Diophantine model:** find a Diophantine domain $D\subseteq\mathbb Q^d$ in bijection with $\mathbb Z$, whose addition and multiplication graphs are Diophantine. The rational codes need not be the integers themselves.
- **Diophantine interpretation:** allow multiple codes for an integer, with a Diophantine equivalence relation $\sim$ on $D$ and saturated arithmetic graphs inducing the ring $(\mathbb Z,+,\times)$ on $D/{\sim}$.
- **Undecidability:** show that no algorithm decides whether an integer polynomial has a rational zero. A bounded-variable undecidability result establishes this for a fixed number of existential rational unknowns, with the instance encoded in the coefficients.

The following implications hold:

```math
\text{Representation}\Longrightarrow\text{Model}\Longrightarrow\text{Interpretation}\Longrightarrow\text{Undecidability of }\mathrm{H10}(\mathbb Q).
```

The reverse implications are not supplied by these constructions. In particular, arithmetic on rational codes need not provide a Diophantine bridge between a rational input and the integer represented by a code.

**Main results.** The current literal-definition inventory includes general quartic bounds 129/142, Sun–Li's unrestricted 20 total variables (19 witnesses and the input), and the integrated 22/24 alternatives under their distinct premises. Under ordinary rational abc it includes 11 unrestricted variables with degree at most 179,969 and a 50-variable quartic on a research snapshot (52 integrated). A separate folded research construction reports 16 total variables under the additional weighted odd-mass hypothesis (WM) and the Sun–Li inputs. The leading general model and interpretation widths are 129 (quartic) and 19 (unrestricted); the leading general undecidability transfers use 508 and 47 unknowns. These are construction upper bounds, not proven minima; the qualifications and snapshot status below are essential.

**Counting conventions.** Representations count every variable, including the input. Undecidability counts only the existential unknowns. Models and interpretations count all free code coordinates and all existential witnesses of the strict ambient domain, equality, addition and multiplication relations.

## Contributors and citation

This repository belongs to the ℤℚ Diophantine Project, which uses the collective agentic notes from Stefan Baranczuk, Jose Brox, Gabe Conant, Sohail Farhangi, James Freitag, Elliot Glazer, Jennifer Park, and Caroline Terry. The main repository for the project is [Elliot Glazer's](https://github.com/elliotglazer/diophantine-z-q).

This repository includes updated results and more related work: polynomial witnesses of unrestricted degree but lower number of variables, results conditional on the abc conjecture, etc.

Cite this work as "ℤℚ Diophantine Project contributors. *ℤ is Diophantine in ℚ*. 2026. https://github.com/elliotglazer/diophantine-z-q". If you want to include any of the related results specific to this repository, please add "https://github.com/JoseBrox/diophantine-z-q_improvements" to the end of the reference.

## Current constructions

Diophantine representations of $\mathbb Z$ in $\mathbb Q$, with the input included. The optimization order is total variable count, total degree, then maximum absolute integer coefficient. "Specified" means fixed parameters relative to the stated effective inputs; an ineffective existence family does not certify a particular numerical parameter.

The tables include integrated constructions, external theorem bounds used by the project, and the strongest **reported** constructions on pinned research snapshots. A snapshot has its own proof and finite checks, but has not been merged or subjected to a complete independent arithmetic audit. "No added abc" never means all retained arithmetic inputs have been independently established.

| Construction | Additional height hypothesis | Total variables | Degree | Coefficients and effectiveness | Expanded TXT size (kB) |
|:--|:--|--:|:--|:--|--:|
| [Sun–Li shared-cover family](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/244832f9dce5c83ef479517808c14102c5912dad/papers/pole_parameters/sun_li_shared_cover_20261202/cubic_and_transfers.md) | No added abc; Sun–Li inputs | **20** | Unrestricted; bound unevaluated | [Sun–Li v1, Thm. 1.1](https://hexagonmath.org/pdf/2612.00115v1): 19 witnesses + input; refinement on pinned snapshot; ineffective $M$ | Not expanded |
| [General selective mixed-class family](papers/pole_parameters/mixed_class_simultaneous_20261125/selective.md) | No added abc | **22** | Finite determinant specification; bound not optimized | Shared mixed Kummer poles and common input/Lucas numerator; sufficiently large $L$ in fixed progression, cutoff ineffective. | Not expanded |
| [Fully specified selective mixed-class polynomial](papers/pole_parameters/mixed_class_simultaneous_20261125/selective.md) | No added abc | **24** | Finite determinant specification; bound not optimized | Explicit $L=171033187$; exact fixed coefficient recipe. | Not expanded |
| [Single-pole quartic family](computation/one_conic_quartic129_20261206/README.md) | No added abc | **129** | **4, exact** | 110 quadrics, 2,082 monomials, 610-bit coefficient height at the listed exponent | [46.032](computation/one_conic_quartic129_20261206/expanded-fixture.txt) ($N=20$ fixture, sufficient even $N$ ineffective) |
| [Specified three-label quartic](computation/three_label_specified_20261206/README.md) | No added abc | **142** | **4, exact** | 120 quadrics, 2,280 monomials, 3,368-bit coefficient height | [94.943](computation/three_label_specified_20261206/expanded-specified.txt) (defining member at $N=108$) |
| [Smaller decimal expansion at exponent 71](computation/three_list_specified_20261206/README.md) | No added abc | **164** | **4, exact** | 138 quadrics, 2,863 monomials, 2,255-bit coefficient height | [66.204](computation/three_list_specified_20261206/expanded-specified.txt) (defining member at $N=71$) |
| [Few-variable family under abc](papers/conditional_few_variables/six_test_sum_20261125/paired_slope_reciprocal_degree.md) | Ordinary rational abc | **11** | **≤ 179,969** | Reciprocal-slope point charts, six-by-six contacts, paired comparisons and guard outside the field norm; sufficient fixed shift $B\equiv7\pmod 8$, ineffective. | Not expanded; new coefficient bound unevaluated |
| [Fewest quartic variables under abc](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/README.md) | Ordinary rational abc; same 52-route inputs | **50** | **4, exact** | Snapshot; 40 quadrics, 1,022 monomials; sufficiently large $B\equiv1\pmod8$, ineffective | [16.134](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/expanded-B1.txt) ($B=1$ fixture) |
| [Degree-eight tradeoff under abc](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a90471a146aabf305f6e538fd239bbad6ecac264/computation/homogeneous_gate_20261127/README.md#1-a-48-coordinate-degree-eight-ordinary-abc-definition) | Ordinary rational abc; same 50-route inputs | **48** | **8, exact** | Snapshot; 36 quadratic and two quartic residuals; ineffective sufficient $B$ | [21.592](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a90471a146aabf305f6e538fd239bbad6ecac264/computation/homogeneous_gate_20261127/expanded48-B1.txt) ($B=1$ fixture) |
| [Smaller-support quartic under abc](computation/denominator_radical52_20261125/README.md) | Ordinary rational abc | **52** | **4, exact** | 42 quadratic squares; 785 coordinate monomials; sufficiently large fixed $B\equiv1\pmod 8$, cutoff ineffective. | [11.146](computation/denominator_radical52_20261125/expanded-B1.txt) ($B=1$ algebraic fixture) |

The [fifth-power scalar](computation/fifth_power_scalar_20261206/README.md) first gives 160 and 174 variables by counting quadratic twists in a common modular Jacobian. A [quadratic specialization of the input](papers/contact_heights/split_contact_specialization_20261206/README.md) permits a twist of conductor exponent at most one at each variable odd-contact prime. The resulting height bound lets the seventh-power scalar eliminate a second coordinate. A [single ordinary pole for the two slopes](computation/joint_contact_pole_20261206/README.md) takes the family from 159 to 154. A [three-label Pell comparison](computation/three_label_abscissa_20261206/README.md) with six contact positions per slope and two projective pole charts reduces it to 130 for sufficiently large even exponents. The [single-pole family](computation/one_conic_quartic129_20261206/README.md) uses one conic for the scalar and both ordinary lists and reduces the count to 129. A [three-list receiver](computation/three_list_specified_20261206/README.md) reduces the specified member at exponent 71 from 173 variables to 164. The [142-variable quartic at exponent 108](computation/three_label_specified_20261206/README.md) uses the effective height of a sum of three elliptic abscissas. Its complete decimal expansion is 94,943 bytes. The integrated [161/175 projective-contact presentations](computation/projective_contacts_20261126/README.md) remain available (2,846/3,196 monomial profiles; the integrated specified 175-member is [73.080 kB](computation/projective_contacts_20261126/expanded175.txt)). The smaller research-snapshot presentations retain their variable counts and arithmetic premises. The 161-family snapshot meets the strict 100 kB size budget through $N=290$ (99.928 kB), **not** a certified sufficient defining parameter. The 50-variable quartic has higher support than the integrated 52-variable quartic. The 48-variable degree-eight system is not a quartic.

File sizes are decimal kB (1,000 bytes). An expanded TXT fixture is an algebraically checked polynomial member, not necessarily a certified defining member. See the [retained arithmetic inputs](docs/arithmetic_inputs.md) and [record inventory](data/record_frontier_20261206.json).

### Other hypothesis regimes

| Construction | Additional premise | Total variables | Degree and effectivity |
|:--|:--|--:|:--|
| [Folded shared cover without a square normalizer](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/244832f9dce5c83ef479517808c14102c5912dad/papers/elliptic_divisibility/folded_odd_mass_20261202/without_normalizer.md) | WM + retained Sun–Li inputs | **16** | Unrestricted; ineffective threshold; snapshot, full proof audit outstanding |
| [Folded shared cover with square normalizer](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/244832f9dce5c83ef479517808c14102c5912dad/papers/elliptic_divisibility/folded_odd_mass_20261202/README.md) | WM + retained Sun–Li inputs | **17** | Unrestricted; ineffective threshold; alternative snapshot |
| [Lucas-free mixed-pole family](papers/elliptic_divisibility/mixed_pole_odd_mass_20261125/README.md) | Conjectural bounded odd denominator mass (OM) | **18** | Unrestricted; ineffective threshold |
| [Lucas-free three-scale family](papers/elliptic_divisibility/mixed_pole_odd_mass_20261125/README.md) | OM with effective data | **20** | Unrestricted; effective relative to retained effective estimates |
| [Weak-abc family](papers/conditional_few_variables/six_test_sum_20261125/weak.md) | Weak abc exponent $121/100$ | **11** | $\deg F\le3{,}810{,}177$; ineffective shift |
| [Stronger weak-abc family](papers/conditional_few_variables/six_test_sum_20261125/weak.md) | Weak abc exponent $16/15$ | **11** | $\deg F\le2{,}282{,}369$; ineffective shift |

OM (bounded odd denominator mass) and WM (weighted odd denominator mass) are additional conjectural uniform arithmetic conditions on the fixed carrier, not polynomial conditions. OM implies the sufficient WM condition on the corresponding carrier subsequence. Neither is proved by the general arithmetic inputs. The folded snapshots' 16/17 claims are conditional on WM and source-specific inputs; the integrated 18/20 OM alternatives retain their distinct premises. They do not replace the non-mass bounds.

The [mixed-carrier amplifier](papers/elliptic_divisibility/mixed_carrier_all_depth_20261204/README.md) used 16 coordinates before two joint integer-membership tests. Eliminating the CRT coefficient reduced that base to 15. [Sharing the scalar reference with the growth point](papers/elliptic_divisibility/shared_scalar_reference_20261206/README.md) reduces it to **14 coordinates before the remaining growth condition**. Two additional rational witnesses would suffice for the 16-variable target if they enforce the required growth on every rational solution and admit the prepared witnesses for every integer input.

## Fewest variables currently recorded for undecidability

Only existential rational unknowns count. Each transfer retains its stated fixed integer source and arithmetic premises. These are bounds for a decision problem, not for recognition of the literal integers.

| Degree restriction | Additional height hypothesis | Rational unknowns | Status |
|:--|:--|--:|:--|
| Unrestricted degree, mixed-class poles | Retained simultaneous mixed-class analytic-rank criterion; no additional abc hypothesis | **47** | [Uniform fixed-source mixed-pole transfer](undecidability/direct_index_mixed_poles_20261202/README.md), accepted ten-integer source |
| Unrestricted degree, specified mixed-class poles | Same criterion and retained effective inputs | **49** | Same transfer with a computable fixed anchor |
| Unrestricted degree, independent BB poles | No additional abc hypothesis | **48** | Direct-index transfer with the accepted ten-integer source; retained modular, trace-height and other arithmetic inputs |
| Unrestricted degree, specified independent BB poles | No additional abc hypothesis | **50** | Algorithmically specified direct-index transfer with the accepted ten-integer source; retained full-family modular and abscissa-sum inputs |
| Unrestricted degree | Ordinary rational abc | **36** | One selective derivative pole and finite-algebra encoding; retained arithmetic premises |
| Quartic transfer | No additional abc hypothesis | **508** | Sparse packing, reciprocal interpolation and exact affine elimination; 457 residuals; 8 integer predicates |
| Quartic transfer, specified source | No additional abc hypothesis | **540** | Sparse packing, reciprocal interpolation and exact affine elimination; effective parameter recipe; 487 residuals; 8 integer predicates |
| Quartic transfer | Ordinary rational abc | **286** | Dihedral contact pencil, normalized moments and exact affine elimination; 235 residuals; 12 integer predicates |

The mixed-class and independent-pole unrestricted bounds use the accepted ten-integer coding source. The alternative published mixed-domain coding source gives 51/53 (mixed class) and 52/54 (independent BB), with the same ordinary-abc bound 36. See the [current frontier ledger](undecidability/frontier_20261202_mixed_poles.json) and [undecidability track](undecidability/README.md).

## Current complexity records for Diophantine models

For a domain in $\mathbb Q^d$, the profile is $(d;N_D,N_{=},N_+,N_\times;\deg)$. Each $N$ counts all free rational coordinates and existential witnesses of the indicated ambient relation; arithmetic must reject invalid representatives. We optimize lexicographically by

$$C_{\rm ring}=\max(N_D,N_{=},N_+,N_\times),$$

then the solution-preserving uniform translation bound $N_T(k,L)$, then degree, then coefficient and presentation complexity. A dash means implicit tuple equality; UD means unrestricted degree, with a finite-algebra prescription but no evaluated numerical degree bound.

| Regime | Quartic profile | $C_{\rm ring}$ | Unrestricted profile | $C_{\rm ring}$ |
|:--|:--|--:|:--|--:|
| General, retained arithmetic inputs | $(2;6,-,41,129;4)$ | **129** | $(2;3,-,7,19;\mathrm{UD})$ | **19** |
| Specified general parameters | $(2;6,-,41,144;4)$ | **144** | $(2;3,-,7,21;\mathrm{UD})$ | **21** |
| Ordinary rational abc | $(1;52,-,99,99;4)$ | **99** | $(1;11,-,15,15;\mathrm{UD})$ | **15** |

### Uniform translation bounds

For $k\ge1$ original inputs, at most $L$ binary arithmetic gates and $L_\times$ multiplication gates, the following count all rational coordinates, including the original codes, while preserving the original solution set.

| Regime | Quartic $N_T(k,L)$ | Unrestricted $N_T(k,L)$ |
|:--|:--|:--|
| General | $6k+117L$ | $2(k+L)+12L_\times+1$ |
| Specified | $6k+132L$ | $\min(2(k+L)+14L_\times+1,4k+9)$ |
| Ordinary abc | $98\lfloor k/2\rfloor+52(k\bmod 2)+L$ | $13\lfloor k/2\rfloor+10(k\bmod 2)+1$ |

One may replace $L_\times$ by $L$. The general unrestricted $4k+7$ per-input existence bound is not a uniformly specified algorithm for varying input polynomials. Specified translations are computable relative to their retained effective inputs.

See the [optimization protocol](models/optimization_protocol.md), [translation proofs](models/translation_20261202.md), [model audit](models/README.md), and [full complexity profiles](models/records_20261202.json) for the coefficient statistics and gate-sensitive bounds.

## Current complexity records for Diophantine interpretations

Equality and arithmetic must work for every representative. A model is an interpretation with singleton classes.

| Regime | Quartic profile | $C_{\rm ring}$ | Unrestricted profile | $C_{\rm ring}$ |
|:--|:--|--:|:--|--:|
| General, retained arithmetic inputs | $(3;6,9,41,129;4)$ | **129** | $(2;3,5,7,19;\mathrm{UD})$ | **19** |
| Specified general parameters | $(3;6,9,41,144;4)$ | **144** | $(2;3,5,7,21;\mathrm{UD})$ | **21** |
| Ordinary rational abc | $(1;52,-,99,99;4)$ (identity model) | **99** | $(1;11,12,15,15;\mathrm{UD})$ | **15** |

Genuinely noninjective constructions attain the same leading widths except for the ordinary-abc quartic. A strict quotient advantage in ordinary width is not yet established. The preceding uniform translation bounds hold with saturation on representatives. See the [interpretation manuscript](interpretations/README.md).

Under the alternative convention counting arithmetic relations only relative to a previously certified domain, the integrated bounds are 129/144/52 (quartic) and 19/21/11 (unrestricted) in the general/specified/ordinary-abc regimes. The 50-variable ordinary-abc unary snapshot also gives a domain-width-50 identity-model alternative, hence relative-domain width 50, under its retained premises. The strict ambient profiles and translation bounds above are those of their existing proof packages; no cheaper strict ambient arithmetic graph is inferred merely from the unary improvement.

## Number-field results

Let $K$ be a number field of degree $d=[K:\mathbb Q]$. Counts include the input coordinates. All rows retain the detailed arithmetic premises of their linked proofs.

| Construction | Additional hypotheses | Total coordinates |
|:--|:--|--:|
| [Rational subfield of K](papers/number_fields/torsion_parameter_rationality_20261124/README.md) | Six-point height (abc over $K$ suffices); stable positive rank of some elliptic curve over $\mathbb Q$ | **9** |
| [Joint rationality](papers/number_fields/torsion_parameter_rationality_20261124/README.md) | Same, for $k$ inputs | $7k+2$ |
| [Rational integers in K](papers/number_fields/ambient_selective_detector_20261124/README.md) | Ordinary abc over $K$; stable positive rank | **54** |
| [Ring of integers of K](papers/number_fields/ambient_selective_detector_20261124/README.md) | Same | $15d+39$ (69 in quadratic degree) |
| [No quadratic subfield](papers/number_fields/ambient_selective_detector_20261124/README.md) | Same; $K$ contains no quadratic subfield | $48$ / $15d+33$ |
| [Original carrier](papers/number_fields/carrier_rank_stability_20261124/README.md) | Ordinary abc over $K$; disjoint from $\mathbb Q(\sqrt2)$; original carrier rank stable in the compositum | $11$ / $3d+8$ |
| [Real cyclotomic cubics, conductors 7 and 9](papers/number_fields/cubic_carrier_stability_20261124/README.md) | Ordinary abc over $K$; carrier-specific rank premise proved | **11 / 17** |
| [Gaussian-module alternative](papers/number_fields/gaussian_carrier_transfer_20261124/README.md) | Ordinary abc over $K=\mathbb Q(i)$; rank two over $\mathbb Q(\sqrt2,i)$ proved | **18 / 14** |

Paired counts are for the rational integers and the full ring of integers respectively. The ring-of-integers polynomial has coefficients in the ring of integers of $K$. Sufficient shifts and rationality corrections remain ineffective.

## Research history

The [complete previous README](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/0be77033bd8cf0699849e551bbd10b4cf062041d/README.md) is preserved at a fixed commit. Detailed historical calculations, coefficient tradeoffs, negative results, and proof attributions remain in their dated packages; they are not current record rows.

- **17 November:** [v65](docs/results_20261117_v65.md), [v66](docs/results_20261117_v66.md), [v67](docs/results_20261117_v67.md), [v68](docs/results_20261117_v68.md) and its [compact 229-variable polynomial](computation/quartic/explicit229_compact_v68), [v69](docs/results_20261117_v69.md), [v70](docs/results_20261117_v70.md), [v71](docs/results_20261117_v71.md), [v72](docs/results_20261117_v72.md), [v73](docs/results_20261117_v73.md), [v74](docs/results_20261117_v74.md) and [v75](docs/results_20261117_v75.md) contain the earlier constructions and the 193-variable quartic. See [historical results JSON](data/results_20261117_v75.json).
- **19–20 November:** the notes of Gabe Conant with Astra 6.2 supplied reductions $193\to165$, $229\to180$, $68\to62$ and $13\to11$. Subsequent work obtained 163/179 general quartics and the 56-variable abc quartic. See the [v78 audit](docs/results_20261119_v78.md), [v82 records](data/results_20261120_v82.json), and [source attribution](computation/coauthor_audit_v78/ATTRIBUTION.md).
- **20–23 November:** the [expanded-size audit](docs/busy_beaver_and_expanded_sizes_20261120_v84.md), Busy Beaver coefficient bounds, and [Bhargava–Burungale v2 audit](docs/results_20261123_v88.md) developed coefficient envelopes and reduced the five unrestricted-degree ceilings. The eleven-variable abc degree ceiling was 3,261,569. See the dated [results JSON](data/results_20261123_v88.json).
- **24–27 November:** direct BB-native pole replacements, [shared mixed classes](papers/pole_parameters/mixed_class_simultaneous_20261125/README.md), [selective input/Lucas comparisons](papers/pole_parameters/mixed_class_simultaneous_20261125/selective.md), [projective contacts](computation/projective_contacts_20261126/README.md) and [denominator-sensitive detectors](computation/denominator_radical52_20261125/README.md) gave 22/24 and 161/175 general literal constructions, and 11/52 under ordinary abc. The undecidability [v155 compiler](docs/results_20261125_v155.md) reached 508/540/286; the [v156 S-unit obstruction](docs/results_20261127_v156.md) excludes a particular shared Pell merger. The [number-field descent and ambient transfer](papers/number_fields/ambient_selective_detector_20261124/README.md) reduced the earlier composition bounds to the current number-field bounds; see also the [function-field audit](docs/pasten_vidaux_function_fields_audit_20261124.md).
- **2 December:** the [reciprocal product](papers/conditional_few_variables/six_test_sum_20261125/final.md), [unequal-contact](papers/conditional_few_variables/six_test_sum_20261125/asymmetric_degree.md), [reciprocal-slope](papers/conditional_few_variables/six_test_sum_20261125/slope_field_denominators.md), [six-by-six](papers/conditional_few_variables/six_test_sum_20261125/symmetric_six_degree.md), [paired-slope](papers/conditional_few_variables/six_test_sum_20261125/paired_slope_degree.md) and [reciprocal-gate](papers/conditional_few_variables/six_test_sum_20261125/paired_slope_reciprocal_degree.md) sequence culminated in degree 179,969 with eleven variables. The [mixed-pole instance transfer](undecidability/direct_index_mixed_poles_20261202/README.md) gave 47/49; the [compressed charts](models/compression_20261202/README.md), [torsion and residual transfer](models/torsion_20261202/README.md), [variable differences](models/variable_difference_20261202/README.md), and [reciprocal square-root labels](models/reciprocal_square_label_20261202/README.md) produced the current 129/144 quartic model and interpretation widths. The [shared numerator](models/shared_numerator_20261202/README.md) gives the 99-variable ordinary-abc model.
- **27 November research snapshots:** the [linear reciprocal quartic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/README.md) reports 52 to 50 variables under ordinary rational abc. The [homogeneous gate](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a90471a146aabf305f6e538fd239bbad6ecac264/computation/homogeneous_gate_20261127/README.md) reports 48 variables at degree eight and smaller 161/175 quartic presentations, not a 48-variable quartic. Their pinned proof packages and finite receipts remain distinct from the integrated alternatives.
- **2 December research snapshots:** Sun–Li's Theorem 1.1 gives 19 existential unknowns, hence 20 total. The [nine-contact and cubic refinement](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/244832f9dce5c83ef479517808c14102c5912dad/papers/pole_parameters/sun_li_shared_cover_20261202/cubic_and_transfers.md) retains this count, lowers the source Pell discrepancy degree to three and uses nine contacts. The [folded continuation](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/244832f9dce5c83ef479517808c14102c5912dad/papers/elliptic_divisibility/folded_odd_mass_20261202/without_normalizer.md) reports 16 total variables under WM and the Sun–Li inputs. [PR #1](https://github.com/JoseBrox/diophantine-z-q_improvements/pull/1) remains unmerged; these are qualified snapshot entries, not independently established improvements without WM.
- **3 December:** the [clipped all-depth charge](papers/elliptic_divisibility/clipped_all_depth_20261203/README.md) bypasses the odd-mass assumption at the mixed-domain growth stage. Its cheap joint denominator certificate is still missing, so no new complete defining-polynomial record follows.

- **6 December**. Counting quadratic twists improves the five-contact height estimate. Specializing the modular coordinate improves the conductor bound further. The scalar gives a 159-variable family and a specified 173-variable quartic. The [three-slope effective construction](computation/three_label_specified_20261206/README.md) now supplies a specified 142-variable member. A [shared conic on both ordinary slopes](computation/joint_contact_pole_20261206/README.md) reduces the family to 154. A [three-label Pell source](papers/contact_heights/three_label_pell_20261206/README.md) removes one pair of ordinary point comparisons. The [physical system with 130 variables](computation/three_label_abscissa_20261206/README.md) uses an abscissa comparison with a positive trace in both real embeddings. A [quaternion trace test](papers/elliptic_divisibility/reduced_index_certificates_20261206/quaternion_trace.md) gives an unrestricted two-witness transfer on a restricted set of elliptic indices. Sharing two elliptic point roles gives a 14-coordinate starting point for the unrestricted target. A [rank-one elliptic carrier](papers/elliptic_divisibility/norm31_carrier_20261206/README.md) and a [conic for twenty ordinary contacts](papers/contact_heights/ordinary_contact_conic_20261206/common_conic.md) give a first-order comparison. Its [translated quartic](computation/norm31_first_order_20261206/README.md) uses 303 variables.

### Source attribution and coefficient alternatives

The fixed Busy Beaver bounds for the 163-variable quartic use Elliot Glazer's agentic research notes and Version 22 manuscript, which credits its Busy Beaver estimate and receiving-source checks to an OpenAI Codex agent. The quartic itself comes from Jose Brox's scalar-point construction based on Gabe Conant's notes with Astra 6.2. The [v86 proof](papers/quartic/bb163_fixed_20261120_v86.tex) gives $t_0<2^{827}$ and a coefficient-height upper bound $\operatorname{BB}(2^{1012})$; the [v87 proof](papers/quartic/bb163_compact_record_20261120_v87.tex) sharpens these to $t_1<2^{826}$ and $\operatorname{BB}(2^{1010})$. The [two-scale specialization](papers/pole_parameters/mixed_class_simultaneous_20261125/bb_fixed_two_scale.md) gives a fixed 22-variable coefficient recipe relative to the v87 Busy Beaver index. These are relative to the cited arithmetic, geometric and compiler inputs, not computable numerical coefficient bounds.

The supplied source archives and their checksums remain preserved, including the [198-variable archive](sources/h10_quartic198/README.md) with its Gabriel Conant and ChatGPT attribution. Individual contributions, theorem versions, and review limitations are recorded in [THIRD_PARTY.md](THIRD_PARTY.md), the [arithmetic inputs](docs/arithmetic_inputs.md), and the [original attribution record](computation/coauthor_audit_v78/ATTRIBUTION.md). Original contributions are CC BY 4.0; third-party material retains its rights. See [CITATION.cff](CITATION.cff) and [CONTRIBUTING.md](CONTRIBUTING.md).

## Open problems

- Reach 16 unrestricted variables without the weighted odd-mass hypothesis. On the [14-coordinate route](papers/elliptic_divisibility/shared_scalar_reference_20261206/README.md), write the transformed input $\tau=X^2+1=A/Q$ in lowest terms and let $c$ be the index of its rational elliptic point. [The input-height argument](papers/elliptic_divisibility/reduced_index_certificates_20261206/input_height.md) shows that $A\mid c$ suffices with fixed comparison tag four. A different [sixteen-variable test](papers/elliptic_divisibility/reduced_index_certificates_20261206/finite_places.md) excludes every noninteger whose height has a prescribed positive fraction at the real place and a fixed finite set of primes. For the full definition, denominator height at unprescribed primes remains to be controlled. The [dimension calculation for the Sun–Li witnesses](negative_results/sun_li_point_charts_20261206/README.md) explains the limitation of keeping the entire ordered witness family while deleting point coordinates.
- For any fixed $\delta>0$, a 16-variable test accepts all integers and at most $O_\delta(H^\delta)$ nonintegers of naive height at most $H$. It excludes all nonintegers with squarefree reduced numerator and denominator. The remaining task is to eliminate the possible sparse exceptions. [Counting proof](papers/elliptic_divisibility/reduced_index_certificates_20261206/false_input_count.md) · [Native divisibility test](papers/elliptic_divisibility/reduced_index_certificates_20261206/native_odd_mass.md)
- Reach 107 quartic variables under the general arithmetic inputs. The [129-variable family](computation/one_conic_quartic129_20261206/README.md) uses a single conic and pole for three pairs of elliptic points. Reducing the size of the point and comparison equations is the next quartic problem. The [two-label counterexample](papers/contact_heights/three_label_pell_20261206/root_deletion.md) shows why direct deletion of the input pair admits $1/11$. A [shifted Pell norm](papers/contact_heights/three_label_pell_20261206/shifted_norm.md) detects every input denominator if it holds exactly on the two integer labels. Enforcing that equality in rational coordinates remains open.
- Improve uniform undecidability transfers, remove further model coordinates, and obtain a strict quotient-width advantage. See the [research targets](undecidability/research_targets_20261124.md), [model strategies](models/strategies_20261202.md) and [cross-track transfer queue](docs/model_transfer_queue.md).
- Independently audit the retained arithmetic inputs and improve effective thresholds. See the [research directions](docs/research_directions.md) and [actual-trace criteria](data/criteria_20261117_v64.json).

## Reproduction

The linked manuscripts and exact coefficient specifications contain the mathematical constructions. The [reproducibility guide](docs/reproducibility.md), [CI workflow](.github/workflows/verify.yml) and [manifest](MANIFEST.json) describe and check the distributed materials. Use Python 3.12, SymPy 1.14.0 and PassageMath PARI 10.8.14:

```sh
python -m pip install sympy==1.14.0 passagemath-pari==10.8.14
python -B scripts/verify_readme.py
python -B scripts/verify.py --full
```

The full CI workflow includes the individual exact verifiers. Their receipts establish the stated finite identities, guards, coefficient reconstructions and degree bounds, not independent proofs of the external arithmetic existence theorems.
