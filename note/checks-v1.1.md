# Finite checks for the integrated draft 1.1

The `note/` directory contains the PDF, its standalone LaTeX source, the Python checker, this guide and the expected output in `checks.txt`. It uses the numbering of draft 1.1.

## Reproduction

Run the following from the `note/` directory (or run `python3 note/check-power-magmas.py` from the repository root). The checker uses Python 3.10 or later and the standard library. Leave assertions enabled. All tables are labelled and all computations are deterministic.

```sh
python3 check-power-magmas.py
```

To typeset the paper, run `pdflatex power-magmas-v1.1.tex` twice from `note/` with the packages in the preamble available. There are no external figures or bibliography files.

## What the counts measure

For each table, a formula succeeds only if all its inputs are classified correctly. Each column is counted separately. For instance, the two inclusion columns do not require Top to define the universe. The two estimates for inclusion concern different formulas, so the finite success sets need not be nested.

| Size | Tables | Top (1) | Inc3 (2) | Inc2 (11) | φ (8) | ψ₁ (12) | ψ₂ (12) | ψ₃ (12) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 16 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 19,683 | 2,550 | 678 | 58 | 240 | 130 | 2,036 | 3,408 |

The digits in Inc3 and Inc2 denote quantifier rank. Formula (2) contains four quantifier occurrences. The script builds the complete multiplication table on nonempty subsets encoded as bit masks. At each input A it records the pairs (X,Y) that pass the relevant test. Inclusion of the recorded sets implements the universal implication. For (11) only pairs passing the common guard G(XY) count.

The checker also verifies the three-point example of Section 2 using ordinary sets. When Top or the guard has the asserted interpretation, the corresponding pairwise inclusion test is cross-checked against separation of each point from its complement. For d = 1, 2, 3, the universal singleton test is checked against the greatest fixed set when the guard and existence hypotheses of (13) hold.

## Conditional tail in (14)

For each n and d below, use a fixed distinct history with row indices 0 through d−1. Prescribe the diagonal at i to be i+1 for i < d−1. Enumerate every completion of the d rows. Record the size of the stable image under the composition. Compare each tail with the right hand side of (14) by rational arithmetic.

| n | d | Completions | Size 1 | Size 2 | Size 3 | Size 4 |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1 | 27 | 9 | 12 | 6 | — |
| 3 | 2 | 243 | 135 | 96 | 12 | — |
| 3 | 3 | 2,187 | 1,539 | 624 | 24 | — |
| 4 | 2 | 16,384 | 7,168 | 6,912 | 2,160 | 144 |
| 4 | 3 | 1,048,576 | 606,208 | 387,072 | 54,432 | 864 |

The script prints histograms of exact sizes. Tail counts are sums of the histogram entries from the specified size upwards. The checks do not test asymptotic rates, formally verify the proofs, or establish priority.
