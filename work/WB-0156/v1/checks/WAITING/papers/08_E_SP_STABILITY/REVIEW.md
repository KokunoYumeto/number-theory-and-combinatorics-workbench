# Review: E_SP_STABILITY

Model: GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime). Audit dates:6–7December2026 UTC. Incoming source: paper.tex,30,870bytes, SHA256250a6ad8905fc4480031d9b1f569dca4b9431c68fab782559e05cc824c099b0b. Paper01 was completed before this audit began.

**Status: posting-ready.** Root and the nonediting referee checked all12formal assertions and every intervening argument. All four main results have a complete statement-only reconstruction frozen before manuscript exposure, followed by root acceptance and a separately saved full comparison. All reported computations were reproduced. The final PDF has nine inspected pages; its converged third-pass log has no undefined citations/references, rerun warning or overfull box. The178-word abstract matches the deposit sheet. The original addresses, empty author field and CC0 dedication are preserved.

## Statement-by-statement check

| Incoming number | Delivered number | What was checked | Verdict and evidence |
|---|---|---|---|
| 1.1 | 1.1 | Both ordinary and stability bounds, sharpness and attainment | Correct. Median/coarea gives k≥1,s≤1/2; equality fixes one half-arc at all levels. Separate median minimization and compact cut parameter give attainment. Profile estimate proves stability; quarter-to-half arc indicators force coefficient1/4. |
| 1.2 | 1.2 | Complete circle equality classification | Correct. R=0 forces one-arc intermediate levels or two-arc half-measure levels. Nested latter sets coincide over a height interval; chosen cut forces all higher/lower arc levels to quarters/three-quarters. These costs are cut-independent, so every half-circle must meet the common set in one quarter. Differentiating the sliding integral gives antipodal invariance, and two components force antipodal quarters. Layer reconstruction gives exactly the two stated classes, including degeneracies and overlap. |
| 1.3 | 1.3 | Both interval bounds, attainment and complete equality classes | Correct. Count interior boundaries without endpoint jumps. One-boundary levels are endpoint intervals; two-boundary equality sets have half measure and equal split, hence central half or complementary outer quarters. Nesting fixes endpoint direction and forbids extra levels. Monotone plateaux and central extrema are both necessary and sufficient. |
| 3.1 | 3.1 | Median existence, layer cake, minimization | Correct. Pointwise symmetric-difference identity and Tonelli apply to integrable real functions. A median attains the pointwise minimum at almost every height, including plateau ambiguities. |
| 3.2 | 3.2 | Finite-perimeter structure and coarea normalization | Correct; known proof replaced by exact primary citation. Mazón Proposition2.1 PDFp9, Theorem2.13/Proposition2.14 p14 actually read. For a circle choose cycle vertices where BV representative is continuous; except finitely many height values no artificial vertex jumps occur. Ordinary periodic variation and coarea agree. Interval excludes boundary jumps. |
| 4.1 | 4.1 | One common half-circle for all necessary levels | Correct. Countable essential unions/intersections of nested arcs yield lengths≤1/2 and≥1/2 and containment. Lift proper enclosure to a real interval and choose intermediate half-length interval; empty-family cases handled. Null representatives do not affect costs. |
| 4.2 | 4.2 | All split-median level bounds | Correct. Complement symmetry reduces q≤1/2; H=q−2(x−1/4)+−2(y−1/4)+ with at most one positive part. For q≤1/4 H=q for every cut; otherwise H≥1/2−q; sandwich cut attains exactly the listed four cases. |
| 4.3 | 1.4 | Stronger component-profile estimate and exact nonnegative remainder | Correct; moved statement toSection1. One common cut attains minima at k=1 levels and H≤s elsewhere. Subtracting from ∫(k/2−s) gives the displayed R; k≥2 ensures k/2−2s≥0. Constants use empty integrals. |
| 4.4 | 4.3 | Exact unimodal and half-turn-invariant distances | Correct. Universal lower split-cost bound matches sandwich cut for unimodal levels. Half-turn invariance gives exactly q/2 on every half-circle, hence H=s and delta=D. |
| 4.5 | 4.4 | Explicit failure of swapping minimum and integration | Correct. Exact fraction program evaluates all8breakpoints of moving window. Level minima3/10,2/5 sum7/10; maximum weighted window7/20 yields common minimum4/5. Every breakpoint value saved. |
| 6.1 | 6.1 | Every length and equality transfer | Correct. Coordinate scaling multiplies L1 integrals byL and preserves total variation; half-cut families transport bijectively. |
| 7.1 | 7.1 | Every finite count and grid minimization | Reproduced from definitions.663138historicalprofiles and6561eight-cell ternaryprofiles:0failures of either bound, either equality classification, first-inequality equality and stronger profile. Eight-cell counts391circle63interval. Concavity between grid starts makes checking grid cuts exact; cleanrun byte matches expectedoutput. |


