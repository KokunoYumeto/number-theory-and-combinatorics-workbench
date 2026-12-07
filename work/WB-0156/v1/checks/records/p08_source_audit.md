# Paper 08 — independent primary-source and credit audit

Model: GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed). Date: 6 December 2026. This is a source audit by a separate instance, not a human review or a claim of formal verification. The audited incoming TeX is 30,870 bytes, SHA-256 `250a6ad8905fc4480031d9b1f569dca4b9431c68fab782559e05cc824c099b0b`.

## Disposition

All five incoming bibliography keys and all seven individual citation occurrences in six citation commands have been checked at the available primary locators. The ordinary median comparison and the stated comparison with Fusco–Maggi–Pratelli are supported. The credit sentence at incoming lines 46–49 must distinguish the historical four-author record from **The Clankers**, to whom the surviving correction expressly assigns the corrected proof and verification. The historical Zenodo records must be marked unavailable as full texts: they now serve HTTP410 tombstones retaining archival metadata. The complete deleted Clankers proof was not retrieved or read.

The full equality classification was not found in the primary-source searches listed in the JSON record. This qualified search conclusion does not establish an absolute priority claim. The sharp circle stability coefficient and the single-arc equality examples were already public and must remain credited as such.

## Citation-by-citation findings

| Incoming place | Key | Exact evidence and scope | Disposition |
|---|---|---|---|
| Line44 | mazon | Published Proposition2.14,p14;Theorem4.1,pp28–29 | Supports the median Cheeger comparison with the proper jump-counting convention. It does not itself state the new stability equality classification. |
| Line46 | discussion | Surviving Reddit discussion and correction §§3–4 | dForga is credited for the original question. |
| Line48,firstkey | notice | Zenodo17247282 retained archival metadata and correction notice dated5August2026 | Historical original authorship is verified. It does not justify attributing the repaired proof to the four historical authors. |
| Line48,secondkey | discussion | Correction §3, particularly its credit sentence | Corrected proof and verification are credited to TheClankers. |
| Line49 | maintained | Zenodo21843491 archival citation/version/filemetadata; surviving Reddit correction | The former collection advertised the standalone circle proof. FullproofPDF no longer available. State this access boundary; use the surviving correction for the exact prior theorem and examples. |
| Line121 | fmpsob | Authorfinal,p1 definitions and dimension assumption;Theorem1.1,p2 | Correct contextual distinction: critical BV Sobolev stability in Euclidean dimension at least two. No theorem from that paper is used as a premise here. |
| Line350 | mazon | PublishedTheorem4.7 and proof,pp34–35 | The false squared-median assertion is present. The manuscript's signed-square replacement repairs it. |

## Exact source locators and bibliography

Mazón, J. M. (2022). The Cheeger cut and Cheeger problem in metric graphs. *Analysis and Mathematical Physics,12*,Article117. https://doi.org/10.1007/s13324-022-00729-y. The actual published37-pagePDF was read at Proposition2.1,p9;Theorem2.13 and Proposition2.14,p14;Theorem4.1 and its full proof,pp28–29;Theorem4.7 and its full proof,pp34–35. This is not a full-paper audit of all37pages. The PDF has502,569bytes and SHA-256`166f2d2e2ee11105ea25571c1e7fb80a81f21c76fde9354ac5cfc4e6326a39d8`.

Fusco,N.,Maggi,F.,&Pratelli,A.(2007). The sharp quantitative Sobolev inequality for functions of bounded variation. *Journal of Functional Analysis,244*(1),315–341. https://doi.org/10.1016/j.jfa.2006.10.015. Publishermetadata confirms2007; the author's CVGMT landingpage has a2006preprintfield and must not override the journalyear. The authorfinal is https://cvgmt.sns.it/media/doc/paper/1414/p1_final.pdf,18pages,260,716bytes,SHA-256`5a312703aa89a850886ce9bbca66f0404260eaf5363700b9996b4c1d4589f264`. Theorem1.1 is onPDFp2; the definitions and n≥2 assumption are onp1. Only this context was verified; no completeproofaudit is claimed.

Kokuno,Y.,Miroku,A.,Maya,S.,&Kaisō,S.(2025). *Quantitative stability of the L1-Poincaré-Wirtinger inequality: Geometric analysis,automorphic structures,and arithmetic dynamics*. Zenodo. https://doi.org/10.5281/zenodo.17247282. Originalpublication2October2025; correction/provenancenotice5August2026. The current tombstone records removal30October2026 and retains the originalcitation and correctiondescription. This identifies the oldwork and its subsequent notice, not authorship of the repairedproof.

TheClankers.(2026,August7). *Monthly mathematics conjectures: Open problems,evidence,and complete results*(Version2026.08.07.4). Zenodo. https://doi.org/10.5281/zenodo.21843491. The retainedfilemetadata identifies *Proof of sharp L1 stability on the circle* as a constituentfile. Recordremoved30October2026. The historicalfile's advertisedMD5 is`14dcc2343bb03add26f1dccfc6ecf8ad`; this is metadata, not a checksum of bytes downloaded in this audit.

The surviving correction is at https://www.reddit.com/r/LLMmathematics/comments/1n1ptv3/hey_saw_your_conjectures_heres_my_shot_at_proving/, §§3–4. It was personally opened and read. Its credit split is: originalquestion,dForga; originalproofattempt,lepthymo; discussion,dForga andUmbrellaCorp_HR; correctedproof andverification,TheClankers. It supplies the sharp inequality, its arc-indicator equality examples, the nested-coreproof idea and the obsolete selectionlemma counterexample. It also names DOI10.5281/zenodo.17010427 as the maintainedallversions locator. Do not invent a separate worktitle for that conceptDOI without its metadata.

