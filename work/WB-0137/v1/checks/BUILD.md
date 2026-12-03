# Reproducing the Giuga manuscript

The six TeX source files belong in the same directory. Run pdfLaTeX three times from that directory. The bibliography is included in the source. The computation uses Python 3 with its standard library. The independently written graph verifier needs a C++17 compiler and the GMP C++ development files. The December 2 run used Python 3.12.16 and GCC 14.2.0 on Linux x86-64.

```sh
pdflatex -interaction=nonstopmode -halt-on-error SER_PROBLEMS_giuga.tex
pdflatex -interaction=nonstopmode -halt-on-error SER_PROBLEMS_giuga.tex
pdflatex -interaction=nonstopmode -halt-on-error SER_PROBLEMS_giuga.tex
```

From the directory containing the check programs, the following commands require no network or previous result files. They can be run in a clean directory containing only the six program files.

```sh
python3 giuga_bounds.py > primary.txt
python3 giuga_local_checks.py > local.txt
python3 density_check.py > density.txt
python3 tail_pair_check.py > tail_pair.txt
g++ -std=c++17 -O2 independent_graph.cpp -lgmpxx -lgmp -o verify_graph
./verify_graph > graph.txt
python3 independent_rectangle.py control
python3 independent_rectangle.py prime 475000 475000 3719 3439 > prime.txt
python3 independent_rectangle.py size 315000 43750 1600 > size.txt
```

The distributed expected files are giuga_bounds.out, giuga_local_checks.out, density_expected.txt, tail_pair_expected.txt, graph_expected.txt, prime_expected.txt and size_expected.txt in the order of the corresponding checks. The rectangle control prints “controls passed”. The main integer program computes the ten branch bounds and the rectangle checks. The independent graph compiler factors each upper vertex minus one, and the independent rectangle test enumerates the convergents of the rational slope. The local check exercises signs, Bernoulli residues, Carmichael prefixes, and a bounded search. The dense-divisor check enumerates both signed families through 300000, and includes failing controls. The ordered-pair check evaluates reciprocal weights with rational arithmetic, and a one-prime tail at R=4 makes the positive-pair conclusion fail.

The final clean document build used only the six delivered TeX files. Its PDF has 17 A4 pages, and the layout-preserving extraction of its complete text matches the filed PDF. Binary PDF dates and trailer identifiers can vary by build environment.
