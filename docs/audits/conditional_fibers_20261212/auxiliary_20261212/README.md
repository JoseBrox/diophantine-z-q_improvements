# Auxiliary audits of the 12 December constructions

This package records the fixed-base obstruction, an earlier norm quartic, and three local or structural audits. The reference snapshot is `765f4a45dcd7874fd78927cdc09144afb2dbf162`. The record at that snapshot remains 37 quartic variables and 25 sextic variables conditional on Alpöge's, and 11 unrestricted variables at degree at most 12,545 under the stated assumptions. Each count includes the input. [Pinned project summary](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/765f4a45dcd7874fd78927cdc09144afb2dbf162/README.md) · [Retained inputs](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/765f4a45dcd7874fd78927cdc09144afb2dbf162/docs/arithmetic_inputs.md)

| Item | Result and scope | Materials |
| --- | --- | --- |
| Three witnesses on the common-scale base | A dominating component that rationally reconstructs the two target square roots has one squareclass for `ab` on its dense open. This applies to quadrics in the six fixed physical entries and three auxiliary variables. | [Corrected proof](common_scale/corrected/double-cover-obstruction-20261212.md) · [Independent audit](common_scale/audit.md) · [Exact receipt](common_scale/no_go6_exact.json) |
| Alternate 40-variable norm quartic | The conditional construction uses a direct Bhargava–Burungale norm and an ordered lift on the balanced affine source. It is an earlier alternative to the smaller quartic. The numerical expansions are illustrative. | [Proof](alternate_norm40/norm40-20261212.md) · [Independent audit](alternate_norm40/audit.md) · [Expansion](alternate_norm40/independent_norm40.json) · [Terminal witnesses](alternate_norm40/norm40_terminal.json) |
| Cubic sextic chart | The cubic chart recovers the moving and reference points, including zero abscissae and tangencies. A compatible cubic gate and the full comparison budget for the proposed assignment test remain open. | [Chart and audit](cubic_sextic/audit.md) · [Exact receipt](cubic_sextic/cubic_sextic_chart.json) |
| Asymmetric moving chart | A full slope match makes the (u=0) branch manageable by Mordell–Lang and the mod-11 trace guard. The shift choice is qualitative. The remaining valuation cases for that earlier gate are open. | [Carrier note](asymmetric_guard/moving_asym_20261212.md) · [Guard proof](asymmetric_guard/audit.md) · [Mod-11 receipt](asymmetric_guard/asymmetry_zero_guard11.json) |
| Eleven unrestricted variables | The cubic shift gives the degree ceiling 12,545 under the stated hypotheses. The review accounts for the ten base coordinates and their selector and states the scope of the earlier elimination barriers. | [Independent audit](unrestricted11/audit.md) · [Checker receipt](unrestricted11/check_shift.txt) |

## Provenance

The Astra 6.3 conics agent wrote the corrected common-scale proof, its finite checks and the alternate norm construction and compiler. The Astra 6.3 carrier agent developed the asymmetric chart and its leading trace. The lead proposed the cubic sextic chart and coordinated the guard question. The Sol 6.2 auxiliary verifier developed the full-match guard, reviewed the constructions and wrote the independent replays. The unrestricted construction retains the contributors identified in its source. The balanced and smooth parents retain their credits, including the paired points of Gabe Conant with Astra 6.2. [Balanced parent](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/765f4a45dcd7874fd78927cdc09144afb2dbf162/papers/conditional_few_variables/balanced_quartic41_20261212/affine.md) · [Smooth parent](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/765f4a45dcd7874fd78927cdc09144afb2dbf162/papers/conditional_few_variables/smooth_trace38_20261212/README.md) · [Unrestricted source](https://github.com/JoseBrox/diophantine-z-q_improvements/blob/765f4a45dcd7874fd78927cdc09144afb2dbf162/papers/conditional_few_variables/eight_lines_20261212/shift.md)

The corrected obstruction proof and original checker retain their exact source bytes. Their historical pointers resolve to the accompanying [degree-four note](common_scale/open.md) and [curve test](common_scale/terminal_obstruction.md). The alternate norm proof has a spacing correction to the group multiple in the lift. The original checker is unchanged. The polynomial and local-witness checks test the stated identities and their illustrative fixtures. The conditional constructions retain their external arithmetic inputs and their published effectivity scope. [Sun v5](https://arxiv.org/html/2610.20691v5) · [Bhargava–Burungale v2](https://arxiv.org/html/2611.16130v2)

## Reproduction

Run from this directory with Python 3.12 and SymPy 1.14. The package runner compares every command with its saved output and checks the copied source hashes. The saved replay passed all ten commands from a temporary copy. [Replay receipt](replay.json)

```sh
python -B replay.py
```

The individual commands use only the files in this directory and the Python dependencies just listed.

```sh
python -B common_scale/corrected/check_double_cover_20261212.py
python -B common_scale/no_go6_exact.py
python -B common_scale/no_go6_line.py
python -B alternate_norm40/verify_norm40_20261212.py
python -B alternate_norm40/independent_norm40.py --compare
python -B alternate_norm40/norm40_terminal.py
python -B cubic_sextic/cubic_sextic_chart.py
python -B asymmetric_guard/isogenous_guards11.py
python -B asymmetric_guard/asymmetry_zero_guard11.py
python -B unrestricted11/check_shift.py
```

The independent common-scale replay also checks an explicit line-wise model of projection degree four and projective degree eight. This example explains why the global fixed centre is essential. The unrestricted checker confirms the degree ledger and signed-depth cases. The determinant itself remains unexpanded. [Curve example](common_scale/no_go6_line.json) · [Unrestricted audit](unrestricted11/audit.md)
