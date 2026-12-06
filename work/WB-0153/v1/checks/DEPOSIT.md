# Prescribed denominators in the Erdős–Straus equation

## Edition and earlier work

Paper XVIII. Current 4 December 2026 edition of Paper XVIII, consolidating the preceding internal editions of this same manuscript. This sheet assigns no new publication identifier and makes no claim that a separate posted paper has been replaced.

Printed date: 4 December 2026.

Source directory: `papers/18_divisor_shells`. Main source: `SER_CONNES_18_divisor_shells.tex`.

### Current dated version note — verbatim source

```latex
\paragraph{Version of 4 December 2026.} The complete proofs remain together in the main text because the divisor identity connects the prime-failure classification to the integer shell averages. Section 1 states all nine principal assertions; the proof overview explains why the two counting arguments require different analytic inputs.
```

## Abstract — verbatim current source

```latex
Elsholtz and Tao studied average solution counts for the Erd\H{o}s--Straus equation with the first denominator allowed to vary. For the Erd\H{o}s--Straus equation $4/p=1/a+1/b+1/e$, fix any positive $c\equiv3\pmod4$ and take $a=(p+c)/4$. Among primes $p\le X$ congruent to one modulo 24, the number admitting no completion has order $X/(\log X)^{3/2}$ for every fixed $c$, including composite shifts. The lower bound uses a primitive norm of discriminant equal to the negative squarefree part of $c$ and the shifted-prime theorem of Fuchs, Hsu, Rickards, Schindler and Stange. Except for a smaller-order set, an odd quadratic character detects each such failure. Arbitrarily many distinct kernels can give separate exceptional sets of the full order at one shift. For any two distinct fixed choices almost every prime missed by either choice admits a completion at the other. At shift three we classify failures in arithmetic progressions. Averaging divisor shells over integers with a fixed cofactor gives an independent pair of smoothed remainders with a sharp joint quarter-power exponent. We identify exactly which individual odd quadratic characters give an exclusive set of failures of this order in each prescribed class modulo the radical of the shift and each squarefree auxiliary modulus coprime to six times the shift. GPT-6 Astra and GPT-6 Astra Pro (OpenAI, ChatGPT Pro mode, 2--4 December 2026; separate effort settings unavailable) produced this work, separate instances checked the mathematics and computations, and no human has verified it.
```

## Subject and keywords

**Subject:** Elementary and analytic number theory.

**Keywords:** Erdős–Straus equation; Egyptian fractions; prescribed denominators; divisor identities; quadratic forms; sieve bounds.

## Method note — full current text

The following reproduces the complete current Method note, including its authorship, model and checking-scope qualifications. Its source cross-references are retained verbatim.

```latex
\section*{Method and records}
We record the production and distinguish the finite controls from the analytic counting theorems.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, supplied the two initial cofactor
identities and converse on 2 December 2026. On 3 December GPT-6 Astra Pro
extended the cofactor criterion and proved the lower and mean-square bounds.
A separate instance checked the products and converse and supplied the
logarithmic-mean argument. Further instances suggested and checked the prime
specialization against the sources and direct enumeration. Separate effort
settings were unavailable. On 4 December 2026, a separate instance of GPT-6 Astra Pro (OpenAI, ChatGPT Pro mode; separate effort setting unavailable) reconstructed the nine main statements before reading their proofs, then refereed the whole current text against the primary inputs; a further whole-text reading examined the exposition. The delivered exact-enumeration program and its five inputs were rerun in a separate initially empty folder, reproducing all seven recorded outputs. These finite tests check divisor residues, primitive representations and completion identities; they do not establish the asymptotic sieve estimates or a solution for every prime. No human has checked this paper. Text and code
are dedicated to the public domain under CC0 1.0.
The \href{\workbenchurl}{workbench} and \href{\recordurl}{permanent index}
give the tests and records.
```

## Authors and works carried by the paper

The bibliography credit entries below are reproduced from the current source, retaining the authors, organizations, credited groups and companion-work titles exactly as recorded there. They identify the work acknowledged by this edition; they do not imply endorsement or a new verification of the cited work. Historical model authorship and checking roles are stated in the full Method note above.

Credit source: `papers/18_divisor_shells/SER_CONNES_18_divisor_shells.tex`.

