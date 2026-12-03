# Build and check

From this directory run pdfLaTeX (TeX Live 2025/dev or a compatible installation) three times on SER_PROBLEMS_squarefree.tex with the options below. The bibliography is in the TeX file. No BibTeX pass, figure files or network connection are needed.

```sh
pdflatex -interaction=nonstopmode -halt-on-error SER_PROBLEMS_squarefree.tex
pdflatex -interaction=nonstopmode -halt-on-error SER_PROBLEMS_squarefree.tex
pdflatex -interaction=nonstopmode -halt-on-error SER_PROBLEMS_squarefree.tex
python3 checks/verify.py
```

The rational-enclosure and coefficient output matches checks/expected.txt. Python uses only the standard library.
