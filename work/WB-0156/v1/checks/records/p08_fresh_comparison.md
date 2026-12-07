# Paper 08: post-freeze comparison with the revised manuscript

## Decision

**PASS.** The four main statements, all supporting formal assertions, and the complete circle and interval equality classifications agree with the independently frozen reconstruction. No mathematical correction to the revised manuscript is required. The exact coarea citation reduction and the signed-square repair of the cited Mazón proof were personally checked against the actual published PDF. The final provenance revision preserves the proofs and transfers this mathematical pass to source SHA-256 `72a74bc37d89c1efe19938f09c420037b6fa26605872efd9b4565b4d6d412feb`.

This is a mathematical/source-use comparison. It does not claim human checking, formal verification, personal rerunning of the finite enumeration, or inspection of unavailable historical proofs. Compilation and visual inspection of the final PDF are separate coordinator gates.

## 1. Isolation, authorization, and exact objects

The statement-only proof was frozen at **2026-12-06T23:55:31.019072+00:00**, before target-proof access:

- File: `p08_fresh_independent.md`.
- Size: 30,065 bytes.
- SHA-256: `3cef90ff58c7573a23bc0ca63f4e9bce571141b4eea801c4b8029a6b73c6bc4d`.
- File mode: `0444`.
- Receipt: `p08_fresh_freeze_receipt.json`.

Only the two hashed statement-only inputs were used in that reconstruction. No public source or other mathematical proof was consulted before freezing. The coordinating agent read the entire frozen proof, independently checked its hash, reported a pass, and then explicitly authorized target-proof comparison.

There was one disclosed **post-freeze, preauthorization tool exposure**: a `collaboration.list_agents` status call unexpectedly returned the completed referee and source agents' final summaries. These included broad correctness conclusions, source names, finite-test counts, and two Mazón source-omission notes. No manuscript, proof, or audit file was opened at that time. The event was immediately reported to the coordinator and separately recorded in `p08_postfreeze_exposure.json`. It occurred after the immutable proof was complete and has not been erased or reclassified as pre-freeze evidence.

After explicit authorization, I personally read the entire revised manuscript at SHA-256

`a127615c5e2d9ef3b5165b65b2a56ff354b8a8de25a6c045bd5efabe8c443038`.

The coordinator then revised provenance and ancillary explanatory text. I read the complete old-to-new diff, checked both hashes, and verified the proof-environment transfer to the final source:

`72a74bc37d89c1efe19938f09c420037b6fa26605872efd9b4565b4d6d412feb`.

The intermediate provenance-only revision had SHA-256 `74c95fd68f294ffb0ea11ee0b9f8c01f782d95504c86498e2b865c579e8b9e0a`. The final revision additionally makes the sharpness example's proper-arc hypothesis explicit as `0<ell<=1/2`; I read and accept this boundary clarification. At `ell=0`, the indicator is constant and has `V=D=delta=0`, so that case is already treated separately. The exact pre-provenance snapshot remains `tmp/p08_before_final_provenance.tex`. The final source is `audit_work/drafts/08_E_SP_STABILITY/AUDIT_WAITING_PAPERS_20261206_E_SP_STABILITY.tex`. The original frozen reconstruction's hash was checked again after these reads and remains unchanged.

## 2. Statement-by-statement and proof-by-proof comparison

The manuscript has 12 formal theorem, lemma, corollary, or example environments. The proofs of the main first inequality, sharpness, and attainment are distributed among the supporting sections rather than each having a separately numbered proof environment. I read those intervening paragraphs as well.

