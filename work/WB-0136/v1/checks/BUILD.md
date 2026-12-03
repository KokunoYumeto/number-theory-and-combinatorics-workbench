# Build and verify the paper

The typeset source is SER_PROBLEMS_frankl.tex. It has no local LaTeX inputs. All references are in its bibliography; the BibTeX catalogue is provided for registration.

From this directory, in a functioning TeX Live installation, run the following twice (or use latexmk). The release used pdfTeX 3.141592653-2.6-1.40.26, TeX Live 2025/dev/Debian.

```sh
pdflatex -interaction=nonstopmode -halt-on-error SER_PROBLEMS_frankl.tex
pdflatex -interaction=nonstopmode -halt-on-error SER_PROBLEMS_frankl.tex
```

The release is 16 pages. The final log reports zero overfull boxes and no undefined references or citations. All pages were rasterized with Poppler and inspected. The proof reading checked light and extreme examples, the hypotheses on minima, the first variations and the integer constants separately.

## Grid proof in Theorem 1.1

Use Python 3.12 and a C++17 compiler with signed 128-bit integer support. OpenMP is optional. Start in a fresh directory containing the files in checks/. The following commands generate the directed ordinates and run the exact vertex test over all orbit pairs, for each of the two theorem rows.

```sh
g++ -O3 -std=c++17 -fopenmp SER_PROBLEMS_grid_verify.cpp -o grid
for row in low-field high-frequency; do
  python SER_PROBLEMS_grid_values.py "$row"
  OMP_NUM_THREADS=8 ./grid "$row"
done
```

The second replay computes the ordinates with an independently implemented 60-term logarithm and checks positivity of the restricted quadratic by its Bernstein coefficients. It includes degenerate mixing intervals and equal-mean atom pairs.

```sh
g++ -O3 -std=c++17 -fopenmp SER_PROBLEMS_grid_second.cpp -o second
for row in low-field high-frequency; do
  python SER_PROBLEMS_grid_second_values.py "$row"
  OMP_NUM_THREADS=8 ./second "$row"
done
python SER_PROBLEMS_decisive.py
```

Both replays report zero failures and exactly 6,524,776,814 and 6,527,013,045 admissible pairs. The definition-level controls test both target frequencies on 4,642 families and all interior chord bounds. The first generator/verifier pair also accepts original and extended, the two precursor N=256 cases developed independently by the statement-only reader. These generate fresh values.dat before each run and give the expected counts in the result JSON.

## Archival two-rectangle proof


Use Python 3.12 or newer; the interval programs use only the Python standard library. From a fresh directory, copy the files in checks/ with extensions .py, .c and .bin. The JSON file contains release results for comparison. Run in that fresh directory:

```sh
python SER_PROBLEMS_decisive.py
python SER_PROBLEMS_replay_pairs.py
```

The first command checks 4,642 labelled families, the fair-bit obstruction and the distinct pair witnesses. The second reconstructs both quadtrees, verifies every terminal bound with 80-bit outward rounding and 60 terms in the logarithm expansion, and writes one JSON record for each. The diagonal tree has 11,818 leaves at maximum depth 10 and minimum lower numerator 14053636829139091671. The other tree has 276,766 leaves at maximum depth 13 and minimum lower numerator 12089544413292726029. Both use denominator 2^80. The threshold numerator is 12089258196146291748. All leaves pass, including those adjoining the half-mean boundary.

For a regeneration, from the fresh directory run:

```sh
python SER_PROBLEMS_certify_pairs.py D O
python SER_PROBLEMS_cover.py
python SER_PROBLEMS_replay_pairs.py
```

The producer uses 32 logarithm terms and writes the long JSONL subdivision records. The packer outputs trees of 591 and 3,010 bytes. The replay recomputes every arithmetic bound; stored numerical lower bounds are not trusted. Volatile elapsed-time fields vary. Compare tree-file and program hashes, aggregate counts and results against checks/SER_PROBLEMS_verified_results.json.

## Size-polynomial census

The full enumeration needs Python 3.12, SymPy (release tested with 1.14.0), an x86 C compiler supporting -mpopcnt and access to the original authors’ pinned C generator. Run from the fresh directory:

```sh
python SER_PROBLEMS_census.py
```

The program retrieves https://cs.uwaterloo.ca/journals/JIS/VOL21/Brinkmann/ucs.c and verifies its SHA-256 before compilation. The source is not redistributed. Two guarded substitutions restrict a conversion loop to the valid subset masks at smaller n and give a legacy function parameter its explicit int type. They do not change the canonical generation algorithm. The temporary directory is removed on exit. The separate C program checks each family and builds the rank-profile histogram directly from the binary stream. The JSON output gives the six rows of Proposition 10.1, with all three unweighted sign counts. The final line reads “Distinct monic irreducible factors: 21234”. No step enumerates seven-point families.
