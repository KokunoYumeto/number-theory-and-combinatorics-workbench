# Building the paper

Run the following three times in the directory containing the manuscript.

```sh
pdflatex -interaction=nonstopmode -halt-on-error SER_PROBLEMS_oddperfect.tex
```

The engine used was pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian). The manuscript contains its bibliography and all tables. The final typeset log has zero overfull boxes and zero unresolved citations or references. It contains the TeX installation's amsmath notice about its imported definition of `\atop`. The 31 pages were rendered with Poppler and visually inspected.

## Reproducing the arithmetic

Use a 64-bit Linux x86-64 C++17 toolchain with the GCC 80-bit x87 long-double type (64 significand bits), MPFR 4 ABI (`libmpfr.so.6`), GMP's development header, and Python 3.12 with mpmath 1.3.0 and SymPy 1.14.0. All parameters are in the deliverable. The calculation requires no download. The final `output` directory may be put outside the source tree.

```sh
cd checks
sh reproduce.sh output
python3 referee_grids.py
```

The first command sequence builds a segmented count of all primes through 10¹⁰ and regenerates every input enclosure and all the numerical claims. The last program is the separate referee's binary64 calculation that reads the printed TeX tables one directory up. Its absolute values are compared against the rigorous integration enclosures. The archived prime-block table in `expected/blocks.tsv.gz` expands to `output/blocks.tsv`. On the same platform the other generated text files can be compared directly with the files of the same name in `expected/`. Generated binaries are machine specific and are not part of the delivery.

The main numerical theorem uses the 4,000,000-term squarefree sieve and 40 ranges in `support_denominators.py` and `support_bounds.py`. The same thresholds have an independent directed Decimal implementation in `independent_support_grid.py`; its raw output is in the expected directory. A separate calculation for the first family, `independent_support.py`, proves the weaker exp(60). The large common-progression calculation above reproduces the complementary estimate. The build script runs all four newer programs as well.