| Formal assertion | Independent comparison and resolution |
|---|---|
| **Sharp inequality and sharp stability**, `thm-stability-main` | Frozen Sections 3–4 prove both constants with the identical coarea normalization, characterize first equality, and give positive-deficit sharp arc indicators. Frozen Section 1.4 proves compact attainment. The manuscript's separate-half medians and translation-continuity argument are valid, including constant inputs and reversal of the two heights. **Pass.** |
| **All stability equality cases on the circle**, `thm-stability-equality` | Frozen Section 5 independently proves necessity of both classes, not merely their sufficiency. The manuscript follows the same complete mechanism: zero remainder, a common half-measure two-component level band, quarter/three-quarter outer levels, then constancy of every sliding half-circle overlap. Its treatment of plateaux, null exceptional heights, nested equal-measure sets, and degenerate high/low heights agrees. **Pass.** |
| **The interval**, `thm-stability-interval` | Frozen Section 6 proves the exact one-level inequality and exhausts all interior-boundary counts. The manuscript correctly excludes endpoint jumps, fixes the midpoint, restricts two-boundary equality sets to the middle half or its complement, and reconstructs the stated three-block extremizers. Sharpness and attainment are correct. **Pass.** |
| **A sharper profile bound**, `thm-stability-profile` | Frozen Sections 2–3 derive the same integrands and remainder. The subtraction is exact, with nonnegative terms because `s<=1/2` and `k>=2` on the second region. It is valid for arbitrary BV functions via almost-everywhere finite-perimeter levels, not only step functions. **Pass.** |
| **Median and layer-cake identities**, `lem-stability-median` | Frozen Section 1.2 uses the same scalar indicator identity and quantile/median argument. The manuscript's stronger integrable-function formulation is valid: Tonelli handles the nonnegative layer integrand, finite medians exist, and atoms at a height do not affect the height integral. **Pass.** |
| **One-dimensional perimeter and coarea**, `lem-stability-coarea` | Frozen Section 1.1 develops a direct one-dimensional proof. I separately checked the manuscript's shorter cited proof against Mazón's actual Propositions 2.1 and 2.14 and Theorem 2.13. Choosing cycle vertices at continuity points makes graph variation and periodic variation agree; finitely many vertex values are the only additional exceptional heights. The interval normalization excludes endpoint jumps. **Pass.** |
| **Nested arcs**, `lem-stability-nested` | Frozen Section 2 proves a slightly stronger sandwich lemma using all single-arc levels on either side of measure one half. The manuscript imposes only the necessary strict quarter-to-three-quarter constraints. Endpoint-quarter levels have cut-independent cost, so omitting them causes no loss. The countable cofinal construction, null-set representatives, empty-family conventions, and lifted interval interpolation are valid. **Pass.** |
| **The four level cases**, `lem-stability-four` | Frozen Section 1.3 independently proves the same lower and upper split-cost bounds. The displayed positive-part identity is exact. Complement symmetry covers the upper-measure cases. The transition values `q=1/4,1/2,3/4` are consistent in both neighboring formulas. **Pass.** |
| **Exact distances for two geometric classes**, `cor-stability-exact` | For unimodal functions, every cut has the same levelwise lower bound and the nested cut attains it simultaneously. For a half-turn-periodic function, almost every level is invariant under the half-turn, each half contains `q/2`, and its split error is `min(q,1-q)`. The common exceptional spatial null set is harmless by Fubini, or directly by equality of the level indicators under the translation. **Pass.** |
| **A single half-circle for all levels**, `ex-stability-selection` | I checked the separate mismatch costs `3/10` and `2/5`, and the common weighted-window maximum `7/20`. Thus the integral of minima is `7/10`, while the minimum of the integral is `4/5`. The eight start breakpoints are exactly the four interval endpoints and their half-translates. **Pass.** |
| **Arbitrary length**, `cor-stability-scaling` | Under `x=Ly`, the two `L^1` costs acquire factor `L`, total variation does not, and quarter/half geometry scales bijectively. This transfers the inequalities, optimal coefficients, attainment, and equality classes. **Pass.** |
| **Eight-cell profiles**, `ex-stability-finite-profiles` | The reduction to grid cuts is correct: within a cell-start interval, each fixed pair of heights gives an affine error, and the infimum of those affine functions is concave, so a minimum is attained at a boundary. I reviewed the entire supplied program, expected output, and isolated clean-run receipt. These support the stated 391 circle and 63 interval equality counts among 6,561 ternary eight-cell profiles. I did not perform a redundant rerun. The example correctly leaves arbitrary BV validity to the analytic proof. **Pass within the explicitly finite scope.** |

## 3. Critical equality steps checked in detail

