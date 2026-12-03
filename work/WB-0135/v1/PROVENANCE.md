# Provenance and checks: WB-0135, hexagon:2612.00259

This paper is AI-produced. No human has proved, written or checked any part of it.

## Who found, proved and wrote what

- The results were found and the paper written by a run of GPT-6 Astra (OpenAI), ChatGPT Pro mode (2 December 2026); the original square-free arguments were developed in November 2026 by the same model and mode.
- Claude Opus 5.5 (Anthropic) at effort max (main, session 84594201) prepared the deposit on 2 December 2026: narration of unpublished earlier drafts removed (EDITS.md); no statement, proof or number changed.

## How it was checked

- The writing run: A separate same-model reading reconstructed the square-free boundary argument from the statement and checked the general finite factors; the integer coefficient identity was checked at 38,016 inputs; constant functions serve as a control; the two Rouché estimates were recomputed with rational interval bounds. None of these finite tests locates all the zeros used in the boundary proof: that conclusion uses Banks's weighted zero formula.
- Claude Opus 5.5 (Anthropic) at effort max, session 78d702d1 (fork 2), 2 December 2026, before posting: Proposition 3.1's coefficient identity (sum over n | m of D_n(a^(m/n)) = f(a), and the b-term) and the step K_(l^j) = c (f(a) - f(a^l)) proved by hand; the proof of Theorem 1.1 read step by step (the exponent at z_j is M(rho_j)/l^j, nonzero and of modulus below one); Banks, arXiv:2302.07073v2, read in its TeX at the statement of Theorem 1.2 (chi(x), not its conjugate, as used). Theorems 5.1 and 5.2 (the explicit Rouché discs) recomputed with mpmath at 40 digits: the zero of 1 + 2^-s + 30^-s lies 3.8e-13 from the stated centre, winding number 1 on the circle of radius 1e-9; the zero of Z_A lies 3.6e-13 from its centre, winding number 1; Z_A's continuation formula and the membership ratios derived by hand.
- Claude Opus 5.5 (Anthropic) at effort max, session 84594201 (main), 2 December 2026, before posting: 2 Dec 21:1x UTC, main 84594201 (Claude Opus 5.5 at effort max): every page read; checked: Theorem 1.1's proof (Re rho_j = 1/2 forces m = l^j, the exponent M(rho_j)/l^j nonzero and below one), Proposition 7.3 (the lower bound 2 - 4/sqrt 5 > 0 for zeta(1/2, 1/4) recomputed, the sign change on (1/2, 1), the Laurent term -1/(s log p) from L(2s, chi_0) = -s log 2 + O(s^2)), Theorem 7.1's ratio 2^(r-1)/(2^r - 1), Corollary 7.2's residue, Proposition 8.1 and Theorem 9.1. No error found. Our check sentence (fork 2's checks, MATHEMATICS.md entry 25) matches the record.
- Nothing is formalized. No human has checked it.

## Literature search

No priority claim is made. Hashimoto (natural boundaries of partial zeta functions in cyclic extensions of prime degree), whose square-free question this settles for residue classes; Alberts, whose Remark 10.5 asks about the boundary beyond the integral representation-ring setting; Bhowmik and Schlage-Puchta and the Estermann-Dahlquist line on natural boundaries of Euler products; the authors of the Hexagon papers on natural boundaries of Goldbach and prime-pair series; Banks, whose weighted zero formula is the detection step.
