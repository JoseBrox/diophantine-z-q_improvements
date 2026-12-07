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

**Main results (7 December 2026).** The leading reported literal-definition snapshots without an added abc or mass hypothesis are 129 variables for an ineffective quartic family and 138 for a specified quartic (64.764 kB, 319-bit maximum coefficient), together with 20 unrestricted variables (also the independent Sun–Li bound) and 21 for a specified unrestricted polynomial. Under ordinary rational abc the leading bounds are 11 unrestricted variables with degree at most 179,969 and a 50-variable quartic. A separate 16-variable construction depends on WM and retained Sun–Li inputs. The explicit 102–107-variable mass-conditioned circuits are research checkpoints, and the unconditional 107-variable and 16-variable targets remain open. The leading general model and interpretation widths are 129 (quartic) and 19 (unrestricted); the leading general undecidability transfers use 508 and 47 unknowns. Counts are construction upper bounds, not proven minima; effectivity, retained premises and review status are specified below.

**Counting conventions.** Representations count every variable, including the input. Undecidability counts only the existential unknowns. Models and interpretations count all free code coordinates and all existential witnesses of the strict ambient domain, equality, addition and multiplication relations.

## Contributors and citation

This repository belongs to the ℤℚ Diophantine Project, which uses the collective agentic notes from Stefan Baranczuk, Jose Brox, Gabe Conant, Sohail Farhangi, James Freitag, Elliot Glazer, Jennifer Park, and Caroline Terry. The main repository for the project is [Elliot Glazer's](https://github.com/elliotglazer/diophantine-z-q).

This repository includes updated results and more related work: polynomial witnesses of unrestricted degree but lower number of variables, results conditional on the abc conjecture, etc.

Cite this work as "ℤℚ Diophantine Project contributors. *ℤ is Diophantine in ℚ*. 2026. https://github.com/elliotglazer/diophantine-z-q". If you want to include any of the related results specific to this repository, please add "https://github.com/JoseBrox/diophantine-z-q_improvements" to the end of the reference.

## Current constructions

Diophantine representations of $\mathbb Z$ in $\mathbb Q$, with the input included. The optimization order is total variable count, total degree, then maximum absolute integer coefficient. "Specified" means fixed parameters relative to the stated effective inputs; an ineffective existence family does not certify a particular numerical parameter.

**Record policy (7 December 2026).** One leading result per comparable regime. Distinct degree restrictions, effective versus ineffective parameters, and genuinely different arithmetic hypotheses justify separate entries. Equal-width alternatives with no improvement in the stated optimization order, and dominated larger-width constructions, belong in their dated proof packages and research history, not in this table.

The tables include integrated constructions, external theorem bounds used by the project, and the strongest **reported complete constructions** on immutable research snapshots. A reviewed snapshot has its own proof and independent finite/endpoint checks, but may not yet be merged or have a complete independent global arithmetic audit. "No added abc, OM or WM" is a qualification about the hypotheses of the linked proof, not a claim that every retained arithmetic input has been independently established.

| Construction | Additional height hypothesis | Total variables | Degree | Coefficients and effectiveness | Expanded TXT size (kB) |
|:--|:--|--:|:--|:--|--:|
| [General unrestricted family](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/7e26ca1ba2ef5521a9fbc44b1eb7189cc335278c/papers/pole_parameters/direct_duplication_unrestricted20_21_20261207/README.md) | No added abc, OM or WM | **20** | **≤ 608,436,224** | [Reviewed direct-duplication degree ledger](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/d1060d35b43a0a907825aa48eabbcf5c3b18fa0e/docs/audits/carbon_direct_duplication_20261207/README.md); ineffective parameter; rank $2^{17}$; Carbon's transfer; Sun–Li independently gives the same count | Not expanded |
| [Specified unrestricted polynomial](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/7e26ca1ba2ef5521a9fbc44b1eb7189cc335278c/papers/pole_parameters/direct_duplication_unrestricted20_21_20261207/README.md) | No added abc, OM or WM | **21** | **≤ 2,909,274,112** | [Reviewed direct-duplication degree ledger](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/d1060d35b43a0a907825aa48eabbcf5c3b18fa0e/docs/audits/carbon_direct_duplication_20261207/README.md); fixed $N=0$ under retained effective inputs; rank $2^{19}$; Carbon's construction | Not expanded |
| [General quartic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/computation/one_conic_quartic129_20261206/README.md) | No added abc, OM or WM | **129** | **4, exact** | 110 quadrics, 2,082 monomials; sufficient even $N$ ineffective; coefficient fixture at $N=20$ | [46.032](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/computation/one_conic_quartic129_20261206/expanded-fixture.txt) (fixture only) |
| [Specified quartic](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/f4705766b5ff5336440221dc1be428cc641a98fa/computation/three_label_specified138_balanced_20261207/README.md) | No added abc, OM or WM | **138** | **4, exact** | $N=8$ with Carbon's multi-channel balancing; 116 quadrics, 2,252 monomials, **319-bit** maximum coefficient; [lead-audited snapshot](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/3ac8d8ba2fb3a713de1f138de42d3af75b4e22b1/docs/audits/carbon_two_anchor_20261207/README.md) | [64.764](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/f4705766b5ff5336440221dc1be428cc641a98fa/computation/three_label_specified138_balanced_20261207/expanded-specified.txt) |
| [Few-variable family under abc](papers/conditional_few_variables/six_test_sum_20261125/paired_slope_reciprocal_degree.md) | Ordinary rational abc | **11** | **≤ 179,969** | Reciprocal-slope point charts, six-by-six contacts, paired comparisons and guard outside the field norm; sufficient fixed shift $B\equiv7\pmod 8$, ineffective. | Not expanded; new coefficient bound unevaluated |
| [Fewest quartic variables under abc](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/README.md) | Ordinary rational abc; same 52-route inputs | **50** | **4, exact** | Snapshot; 40 quadrics, 1,022 monomials; sufficiently large $B\equiv1\pmod8$, ineffective | [16.134](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/4c0436948d502f0290e9f2ed1018366a61a9d905/computation/linear_reciprocal50_20261127/expanded-B1.txt) ($B=1$ fixture) |
| [Degree-eight tradeoff under abc](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a90471a146aabf305f6e538fd239bbad6ecac264/computation/homogeneous_gate_20261127/README.md#1-a-48-coordinate-degree-eight-ordinary-abc-definition) | Ordinary rational abc; same 50-route inputs | **48** | **8, exact** | Snapshot; 36 quadratic and two quartic residuals; ineffective sufficient $B$ | [21.592](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/a90471a146aabf305f6e538fd239bbad6ecac264/computation/homogeneous_gate_20261127/expanded48-B1.txt) ($B=1$ fixture) |

The 129/138 quartic snapshots replace the earlier comparable 161/175 rows. The specified 138 member's complete coefficient table and expanded polynomial are linked above; its proof inherits the original arithmetic inputs. The specified record's 100 kB budget is met by the 64.764 kB member. The older 53.652 kB, 413-bit member remains the size-optimized alternative merged in PR #182 after the source-access findings were cleared by an administrator-authorized override (not unanimous model acceptance); the project optimization order gives the new 319-bit member precedence. The unrestricted 20/21 rows are Carbon's direct-duplication three-label transfers with reviewed degree ledgers, reference guards and corrected two-anchor exclusions; the [independent Sun–Li theorem](https://hexagonmath.org/pdf/2612.00115v1) gives 19 witnesses plus input (20 total), with a distinct coefficient recipe. The previous integrated 22/24 and 161/175 alternatives remain available in the historical packages. The degree-eight ordinary-abc result is a separate degree restriction, not a quartic.

File sizes are decimal kB (1,000 bytes). An expanded TXT fixture is an algebraically checked polynomial member, not necessarily a certified defining member. See the [retained arithmetic inputs](docs/arithmetic_inputs.md), [current record inventory](data/record_frontier_20261203.json), and [pinned prior inventory](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/54f2e28c5b6b5df321c4f58bebb9576b570fa10b/data/record_frontier_20261203.json). The [lead review](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e5f487d52362004a8e08d50c88d489b663c5bc78/papers/pole_parameters/quotient_guard_20_21_20261207/README.md) identifies the arithmetic review limitations.

### Other hypothesis regimes

| Construction | Additional premise | Total variables | Degree and effectivity |
|:--|:--|--:|:--|
| [Folded shared cover without a square normalizer](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/244832f9dce5c83ef479517808c14102c5912dad/papers/elliptic_divisibility/folded_odd_mass_20261202/without_normalizer.md) | WM + retained Sun–Li inputs | **16** | Unrestricted; ineffective threshold; snapshot, full proof audit outstanding |
| [Lucas-free three-scale family](papers/elliptic_divisibility/mixed_pole_odd_mass_20261125/README.md) | OM with effective data | **20** | Unrestricted; effective relative to retained effective estimates |
| [Weak-abc family](papers/conditional_few_variables/six_test_sum_20261125/weak.md) | Weak abc exponent $121/100$ | **11** | $\deg F\le3{,}810{,}177$; ineffective shift |
| [Stronger weak-abc family](papers/conditional_few_variables/six_test_sum_20261125/weak.md) | Weak abc exponent $16/15$ | **11** | $\deg F\le2{,}282{,}369$; ineffective shift |

OM (bounded odd denominator mass) and WM (weighted odd denominator mass) are additional conjectural uniform arithmetic conditions on the fixed carrier, not polynomial conditions. OM implies the sufficient WM condition on the corresponding carrier subsequence. Neither is proved by the general arithmetic inputs. The 16-variable WM row is ineffective; the effective OM row is retained as a distinct regime. The two weak-abc rows require different exponents and have different degree bounds; the weaker hypothesis is not interchangeable with the smaller bound.

The two-scale [mixed-carrier all-depth amplifier](papers/elliptic_divisibility/mixed_carrier_all_depth_20261204/README.md) reduces the earlier 17-coordinate construction to 16 before two joint integer-membership tests. The [localized gcd continuation](papers/elliptic_divisibility/localized_gcd_20261204/README.md) eliminates the CRT coefficient: 15 **base coordinates before** the cost of one localized denominator-budget certificate. The [107-coordinate mixed growth circuit](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e5f487d52362004a8e08d50c88d489b663c5bc78/computation/mixed_signed_growth107_20261207/README.md) has explicit quadratic rows and ordered integer completeness but requires the unproved signed numerator/denominator odd-mass inequality with exponent $\eta>1/33$ for soundness. The [16-coordinate late multi-proximity construction](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/83a8676a39d7155cc4e209b925307a6215743ea4/papers/elliptic_divisibility/high_precision_receiver_20261207/late_multi_proximity.md) charges all depths at actual ramification places; uniform moving-prime coverage is open, including the [local rational-carrier coefficient obstruction](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e5f487d52362004a8e08d50c88d489b663c5bc78/papers/elliptic_divisibility/high_precision_receiver_20261207/rational_carrier_local_obstruction.md). Neither is an unconditional record.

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

- **6–7 December research snapshots:** the [129-variable one-conic family](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b1b71f2cfef2c67f61f8548cb56bc70c7305dd57/computation/one_conic_quartic129_20261206/README.md), Carbon's 141-variable specified rechart, and the variable-bounds chat's linear 138-variable tower culminated in the [balanced 138-variable member](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/83a8676a39d7155cc4e209b925307a6215743ea4/computation/three_label_specified138_linear_20261207/README.md). Carbon's three-label unrestricted transfer and the corrected two-anchor refinement give the reviewed 20/21-variable recipes. His [319-bit N=8 balancing](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/f4705766b5ff5336440221dc1be428cc641a98fa/computation/three_label_specified138_balanced_20261207/README.md) supersedes the older member in the coefficient-first ordering; see the [new lead audit](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/3ac8d8ba2fb3a713de1f138de42d3af75b4e22b1/docs/audits/carbon_two_anchor_20261207/README.md). See the [lead review](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/83a8676a39d7155cc4e209b925307a6215743ea4/docs/audits/carbon_and_bounds_review_20261207.md) and [107-variable mass-conditioned circuit](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/e5f487d52362004a8e08d50c88d489b663c5bc78/computation/mixed_signed_growth107_20261207/README.md). The full inherited global arithmetic audit remains outstanding.

### Source attribution and coefficient alternatives

The fixed Busy Beaver bounds for the 163-variable quartic use Elliot Glazer's agentic research notes and Version 22 manuscript, which credits its Busy Beaver estimate and receiving-source checks to an OpenAI Codex agent. The quartic itself comes from Jose Brox's scalar-point construction based on Gabe Conant's notes with Astra 6.2. The [v86 proof](papers/quartic/bb163_fixed_20261120_v86.tex) gives $t_0<2^{827}$ and a coefficient-height upper bound $\operatorname{BB}(2^{1012})$; the [v87 proof](papers/quartic/bb163_compact_record_20261120_v87.tex) sharpens these to $t_1<2^{826}$ and $\operatorname{BB}(2^{1010})$. The [two-scale specialization](papers/pole_parameters/mixed_class_simultaneous_20261125/bb_fixed_two_scale.md) gives a fixed 22-variable coefficient recipe relative to the v87 Busy Beaver index. These are relative to the cited arithmetic, geometric and compiler inputs, not computable numerical coefficient bounds.

The supplied source archives and their checksums remain preserved, including the [198-variable archive](sources/h10_quartic198/README.md) with its Gabriel Conant and ChatGPT attribution. Individual contributions, theorem versions, and review limitations are recorded in [THIRD_PARTY.md](THIRD_PARTY.md), the [arithmetic inputs](docs/arithmetic_inputs.md), and the [original attribution record](computation/coauthor_audit_v78/ATTRIBUTION.md). Original contributions are CC BY 4.0; third-party material retains its rights. See [CITATION.cff](CITATION.cff) and [CONTRIBUTING.md](CONTRIBUTING.md).

## Open problems

- Obtain smaller literal definitions without an additional mass hypothesis. The [localized gcd continuation](papers/elliptic_divisibility/localized_gcd_20261204/README.md) gives 15 base coordinates and needs only a positive-power logarithmic gain in the source denominator after a gcd charge. Adding the corresponding ratio to the existing mixed comparison poles enforces the desired depths at scalar odd primes, but an actual fixed-multiplier counterfamily has bounded global gain. Bounded-degree finite covers with cofinal completeness also cannot force an unbounded gain under their stated hypotheses. A genuinely coupled certificate using at most three further ordinary coordinates remains open. See the [mixed-carrier source](papers/elliptic_divisibility/mixed_carrier_all_depth_20261204/README.md) and [original clipped charge](papers/elliptic_divisibility/clipped_all_depth_20261203/README.md).
- Reduce the ineffective 129-variable and specified 138-variable quartics to 107 without an additional mass hypothesis. [PR #182](https://github.com/elliotglazer/diophantine-z-q/pull/182) is merged at [c0cfcbc](https://github.com/elliotglazer/diophantine-z-q/commit/c0cfcbc7ec7c1a81d63c768e5e4e99a7aef82d98). The source-access findings were cleared by a recorded administrator override after the missing passages were checked; the affected claims are not marked outside-reviewed and the acceptance is not unanimous model acceptance. The [quotient-compressed circuits](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/b42f6d449f33595e09585b3d2aeeeedba3c7c648/computation/native_quotient_compression_20261207/README.md) at widths 102–107 retain the sufficient 107-width mass exponent $\eta>1/1025$. The [genus-seven double-cover argument](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/d1060d35b43a0a907825aa48eabbcf5c3b18fa0e/papers/elliptic_divisibility/qualitative_mass_and_twist_finiteness_20261207/README.md) proves qualitative divergence of the four-contact odd mass, not that power bound. The [new twist scalar circuits](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/d1060d35b43a0a907825aa48eabbcf5c3b18fa0e/computation/input_twist_scalar107_20261207/README.md) give a 107-coordinate quartic accepting every integer and at most $O(H^{1/7500})$ nonintegers of naive height at most $H$, under the retained arithmetic inputs but no mass conjecture; a distinct 106/107-coordinate variant additionally enforces integrality at every prescribed finite set of primes, with a weaker count. The 16-coordinate [direct native detector](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/912d739bccc21e243c7fabcb8f8c100ddc186e68/papers/elliptic_divisibility/fixed_depth_twist16_20261207/direct_native.md) and [translated-window extension](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/cc4de7d8d7b6acf5d73e9ef3154256e3cd71ce07/papers/elliptic_divisibility/contact_window16_20261207/README.md) combine all-depth fixed-prime integrality and subpolynomial false-input counts; the [fixed-twist finiteness argument](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/d1060d35b43a0a907825aa48eabbcf5c3b18fa0e/papers/elliptic_divisibility/qualitative_mass_and_twist_finiteness_20261207/README.md) permits exact exclusion on any prescribed finite set of input squareclasses by increasing an ineffective anchor. None of these partial detectors proves global exactness. Carbon's direct-duplication chart reduces the 20/21-variable degrees but no mass-independent reduction of the 129-variable quartic has been established. Next: prove a uniform mass or twist-height estimate, eliminate genuinely quadratic chart coordinates, and obtain global moving-prime coverage. [Point-elimination limits](papers/pole_parameters/mixed_class_simultaneous_20261125/point_elimination_limits.md) and [proved obstructions](negative_results/README.md) delimit particular approaches, not global minima.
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