### 3.1 The circle proof does not infer a complete classification from a balanced cut

The vanishing remainder allows only one-component levels of measure in `[1/4,3/4]` or two-component levels of measure exactly `1/2`. Nested half-measure sets agree almost everywhere. If the second type has positive height measure, it fills one positive-width height interval with a single set `F`.

For the specially chosen cut, equality requires `|F cap I|=1/4`. A higher one-component set of measure greater than `1/4` would have to lie inside both `F` and `I`, a contradiction. A lower one-component set of measure below `3/4` would contain `I` and give

\[
 |F\cap I|\ge\tfrac12-|E_t\setminus F|=1-q>\tfrac14,
\]

also a contradiction. Thus all outer levels have quarter or three-quarter measure, and their error is independent of the cut.

Only then does minimizing the whole error force **every** half-circle to meet `F` in a quarter. Differentiating the absolutely continuous sliding integral gives half-turn invariance almost everywhere. A two-component set of measure one half invariant under that translation consists of two antipodal quarter-arcs. This is exactly the missing implication one would need if one tried to deduce classification merely from a finite test or from one balanced cut. Both the manuscript and the frozen reconstruction supply it fully.

### 3.2 Interval levels exhaust all boundary possibilities

For one interior boundary, equality is exactly the endpoint-interval measure condition. For two boundaries, equality of `s+H<=2s<=1` forces half-measure and a quarter in each fixed half. A two-boundary set is an interior interval or its complement, so the geometry is forced. Three or more boundaries have strict slack. Nesting then either fixes an endpoint orientation, yielding monotonicity, or fixes the central-half configuration, yielding the three-block extremum. No additional arbitrary-BV equality class is left unexamined.

### 3.3 Degeneracies and non-step examples

The constant case is covered throughout. The high/low ordering is weak in the theorem and remains correct when the middle two-component height band collapses; such cases may also belong to the unimodal class. Empty upper or lower height bands make one pair of quarter values equal without altering the reasoning. The continuous-rise-and-fall example also checks numerically by exact integration: `q(t)=3/4-t/2`, `V=2`, `D=3/8`, and `delta=1/8`. None of the equality arguments assumes that the derivative has only jumps or an absolutely continuous part.

## 4. Personally checked Mazón source and corrections

The source was the actual 37-page published PDF, already downloaded by the source worker:

- Local file: `tmp/p08_sources/mazon_published.pdf`.
- Bytes: 502,569.
- SHA-256: `166f2d2e2ee11105ea25571c1e7fb80a81f21c76fde9354ac5cfc4e6326a39d8`.
- Primary locator: <https://doi.org/10.1007/s13324-022-00729-y>.
- Personally read pages: **9, 14, 28, 29, 34, 35**.
- Exact items: Proposition 2.1; Theorem 2.13; Proposition 2.14; Theorem 4.1 with proof; Theorem 4.7 with proof.

### 4.1 Coarea and graph normalization

Mazón (2022, p. 9, Proposition 2.1) counts only interval boundary points inside the open interval. His coarea theorem is formulated for graph variation (p. 14, Theorem 2.13), and Proposition 2.14 on the same page identifies graph variation with the sum of edge variations when the BV function is continuous at the vertices. A circle may be subdivided into a cycle at finitely many continuity points of its regulated BV representative. No jump is then omitted at a vertex. For every height outside those finitely many vertex values, the corresponding strict level indicator is also continuous there. This proves precisely the reduction used by the manuscript. A one-edge interval has no interior-vertex contribution, so no artificial endpoint jumps enter.

### 4.2 Signed-square correction

The source proof of Theorem 4.7 (Mazón, 2022, pp. 34–35) treats the square of a median-centered function as though zero remained a median. That implication is false; the manuscript's sine example demonstrates it.

Let `v=u-alpha`, where `alpha` is a median of `u`. The corrected competitor is `w=v|v|`, whose signs agree with those of `v`. Hence zero is a median of `w`, and

\[
 \|w\|_1=\int v^2,
 \qquad TV_\Gamma(w)=2\int |v|\,|u'|.
\]