```latex
\begin{thebibliography}{9}
\bibitem[Dahan(2026b)]{DahanB} B. Dahan, Composite witness sieves, Kneser--Plancherel containers, and the exponent $5/7$ for the Erd\H{o}s--Straus conjecture, arXiv:2611.08717, Theorem~2.9(b), pp.~14--15. \url{https://arxiv.org/abs/2611.08717}.
\bibitem[Math Discoveries(2026)]{MathDisc} Math Discoveries, Erd\H{o}s--Straus: a sieve bound on the Type II branch, 30 November 2026, Theorem~2 and Prior work. \url{https://mathdiscoveries.org/results/erdos-straus-type-ii}.
\bibitem[Dahan(2026a)]{Dahan} B. Dahan, Sieve dimension and search depth for the Erd\H{o}s--Straus conjecture, $n\equiv1\pmod{24}$, arXiv:2608.24035v2, \S4.2.3, pp.~26--28. \url{https://arxiv.org/abs/2608.24035v2}.
\bibitem[Fuchs et~al.(2026)]{FHRSSt} E. Fuchs, C. Hsu, J. Rickards, D. Schindler and K. E. Stange, Primes represented by shifted quadratic forms: on primitivity and congruence classes, \emph{Acta Arithmetica} 222 (2026), 371--391, Theorem~1.1; the individual sifted sequence is Section~3.3 and Lemma~3.6 of the author preprint arXiv:2504.20289v1. \url{https://doi.org/10.4064/aa250502-24-10}; \url{https://arxiv.org/abs/2504.20289v1}.
\bibitem[Iwaniec(1974)]{Iwaniec} H. Iwaniec, Primes represented by quadratic polynomials in two variables, \emph{Acta Arithmetica} 24 (1974), 435--459, Theorem~1(ii). \url{https://doi.org/10.4064/aa-24-5-435-459}.
\bibitem[Alp\"oge(2026)]{Alpoge} L. Alp\"oge, announcement of the Riemann hypothesis and Dirichlet generalized Riemann hypothesis, 20 November 2026, p.~1. \url{https://alpo.ge/remark.pdf}.
\bibitem[Sernau et~al.(2026)]{Lean} L. Sernau, colleagues at Anthropic, and Claude, \emph{GRH for Dirichlet $L$-functions, in Lean 4}, 25 November 2026, \texttt{grh/src/Statements.lean} and \texttt{grh/src/Main.lean}, commit 72fead10. \url{https://github.com/lsernau/grh-lean}.
\bibitem[Bennett et~al.(2021)]{BMOR} M. A. Bennett, G. Martin, K. O'Bryant, and A. Rechnitzer, Counting zeros of Dirichlet $L$-functions, \emph{Mathematics of Computation} 90 (2021), 1455--1482, Theorem~1.1. \url{https://doi.org/10.1090/mcom/3599}.
\bibitem[Elsholtz and Tao(2013)]{ET} C. Elsholtz and T. Tao, Counting the number of solutions to the Erd\H os--Straus equation on unit fractions, \emph{Journal of the Australian Mathematical Society} 94 (2013), 50--105, Theorem~1.1. \url{https://doi.org/10.1017/S1446788712000468}.
\bibitem[Hasanalizade et~al.(2022)]{HSW} E. Hasanalizade, Q. Shen, and P.-J. Wong, Counting zeros of the Riemann zeta function, \emph{Journal of Number Theory} 235 (2022), 219--241. \url{https://doi.org/10.1016/j.jnt.2021.06.032}.
\bibitem[Ramanujan(1915)]{Ramanujan} S. Ramanujan, Some formul{\ae} in the analytic theory of numbers, \emph{Messenger of Mathematics} 45 (1915), 81--84, formula (A). \url{https://ramanujan.sirinudi.org/Volumes/published/ram17.html}.
\bibitem[Tao(2015)]{TaoSieveNotes} T. Tao, 254A, Notes 4: Some sieve theory, 21 January 2015, Lemma~29 and Theorem~30. \url{https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/}.
\end{thebibliography}
```

## Deposit preparation

The abstract, dated version note and Method note above preserve the current source text. LaTeX notation is retained for fidelity. Subject and keywords are descriptive metadata; no MSC classification is assigned. This sheet records preparation only and does not record an upload or contact with the cited authors.
