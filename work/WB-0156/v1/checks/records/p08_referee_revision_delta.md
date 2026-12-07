# Nonediting revision check — E_SP_STABILITY

Reviewer: GPT-6 Astra (ChatGPT Pro mode; reasoning effort not exposed). Date:6December2026UTC. This record supplements the complete incoming-paper report and does not constitute final release approval.

## Exact source and disposition

Revised source `drafts/08_E_SP_STABILITY/AUDIT_WAITING_PAPERS_20261206_E_SP_STABILITY.tex`, SHA-256 `a127615c5e2d9ef3b5165b65b2a56ff354b8a8de25a6c045bd5efabe8c443038`.

I read the entire incoming-to-revised unified diff. **PASS for every mathematical and attribution change in this revision.** Machine comparison of the complete labelled formal environments confirms all twelve statements are byte-identical; only their placement/printed numbers change. There are now nine proof environments because the previously unwrapped circle-classification proof is explicitly wrapped, compared with eight in the incoming source.

The new title identifies complete equality classification. The abstract correctly separates the already sharp circle theorem from the profile and equality contributions. All four main statements, including the full profile/remainder formula, appear in Section1 with the required definitions. The circle and interval long proofs have local outlines. The known coarea argument has been replaced by exact source statements and a short normalization argument, checked below. Credit now correctly distinguishes The Clankers' repaired proof from the four historical named authors. The six-reference bibliography adds only the relevant finite-graph comparison. The final current-audit footnote/method update, frozen reconstruction/comparison and production checks remain pending at this source hash.

## Coarea replacement: complete targeted check

I personally opened the actual published Mazón PDF at pages9 and14. Proposition2.1 gives finite unions of intervals and counts only endpoints in the open interval. Theorem2.13 gives graph coarea for every L1 function; Proposition2.14 identifies graph variation with the sum of edge variations for functions continuous at interior vertices, and records the possible vertex jump contribution otherwise.

For a circle BV representative choose finitely many distinct continuity points as vertices of a cycle. This is possible because its jump set is at most countable. The edgewise derivative masses then sum to the periodic variation: no derivative atom was placed at a vertex. The graph function is continuous at the vertices, so Proposition2.14 removes vertex jump contributions. At all heights except the finitely many values taken at these vertices, the corresponding strict level indicators are also continuous at the vertices. Therefore graph perimeter equals periodic endpoint count at almost every height, which is exactly what the coarea integral requires. On a single interval there is no interior vertex and no boundary jump contribution. The revised short application is correct for arbitrary BV functions, including singular continuous derivative. No extra regularity was introduced.

## Published spectral-gap correction and a minor source-proof qualification

I personally read Mazón's Theorem4.1 and proof on pages28–29 and Theorem4.7 and proof on pages34–35. The squared-median sentence on page35 is actually printed. The manuscript's replacement by v|v| is valid: signs and the zero-median property are preserved, its variation is bounded by the integral of2|v||u′|, and Cauchy–Schwarz plus the minimizing property of the mean give the original spectral-gap theorem.

A small additional omission in Theorem4.1's proof should be recorded without attributing a false theorem to that source. Page29 infers a nonnull positive superlevel merely from u≠0. A normalized zero-median minimizer may be nonpositive: on the unit circle, u=−2 times a half-circle indicator has L1 norm1, median0 and variation4=h. Replace u by−u whenever its positive part is zero; the median, norm and variation are unchanged, and the level argument then applies. This sign choice repairs the sentence. The theorem and the present paper's use of the variational characterization remain valid. Root and the source worker were informed; this is a source-proof qualification, not an error in the stability classification.

## Tombstone metadata checked directly

I read the relevant fields in the saved origin HTTP410 response bodies, outside the deliverable folder. Record17247282 retains the four named authors, its full historical title and publication date2October2025. Record21843491 retains The Clankers, its collection title and version2026.08.07.4. Both bodies record removal30October2026. These actual origin fields support the revised historical entries and availability qualification. The archived full proof PDF was not obtained; neither this record nor the revised manuscript claims it was read.

## Computation verification

I read the complete delivered `code/E_SP_STABILITY/check_stability.py`, its README, expected output and clean-directory receipt. Actual program SHA-256 is `aa4cd57f53c8b46c36adc43a0a95a7f58be826b2c5b4257cde6832b413151d03`; expected-output SHA-256 is `eb4dd800244a60b5bc6635caaa1cb67fea4ea9bdbf7705696731c6653e7e4252`, both matching the clean-run receipt.

The program obtains constant errors from actual sample medians, total variation from adjacent differences, and split errors by minimizing the two height costs for every grid cut. The equal-cell concavity argument reduces continuous cuts to these grid starts. Classification predicates independently implement connected superlevels with extreme plateaux, rotated alternating quarters, monotone interval profiles, and a central-half extremum. Integer scaling in all comparisons is correct; no floating-point tolerance is used. Values and array sizes cannot overflow the chosen integer representations. The separate window counterexample uses rational arithmetic.

The saved isolated run began with only the delivered script, ended with only that script, exited zero without stderr and byte-matched expected output. It reproduces all663,138 profiles in the four historical families and the additional6,561 ternary eight-cell profiles, with391circle and63interval stability equality cases. It checks the stronger profile bound as well. Controls reject the unimodal-only circle claim, monotone-only interval claim, reduced3/16circle coefficient and interchange of minimization and integration. I verified the receipt and implementation; I did not perform a redundant second execution or claim that these finite checks prove the general BV statements.

## Current issue closure

R1 credit, R2 source availability, R3 abstract scope/length, R4 profile placement and R5 local outlines are resolved in this revision. The source worker and root separately checked Fusco–Maggi–Pratelli's exact theorem; this referee does not claim personal reading of that external paper. The historical computation counts in Example7.1 now have reproduced program evidence. R6's final current-audit provenance remains pending until the isolated reconstruction/comparison are complete. No further mathematical change is requested at this stage.
