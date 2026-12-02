# Polynomial presentations of the integers over the rationals

[Overview](#overview) · [Contributors and citation](#contributors-and-citation) · [Representations](#current-constructions) · [Undecidability](#fewest-variables-currently-recorded-for-undecidability) · [Models](#current-complexity-records-for-diophantine-models) · [Interpretations](#current-complexity-records-for-diophantine-interpretations) · [History](#research-history) · [Number fields](#number-field-results) · [Open problems](#open-problems) · [Verification](#reproduction)

## Overview

- **Diophantine representation (literal definition):** an integer polynomial $F$ such that

  $$
  x\in\mathbb Z\iff\exists y_1,\ldots,y_m\in\mathbb Q:\ F(x,y_1,\ldots,y_m)=0.
  $$

  This recognizes the actual rational input $x$ as an integer.
- **Diophantine model:** a Diophantine domain $D\subseteq\mathbb Q^d$ in bijection with $\mathbb Z$, whose addition and multiplication graphs are Diophantine. The codes need not be literal integers.
- **Diophantine interpretation:** a Diophantine domain $D$, a Diophantine equivalence relation $\sim$, and saturated Diophantine arithmetic graphs such that $D/{\sim}\cong(\mathbb Z,+,\times)$. An integer may have multiple codes.
- **Undecidability:** Hilbert's tenth problem over $\mathbb Q$ asks for an algorithm deciding whether an integer polynomial has a rational zero. A bounded-variable result establishes undecidability for fixed arity, with the integer instance encoded in the coefficients.

$$
\text{literal definition}\Longrightarrow\text{model}\Longrightarrow
\text{interpretation}\Longrightarrow\text{undecidability of }\mathrm{H10}(\mathbb Q).
$$

A model or interpretation need not supply a Diophantine bridge from a rational input to its integer code; undecidability alone does not establish literal definability.

**Main results.** Under the retained arithmetic premises, we obtain literal definitions in 161 variables at degree four and 22 at unrestricted degree, with a separate 20-variable shared-cover family under its own premises. With an additional weighted odd-mass premise (WM), implied by the earlier conjectural OM condition on the same carrier, the Sun–Li/Lucas-free route gives 16 variables. Under ordinary rational abc the bounds are 52 and 11. The leading general model and interpretation have ambient ring complexities 137 (quartic) and 19 (unrestricted); the leading undecidability transfers use 508 and 47 unknowns. These are construction upper bounds, not proven minima. All arithmetic and effectivity qualifications below are essential.

## Contributors and citation

This repository belongs to the ℤℚ Diophantine Project, which uses the collective agentic notes from Stefan Baranczuk, Jose Brox, Gabe Conant, Sohail Farhangi, James Freitag, Elliot Glazer, Jennifer Park, and Caroline Terry. The main repository for the project is [Elliot Glazer's](https://github.com/elliotglazer/diophantine-z-q).

This repository includes updated results and more related work: polynomial witnesses of unrestricted degree but lower number of variables, results conditional on the abc conjecture, etc.

Cite this work as "ℤℚ Diophantine Project contributors. *ℤ is Diophantine in ℚ*. 2026. https://github.com/elliotglazer/diophantine-z-q". If you want to include any of the related results specific to this repository, please add "https://github.com/JoseBrox/diophantine-z-q_improvements" to the end of the reference.

## Current constructions

**Diophantine representations of $\mathbb Z$ in $\mathbb Q$.** Counts include the input $x$. We minimize total variables, then total degree, then coefficient height. A specified construction fixes its parameters relative to the stated effective inputs; an ineffective family requires a sufficiently large fixed parameter but does not certify a particular numeral.

| Construction | Additional height hypothesis | Total variables | Degree | Parameters and arithmetic qualifications | Expanded TXT size (kB) |
|:--|:--|--:|:--|:--|--:|
| [Shared-cover family](papers/pole_parameters/sun_li_shared_cover_20261202/cubic_and_transfers.md) | No added abc | **20** | Unrestricted; bound unevaluated | Source-specific carrier, five-contact height, fixed-length prime patterns, pointwise 2-converse/finiteness and BB v2 inputs; ineffective $M$ | — |
| [General selective mixed-class family](papers/pole_parameters/mixed_class_simultaneous_20261125/selective.md) | No added abc | **22** | Unrestricted; bound unevaluated | Retained mixed-class criterion; ineffective threshold | — |
| [Specified mixed-class polynomial](papers/pole_parameters/mixed_class_simultaneous_20261125/selective.md) | No added abc | **24** | Unrestricted; bound unevaluated | $L=171033187$; retained effective inputs | — |
| [General projective-contact family](computation/projective_contacts_20261126/README.md) | No added abc | **161** | **4, exact** | 135 quadratic squares; ineffective threshold | — |
| [Specified projective-contact polynomial](computation/projective_contacts_20261126/README.md) | No added abc | **175** | **4, exact** | $C=331^{21}$; 147 squares, 3196 monomials, 802-bit coefficient height | [73.080](computation/projective_contacts_20261126/expanded175.txt) |
| [Reciprocal-trace family](papers/conditional_few_variables/six_test_sum_20261125/asymmetric_degree.md) | Ordinary rational abc | **11** | **≤ 304,001** | Sufficient odd shift; ineffective threshold; [direct reciprocal variant](papers/pole_parameters/sun_li_shared_cover_20261202/cubic_and_transfers.md) | — |
| [Denominator-sensitive quartic](computation/denominator_radical52_20261125/README.md) | Ordinary rational abc | **52** | **4, exact** | 42 squares, 785 monomials; sufficiently large $B\equiv1\pmod8$ | [11.146](computation/denominator_radical52_20261125/expanded-B1.txt) (fixture only) |

A fixture is an algebraically checked polynomial member, not necessarily a certified defining member. BB in the pole constructions refers to Bhargava–Burungale. See [retained arithmetic inputs](docs/arithmetic_inputs.md).

### Other hypothesis regimes

| Construction | Additional premise | Total variables | Degree and effectivity |
|:--|:--|--:|:--|
| [Folded Lucas-free shared cover without a square normalizer](papers/elliptic_divisibility/folded_odd_mass_20261202/without_normalizer.md) | WM (implied by OM), retained Sun–Li arithmetic inputs | **16** | Unrestricted; ineffective threshold |
| [Lucas-free mixed-pole family](papers/elliptic_divisibility/mixed_pole_odd_mass_20261125/README.md) | Conjectural bounded odd denominator mass (OM) | **18** | Unrestricted; ineffective threshold |
| [Lucas-free three-scale family](papers/elliptic_divisibility/mixed_pole_odd_mass_20261125/README.md) | OM with effective data | **20** | Unrestricted; effective relative to retained effective estimates |
| [Weak-abc family](papers/conditional_few_variables/six_test_sum_20261125/weak.md) | Weak abc exponent $121/100$ | **11** | $\deg F\le3{,}810{,}177$; ineffective shift |
| [Stronger weak-abc family](papers/conditional_few_variables/six_test_sum_20261125/weak.md) | Weak abc exponent $16/15$ | **11** | $\deg F\le2{,}282{,}369$; ineffective shift |

Neither WM nor OM is proved by the general arithmetic inputs. The 16-variable construction uses a different set of retained arithmetic inputs from the 18-variable one, which is preserved. No non-mass bound changes.

## Fewest variables currently recorded for undecidability

Only existential rational unknowns count. The instance parameter is in the coefficients; each transfer retains its stated fixed integer source and arithmetic premises.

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

See the [undecidability track](undecidability/README.md) for all source qualifications and alternatives. The mixed-class and independent-pole unrestricted bounds use the accepted ten-integer source.

## Current complexity records for Diophantine models

A model codes each integer by one tuple of rationals. The [refined optimization protocol](models/optimization_protocol.md) orders candidates lexicographically by (1) ambient ring complexity $C_{\rm ring}=\max(N_D,N_{=},N_+,N_\times)$, (2) solution-preserving uniform translation bounds $N_T(k,L)$, (3) maximum total degree, and (4) coefficient and presentation complexity. All free code coordinates and all existential witnesses count. Every operation must reject invalid representatives. Ordinary equality is implicit for injective codes; genuine quotient interpretations require an ambient equality certificate. These are construction upper bounds, not proven minima. Separate degree and arithmetic/effectivity regimes are retained.

The full profile is $(d;N_D,N_{=},N_+,N_\times;\deg)$. A dash indicates implicit tuple equality, and UD indicates an exact unrestricted-degree finite-algebra prescription whose numerical degree bound has not been evaluated. The following tables use strict ambient graphs.

| Regime | Quartic profile | $C_{\rm ring}$ | Unrestricted profile | $C_{\rm ring}$ |
|---|---|---:|---|---:|
| General, retained arithmetic inputs | $(3; 8, -, 35, 137; 4)$ | **137** | $(2; 3, -, 7, 19; \mathrm{UD})$ | **19** |
| Specified general parameters | $(3; 8, -, 35, 152; 4)$ | **152** | $(2; 3, -, 7, 21; \mathrm{UD})$ | **21** |
| Ordinary rational abc | $(1; 52, -, 99, 99; 4)$ | **99** | $(1; 11, -, 15, 15; \mathrm{UD})$ | **15** |

### Uniform translation bounds

A translation must preserve the solution set on the original code tuples, including every representative in a quotient. The integer equation is specified by a circuit with $k$ original inputs and at most $L$ binary arithmetic gates. Let $L_\times$ count multiplication gates. The [translation proofs](models/translation_20261202.md) give the following bounds (for $k\ge1$):

| Regime | Quartic $N_T(k,L)$ | Unrestricted $N_T(k,L)$ |
|---|---|---|
| General | $8k+131L$ | $2(k+L)+12L_\times+1$ |
| Specified | $8k+146L$ | $\min(2(k+L)+14L_\times+1,4k+9)$ |
| Ordinary abc | $98\lfloor k/2\rfloor+52(k\bmod2)+L$ | $13\lfloor k/2\rfloor+10(k\bmod2)+1$ |

One may replace $L_\times$ by $L$. The general unrestricted $4k+7$ per-input existence bound is not a uniformly specified algorithm for varying input polynomial. Specified algorithms are computable relative to their retained effective inputs. See the [optimization protocol](models/optimization_protocol.md), [translation proofs](models/translation_20261202.md), [model audit](models/README.md) and [full profiles](models/records_20261202.json).

## Current complexity records for Diophantine interpretations

Equality and arithmetic must work for every representative of a class. A model is an interpretation with singleton classes.

| Regime | Quartic profile | $C_{\rm ring}$ | Unrestricted profile | $C_{\rm ring}$ |
|:--|:--|--:|:--|--:|
| General, retained inputs | $(3;8,11,35,137;4)$ | **137** | $(2;3,5,7,19;\mathrm{UD})$ | **19** |
| Specified general parameters | $(3;8,11,35,152;4)$ | **152** | $(2;3,5,7,21;\mathrm{UD})$ | **21** |
| Ordinary rational abc | $(1;52,-,99,99;4)$ (identity model) | **99** | $(1;11,12,15,15;\mathrm{UD})$ | **15** |

The noninjective constructions attain the same leading bounds, except for the ordinary-abc quartic; a strict quotient advantage over the best injective model is not established. The preceding uniform translation bounds hold with saturation on representatives. See the [interpretation manuscript](interpretations/README.md).

Under the alternative convention counting arithmetic relations only relative to a previously certified domain, the best recorded bounds are 137/152/52 (quartic) and 19/21/11 (unrestricted) in the general/specified/ordinary-abc regimes. The tables above use strict ambient graphs.

## Research history

Detailed derivations and historical tables live in their respective proof and audit files. The [full earlier README](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/f69e435c781721998be6f220c82c9f57535e8d5c/README.md) remains available as a pinned historical snapshot.

- **17 November:** [v71](docs/results_20261117_v71.md), [v72](docs/results_20261117_v72.md), [v73](docs/results_20261117_v73.md), [v74](docs/results_20261117_v74.md) and [v75](docs/results_20261117_v75.md) exact constructions culminated in the 193-variable quartic; see [historical results JSON](data/results_20261117_v75.json).
- **19–20 November:** the notes of Gabe Conant with Astra 6.2 supplied reductions $193\to165$, $229\to180$, $68\to62$ and $13\to11$. Subsequent work obtained 163/179 general quartics and the 56-variable abc quartic. See the [v78 audit](docs/results_20261119_v78.md), [v82 records](data/results_20261120_v82.json), and [original source attribution](computation/coauthor_audit_v78/ATTRIBUTION.md).
- **20–23 November:** the [expanded-size audit](docs/busy_beaver_and_expanded_sizes_20261120_v84.md), Busy Beaver coefficient bounds, and [Bhargava–Burungale v2 audit](docs/results_20261123_v88.md) developed coefficient envelopes and reduced the five unrestricted-degree ceilings; see [results JSON](data/results_20261123_v88.json) for the dated v88 records.
- **24–27 November:** direct BB-native pole replacements, shared mixed classes, projective contacts and denominator-sensitive reciprocal detectors gave 22/24 and 161/175 general literal constructions, and 11/52 under ordinary abc. The [reciprocal product](papers/conditional_few_variables/six_test_sum_20261125/final.md) and [unequal-contact bound](papers/conditional_few_variables/six_test_sum_20261125/asymmetric_degree.md) reduced the eleven-variable ceiling to 304001. The undecidability [v155 compiler](docs/results_20261125_v155.md) reached 508/540/286; the [v156 S-unit obstruction](docs/results_20261127_v156.md) rules out a particular seven-certificate merger.
- **2 December:** the [compressed elliptic charts](models/compression_20261202/README.md), [torsion and residual transfer](models/torsion_20261202/README.md), and [shared numerator](models/shared_numerator_20261202/README.md) gave the current model profiles. The [mixed-pole instance transfer](undecidability/direct_index_mixed_poles_20261202/README.md) gave 47/49. The [Sun–Li source audit](papers/pole_parameters/sun_li_shared_cover_20261202/README.md) and [cubic Pell continuation](papers/pole_parameters/sun_li_shared_cover_20261202/cubic_and_transfers.md) retain 20 total variables (19 witnesses), reduce contact positions from 21 to 9, reciprocal factors from 82 to 49, Pell residual degree from 22 to 3, and comparison precision tag from 528 to 37. The direct reciprocal gate transfers to the existing abc family with no increase in degree or variables. The general shared-cover transfer is local only. The [folded Lucas-free theorem](papers/elliptic_divisibility/folded_odd_mass_20261202/README.md) combines the earlier 18-variable OM route with the coefficient-five cover, a new scale and an adjustable square normalization: 17 total coordinates under WM and the Sun–Li inputs, with 128 exact Selmer boundary certificates. The [normalizer-free continuation](papers/elliptic_divisibility/folded_odd_mass_20261202/without_normalizer.md) proves 16 total coordinates under the same WM and Sun–Li premises, with 40 detector factors. It proves a quadratic-order full denominator-mass bound for two ordinate weights without WM, but the odd-depth realization remains unresolved.

### Attribution and coefficient bounds

The 163-variable quartic is Jose Brox's scalar-point construction based on the notes of Gabe Conant with Astra 6.2. The fixed Busy Beaver bounds use Elliot Glazer's agentic notes and Version 22 manuscript, which credits its Busy Beaver estimate and receiving-source checks to an OpenAI Codex agent. The [v86 proof](papers/quartic/bb163_fixed_20261120_v86.tex) gives $t_0<2^{827}$ and a coefficient-height upper bound $\operatorname{BB}(2^{1012})$; the [v87 proof](papers/quartic/bb163_compact_record_20261120_v87.tex) sharpens these to $t_1<2^{826}$ and $\operatorname{BB}(2^{1010})$. These are relative to the cited arithmetic, geometric and compiler inputs, not computable numerical coefficient bounds.

The earlier [198-variable archive](sources/h10_quartic198/README.md) retains its Gabriel Conant and ChatGPT attribution. Original supplied archives and checksums are preserved. For individual contributions and third-party theorem versions (including Sun, Jaswal and Bhargava–Burungale), see [THIRD_PARTY.md](THIRD_PARTY.md) and [arithmetic inputs](docs/arithmetic_inputs.md). Original project contributions are CC BY 4.0; third-party material retains its rights. See [CITATION.cff](CITATION.cff) and [CONTRIBUTING.md](CONTRIBUTING.md).

## Number-field results

Here $K$ is a number field of degree $d=[K:\mathbb Q]$. Counts include input coordinates; all rows retain the detailed arithmetic inputs of the linked proof.

| Construction | Additional premise | Variables |
|:--|:--|--:|
| [Rational subfield of $K$](papers/number_fields/torsion_parameter_rationality_20261124/README.md) | Six-point height (abc over $K$ suffices); stable positive rank of some elliptic curve over $\mathbb Q$ | **9** |
| [Joint rationality](papers/number_fields/torsion_parameter_rationality_20261124/README.md) | Same, for $k$ inputs | $7k+2$ |
| [Rational integers in $K$](papers/number_fields/ambient_selective_detector_20261124/README.md) | Ordinary abc over $K$; stable positive rank | **54** |
| [Ring of integers of $K$](papers/number_fields/ambient_selective_detector_20261124/README.md) | Same | $15d+39$ |
| [No quadratic subfield](papers/number_fields/ambient_selective_detector_20261124/README.md) | Same; $K$ contains no quadratic subfield | $48$ / $15d+33$ |
| [Original carrier](papers/number_fields/carrier_rank_stability_20261124/README.md) | Ordinary abc over $K$; disjoint from $\mathbb Q(\sqrt2)$; original carrier rank stable in the compositum | $11$ / $3d+8$ |
| [Real cyclotomic cubics, conductors 7 and 9](papers/number_fields/cubic_carrier_stability_20261124/README.md) | Ordinary abc over $K$; carrier-specific rank premise proved | **11 / 17** |
| [Gaussian-module alternative](papers/number_fields/gaussian_carrier_transfer_20261124/README.md) | Ordinary abc over $K=\mathbb Q(i)$; rank two over $\mathbb Q(\sqrt2,i)$ proved | **18 / 14** |

Paired counts are for rational integers and the full ring of integers respectively.

## Open problems

- Bypass WM in the 16-variable folded construction; the full-depth estimate alone does not provide the odd-mass input. Reduce the non-WM shared-cover family to 19 total variables by proving a one-parameter terminal pole realization on the *actual* prepared inputs. The zero-parameter specialization fails on a broader prepared domain.
- Remove an independent Pell comparison point. Fixed-word identification with cofinal selected-prime preparation is obstructed; a different algebraic correspondence or selection order is needed.
- Complete the shared-cover transfer to the older general families: the local sign implication is proved, but the dyadic class, active depths and global Selmer realization are not.
- Obtain effective thresholds and independently audit all retained arithmetic inputs. Prove or disprove OM, rather than silently treating it as established.

See the [cross-track transfer queue](docs/model_transfer_queue.md), [negative results](negative_results/README.md), and [model research strategies](models/strategies_20261202.md). No open target is counted as a record.

## Reproduction

Exact coefficient specifications, certificates and proof dependencies are linked above. The [verification workflow](.github/workflows/verify.yml) runs the checked constructions; the [publication manifest](MANIFEST.json) records file sizes and hashes. For the shared-cover calculations and the main verification suite, run:

```sh
python -B papers/pole_parameters/sun_li_shared_cover_20261202/check.py
python -B papers/pole_parameters/sun_li_shared_cover_20261202/check_cubic_transfers.py
python -B scripts/verify.py --full
```

Exact finite checks verify the algebraic identities, local matrices and ledgers. They do not independently establish the external arithmetic hypotheses.
