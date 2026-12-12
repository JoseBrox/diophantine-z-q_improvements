# Restricted exploratory searches

These source snapshots accompany the [selector note](../selector24_20261212.md). The C++ programs enumerate bounded models of the valuation profiles and denominator choices. The three rank searches use arithmetic over the inert residue field at 5. Their optional arguments are the start and end indices in the moving-block list and the number of examples printed per retained block. The smoke receipts cover the first block.

The symmetric weighting replay uses the degree and depth bounds written in the command below. Its [receipt](replay_symmetric_20261212.txt) gives the finite counts from the accompanying source. The receipt is for this explicit run configuration. It replaces the unlabeled scratch log.

Run from this directory with a C++17 compiler and Bash.

    auxiliary_build=$(mktemp -d)
    g++ -std=c++17 -O3 gate24_symmetric_20261212.cpp -o "$auxiliary_build/symmetric"
    for gauge in 0 2; do
      for mode in $(seq 0 8); do
        "$auxiliary_build/symmetric" "$gauge" "$mode" 1 2 0 "$gauge" 2>&1 | sed "s/^/$gauge $mode  /"
      done
    done | diff -u replay_symmetric_20261212.txt -
    for search in gate24_rank gate24_rank2 gate24_rank3; do
      g++ -std=c++17 -O3 "${search}_20261212.cpp" -o "$auxiliary_build/$search"
      "$auxiliary_build/$search" 0 1 1 2>&1 | diff -u "${search}_smoke.txt" -
    done
    rm -r "$auxiliary_build"

The exact Python selector tests are in the [main reproduction commands](../../README.md).