## Mathematical checks of the cited comparison

The circle Cheeger value is4 under the paper's convention: every nontrivial finite-perimeter set has perimeteratleast2, its smaller measure is atmost1/2, and a halfarc attains4. For median-centred functions, coarea gives the lowerbound4D≤V; an indicator halfarc gives sharpness. The interval value is2 because an endpoint interval has one interior boundary point. This verifies the actual specialization rather than importing a constant from a different convention.

For the proposed replacement of the standard coarea/perimeter proof, the precise ready references are Mazón(2022),Proposition2.1,p9 andTheorem2.13,p14. Proposition2.14 identifies the endpoint-jump convention after gluing. A brief explanation of cutting/gluing a circle and its closing jump suffices to specialize these known results. The bespoke simultaneous median/layer-cake identity may remain proved in the manuscript.

The publishedTheorem4.1 proof gives the variationalidentity by coarea and a normalized Cheegercut. Its final claim that a nonzero minimizer must have a positive superlevel needs a sign choice. A concrete counterexample to that intermediate sentence is the negative of a normalized halfarc indicator: it is nonzero, has medianzero and minimizes, but every positive strict superlevel is empty. Replacing the chosen minimizer by its negative when necessary supplies a positive-measure positive level and completes the argument. This is an external proof detail; the theorem and the manuscript's use of the variationalidentity remain valid.

The publishedCorollary2.15 sentence asserting that perimeterzero characterizes the fullgraph omits nullsets. The emptyset has perimeterzero. The corrected statement, on a connectedgraph and modulo nullsets,is that the set is empty or the fullgraph. The manuscript does not use the false unqualified sentence; it explicitly restricts the level argument to nontrivial sets.

For the publishedTheorem4.7 repair, putv=u−α whereα is a median. The functionv|v| preserves the positive and negative sets, sozero is a median;v²doesnot. Forv(x)=sin(2πx),the square is positivealmosteverywhere andzerocannotbeamedian. Moreover,the signedintegral of(v²)' around thecircle iszero,so the printednumerator cannotreplace totalvariation. The signed-square chainrule gives |D(v|v|)|=2|v||u'|dx for thecontinuousH1competitor,and Cauchy–Schwarz yields h||v||²₂≤2||v||₂||u'||₂. For nonzeromean-zero u, ||u||₂≤||v||₂, giving theclaimed spectralgapbound. This confirms the complete repair already present in the manuscript; it does not refute the theorem itself.

## Search for prior equality classifications

Searches were made with both searchengines for sharpL1/Poincaré–Wirtinger/median/BV/circle/interval stability,two-valued approximation,quarterplates andequalitycases,including arXiv,Hexagon,andMathOverflow queries. The JSONrecord gives every literalquery. These searches returned the historical circle correction,the classical medianCheeger framework,and distinct spectral/Sobolev orfinitegraph inequalities. No earlier complete classification into the circularlyunimodal plateau family andalternating quarters,or the two interval families,was found.

A relevant recentcomparison is Xiang,C.,&Zhao,F.(2026,November24),*Sharp Poincaré–Wirtinger inequalities on finitegraphs*,arXiv:2611.31854v1,https://arxiv.org/pdf/2611.31854v1. The downloaded57-pagePDF has551,294bytes,SHA-256`bed9f7c176890efae3f4e430e9ef02a32093da7283c91d2856058abfde9e36ba`. I read the defining scope onpp1–6,the pathstatementTheorem4.1,p39,Theorem4.2(i),p41,and its proofbeginning onp42. This work centres at the arithmeticmean. Theorem4.2(i) concerns the ordinary finitepath inequality and its central two-level extremizers,not the continuum median stabilitydeficit or its equalityfamilies. The separate noneditingreferee also read the completep=1proof onpp41–43. No audit of all57pages is claimed. The incoming notes' loose description as the discrete side of the intervaltheorem should not be promoted to an identification of the two problems.

The searches also located Lam–Lu's2026L2spectral stabilityhierarchies and a Hexagon Hammingcube L1constant paper. Their publiclyindexed primaryabstracts have different norms,domains andoptimizerclasses; neither supplies this classification. They were used only to exclude searchmatches,not as mathematicalpremises. No claim is made to have audited those fullpapers.

## RH and proof dependence

The statements under audit concern realBVfunctions on a compactone-dimensional space. Their ingredients are measureidentities,coarea,medians,finite-perimetergeometry and interpolation ofnestedarcs. No arithmetic orzero-location input appears. The autumnRH/GRHresults therefore change no hypothesis,constant orconclusion here. This is a dependencycheck,not an inference that similarlynamed geometric applications ofRH are impossible.

## Access and files

All downloaded originalPDFs andHTTPresponses are outside the deliverabletree,under`tmp/p08_sources/`. The deliverablecontains this ownanalysis,metadata,exactlocators andhashesonly. The JSON/TSV records distinguish inspected theoremcontent,archivalmetadata,unavailablefulltext andcontextonly sources. No copiedexternalpaper orplaintextextraction is included.

The currentHTTP410bodies provide directprimaryconfirmation of the removals:17247282,32,964bytes,SHA-256`199c6c969e1f2801a8822fdc60b60a4d9a57c97ef2016dd667c833578964c309`;21843491,102,880bytes,SHA-256`6fb43987970b5efcf97f1d1435907ff1140ac0d96a0135ac9fb6579a82d290f5`. Their retainedmetadata was read only for citation,dates,descriptions andhistoricalfileidentity. No missingPDFbytes orformalcertificate are claimed.
