# Root targeted audit: E_SP_STABILITY

Completed incoming-source reading on6December2026. Model: GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime). Root read all408source lines and every argument before recording these findings. This is manuscript-led targeted checking, not the separate statement-only reconstruction. Source SHA256250a6ad8905fc4480031d9b1f569dca4b9431c68fab782559e05cc824c099b0b.

## Exact statement checks

### Incoming1.1; delivered1.1; thm-stability-main

Both ordinary and stability bounds, sharpness and attainment. Correct. Median/coarea gives k≥1,s≤1/2; equality fixes one half-arc at all levels. Separate median minimization and compact cut parameter give attainment. Profile estimate proves stability; quarter-to-half arc indicators force coefficient1/4.

### Incoming1.2; delivered1.2; thm-stability-equality

Complete circle equality classification. Correct. R=0 forces one-arc intermediate levels or two-arc half-measure levels. Nested latter sets coincide over a height interval; chosen cut forces all higher/lower arc levels to quarters/three-quarters. These costs are cut-independent, so every half-circle must meet the common set in one quarter. Differentiating the sliding integral gives antipodal invariance, and two components force antipodal quarters. Layer reconstruction gives exactly the two stated classes, including degeneracies and overlap.

### Incoming1.3; delivered1.3; thm-stability-interval

Both interval bounds, attainment and complete equality classes. Correct. Count interior boundaries without endpoint jumps. One-boundary levels are endpoint intervals; two-boundary equality sets have half measure and equal split, hence central half or complementary outer quarters. Nesting fixes endpoint direction and forbids extra levels. Monotone plateaux and central extrema are both necessary and sufficient.

### Incoming3.1; delivered3.1; lem-stability-median

Median existence, layer cake, minimization. Correct. Pointwise symmetric-difference identity and Tonelli apply to integrable real functions. A median attains the pointwise minimum at almost every height, including plateau ambiguities.

### Incoming3.2; delivered3.2; lem-stability-coarea

Finite-perimeter structure and coarea normalization. Correct; known proof replaced by exact primary citation. Mazón Proposition2.1 PDFp9, Theorem2.13/Proposition2.14 p14 actually read. For a circle choose cycle vertices where BV representative is continuous; except finitely many height values no artificial vertex jumps occur. Ordinary periodic variation and coarea agree. Interval excludes boundary jumps.

### Incoming4.1; delivered4.1; lem-stability-nested

One common half-circle for all necessary levels. Correct. Countable essential unions/intersections of nested arcs yield lengths≤1/2 and≥1/2 and containment. Lift proper enclosure to a real interval and choose intermediate half-length interval; empty-family cases handled. Null representatives do not affect costs.

### Incoming4.2; delivered4.2; lem-stability-four

All split-median level bounds. Correct. Complement symmetry reduces q≤1/2; H=q−2(x−1/4)+−2(y−1/4)+ with at most one positive part. For q≤1/4 H=q for every cut; otherwise H≥1/2−q; sandwich cut attains exactly the listed four cases.

### Incoming4.3; delivered1.4; thm-stability-profile

Stronger component-profile estimate and exact nonnegative remainder. Correct; moved statement toSection1. One common cut attains minima at k=1 levels and H≤s elsewhere. Subtracting from ∫(k/2−s) gives the displayed R; k≥2 ensures k/2−2s≥0. Constants use empty integrals.

### Incoming4.4; delivered4.3; cor-stability-exact

Exact unimodal and half-turn-invariant distances. Correct. Universal lower split-cost bound matches sandwich cut for unimodal levels. Half-turn invariance gives exactly q/2 on every half-circle, hence H=s and delta=D.

### Incoming4.5; delivered4.4; ex-stability-selection

Explicit failure of swapping minimum and integration. Correct. Exact fraction program evaluates all8breakpoints of moving window. Level minima3/10,2/5 sum7/10; maximum weighted window7/20 yields common minimum4/5. Every breakpoint value saved.

### Incoming6.1; delivered6.1; cor-stability-scaling

Every length and equality transfer. Correct. Coordinate scaling multiplies L1 integrals byL and preserves total variation; half-cut families transport bijectively.

### Incoming7.1; delivered7.1; ex-stability-finite-profiles

Every finite count and grid minimization. Reproduced from definitions.663138historicalprofiles and6561eight-cell ternaryprofiles:0failures of either bound, either equality classification, first-inequality equality and stronger profile. Eight-cell counts391circle63interval. Concavity between grid starts makes checking grid cuts exact; cleanrun byte matches expectedoutput.

## Unnumbered calculations and edge cases

The trapezoidal example has q(t)=3/4−t/2 for0<t<1. Splitting at1/2, direct integration of min(q,1−q) gives3/8; variation2 and the exact unimodal formula give delta1/8. The sharp arc formula includes ell=0(constant, separate from the printed proper-arc V=2 case), quarter, half and complement cases. Constants are in the approximation family; excluding them preserves the infimum but destroys attainment for constant input, exactly as stated. All BV functions on either compact one-dimensional space have bounded good representatives; median heights can be restricted to the essential range. The split cost is continuous under translation with the printed2(b−a)bound, so compactness genuinely gives an attained cut. Singular continuous variation is covered by the citedcoarea theorem rather than finite enumeration.

The Mazón spectral-gap repair is valid: sign-preserving v|v| has medianzero and total variation2∫|v||u′|, whereas v² generallydoesnot. For v=sin(2πx), zero is a median ofv but notv². Meanzerou implies∥u∥2≤∥u−alpha∥2; the Cauchy–Schwarz argument yields h²/4≤gap. Root actually read published pp34–35, including the false squared-median sentence and omittedabsolutevalue. The correction concerns the sourceproof; the sourcepaper08already contains its validrepair.

Root also read Mazón pp9,14,28–29 and Fusco–Maggi–Pratelli authorPDF pp1–2. MazónCor2.15's sentence Per(E)=0 iffE=Gamma omits empty/nullE; its preceding functionstatement is fine. In Th4.1's proof choose the sign of a nonzero minimizer before asserting some positive level is nonempty. These are external-source qualifications, not new false statements in paper08. Xiang–Zhao2611.31854v1 pp41–43, including the fullp=1column-sum and odd-n signargument, was read; itsmean-centered finitepath theorem is correctly distinguished frommedian stability. Root independently opened the survivingReddit correction§§3–4, lines194–226, on6December and confirmed explicitTheClankers credit; no unavailableZenodoPDFwasread.

## Adverse tests and limits

The exactfiniteprogram computes distances by directmedian minimization, separately implements the geometric equality predicates, and rejects a false3/16circlecoefficient, an incompleteunimodal-only circleclassification, an incompletemonotone-only intervalclassification, and the false minimum/integral interchange. It checks allreportedfamilies and the sharperprofilebound. The cleanrun occurs in an emptydirectory containing only the deliveredscript and matchesexpectedstdout. Program, output and runtimehashes are undercode/E_SP_STABILITY. No finite test proves a statement for arbitraryBVfunctions; the completeanalyticproofs do that. No formalverificationwasrun.

## Current editorial and independence boundary

The currentdraft changes credit and access descriptions, moves the unchangedprofiletheorem toSection1, cites the knowncoarea theorem instead of reproving it, addsoutlines and a178-wordabstract, and gives exactbibliographicmetadata plus recentmean-centeredcontext. The source's historicalmodelchecks remain attributed evidence, not newlyobservedchecks. Finalcurrent-auditprovenance, freshproofcomparison, finalrefereedisposition, exactthree-passbuild and visualinspection remain pending. Root has not yet read the isolatedfreshproof, which is not yet frozen.