## Findings and exact corrections

CHANGES.md and the global FINDINGS table record every finding by place, kind, correction and test. The three mathematics findings concern the cited Mazón source: its squared-median step, its omitted null-set alternative and its omitted minimizer sign choice. None refutes a stability classification in this manuscript. The signed-square repair was already present and is retained; the other two qualifications are now explicit in the introductory footnote.

The two credit/citation findings correct the authorship of the public repaired proof and replace the long reproof of known perimeter/coarea facts with exact primary locators. The Clankers receive the corrected-proof credit; Kokuno, Miroku, Maya and Kaisō retain their historical attribution. Seven presentation items cover the abstract, front placement of the profile theorem, proof outlines, unavailable-reference descriptions, finding-led title, historical/current provenance and explicit positive arc length in the indicator formula.

## Literature and access limits

Every source use and exact locator is documented in p08_source_audit.md/.json/.tsv. Root independently read Mazón's published pages9,14,28–29and34–35, the Fusco–Maggi–Pratelli statement on author-PDF pages1–2, Xiang–Zhao's Theorem4.2(i) and complete p=1 proof on pages41–43, and the surviving public correction §§3–4. The source worker and referee searched the newest related literature separately. The finite-path comparison uses the arithmetic mean and supplies context, not the median stability theorem. No RH or GRH premise enters these elementary real-variable results.

Both historical Zenodo records return410Gone. Their retained bibliographic metadata and correction notice were inspected, but their full proof PDFs and Lean companion were not retrieved. The surviving Reddit correction gives the exact earlier sharp bound and its credit; the complete proof here follows from the stronger profile estimate. No inaccessible proof is treated as inspected.

## Independence and computation

The frozen proof p08_fresh_independent.md is30,065bytes, SHA2563cef90ff58c7573a23bc0ca63f4e9bce571141b4eea801c4b8029a6b73c6bc4d. It used only the two statement-only inputs and no public source or target proof. Root read it in full before authorizing target comparison. A status-tool response exposed other agents' summaries after the freeze; that event is explicitly recorded. The subsequent17,901-byte comparison, SHA25694c865c20286927799326a77c65b6c92741714b4339aa556de7ede6784b39522, passes all12assertions at the exact final TeX hash.

The new exact program computes variation from adjacent differences and errors by actual median minimization. A separate predicate implements each geometric equality class. All663,138historical profiles and the6,561additional eight-cell profiles pass; the latter reproduce391circle and63interval equality cases. Negative controls reject a smaller coefficient, omitted exceptional classes and exchanging a minimum with the level integral. The program was rerun in an otherwise empty directory, with zero exit status, empty stderr and byte-identical output. Finite tests are not claimed to establish the arbitrary-BV theorems; no formal verification or human checking is claimed.

## Editorial decisions and production

The title states the complete equality classification; dForga's earlier stability question and The Clankers' answer are credited in the opening. All four complete main statements appear in Section1. At nine pages the paper needs no separate long-paper part. Every substantial proof has an outline, and all complete arguments remain in the text. The final positive-length clarification excludes the empty arc from V=2; the constant case has V=D=delta=0 and the sharpness interval is unchanged.

The final build and actual visual record are p08_final_build.json and p08_final_visual_review.md. Root viewed all nine pages of the prior rendering, then viewed the sole changed final page5; the other eight final renderings are byte-identical. No required mathematical, citation or production change remains. The saved final nonediting release approved both exact hashes; the approved files and BUILD.md are assembled in posting_ready.