The graph Sobolev domain supplies continuity at vertices, and the edgewise chain rule supplies the derivative identity. Applying the median Cheeger characterization to `w` yields

\[
 h\|v\|_2^2\le 2\|v\|_2\|u'\|_2.
\]

For mean-zero `u`,

\[
 \|u-\alpha\|_2^2=\|u\|_2^2+\alpha^2\ell(\Gamma)
 \ge\|u\|_2^2.
\]

For a nonzero mean-zero competitor, division by `||v||_2` is legitimate. Squaring then gives the claimed spectral-gap lower bound `h^2/4`. The manuscript's correction is mathematically complete. Its circle stability proof relies on Theorem 4.1 and the explicit coarea calculation, not on the faulty square step in the external Theorem 4.7 proof.

### 4.3 Two source qualifications in the final footnote

I personally verified both qualifications added in the final provenance revision:

1. In Theorem 4.1's proof, a nonzero minimizer need not have a nonzero positive part. For example, on a unit circle `u=-2 1_I` for a half-circle has `L^1` norm one and median zero. Replacing a minimizer by its negative when needed preserves its admissibility and variation and supplies the required positive superlevel. The theorem and the manuscript's use of it are unchanged.
2. The perimeter-zero conclusion in the source's Corollary 2.15 must include null sets as well as conull sets. The manuscript uses only nontrivial levels in its perimeter lower bounds, so this source omission never enters the proof.

These are corrections to the cited source's exposition, not newly discovered counterexamples to a statement in the manuscript.

**Reference (APA):** Mazón, J. M. (2022). The Cheeger cut and Cheeger problem in metric graphs. *Analysis and Mathematical Physics, 12*, Article 117. <https://doi.org/10.1007/s13324-022-00729-y>.

## 5. Exact controls inspected and limits

After authorization, I read the full `check_stability.py`, its README, `expected_output.json`, and `clean_rerun.json`.

- Program SHA-256: `aa4cd57f53c8b46c36adc43a0a95a7f58be826b2c5b4257cde6832b413151d03`.
- Expected-output SHA-256: `eb4dd800244a60b5bc6635caaa1cb67fea4ea9bdbf7705696731c6653e7e4252`.
- The clean-run receipt records exit status zero, empty standard error, and byte-identical output from an isolated Python invocation.

The implementation obtains variation from adjacent differences, the constant error from an actual median, and the two-height error from separate half medians. It searches all grid starts for the circle. The equality predicates implement the geometric statements separately. Integer arithmetic governs the exhaustive families, and rational arithmetic governs the selection counterexample. These are appropriate controls and do not substitute for the analytic equality proof. I checked the evidence and code; I did not claim to observe the historical runs or to rerun the current enumeration myself.

No additional optional enumeration is needed to resolve this comparison. The independent frozen proof already supplies the general argument and explicit false neighboring claims.

## 6. Transfer to the final source and provenance review

The old-to-new diff contains title and closing provenance revisions, a short source-correction footnote, two local explanatory outlines, a program-name change, and the explicit positive-length restriction in the proper-arc sharpness example. The last clarification excludes the empty arc from the formula `V=2` and is correct; it changes no theorem or downstream argument. The nine proof environments remain byte-identical. The formal theorem, lemma, and corollary assertions remain byte-identical; the two example environments acquire only explanatory/program-name wording, with their mathematical assertions and numerical results preserved.

The revised provenance correctly says that the fresh reconstruction was frozen before the reader saw the manuscript and that the exact exposure record is preserved. It distinguishes newly observed GPT-6 Astra checking from historical attributions to other model sessions, explicitly reports that the reasoning-effort setting is not exposed, and makes no human-check or formal-verification claim. I verify the statement about my own frozen reconstruction and subsequent comparison directly. Historical author/model attributions and inaccessible-source metadata were handled by the dedicated source audit; I do not claim personal access to those unavailable historical full proofs.

The mathematical comparison is complete. There is no outstanding mathematical correction, failed statement, or unresolved classification gap identified by this reconstruction and comparison. The frozen proof is unchanged, and the final-source pass is tied to the exact hash recorded above.
