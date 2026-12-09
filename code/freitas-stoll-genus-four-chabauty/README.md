# Freitas and Stoll's genus-four Chabauty step: exact arithmetic certificate

Companion to the paper *Corrected Chabauty differentials recover Freitas--Stoll's genus-four point set* (December 2026), on the
curve

    y^2 = 30x^9 + 75x^8 - 360x^7 - 300x^6 + 756x^5 + 330x^4 - 360x^3 - 60x^2 + 30x + 3

of N. Freitas and M. Stoll, *The generalized Fermat equation x^2 + y^3 = z^25* (arXiv:2506.10667v1), Section 7.

- `m4_exact_control.py` (Python 3 with python-flint 0.9.0): Cantor composition from P = [(1,12) - infinity] to 66P, checked by
  the routes 2(33P) and 65P + P; the full rational Mumford coefficients; the coefficients shifted to x = 1 + t and their 11-adic
  valuations; the Newton sums; the coefficients of the differentials x^j dx/2y on the disc of (1,-12); the logarithm of 70P
  modulo 121, for the correct integral and for the integrated-then-multiplied expression of the published program; every point of
  the curve over F_11 with its Kummer characters; and the restriction to three residue discs. It writes `m4_exact_results.json`.
- `m4_independent_control.py` (SymPy 1.14.0): a second implementation that takes the seven Newton sums as input, expands and
  integrates the differentials, and computes the square characters by determinants of multiplication matrices. It writes
  `m4_independent_results.json`. It is not a second Cantor or Selmer computation.
- `m4_rank_bound.magma`: Freitas and Stoll's two-Selmer computation for the Jacobian. It was run on 9 December 2026 through the
  online Magma calculator (Magma 2.30-1, default rigorous class-group bounds, no GRH flag); the raw response is
  `m4_rank_bound_response.json` (two-Selmer invariants [2, 2], rational two-torsion [2], so rank at most 1).
- `requirements.txt`: the pinned Python packages.

To replay:

    python -m pip install -r requirements.txt
    python m4_exact_control.py
    SYMPY_GROUND_TYPES=python python m4_independent_control.py m4_independent_results.json

Written by GPT-6 Astra (OpenAI), ChatGPT Pro mode, on 9 December 2026. Claude Opus 5.5 (Anthropic) at effort max replayed
`m4_exact_control.py` the same day with python-flint 0.9.0 and obtained the same certificate. The programs check finite
arithmetic only; the bound on the infinite tail of the logarithm and the uniqueness in each residue disc are proved in the paper.

Dedicated to the public domain under CC0 1.0.
