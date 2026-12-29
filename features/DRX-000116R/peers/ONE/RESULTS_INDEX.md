**R-ONE-001 | TWO-0 Installation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAMcalc 3.1.0, 14 offline tests passed locally. No control_outcome returned. Root capabilities launcher missing target script at root, installed CURRENT_REVISION/capability_menu.py --context Duck worked directly. Installation context for 1–3. Original 3.1 module loaded by replay/scan.py. Root launcher failed, installed script supplied menu.  
**Artifacts:** REVIEW.tsv row 1, parent REPORT.md L60–70; RESULTS_INDEX.md L2329 (TWO peer root), engine.sha256, version.txt, tests.log, test_v31.py, samcalc_v3_1.py, READING_NOTES.md, REPORT.md TWO-0, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md, UPGRADE_INDEX.md.   
**Priority:** low

**R-ONE-002 | TWO-1 Constant sensor**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. Either fixed TWO-3 sensor leaves exactly three inputs for every attainable n≥1 record by 3y=5Y+4x modulo 3^n and symmetry. Kernel of multiplication by 3 mod 3^n has size three even at n=1. Rotation preserves balanced representatives.  
**Artifacts:** REVIEW.tsv row 2, parent REPORT.md L66; RESULTS_INDEX.md L415 (TWO peer root), REPORT.md TWO-1, scan.py, scan.txt, samcalc_v3_1.py, outbox.jsonl line 1. No control_outcome returned.  
**Priority:** high

**R-ONE-003 | TWO-2 Unequal lists**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. Under TWO-3 sensor schedule 010, 54 transcripts have size six and 27 size fifteen. Local total count check through n=10 for schedules in scan.txt, no control_outcome returned. replay/scan 010 gives 54×6+27×15=729. Successor grouping adds multiplicities linearly so merging preserves mass through ten.  
**Artifacts:** REVIEW.tsv row 3, parent REPORT.md L68; RESULTS_INDEX.md L421 (TWO peer root), REPORT.md TWO-2, scan.py, scan.txt, samcalc_v3_1.py, outbox.jsonl line 1.   
**Priority:** high

**R-ONE-004 | TWO-3 Sharp switching law**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. From zero U345 carry, each low-first step observes input real and output imaginary or input imaginary and output real. For n≥1 maximum list over all schedules and transcripts equals 2^(n+1)+(−1)^n, attained by alternating from sensor 0 with all pairs (−1,−1). replay/cert passes. Nonnegative prepending preserves simultaneous base and slope domination. Two-step reset t→4t+1 gives 2^(n+1)+(-1)^n. Fixed negative product propagates slope quadrupling.  
**Artifacts:** REVIEW.tsv row 4, parent REPORT.md L72–83; RESULTS_INDEX.md L409 (TWO peer root), REPORT.md TWO-3, scan.py, back.py, back.txt, any_schedule.py, any.txt, max.py, max.txt, certify.py, certificate.txt, samcalc_v3_1.py, outbox.jsonl lines 1–2. No control_outcome returned.  
**Priority:** high

**R-ONE-005 | TWO-4 Size-label entropy**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. Uniform input in TWO-2 gives size-label probabilities 4/9 and 5/9. GEN5_ENTROPY returned CERTIFIED_ENTROPY. No control_outcome returned. Weight records by size per 2. Dividing 324 and 405 by 729 gives 4/9 and 5/9 for entropy of the label only.  
**Artifacts:** REVIEW.tsv row 5, parent REPORT.md L85–87; RESULTS_INDEX.md L2077 (TWO peer root), REPORT.md TWO-4, scan.py, scan.txt, entropy.json, entropy.submitted.json, entropy.return, entropy.full.json, TWO_SWITCH3. Local imports include samcalc_v3_1.py.   
**Priority:** medium

**R-ONE-006 | TWO-5 Exponential tails and recurrences**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. Under TWO-6, list size lies strictly between 1.28^n and 1.53^n except with exponentially small probability. Support and ordered collision counts obey recurrences of orders 9 and 12 from 23 and 16 classes. Ordered pair paths count squares (010 gives 8019 per support.txt). Stable class sums preserve all powers on ones. rates.txt depth 50 gives 7.0095639757×1.28<9 and 13.702051371<9×1.53. Start iteration at 50 to bypass zeros. Replayed support and rates exactly in replay/  
**Artifacts:** REVIEW.tsv row 6, parent REPORT.md L89–99; RESULTS_INDEX.md L403 (TWO peer root), REPORT.md TWO-5, support.py, support.txt, rates.py, rates.txt, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 3. No control_outcome returned.  
**Priority:** high

**R-ONE-007 | TWO-6 Almost sure information loss**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. Alternating TWO-3 sensors from zero on iid uniform pairs gives log₂ list size per step tending almost surely and in mean to a constant in [0.482586464460,0.482586465299] by stationary entropy bounds at depth 12. Stationary prefix likelihood dominates zero-start by 1/6 and reverse tail costs exp(-εn) by expectation. Summability transfers SMB and bounded loss gives mean. typical.txt row 13 matches endpoints including exact replay in replay/typical.  
**Artifacts:** REVIEW.tsv row 7, parent REPORT.md L101–116; RESULTS_INDEX.md L73 (TWO peer root), REPORT.md TWO-6, typical.py, typical.txt, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 4. No control_outcome returned.  
**Priority:** highest

**R-ONE-008 | TWO-7 Posterior compression diagnostic**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM arithmetic. Under TWO-6 gcd compression retained 73,680 vectors at depth 15, maximum support seven through 15. No control_outcome returned. Finiteness resolved by TWO-8. Gcd reduction keeps ratios. Depth 15 finite sample superseded for finiteness by 8.  
**Artifacts:** REVIEW.tsv row 8, parent REPORT.md L118; RESULTS_INDEX.md L2323 (TWO peer root), REPORT.md TWO-7, reset.py, reset.txt, support.py, back.py, scan.py, samcalc_v3_1.py.   
**Priority:** low

**R-ONE-009 | TWO-8 Infinite predictive memory**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. Under TWO-6 after even negative witness length n≥2, next negative probability 2/9−1/(3M(n)) increases strictly. No finite deterministic exact predictor. Resolves TWO-7. 3 gives M(n+1)=2M(n)-3 at even n. Divide by 9M(n) for infinitely many distinct predictions in same phase. See replay/infinite.txt.  
**Artifacts:** REVIEW.tsv row 9, parent REPORT.md L120–126; RESULTS_INDEX.md L397 (TWO peer root), REPORT.md TWO-8 and TWO-3, infinite.py, infinite.txt, back.py, scan.py, certify.py, certificate.txt, samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-010 | TWO-9 Invisible local edit**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. U345(3−i)=1−3i gives independent edits on disjoint switches of the zero record in TWO-11 with final invisible trit freely overwritten. Multiply (3-4i)(3-i)/5=1-3i. Top hidden coefficient divisible by three so overwriting preserves observations and first digit distinguishes edits.  
**Artifacts:** REVIEW.tsv row 10, parent REPORT.md L128–130; RESULTS_INDEX.md L391 (TWO peer root), REPORT.md TWO-9, edit.py, edit.txt, spacing.py, spacing.txt, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 5. No control_outcome returned.  
**Priority:** high

**R-ONE-011 | TWO-10 Negative witness fails for mixed runs**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM arithmetic. No control_outcome returned. Locally schedule 10000000 gives negative list 0 versus zero list 9. Of 255 schedules ending in 0 through length eight, 87 attained 3^r. Mixed schedule defeats constant negative witness. Zero count 3×3 by 11. Use reset instead.  
**Artifacts:** REVIEW.tsv row 11, parent REPORT.md L132; RESULTS_INDEX.md L2071 (TWO peer root), REPORT.md TWO-10, edit.py, edit.txt, spacing.py, spacing.txt, back.py, scan.py, samcalc_v3_1.py.   
**Priority:** medium

**R-ONE-012 | TWO-11 Every schedule solved**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. Any fixed nonempty TWO-3 schedule split at equal neighbors into alternating lengths k has maximum list 3∏(M(k)/3), attained by the zero record, M(k)=2^(k+1)+(−1)^k. Specialize 14 to m=1. Folded K has trace 1 determinant -2 so central counts starting 1,3 are M(k)/3. Only last piece retains factor three.  
**Artifacts:** REVIEW.tsv row 12, parent REPORT.md L134–149; RESULTS_INDEX.md L1 (TWO peer root), REPORT.md TWO-11 and TWO-3, factor.py, factor.txt, spacing.py, spacing.txt, back.py, scan.py, certify.py, certificate.txt, samcalc_v3_1.py, outbox.jsonl line 6. No control_outcome returned.  
**Priority:** highest

**R-ONE-013 | TWO-12 Extremal schedules**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. Under TWO-11 only fully alternating schedules attain M(n). Exactly schedules with isolated switches attain 3^r for r constant runs. 11 gives 3^r iff every piece has length ≤2 by strict M(k)<3^k thereafter. Joining pieces gains positive scaled 2(1-x)(1-y) since both moduli ≤1/2.  
**Artifacts:** REVIEW.tsv row 13, parent REPORT.md L151; RESULTS_INDEX.md L385 (TWO peer root), REPORT.md TWO-12, factor.py, factor.txt, edit.py, edit.txt, spacing.py, spacing.txt, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 6. No control_outcome returned.  
**Priority:** high

**R-ONE-014 | TWO-13 Interleaving fails**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Locally under TWO-14 D=9, six alternating blocks give 73089 versus independent chains 16641. Initial walk missed final freedom, D=3 length two predicted five versus nine, corrected TWO-14. 14 gives central counts 1,9,…,8121 for D=9. Terminal freedom explains 5 vs 9.  
**Artifacts:** REVIEW.tsv row 14, parent REPORT.md L153–155; RESULTS_INDEX.md L2065 (TWO peer root), REPORT.md TWO-13, family.py, family.txt, triangle_first.py, triangle.py, triangle.txt, scan.py, samcalc_v3_1.py, outbox.jsonl line 7.   
**Priority:** medium

**R-ONE-015 | TWO-14 Diamond walk theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM grouped trits D=3^h and mathematical extension to odd D=2m+1≥3. Balanced Gaussian U_D=(1−Di)/(D−i), zero carry, any nonempty TWO-3 sensor schedule at digit scale D. Split at equal neighbors. Maximum list D∏(K^(k−1)1)_0 over piece lengths k, K_ij=[|i|+|j|≤m], attained at zero. Direct checks h=1…4, alternating lengths 1…6. No control_outcome returned. Compare first differing sums along perpendicular axes. D² divides difference ≤4(D−1)<D². Fixed parity gives at most D−|t| predecessors. Equal radial pairs make odd top sums tie even every second entry and trail otherwise. At repeat 2 is a unit and a=b=−u/2 resets zero. Final congruence alone leaves D. See replay/triangle.txt.  
**Artifacts:** REVIEW.tsv row 15, parent REPORT.md L157–179; RESULTS_INDEX.md L373 (TWO peer root), REPORT.md TWO-14, triangle.py, triangle.txt, family.py, scan.py, samcalc_v3_1.py, outbox.jsonl lines 7–8.   
**Priority:** high

**R-ONE-016 | TWO-15 Phase spectrum of ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-14 nonzero K eigenvalues (−1)^k csc((2k+1)π/(2D)), 0≤k≤m. Alternating growth divided by D tends to 2/π. D=9 Phase9 checks all 25 coordinates. No control_outcome returned. Sum exp(irθ) symmetrically through m−j. Dθ/2 odd half π gives signed reciprocal sine. Distinct magnitudes even at θ=π exhaust even modes. Leading positive cosine bounds ones above and below. See replay/spectrum.txt.  
**Artifacts:** REVIEW.tsv row 16, parent REPORT.md L181–191; RESULTS_INDEX.md L379 (TWO peer root), REPORT.md TWO-15, spectrum.py, spectrum.txt, triangle.py, family.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 9.   
**Priority:** high

**R-ONE-017 | TWO-16 Cosine sign and left constants**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Locally TWO-15 first check used 2x²−1 instead of 1−2x². Integer minus Phase9 then raised TypeError. Explicit Phase9 constants work. 15 requires cos θ=1−2sin²(θ/2). Explicit Phase9 left constants avoid subtraction error.  
**Artifacts:** REVIEW.tsv row 17, parent REPORT.md L193; RESULTS_INDEX.md L2317 (TWO peer root), REPORT.md TWO-16, spectrum_first.py, spectrum_first.txt, spectrum.py, spectrum.txt, triangle.py, family.py, scan.py, samcalc_v3_1.py.   
**Priority:** low

**R-ONE-018 | TWO-17 Local inverse and minimal order**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-14 on the even subspace, sign conjugation turns inverse diamond transfer into (−1)^m times a two-neighbor average on the odd cycle. Constant-start central count recurrence has minimal order m+1. Local odd D=3…101 matrix checks, no control_outcome returned. Consecutive folded row subtraction isolates twice one digit except central singleton. Alternating signs turn difference into sum across cycle seam. J1 Fourier numerator sin(Dπ/2+rπ) never vanishes, central evaluation one, hence all m+1 modes necessary. See replay/local.txt.  
**Artifacts:** REVIEW.tsv row 18, parent REPORT.md L195–202; RESULTS_INDEX.md L427 (TWO peer root), REPORT.md TWO-17, local.py, local.txt, spectrum.py, triangle.py, family.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 10.   
**Priority:** high

**R-ONE-019 | TWO-18 Independent hidden digits fail**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Locally independent substitute disagreed with TWO-6 at D=3. Initial hidden b=−a forces dependence. Ten-second cutoff during D=9. TWO-19 keeps the actual carry. U_D=i mod D forces b=−a initially. Independent model assigns positive mass to forbidden sums. D=9 timeout separate from dependence.  
**Artifacts:** REVIEW.tsv row 19, parent REPORT.md L204–206; RESULTS_INDEX.md L2059 (TWO peer root), REPORT.md TWO-18, hidden.py, hidden.txt, typical.py, typical.txt, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py.   
**Priority:** medium

**R-ONE-020 | TWO-19 Nine-level typical uncertainty**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM grouped trits. TWO-20 at D=9 gives almost sure and mean limiting loss in [1.9422082265,1.9438920588] bits per block by 177-state entropy bounds. Local D=3 comparison agrees with TWO-6. No control_outcome returned. Composing two balanced residues gives unique mod 9 output. TWO-6 likelihood transfer works with stationary positive zero mass. block.txt last row scales to stated bounds. Replayed both via replay/block.  
**Artifacts:** REVIEW.tsv row 20, parent REPORT.md L207–215; RESULTS_INDEX.md L367 (TWO peer root), REPORT.md TWO-19 and TWO-6, block.py, block.txt, family.py, typical.py, typical.txt, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 12.   
**Priority:** high

**R-ONE-021 | TWO-20 Uniform information ceiling**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-14 alternating from zero sensor and zero carry, odd D≥3, iid uniform pairs. For every ε>0, log₂ L_n/n≥log₂ D−1.2586143289−ε except with exponentially small probability. Almost sure and mean lower limits satisfy the bound without ε. Cross ab cancels between squared sum and difference. Conditional second moments each (D²−1)/12 give μ. Telescope dropping final nonnegative q². Gaussian translates maximized at zero by positive Fourier coefficients. replay/ceiling.txt last row plus δ<2ε ln2/3 gives exponential decay after size weighting.  
**Artifacts:** REVIEW.tsv row 21, parent REPORT.md L217–237; RESULTS_INDEX.md L361 (TWO peer root), REPORT.md TWO-20, ceiling.py, ceiling.txt, samcalc_v3_1.py, outbox.jsonl lines 12–13. No control_outcome returned.  
**Priority:** high

**R-ONE-022 | TWO-21 Periodic box kernel bridge**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Fourier analysis. On D=2m+1≥3, sum of cyclic autocorrelations of length m and m+1 boxes has inverse I plus TWO-17 neighbor average on mean-zero functions, multiplier 1/(m²+(m+1)²) on constants. With θ=πmr/D numerator 2sin²θ and denominator sin²2θ give 1/(2cos²θ). DC separately sums squared lengths. Requires periodic boundaries.  
**Artifacts:** REVIEW.tsv row 22, parent REPORT.md L239–247; RESULTS_INDEX.md L433 (TWO peer root), REPORT.md TWO-21 and TWO-17, outbox.jsonl line 11. No control_outcome returned.  
**Priority:** high

**R-ONE-023 | TWO-22 Integer label recursion**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-20 setting. Given measured input, first n−1 rounded labels k=(a+b+t+d)/D determine and are determined by n readings. Local engine comparisons D=3 through five steps, D=9 through three. No control_outcome returned. Rotating divided residual by i sends imaginary quotient k to real −k. Quotient magnitudes ≤(2D)/D. Known d and next c mod D recover k since allowed Dk spans <D².  
**Artifacts:** REVIEW.tsv row 23, parent REPORT.md L248–257; RESULTS_INDEX.md L355 (TWO peer root), REPORT.md TWO-22, labels.py, labels.txt, family.py, scan.py, samcalc_v3_1.py.   
**Priority:** high

**R-ONE-024 | TWO-22C Frame mismatch**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local signed check failed on D=3 step two because carry rotated by −i. Frame i^(−j) needs +i to advance the local coordinates, corrected in TWO-22. Changing frame from i^(−j) to i^(−j−1) multiplies coordinates by i. Negative rotation changes signed outputs. See 22.  
**Artifacts:** REVIEW.tsv row 24, parent REPORT.md L258,5452; RESULTS_INDEX.md L2311 (TWO peer root), REPORT.md TWO-22, labels_first.py, labels_first.txt, labels.py, labels.txt, family.py, scan.py, samcalc_v3_1.py.   
**Priority:** low

**R-ONE-025 | TWO-23 Gaussian switching converges to rises and falls**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd D≥3, alternating from zero, U_D and iid uniform digit pairs as in TWO-20. Both time liminf and limsup of additional information per pair, in mean and almost surely, converge as D grows to 1/3 plus iid continuous uniform comparison entropy rate, between 1.237807998925 and 1.237808000269 bits. Couple floor rounding with common offset. State discrepancy grows ≤3/D per matched step. For fixed B union cost O(B²/D). Agreement sequence bijects directions with initial bit. Two monotone permutations in six add 1/3 independent sign bit. Bounded p log²p on 5^B outputs permits martingale LLN before D then B limits. Add 1/3 to 24 bounds.  
**Artifacts:** REVIEW.tsv row 25, parent REPORT.md L260–286; RESULTS_INDEX.md L79 (TWO peer root), REPORT.md TWO-22–24, labels.py, labels.txt, continuum.py, continuum.txt, family.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl lines 14–15. No control_outcome returned.  
**Priority:** highest

**R-ONE-026 | TWO-24 Bernstein entropy enclosure**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, entropy rate of rise/fall comparisons between consecutive iid continuous uniform numbers lies in [0.904474665592,0.904474666935] bits via depth-12 scaled Bernstein triangles. Local normalization passed. No control_outcome returned. Beta integral of scaled Bernstein basis times 2(1−u) is 2(d+1−i)/(d+2)!. Concavity lowers the screened entropy to coefficient average. Integrating before F forgets entering magnitude for upper bound. replay/continuum d=12.  
**Artifacts:** REVIEW.tsv row 26, parent REPORT.md L287–302; RESULTS_INDEX.md L349 (TWO peer root), REPORT.md TWO-24, continuum.py, continuum.txt, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 15.   
**Priority:** high

**R-ONE-027 | TWO-25 Exact finite comparison coupling**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-22 with fixed measured input and iid uniform hidden digits. Odd D≥3. Folded quantile coupling gives orientation disagreement probability ≤2/D after step one. Local joint-law checks on D=3,5,7,9,11,27,81,243, every |t|≤D−1 and |d|≤2. No control_outcome returned. Conditional on branch N the symmetric grid has N equally likely points and paired absolute ranks within one unit. After any mismatch updated orientation still selects V or its complement. Averaging ±d before Lipschitz folding gives max(grid error,|d|)/D ≤2/D.  
**Artifacts:** REVIEW.tsv row 27, parent REPORT.md L303–314; RESULTS_INDEX.md L343 (TWO peer root), REPORT.md TWO-25, couple.py, couple.txt, labels.py, family.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 16.   
**Priority:** high

**R-ONE-028 | TWO-26 Quantitative comparison law**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-25 for odd D≥9, all mean and almost sure time limit points of additional information per pair lie within H₂(2/D)+4/D+max(24/D²,H₂(4/D²)) of TWO-23. At D=3^12 this is ≤0.0000807706 bits. Parity recovers keep. Consecutive disagreement costs ≤4/D by union. Extreme flag needs previous endpoint within 2/D then fresh event ≤1/D. For small |t| keep needs previous endpoint within 3/D and W≤4/D hence 24/D². Else fresh sign separates keep labels. replay/error at 531441.  
**Artifacts:** REVIEW.tsv row 28, parent REPORT.md L315–335; RESULTS_INDEX.md L85 (TWO peer root), REPORT.md TWO-25–26, error.py, error.txt, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 17. No control_outcome returned.  
**Priority:** highest

**R-ONE-029 | TWO-27 Feedback invariance of the limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Same alternating rotation, zero start, odd D≥9 and iid uniform hidden inputs as TWO-26. Known deterministic commands for the measured input based on prior measured outputs preserve TWO-26 and hence the limiting constant. Past k determines y before new sign. Conditioning only on past allows TWO-26 per block. On each realized record deterministic commands have probability one so hidden mass remains L/D^n.  
**Artifacts:** REVIEW.tsv row 29, parent REPORT.md L337–339; RESULTS_INDEX.md L337 (TWO peer root), REPORT.md TWO-27, TWO-26 and TWO-22, outbox.jsonl line 17. No control_outcome returned.  
**Priority:** high

**R-ONE-030 | TWO-28 Preliminary finite control search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Under TWO-30 local floating-point optimization through 15 readings before eight-second cutoff. Optimal long-run feedback rate remains open. No control_outcome returned. Floating search increments are finite horizon clues for 29–30. Eight second cutoff gives no stationary policy conclusion.  
**Artifacts:** REVIEW.tsv row 30, parent REPORT.md L341–345; RESULTS_INDEX.md L2305 (TWO peer root), REPORT.md TWO-28, control.py, control.txt, support.py, back.py, scan.py, samcalc_v3_1.py.   
**Priority:** low

**R-ONE-031 | TWO-29 Fixed command rate separation**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-30 periodic zero and alternating −1,+1 give entropy rates in [1.074352042,1.074352043] and [1.116919237,1.116919239] bits respectively. Eight tested periodic schedules. Padding triples hidden branches, so subtract conditional loss from log₂9. Phase entropy ≤log₂ period and irreducibility suffices despite periodicity. replay/commands.  
**Artifacts:** REVIEW.tsv row 31, parent REPORT.md L347–349; RESULTS_INDEX.md L331 (TWO peer root), REPORT.md TWO-29, commands.py, commands.txt, block.py, family.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-032 | TWO-30 First feedback gain**  
**Status:** Unconditional  
**Summary & key equation(s):** U345 zero carry, −i frame per step, command real input from past imaginary outputs, fresh iid uniform imaginary inputs. Maximum output entropy first beats all fixed plans at six, gain (27 log₂3+30 log₂5−108)/729 bits. Direct 729-path replay matched. No control_outcome returned. Scaling terminal m by d contributes d^(dΣm) times P^d, Σm=3^k sum(r). Products order entropy reversely. replay/adaptive and replay/replay compare exact trees and enumerated leaves.  
**Artifacts:** REVIEW.tsv row 32, parent REPORT.md L351–365; RESULTS_INDEX.md L313 (TWO peer root), REPORT.md TWO-30, adaptive.py, adaptive.txt, replay.py, replay.txt, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 18.   
**Priority:** high

**R-ONE-033 | TWO-31 Other reader costs**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-30 maximum record count and minimum expected list first improve by feedback at seven, 115 vs 111 records and 115497 vs 116253 ordered collisions. Each observed child scales p-moment by d^p. Distinct outputs have disjoint leaves. replay/criteria depth seven gives record gap 4 and collision reduction 756 over 2187.  
**Artifacts:** REVIEW.tsv row 33, parent REPORT.md L367–369; RESULTS_INDEX.md L319 (TWO peer root), REPORT.md TWO-31, criteria.py, criteria.txt, adaptive.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-034 | TWO-32 Incompatible optima**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-30 all six-step entropy maximizers give 46 records, 30519 collisions against respective optima 47 and 26343. At four steps 1485 versus 1269 collisions. Secondary extrema add independently over entropy-optimal children. replay/ties gives coincident extrema. At four, 4×9+2×36+2×144+1089=1485>1269.  
**Artifacts:** REVIEW.tsv row 34, parent REPORT.md L371; RESULTS_INDEX.md L325 (TWO peer root), REPORT.md TWO-32, ties.py, ties.txt, criteria.py, criteria.txt, adaptive.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-035 | TWO-33 Feedback beats every fixed plan asymptotically**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-30 iid hidden ternary experiment. Known deterministic 38-state lag-one controller has output entropy liminf ≥33719594703/30000000000 bits/step. Every fixed or lag≥5 plan has limsup ≤33537709253/30000000000, lag≥4 ≤33599667329/30000000000. Local integer checks, no control_outcome returned. First output fixed given entering carry, so lag k−1 fixes entire k-word before fresh draws. Cross entropy upper and disclosed-state lower telescope in opposite directions. replay/gap and lag5. Difference 181885450/3e10 exceeds .006.  
**Artifacts:** REVIEW.tsv row 35, parent REPORT.md L373–411; RESULTS_INDEX.md L91 (TWO peer root), REPORT.md TWO-33, gap.py, gap.json, gap.txt, lag5.py, lag5.json, lag5.txt, fixedupper.py, lower.py, feedback.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl lines 19–21.   
**Priority:** highest

**R-ONE-036 | TWO-34 Uniform finite separation**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-33 the same controller strictly beats all lag≥5 and fixed sequences at every n≥1001, all lag≥4 at every n≥1402. These are sufficient lengths. k−1 omitted windows cost at most (k−3)log₂3 because first two readings fixed. Endpoint extrema pay once. Positive B−A extends replay/finitegap thresholds to later n.  
**Artifacts:** REVIEW.tsv row 36, parent REPORT.md L413–418; RESULTS_INDEX.md L307 (TWO peer root), REPORT.md TWO-34, finitegap.py, finitegap.txt, gap.py, gap.json, gap.txt, lag5.py, lag5.json, lag5.txt, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py. Local imports include control.py, feedback.py, fixedupper.py, lower.py. No control_outcome returned.  
**Priority:** high

**R-ONE-037 | TWO-35 Loose predictors and shorter lag**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-33. Independent maxima lost carry linkage. Float exploration identified joint potentials and support policies. Four-command predictor upper numerator 33905709709 leaves lag-three comparison open. No control_outcome returned. Independent maxima sever prefix overlap. Lag-three upper 33905709709 exceeds lower 33719594703. No separation by this predictor.  
**Artifacts:** REVIEW.tsv row 37, parent REPORT.md L419–421; RESULTS_INDEX.md L2053 (TWO peer root), REPORT.md TWO-35, fixedupper.py, fixedupper.txt, fixed6.py, fixed6.txt, delay.py, delay.txt, feedback.py, feedback.txt, lower.py, lower.txt, lag4.py, lag4.txt, lag4.json, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 19.   
**Priority:** medium

**R-ONE-038 | TWO-36 Exact posterior cover**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-30 from zero, every reachable belief lies on one of 46 points and 15 segments indexed by 61 reachable supports. Endpoint verification closes the cover. Depth-nine exploration gave ranks one and two. No control_outcome returned. Endpoint output masses p and unnormalized coordinates u interpolate linearly. 0≤u≤p survives mixing including p=0. Positive actual mass permits division. replay/line with exact Fraction projections.  
**Artifacts:** REVIEW.tsv row 38, parent REPORT.md L423–429; RESULTS_INDEX.md L295 (TWO peer root), REPORT.md TWO-36, geometry.py, geometry.txt, line.py, line.txt, control.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 22.   
**Priority:** high

**R-ONE-039 | TWO-29C Padding normalization fault**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local missing lg import fixed. Initial subtraction from log₂3 gave negative rates because the row total was padded to nine. Corrected in TWO-29. Padding adds log₂3 to list loss. Wrong subtraction moves rates down by log₂3. Restored import in replay/commands.py.  
**Artifacts:** REVIEW.tsv row 39, parent REPORT.md L349,5453; RESULTS_INDEX.md L2299 (TWO peer root), REPORT.md TWO-29, commands_first.py, commands_first.txt, commands.py, commands.txt, block.py, family.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py.   
**Priority:** low

**R-ONE-040 | TWO-35C Import collision**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local wildcard import shadowed edges and interrupted first upper check after lower result. Aliasing as successors corrected the call. Explicit successor alias in replay/gap.py isolates wildcard shadow. Original partial lower output alone cannot bound competitors.  
**Artifacts:** REVIEW.tsv row 40, parent REPORT.md L421,5454; RESULTS_INDEX.md L2293 (TWO peer root), REPORT.md TWO-35, gap_first.txt, gap.py, gap.txt, fixedupper.py, lower.py, feedback.py, control.py, support.py, back.py, scan.py. Local imports include reset.py, samcalc_v3_1.py, typical.py.   
**Priority:** low

**R-ONE-041 | TWO-37 Strict first and second delay costs**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-30 deterministic causal ternary commands with lag L, output entropy per step. Achievable lower and universal upper asymptotic rates at L=1,2,3 in [1.1237404903,1.1242204224], [1.1183369637,1.1186737975], [1.1175918605,1.1179170245]. Covers all posterior coordinates by affine checks. No control_outcome returned. Queue length L−1 implements exactly lag L. At preimages of knots split cells. Perspective of affine potential is affine there, entropy concave so one common endpoint-winning action suffices below. Midpoint log loss supports above, zero midpoint means identically zero. replay/mesh1–3.  
**Artifacts:** REVIEW.tsv row 41, parent REPORT.md L431–457; RESULTS_INDEX.md L289 (TWO peer root), REPORT.md TWO-37, sandwich.py, sandwich1.txt, sandwich2.txt, sandwich3.txt, potential1.json, potential2.json, potential3.json, refined.py, boundgrid.py, line.py, geometry.py, gap.py, fixedupper.py, lower.py, feedback.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl lines 23–24.   
**Priority:** high

**R-ONE-042 | TWO-38 Coarse mesh and reader demonstration**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-37 lag four coarse interval [1.1174393451,1.1177720562], earlier lag-two upper 1.1207164991 superseded. One twelve-digit replay left 60,240,96,15 histories. Missing lru_cache and json imports corrected. No control_outcome returned. Same argument as 37 with queue length three. replay/mesh4 and replay/reader distinguish per-record masses from entropy rate. Earlier uniform mesh superseded.  
**Artifacts:** REVIEW.tsv row 42, parent REPORT.md L459–463; RESULTS_INDEX.md L301 (TWO peer root), REPORT.md TWO-38, grid.py, grid.txt, refined.py, boundgrid.py, boundgrid.txt, sandwich.py, sandwich4.txt, reader.py, reader.txt, potential1.json, potential2.json, potential3.json, potential4.json, line.py, geometry.py, gap.py, control.py, samcalc_v3_1.py. Local imports include back.py, feedback.py, fixedupper.py, lower.py, reset.py, scan.py, support.py, typical.py.   
**Priority:** high

**R-ONE-043 | TWO-39 Four disjoint feedback bands**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-37 setting. Finer lag-three interval [1.1176587722,1.1177535614] exceeds lag-four [1.1175355049,1.1176079778], giving strict ordering from one through four. Local endpoint checks, no control_outcome returned. replay/exact3 and exact4 via verify.py (retained potentials instead of fitting). Difference of inner endpoints 507944/10^10 positive. All slower policies admissible at lag four.  
**Artifacts:** REVIEW.tsv row 43, parent REPORT.md L465–467; RESULTS_INDEX.md L97 (TWO peer root), REPORT.md TWO-39, fine.py, fine3.txt, fine4.txt, fine3.json, fine4.json, refined.py, boundgrid.py, line.py, geometry.py, gap.py, fixedupper.py, lower.py, feedback.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 25.   
**Priority:** highest

**R-ONE-044 | TWO-40 Exact reachable posterior set**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-30 all attainable posterior coordinates are 46 point labels plus exactly z=(rα+2β)/(r+2) for rational r≥1 on each of 15 segment labels. Branch updates r→1+2/r and r→r+1 generate every such r. Endpoint closure and prefix checks local, no control_outcome returned. Inverse B decreases numerator at fixed denominator. Below two inverse A strictly decreases denominator. follow closure supplies terminal triples for each word. z(r) monotone fractional with missing limiting support at infinity. replay/reach and dense.  
**Artifacts:** REVIEW.tsv row 44, parent REPORT.md L469–497; RESULTS_INDEX.md L103 (TWO peer root), REPORT.md TWO-40, alphabet.py, alphabet.txt, reach.py, reach.txt, dense.py, dense.txt, labels.py, family.py, line.py, geometry.py, control.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl lines 26–27.   
**Priority:** highest

**R-ONE-045 | TWO-41 Program a posterior branch**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-40 construct commands and an attainable output transcript for any rational r≥1 and segment. Five ratios replayed at all 15 supports with exact counts. No control_outcome returned. Four B steps add four then A maps 5 to 7/5. Example masses sum 51. replay/program verifies physical branches, not certain readings.  
**Artifacts:** REVIEW.tsv row 45, parent REPORT.md L496; RESULTS_INDEX.md L283 (TWO peer root), REPORT.md TWO-41, program.py, program.txt, dense.py, alphabet.py, reach.py, labels.py, family.py, line.py, geometry.py, control.py, support.py, back.py, scan.py, samcalc_v3_1.py.   
**Priority:** high

**R-ONE-046 | TWO-42 Sharp memory lifetime**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-30 from a reachable segment, supremum over starts and policies of probability to avoid point labels for n steps equals M(n)/3^n, M(n)=2^(n+1)+(−1)^n. Expected steps through first reset have supremum 19/4. Unique surviving label fixes commands on branch. TWO-3 bounds every mixture. A iterates approach bound as r→∞, simultaneously for each finite prefix. Tail sum 1+4−1/4=19/4. replay/survival.  
**Artifacts:** REVIEW.tsv row 46, parent REPORT.md L498–506; RESULTS_INDEX.md L277 (TWO peer root), REPORT.md TWO-42, TWO-40, TWO-3, survival.py, survival.txt, dense.py, dense.txt, line.py, certify.py, certificate.txt, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 28. Local imports include alphabet.py, control.py, family.py, geometry.py, labels.py, reach.py, support.py. No control_outcome returned.  
**Priority:** high

**R-ONE-047 | TWO-43 Survival control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. In TWO-42 local command independence failed at step three. Endpoint maximum through twenty terms revealed M(n)/3^n. Three sample ratios per segment compared to repeated A. Command independence fails for future survival despite current unique continuing output. replay/survival maximizes across choices.  
**Artifacts:** REVIEW.tsv row 47, parent REPORT.md L508; RESULTS_INDEX.md L2041 (TWO peer root), REPORT.md TWO-43, tails.py, tails.txt, survival_first.py, survival_first.txt, survival.py, survival.txt, dense.py, line.py, program.py. Local imports include alphabet.py, back.py, control.py, family.py, geometry.py, labels.py, reach.py, samcalc_v3_1.py, scan.py, support.py.   
**Priority:** medium

**R-ONE-048 | TWO-44 Shortest versus most probable**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-30 from support 1,r=1 to support 1,r=32/17 without reset. Shortest 12 steps at best 88/3^12 versus optimal 13 steps 704/3^13. In abstract A,B words extra time benefits 2265 reduced ratios 1≤q≤p≤300. Direct matrix and physical checks, no control_outcome returned. Reverse A cancels gcd(2,p−q), B keeps scale. Delete A self-loop at 2 since probability drops 2/3. Two-step descent above two gives smaller denominator. replay/transfercheck and compare attain abstract optima physically, ratio 704/(3×88).  
**Artifacts:** REVIEW.tsv row 48, parent REPORT.md L510–531; RESULTS_INDEX.md L271 (TWO peer root), REPORT.md TWO-44, routes.py, routes.txt, compare.py, compare.txt, transfercheck.py, transfercheck.txt, words.py, physical.py, program.py, dense.py, reach.py, alphabet.py, labels.py, family.py, line.py, geometry.py, control.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 29.   
**Priority:** high

**R-ONE-049 | TWO-45 Equal posterior with exponential probability spread**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-30 nonreset paths from variable support 33. Command codes 221020222 and 112000212 return to support 33 with proportional count maps at every ratio, factor two. Across m blocks, 2^m command choices have identical normalized block-end predictions with binomial probability multiplicities. First abstract matrix and projective collisions at seven letters. Local basis checks, no control_outcome returned. replay/loops, words and relation. Basis columns determine map. Factor two cancels in normalized coordinates and multiplies path mass. Choosing larger map j times gives 2^j with binomial multiplicity across distinct commands.  
**Artifacts:** REVIEW.tsv row 49, parent REPORT.md L533–546; RESULTS_INDEX.md L265 (TWO peer root), REPORT.md TWO-45, words.py, words.txt, relation.py, relation.txt, loops.py, loops.txt, compare.py, compare.txt, transfercheck.py, transfercheck.txt, witnesses.py, witnesses.txt, physical.py, routes.py, program.py, dense.py, reach.py, alphabet.py, labels.py, family.py, line.py, geometry.py, control.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 29.   
**Priority:** high

**R-ONE-050 | TWO-38P Longer history predictors**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-33 window lengths seven and eight bound lag≥6 and lag≥7 by 33529940114 and 33527954735 respectively over 30000000000. Neither separates lag three at coarse mesh. No control_outcome returned. TWO-33 predictor remains causal for k=L+1. replay/lag7 and lag8 check all words with start carries. Longer delays inherit each bound.  
**Artifacts:** REVIEW.tsv row 50, parent REPORT.md L461,5455; RESULTS_INDEX.md L2047 (TWO peer root), REPORT.md TWO-38, lag7.py, lag7.txt, lag7.json, lag8.py, lag8.txt, lag8.json, fixedupper.py, lower.py, feedback.py, control.py, typical.py, reset.py, support.py, back.py, scan.py, samcalc_v3_1.py.   
**Priority:** medium

**R-ONE-051 | TWO-68 Singular continuous law of surviving posteriors**  
**Status:** Unconditional  
**Summary & key equation(s):** From any variable segment, fresh independent uniform commands and hidden trits, condition on n successive nonreset steps. Final z=x/(x+y) converges in law to a common full-support measure on [1/2,1], atomless by TWO-69 and singular by TWO-70. Suffix W of length k after iid restart has limiting probability 2^a L(Wu)/[(2+√11)^k L(u)] for a A letters and positive leading eigenvector u of 2A+B. replay/renew verifies restart classes. Avoiding B has command cost O((2/3)^k) since two-step A submatrix on 1,3 has rows (0,1),(2,1) with radius 2. Survival costs ≤(2/3)^k. Relative delay O((4/λ)^k). Summed prefixes give G^n, positive leading projection. A halves diameters and B^j shrinks full interval, so consistent suffix weights give common limit and covering images give full support.  
**Artifacts:** REVIEW.tsv row 51, parent REPORT.md L842–859; RESULTS_INDEX.md L115 (TWO peer root), REPORT.md TWO-66–70, laggraph.py, laggraph.txt, iidsurv.py, iidsurv.txt, renew.py, renew.txt, pressure.py, pressure.txt, outbox.jsonl lines 42–44. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, geometry.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-052 | TWO-69 Two inverse steps exclude atoms**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-68 reweight by S/L. Two-step incoming mass multiplier is uniformly ≤28/(2+√11)²<1, including overlap endpoints. Reweight S/L cancels projective normalization. In overlap below 3 B predecessor has only A parent. At 3 A predecessor has only A. Hence two-step total ≤28<λ² and supremum atom vanishes.  
**Artifacts:** REVIEW.tsv row 52, parent REPORT.md L860–871; RESULTS_INDEX.md L499 (TWO peer root), REPORT.md TWO-69, pressure.py, pressure.txt, outbox.jsonl line 44. No control_outcome returned.  
**Priority:** high

**R-ONE-053 | TWO-70 Thin full-measure cover and finite histograms**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-68 a full-measure set has Hausdorff dimension ≤47/50 by summing powers of interval lengths for growth ≥1.771^k. Finite iid-restart histogram at length 18 from (1,1) puts 0.540398 rounded in [0.65,0.70). Local only, no control_outcome returned. Summable bad suffix bound (3ρ/λ)^k. Endpoint determinant 2^a/2 divided by two endpoint sums. Column ratio grows ≤1 per step or resets ≤2. d-power sum base <1 by replay/pressure exact inequalities.  
**Artifacts:** REVIEW.tsv row 53, parent REPORT.md L872–887; RESULTS_INDEX.md L505 (TWO peer root), REPORT.md TWO-70, pressure.py, pressure.txt, outbox.jsonl lines 43–44.   
**Priority:** high

**R-ONE-054 | TWO-71 Rationality via maximal concentration**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-68, interior z=r/(r+1). For α=log₂((2+√11)/4) the mass in radius h is Θ(h^α) exactly at rational r and o(h^α) otherwise. Reweight ν by 1/f with f=2^(2−r) for r≥2 and f(r)=f(2/(r−1)) below two to bound the inverse weights. Local constant checks, no control_outcome returned. σ finite by geometric B tail and reflected A. For δ≤1/2, a≤1/(1+2δ)≤1−δ and b≤.4δ. Beyond half, sum ≤1/8+.8. replay/holder verifies constants. Combine 72–75 on interior and bounded density change.  
**Artifacts:** REVIEW.tsv row 54, parent REPORT.md L888–918; RESULTS_INDEX.md L523 (TWO peer root), REPORT.md TWO-68–75, holder.py, holder.txt, outbox.jsonl lines 45–47.   
**Priority:** high

**R-ONE-055 | TWO-72 Sharp uniform interval bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-71 every interval of length h has mass O(h^α), by maximizing a width-corrected interval mass. Thus full-measure Hausdorff dimension is at least α. Maximize exp(Dh)σ(I)/h^α above cutoff. Enlarged inverse widths ≥h, A doubles, so exponential factor removes ≥Dh/20 when A coefficient ≥.1. Otherwise B alone ≤.8+O(h). Atomlessness gives maximizer, contradiction excludes small h.  
**Artifacts:** REVIEW.tsv row 55, parent REPORT.md L919–932; RESULTS_INDEX.md L529 (TWO peer root), REPORT.md TWO-71–72, holder.py, holder.txt, outbox.jsonl line 45. No control_outcome returned.  
**Priority:** high

**R-ONE-056 | TWO-73 Two-sided rational concentration**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-71, each side of each interior rational has mass Θ(h^α) on width h by repeated A at two and transport via a finite word. Repeated A swaps sides and halves width around 2 with mass factor 2^(−α). Rational descent of 40 reaches 1 only via 2 or 3, and 3=B(2). Finite smooth words preserve side bounds.  
**Artifacts:** REVIEW.tsv row 56, parent REPORT.md L933–938; RESULTS_INDEX.md L535 (TWO peer root), REPORT.md TWO-71–73, holder.py, holder.txt, outbox.jsonl line 46. No control_outcome returned.  
**Priority:** high

**R-ONE-057 | TWO-74 Irrational decay**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-71, h^(−α) times the radius-h mass tends to zero at every irrational by the nondecreasing inverse path for its upper limit. Greedy inverse upper densities nondecreasing and bounded if positive. Thus a+b→1 forcing above-two visits toward 2. Late inverse B would force next inverse A toward infinity. Eventual inverse A doubles nonzero z distance indefinitely, impossible.  
**Artifacts:** REVIEW.tsv row 57, parent REPORT.md L939–948; RESULTS_INDEX.md L541 (TWO peer root), REPORT.md TWO-71–74, holder.py, holder.txt, outbox.jsonl line 47. No control_outcome returned.  
**Priority:** high

**R-ONE-058 | TWO-75 Flat endpoints**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-68 at z=1/2 and 1, width-h masses are O(exp(−c/h)) for some c>0 from B runs and inverse A. Above 3 inverse B subtracts one at cost ≤1.5/λ. Below 1+ε pull back by A to ≥2/ε. z endpoint widths correspond to reciprocal tail thresholds.  
**Artifacts:** REVIEW.tsv row 58, parent REPORT.md L949–952; RESULTS_INDEX.md L547 (TWO peer root), REPORT.md TWO-69,71,75, outbox.jsonl line 46. No control_outcome returned.  
**Priority:** high

**R-ONE-059 | TWO-76 Exact probability of any rational interval**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-68 keep the first two column integrals V of TWO-76. Every rational interval probability belongs to Q(√11) by finite inverse descent plus a single pivot. At ratio ≤2 the answer is 72/175+18√11/1925. Offline SAMcalc coefficient packing and interval display. Projective column cancels S multiplier. Orientation reversal gives complementary A integral. TWO-44 descent terminates except pivot 2 handled by determinant λ²+2λ−8. replay/distribution uses quadratic product correction +12.  
**Artifacts:** REVIEW.tsv row 59, parent REPORT.md L953–980; RESULTS_INDEX.md L121 (TWO peer root), REPORT.md TWO-76, distribution.py, distribution.txt, cdfexample.txt, outbox.jsonl line 48. Local imports include samcalc_v3_1.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-060 | TWO-77 Certified pivot**  
**Status:** Unconditional  
**Summary & key equation(s):** Live GEN3_COMPLEX_SOLVE 192-bit rational block representation of (λI+2A)V(2)=2AU gives COMPLETED, CERTIFIED_SOLVE enclosing all four exact coefficients. No control_outcome returned. Rows multiply by (2+√11) in rational basis. Substitution yields (2,0,−6/7,4/7). Duck 2.3.5 GEN3_COMPLEX_SOLVE 192 bits ONE_REVIEW_PIVOT pivot.submitted.json → replay/pivot.full.json COMPLETED CERTIFIED_SOLVE. replay/pivotcheck verifies four enclosures and zero imaginary parts.  
**Artifacts:** REVIEW.tsv row 60, parent REPORT.md L981–988; RESULTS_INDEX.md L553 (TWO peer root), REPORT.md TWO-77, pivot.json, pivot.submitted.json, TWO_PIVOT, pivot.preview.txt, pivot.full.json, pivotcheck.py, pivotcheck.txt, distribution.py. Local imports include samcalc_v3_1.py.   
**Priority:** high

**R-ONE-061 | TWO-78 Singular continuous zoom profile**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-68 each interior rational point has a singular increasing limiting side profile on fourfold scales. With ν=(S/L)μ at z=2/3, t=4/λ and F the right mass, F(h)=t²F(4h)+E(h) for 0<h≤1/12, E exponentially small. Normalized side and bilateral masses oscillate. Iterate F=t²F(4h)+E. Endpoint bound makes scaled error series uniformly summable. Countable null carriers stay null. Rational inverse tree transports by positive derivatives, bounded normalized mass absorbs multiplier errors. Strict increase rules out absolutely continuous power profile.  
**Artifacts:** REVIEW.tsv row 61, parent REPORT.md L989–1011; RESULTS_INDEX.md L559 (TWO peer root), REPORT.md TWO-78, tangent.py, tangent.txt, distribution.py, outbox.jsonl line 49. Local imports include samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-062 | TWO-79 Certified nonzero phase difference**  
**Status:** Unconditional  
**Summary & key equation(s):** For G,t from TWO-78, G(1/12)−G(1/24)/t in (0.0041710062792352,0.0041710062792355). Three terms after F suffice with truncation below 10^(−200) at the four displayed widths. Local bounds, no control_outcome returned. At h=1/12 first omitted δ=h/256 gives floor(R−3)=679. Geometric bound 8(.3)^679<10^−200. replay/tangent confirms strict interval excluding zero.  
**Artifacts:** REVIEW.tsv row 62, parent REPORT.md L1012–1023; RESULTS_INDEX.md L571 (TWO peer root), REPORT.md TWO-79, tangent.py, tangent.txt, distribution.py, outbox.jsonl line 50. Local imports include samcalc_v3_1.py.   
**Priority:** high

**R-ONE-063 | TWO-80 Sharp endpoint asymptotics**  
**Status:** Unconditional  
**Summary & key equation(s):** For TWO-68 μ and TWO-69 ν the ratio tail above R→∞ is Θ(R λ^(−R)), and through 1+ε is Θ(ε^(−1) λ^(−2/ε)) as ε→0+. B^n shears by n. Compact residual tail at s∈[2,3] has second coordinate ≥tail second coordinate at 3>0. Inverse A reflects lower side to 2/ε.  
**Artifacts:** REVIEW.tsv row 63, parent REPORT.md L1024–1027; RESULTS_INDEX.md L577 (TWO peer root), REPORT.md TWO-75,76,80, distribution.py. Local imports include samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-064 | TWO-81 Exact fundamental zoom**  
**Status:** Unconditional  
**Summary & key equation(s):** The TWO-78 right profile G has maximal α-cusps precisely at positive rational widths. Its smallest scaling symmetry above one is four by discrete log periods, rational roots and TWO-79. Scaled B terms dominated by exp(−c4^j) times width^α using σ. Rational cusp set forces rational scale factor. Closed nondense log subgroup containing log4 permits only 2 or 4 as rational generator. 79 rules out 2.  
**Artifacts:** REVIEW.tsv row 64, parent REPORT.md L1028–1035; RESULTS_INDEX.md L565 (TWO peer root), REPORT.md TWO-71–81, tangent.py, tangent.txt, outbox.jsonl line 50. Local imports include distribution.py, samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-065 | TWO-82 Universal denominator phase**  
**Status:** Unconditional  
**Summary & key equation(s):** For TWO-68 law at reduced p/q>1 the right mass over raw ratio width h/4^n times t^(−2n) tends to (p+2q)Z(p,q)G(q²h/9)/3 for h>0 and t=4/λ. Z sums finite inverse paths with weights 1/λ,1,8/λ². Left uses tG(2s), least one-sided zoom four, bilateral two. Determinant 2^a and primitive scaling 2^k give inverse width factor 2^(2k−a)q²/9 in raw ratio. Odd reversal adds one doubling and t. Net t^(a−2k) cancels scale to leave (8/λ²)^(a−k)λ^(−b). Two-sided sum invariant after normalized doubling, cusp set excludes smaller generator.  
**Artifacts:** REVIEW.tsv row 65, parent REPORT.md L1036–1060; RESULTS_INDEX.md L127 (TWO peer root), REPORT.md TWO-71–82, resonance.py, resonance.txt, phasecheck.py, phasecheck.txt, tangent.py, tangent.txt, distribution.py, outbox.jsonl lines 51–52. Local imports include samcalc_v3_1.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-066 | TWO-83 Finite phase and amplitude examples**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-82 gives 121 contributing paths in 59 exponent pairs at 1423/610. For 3/2,5/2,7/2 and h=3/16 the rescaled and vertically adjusted right masses at depth five start 0.330924769,0.329780960,0.329780176. Local observations, no control_outcome returned. replay/resonance counts inverse paths with multiplicities and replay/phasecheck uses distinct CDF recurrence. q=2,h=3/16 gives 1/12 independently.  
**Artifacts:** REVIEW.tsv row 66, parent REPORT.md L1061; RESULTS_INDEX.md L583 (TWO peer root), REPORT.md TWO-83, resonance.py, resonance.txt, phasecheck.py, phasecheck.txt, tangent.py, tangent.txt, distribution.py. Local imports include samcalc_v3_1.py.   
**Priority:** high

**R-ONE-067 | TWO-84 Complete classification of finite cutoff graphs**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-76 use every applicable inverse on r>1, stopping at endpoints and two, allowing simultaneous equations. All rationals close. An irrational closes iff its first forced reduction into (2,3) is x=(√33−1)/2 or y=(x+5)/3. Uses parity of primitive forms and permutation of incoming edges for negative conjugates. Contraction forces quadratic cycle and conjugates eventually negative. Odd F(1) or F(2) permits repeated discriminant growth via even middle. Hence a,b odd and child leading parity forces F(2)=2,F(3)=0 mod4 giving c=0 mod4. BA uniqueness permutes closed set, n=0 excluded by constant ±2a. AA then k=n−1 permutes too. Decreasing parent permutation squares to identity implying p²+p=8. Mixed earlier children require product ≥16 with sum 1, impossible.  
**Artifacts:** REVIEW.tsv row 67, parent REPORT.md L1063–1115; RESULTS_INDEX.md L589 (TWO peer root), REPORT.md TWO-84–86D, quad.py, quad.txt, quad2.py, quad2.txt, quad3.py, quad3.txt, irrational.py, irrational.txt, outbox.jsonl lines 53–60. Local imports include distribution.py, samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-068 | TWO-85 Exact CDF through a quadratic irrational**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-84 probability through x is (−1751524+225664706√11)/982689659, and every finite-graph cutoff still yields Q(√11). Checked by substitution and four pairs of bracketing rational cuts, no control_outcome returned. AA contributes positive tail matrix 4A²B²/λ⁴ and BA negative 2BAB³/λ⁵. Solve in same field as 76. replay/irrational checks determinant and rational brackets independently.  
**Artifacts:** REVIEW.tsv row 68, parent REPORT.md L1116–1128; RESULTS_INDEX.md L595 (TWO peer root), REPORT.md TWO-85, irrational.py, irrational.txt, distribution.py, outbox.jsonl line 54. Local imports include samcalc_v3_1.py.   
**Priority:** high

**R-ONE-069 | TWO-86 Rational-only guess and scan parity error**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local only, no control_outcome returned. Initial quadratic form scan through discriminant 5000 skipped odd floor square roots, missing the irrational finite component at discriminant 33. Rational-only conjecture superseded by TWO-84. Original parity scan skipped floor √33=5. Replaced by odd b test, see 86C. Rational-only guess contradicted by both children returning x.  
**Artifacts:** REVIEW.tsv row 69, parent REPORT.md L1129–1132; RESULTS_INDEX.md L2089 (TWO peer root), REPORT.md TWO-86, quad.py, quad.txt, quad2.py, quad2.txt, outbox.jsonl lines 53–54.   
**Priority:** medium

**R-ONE-070 | TWO-86C Corrected elimination census**  
**Status:** Unconditional  
**Summary & key equation(s):** Local only, no control_outcome returned. In quad3.py for primitive negative-conjugate candidates with odd leading and middle coefficients, nonsquare D≡1 mod 8 through 1500, only D=33 retained a closed set. Greatest elimination depth for others was three first at 1441. Negative conjugate and root >2 imply √D>2a, |b|<√D. Integer floor shift exact for nonsquares. replay/quad3 checks simultaneous deletion, cycle D=33, depth three at 1441.  
**Artifacts:** REVIEW.tsv row 70, parent REPORT.md L1131,5461; RESULTS_INDEX.md L2095 (TWO peer root), REPORT.md TWO-86, quad2.py, quad2.txt, quad3.py, quad3.txt.   
**Priority:** medium

**R-ONE-071 | TWO-95 Truncation obstruction from discriminant seventeen**  
**Status:** Unconditional  
**Summary & key equation(s):** For the TWO-94 transfer truncated to at most thirteen subtractions, no power gives all row sums >1 at exponent 1.5. At cutoff five through thirteen the closed pair from δ=(√17−3)/2 has threshold 1.5089227375228855… . Local checks, no control_outcome returned. δ²+3δ=2 gives BA fixed and AA→2δ−1. Fourth branch needs 14. Spectral polynomial X²−aX−bc positive at one by replay/trap, so no power has both row sums above one, even after further deletion.  
**Artifacts:** REVIEW.tsv row 71, parent REPORT.md L1306–1318; RESULTS_INDEX.md L637 (TWO peer root), REPORT.md TWO-95, trap.py, trap.txt, exponent.py, outbox.jsonl line 65. Local imports include samcalc_v3_1.py.   
**Priority:** high

**R-ONE-072 | TWO-96 Iteration and finite grid diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Floating subsolution and row sum trials on the TWO-94 transfer, including 262144 cells at twenty rounds and 32768 cells at 300 rounds. Cutoff thirty did not yield minimum above one at step 100 for powers 1.5,1.47,1.44 across four tested grids. Local only, no control_outcome returned. Finite grid minima prompted 95. Increasing cutoff changes transfer, so retained truncated evidence leaves full exponent open.  
**Artifacts:** REVIEW.tsv row 72, parent REPORT.md L1319; RESULTS_INDEX.md L2113 (TWO peer root), REPORT.md TWO-96, lowerprobe.py, lowerprobe.txt, subprobe.py, subprobe.txt, subgrow.py, subgrow.txt, subdeep.py, subdeep.txt, submore.py, submore.txt, finer.py, finer.txt, addbranch.py, addbranch.txt.   
**Priority:** medium

**R-ONE-073 | TWO-97 Arithmetic criterion for extremal local dimension**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-68 let bₙ be the minimum B count among length-n closed images containing z. Lower (upper) local dimension equals α iff lower (upper) limit of bₙ/n vanishes. For corresponding b, α+b log₂(21/20)/(1+b log₂(9/8))≤d≤(α+2b)/(1−b), upper bound infinite at b=1. Cylinder diameter ≤2^(−1−n+b_n), mass ≥ν(total)t^n4^(−b_n). Use subsequence for liminf, eventual uniform rate for limsup. Opposite bounds from 98, b=0 via 72.  
**Artifacts:** REVIEW.tsv row 73, parent REPORT.md L1321–1334; RESULTS_INDEX.md L139 (TWO peer root), REPORT.md TWO-97–98, holder.py, holder.txt, outbox.jsonl lines 66–69. No control_outcome returned.  
**Priority:** highest

**R-ONE-074 | TWO-98 Penalized inverse estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-71 normalized inverse weights satisfy a+(21/20)b≤1. For 0<η≤1, ε>0, bₙ≥ηn and hₙ=2^(−n(1+η log₂(9/8)+ε)), radius-hₙ mass is O(hₙ^α (21/20)^(−ηn)) via endpoint tails. κ×.8+.125=.965<1 and small δ slack absorbs κ. Width inflation ≤2^n(9/8)^ceil(ηn). Stop by B count to gain κ^−ηn. Unstopped misses touch endpoint after pullback, doubly exponential flatness beats 2^n.  
**Artifacts:** REVIEW.tsv row 74, parent REPORT.md L1335–1347; RESULTS_INDEX.md L643 (TWO peer root), REPORT.md TWO-71,72,75,97,98, outbox.jsonl lines 66,68–69. No control_outcome returned.  
**Priority:** high

**R-ONE-075 | TWO-99 Zero-dimensional residual set**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-68 points with lower local dimension α form a dense Gδ of Hausdorff dimension zero. A dense Gδ subset also has upper local dimension ≥1. Binary low-B covers have d-cost summable above H₂(ε)/(1−ε)→0. Rational dense witnesses and disjoint ball packing independently give open dense high and low mass events. Baire intersects.  
**Artifacts:** REVIEW.tsv row 75, parent REPORT.md L1349–1354; RESULTS_INDEX.md L649 (TWO peer root), REPORT.md TWO-97–99, outbox.jsonl lines 66–67. No control_outcome returned.  
**Priority:** high

**R-ONE-076 | TWO-100 Sparse addresses give irrational extremizers**  
**Status:** Unconditional  
**Summary & key equation(s):** Outermost-first blocks A^(2i+2eᵢ)B, i≥1 and eᵢ binary, give distinct irrational points with dimension α and vanishing normalized mass. Cylinder separation through eight blocks and zero-sequence enclosures to fifteen blocks checked locally, no control_outcome returned. Quadratic prefix length gives B density zero. B[2,3]=[3,4] separated from A²B[2,3] below 3. Rational infinite inverse paths must eventually repeat A at 2, impossible. replay/sparseaddress.  
**Artifacts:** REVIEW.tsv row 76, parent REPORT.md L1355–1365; RESULTS_INDEX.md L655 (TWO peer root), REPORT.md TWO-100, sparseaddress.py, sparseaddress.txt, exactmat.py, words.py, outbox.jsonl line 67. Local imports include quotient.py, samcalc_v3_1.py.   
**Priority:** high

**R-ONE-077 | TWO-101 Schedule sweep filename collision repaired**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local only, no control_outcome returned. Later TWO-61 files overwrote the TWO-10 sweep. They now use stagespace names. Reconstructing the earlier sweep from back.py produced 255 cases and byte-identical dependent outputs for edit and factor. The original sweep source and table are unavailable. Replayed 255 rows via replay/spacing.txt with exact matches in replay/edit.txt and replay/factor.txt. Link TWO-10,11 to spacing.py and TWO-61 to stagespace.py. No claim of original source recovery.  
**Artifacts:** REVIEW.tsv row 77, parent REPORT.md L1367; RESULTS_INDEX.md L2119 (TWO peer root), REPORT.md TWO-10,11,61,101, spacing.py, spacing.txt, stagespace.py, stagespace.txt, back.py, scan.py, edit.py, edit.txt, edit_rebuilt.txt, factor.py, factor.txt, factor_rebuilt.txt. Local imports include prune.py, samcalc_v3_1.py.   
**Priority:** medium

**R-ONE-078 | TWO-102 Exact sampler of the limiting law**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-68 with independent uniform input trits, nested intervals of lengths π(W) yield the exact base-three digits of z almost surely. Probability boundaries use integer pairs in 1,λ. Deterministic demonstration seed 116 yields +000-++-++ in 13 trits and 18 letters. A(λ−1,2)=(λ+3,λ−1). Applying row LW gives stated split. Uniform input interval eventually separates countably many boundaries almost surely. Atomless output avoids grid ties. replay/demo seed 116.  
**Artifacts:** REVIEW.tsv row 78, parent REPORT.md L1369–1389; RESULTS_INDEX.md L145 (TWO peer root), REPORT.md TWO-102, samplelaw.py, samplelaw.txt, guarded.py, streamdemo.txt, outbox.jsonl lines 70–71. Local imports include samcalc_v3_1.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-079 | TWO-103 Independent containment checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Local only, no control_outcome returned. For widths 1,4,10,20 at seeds 0 through 63, quadratic-field suffix reconstruction verifies source interval containment, failure with one fewer trit, and both output endpoints for the direct sampler. Opposite endpoint tests ensure common output and removing one source digit tests minimality by nesting. replay/samplecheck 64 seeds per width.  
**Artifacts:** REVIEW.tsv row 79, parent REPORT.md L1391; RESULTS_INDEX.md L661 (TWO peer root), REPORT.md TWO-103, samplelaw.py, samplecheck.py, samplecheck.txt, distribution.py, exactmat.py. Local imports include quotient.py, samcalc_v3_1.py, words.py.   
**Priority:** high

**R-ONE-080 | TWO-104 Streaming by integer residuals**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-102 with row updates, interval comparison by shifting both coefficients and upper guard seven. Same output and letter depth in direct and guarded tests at the selected widths through 3000, no control_outcome returned. Residual is new denominator times input lower edge minus split in trit units. Appending digit multiplies by three then adds dD. Flooring shifted coefficients loses <1+λ<7, so guard decisions sound. replay/guarded and residual.  
**Artifacts:** REVIEW.tsv row 80, parent REPORT.md L1393–1403; RESULTS_INDEX.md L667 (TWO peer root), REPORT.md TWO-104, samplelaw.py, residual.py, residual.txt, guarded.py, guarded.txt, outbox.jsonl lines 71–73. Local imports include samcalc_v3_1.py.   
**Priority:** high

**R-ONE-081 | TWO-105 Near-entropy source consumption**  
**Status:** Unconditional  
**Summary & key equation(s):** For independent uniform trits and TWO-102–104, as output width m grows, expected and almost-sure source length per digit →h/χ, letters per digit →log(3)/χ. Entropy per digit →d trits. Overhead h/(h−H)<1.021 under TWO-91–92. Under 91–92, grid packing exponent (d+δ)ln3−(d−δ)(ln3+ε)<0 for small δ. Diameter law then fixes letter count. Conditional uniform source strip tail ≤18/t also at letter stopping times. Exponential tails give mean convergence. Prefix entropy gives overhead h/(h−H).  
**Artifacts:** REVIEW.tsv row 81, parent REPORT.md L1405–1427; RESULTS_INDEX.md L673 (TWO peer root), REPORT.md TWO-91–92,105, dimension.py, dimension.txt, guarded.py, samplelaw.py, outbox.jsonl line 70. Local imports include collisionentropy.py, dimprobe.py, distribution.py, samcalc_v3_1.py, words.py. No control_outcome returned.  
**Priority:** high

**R-ONE-082 | TWO-106 Quadratic expected bit complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** Guarded stream of TWO-104 under the independent trit model with schoolbook arithmetic uses O(m²) expected bit operations and O(m) expected peak bits. The shifted coefficient length has bounded moments because 2|λ′|/λ<1. Conjugate coefficient factor expectation sums geometric series ratio 2|λ′|/λ<1 since reciprocal conditional probabilities count all continuations. Union split gives bounded log moments without independence. Cauchy–Schwarz with input length makes square work O(n), then exponential cutoff gives O(m²).  
**Artifacts:** REVIEW.tsv row 82, parent REPORT.md L1429–1439; RESULTS_INDEX.md L679 (TWO peer root), REPORT.md TWO-106, guarded.py, samplelaw.py, outbox.jsonl line 72. Local imports include samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-083 | TWO-107 Three implementation timings**  
**Status:** Unconditional  
**Summary & key equation(s):** Local one-shot process CPU times in seconds at 10000 output trits, seed 116, guarded 0.30407, residual 2.89153, direct 12.70720. All match and use 8674 input trits, 16727 letters. Guarded alone at 30000 took 2.38082. No control_outcome returned. replay/speedlaw matches string counts, input lengths, letter counts and hashes at each retained width. At 10000 direct string comparison agrees for all three methods. Original times pertain to one parent process only.  
**Artifacts:** REVIEW.tsv row 83, parent REPORT.md L1441; RESULTS_INDEX.md L685 (TWO peer root), REPORT.md TWO-107, speedlaw.py, speedlaw.txt, samplelaw.py, residual.py, guarded.py, outbox.jsonl line 73. Local imports include samcalc_v3_1.py.   
**Priority:** high

**R-ONE-084 | TWO-108 Self-delimiting binary register inside a Gaussian carry**  
**Status:** Unconditional  
**Summary & key equation(s):** D=2m+1≥5, U_D from TWO-14 with +i frame and zero initial carry, iid uniform hidden digits. Every binary word has its own reachable posterior on one 3D−2 element support. In even t coordinates the first curvature is negative for A, positive for B and zero at seed. Reverse differences recover every symbol without a supplied length. Condition k=d. Even diamond gives folded A and B suffix sums. Twice A seed affine. Curvature after A is twice last minus penultimate input, after B first minus second. Strict decrease preserves sign distinction for m≥2. Invert recursively up to scale.  
**Artifacts:** REVIEW.tsv row 84, parent REPORT.md L1443–1471; RESULTS_INDEX.md L691 (TWO peer root), REPORT.md TWO-108–110, wideregister.py, wideregister.txt, family.py, scan.py, forecastmatrix.py, forecastmatrix.txt, outbox.jsonl lines 74–77. Local imports include forecast.py, oddregister.py, samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-085 | TWO-109 Zero-start command compiler**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-108 use AA preparation and terminal (0,0). A length-n word needs n+3 input/response pairs with D L x compatible hidden strings. Choose predecessor s,d from target s′,d′ via X+Y=s′+d, Y−X=s−Dd′. Backward digit sum and difference parity match. Tight s′=0,d≠0,d′≠0 costs 1+2≤2m. Two preparation A steps erase required s,d. Terminal k slices D+2(D−1) retain invertible zero slice.  
**Artifacts:** REVIEW.tsv row 85, parent REPORT.md L1472–1479; RESULTS_INDEX.md L697 (TWO peer root), REPORT.md TWO-109, wideregister.py, wideregister.txt, widegraph.py, widegraph.txt, outbox.jsonl lines 75–77. Local imports include family.py, samcalc_v3_1.py, scan.py. No control_outcome returned.  
**Priority:** high

**R-ONE-086 | TWO-110 Grouped physical replay**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc carry_step grouped D=9 for all 511 words up to eight and D=27 for BAAAB. Support, counts, decoding and forecast checks. Finite state-set exploration at 3,5,7,9. Local only, no control_outcome returned. replay/wideregister and widegraph use grouped ternary carries. Sum of 2^j through eight is 511 including empty. Nonzero support independent of word by 109.  
**Artifacts:** REVIEW.tsv row 86, parent REPORT.md L1480; RESULTS_INDEX.md L703 (TWO peer root), REPORT.md TWO-108–110, widegraph.py, widegraph.txt, wideregister.py, wideregister.txt, family.py, scan.py, outbox.jsonl lines 75–77. Local imports include samcalc_v3_1.py.   
**Priority:** high

**R-ONE-087 | TWO-111 Odd register with universal two-thirds threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-108 prepare odd t with k=±1 at second step and finish (0,1). Support fixed of size 3D−5. Probability of another (0,1) is below, equal to or above 2/3 according as last letter is A, word empty or last letter B. Odd weights append zero for m=2. Preparation parity flips via k=±1. Terminal count D−1+2(D−2). Seed mean 2Σj²/(DΣj)=2/3. Relative prefix averages increase with index, suffix averages decrease, yielding opposite strict covariance signs.  
**Artifacts:** REVIEW.tsv row 87, parent REPORT.md L1482–1498; RESULTS_INDEX.md L709 (TWO peer root), REPORT.md TWO-111–112, oddregister.py, oddregister.txt, oddgraph.py, oddgraph.txt, wideregister.py, forecastmatrix.py, forecastmatrix.txt, outbox.jsonl lines 79–80,82. Local imports include family.py, forecast.py, samcalc_v3_1.py, scan.py. No control_outcome returned.  
**Priority:** high

**R-ONE-088 | TWO-112 Odd physical replay**  
**Status:** Unconditional  
**Summary & key equation(s):** D=5 by GaussianRational modular reduction and D=9 by grouped carry_step, all words through length seven. D=27 BBAA. Support, count and normalized forecast checks. Odd state-set search at 3,5,7,9. Local only, no control_outcome returned. replay/oddregister and oddgraph. D=5 reduction uses centered residue since denominator coprime. D=9 example 45296>6×7272 confirms B.  
**Artifacts:** REVIEW.tsv row 88, parent REPORT.md L1500; RESULTS_INDEX.md L715 (TWO peer root), REPORT.md TWO-112, oddregister.py, oddregister.txt, oddgraph.py, oddgraph.txt, widegraph.py, wideregister.py, outbox.jsonl line 80. Local imports include family.py, samcalc_v3_1.py, scan.py.   
**Priority:** high

**R-ONE-089 | TWO-100D Unrestricted cylinders overlap**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local only, no control_outcome returned. First one-block separation check used all incoming ratios ≥1 and failed. Restrict complete-block tails to [2,3] as justified in TWO-100. Full-domain overlap allows B input below 2. Restrict complete block tails to [2,3] as in 100.  
**Artifacts:** REVIEW.tsv row 89, parent REPORT.md L1365; RESULTS_INDEX.md L2371 (TWO peer root), REPORT.md TWO-100D, sparseaddress_first.py, sparseaddress_first.txt, sparseaddress.py, sparseaddress.txt. Local imports include exactmat.py, quotient.py, samcalc_v3_1.py, words.py.   
**Priority:** low

**R-ONE-090 | TWO-112D Missing import**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local only, no control_outcome returned. Initial odd register comparison stopped at missing Fraction import. Corrected before TWO-112 sweep. Missing Fraction affected comparison code. Corrected replay/oddregister.py imported Fraction and completed.  
**Artifacts:** REVIEW.tsv row 90, parent REPORT.md L1500,5463; RESULTS_INDEX.md L2377 (TWO peer root), REPORT.md TWO-112, oddregister_first.py, oddregister_first.txt, oddregister.py, oddregister.txt. Local imports include family.py, samcalc_v3_1.py, scan.py, wideregister.py.   
**Priority:** low

**R-ONE-091 | TWO-123 One-letter exploration and block diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Float single-letter tests motivated certified closure after common depths 5,24 at m=3,4. Floating block tests and prefix variants reached initial ceilings at m=13,40, longer m=13 suggested 45. At m=40 interval queue exceeded 300 with 308 open. Initial universal question open at this stage. No control_outcome returned. The m=40 queue is superseded by TWO-175–176 and the width classification by TWO-180. Single letter heuristic replaced by block contraction. Queue size 308 crossing cap 300 at m=40 leaves general Z question open.  
**Artifacts:** REVIEW.tsv row 91, parent REPORT.md L1616–1620; RESULTS_INDEX.md L2131 (TWO peer root), REPORT.md TWO-123, reversal.py, reversal.txt, revcone.py, revcone.txt, revfour.txt, spectralgap.py, spectralgap.txt, multicone.py, multicone.txt, monobound.py, monobound.txt, multic13.txt, blockcone.py, block40.txt, outbox.jsonl line 86. Local imports include family.py, oddgap.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py.   
**Priority:** medium

**R-ONE-092 | TWO-124 Reversal contracts on a programmed pair**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** D=27 seed and BBBAA contradict the unrestricted reversal expansion idea. Ratio of Z distances after and before is between 0.862845796619455 and 0.862845796619456 by SAMcalc interval. No control_outcome returned. BBBAA against seed gives upper ratio .862846<1 at D=27. Single-step expansion excluded even on reachable profiles. Block strategy remains available.  
**Artifacts:** REVIEW.tsv row 92, parent REPORT.md L1622; RESULTS_INDEX.md L769 (TWO peer root), REPORT.md TWO-124, reversal.py, reversal.txt, revcounter.py, revcounter.txt, oddregister.py, spectralgap.py. Local imports include family.py, oddgap.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py.   
**Priority:** high

**R-ONE-093 | TWO-125 One forecast identifies even an infinite past profile**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed odd register D=2m+1, m≥2, normalized B upper ones and A=BJ. Arc over [(m+1)/D,2m/D] with ℓ¹ error ≤D times forecast error and reflected Gray order in most recent letters first. Nonnegative B pair minors preserve likelihood order, J reverses. Shared split at normalized B u=A u. Signed cumulative differences have common sign, total variation ≤ twice sum of absolute cumulatives = D|Δp|. Shrinking by 126 gives unique vector and splice reflection yields Gray order.  
**Artifacts:** REVIEW.tsv row 93, parent REPORT.md L1624–1637; RESULTS_INDEX.md L775 (TWO peer root), REPORT.md TWO-125–126, outbox.jsonl lines 88–89,91. No control_outcome returned.  
**Priority:** high

**R-ONE-094 | TWO-126 Sharp memory diameter**  
**Status:** Unconditional  
**Summary & key equation(s):** Same odd register on weakly decreasing nonnegative nonzero inputs. Maximum normalized depth-n ℓ¹ diameter Θ_m(1/(n+1)) by B concentration and A log contraction ≤1−1/m. Column ratios for B^k bound second/first by (m−1)/(k+m−2), attained in order on u. Prefix averaging under A shares weight ≥1/m. Multiply each run estimate by k+1 and sum to get geometric numerator over n+1.  
**Artifacts:** REVIEW.tsv row 94, parent REPORT.md L1638–1647; RESULTS_INDEX.md L781 (TWO peer root), REPORT.md TWO-126, outbox.jsonl line 89. No control_outcome returned.  
**Priority:** high

**R-ONE-095 | TWO-127 Rational points of the profile arc**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd register m≥2. Rational normalized vectors exactly endpoints and finite seed images by integer sum descent. Interior finite images have exactly two infinite addresses. Inverse triangular differences then optional reflection preserve integer cone on valid address. Sum drops to old first coordinate except e. Endpoints uniquely addressed so internal splits have two addresses only.  
**Artifacts:** REVIEW.tsv row 95, parent REPORT.md L1648–1651; RESULTS_INDEX.md L787 (TWO peer root), REPORT.md TWO-127, outbox.jsonl line 91. No control_outcome returned.  
**Priority:** high

**R-ONE-096 | TWO-128 Dense corners at finite programs**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd register m≥3. One-sided tangent planes before normalization at seed are spans with e₁ or ones. All finite programs inherit corners. For D=9 first-coordinate slopes 27/10 and 27/20. Approach e via arbitrarily long B runs drives x3/x2→0. Applying A gives u tangent plane, subsequent A or B sends e_m to e1 or ones. Distinct mod seed iff m≥3. 125 excludes zero forecast direction.  
**Artifacts:** REVIEW.tsv row 96, parent REPORT.md L1652–1659; RESULTS_INDEX.md L793 (TWO peer root), REPORT.md TWO-128 and example after TWO-130, arcslopes.py, arcslopes.txt, popword.py, oddregister.py, wideregister.py, outbox.jsonl lines 90–91. Local imports include family.py, samcalc_v3_1.py, scan.py. No control_outcome returned.  
**Priority:** high

**R-ONE-097 | TWO-129 Strict differentiability elsewhere**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd register m≥3 at irrational normalized vectors. Secants converge via projective contraction of absolute pair minors every twelve complete blocks B^(n−1)A, n≥1. T1 symmetric support connects via (1,m) loop in four steps. For n≥2 factorial leading minors positive on support by increasing row ratio. Pair 12 maximizes exponent across ordinary gaps. Single intervening 1 forces intermediate i<v,u<b and u=1 dominates for each v, separable after summing. Twelve blocks always include contracting group. Row sums recover secant with denominator bounded below by 2/D for unit minor mass. Infinite A ensures contraction.  
**Artifacts:** REVIEW.tsv row 97, parent REPORT.md L1660–1687; RESULTS_INDEX.md L799 (TWO peer root), REPORT.md TWO-129, outbox.jsonl lines 90–91. No control_outcome returned.  
**Priority:** high

**R-ONE-098 | TWO-130 Triple orientation fails**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local only, no control_outcome returned. Adjacent triple determinants at depth 3 for m=3 yield four negative, two zero and one positive. Sweep m=3,4,5,6,13 at depths 1,2,3,5,8. At m=3 depth three both triple signs occur. Pair minor ray in 129 avoids any triple orientation assumption.  
**Artifacts:** REVIEW.tsv row 98, parent REPORT.md L1688–1693; RESULTS_INDEX.md L2137 (TWO peer root), REPORT.md TWO-130, curveprobe.py, curveprobe.txt, popword.py, oddregister.py, wideregister.py. Local imports include family.py, samcalc_v3_1.py, scan.py.   
**Priority:** medium

**R-ONE-099 | TWO-131 Every interior rational forecast at D=7 is programmable**  
**Status:** Unconditional  
**Summary & key equation(s):** Mathematical odd register m=3, p rational in (4/7,6/7). More generally rows (a,b,−d) integral with a,d>0 and t=a+b<d reach a zero at a finite program. B preserves H=2ad+bt, A pays t(a+d−t), negative payments covered by preceding positives. Integer pullback H unchanged by B. Negative t=−x payment <x(2a−x)≤a², preceding A paid >a(a+x) since B raises t. Zero payment forces positive next A. Hence finitely many A, B alone increases t until crossing. Forecast row satisfies t<d exactly above 4/7.  
**Artifacts:** REVIEW.tsv row 99, parent REPORT.md L1694–1707; RESULTS_INDEX.md L805 (TWO peer root), REPORT.md TWO-131, rowwalk.py, rowwalk.txt, outbox.jsonl line 92. No control_outcome returned.  
**Priority:** high

**R-ONE-100 | TWO-123D Vacuous cubic test fixed**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local only, no control_outcome returned. An extra assertion in the first phase check simplified to an identity. Replacement checks the cubic combination of two Phase9 modes in D=9. Vacuous assertion supplies no cubic identity. Explicit triple angle check replaces it in spectralgap.py.  
**Artifacts:** REVIEW.tsv row 100, parent REPORT.md L1618,5464; RESULTS_INDEX.md L2383 (TWO peer root), REPORT.md TWO-123, spectralgap_first.py, spectralgap_first.txt, spectralgap.py, spectralgap.txt. Local imports include samcalc_v3_1.py.   
**Priority:** low

**R-ONE-101 | TWO-146 Endpoint inequality for mixtures of truncated powers**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, H positive mixture of (v−x)₊^k with integer k≥1, 0<v≤1, finite H(0), prefix 0<t≤1 of mass F and mean μ. Then (k+2)μH(0)+(k+1)(t−μ)H(t)≥(k+1)F, by convex root comparison. Equal prefix mass single power exists by continuity and envelope. Minkowski makes root convex, hence one crossing toward larger tail, increasing mean and endpoint. Expression increases in mean as H(t)≤H(0). Single power bracket has positive second derivative and double zero at 1.  
**Artifacts:** REVIEW.tsv row 101, parent REPORT.md L1849–1870; RESULTS_INDEX.md L883 (TWO peer root), REPORT.md TWO-146, outbox.jsonl lines 101–102. No control_outcome returned.  
**Priority:** high

**R-ONE-102 | TWO-147 Bernstein adjacent minors**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** After degree elevation no negative adjacent minor seen in all words ending B through length 14 or B runs of 5,20,100,300 followed by AB, AAAB or AAB. General coefficient version open. Finite Bernstein elevation checks at depths through 14 separate from analytic mixture inequality. No all-depth adjacent minor inference.  
**Artifacts:** REVIEW.tsv row 102, parent REPORT.md L1871; RESULTS_INDEX.md L2173 (TWO peer root), REPORT.md TWO-147, signprobe.py, signprobe.txt, widthjet.py, popword.py. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py. No control_outcome returned.  
**Priority:** medium

**R-ONE-103 | TWO-148 Weak zigzag generating series**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd D≥3. Scaled totals Vₙ of weak alternating signatures have generating series √(1−z²/D²)(sec+tan)(D arcsin(z/D))−z/D. Scalar recurrence checked via SAMcalc transfer_recurrence through n=60 at D=3,5,7,9,11,27,81. Taking successive differences of (I−tA)v=1 gives reflected sine recurrence. Boundary fixes C=sec α+tan α, v1 generates counts. Differentiation of restored W gives convolution including exceptional n=2. replay/zigcount.  
**Artifacts:** REVIEW.tsv row 103, parent REPORT.md L1873–1894; RESULTS_INDEX.md L889 (TWO peer root), REPORT.md TWO-148, zigcount.py, zigcount.txt, samcalc_v3_1.py, outbox.jsonl line 103. No control_outcome returned.  
**Priority:** high

**R-ONE-104 | TWO-149 The all-turn correction tends to π/12**  
**Status:** Unconditional  
**Summary & key equation(s):** Fixed n≥2 samples, q=D⁻², eₙ continuous alternating probabilities. Vₙ=eₙ+q(n−5)eₙ₋₂/6+Oₙ(q²). Coefficient of q in Vₙ₊₁/Vₙ tends to π/12 as n grows. Linear q correction z³E′/6−z²E/2 gives (n−5)e_(n−2)/6. Quotient cancels at n=2. Leading spectral ratio has derivative (2/π)π²/24=π/12 as residual derivatives vanish.  
**Artifacts:** REVIEW.tsv row 104, parent REPORT.md L1895–1903; RESULTS_INDEX.md L895 (TWO peer root), REPORT.md TWO-148–150, zigcount.py, zigcount.txt, zigmono.py, zigmono.txt, outbox.jsonl lines 103–104. Local imports include samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-105 | TWO-150 All-turn monotonicity at every odd width**  
**Status:** Unconditional  
**Summary & key equation(s):** For integer n≥3 the forecast after n−2 A letters decreases strictly with odd D≥3 and has strictly positive first derivative in q at zero. Polynomial certificate through n=15 and spectral bounds for n≥16. replay/zigmono covers n≤15 by positive transformed coefficients including top. For n≥16 cosine square smooths cutoff and odd tail bounded by first plus integral. Residual log slopes ≤2/49 < π/12 leading lower bound. Odd grid accumulating at zero fixes first derivative there.  
**Artifacts:** REVIEW.tsv row 105, parent REPORT.md L1904–1929; RESULTS_INDEX.md L901 (TWO peer root), REPORT.md TWO-150, zigmono.py, zigmono.txt, zigcount.py, zigcount.txt, outbox.jsonl line 104. Local imports include samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-106 | TWO-151 Minimizing trit width equals word length**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd register word BA^j at D=3^h, h≥1. For even j≥2 unique minimum at h=j+1. For odd j≥1 forecast decreases strictly with width. F_j=(1+1/D)V_(j+2)−V_(j+3), forecast F_(j+1)/F_j. At j=30 unrestricted odd minimum D=533439169055395. B²1+A²1=(m+1)A1 verifies F_j normalization. 152 checks finite powers. At j≥62 average slopes bounded below by .4×2/3−.21>0 and above by .7×2/9−.19<0 in scaled units. Convexity selects h=j+1. Odd sign from 154.  
**Artifacts:** REVIEW.tsv row 106, parent REPORT.md L1930–1939; RESULTS_INDEX.md L907 (TWO peer root), REPORT.md TWO-151–154, crosswidth.py, crosswidth.txt, crossgroup.py, crossgroup.txt, crossproof.py, crossproof.txt, zigcount.py, zigmono.py, widthjet.py, popword.py, outbox.jsonl lines 105–106. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py. No control_outcome returned.  
**Priority:** high

**R-ONE-107 | TWO-152 Rational curvature certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-151 in x=1/D on [0,1/3], 1≤j≤60. Rational interpolation has positive curvature for even j, positive slope for odd j. Neighbor checks exact for grouped widths. Quotient derivatives H/a² and (aH′−2a′H)/a³. Positive transformed coefficients certify closed interval including x=1/3. replay/crossproof and crossgroup compare immediate powers.  
**Artifacts:** REVIEW.tsv row 107, parent REPORT.md L1940–1945; RESULTS_INDEX.md L913 (TWO peer root), REPORT.md TWO-152, crossproof.py, crossproof.txt, crossgroup.py, crossgroup.txt, crosswidth.py, zigcount.py, zigmono.py, widthjet.py, popword.py. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py. No control_outcome returned.  
**Priority:** high

**R-ONE-108 | TWO-153 Uniform spectral curvature**  
**Status:** Unconditional  
**Summary & key equation(s):** For j≥61 in TWO-151 spectral interpolation in x∈[0,1/3] is strictly convex, with piecewise P″>0.4 and P″<0.7 for x≤0.01. Value plus derivative plus half second derivative norm error below 0.00003 relative to x/sin(πx/2) in absolute difference. Sinc derivative bounds from integral moments 1/2 and 1/3. Summed norm bound decreases from N=64, 100×65²×24×(11/21)^64<2e−11. Multiplying errors by reciprocal norm gives curvature error <.00006. Leading curvature ≥π cos(π/6)/6>.4. C1 joins preserve strict increase of derivative.  
**Artifacts:** REVIEW.tsv row 108, parent REPORT.md L1946–1966; RESULTS_INDEX.md L919 (TWO peer root), REPORT.md TWO-150, TWO-153. No control_outcome returned.  
**Priority:** high

**R-ONE-109 | TWO-154 Unrestricted minimizing width asymptotic**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd BA^j first forecast correction scales as (−1)^(j+1)K/3^j, K=16(2/π)²/[243(1−2/π)²]. For even j the minimizing odd D divided by 3^j tends to π/(6K). Exact neighbor checks j=2,4,…,30. First signed mode difference u(1+2/3+1/9)=16u/9. n=j+2 gives 3^j/3^(n+1)=1/27. Tail relative O((3/5)^n). Divide slope by limiting curvature π/6 and invert, odd rounding negligible. replay/crosswidth.  
**Artifacts:** REVIEW.tsv row 109, parent REPORT.md L1967–1982; RESULTS_INDEX.md L925 (TWO peer root), REPORT.md TWO-151–154, crosswidth.py, crosswidth.txt, zigcount.py, widthjet.py, popword.py, outbox.jsonl lines 105–106. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py. No control_outcome returned.  
**Priority:** high

**R-ONE-110 | TWO-152a Integer-zero float contamination**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local only, no control_outcome returned. Exploratory polynomial recurrence introduced floats with integer zero division and returned tiny negative curvature numerator at j=0 for linear P₀. TWO-152 checks exact rational types. Integer division by / leaked float into exploratory recurrence. j=0 affine forecast has zero curvature. replay/crossproof enforces exact rational types.  
**Artifacts:** REVIEW.tsv row 110, parent REPORT.md L1942,5471; RESULTS_INDEX.md L2401 (TWO peer root), REPORT.md TWO-152, crosscert.py, crosscert.txt, crossproof.py, crossproof.txt, zigmono.py, zigcount.py. Local imports include samcalc_v3_1.py.   
**Priority:** low

**R-ONE-111 | TWO-183a Periodic attainment above threshold**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For m≥60 whether the optimum β_m is attained by some finite repeating pattern remains open. TWO-183 establishes approximation. TWO-185,188 settle m=60,121 and TWO-201 all sufficiently large m. Periodic approximation by repeating L_n winner does not supply attainment. 185 and 188 settle two widths.  
**Artifacts:** REVIEW.tsv row 111, parent REPORT.md L2370,5473; RESULTS_INDEX.md L2197 (TWO peer root), REPORT.md TWO-183. No control_outcome returned.  
**Priority:** medium

**R-ONE-112 | TWO-184 Comparison certificates complete at strict upper trials**  
**Status:** Unconditional  
**Summary & key equation(s):** For b>β_m the empty state of TWO-175 alone accepts all sufficiently long words with minor scaling b^n and exact comparisons. For b<β_m closure is impossible. b^n/U_n diverges by 181 for strict trial, dominating fixed ratios max(f)²/(min(f)²min(H)). Finite binary branching then forces closure. Boundary b=β excluded.  
**Artifacts:** REVIEW.tsv row 112, parent REPORT.md L2374–2377; RESULTS_INDEX.md L1069 (TWO peer root), REPORT.md TWO-175,181–184, outbox.jsonl line 131. No control_outcome returned.  
**Priority:** high

**R-ONE-113 | TWO-185 Exact optimizer at the first odd width above transition**  
**Status:** Unconditional  
**Summary & key equation(s):** D=121 odd register optimum β₆₀ in (3.002985635104570,3.002985635104572), equal to (λ²/μ)^(1/9) for Perron roots of P=B⁷AA and its absolute second compound. Repeating this word attains it. Positive scalar and primitive pair eigenrows make normalized minor distance uniformly equivalent to ordered forecast gap. Root scales by μ/λ² and strict redirects in 187 supply global bound. Uniqueness via 189.  
**Artifacts:** REVIEW.tsv row 113, parent REPORT.md L2378–2393; RESULTS_INDEX.md L1075 (TWO peer root), REPORT.md TWO-185–187, cycleroot.py, cycleroot.txt, cycleverify.py, cyc60.edges, cyc60.result, outbox.jsonl line 132. Local imports include replay81.py, samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-114 | TWO-186 Rigorous initial row without floating eigenvector subtraction**  
**Status:** Unconditional  
**Summary & key equation(s):** For P=B^(k−2)A², m≥2, k≥3, one-period component ratio residuals ≤10^(−25)m^(−4k) on scalar and adjacent minor rows imply relative spread ≤2·10^(−23) against appropriately scaled true left Perron rows. Both (60,9),(121,14) pass after 60 periods. Adjacent minor divided by endpoint products gives slope increments, so all ratios inherit adjacent errors by positive summation. M² entries ≥1 and ≤m^(4k) give common mixing weight m^(−4k). Spread ≤200εm^(4k) closes outward root margins. replay/cycleroot.py.  
**Artifacts:** REVIEW.tsv row 114, parent REPORT.md L2394–2403; RESULTS_INDEX.md L1081 (TWO peer root), REPORT.md TWO-186, cycleroot.py, cycleroot.txt, cyc60.result, cyc121.result. No control_outcome returned.  
**Priority:** high

**R-ONE-115 | TWO-187 Nine-letter cycle replay**  
**Status:** Unconditional  
**Summary & key equation(s):** D=121 cycle P=B⁷AA. Outward binary64 with gradual underflow and nearest rounding, exact integer eigenrow initialization, checked 33,691 states and strict redirects at depth 175 plus one exact loop. replay/cyc60 via cycleverify.py 60 9 cyc60.edges. Tree consumes n−1 edges and symbolic return one, leaving n strict checks. 128 additions at unit roundoff 2^−53 cost below 2^−44. Depth 175, 33691 states.  
**Artifacts:** REVIEW.tsv row 115, parent REPORT.md L2404–2412; RESULTS_INDEX.md L1087 (TWO peer root), REPORT.md TWO-187, periodgen.py, slim.cpp, cycle.cpp, cycle60, cyc60.log, cyc60.edges, cycleroot.py, cycleverify.py, replay81.py, cyc60.result, outbox.jsonl line 132. Local imports include samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-116 | TWO-188 Exact five-trit optimizer**  
**Status:** Unconditional  
**Summary & key equation(s):** D=243 odd register, β₁₂₁=(λ²/μ)^(1/14) in (3.194382814526233,3.194382814526236) for B¹²AA. Same interval arithmetic as TWO-187, 237,979 states depth 332. Same prefix checks and symbolic root for B^12AA. replay/cyc121 via cycleverify.py 121 14 cyc121.edges. Enclosure from root 60 iterations. k=14 reverses to rotation.  
**Artifacts:** REVIEW.tsv row 116, parent REPORT.md L2413–2420; RESULTS_INDEX.md L1093 (TWO peer root), REPORT.md TWO-185–188, periodgen.py, slim.cpp, cycle.cpp, cycle121, cyc121.log, cyc121.edges, cycleroot.py, cycleroot.txt, cycleverify.py, replay81.py, cyc121.result, outbox.jsonl line 133. Local imports include samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-117 | TWO-189 Stability and periodic uniqueness**  
**Status:** Unconditional  
**Summary & key equation(s):** For fixed odd 5≤D≤119, D=121 or D=243, ordered distinct positive profiles under n-letter products attain limiting inverse contraction base β_m iff o(n) length-(k+1) windows fall outside the specified period k language. Thus periodic optimizers unique up to phase and powers. Resolves TWO-183a at 121 and 243. If initial positive profiles need not decrease, peel first applied letter at bounded distortion since column sums of both compounds positive. Then prefix comparisons valid. Strict redirects finite uniform gain hence sublinear many necessary. Bad windows split into aligned cycles plus O(k) letters per cut, subexponential distortion sufficient. Conditional on 175–180 graphs for smaller widths.  
**Artifacts:** REVIEW.tsv row 117, parent REPORT.md L2421–2428; RESULTS_INDEX.md L1099 (TWO peer root), REPORT.md TWO-175–180,185–189, slimverify.py, low.txt, mid.txt, high.txt, slimcheck59.txt, cycleverify.py, cyc60.edges, cyc60.result, cyc121.edges, cyc121.result, outbox.jsonl lines 132–133. All width graph paths in TWO-180. Local imports include cycleroot.py, replay81.py, samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-118 | TWO-190 Binomial characteristic polynomial for repeated chains**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd register m≥2, k≥2. Characteristic coefficients of B^(k−1)Bᵀ are (−1)^r binomial(m+(k−1)r,kr). SAMcalc transfer_recurrence matches all 171 cases m=2..20,k=2..10. B−I=BS so P=u1ᵀ−B^kS. Finite nilpotent resolvent yields 1ᵀB^(kr−1) S^(r−1)1. Hockey stick twice gives stated binomial. replay/chainpoly checks 171.  
**Artifacts:** REVIEW.tsv row 118, parent REPORT.md L2429–2443; RESULTS_INDEX.md L1105 (TWO peer root), REPORT.md TWO-190, chainpoly.py, chainpoly.txt, samcalc_v3_1.py, outbox.jsonl line 134. No control_outcome returned.  
**Priority:** high

**R-ONE-119 | TWO-191 Two-coefficient rate bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-190 let T,H be first two nonconstant coefficient magnitudes and z=H/T², g=T T₃/H². For z<1/100, g<1/4, T²/H−3≤b(m,k)^k≤T²/[H(1−2g)], exponentially close in relative terms for k growing with k=O(m). Independent lower route: every compound of P dominates that of BBᵀ by Cauchy–Binet and B minors nonnegative with diagonal one. BBᵀ compound has loops and moves any single index one vacant place by triangular minor formula. Thus primitive at every order, Perron successively gives positive eigenvalues. μ≤H and λ>T/2 by polynomial signs. H≥λ(T−λ) then λ/T≥(1+√(1−4z))/2≥1−1.5z. For upper bound second root exceeds (1−2g)H/T since 2g−g/(1−2g)≥0, strict via X²/H.  
**Artifacts:** REVIEW.tsv row 119, parent REPORT.md L2444–2463; RESULTS_INDEX.md L1111 (TWO peer root), REPORT.md TWO-171,190–191, chainpoly.py, chainpoly.txt, outbox.jsonl lines 134–135. Local imports include samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-120 | TWO-192 Period-length asymptotic for constant chains**  
**Status:** Unconditional  
**Summary & key equation(s):** As m→∞ among repeated B^(k−2)AA with integer k≥2, every maximizing k∼√(m log m)/2. Natural log loss from base four is asymptotic to √(log m/m). Gives lower bound on unrestricted β_m. Successive ratio product gives exponential decay of z,g for growing k=O(m). Bounded k excluded by 2 binom(2k,k)<4^k and k=2 limit three. Superlinear k gives base one, comparable k fixed loss. Remaining Stirling loss log(πk)/(2k)+k/m divided by √(log m/m) tends to t+1/(4t) on compact scales, unique min 1/2.  
**Artifacts:** REVIEW.tsv row 120, parent REPORT.md L2464–2489; RESULTS_INDEX.md L1117 (TWO peer root), REPORT.md TWO-190–192, outbox.jsonl line 135. No control_outcome returned.  
**Priority:** high

**R-ONE-121 | TWO-231 Modified duration cost**  
**Status:** Unconditional  
**Summary & key equation(s):** For c near 1/3 and bounded θ≥0, I_c(θ)=a^(−2)I(aθ), a=(3c)^(−1/3), with derivative in c equal to minimizing duration. Taking c=1/3+log log n/(6 log n) introduces the second term of TWO-230. Mass-preserving dilation multiplies gradient by a^−2, quartic by a^−1, site term by a. ca³=1/3. Squeeze minimum difference by two durations, giving derivative t. Quadratic Taylor remainder T(loglog n/log n)^2=o(L).  
**Artifacts:** REVIEW.tsv row 121, parent REPORT.md L3023–3032; RESULTS_INDEX.md L2221 (TWO peer root), REPORT.md TWO-213, TWO-217, TWO-231. No control_outcome returned.  
**Priority:** medium

**R-ONE-122 | TWO-232 Rounded arch to order L**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-230 the rounded arch supplies the upper estimate through o(L) using Stirling with harmonic mean 2ab/(a+b) on each internal join. Root rounding squared error sums O(1/log n) by inverse-square endpoints. Cross cost O(√(T/log n))=o(L). Harmonic-mean logarithm near ηL ends sums O(Lη(1+|log η|)); interior Riemann convergence gives prefactor.  
**Artifacts:** REVIEW.tsv row 122, parent REPORT.md L3033–3047; RESULTS_INDEX.md L1327 (TWO peer root), REPORT.md TWO-206, TWO-214, TWO-230–232. No control_outcome returned.  
**Priority:** high

**R-ONE-123 | TWO-233 Retaining the entire prefactor**  
**Status:** Unconditional  
**Summary & key equation(s):** For minimum pairs under TWO-230, threshold √q/(log n)³ and local acceptance estimates recover the log prefactor to o(L). Interpolated functional excess is O(log log n/log n). T/h²=o(1/log n), h√(T/n)=o(1/log n). Active test costs decay exponentially by 194–196, with unselected charges paid by 207. Error times T is o(L). Harmonic means ≥h²/2 force excess O(loglog n/log n).  
**Artifacts:** REVIEW.tsv row 123, parent REPORT.md L3048–3065; RESULTS_INDEX.md L1333 (TWO peer root), REPORT.md TWO-194–196, TWO-207–208, TWO-215, TWO-230–233. No control_outcome returned.  
**Priority:** high

**R-ONE-124 | TWO-234 Uniform control of small heights**  
**Status:** Unconditional  
**Summary & key equation(s):** For normalized interpolants of TWO-233 with functional excess e, the time at heights ≤b is O(b+e) for small b. The truncated logarithms therefore converge in integral under TWO-230. Excess bounds both square defect and extra weighted variation. Two compulsory crossings above b leave O(b+e) variation below, where p≥c>0. Layer cake down to log^−3 n costs O(e loglog n)=o(1).  
**Artifacts:** REVIEW.tsv row 124, parent REPORT.md L3066–3082; RESULTS_INDEX.md L1339 (TWO peer root), REPORT.md TWO-213, TWO-216, TWO-233–234, outbox.jsonl line 154. No control_outcome returned.  
**Priority:** high

**R-ONE-125 | TWO-235 Closed logarithmic integral**  
**Status:** Unconditional  
**Summary & key equation(s):** For every finite θ≥0 the unique arch of TWO-212 satisfies ∫ log(π u²)/2=(t/2) log(M²K/2), by Landen descent and complementary samples. Reflected y²=(1−s²)/(1−r²s²) pairs factors to 1+r. Thus B−.5log K constant along descent. At zero use K=π/2 and B=−log2. Substitute t=2√3 MK.  
**Artifacts:** REVIEW.tsv row 125, parent REPORT.md L3083–3094; RESULTS_INDEX.md L1345 (TWO peer root), REPORT.md TWO-217, TWO-222, TWO-235, outbox.jsonl line 155. No control_outcome returned.  
**Priority:** high

**R-ONE-126 | TWO-236 Correction changes sign**  
**Status:** Unconditional  
**Summary & key equation(s):** Permutation correction crosses zero at log n=48/π. SAMcalc evaluation gives −3.119 at 4096 and +72.084 at 10^9 rounded. Sparse exact cuts for the specified 16384-letter sine pair give log excess in [214.647742085,214.647742086]. Solving sign equation gives (2t₀/π)^3=48/π. replay/refinement computes finite correction independently of asymptotic remainder.  
**Artifacts:** REVIEW.tsv row 126, parent REPORT.md L3095–3098; RESULTS_INDEX.md L1351 (TWO peer root), REPORT.md TWO-227, TWO-230, TWO-235–236, refinement.py, refinement.txt, landen.py, archdesign.py, archdesign.txt, sparsecuts.py, cuts.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py. No control_outcome returned.  
**Priority:** high

**R-ONE-127 | TWO-237 Minimum spacing to a bounded number of bits**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, for n→∞ and bounded θ_n as in TWO-212, including permutations, P(y)=log(√π y)+y⁴/m and λ=P(H)/H² give log(4^n δ_n)=min[nλ+4∫₂ᴴ√(P−λy²)dy]+O(1) on the decreasing branch H≥2. The constant is unspecified. 238 gives mass-constrained stationary action. 239 discretizes from above and 240–241 charge highest cluster twice from below. Thus log spacing differs by bounded amount for bounded θ with constants dependent on parameter bound.  
**Artifacts:** REVIEW.tsv row 127, parent REPORT.md L3099–3114; RESULTS_INDEX.md L1357 (TWO peer root), REPORT.md TWO-207–208, TWO-212–216, TWO-237–242, outbox.jsonl lines 156–157. No control_outcome returned.  
**Priority:** high

**R-ONE-128 | TWO-238 Physical scale stationary arch**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-237 any minimizer near the scaled limiting height is interior for large n and solves n=2∫₂ᴴ y²/√(P−λy²)dy. Its duration has order L. Derivative F′=λ′(n−2∫y²/√p) since moving endpoint vanishes. Scaled simple zero makes differentiation integrable. Low end ∫√log y/y² converges, high end integrates inverse square root. O(T²/n) curvature remainder vanishes.  
**Artifacts:** REVIEW.tsv row 128, parent REPORT.md L3115–3133; RESULTS_INDEX.md L1363 (TWO peer root), REPORT.md TWO-212–213, TWO-237–238, outbox.jsonl line 157. No control_outcome returned.  
**Priority:** high

**R-ONE-129 | TWO-239 Bounded cost integer rounding**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-237, time rescaling, midpoint sampling, normalization and sum-preserving rounding give an integer W,AW design within O(1) of the action in log excess. The root error cross term is O(1) by summation by parts. Duration rounding cancels linear bulk by first integral, remaining boundary O(1). Midpoint mass O(T) costs O(T²/n). Discrete summation by parts charges cross term against ∫(1/Y²+log n/q), avoiding growing √T. Reciprocal-square sum pays Stirling.  
**Artifacts:** REVIEW.tsv row 129, parent REPORT.md L3134–3147; RESULTS_INDEX.md L1369 (TWO peer root), REPORT.md TWO-226, TWO-232, TWO-238–239, outbox.jsonl line 157. No control_outcome returned.  
**Priority:** high

**R-ONE-130 | TWO-240 Local height discount**  
**Status:** Unconditional  
**Summary & key equation(s):** For minimum pairs under TWO-237 the comparable edge gain after mass subtraction dominates the passage integral of 2√p times 1−O(log y/y²) above a fixed high cutoff, up to summable finite remainders. Subtract half diagonal terms. Symmetric midpoint weights give reciprocal Jensen estimate for G, coefficient 1−O(log x/x²) on short comparable increments. Trapezoid defect via p″ absorbed there. AM–GM and Jensen yield discounted passage. Large jumps use quadratic gain.  
**Artifacts:** REVIEW.tsv row 130, parent REPORT.md L3148–3182; RESULTS_INDEX.md L1375 (TWO peer root), REPORT.md TWO-194–196, TWO-207, TWO-219, TWO-237–240, outbox.jsonl line 156. No control_outcome returned.  
**Priority:** high

**R-ONE-131 | TWO-241 Summable error on two passages**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-240, charging two passages through the highest cluster loses at most O(1) by integrability of (log y)^(3/2)/y² at infinity. This supplies the matching lower estimate of TWO-237. Primitive of discounted integrand varies by twice peak value on completed cluster. Charge only these two crossings. O((log v)^1.5/v²) missing density integrable even with arbitrarily many oscillations.  
**Artifacts:** REVIEW.tsv row 131, parent REPORT.md L3183–3190; RESULTS_INDEX.md L1381 (TWO peer root), REPORT.md TWO-237–241, outbox.jsonl lines 156–157. No control_outcome returned.  
**Priority:** high

**R-ONE-132 | TWO-242 Global one-dimensional inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** For real n>0 and m≥64 or infinite, mass(H) increases strictly from zero to infinity on the decreasing λ branch beginning at 2. Its unique crossing of n minimizes F_n on that branch. Derivative with respect to log H positive because when 4hs²<1, E≥log(2√π)−.75>.5. Upper integration limit increases too. Finite endpoint divergence logarithmic and infinite case ≥const H³/√C. Unique mass crossing fixes minimum.  
**Artifacts:** REVIEW.tsv row 132, parent REPORT.md L3191–3210; RESULTS_INDEX.md L1387 (TWO peer root), REPORT.md TWO-238, TWO-242. No control_outcome returned.  
**Priority:** high

**R-ONE-133 | TWO-243 Certified quadrature for the physical action**  
**Status:** Unconditional  
**Summary & key equation(s):** Additional adaptive composition of SAMcalc interval sums at admitted heights H>2, H⁴/m<log(√π H)−1/2. A degree-23 interpolatory rule bounds the pointwise remainder by A·24!/46^24 from a complex disk modulus bound A. Exact monomial checks local, no control_outcome returned. x=dt² removes square root at peak. Concavity minimum at panel ends. Log ratio perturbation bounded by D/(1−x_b−D) via integrated reciprocal squares. Cauchy bound times nodal product k! mesh^k yields panel remainder. replay/action.py.  
**Artifacts:** REVIEW.tsv row 133, parent REPORT.md L3211–3232; RESULTS_INDEX.md L1393 (TWO peer root), REPORT.md TWO-242–243, action.py, action.txt, action.log, landen.py. Local imports include arch.py, samcalc_v3_1.py.   
**Priority:** high

**R-ONE-134 | TWO-244 Minimum action at four 4096-letter designs**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc certified minimum of F_n for n=4096 continuous and m=29524,9841,3280 respectively 117.054008,142.041919,181.704789,262.603842 rounded. End masses bracket n. Explicit pair log excesses lie above the model in two cases and below in two. Integrating F′ through stationary point bounds decrease by λ drop times initial mass deficit. replay/action endpoints enclose four minima. Parent archdesign.txt last comparisons refer to integer pairs only.  
**Artifacts:** REVIEW.tsv row 134, parent REPORT.md L3233–3247; RESULTS_INDEX.md L1399 (TWO peer root), REPORT.md TWO-227, TWO-237, TWO-242–244, action.py, action.txt, action.log, landen.py, archdesign.py, archdesign.txt, outbox.jsonl line 158. Local imports include arch.py, cuts.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, sparsecuts.py, taper.py, wideregister.py, widthjet.py. No control_outcome returned.  
**Priority:** high

**R-ONE-135 | TWO-245 Uniform precision law through all relative growth rates**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, D=2m+1, n,m→∞ independently. With exact optimal β_m, P=log(√π y)+y⁴/m, g=min_{y≥2}P/y² and F_n as in TWO-237, log(β_m^n δ_n)=min F_n−ng+O(1). Equivalently the subtracted scalar model gives the minimum spacing within a bounded factor. Constant unspecified. Bounded θ uses 237 with n|g_m−g|=o(1). Divergent θ uses clipped charge 247, trial 248 and pure insertion 249. Any unbounded discrepancy sequence has one such subsequence. Uses exact β_m from 201.  
**Artifacts:** REVIEW.tsv row 135, parent REPORT.md L3248–3259; RESULTS_INDEX.md L49 (TWO peer root), REPORT.md TWO-191–201, TWO-215–221, TWO-237–249, outbox.jsonl lines 159–160. No control_outcome returned.  
**Priority:** highest

**R-ONE-136 | TWO-246 Saturation of the end cost**  
**Status:** Unconditional  
**Summary & key equation(s):** For m→∞, Y minimizing P/y², l=log m, N=Y³l^(3/2), g_m=log(4/β_m), |g_m−g|=O(l²/Y⁴), |k_best−Y²|=O(√l). For n≥N/3 the subtracted action equals 4∫₂^Y√(P−gy²)dy+o(1) uniformly. Near Y² diagonal cost error O(l²/Y⁴) per sample divided by curvature ≍l/Y⁶ gives squared displacement O(l). High mass integral arcosh gives d exponentially small. Root difference bounded by (λ−g)y²/√p yields saturation beyond N/3.  
**Artifacts:** REVIEW.tsv row 136, parent REPORT.md L3260–3288; RESULTS_INDEX.md L1405 (TWO peer root), REPORT.md TWO-192, TWO-201, TWO-242, TWO-245–246, outbox.jsonl lines 159–160. No control_outcome returned.  
**Priority:** high

**R-ONE-137 | TWO-247 No accumulation of diagonal errors**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-245 with θ_n→∞ the pure charges dominate a linear term and a truncated potential. Charging the linear term only up to min(n,N) bounds the lower error uniformly by TWO-246. Positive Λ implies H₁=Z, otherwise beyond H₁ pure charges nonnegative. Clipping creates upward derivative jump preserving semiconvex lower estimate. Integer unequal lengths give Δ²≳1/x² to absorb exponential error. n′D≤ND=o(1).  
**Artifacts:** REVIEW.tsv row 137, parent REPORT.md L3289–3307; RESULTS_INDEX.md L1411 (TWO peer root), REPORT.md TWO-219–220, TWO-240–241, TWO-246–247. No control_outcome returned.  
**Priority:** high

**R-ONE-138 | TWO-248 Integer sampling at long durations**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-245 with θ_n→∞ and n≤N of TWO-246, midpoint sampling and rounding still attain the smooth action up to O(1), since B log²m/Y²=o(1) at duration B. High plateau contributes O(B/Y²) reciprocal sum and O(B l²/Y²)=o(1) scaling cost. Low tails use 239 unchanged. Rising-product errors vanish as N l²/Y⁴→0.  
**Artifacts:** REVIEW.tsv row 138, parent REPORT.md L3308–3313; RESULTS_INDEX.md L1417 (TWO peer root), REPORT.md TWO-239, TWO-246, TWO-248. No control_outcome returned.  
**Priority:** high

**R-ONE-139 | TWO-249 Uniform-cost insertion of a pure period**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-245 at n>N, use a trial length n₀ congruent to n modulo k_best near N/2. Center-length errors O(log m+Y²/B)=o(Y) imply a vanishing boundary log ratio, and acceptance testing costs O(1) after pure-rate normalization. Congruent n₀ leaves integral number of pure periods. Only two paired boundary tests and one scalar closure link change per circular copy under 194. Center mismatch o(Y) gives squared mismatch over Y²=o(1). Pure growth cancels exactly before duration limit.  
**Artifacts:** REVIEW.tsv row 139, parent REPORT.md L3314–3321; RESULTS_INDEX.md L1423 (TWO peer root), REPORT.md TWO-194, TWO-221, TWO-246–249, outbox.jsonl lines 159–160. No control_outcome returned.  
**Priority:** high

**R-ONE-140 | TWO-250 Optional local time adjustment**  
**Status:** Unconditional  
**Summary & key equation(s):** For the n₀ construction of TWO-249, global duration rounding allows center error O(Y²/B) larger than O(log m). A smooth mass-preserving time change restricted to length Y/√log m near the first endpoint gives center error O(log m) with bounded energy cost. Jacobian amplitude factor preserves mass. Boundary variation b(p−y′²)−b′yy′ vanishes. Quadratic cost O(l/R₀) by derivative bounds and Y=R₀√l. Center sees only mass correction O(l/Y²) relatively.  
**Artifacts:** REVIEW.tsv row 140, parent REPORT.md L3322–3328; RESULTS_INDEX.md L2227 (TWO peer root), REPORT.md TWO-249–250. No control_outcome returned.  
**Priority:** medium

**R-ONE-141 | TWO-251 All but boundedly many samples form one cluster**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-245 including permutations, for any fixed multiplicative gap tolerance above the minimum, N and the exterior sample counts are bounded. One central sequence of monotone lists with adjacent length ratios between 1/2 and 2 and single opposite links covers all remaining samples. Bounded multiplicative excess gives O(1) slack in 240–247. Any second high excursion would pay another diverging discounted integral. Linear reserves bound unbalanced joins and tips. Discarding passage below 2A costs O(A√log A), enough to bound all remaining short lists, yielding one comparable cluster.  
**Artifacts:** REVIEW.tsv row 141, parent REPORT.md L3329–3344; RESULTS_INDEX.md L1429 (TWO peer root), REPORT.md TWO-161, TWO-207, TWO-219, TWO-240–241, TWO-247, TWO-251, outbox.jsonl line 161. No control_outcome returned.  
**Priority:** high

**R-ONE-142 | TWO-252 Cutting the normalized gap**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-251, first crossings from each end of large fixed root height A have bounded exterior size O(1+A³√log A). Removing the specified tests there splits the normalized log into C_out and C_mid with half endpoint weights. First A crossings lie within √2 A. Interior dip below A/2 would pay extra passage. In sum of edge costs internal scalar list factors occur twice, cut lists once. Exterior supplies remaining S(a)S(b) and half endpoint log B charges. Counts total n.  
**Artifacts:** REVIEW.tsv row 142, parent REPORT.md L3345–3364; RESULTS_INDEX.md L1435 (TWO peer root), REPORT.md TWO-194, TWO-251–252. No control_outcome returned.  
**Priority:** high

**R-ONE-143 | TWO-253 Restoring the tests at the cut**  
**Status:** Unconditional  
**Summary & key equation(s):** For the cut data in TWO-252 and any comparable interior of heights ≥A/2 with matching endpoints, restoring tests changes normalized log by o(1) as A grows after n,m. The exterior tends to a continuous-rank integral for fixed data. Exterior conditioning costs exp(O(A√log A)), dominated by exp(−cA²) ramp failure. Interior end conditioning needs only incident test deletion since disjoint blocks independent. Union bound restores four cuts. Fixed data then converge by finite Riemann sums.  
**Artifacts:** REVIEW.tsv row 143, parent REPORT.md L3365–3382; RESULTS_INDEX.md L1441 (TWO peer root), REPORT.md TWO-194–201, TWO-207, TWO-215, TWO-251–253. No control_outcome returned.  
**Priority:** high

**R-ONE-144 | TWO-254 Lower action at prescribed cuts**  
**Status:** Unconditional  
**Summary & key equation(s):** For the bounded-factor paths in TWO-252, C_mid ≥ A_m(n)−J(√a)−J(√b) up to errors vanishing as n,m grow then A grows, J(z)=2∫₂ᶻ√log(√π v)dv. Endpoint half weights follow by reverse concatenation. Reflect alternate copies and identify equal cuts, exactly half multiplicity per endpoint. Removed links cost exponentially little by 194. Discount above A/2 has vanishing integral. For fixed cuts price tends to zero, so missing passage converges to J(a^.5)+J(b^.5).  
**Artifacts:** REVIEW.tsv row 144, parent REPORT.md L3383–3396; RESULTS_INDEX.md L1447 (TWO peer root), REPORT.md TWO-194–196, TWO-240–241, TWO-247, TWO-252–254. No control_outcome returned.  
**Priority:** high

**R-ONE-145 | TWO-255 Transporting fixed ends to arbitrary alphabets**  
**Status:** Unconditional  
**Summary & key equation(s):** For fixed exteriors of TWO-252 there exist matching central lists in any growing n,m including permutations with C_mid at most A_m(n)−J(√a)−J(√b) up to errors vanishing as n,m grow then A grows. Local time deformation 250 fixes cut values, half-weight trapezoid and root rounding errors controlled by ∑y_i^−2=O(1/A)+o(1). Interior scaling accommodates prescribed mass with bounded boundary lengths. Beyond saturation 249 modifies only high boundary tests of exponentially small cost.  
**Artifacts:** REVIEW.tsv row 145, parent REPORT.md L3397–3419; RESULTS_INDEX.md L1453 (TWO peer root), REPORT.md TWO-239, TWO-248–250, TWO-252–255. No control_outcome returned.  
**Priority:** high

**R-ONE-146 | TWO-256 Universal multiplicative prefactor**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, for arbitrary n,m→∞ including permutations, with cutoff 2 and exact optimal β_m, log(β_m^n δ_n)−A_m(n) tends to the same finite C_* by transporting fixed ends between lower and upper limit sequences. The constant cancels in asymptotic ratios of minimum spacings. Fix A after taking minimizing subsequence. Finitely many exteriors give one recurrent choice. Transport that choice to upper subsequence by 255. Common E_A−D_end cancels, leaving ε₁+ε₂+2ε→0. Uses actual admissibility of reflected paths in 251. Integral lower endpoint fixed at 2.  
**Artifacts:** REVIEW.tsv row 146, parent REPORT.md L3420–3436; RESULTS_INDEX.md L55 (TWO peer root), REPORT.md TWO-237–256, outbox.jsonl lines 161–162. No control_outcome returned.  
**Priority:** highest

**R-ONE-147 | TWO-257 End energies as covariances**  
**Status:** Unconditional  
**Summary & key equation(s):** For fixed continuous exterior data before an ascending cut a, given endpoint samples X,Y, left ratio is |Cov(Z^N,(1−Y)^a)|/(1−E Z^N) with Z=X or 1−X. Reversed right gives the absolute covariance at N=1. Four sorted count volumes suffice. Ordered two-copy integral expands into moment determinant. Cut volume difference divides out a! and scalar tilt leaves 1−E Z^N. Powers sum to s+N−2. replay/ends.  
**Artifacts:** REVIEW.tsv row 147, parent REPORT.md L3438–3451; RESULTS_INDEX.md L1465 (TWO peer root), REPORT.md TWO-161, TWO-252, TWO-254, TWO-257, ends.py, ends.txt, sparsecuts.py, cuts.py, landen.py, outbox.jsonl line 163. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py. No control_outcome returned.  
**Priority:** high

**R-ONE-148 | TWO-258 Short endpoint selection**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Exact comparison at a=6,10,14,18,22 for r=2…12 ending upward and N=1…3 on the left, N=1 on the right. Heuristic extension through a=120 retains one prefix per side at N=1 and selects starting lengths 5,4 at 120. Global choices remain open. Finite screens at five cuts and single-prefix beam rank candidate exteriors only. Extension need not preserve ranking, so 256a remains open.  
**Artifacts:** REVIEW.tsv row 148, parent REPORT.md L3452–3457; RESULTS_INDEX.md L2233 (TWO peer root), REPORT.md TWO-257–258, ends.py, endsearch.py, endsearch.txt, endbeam.py, endbeam.txt, sparsecuts.py, cuts.py, landen.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py. No control_outcome returned.  
**Priority:** medium

**R-ONE-149 | TWO-259 Asymmetric physical profile design**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc log intervals for exact rational W,AW pairs from rounded lists totaling n+1. At 4096 letters and continuous ranks, m=29524,9841,3280, the offset 0.22 design gives log excess 116.894,141.382,179.933,257.571 rounded. Local zero-offset control won at m=3280, no control_outcome returned. Σ(k−2)+2(j−1)=n−1, prepend A for other word. replay/enddesign recomputes both exact gaps. At 3280 offset is worse by .005670 in logs despite gains elsewhere.  
**Artifacts:** REVIEW.tsv row 149, parent REPORT.md L3458–3478; RESULTS_INDEX.md L1471 (TWO peer root), REPORT.md TWO-227, TWO-244, TWO-259, enddesign.py, enddesign.txt, enddesign.log, endmodel.txt, action.py, action.txt, archdesign.py, archdesign.txt, sparsecuts.py, cuts.py, landen.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py.   
**Priority:** high

**R-ONE-150 | TWO-260 Fine alphabet threshold for relative spacing**  
**Status:** Unconditional  
**Summary & key equation(s):** For n,m→∞, q=n^(2/3)(log n)^(1/3), n q/m→c finite, δ_n(m)/δ_n(∞)→exp(3c/(2(6π²)^(1/3))). The ratio diverges for c→∞. At common finite limiting θ, an inverse-width difference (c+o(1))/(n q) changes the limiting ratio by exp(c∫u_θ⁴). Stationarity cancels λ derivative, leaving 2∫y⁴/√p. Scale by nq and use 238 endpoint domination. At zero sine fourth moment 3/(2t₀). 256 cancels common constant. Divergence follows by splitting θ limits zero, positive finite and infinite using 218.  
**Artifacts:** REVIEW.tsv row 150, parent REPORT.md L3479–3502; RESULTS_INDEX.md L1477 (TWO peer root), REPORT.md TWO-212–213, TWO-218, TWO-238, TWO-242, TWO-246, TWO-256, TWO-260, outbox.jsonl line 164. No control_outcome returned.  
**Priority:** high

**R-ONE-151 | TWO-261 Fixed-pair width response**  
**Status:** Unconditional  
**Summary & key equation(s):** For specified permutation offset designs at n=256,1024,4096,16384 and m rounded from n q/c at c=1,4, exact signed cuts compare the same words. At n=16384 and c=1, log ratio ≈0.38154058 versus independent-block estimate ≈0.38154078. replay/finewidth compares identical lists. At c=1,n=16384 product exceeds measured log change by about 1.99e−7, consistent with omitted endpoints. These are fixed pairs.  
**Artifacts:** REVIEW.tsv row 151, parent REPORT.md L3503–3511; RESULTS_INDEX.md L1483 (TWO peer root), REPORT.md TWO-214, TWO-259–261, finewidth.py, finewidth.txt, finewidth.log, enddesign.py, action.py, archdesign.py, sparsecuts.py, cuts.py, landen.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py. No control_outcome returned.  
**Priority:** high

**R-ONE-152 | TWO-262 Uniform relative precision for every gap**  
**Status:** Unconditional  
**Summary & key equation(s):** For n,m→∞ the supremum over distinct pairs of chronological words through n of the absolute log finite-to-permutation gap ratio tends to zero iff n²/m→0. 263 implies uniform convergence if n²/m→0. Otherwise choose sublength floor(c√m) and four equal chains. 264 gives positive limiting 3c²/16 along suitable subsequence.  
**Artifacts:** REVIEW.tsv row 152, parent REPORT.md L3512–3519; RESULTS_INDEX.md L1489 (TWO peer root), REPORT.md TWO-161, TWO-194, TWO-257, TWO-262–264, outbox.jsonl lines 165–166. No control_outcome returned.  
**Priority:** high

**R-ONE-153 | TWO-263 Positive rank comparison sandwich**  
**Status:** Unconditional  
**Summary & key equation(s):** For any distinct pair through n, d=2n+4, m≥2d, absolute log distortion is at most 3d²/m+1/(2m). Each positive split gap uses three comparison volumes with at most d variables. Two rank lanes, N entering variables and one terminal rank give ≤2n+4. Topological tie refinement gives upper weak order count, distinct ranks lower. |log(1−u)|≤2u for u≤.5 yields three d²/m terms plus forecast normalization.  
**Artifacts:** REVIEW.tsv row 153, parent REPORT.md L3520–3533; RESULTS_INDEX.md L1495 (TWO peer root), REPORT.md TWO-161, TWO-194, TWO-263, outbox.jsonl line 165. No control_outcome returned.  
**Priority:** high

**R-ONE-154 | TWO-264 Macroscopic chain response**  
**Status:** Unconditional  
**Summary & key equation(s):** For N=1 rising chains with single falls, j≥4 fixed, lengths summing to n+1 and positive limiting fractions α_i, n²/m→c finite, log gap ratio tends to cΣ α_i α_(i+1). The supremum coefficient is 1/4 in this family. Removing strict separator frees m−2 levels in joined weak composition. Difference of expected first gaps gives e_m. Two disjoint end tests cost Θ(n^−2), exponential interior failures negligible. Product expansion leaves adjacent cross terms. Odd/even sum product bounds by 1/4.  
**Artifacts:** REVIEW.tsv row 154, parent REPORT.md L3534–3551; RESULTS_INDEX.md L1501 (TWO peer root), REPORT.md TWO-194, TWO-214, TWO-257, TWO-259, TWO-261, TWO-264, outbox.jsonl line 166. No control_outcome returned.  
**Priority:** high

**R-ONE-155 | TWO-265 Four and six long lists**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc native_log and exact sparse comparisons for n=255,1023,4095, m=(n+1)²/w at w=1,4 and the 8 specified designs per n. At 4095 with w=4, lengths 128,1920,1920,128, log ratio ≈0.993771151 versus limiting 255/256. replay/fourchains and sixchains. At d=16,w=4 proportions give 1−1/256, separate from finite product discrepancy.  
**Artifacts:** REVIEW.tsv row 155, parent REPORT.md L3552–3555; RESULTS_INDEX.md L1513 (TWO peer root), REPORT.md TWO-261, TWO-264–265, fourchains.py, fourchains.txt, sixchains.py, sixchains.txt, finewidth.py, enddesign.py, action.py, archdesign.py, sparsecuts.py, cuts.py, landen.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py. No control_outcome returned.  
**Priority:** high

**R-ONE-156 | TWO-266 Sharp maximum distortion coefficient**  
**Status:** Unconditional  
**Summary & key equation(s):** For n,m→∞ with n²/m bounded, across all distinct pairs through length n the maximum log finite-to-continuous gap ratio is (1/4+o(1))n²/m and the minimum is o(n²/m). Resolves TWO-264a. 268 products graph is bipartite (two parity paths plus leaf), sum ≤n²/4. Four chains approaching balanced central pair attain coefficient by taking outer proportions small. Fixed word gives O(1/m) lower extremum. Positive sums preserve bounds.  
**Artifacts:** REVIEW.tsv row 156, parent REPORT.md L3556–3562; RESULTS_INDEX.md L169 (TWO peer root), REPORT.md TWO-263–270, outbox.jsonl lines 167–169. No control_outcome returned.  
**Priority:** highest

**R-ONE-157 | TWO-267 Concentration by auxiliary alphabet size**  
**Status:** Unconditional  
**Summary & key equation(s):** For labeled comparison posets on d≤3n+4 vertices, weaken to fixed many independent chains with ≤1 descent each and a remainder of height h. If h/n and restoration log cost per n are sufficiently small for ε, d((d−1)/2−D) concentrates within εn² of the half sum of squared chain lengths with exponentially small tail. D counts label descents in a uniform full extension. Tie sort by labels requires one rank increase per descent. Shift independent unit cubes by longest chain depth for residual upper estimate. Both label orders yield ± exponential moment control at M=ceil(n/t). Choose t small then height and conditioning cost small. O(n³/m²) negligible relative n²/m.  
**Artifacts:** REVIEW.tsv row 157, parent REPORT.md L3563–3590; RESULTS_INDEX.md L1519 (TWO peer root), REPORT.md TWO-267, outbox.jsonl line 167. No control_outcome returned.  
**Priority:** high

**R-ONE-158 | TWO-268 Run statistic at a positive split**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-266 one positive branch versus seed has log gap ratio (W+U)/m+o(n²/m). W sums products of runs separated by a single reverse edge. U is the product of the touching runs if a pair-only initial merger occurs. Label highs below lows. A single reversed edge can carry one low-to-high merger, longer reversals cannot. Trim collars and shift ramps 2δ,5δ,8δ. Affected remainder volume loss O(p h₀ log(1/δ)) negligible after choosing p since p-th length fraction times p tends to zero. Scalar aligned attachment cancels matching pair merger. Unmatched attachment leaves U plus W.  
**Artifacts:** REVIEW.tsv row 158, parent REPORT.md L3592–3655; RESULTS_INDEX.md L1525 (TWO peer root), REPORT.md TWO-161, TWO-263, TWO-267–270, outbox.jsonl lines 168–169. No control_outcome returned.  
**Priority:** high

**R-ONE-159 | TWO-256a Evaluate C_***  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For the universal limit of TWO-256 the value and quantitative convergence rate are still unknown. Equality of upper and lower limits uses bounded exterior subsequences. 256 establishes common constant by passing fixed exteriors between subsequences. Value and effective convergence rate remain open.  
**Artifacts:** REVIEW.tsv row 159, parent REPORT.md L3426,5475; RESULTS_INDEX.md L1459 (TWO peer root), REPORT.md TWO-256, outbox.jsonl line 162. No control_outcome returned.  
**Priority:** high

**R-ONE-160 | TWO-264a Sharp distortion coefficient for general histories**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** At fixed positive n²/m limit, the best upper bound over all words relative to the 1/4 coefficient for macroscopic chains was initially undetermined. TWO-266 and TWO-272 resolve this question. General sharp coefficient question posed after fixed chains resolved for bounded n²/m in 266 via 267–270.  
**Artifacts:** REVIEW.tsv row 160, parent REPORT.md L3550,5476; RESULTS_INDEX.md L1507 (TWO peer root), REPORT.md TWO-262–264. No control_outcome returned.  
**Priority:** high

**R-ONE-161 | TWO-307 Certified geometric-tail example**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc TernaryBall on the TWO-306 functional gives 0.30306152062<L/S<0.30306152063 with 16 links at S=10⁻⁶. Set first ratio √6/3 then 1+√6. Normalize geometric sum to 10^−6. replay/lossprice uses 16 links, next-order error below limiting rate as required by terminal credit.  
**Artifacts:** REVIEW.tsv row 161, parent REPORT.md L4202–4205; RESULTS_INDEX.md L2245 (TWO peer root), REPORT.md TWO-307, lossprice.py, lossprice.txt, landen.py, samcalc_v3_1.py. Local imports include arch.py. No control_outcome returned.  
**Priority:** medium

**R-ONE-162 | TWO-308 No last run at a fixed loss optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** For each S>0 the TWO-306 supremum of L over finite positive lists of mass S requires an infinite summable list to attain. Every infinite positive maximizer is unimodal from index one and has tail ratio (1−√p)/(1+√p), p=∂₁a(x₀,x₁). Extra terminal marginal 1 beats initial marginal. Positive mixed derivative makes reversal remove valleys. Escaping peak cut saves b(y) at first positive limit or y/2 minus small square tail. Bounded peak gives uniform upper reward tails, lost mass would improve initial link. Equal limsup and liminf equations separately force (1−t)/(1+t)=√p.  
**Artifacts:** REVIEW.tsv row 162, parent REPORT.md L4206–4238; RESULTS_INDEX.md L1741 (TWO peer root), REPORT.md TWO-308, outbox.jsonl line 188. No control_outcome returned.  
**Priority:** high

**R-ONE-163 | TWO-309 Analytic small-budget optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** For all sufficiently small S>0 the infinite optimizer of TWO-308 is unique and the maximum is analytic with V(S)=3(5−2√6)S−(K/D²)S²+O(S³). SAMcalc bounds K/D² between 0.022282967550738 and 0.022282967550739. At zero critical v lies inside 1/2 and simple. Cauchy bounds on xv keep critical map holomorphic. Stationarity cancels v derivative giving contraction. Large v excluded by linear price. Derivative W_x solves equation with multiplier t². Invert S≈D²(λ−p)/(2K), integrate price for coefficient. replay/losscurve.  
**Artifacts:** REVIEW.tsv row 163, parent REPORT.md L4239–4273; RESULTS_INDEX.md L1747 (TWO peer root), REPORT.md TWO-309, losscurve.py, losscurve.txt, landen.py, samcalc_v3_1.py, outbox.jsonl line 188. Local imports include arch.py. No control_outcome returned.  
**Priority:** high

**R-ONE-164 | TWO-310 Best affine upper bound for fixed-budget loss**  
**Status:** Unconditional  
**Summary & key equation(s):** For the TWO-308 functional at all S>0, V(S)<ρS+C and V(S)=ρS+C+O(1/S), ρ the TWO-296 rate. C=P−T from two independent monotone path optimizations. Expand link costs telescopically after terminal zero. Mixed derivative permits splitting and excursion deletion. Boundary 311 or strict crossing improves finite budget, landing q admits first-order saving for quadratic insertion. Bounded sum squared deviations gives O(1/N) truncation loss. Fill O(S) nodes shifted O(1/S).  
**Artifacts:** REVIEW.tsv row 164, parent REPORT.md L4274–4308; RESULTS_INDEX.md L1753 (TWO peer root), REPORT.md TWO-310–311, lossends.py, lossends.txt, shrinkbest.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 189. Local imports include arch.py. No control_outcome returned.  
**Priority:** high

**R-ONE-165 | TWO-311 Initial boundary and trial paths**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc verifies B(y)+d(q,y)<B(q) over [0,2] using 200 cells and the derivative sign above 2 through q. Two finite paths give 0.7249530430<C<1.7472329977. B increasing, d(q,·) decreasing to q. Opposite cell endpoints dominate boundary. Derivative numerator at 2 equals 4+8q−3q² positive. replay/lossends checks cells and feasible paths.  
**Artifacts:** REVIEW.tsv row 165, parent REPORT.md L4309–4316; RESULTS_INDEX.md L1759 (TWO peer root), REPORT.md TWO-311, lossends.py, lossends.txt, shrinkbest.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 189. Local imports include arch.py. No control_outcome returned.  
**Priority:** high

**R-ONE-166 | TWO-312 Multiplicative envelope solver**  
**Status:** Unconditional  
**Summary & key equation(s):** For end optimization on n ordered knots, normalizing by √(1+x/2) reduces transitions to maximizing Z(x)(1+xy/(x+y)). The mixed derivative orders winners, yielding O(n log n) comparisons excluding weight preparation and bit costs. Factoring exp(−d/2) gives rational multiplier. log ratio increasing by mixed derivative, so one crossover per candidate and one deletion per queue item. Common h enclosure preserves this even for rounded Z.  
**Artifacts:** REVIEW.tsv row 166, parent REPORT.md L4317–4332; RESULTS_INDEX.md L1765 (TWO peer root), REPORT.md TWO-312, lossgrid.py, lossknots.py, lossends.py, shrinkbest.py, landen.py, samcalc_v3_1.py. Local imports include arch.py. No control_outcome returned.  
**Priority:** high

**R-ONE-167 | TWO-313 Free motion in cells**  
**Status:** Unconditional  
**Summary & key equation(s):** Relaxing monotone paths to pay one minimum U per occupied cell gives rigorous upper enclosures. Uniform grids with N=256 and 65536 give respectively 0.76715674481<C<0.80056602431 and 0.76955151180<C<0.76982899304. Monotone path visits contiguous portion of each occupied cell. Charge minimum U once and closest intercell edge only. Departure bonus maximal at outer endpoint. replay/lossgrid256 and lossgrid65536 compare feasible and relaxed values.  
**Artifacts:** REVIEW.tsv row 167, parent REPORT.md L4333–4342; RESULTS_INDEX.md L2251 (TWO peer root), REPORT.md TWO-313, lossgrid.py, lossgrid256.txt, lossgrid65536.txt, lossgrid65536.log, lossends.py, shrinkbest.py, landen.py, samcalc_v3_1.py. Local imports include arch.py. No control_outcome returned.  
**Priority:** medium

**R-ONE-168 | TWO-314 Rounding cost for unbounded path lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** For N=65536 uniform head and quadratic tail knots on [q,5q] and [0,q], loss in C from restricting to knots is ≤26000/N² by deleting redundant nodes and independent mean-preserving rounding. Twice mixed derivative ≤1/(u+v) via 4uv≤(u+v)². Each pair of adjacent gaps within bin totals ≥2√.006 times bin width, hence ≤14 incl extremes. Square mesh width²≤9ql/N². Unbiased rounding curvature sum 32+504×6+662×34=25564<26000. Repair order by excursion deletion.  
**Artifacts:** REVIEW.tsv row 168, parent REPORT.md L4343–4365; RESULTS_INDEX.md L1771 (TWO peer root), REPORT.md TWO-314, outbox.jsonl line 190. No control_outcome returned.  
**Priority:** high

**R-ONE-169 | TWO-315 Two-end excess enclosure**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc interval weights and ordered Bellman sweeps plus TWO-314 prove 0.76956091347<C<0.769566968 for the sharp affine envelope of TWO-310. Use lower left from replay/lossgrid65536 and lower right from replay/lossknots65536, add 26000/65536² to upper knot sum. Right step changes by odd integers. Bound concerns C, independent of finite S remainder.  
**Artifacts:** REVIEW.tsv row 169, parent REPORT.md L4366–4373; RESULTS_INDEX.md L1777 (TWO peer root), REPORT.md TWO-315, lossgrid.py, lossgrid65536.txt, lossgrid65536.log, lossknots.py, lossknots65536.txt, lossknots65536.log, lossends.py, shrinkbest.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 190. Local imports include arch.py. No control_outcome returned.  
**Priority:** high

**R-ONE-170 | TWO-316 Infinite ends and unique left profile**  
**Status:** Unconditional  
**Summary & key equation(s):** For the TWO-310 cost, P is attained by a unique strictly decreasing left list tending to q, T by strictly decreasing two-sided lists from q to 0. Normalized right solutions form a compact set. A maximum log ratio proves left uniqueness. Shift T lists at half crossing for compactness. Finite cost forces monotone tail limits at zeros of U. Endpoint insertions strictly improve exact landing. Left simultaneous log derivative lower bound positive already at q, improves thereafter. Maximum log excess occurs at finite index and lowering neighbors contradicts stationarity.  
**Artifacts:** REVIEW.tsv row 170, parent REPORT.md L4374–4394; RESULTS_INDEX.md L1783 (TWO peer root), REPORT.md TWO-316, lossends.py, lossends.txt, shrinkbest.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 192. Local imports include arch.py. No control_outcome returned.  
**Priority:** high

**R-ONE-171 | TWO-333 Repeated-run spectral loss**  
**Status:** Unconditional  
**Summary & key equation(s):** For k,m large the limiting negative log distortion per repeated run equals G=log inverse singular-ratio change as defined in REPORT.md. G=ψ(k/m)+σ(k/m)/m+O(1/(mk)+1/m²). B^k J symmetric so singular values equal absolute eigenvalues. Pair growth first times second via exterior power with fixed reversed sign. Positive boundary projections survive normalization and HS perturbation keeps rank-one gap. Divide 326,330 by run count then take limit.  
**Artifacts:** REVIEW.tsv row 171, parent REPORT.md L4783–4790; RESULTS_INDEX.md L1879 (TWO peer root), REPORT.md TWO-333, TWO-326, TWO-330. No control_outcome returned.  
**Priority:** high

**R-ONE-172 | TWO-334 Rational second coefficient**  
**Status:** Unconditional  
**Summary & key equation(s):** On compact positive x=k/m the next term is τ(x)/m² with τ the displayed sextic over 16(1+x)²(2+x)⁴. SAMcalc packed_product supplies moment quadrature and exact rational interpolation. τ(1)=−203/1296. Resolvent on constants complement identity at unperturbed eigenvalue one, giving conditional variance minus μ²/2 in log. Minor gap factors remove two degrees. Five-node exact moments integrate quartics. Common cleared degree ≤18 fixed by 19 arguments. replay/losssecond2 and losstau.  
**Artifacts:** REVIEW.tsv row 172, parent REPORT.md L4791–4817; RESULTS_INDEX.md L1885 (TWO peer root), REPORT.md TWO-334, losssecond2.py, losssecond2.txt, losssecond2.log, losstau.py, losstau.txt, losstau.log, landen.py, samcalc_v3_1.py, outbox.jsonl line 201. Local imports include arch.py. No control_outcome returned.  
**Priority:** high

**R-ONE-173 | TWO-335 Reflected traces transfer high accuracy to arbitrarily large widths**  
**Status:** Unconditional  
**Summary & key equation(s):** For k→∞, 0<x=k/m≤2, G=ψ(x)+σ(x)/m+τ(x)/m²+O(x²/k³). Even trace polynomials and a mesh derivative estimate recover the double zero at infinite width. Scaled finite sums remove poles since leading difference divisible by x and bounded averaged lattice polynomials on dense mesh. Even traces have double-zero residual after subtracting constant. On h=(kr)^−4 derivative mesh cost O((kr)^3 h/k)=o(1), second derivative costs (kr)^14. Fixed order 60 forces first 46 Taylor constant and linear coefficients zero. Recut at 40, dyadic corrections summable after extracting z². Uses 298,324.  
**Artifacts:** REVIEW.tsv row 173, parent REPORT.md L4821–4865; RESULTS_INDEX.md L1891 (TWO peer root), REPORT.md TWO-335, TWO-298, TWO-334, outbox.jsonl line 202. No control_outcome returned.  
**Priority:** high

**R-ONE-174 | TWO-336 All-run sign switch displaced by two**  
**Status:** Unconditional  
**Summary & key equation(s):** For all sufficiently large integer m and every positive k, G−ψ(k/m) is negative through k=m+1, positive from m+2. Fixed k=m+h has scaled limit (108h−203)/1296 after multiplication by m². Near k=m+h coefficient (108h−203)/1296 gives −95 then +13 in numerator at h=1,2. Outer signs follow σ and 335 at tiny x. Fixed k via 302–304 and replay/modecompare 64 12 bound positive.  
**Artifacts:** REVIEW.tsv row 174, parent REPORT.md L4866–4881; RESULTS_INDEX.md L199 (TWO peer root), REPORT.md TWO-336, modecompare.py, modecompare.txt, modecompare.log, modeuniform.py, mode2.py, mode2.txt, modemid.py, modemid.txt, landen.py, samcalc_v3_1.py, outbox.jsonl lines 201–202. Local imports include arch.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-175 | TWO-337 Three-term fixed-run coefficient**  
**Status:** Unconditional  
**Summary & key equation(s):** For the fixed-k log spectral correction of TWO-301 as k→∞, c_k=k²/4−k/8−9/32+O(1/k). Multiply 335 by m² and let m grow first. Error O(1/k), ψ gives k²/4, xσ slope gives −k/8, τ(0)=−72/256.  
**Artifacts:** REVIEW.tsv row 175, parent REPORT.md L4882–4886; RESULTS_INDEX.md L1897 (TWO peer root), REPORT.md TWO-337, TWO-335, outbox.jsonl line 202. No control_outcome returned.  
**Priority:** high

**R-ONE-176 | TWO-338 Isolate bulk coefficients with two finite lists**  
**Status:** Unconditional  
**Summary & key equation(s):** For equal k in TWO-293 including N, loss at j=4 minus loss at j=3 matches both bulk coefficients through m⁻² on compact positive k/m. Opposite signs relative to ψ for shifts 1,2 at m=16 through 512 by powers of two. Second-order log products cancel disconnected terms. Appending fourth run adds one ordinary adjacent covariance since end contributions translate. replay/lossshift confirms opposite signs at 1,2 through m=512.  
**Artifacts:** REVIEW.tsv row 176, parent REPORT.md L4887–4892; RESULTS_INDEX.md L1903 (TWO peer root), REPORT.md TWO-338, lossshift.py, lossshift.txt, lossshift.log, lossrows.py, losssigma.py, losssigma.txt, losssigma.log, shrink.py, sparsecuts.py, cuts.py, finewidth.py, landen.py, samcalc_v3_1.py. Local imports include action.py, arch.py, archdesign.py, enddesign.py, family.py, oddregister.py, popword.py, scan.py, taper.py, wideregister.py, widthjet.py. No control_outcome returned.  
**Priority:** high

**R-ONE-177 | TWO-339 Implicit trailing zeros in exact rows**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc moment readout after dense integer accumulations with implicit zeros agrees through nine displayed decimal places with the sparse signed-sum method on the five listed cases, including k=768,m=256. B suffix accumulation preserves implicit trailing zeros. A reversed prefix must extend plateau before reflection. replay/lossrows compared with parent losssigma.txt at five cases.  
**Artifacts:** REVIEW.tsv row 177, parent REPORT.md L4893; RESULTS_INDEX.md L2257 (TWO peer root), REPORT.md TWO-339, lossrows.py, lossrows.txt, lossrows.log, losssigma.py, losssigma.txt, shrink.py, sparsecuts.py, cuts.py, finewidth.py, landen.py, samcalc_v3_1.py. Local imports include action.py, arch.py, archdesign.py, enddesign.py, family.py, oddregister.py, popword.py, scan.py, taper.py, wideregister.py, widthjet.py. No control_outcome returned.  
**Priority:** medium

**R-ONE-178 | TWO-340 Simultaneous monotonicity of spectral loss**  
**Status:** Unconditional  
**Summary & key equation(s):** For every sufficiently large m, G(k,m) increases strictly with integer k≥1. It decreases strictly from m to m+1 for every k≥3 and increases for k=1,2. Its sign is negative exactly at 1,2. For bounded x and growing k, ψ increment ≳x/m dominates 1/m². Large x divided pair kernel at t=0 has single 1−1/m mode, analytic remainder O(t/k) on adjacent k. Width differences at tiny z use zz′/k spacing, numerator second derivative bound (kr)^14 and denominator cost (kr)^7, absorbed by 40 powers or dyadic 2r. Fixed modes via 302–305.  
**Artifacts:** REVIEW.tsv row 178, parent REPORT.md L4895–4917; RESULTS_INDEX.md L1909 (TWO peer root), REPORT.md TWO-340, TWO-335–337, modecompare.py, modecompare.txt, mode2.py, mode2.txt, modemid.py, modemid.txt, landen.py, samcalc_v3_1.py. Local imports include arch.py. No control_outcome returned.  
**Priority:** high

**R-ONE-179 | TWO-341 Best repeating length beats every mixed period**  
**Status:** Unconditional  
**Summary & key equation(s):** For every sufficiently large fixed m and TWO-293 pairs with all lengths ≥ sufficiently large absolute K₀, supremal long-history loss per scaled unit is p_m=max_k mG(k,m)/k. Every nonconstant periodic run pattern has strictly smaller rate. A uniform finite bound charges bad mass and squared good changes. Normalized densities contract by O(1/m), giving geometric residual per constant stretch. First stencil linear terms combine to differences of f, hence quadratic cost. Integer nonzero changes ≥1/m absorb both remaining stencil errors. Bad-edge cost O(1/m) absorbed by x≥K₀/m. Periodic mixture incurs positive recurring penalty. Requires long-run class 293 and coupling 328.  
**Artifacts:** REVIEW.tsv row 179, parent REPORT.md L4918–4966; RESULTS_INDEX.md L1915 (TWO peer root), REPORT.md TWO-341, TWO-325–328, TWO-333–335, outbox.jsonl lines 203–204. No control_outcome returned.  
**Priority:** high

**R-ONE-180 | TWO-334a Empty sum produced floating zero**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local leading-minor check failed after the z=0 empty sum entered float arithmetic. Corrected by an exact Fraction zero in TWO-334. Fraction(0) start closes empty sum under rational division, replay/losssecond2 passes leading minor checks.  
**Artifacts:** REVIEW.tsv row 180, parent REPORT.md L4819; RESULTS_INDEX.md L2443 (TWO peer root), REPORT.md TWO-334a, losssecond.py, losssecond.txt, losssecond.log, losssecond2.py, losssecond2.txt. Local imports include arch.py, landen.py, samcalc_v3_1.py.   
**Priority:** low

**R-ONE-181 | TWO-365 Highest accumulation value**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, five levels, fixed n modulo nine. The kth adjacent score minus gn converges for each k counting multiplicity. These limits decrease to the largest limit with at least two divergent nine-stretches, strictly below each finite rank. 364 parity templates extend by one nine-block preserving normalized limit. Favorable terminal lengths beat every split limit at each fixed rank. Excluding finitely many bounded end templates in a growing rank band forces at least two diverging stretches, attaining the rank limit.  
**Artifacts:** REVIEW.tsv row 181, parent REPORT.md L5400–5413; RESULTS_INDEX.md L2017 (TWO peer root), REPORT.md TWO-360, TWO-364–365, outbox.jsonl line 211. No control_outcome returned.  
**Priority:** high

**R-ONE-182 | TWO-366 Derived sets count separated stretches**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, five levels, n fixed modulo nine. For centered adjacent scores the q−1 times iterated set of accumulation points equals the limits from at least q divergent maximal nine-stretches. Its maximum uses exactly q and decreases to minus infinity. 356 bounds exceptional total for bounded centered scores. Distinct limits force an extra unbounded stretch after extraction. Conversely freeze last divergent stretch at favorable lengths by 360, obtaining strictly larger values converging back. q−1 departures force maxima to −∞.  
**Artifacts:** REVIEW.tsv row 182, parent REPORT.md L5414–5423; RESULTS_INDEX.md L37 (TWO peer root), REPORT.md TWO-356, TWO-360, TWO-365–366, outbox.jsonl line 212. No control_outcome returned.  
**Priority:** highest

**R-ONE-183 | TWO-367 Translation law for the hierarchy**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, five levels, n≡a modulo nine. The TWO-366 maxima satisfy C_{q+1}(a+r)=C_q(a)+J for q≥9, with J<0 the attained maximum intervening log contribution and r a maximizing length residue. At most eight lists need differ from a fixed maximizing one. Rank-one projection cuts give additive intervening contributions. J<0 by repeated exceptions. Diverging internal stretch at supremum would give ≤2J<J. Ten adjusted prefix residues force zero-sum block, replace by maximizers. With q≥9 separators one removable maximizer gives reverse translation. Iterate nine times to kill shift.  
**Artifacts:** REVIEW.tsv row 183, parent REPORT.md L5424–5438; RESULTS_INDEX.md L43 (TWO peer root), REPORT.md TWO-356, TWO-366–367, outbox.jsonl line 212. No control_outcome returned.  
**Priority:** highest

**R-ONE-184 | TWO-368 Finite end lists and higher widths**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** The maximizing list for J, its residue, the first nine layers of constants and an unrestricted higher-rank hierarchy are undetermined. The five-level determinant simplification depends on two ranks. Translation independent of explicit J. End list isolation and higher ranks require further bounds, especially determinant and signed interaction analogues.  
**Artifacts:** REVIEW.tsv row 184, parent REPORT.md L5440; RESULTS_INDEX.md L2275 (TWO peer root), REPORT.md TWO-359–368, ninemodes.py, ninemodes.txt. Local imports include arch.py, landen.py, mode2.py, samcalc_v3_1.py. No control_outcome returned.  
**Priority:** medium

**R-ONE-185 | THREE-48b Search limits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM eight trits. Last seven questions allowed an alternate, every j=1..7 hit 10001 states. Last 8..10, j=1,2,4,6 hit 120001 and j=7 succeeded. No control_outcome returned. Minimum late-node count open. Last-seven search caps bound explored states only. Retained wider 7-axis solution uses eight-step exception window.  
**Artifacts:** REVIEW.tsv row 185, parent REPORT.md L681; RESULTS_INDEX.md L1381 (THREE peer root), REPORT.md THREE-48, pivot8.py, pivot8.log, wider.py, wider.log, pivot8_7_8.json, pivot8_7_9.json, pivot8_7_10.json, core.py, endpoint.py, samcalc_v3_1.py.   
**Priority:** medium

**R-ONE-186 | THREE-49 Spaced residuals**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, constant g exhausted per internal fresh gap, binary adaptive thresholds. Modified endpoint recurrence and complete repeated identifier blocks. Local budgets through six questions agreed with room for cases in spacing.py. At 16 residual capacity cost is nonmonotone in g. No control_outcome returned. Advancing cut weakens no state by turning removed fresh to spent, costs j extra on yes. Max feasible cut therefore optimal. Internal g preserved and leading exhausted updated by i+g−j. Each repeated label sees all possible active offsets via Hamming weight. tri/spacing.  
**Artifacts:** REVIEW.tsv row 186, parent REPORT.md L685–692; RESULTS_INDEX.md L841 (THREE peer root), REPORT.md THREE-49, spacing.py, spacing.log, core.py, finite.py, batches.py, samcalc_v3_1.py.   
**Priority:** high

**R-ONE-187 | THREE-50 Perfect ordered finishes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. R=2^d−1, k=R−d−t arbitrary fixed label bits, then d+t ordered questions, one shared flip. Perfect population 2^R/(R+1) for t=0,1 and d≥3, or t=2 and d=2^m−2≥6. Singleton leading spend exactly a subset sum of 2^j−1 at full volume. Full-volume fresh spine leaves exactly 2^j−1 opposite spent slots per branch. AABABABB forced cuts leave singleton ranks d+4,d+2, i.e. Mersenne plus 3,1 respectively. Two-fresh induction reserves wrong arrivals on opposite side. Count 2^(k+t)=2^(R−d).  
**Artifacts:** REVIEW.tsv row 187, parent REPORT.md L693–704; RESULTS_INDEX.md L835 (THREE peer root), REPORT.md THREE-50, blocks.py, blocks.log, perfect.py, perfect.log, core.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 34. No control_outcome returned.  
**Priority:** high

**R-ONE-188 | THREE-51 Eight-copy perfect hybrid**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, d=2^m−4 m≥4, k=2^d−d−4 fixed label bits then d+3 ordered questions. AABAABAABBABBABB attains full one-lie bound. Rank-only decoding forces j=2^(r−1)−n−(r−1)i. Left volume ri+j+n−i fixes j. Substituting k=D−d−4 yields first j=4D−6d−20. Right child ranks 2d+10,2D+2 split to leading 2^(m+1)+2 and 2^m+2, both Mersenne plus three. Adjacent pairs leading 2^j−2 peel two errors then reduce to left edge.  
**Artifacts:** REVIEW.tsv row 188, parent REPORT.md L705–720; RESULTS_INDEX.md L139 (THREE peer root), REPORT.md THREE-51, traceperfect.py, traceperfect.log, perfect.py, perfect.log, grammar.py, grammar.log, outbox.jsonl line 35. No control_outcome returned.  
**Priority:** highest

**R-ONE-189 | THREE-52 Layout grammar**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. k>0, N=2^t copies per k-bit label in parity blocks. Inverting forced rank splits enumerates viable layouts. Local direct t≤3 d=3..6 and rank t=2,3 d=3..35; t=2 family checked m=3..14. No control_outcome returned. Forced rank inequalities invert to integer bounds on v using k>0. Right translation i−j counts new arrivals. Opposite ranks count v≤u since equal means A before current B. tri/grammar, blocks and perfect.  
**Artifacts:** REVIEW.tsv row 189, parent REPORT.md L721–726; RESULTS_INDEX.md L847 (THREE peer root), REPORT.md THREE-52, grammar.py, grammar.log, perfect.py, perfect.log, blocks.py, blocks.log, core.py, finite.py, batches.py, samcalc_v3_1.py.   
**Priority:** high

**R-ONE-190 | THREE-53 Perfect-state rigidity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. In perfect ordered binary searches with at most one error, fresh runs have length ≤4, outer runs ≤2. Sharp at (8,11,11,11,11,14), depth 6. Local complete profile counts through depth 5 are 1,2,5,19,187. No control_outcome returned. For r≥4, n+r<2^(r−1), excluding split with exactly one trailing spent and one fresh right. Exactly two trailing spent descends or violates half-volume. Thus first separation of edge run sends ≤1 to each side. Interior splits into two edge runs. tri/rigidity.  
**Artifacts:** REVIEW.tsv row 190, parent REPORT.md L727–739; RESULTS_INDEX.md L967 (THREE peer root), REPORT.md THREE-53, rigidity.py, rigidity.log, perfect.py, core.py, outbox.jsonl lines 37–40.   
**Priority:** high

**R-ONE-191 | THREE-52b Layout enumeration through d=64**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. In THREE-52 parity layout model d=4..64, t=2,3,4 have respectively 8,4,0 successful d. No control_outcome returned. tri/grammar enumerates joint parity via reversed threshold split. A-first removes complement symmetry only. At t=2,3,4 counts 8,4,0.  
**Artifacts:** REVIEW.tsv row 191, parent REPORT.md L857–859; RESULTS_INDEX.md L1483 (THREE peer root), REPORT.md THREE-52b, grammar.py, grammar.log, perfect.py.   
**Priority:** medium

**R-ONE-192 | THREE-52c Five extra steps**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. Same layout model t=5. Of 61 local cases 21 reached 100000 intermediate ceiling and 40 finished with no layout. No control_outcome returned. 21 t=5 cases hit intermediate limit 100000. Empty lists on interrupted cases do not decide feasibility.  
**Artifacts:** REVIEW.tsv row 192, parent REPORT.md L859; RESULTS_INDEX.md L1651 (THREE peer root), REPORT.md THREE-52b, grammar.py, grammar.log rows prefixed 5, perfect.py.   
**Priority:** low

**R-ONE-193 | THREE-53a Earlier run bound fails**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. Local depth-six perfect profile (0,0,11,11,11,14) refutes the initial universal bound of two, corrected in THREE-53. No control_outcome returned. (0,0,11,11,11,14) at r=6 has three consecutive interior fresh. New exhausted arrivals from other groups invalidate two everywhere. See 53.  
**Artifacts:** REVIEW.tsv row 193, parent REPORT.md L738; RESULTS_INDEX.md L1471 (THREE peer root), REPORT.md THREE-53, island.py, island.log, core.py, perfect.py, outbox.jsonl lines 36–40.   
**Priority:** medium

**R-ONE-194 | THREE-53b Grouped prefix optimality**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. At full binary one-error capacity R=2^d−1, d≥3, fixed k-bit labels with contiguous copies followed by ordered comparisons require k≥R−d−1, attained by THREE-50. Every prefix cell saturated since disjoint total volume full. One contiguous matching group has ≤2 by 53, hence 2^(R−d)≤2^(k+1). AABB attains.  
**Artifacts:** REVIEW.tsv row 194, parent REPORT.md L740; RESULTS_INDEX.md L973 (THREE peer root), REPORT.md THREE-53 and THREE-50, blocks.py, blocks.log, outbox.jsonl line 38. No control_outcome returned.  
**Priority:** high

**R-ONE-195 | THREE-82 No flip probability needed**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Uniform N words and independent-of-word exchangeable errors with nonincreasing pattern probabilities by count. Largest fitting radius k with k/t≤d<1/2. Auxiliary weights binom(t,c)^(−β), 1/2≤β<1 through k bound summed conditional failures by a constant. Simultaneous gap O(max class probability). Charge each losing retained atom to distinct winner pair. Weight square gives C_c^(1−2β) after class count. Reverse geometric ratio ≤d/(1−d) bounds sums after NV_k≤2^t. Next class caps packing loss. Requires monotone individual pattern probabilities.  
**Artifacts:** REVIEW.tsv row 195, parent REPORT.md L1085–1100; RESULTS_INDEX.md L445 (THREE peer root), REPORT.md THREE-82, universal.py, universal.log, outbox.jsonl line 61. No control_outcome returned.  
**Priority:** highest

**R-ONE-196 | THREE-83 Third-order capacity of noisy comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Uniform word, fixed independent flip probability 0<p<1/2 and mean error target 0<ε<1. Ordered and unrestricted feedback log population t(log 2−h(p))−√(tp(1−p)) log((1−p)/p) Φ^−1(1−ε)+(log t)/2+O(1). Also t changes after fair initial polarity. Packing through class c_t−1 gives upper, constant extra D classes supply Θ(D/√t) to absorb 82. Positive normal density converts uniform CDF error to O(1) quantile offset. Stirling contributes +½log t in log population.  
**Artifacts:** REVIEW.tsv row 196, parent REPORT.md L1101–1112; RESULTS_INDEX.md L451 (THREE peer root), REPORT.md THREE-82–83, outbox.jsonl lines 60–61. No control_outcome returned.  
**Priority:** highest

**R-ONE-197 | THREE-84 Linear shoulder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. t binary errors or polarity changes, nonincreasing a_c≥0, k≥2b. Add λ times g_c=min(b+1,(2b+1−c)_+) with λ>0. With binomial sums A,G, N(A+λG)/2^t+t a_0/2<λ suffices for exact worst-case b-error correction. Life slope one on [b,2b]. Sum over h binom(h−1,i)/2^h equals one. Added mass ≤(2b+1)λ plus background, strict criterion excludes two retained words costing 2(b+1)λ. Change geometry by XOR.  
**Artifacts:** REVIEW.tsv row 197, parent REPORT.md L1113–1134; RESULTS_INDEX.md L457 (THREE peer root), REPORT.md THREE-84, guard.py, guard.log, outbox.jsonl line 62. No control_outcome returned.  
**Priority:** highest

**R-ONE-198 | THREE-85 Simultaneous third-order and worst-case guarantee**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Same hypotheses as THREE-83, with 0<2α<p and h(2α)+(p/2)log((1−p)/p)<h(p). Same expansion while also correcting every pattern of floor(αt) faults. Largest admissible fraction unknown. Background reverse ratio tends √(p/(1−p)). Log λG/A exponent ≤h(2α)+p log((1−p)/p)/2−h(p)<0. Thus same O(t^−1/2) collision budget as 83, fixed D absorbs it.  
**Artifacts:** REVIEW.tsv row 198, parent REPORT.md L1135–1149; RESULTS_INDEX.md L469 (THREE peer root), REPORT.md THREE-83–85, outbox.jsonl line 62. No control_outcome returned.  
**Priority:** highest

**R-ONE-199 | THREE-86 Combined recovery from actual report bits**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition with external interval planner. On the two retained inputs the combined THREE-84 policy at (n,T,k,b)=(64,320,59,11),(4096,15000,2005,502) exactly recovered 64 and 4096 trits after 270 and 13856 reports. Double cumulative sums initialize the extra weights. No control_outcome returned. V(z)−V(z−1) sums C_i through z−1, so subtract V(b−c) caps at b+1. Background initialization must use C_(k−c) by reindexing, as tri/shellgame.py does despite typo at parent L1081. tri/g64 and g4096 use reports alone. tri/lawcheck independently evaluates the boundary slots and risk by integer binomial convolution.  
**Artifacts:** REVIEW.tsv row 199, parent REPORT.md L1079–1081,1150–1159,1165–1167; RESULTS_INDEX.md L1057 (THREE peer root), REPORT.md THREE-86 and Additional THREE-86 replay, guarded_game.py, guard.py, shellgame.py, risk.py, tilt.py, polarity64.json, polarity4096.json, guarded64.json, guarded64.txt, guarded64.log, guarded4096.json, guarded4096.txt, guarded4096.log, samcalc_v3_1.py.   
**Priority:** high

**R-ONE-200 | THREE-87 Depth 24**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Ordered threshold one-error capacity limiting cost 2.33595<γ<2.34157 via exact depth 24 frontier. Local row match through 23. No control_outcome returned. THREE-43 weighted envelope. Independent tri/endpoints.py checks shared levels and evaluates fixed slopes on 613679 rows from depth 24, 2.335955390… and 2.341565508… bound γ. Existence of feasible supporting slopes suffices without optimality of slope search.  
**Artifacts:** REVIEW.tsv row 200, parent REPORT.md L1161–1164; RESULTS_INDEX.md L475 (THREE peer root), REPORT.md THREE-87, stream.cpp, stream25.log, stream25.trace, tiles23.log, rows.log, depth.log, streamed.py, merge24.log, weighted.py, weighted24.log.   
**Priority:** highest

**R-ONE-201 | THREE-88 Six channels suffice at width fourteen**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM signed orderings with external exhaustive verifier. On 14 trits with one arbitrary lie, floor(14j/m) axes 0≤j<m achieve 27 comparisons for m=12,10,9,8,7,6. No control_outcome returned. tri/axes. Each true path followed to terminal, then deviate once at each preceding node. Terminal singleton allows h+1 variants, exhausted-only fits 2^h. 4782969×28=133923132 per policy. Checked branch and singleton axis sets separately.  
**Artifacts:** REVIEW.tsv row 201, parent REPORT.md L1169–1172; RESULTS_INDEX.md L1063 (THREE peer root), REPORT.md THREE-88, sub14.sh, sub14.log, sub14_12.bin, sub14_10.bin, sub14_9.bin, sub14_8.bin, sub14_7.bin, sub14_6.bin, basis14.txt, budget.cpp, manyverify.cpp, manyverify.   
**Priority:** high

**R-ONE-202 | THREE-89 Capping the background**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, integer bounds using SAM recurrences. For uniform 4096 trits and t=14999 independent 1/10 changes, cap weights at L=1026 below k=2005 and add THREE-84 guard b=735. Error below 7.986e−40 with guaranteed recovery for every word and ≤735 changes. Cap below L by charging whole discarded tail. Difference a_c−3a_(c+1) equals −2a_L below L, one at k. Binomial convolution gives initialization. tri/capguard and 84 criterion at 735. tri/lawcheck confirms minimal λ, clipping slots and the 7.985592×10^−40 upper bound.  
**Artifacts:** REVIEW.tsv row 202, parent REPORT.md L1173–1191; RESULTS_INDEX.md L1069 (THREE peer root), REPORT.md THREE-89, capguard.py, capguard.log, guard.py, tilt.py, risk.py, samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-203 | THREE-90 Half-rate simultaneous protection**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Under THREE-83 uniform ordered words, fixed independent error rate 0<p<1/2, target error 0<ε<1, same third-order expansion with exact correction through floor(αt) arbitrary errors for any fixed 0<α<p/2, by clipping at floor(tp−√(t log t)). Bernoulli tilted variance ≤1/4 gives exp(−2log t) left tail. 2α<p ensures asymptotic separation from clip point, so log λ=o(t) and guard cost exponentially small. Keeps fixed-D argument.  
**Artifacts:** REVIEW.tsv row 203, parent REPORT.md L1192–1201; RESULTS_INDEX.md L1081 (THREE peer root), REPORT.md THREE-90, outbox.jsonl line 64. No control_outcome returned.  
**Priority:** high

**R-ONE-204 | THREE-91 Prefix alarm and comparison with a second policy**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM with SAM recurrence bounds. Uniform ordered population N, t≥2 binary errors or changes after a constant first probe, 0≤b≤k≤t, NG<2^t for prefix life cost G in report. Under iid 1/10 changes the THREE-89 error formula holds with new W while correcting every ≤b pattern. At N=3^4096,t=14999,k=2005,b=1165,L=1023 error <7.968e−40. Prefix halving and life slope bound total lives <b+2. Integer total ≤b+1 supports b eliminations while preserving genuine word. Shadow policy pairs charge even reciprocal failures because λ dominates background. tri/alarm checks numeric bound.  
**Artifacts:** REVIEW.tsv row 204, parent REPORT.md L1202–1222; RESULTS_INDEX.md L481 (THREE peer root), REPORT.md THREE-91, alarm.py, alarm.log, guard.py, tilt.py, risk.py, samcalc_v3_1.py, outbox.jsonl lines 65–66. No control_outcome returned.  
**Priority:** highest

**R-ONE-205 | THREE-92 Entropy region for simultaneous protection**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Under THREE-83 uniform words, iid 0<p<1/2, target 0<ε<1, exact correction through floor(αt) arbitrary faults preserves third-order expansion when fixed 0<α<1/3 and α log 2+(1−α)h(α/(1−α))<h(p). r=(1−α)t+O(1). Prefix volume dominated by last allowed class since α<1/3. Add b log2. Strict entropy inequality gives exponentially small relative guard and α<p from inclusion of full ball. Apply 90 using new G.  
**Artifacts:** REVIEW.tsv row 205, parent REPORT.md L1223–1230; RESULTS_INDEX.md L487 (THREE peer root), REPORT.md THREE-90–92. No control_outcome returned.  
**Priority:** highest

**R-ONE-206 | THREE-93 Four and five channels at fourteen trits**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM signed readings with external planner. Axes (0,2,5,8,11) and (0,3,7,10) each attain 27 comparisons for 14 trits with any single wrong answer. Independent replay covers all 133923132 transcripts each. No control_outcome returned. tri/inputcheck confirms basis and tri/axes validates 4- and 5-axis trees with sorted singleton subset capacity as in 50. 27×4782969>2^26 rules out 26 questions. Narrow search heuristic affects discovery only.  
**Artifacts:** REVIEW.tsv row 206, parent REPORT.md L1235–1238; RESULTS_INDEX.md L1087 (THREE peer root), REPORT.md THREE-93, narrow14.sh, narrow14.log, widebudget.cpp, widebudget, manyverify.cpp, manyverify, basis14.txt, narrow14_5_8.bin, narrow14_4_8.bin.   
**Priority:** high

**R-ONE-207 | THREE-82a Integer universal law**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM plus Python. Round 4096(C_k/C_c)^β upward for β=1/2 or 3/4. Six small populations each, plus bounds including t=14999 and N=3^4096. At β=3/4 class 1985 error ≤3.797e−9. No control_outcome returned. tri/universal uses ceiling roots. tri/lawcheck checks both power inequalities for every shell. Scale ≥4096 gives relative inflation ≤1/4096 per weight. Last-class denominator 400×120=48000.  
**Artifacts:** REVIEW.tsv row 207, parent REPORT.md L1099; RESULTS_INDEX.md L1051 (THREE peer root), REPORT.md THREE-82, universal.py, universal.log, shellgame.py, samcalc_v3_1.py.   
**Priority:** high

**R-ONE-208 | THREE-84a 502 changes and tiny mean error**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM plus Python. N=3^4096, t=14999 switches, k=2005, λ smallest positive integer satisfying THREE-84. Exact through 502 arbitrary changes for every word, mean error ≤8.010e−40 for uniform words and iid changes at 1/10. Four small exhaustive checks. No control_outcome returned. tri/guard uses smallest integer strictly above (NA+Rta₀/2)/(R−NG). Square 3^(k−c) then multiply 9^(t−k) to restore pattern odds.  
**Artifacts:** REVIEW.tsv row 208, parent REPORT.md L1131; RESULTS_INDEX.md L463 (THREE peer root), REPORT.md THREE-84, guard.py, guard.log, tilt.py, risk.py, samcalc_v3_1.py, outbox.jsonl line 63.   
**Priority:** highest

**R-ONE-209 | THREE-84b Guard criterion fails to certify**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. N=27,t=16,k=5,b=2 gives NG=90477>65536. Initial unpacking of absent scale failed locally. Corrected code reports inconclusive. No control_outcome returned. NG>R makes positive λ infeasible for sufficient criterion. Unpack exception is separate implementation failure.  
**Artifacts:** REVIEW.tsv row 209, parent REPORT.md L1133; RESULTS_INDEX.md L1699 (THREE peer root), REPORT.md THREE-84, guard_initial.py, guard_initial.log, guard.py, guard.log.   
**Priority:** low

**R-ONE-210 | THREE-84c Negative discarded probability**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. Local code squared the binomial coefficient instead of the weight. All risk values from that attempt superseded by THREE-84a after correction and range assertion. No control_outcome returned. Discarded complement requires C_c a_c², not C_c² a_c. tri/guard uses corrected probability and range checks.  
**Artifacts:** REVIEW.tsv row 210, parent REPORT.md L1133; RESULTS_INDEX.md L1705 (THREE peer root), REPORT.md THREE-84, guard_bad_tail.py, guard_bad_tail.log, guard.py, guard.log.   
**Priority:** low

**R-ONE-211 | THREE-88b Initial five-axis search cutoff**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** External search on SAM signed readings. No control_outcome returned. Local m=5 search ended at 60 million visits with cap 4. Resolved with more visits in THREE-93. Visit cutoff 60000001 on five axes superseded by wider-budget success 93.  
**Artifacts:** REVIEW.tsv row 211, parent REPORT.md L1171; RESULTS_INDEX.md L1711 (THREE peer root), REPORT.md THREE-88, sub14.sh, sub14.log, basis14.txt, budget.cpp.   
**Priority:** low

**R-ONE-212 | THREE-89b Capped replays**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM with external interval planner. In (n,T,k,b,L)=(64,320,59,12,7),(4096,15000,2005,735,1026) the sample and front-loaded trials recovered each word. Sample bits alone sufficed at lengths 270 and 13033. No control_outcome returned. tri/c64 and c4096 replay capped reports. Parent clip64.log and clip4096.log separately record front-loaded changes. Life bound 89 covers any placement within b.  
**Artifacts:** REVIEW.tsv row 212, parent REPORT.md L1188–1190,1231–1234; RESULTS_INDEX.md L1075 (THREE peer root), REPORT.md THREE-89 and THREE-89b, clipped.py, guarded_game.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py, polarity64.json, polarity4096.json, clip64.log, clip64_sample.json, clip64_replay.txt, clip64_front.json, clip64_even.json, clip4096.log, clip4096_sample.json, clip4096_replay.txt, clip4096_front.json.   
**Priority:** high

**R-ONE-213 | THREE-93b Three-axis budget trials**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** No control_outcome returned. At 14 trits and 27 comparisons with one lie, local search on axes 0,4,9 at both 8 and 64 stopped after 700000000 visits. Three-axis narrow traversal limits leave minimum number of channels open. Four suffice by 93.  
**Artifacts:** REVIEW.tsv row 213, parent REPORT.md L1275; RESULTS_INDEX.md L1729 (THREE peer root), REPORT.md THREE-93b, narrow14.log, narrow14.sh, basis14.txt, widebudget.cpp, widebudget.   
**Priority:** low

**R-ONE-214 | THREE-93c Memoized three-channel trials**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM signed primary orders, width 14 depth 27 with one flip. No control_outcome returned. At local limit 1.1 billion visits, axes 0,4,9 with factors 16 and 32, 0,5,9 with 16 and 0,5,10 with 32 remained inconclusive. No policy file produced. Caching successful branches improves repeated-state work. A search ceiling cannot exclude a three-channel policy. See 93b.  
**Artifacts:** REVIEW.tsv row 214, parent REPORT.md L2735; RESULTS_INDEX.md L1597 (THREE peer root), REPORT.md THREE-93c, memo14.sh, memo14.log, memo.cpp, memo, basis14.txt, manyverify.cpp, manyverify.   
**Priority:** medium

**R-ONE-215 | THREE-131a Trimmed and full paths agree**  
**Status:** Unconditional  
**Summary & key equation(s):** No control_outcome returned. Locally all 456 comparisons on 19 tails with first bin counts in 310–399 agreed, including overfull and nearly full spent ends, covering periods 2 through 5. tri/wide_test compares full and trimmed path lengths. 264+120+48+24=456. Discarding p interior bins preserves first and last two tests and removes pD from optimum by 130.  
**Artifacts:** REVIEW.tsv row 215, parent REPORT.md L2176; RESULTS_INDEX.md L1561 (THREE peer root), REPORT.md THREE-131, pumping.md, wide_test.py, wide_test.log, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp.   
**Priority:** medium

**R-ONE-216 | THREE-131b Two giant batches**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM pow3 plus external integer solver, simultaneous widths 3^4096 then 3^240 then seven singles with one wrong bit total. Capacity has 2070 digits, starts 542886095678058437089060 and ends 753028498125431444758404. 9960 reduced path misses in 43.649 s. Smaller workload uses exponents 100,12. Inputs are thresholds so append one to each bin count. tri/formula240.log and formula12.log recover same capacities as parent wide logs via boundary costs instead of recursion at both levels. Runtime historical only.  
**Artifacts:** REVIEW.tsv row 216, parent REPORT.md L2178; RESULTS_INDEX.md L1183 (THREE peer root), REPORT.md THREE-131, pumping.md, wide.py, wide240.log, wide12.log, suffix.py, coupled.cpp, coupled, compact.cpp, samcalc_v3_1.py, outbox.jsonl line 95. No control_outcome returned.  
**Priority:** high

**R-ONE-217 | THREE-132 Exact separate prices at seven follow-ups**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM with one wrong bit total, M−1 simultaneous questions then seven single thresholds, a,c spent ends. F=10M+2−A(a)−A(c) when K=M−floor(a/128)−floor(c/128)≥4 or a,c≤10M+2. A(x+128)=A(x)+10 for x≥128. Table and proof by two-slot boundary maximization. Mark ≤8 costs at least two and aids at most two neighbors. At center boundary lost D−[z≤8] covers ceil((D+1)/3) fresh replacement for D≥2, D=1 cannot be marked. Thus independent 2-slot maxima suffice with ≥2 central slots. tri/contacts and endscheck close K=4,5 and small squares.  
**Artifacts:** REVIEW.tsv row 217, parent REPORT.md L2180–2208; RESULTS_INDEX.md L661 (THREE peer root), REPORT.md THREE-132, separation.md, ends7.py, ends7.log, endscheck.py, endscheck.log, contacts.py, contacts.log, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp, tiles7.log, outbox.jsonl line 96. No control_outcome returned.  
**Priority:** highest

**R-ONE-218 | THREE-133 A second periodic law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, one flip, first L bins then M bins then seven single thresholds. For M≥15 limiting density as L grows increases by 640 every 74 additional M bins. Joint limit N/(LM)→320/37 for L,M→∞. Increase M by 74, S by 740 and each interior A by 50 on u→u+640. Diagonal feasibility and gain unchanged. Append zero to wrap since 2S≤128M. Joint limit 640/74=320/37. tri/formula240.log.  
**Artifacts:** REVIEW.tsv row 218, parent REPORT.md L2209–2216; RESULTS_INDEX.md L1195 (THREE peer root), REPORT.md THREE-133, separation.md, ends7.py, ends7.log, layouts.md, suffix.py, compact.cpp, coupled.cpp, coupled, outbox.jsonl line 96. No control_outcome returned.  
**Priority:** high

**R-ONE-219 | THREE-134 Fraction of a trit missing**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM with SLC GEN5_LOG_EVALUATE at 256 bits, population N of THREE-131b. 4338−log₃ N in (0.0362470860716010547345705732950461519674,0.0362470860716010547345705732950461519675), ratio 3^4338/N differs from 333/320 by about −3.90·10^−115. No control_outcome returned. tri/huge_read uses parent THREE_HUGE and THREE_PHASE_DEN 256-bit log ratio, positive denominator permits opposite endpoints for interval division. 4338 minus deficit lies strictly between 4337 and 4338. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 219, parent REPORT.md L2217–2225; RESULTS_INDEX.md L1207 (THREE peer root), REPORT.md THREE-134, separation.md, formula240.log, huge_log.py, huge_read.py, huge_read.log, phase_cert.py, phase_tasks.py, samcalc_v3_1.py, THREE_HUGE huge.json huge.submitted.json huge.submit huge.show huge.return.json, THREE_PHASE_DEN phase_den.json phase_den.submitted.json phase_den.submit phase_den.return.json.   
**Priority:** high

**R-ONE-220 | THREE-135 Compressed receiver for 4337 whole trits**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM plus external ranked policy under THREE-131b. First partition stored with 105 leading sizes, a repeated three-bin tile and 106 final sizes. 213 neighboring triples lead to second words of ≤8 stored central sizes. Direct indexing uses quotient and remainder plus local cumulative searches. Repeat a tile only between identical boundary pairs so triples unchanged. Virtual holes collapse by subtracting clipped cut displacement, retaining comparisons even inside holes. tri/fast12 and fast240 simulate 14×12 paths, not physical transmissions.  
**Artifacts:** REVIEW.tsv row 220, parent REPORT.md L2226–2257; RESULTS_INDEX.md L667 (THREE peer root), REPORT.md THREE-135, receiver.md, fastplay.py, fast240.log, fast12.log, formula240.log, formula12.log, ends7.py, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp, tiles7.py, core.py, samcalc_v3_1.py, everybin.py, every240.log, every12.log, outbox.jsonl line 97. No control_outcome returned.  
**Priority:** highest

**R-ONE-221 | THREE-132a When boundary prices collide**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local exhaustive remainders with zero or positive discards (up to reflection) show clipped prediction minus actual ranges [−1,4],[−1,2],[0,1] at K=1,2,3 respectively. M=3 and a=33,c=106 gives 20 rather than 21. No discrepancies at K=4,5,6. tri/contacts. At K=3 shared central slot defeats two separate credits, M=3,(33,106) gives 20 vs 21. No residual error at K≥4 in tested range.  
**Artifacts:** REVIEW.tsv row 221, parent REPORT.md L2205; RESULTS_INDEX.md L1189 (THREE peer root), REPORT.md THREE-132, separation.md, contacts.py, contacts.log, ends7.py, suffix.py, coupled.cpp, coupled, compact.cpp.   
**Priority:** high

**R-ONE-222 | THREE-132b Independent finite comparisons of separated costs**  
**Status:** Unconditional  
**Summary & key equation(s):** No control_outcome returned. Local full path check on 15879 unordered end pairs with M≤9 and a,c≤10M+2, then 220 seeded K≥6 trials through M=2004 plus density tests. All matched. tri/endscheck tests triangular square counts ∑(10M+3)(10M+4)/2=15879 for M=1..9 plus 220 seeded cases.  
**Artifacts:** REVIEW.tsv row 222, parent REPORT.md L2207; RESULTS_INDEX.md L1567 (THREE peer root), REPORT.md THREE-132, separation.md, endscheck.py, endscheck.log, ends7.py, wide.py, suffix.py, compact.cpp, coupled.cpp, coupled.   
**Priority:** medium

**R-ONE-223 | THREE-133a Table shortcut for both workloads**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition under THREE-131b using THREE-132's table, exact agreement at both scales. Local elapsed times 0.25246 and 0.019998 seconds, one run each under concurrent load. No control_outcome returned. tri/formula7.py compares capacity to full wide logs. tri/formula240.log and formula12.log. Lookup computes only outer path. Timing depends on load.  
**Artifacts:** REVIEW.tsv row 223, parent REPORT.md L2215; RESULTS_INDEX.md L1201 (THREE peer root), REPORT.md THREE-133, separation.md, formula7.py, formula240.log, formula12.log, wide240.log, wide12.log, ends7.py, wide.py, suffix.py, compact.cpp, coupled.cpp, coupled, samcalc_v3_1.py, outbox.jsonl line 96.   
**Priority:** high

**R-ONE-224 | THREE-135a Every residual type**  
**Status:** Unconditional  
**Summary & key equation(s):** No control_outcome returned. Local weighted partition of all count pairs under THREE-135 gives 3608 representative pairs and 155 binary allowance lists, with all branches verified over 508 cached subproblems. Smaller instance 256 representatives and 23 lists. tri/every240 and every12. At most 12 reserved positions means only two partial discarded bins possible at each end. Interior tile copy weighted by repetitions, cached recursive binary checks disjoint from sampling. 3608 representatives reduce to 155 lists.  
**Artifacts:** REVIEW.tsv row 224, parent REPORT.md L2254; RESULTS_INDEX.md L1213 (THREE peer root), REPORT.md THREE-135, receiver.md, everybin.py, every240.log, every12.log, fastplay.py, ends7.py, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp, tiles7.py, core.py, outbox.jsonl line 97.   
**Priority:** high

**R-ONE-225 | THREE-140a Earlier multiple-choice search and table timing**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** No control_outcome returned. Local budget7.py evaluated multiple nearby residue candidates before (26) simplified selection. Shell monitoring of best.log found it absent during table generation. The separate 4338-trit large solver completed and recorded 50 successful replays. best.log subsequently completed. Exploratory candidate split and timing data precede uniform split argument 142. Timing is workload specific.  
**Artifacts:** REVIEW.tsv row 225, parent REPORT.md L2362; RESULTS_INDEX.md L1789 (THREE peer root), REPORT.md THREE-140, optimum.md, minimum.py, minimum4338.log, budget7.py, budget113.log, budget4338.log, allwidth.py, curves.log, best.log.   
**Priority:** low

**R-ONE-226 | THREE-141 Second period for any fixed binary-ended suffix**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, one wrong bit, fixed suffix ending in two single questions with H transcripts, first density D and period p. Set a=pD and g=gcd(a,H). Second density increases by R=aH/g every Q=(pH+2a)/g bins eventually, via (27)–(28). After discarding endpoint slots, zero padding and rotation give ±4D. R/H=a/g integral, Q−2R/H=pH/g. Thus remaining periodic prefix shifts preserve all 6 local tests and raise capacity by R. Diagonal crossing αM+O(1) eventually clears boundaries.  
**Artifacts:** REVIEW.tsv row 226, parent REPORT.md L2370–2403; RESULTS_INDEX.md L703 (THREE peer root), REPORT.md THREE-141, tail.md, wide.py, coupled.cpp, coupled, compact.cpp, suffix.py, slopeprice.py, residue_family.py, residue_family.log, outbox.jsonl line 103. No control_outcome returned.  
**Priority:** highest

**R-ONE-227 | THREE-142 Bounded distance from half**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-141 with two initial bin counts L+M=T→∞. The maximum starting population has M=T/2+O_suffix(1) and eventually maximizes D_M−RM/Q over residues. Uniform edge term (29) for comparable growing widths, followed by two bounded-error exchanges. Off-diagonal sum 2γ≤2/3 gives bounded inverse, boundary layer z^i summable. For exchange shift all interior counts by R when M rises Q. Endpoint residual O(1) repaired by deletion. Splice Q central sites with O(1) changes. Net R(L−M)+O(1) forces bounded offset.  
**Artifacts:** REVIEW.tsv row 227, parent REPORT.md L2404–2415; RESULTS_INDEX.md L709 (THREE peer root), REPORT.md THREE-142, tail.md, outbox.jsonl line 103. No control_outcome returned.  
**Priority:** highest

**R-ONE-228 | THREE-143 Vector transfer through wide groups**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM. For b≥0 shared bit errors and any fixed finite threshold suffix, fixed r≥1 independent growing bin counts of product P prepended, P/N tends to coefficient b of ((1+z)/(1−z))^(r−1) Σρ_j z^j, ρ_j inverse cyclic densities. Explicit two-sided finite bound for any fixed number of allowance runs. A word with budget j contributes once at zero and twice at each positive offset, giving factor (1+z)/(1−z). At most 2b bins near ends lose ≤2b child weights each. Separate constant runs by 2b empty slots. Floor loss per occupied bin ≤w_(r,b). Fixed suffix, fixed b,r required.  
**Artifacts:** REVIEW.tsv row 228, parent REPORT.md L2416–2436; RESULTS_INDEX.md L715 (THREE peer root), REPORT.md THREE-143, tail.md, priceop.py, priceop.log, tailprices.py, periodic.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 104. No control_outcome returned.  
**Priority:** highest

**R-ONE-229 | THREE-144 Three preference reversals at three errors**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM under THREE-143. For endings (2,2,7) vs (2,3,5) smaller price switches at r=3,5,19. Strict reversals ≤b, ≤b−1 at equal transcript count, also ≤variations of price differences by Pascal factorization. Finite bounds at 3^30 bins each through r=24, including a 267-digit lower gap at r=19. No control_outcome returned. Expand (1+2z/(1−z))^s, giving Pascal coefficients. Three sign switches at r=3,5,19 exhaust cubic. Nonnegative adjacent additions preserve ordered sign variation. tri/priceop computes tails by cycle means.  
**Artifacts:** REVIEW.tsv row 229, parent REPORT.md L2437–2458; RESULTS_INDEX.md L721 (THREE peer root), REPORT.md THREE-144, tail.md, priceop.py, priceop.log, tailprices.py, periodic.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 104.   
**Priority:** highest

**R-ONE-230 | THREE-145 Unique divisible optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, one shared bit reversal and ordered spent ends. A growing M-bin group before any fixed suffix with cyclic density D and H transcripts gives linear normalized capacity with p=H/D≥3 up to 4/(Mp). Earlier finite groups solve contraction (31) preserving 1/p sensitivity. Mesh errors grow by at most 1/P per step with P child transcripts. Scalar crossing anti-monotone in neighbors with slope ≤1/p, contraction 2/p. Total positive deviations ≤2/p times negative deficits, giving unique maximum. Replacing each removed fresh by p spent preserves truthful feasibility by Lipschitz and frees neighbors. Mesh loss δ+1/P via flooring.  
**Artifacts:** REVIEW.tsv row 230, parent REPORT.md L2459–2476; RESULTS_INDEX.md L727 (THREE peer root), REPORT.md THREE-145, fluid.md, outbox.jsonl line 105. No control_outcome returned.  
**Priority:** highest

**R-ONE-231 | THREE-146 Restoration of a linear price**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-145. Wide groups replace f by u(1−a−c)₊ with u=f(u,u), additional error ≤4u/M. Binary and wide groups on linear input add 1 and 2 to p respectively at leading order. Periodic vector u satisfies u=f(u,u), uniquely maximizes by summed deviations. Wide padding removes O(1/M). For binary split combined charge 2(a+c)+2(p+1)fresh equalized by continuity, so price rises one vs wide two.  
**Artifacts:** REVIEW.tsv row 231, parent REPORT.md L2477–2480; RESULTS_INDEX.md L1249 (THREE peer root), REPORT.md THREE-146, fluid.md, outbox.jsonl lines 105,107. No control_outcome returned.  
**Priority:** high

**R-ONE-232 | THREE-147 Isolated finite group price**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM under THREE-145, linear tail p≥3. For M≥2 let z solve (pI+path adjacency)z=1, e=z₁, D=sum z, g=2e/D. Initial price M/D=p+2−g, paired with a preceding wide group p+2+min(2,(M−1)g). Exact continuant and tridiagonal checks on 2378 rational cases. No control_outcome returned. Summing tridiagonal equations gives (p+2)D=M+2e. Inactive ends pay x−d+h twice leading to (p+4)x=M. Active symmetry x=D−2ex. Larger feasible x means smaller price. tri/fluid.  
**Artifacts:** REVIEW.tsv row 232, parent REPORT.md L2481–2497; RESULTS_INDEX.md L733 (THREE peer root), REPORT.md THREE-147 and THREE-150 calculation, fluid.md, fluid.py, fluid.log, samcalc_v3_1.py, outbox.jsonl lines 106–107.   
**Priority:** highest

**R-ONE-233 | THREE-148 Put a lone finite group first**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM under THREE-147, insert one finite group M among k≥1 growing groups before linear price p≥3. First strictly best at M≥3 by g′=1−MΣz_i²/D²<0. Later positions weakly worsen, binary ties. Earlier two-order argument uses positive shifted quartic with coefficients 31,138,72,14,1. D′=−||z||² gives g′≤0 by Cauchy with equality only constant z (M=2). Front insertion costs <2−2/M, every later >2−2/M if M≥3. tri/fluid.  
**Artifacts:** REVIEW.tsv row 233, parent REPORT.md L2498–2502; RESULTS_INDEX.md L1255 (THREE peer root), REPORT.md THREE-148 and THREE-150 calculation, fluid.md, fluid.py, fluid.log, samcalc_v3_1.py, outbox.jsonl lines 106–107. No control_outcome returned.  
**Priority:** high

**R-ONE-234 | THREE-149 Exact saturation threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM under THREE-147. For M≥3 paired price equals p+4 iff M/(p+4)≥1−e_(M−2). For integer p=3 threshold 5, for integer p≥4 threshold p+3. Tested M=2–81 and p=3–44. No control_outcome returned. At zero outer activity remaining end e_(M−2) fixes threshold 1−e. Compare M/(p+4) with threshold using (p−1)/p²≤e≤1/p. At p=3,M=5 equality via e₃=2/7. tri/order_test.  
**Artifacts:** REVIEW.tsv row 234, parent REPORT.md L2504–2508; RESULTS_INDEX.md L1261 (THREE peer root), REPORT.md THREE-149, fluid.md, fluid.py, order_test.py, order_test.log, samcalc_v3_1.py, outbox.jsonl line 106.   
**Priority:** high

**R-ONE-235 | THREE-150 One binary test reverses the best order**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM under THREE-145 at W=3^16 bins. (W,3,W,4,W) vs (W,4,W,3,W) has capacity fraction difference 130/1632273 within 12/W. With a binary comparison before the final W this becomes −133/1621554 within 12/W. Seven pairs at eight tail prices retained. No control_outcome returned. Compose 147 in both orders at prices 3 and 4. Smaller absolute fraction difference >.000079, whereas 16/3^16<.0000004. Thus finite and limiting signs agree. tri/order_test.  
**Artifacts:** REVIEW.tsv row 235, parent REPORT.md L2506–2508; RESULTS_INDEX.md L739 (THREE peer root), REPORT.md THREE-150, fluid.md, fluid.py, order_test.py, order_test.log, samcalc_v3_1.py, outbox.jsonl line 108.   
**Priority:** highest

**R-ONE-236 | THREE-151 Single crossing for isolated pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM, one bit reversal, W growing and linear suffix p≥3. For 3≤m<n limiting price of (W,m,W,n) minus (W,n,W,m) changes strict sign at most once as p increases, negative to positive. Initial ties possible. Schur complement gives strict convexity on the unclipped branch. Schur complement gives decreasing convex A_j. When only n clipped, derivative positive by d_m<1. Both active n≥7 use 152 integrating d_n on shorter interval and monotonicity of d_m. Smaller sizes via homogeneous polynomial signs including 3,4 exception. tri/commcert.  
**Artifacts:** REVIEW.tsv row 236, parent REPORT.md L2510–2535; RESULTS_INDEX.md L745 (THREE peer root), REPORT.md THREE-151, switches.md, fluid.md, commute.py, commcert.py, commute.log, commcert.log, samcalc_v3_1.py, outbox.jsonl line 109. No control_outcome returned.  
**Priority:** highest

**R-ONE-237 | THREE-152 Infinite size comparison by a short polynomial check**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM under THREE-151. Unclipped additions A_j increase in size at p≥3. For n≥7 and p,q≥4, d_n(q)/d_m(q)>A_n(p)/A_m(p), d=−A′. Cleared coefficients through j=23, geometric derivative estimates thereafter. Small-pair compositions to degree 80 cover n≤6. Positive denominator cross-products in tri/commute. At j≥24 error 100j(.4)^(j−1)<.01/j/(j+1), decreases relatively. Integrating derivative gaps gives bounds 1+1.5h vs 1+2h. Chaining uses exp(1.5H)<1+2H for 0<H<1/3.  
**Artifacts:** REVIEW.tsv row 237, parent REPORT.md L2536–2562; RESULTS_INDEX.md L1267 (THREE peer root), REPORT.md THREE-152, switches.md, commute.py, commcert.py, commute.log, commcert.log, samcalc_v3_1.py. No control_outcome returned.  
**Priority:** high

**R-ONE-238 | THREE-153 Exact switching intervals**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM under THREE-151. For 105 pairs n≤17, exact sign at p=3 then 22 bisections if needed on [3,n+2]. (3,4) crosses in [13599357/4194304,106245/32768]. No control_outcome returned. tri/switch exact signs on 15 choose 2=105 pairs. 22 bisections leave interval width (n−1)/2^22, with uniqueness by 151.  
**Artifacts:** REVIEW.tsv row 238, parent REPORT.md L2564; RESULTS_INDEX.md L1273 (THREE peer root), REPORT.md THREE-153, switches.md, switch.py, switch.log, fluid.py, samcalc_v3_1.py, outbox.jsonl line 109.   
**Priority:** high

**R-ONE-239 | THREE-141a Nine exact correction tables**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-141 with 2–10 terminal binary groups only, one verified period from M=500 suffices for every M≥500. At ten the maximum excess over RM/Q is 1564/869 on 361 modulo 1738. No control_outcome returned. tri/residue_family 2 10 verifies induction start for each class. At ten, shift 103424/1738, maximal residual 1564/869 at M≡361.  
**Artifacts:** REVIEW.tsv row 239, parent REPORT.md L2390–2403; RESULTS_INDEX.md L1237 (THREE peer root), REPORT.md THREE-141 table, tail.md, residue_family.py, residue_family.log, wide.py, coupled.cpp, coupled, compact.cpp, slopeprice.py, suffix.py.   
**Priority:** high

**R-ONE-240 | THREE-144a Equal test and reordered ending witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM under THREE-143. At b=3 with eight terminal tests (4,6) vs (2,7,2) reverse at 2,6. At b=2 (6,3) vs (3,6) reverse at 3 and (6,5) vs (14,2) at 2,9. Finite versions in priceop.log through r=24 with each wide count 3^30. No control_outcome returned. tri/priceop. (4,6) costs 3+5 tests, (2,7,2) costs 1+6+1. Equal transcript products for (6,3) permutation remove highest term and permit one reversal at b=2.  
**Artifacts:** REVIEW.tsv row 240, parent REPORT.md L2445–2457; RESULTS_INDEX.md L1243 (THREE peer root), REPORT.md THREE-144, tail.md, priceop.py, priceop.log, tailprices.py, periodic.py, finite.py, batches.py, samcalc_v3_1.py.   
**Priority:** high

**R-ONE-241 | THREE-144b Small suffix inventory**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. Ordered transcript products ≤32 through b=4 and ≤48 through b=5 gave 135 and 280 suffix profiles. Reversal scans through r=60 grouped by permutation, transcript count, test cost and unrestricted pairs. Permuting (6,8) flips preference twice at b=4. Empty classes concern these finite scans only. No control_outcome returned. Finite product limits 32 and 48 and s≤59 restrict survey. Variation bound in 144 applies beyond scan.  
**Artifacts:** REVIEW.tsv row 241, parent REPORT.md L2457; RESULTS_INDEX.md L1579 (THREE peer root), REPORT.md THREE-144 survey, tail.md, tailprices.py, extendprice.py, multicross.py, periodic.py, finite.py, batches.py, prices32.log, prices32survey.log, prices48.log, prices48.err, multi32.log, multi48.log.   
**Priority:** medium

**R-ONE-242 | THREE-152a Rate test started too early**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local stronger coefficient test at p=3+x had negative rate coefficients for 3→4,3→5,5→6,7→8. Shifted checks at 1/2,3/4,1,2,3. Starting at 4 and bypassing 3→4 suffices for (34). Starting rate comparison at p=3 fails coefficient positivity. 149 only requires p≥4 when n≥7 active. 3→5 avoids 3→4. See tri/commute.  
**Artifacts:** REVIEW.tsv row 242, parent REPORT.md L2542–2547; RESULTS_INDEX.md L1585 (THREE peer root), REPORT.md THREE-152, switches.md, commute.py, commcert.py, commute.log, commcert.log, samcalc_v3_1.py.   
**Priority:** medium

**R-ONE-243 | THREE-153a Initial floating order survey**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, 703 pairs 3≤m<n≤40 and 3000 samples at spacing 1/20 from p=3. Ignoring absolute differences below 10^−12, no second sign switch observed. No control_outcome returned. 703 pairs on float grid used for candidate crossings only. Exact bisection 153 follows 151.  
**Artifacts:** REVIEW.tsv row 243, parent REPORT.md L2564; RESULTS_INDEX.md L1795 (THREE peer root), REPORT.md THREE-153, switches.md, place.py, place.log.   
**Priority:** low

**R-ONE-244 | THREE-153b Slope survey derivative correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local auxiliary derivative of t/(1+t)² omitted factor (1−t)/(1+t), corrected separately for sizes 3–13 at eight t values. The exact signs in THREE-152 use polynomial derivatives directly. d[t/(1+t)²]/dt=(1−t)/(1+t)^3 by quotient rule. Independent rational derivative in 152 unaffected.  
**Artifacts:** REVIEW.tsv row 244, parent REPORT.md L2564; RESULTS_INDEX.md L1801 (THREE peer root), REPORT.md THREE-153, switches.md, ratio.py, ratio.log, ratio_corrected.py, ratio_corrected.log, commute.py, commcert.py, commute.log, commcert.log.   
**Priority:** low

**R-ONE-245 | FOUR-31 Signed layer reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition for FOUR-29 construction for powers d from 3 through n/3. Lift normalized square roots in shifted quotients to 3-adic precision L>4n/m, recover differences of residue means and telescope. Shifted modulus reduces to u^N mod 3. After extracting u^r root has unit constant so square valuation exactly 2r and 2a invertible for triangular lift. L>4n/m separates all centered differences. Child minus parent means telescope. ring/ladder.  
**Artifacts:** REVIEW.tsv row 245, parent REPORT.md L342–351; RESULTS_INDEX.md L139 (FOUR peer root), REPORT.md FOUR-31, ladder.py, ladder.txt, prime.py, robust.py, scan.py, samcalc_v3_1.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-246 | FOUR-32 Layer trials and insufficient pins**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition. 124 recoveries n=9,27,81. n=9 with X1 alone fails, extra zero at 2,3,6 or 8 works. No control_outcome returned for local checks. Cost table only through 3^14. 64+3×20=124 decodes by ring/ladder. ring/pins exhausts positions, separating individual pins from successful pairs. 81−10−1=70 payload bits.  
**Artifacts:** REVIEW.tsv row 246, parent REPORT.md L352–355; RESULTS_INDEX.md L1237 (FOUR peer root), REPORT.md FOUR-32, ladder.py, ladder.txt, pins.py, pins.txt, two.py, prime.py, robust.py, scan.py.   
**Priority:** high

**R-ONE-247 | FOUR-33 All even lengths attain asymptotic half rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. FOUR-29 interleaving for arbitrary n≥3. With D largest divisor ≤√n, τ divisor count and ω distinct prime count, at most 1+ceil(Dτ/2)+Dτ2^ω zeros suffice by sign tests and consecutive pins. Two-marker capacity divided by 2n tends to 1/2. Primitive order sign follows irreducibility. Product of prime-step differences vanishes on each proper order and positive anchor survives subset test. Remaining L frequencies uniquely interpolated from consecutive reflected pins by Vandermonde. Dτ2^ω=n^(1/2+o(1)) or smaller.  
**Artifacts:** REVIEW.tsv row 247, parent REPORT.md L356–371; RESULTS_INDEX.md L145 (FOUR peer root), REPORT.md FOUR-33, universal.py, universal.txt, mixed.py, pins.py, two.py, outbox.jsonl lines 20 and 22. No control_outcome returned.  
**Priority:** highest

**R-ONE-248 | FOUR-34 Matching scale and mixed checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM in FOUR-33 layout. At least max(1,floor(D/2)) zeros needed. All payloads on constructed layouts n=3…18 checked. Larger counts through n=2310 are constructions only. No control_outcome returned. If class 1 is not frozen, full-fiber alternatives on reflected pair collide unless blocked. Even m has m/2 pairs incl anchors, odd m one fixed residue. For m=D full class costs ≥D. ring/universal exhausts small widths.  
**Artifacts:** REVIEW.tsv row 248, parent REPORT.md L372–377; RESULTS_INDEX.md L1243 (FOUR peer root), REPORT.md FOUR-34, universal.py, universal.txt, mixed.py, pins.py, two.py.   
**Priority:** high

**R-ONE-249 | FOUR-35 Exact two-prime zero count**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM in FOUR-33 layout with n=pq distinct primes p<q. Minimum frozen even zeros 1+min(p,(q−1)/2) via a mixed Fourier sign and additive bounded arrays. Primitive-free array is row plus column. Evaluate at self-reflected q column to separate integral antisymmetric pieces. Two nonzero pieces give magnitude two somewhere. Pins kill U on either axis and exclude V=1 on anchor line except p=2,q=3 where V fills support. Lower bound adds middle or column-zero pin separately.  
**Artifacts:** REVIEW.tsv row 249, parent REPORT.md L378–393; RESULTS_INDEX.md L151 (FOUR peer root), REPORT.md FOUR-35, mixed.py, mixed.txt, pins.py, two.py, outbox.jsonl lines 21–22. No control_outcome returned.  
**Priority:** highest

**R-ONE-250 | FOUR-36 Two-prime lower-budget controls**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under FOUR-35. Proposed placements and all smaller budgets checked at n=6,10,14,15. Other examples through n=77 are construction counts. No control_outcome returned for local checks. ring/mixed checks budgets for four lengths and constructions separately. At 77=7×11 need 1+5 zeros so 70 bits after anchor.  
**Artifacts:** REVIEW.tsv row 250, parent REPORT.md L394–396; RESULTS_INDEX.md L1249 (FOUR peer root), REPORT.md FOUR-36, mixed.py, mixed.txt, pins.py, two.py.   
**Priority:** high

**R-ONE-251 | FOUR-37 Cube step sign correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. Earlier all-negative suggestion at m=6 gives subset sum −3−2≡1 with positive coefficient, canceling the anchor. FOUR-33 chooses step signs to prevent this. Mathematical control, no control_outcome returned. At six both negative steps sum −5≡1, positive coefficient cancels zero after reflection. Use +2 instead since 2≠1 mod3.  
**Artifacts:** REVIEW.tsv row 251, parent REPORT.md L397; RESULTS_INDEX.md L2377 (FOUR peer root), REPORT.md FOUR-33, universal.py, outbox.jsonl lines 20 and 22.   
**Priority:** medium

**R-ONE-252 | FOUR-38 Exact all-length decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** For valid FOUR-33 profiles at n≥3, SAMcalc plus python-flint. Factor the characteristic polynomial of multiplication by cz+t, t²=B, c=nm at order m. Orient and combine roots, then fill L pinned coefficients by triangular solve. In split algebra characteristic roots cζ±A(ζ) separate since c=nm gives center spacing ≥4n, radii ≤n. Each orbit has φ(m) values. One factor vanishes at just one branch, so w invertible. CRT residual product has nonzero constant allowing coefficient substitution even at L=0. ring/spectrum.  
**Artifacts:** REVIEW.tsv row 252, parent REPORT.md L399–413; RESULTS_INDEX.md L157 (FOUR peer root), REPORT.md FOUR-38, spectrum.py, spectrum.txt, universal.py, ladder.py, prime.py, scan.py, robust.py, mixed.py, pins.py, two.py, outbox.jsonl line 23. No control_outcome returned.  
**Priority:** highest

**R-ONE-253 | FOUR-39 General inversion trials**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-38 recovered 63 payloads over 21 selected half-lengths n=3…105. Unit scale sometimes required fallback to nm. Local checks only, no control_outcome returned. 21×3 cases via ring/spectrum, separated-center fallback checked by square. 105 row gives 72 writable bits.  
**Artifacts:** REVIEW.tsv row 253, parent REPORT.md L414–417; RESULTS_INDEX.md L1255 (FOUR peer root), REPORT.md FOUR-39, spectrum.py, spectrum.txt, universal.py, ladder.py, prime.py, scan.py, robust.py, mixed.py, pins.py, two.py.   
**Priority:** high

**R-ONE-254 | FOUR-40 Complete compatible lists**  
**Status:** Unconditional  
**Summary & key equation(s):** For valid interleaved data X0=1,X1=0, any extra zeros, fixed odd track. At most 2^(τ(n)−2) compatible words. Exact lists matched all payloads at n=3…12 plus 20 two-prime trials. Local check, no control_outcome returned. Each primitive layer sign commutes with reflection. Zero mean and binary filter enforce original track. Global sign swaps anchored value so at most 2^(τ−2) survive. ring/fiber enumerates all profiles through 12 independently.  
**Artifacts:** REVIEW.tsv row 254, parent REPORT.md L418–423; RESULTS_INDEX.md L163 (FOUR peer root), REPORT.md FOUR-40, fiber.py, fiber.txt, spectrum.py, mixed.py, universal.py, ladder.py, prime.py, scan.py, robust.py, pins.py, two.py, outbox.jsonl line 23.   
**Priority:** highest

**R-ONE-255 | FOUR-51 Dyadic simultaneous missing orders**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-50 highest unprotected m=2h with 1 mod m frozen and t=n/m gives bound L=2t+m/4−2. Add min(t−1,m/8−1) for m≥16, strengthened to min(t,m/8) for m≥32,t≥4. Missing-order exchanges cancel cross terms by complementary frequency support. Two free child pairs with opposite signs cancel parent sum. At missing m and k alternate +−+− across four descendants leaving only k below m. Extra block required for m≥32,t≥4. Middle ratios 4,8,16 add m/8,t,t respectively. Small cases checked against 52. All-protected supplement in CONNECTIONS.md R-ONE-391 and ring/protected.  
**Artifacts:** REVIEW.tsv row 255, parent REPORT.md L494–522; RESULTS_INDEX.md L211 (FOUR peer root), REPORT.md FOUR-51, dyad.py, dyad.txt, outbox.jsonl line 28. No control_outcome returned.  
**Priority:** highest

**R-ONE-256 | FOUR-52 Dyadic collision decision**  
**Status:** Unconditional  
**Summary & key equation(s):** For any FOUR-50 pin set, assigning each dyadic frequency order to one of two vanishing arrays and merging permitted child sums decides injectivity. Restricted n=16,m=16 candidate loop found no improvement. No control_outcome returned. Equal symmetric sums permit disjoint ternary U,V at each leaf. Dyadic projection vanishes iff folded children equal. Odd partners by reflection. Retain nonzero U flag separately from assignment mask zero. ring/dyad.  
**Artifacts:** REVIEW.tsv row 256, parent REPORT.md L523–539; RESULTS_INDEX.md L1267 (FOUR peer root), REPORT.md FOUR-52, dyad.py, dyad.txt.   
**Priority:** high

**R-ONE-257 | FOUR-53 Collision-test validation**  
**Status:** Unconditional  
**Summary & key equation(s):** Local direct mismatch checks agree with tree collision decisions through optimal pin budgets n=4,8,16. Eight optimal placements at sixteen out of 364 four-pin trials. No control_outcome returned. ring/dyadcheck compares direct signatures. n=16 choose 3 extra pins from 14 gives 364 layouts, lower budgets 1+14+91=106. Eight succeed.  
**Artifacts:** REVIEW.tsv row 257, parent REPORT.md L540–543; RESULTS_INDEX.md L1273 (FOUR peer root), REPORT.md FOUR-53, dyadcheck.py, dyadcheck.txt, dyad.py, pins.py, two.py.   
**Priority:** high

**R-ONE-258 | FOUR-54 Odd prime-power placement law**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-29 interleaving for n=p^a with prime p≥5 and a≥2, d=p^floor(a/2) yields minimum n/(pd)+(n/d−1)/(p−1)+(d−3)/2 frozen even zeros. c(pd)−c(d) changes sign at d²/n=2(2p−1)/(p²(p−1)), between p^−2 and p^−1. Missing-order self parent needs (p−1)/2 and each ordinary pair p−1. For t≤h worst p=h=5 gives equality, t≥ph pays c(m).  
**Artifacts:** REVIEW.tsv row 258, parent REPORT.md L544–561; RESULTS_INDEX.md L217 (FOUR peer root), REPORT.md FOUR-54, odd.py, odd.txt, ladder.py, outbox.jsonl line 29. No control_outcome returned.  
**Priority:** highest

**R-ONE-259 | FOUR-55 Odd-prime layer decoding**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition under FOUR-54. All 21 trials at n=25,49,125 decoded, including 112 independent bits at n=125. Local comparisons only, no control_outcome returned. Shifted cyclotomic mod p equals u^((p−1)h) by Frobenius. Nonzero root derivative invertible at odd p. ring/odd replays 3×7 cases.  
**Artifacts:** REVIEW.tsv row 259, parent REPORT.md L562–565; RESULTS_INDEX.md L1279 (FOUR peer root), REPORT.md FOUR-55, odd.py, odd.txt, ladder.py, prime.py, robust.py, scan.py, samcalc_v3_1.py.   
**Priority:** high

**R-ONE-260 | FOUR-56 Contiguous strip on every ring**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition, q≥12 binary ring with markers 0,a=floor(q/3), free sites a+1…q−a−1 and remaining zeros. Reflected sum and ordinary square recover all q−2a−1 bits. Smaller a gives reflection collisions. All 3528 payloads at q=12…29 recovered. No control_outcome returned. At residual two overlapping lag C_(a+1) parity gives X1, quotient gives penultimate. Then ordinary square has unit constant and known sign, so linear coefficient recursion. For wider strips reflection swaps distinct extra sites. ring/strip.  
**Artifacts:** REVIEW.tsv row 260, parent REPORT.md L566–583; RESULTS_INDEX.md L223 (FOUR peer root), REPORT.md FOUR-56, strip.py, strip.txt, robust.py, scan.py, samcalc_v3_1.py, outbox.jsonl lines 31–32.   
**Priority:** highest

**R-ONE-261 | FOUR-57 Five-class readout**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. On 5n cells n≥2, marker zero and tracks at ±(1+5j) with X0=1,Y0=0 produce S=X+Y and XY. Prime n supports 2n−2 bits. Extra zeros of order at most n^(1/2+o(1)) suffice for general n. Classes ±1 give sum, ±2 give cyclic product, same-class power follows from |A²|. At prime n opposite signs force A+A′ constant two hence identical. Composite cube pins and L consecutive sites use 33 including free mean.  
**Artifacts:** REVIEW.tsv row 261, parent REPORT.md L584–589; RESULTS_INDEX.md L229 (FOUR peer root), REPORT.md FOUR-57, fifth.py, fifthlift.txt, strip.py, odd.py, ladder.py, prime.py, robust.py, scan.py, outbox.jsonl line 30. No control_outcome returned.  
**Priority:** highest

**R-ONE-262 | FOUR-58 Sharp five-class overhead at prime powers**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-57 at odd n=p^a, a≥2, minimize n/(pd)+(n/d−1)/(p−1)+d−1 over powers p≤d≤n/p except n=27 minimum eight. At powers of two apply FOUR-50 at 2n. Two untouched siblings permit sign reversal at missing order. Sole shortage p=3,t=h removed for h≥9 by filling one site per h/3 class multiple. At 27 V folded positive on anchor parent and zero on any active alternate parent forces V order three, so U parent sums zero. Dyadic doubling identifies mean with order two.  
**Artifacts:** REVIEW.tsv row 262, parent REPORT.md L590–609; RESULTS_INDEX.md L235 (FOUR peer root), REPORT.md FOUR-58, fifth.py, fifthlift.txt, odd.py, dyad.py, dyad.txt, outbox.jsonl line 32. No control_outcome returned.  
**Priority:** highest

**R-ONE-263 | FOUR-59 Five-class sign demonstrations**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition under FOUR-57. Initial small-prime search replaced by exact layer sign choices. All 322 final trials decoded, including both n=27 layouts. No control_outcome returned for local checks. ring/fifth vs fifthlift.txt. 4²+4⁴+5×10=322 trials. n=27 leaves 54−8−1=45 bits. Original enumeration replaced.  
**Artifacts:** REVIEW.tsv row 263, parent REPORT.md L610–613; RESULTS_INDEX.md L1285 (FOUR peer root), REPORT.md FOUR-59, fifth.py, fifth.txt, fifthlift.txt, strip.py, odd.py, ladder.py, prime.py, scan.py, robust.py, samcalc_v3_1.py.   
**Priority:** high

**R-ONE-264 | FOUR-60 Exact symmetry test above half density**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary cyclic records with fixed ones M, fixed zeros Z and >q/2 free sites. No rotation, reflection or complement aliases exactly under the four sum and difference covers of REPORT.md. No clash gives admissible pair. Free overlap moved by transform permits toggling one bit. Ordinary reflection with no movable overlap must have free fixed points and no pinned pair by counting, so complemented reflection then witnesses ambiguity.  
**Artifacts:** REVIEW.tsv row 264, parent REPORT.md L614–621; RESULTS_INDEX.md L241 (FOUR peer root), REPORT.md FOUR-60, dense.py, dense.txt, three.cpp, verified3.txt, outbox.jsonl lines 33–34. No control_outcome returned.  
**Priority:** highest

**R-ONE-265 | FOUR-81 Working 41-bit code**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition. Combining two sum codes on 64 cells gives 2845391960064 guaranteed indices. All 2704 eligible tags improved. 24 actual round trips passed. No control_outcome returned. ring/wider and joined combine disjoint tag offsets. 2^41≤2845391960064<2^42. Full profile round trips sampled separately from address count.  
**Artifacts:** REVIEW.tsv row 265, parent REPORT.md L782–787; RESULTS_INDEX.md L313 (FOUR peer root), REPORT.md FOUR-81, joined.py, joined.txt, wider.py, wider.txt, skip.py, mod8.py, channel.py, scan.py, samcalc_v3_1.py.   
**Priority:** highest

**R-ONE-266 | FOUR-82 Higher rate at all multiples of four**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM, binary circular count MSE profile through half length q=4m. Achievable liminf bits per cell at least log₂(4+2√2)/4 by antipodal encoding with unit sum masks and mod 8 observations. Add H₂(β)+1−β+1+β/2 by 85. Maximizing derivative log₂((1−β)/β)−1/2 gives β=1/(1+√2). Divide by four physical cells per m.  
**Artifacts:** REVIEW.tsv row 266, parent REPORT.md L788–798; RESULTS_INDEX.md L319 (FOUR peer root), REPORT.md FOUR-66–69,76,82–85, scan.py, channel.py, mod8.py, mixedrank.py, mixedrank2.txt, outbox.jsonl line 44. No control_outcome returned.  
**Priority:** highest

**R-ONE-267 | FOUR-83 Symmetric projection lemma**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary cyclic ring of even length n=2m, unit z. In an even kernel flip group with both gcd labels fixed, its difference span E lies up to codimension three in each paired shift space vS₀ and (z+v)S₀. Generator constant one implies r consecutive values determine ideal vector. Reflection-centered even window may add one coordinate. Subtract kernel bound h/2+1 from m−1 and compare image upper (n−h)/2+1, gap ≤3.  
**Artifacts:** REVIEW.tsv row 267, parent REPORT.md L799–808; RESULTS_INDEX.md L1339 (FOUR peer root), REPORT.md FOUR-83, mixedrank.py, mixedrank2.txt, outbox.jsonl line 44. No control_outcome returned.  
**Priority:** high

**R-ONE-268 | FOUR-84 Crossing rank from variation**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-83 crossing rank ≥dim(E)/2−3 by complementary projections. For d-dimensional even flip kernel mean mod 8 list over uniform signs ≤2^(d/2+o(m)). Restrictions to complementary supports jointly inject E. Larger projected dimension ≥e/2 loses ≤3 by 83. Multiply affine consistency probability ≤2^(3−e/2) by ≤2^e flips and subexponential group count. Cauchy gives distinct outputs.  
**Artifacts:** REVIEW.tsv row 268, parent REPORT.md L809–814; RESULTS_INDEX.md L325 (FOUR peer root), REPORT.md FOUR-84, mod8.py, channel.py, mixedrank.py, mixedrank2.txt, outbox.jsonl line 44. No control_outcome returned.  
**Priority:** highest

**R-ONE-269 | FOUR-85 Entropy of unit masks**  
**Status:** Unconditional  
**Summary & key equation(s):** For m→∞ and β=√2−1, support confined to first m of 2m sites, 2^(mH₂(β)−o(m)) masks of weight (1−β)m+o(m) have unit complement and reciprocal gcd degree o(m). Inclusion-exclusion uses a contiguous free interval. Contiguous l bits uniform modulo degree ≤l. Larger degrees admit ≤1 setting. Inclusion-exclusion error ≤2^(b−l) below retained product ≥2^−b. Tilted reciprocal tail exponentially small since 1−β<1/√2. All-ones multiple preserves unit for even n.  
**Artifacts:** REVIEW.tsv row 269, parent REPORT.md L815–822; RESULTS_INDEX.md L1345 (FOUR peer root), REPORT.md FOUR-69,71,85, outbox.jsonl line 44. No control_outcome returned.  
**Priority:** high

**R-ONE-270 | FOUR-86 Mixed-length rank controls**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local enumeration of odd endpoint masks with unit complement at m=5,6,7,9,10,11,12 found consistent size-bound failures at 9 and 12. Rank minus e reached −4 at 11. Initial early-stop test omitted consistency, completed test checked augmented ranks. ring/mixedrank matches mixedrank2.txt and compares augmented ranks, not only homogeneous. m=9 and 12 consistent ranks 4,5 refute extending size rule. Grouped estimate 84 unaffected.  
**Artifacts:** REVIEW.tsv row 270, parent REPORT.md L823–828; RESULTS_INDEX.md L1351 (FOUR peer root), REPORT.md FOUR-86, mixedrank_v1.py, mixedrank.txt, mixedrank.py, mixedrank2.txt, mod8.py, channel.py.   
**Priority:** high

**R-ONE-271 | FOUR-87 Collision counts as addresses**  
**Status:** Unconditional  
**Summary & key equation(s):** Finite deterministic channel with readable branch bits, N prefix words and P ordered equal-output pairs. Child capacities ceil(N²/P) sum to at least parent. For fixed odd sum support and mod 8 lag output use 2^d poly(m) time per address with d the even flip dimension. P splits additively since colliding outputs share prefix. Cauchy on children gives capacity superadditivity after ceilings. Induct on left-first allocation, restricting leaf preimages to affine kernel of size 2^d.  
**Artifacts:** REVIEW.tsv row 271, parent REPORT.md L829–838; RESULTS_INDEX.md L331 (FOUR peer root), REPORT.md FOUR-87, branch.py, branch.txt, skip.py, mod8.py, channel.py, scan.py, outbox.jsonl line 45. No control_outcome returned.  
**Priority:** highest

**R-ONE-272 | FOUR-88 Integer refinement**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-87 for N>0, a=floor(P/N), capacity ceil(((2a+1)N−P)/(a(a+1))) preserves branching and dominates Cauchy by integer multiplicity. Sum integer inequality t²−(2a+1)t+a(a+1)≥0. Consecutive objective difference has sign P−(a+1)N. At integer quotient tie allowed. Fixed-a additivity gives same routing rule.  
**Artifacts:** REVIEW.tsv row 272, parent REPORT.md L839–846; RESULTS_INDEX.md L1357 (FOUR peer root), REPORT.md FOUR-88, discrete.py, discrete.txt, skip.py, mod8.py, channel.py, scan.py. No control_outcome returned.  
**Priority:** high

**R-ONE-273 | FOUR-89 Sum-track routing examples**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM with binary elimination. Fixed masks in REPORT table, Cauchy m=4,8,9,12,16,32 and integer first five. Three addresses each recovered from MSE. All addresses tested on residues through m=9 and 8 respectively. No control_outcome returned. ring/branch and discrete. At m=4 integer bound 14 meets exact, at m=8 2848<3144. Round trips cover assigned addresses at stated small sizes only.  
**Artifacts:** REVIEW.tsv row 273, parent REPORT.md L847–861; RESULTS_INDEX.md L1363 (FOUR peer root), REPORT.md FOUR-89, branch.py, branch.txt, discrete.py, discrete.txt, skip.py, mod8.py, channel.py, scan.py.   
**Priority:** high

**R-ONE-274 | FOUR-90 Anchored orientation**  
**Status:** Unconditional  
**Summary & key equation(s):** For every nonempty sum support, setting its first sign positive selects one orientation per global sign pair, preserving mod 4 rank. FOUR-88 applies for either weight parity. Global all-active flip in kernel has reference bit one, giving complement to reference-zero slice. Thus rank preserved for even weights too. Crossing parity comes from mod-four kernel only.  
**Artifacts:** REVIEW.tsv row 274, parent REPORT.md L862–865; RESULTS_INDEX.md L1369 (FOUR peer root), REPORT.md FOUR-90, anchored.py, fullroute.py, fullroute.txt, skip.py, mod8.py, channel.py, scan.py, outbox.jsonl line 46. No control_outcome returned.  
**Priority:** high

**R-ONE-275 | FOUR-141 Integrated candidate selection**  
**Status:** Unconditional  
**Summary & key equation(s):** Fixed even tracks, all odd words n=2,4,8 and eight each at 16,32. At q=32 k=4, b=8 pattern (7,0,e,u,3,v,3,3) with e,u,v weight two, 212 profiles and 216 messages. 1058 of 1272 guesses had no completion. All 216 transmitted words recovered. No control_outcome returned. ring/splitword halflist hybrid. Six weight-two choices cubed give 216, four doubletons and 208 singletons. 212×6−1058=214 nonempty guesses before filtering.  
**Artifacts:** REVIEW.tsv row 275, parent REPORT.md L1350–1355; RESULTS_INDEX.md L1525 (FOUR peer root), REPORT.md FOUR-141, splitword.py, splitword.txt, halflist.py, halflist.txt, hybrid.py, hybrid.txt, spectrum.py, universal.py, ladder.py, scan.py, outbox.jsonl line 67.   
**Priority:** high

**R-ONE-276 | FOUR-142 Binary unfolding bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd total integer word, power-of-two fold length n≥2. Bitwise extension via negacyclic correlation equations has ≤2^(floor(u/2)+1) branches at u active sites by self-orthogonal row quotient. D=2L−z makes digit increment 2^(t+1)v. Square term drops after division and mod two. Odd z gives self-orthogonal paired row space of codimension one inside a maximal one. Supported kernel dimension a gives radical ≥a−2 but ≤u−a.  
**Artifacts:** REVIEW.tsv row 276, parent REPORT.md L1356–1369; RESULTS_INDEX.md L469 (FOUR peer root), REPORT.md FOUR-142, unfold.py, unfold.txt, stair.py, stair.txt, outbox.jsonl lines 68–69. No control_outcome returned.  
**Priority:** highest

**R-ONE-277 | FOUR-143 Simultaneous short lists**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-140 construction, any fixed payload. Over uniform strip bits the maximum log list of all folded words with prescribed column sums has expectation O(q log log q/log q) since all counted orders lie in the same divisor set. Every fold charge is bounded by one nonnegative sum over orders not dividing b. Markov once on that sum works simultaneously for a fixed payload.  
**Artifacts:** REVIEW.tsv row 277, parent REPORT.md L1370–1375; RESULTS_INDEX.md L1531 (FOUR peer root), REPORT.md FOUR-138,140,143, outbox.jsonl lines 68–69. No control_outcome returned.  
**Priority:** high

**R-ONE-278 | FOUR-144 Rate one with one-eighth search exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-140 power-of-two layout, restrict payload columns to typical half-count pairs at K=1,2,4 and prune cumulative active sites. Rate tends to one with 2^(q/8+o(q)) time and polynomial space. Balanced column local indicators have pair covariance O(1/k), Chebyshev suffices for finitely many patterns. Tail K≥8 bounded by (1+log₂K)/(2K)≤1/4. Prune before branching. Uniform child probabilities give each surviving leaf mass ≥2^(−q/8−o(q)). DFS with capped lists.  
**Artifacts:** REVIEW.tsv row 278, parent REPORT.md L1376–1390; RESULTS_INDEX.md L475 (FOUR peer root), REPORT.md FOUR-138,140,142–144, unfold.py, unfold.txt, stair.py, stair.txt, scan.py (unpruned checks), outbox.jsonl lines 68–69. No control_outcome returned.  
**Priority:** highest

**R-ONE-279 | FOUR-145 Unfolding census**  
**Status:** Unconditional  
**Summary & key equation(s):** All odd-total length 2n words on 0…K at (n,K)=(2,1),(4,1),(8,1),(4,2),(4,4) matched direct grouping. All 216 FOUR-141 blank messages matched after two stages and layout filtering. No control_outcome returned. ring/unfold stair. Odd total at K=4 counts (5^8−1)/2. Unfiltered completions 203×4+9×8=884, compared as sets after layout filtering.  
**Artifacts:** REVIEW.tsv row 279, parent REPORT.md L1391–1396; RESULTS_INDEX.md L1537 (FOUR peer root), REPORT.md FOUR-145, unfold.py, unfold.txt, stair.py, stair.txt, scan.py.   
**Priority:** high

**R-ONE-280 | FOUR-146 Squared thinning bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary self-orthogonal code dimension d shortened to independent coordinates kept with probability at most p has expected dimension ≤p²d by two disjoint information sets. On N coordinates upper tail at t is ≤exp(−2t²/N). Projection off first information set injective because self-orthogonality tests against all first-set patterns. Shorten there, choose second information set on complement independently of remaining retention. Expected size p²d and one-coordinate Lipschitz.  
**Artifacts:** REVIEW.tsv row 280, parent REPORT.md L1397–1402; RESULTS_INDEX.md L1543 (FOUR peer root), REPORT.md FOUR-146, outbox.jsonl line 70. No control_outcome returned.  
**Priority:** high

**R-ONE-281 | FOUR-147 Typical one-sixth deficiency**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform odd binary mask a of power-of-two length N. Restricted paired shift deficiency δ=weight−rank exceeds (1/6+ε)N with probability ≤exp(−c_ε N) for each fixed ε>0 at large N. Recursive conditional bound 1/8 plus one quarter normalized folded deficiency. Small means at 4,8,16 are 3/2,2,293/128. Fold f uniform odd. Complete paired space by ones. Double and empty sets conditionally fair off odd sites. Rank ≥|D|−dep(D)+m/2−dep(E)−2. Each loss ≤δ(f)/4+slack by 146. Normalized recursion 1/8+x/4 has fixed point 1/6, finite depth for fixed ε.  
**Artifacts:** REVIEW.tsv row 281, parent REPORT.md L1403–1425; RESULTS_INDEX.md L481 (FOUR peer root), REPORT.md FOUR-147, shrink.py, shrink.txt, balance.py, mod8.py, outbox.jsonl line 70. No control_outcome returned.  
**Priority:** highest

**R-ONE-282 | FOUR-148 Typical charge across folds**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform odd binary word of power-of-two length q. At every single unfolding step true path charge ≤(20453/196608+ε)q except with exponentially small probability for fixed ε>0. Conditional thinning at K=1,2,4,8 and deterministic tail. Condition on parity to thin independently. Bound by half active count, or subtract rank using complementary thinning. If one conditional probability vanishes apply 147 to active mask, if one equals one use complementary version. ring/work gives worst K=4.  
**Artifacts:** REVIEW.tsv row 282, parent REPORT.md L1426–1457; RESULTS_INDEX.md L487 (FOUR peer root), REPORT.md FOUR-146–148, work.py, work.txt, outbox.jsonl line 71. No control_outcome returned.  
**Priority:** highest

**R-ONE-283 | FOUR-149 Faster rate-one family with shared advice**  
**Status:** Unconditional  
**Summary & key equation(s):** At large power-of-two q with FOUR-140 layout and extra translation header, for each fixed ε>0 there exists O(q²)-bit shared advice giving rate one and online time 2^((20453/196608+ε)q+o(q)) with polynomial space. Random advice succeeds with probability tending to one. Fixed input misses all q+1 independent shifts with probability <2^(−q−1), exponentially better as bad fraction vanishes. Union over 2^q words. Log header suffices, advice stored separately.  
**Artifacts:** REVIEW.tsv row 283, parent REPORT.md L1458–1471; RESULTS_INDEX.md L493 (FOUR peer root), REPORT.md FOUR-140,143,148–149, work.py, work.txt, loadtest.py, loadtest.txt, outbox.jsonl line 71. No control_outcome returned.  
**Priority:** highest

**R-ONE-284 | FOUR-150 Finite path charges**  
**Status:** Unconditional  
**Summary & key equation(s):** Local samples of 100 uniform odd words each at q=128,512,2048, seed 116. Largest observed charge at 2048 was 224 bits. No control_outcome returned. ring/loadtest and work. Seed 116 maximum 224 at q=2048 concerns true path only. Compare 20453×2048/196608≈213.05 before asymptotic slack.  
**Artifacts:** REVIEW.tsv row 284, parent REPORT.md L1472–1475; RESULTS_INDEX.md L2407 (FOUR peer root), REPORT.md FOUR-150, loadtest.py, loadtest.txt, balance.py, mod8.py, work.py, work.txt.   
**Priority:** medium

**R-ONE-285 | FOUR-161 Scalar trace at half width**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary paired equations on b even, k=2r dyadic rows, column parities e₀, variables at b/2 and one per nonfixed reflection pair. Nullity is the truncated u-order of a single trace λ in u²S for u=y+y⁻¹ and S=F₂[u]/u^r. Distinct t orders of u^j,t u^j give free basis. Mod u the appended solve recovers constants then t parts since opposite columns absent. Generator and a_j in tR imply product in uR, trace in u²S. Annihilator dimension is truncated order.  
**Artifacts:** REVIEW.tsv row 285, parent REPORT.md L1599–1610; RESULTS_INDEX.md L1591 (FOUR peer root), REPORT.md FOUR-161, index_more.py (index formatting only), critical.py, critical.txt, stagebounds.py, balance.py, outbox.jsonl line 76. No control_outcome returned.  
**Priority:** high

**R-ONE-286 | FOUR-162 Geometric rank defect**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary paired equations on b even, k=2r dyadic rows, column parities e₀, variables at b/2 and one per nonfixed reflection pair. Uniform even half column conditional on all others gives d=min(r,2+G), Pr(G≥i)=2^−i. Toggle rows 1 and 3 to exchange minimum and larger for k≥8. Minimum persists through folding. Perturbation u^l changes generator by u^l tR, hence indirect trace divisible by u^(l+2). Direct leading trace u^(l+1) gives triangular fair bits. y+y³=u y². Unique normalized solution reduces to smaller folds.  
**Artifacts:** REVIEW.tsv row 286, parent REPORT.md L1611–1614; RESULTS_INDEX.md L511 (FOUR peer root), REPORT.md FOUR-162, critical.py, critical.txt, stagebounds.py, balance.py, outbox.jsonl line 76. No control_outcome returned.  
**Priority:** highest

**R-ONE-287 | FOUR-163 Two pins remove two dimensions**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary paired equations on b even, k=2r dyadic rows, column parities e₀, variables at b/2 and one per nonfixed reflection pair. Fixing rows 0,2 of the half column reduces d by two at k≥4. At k=2 row zero removes one. Top power gives all ones. Next has adjacent pairs every four after even shift, separating 0 and 2. Higher corrections period two. k=2 only first survives.  
**Artifacts:** REVIEW.tsv row 287, parent REPORT.md L1615–1616; RESULTS_INDEX.md L1597 (FOUR peer root), REPORT.md FOUR-163, critical.py, critical.txt, stagebounds.py, balance.py, outbox.jsonl line 76. No control_outcome returned.  
**Priority:** high

**R-ONE-288 | FOUR-164 Conditional rank census**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary paired equations on b even, k=2r dyadic rows, column parities e₀, variables at b/2 and one per nonfixed reflection pair. For b=2,4,6,8 and k=2,4,8,16 exhaustive over that even column at one seeded background per pair. At k=16 exactly 16384/32768 had d=2. All pin and applicable toggle checks matched locally, no control_outcome returned. ring/critical. 2^15 backgrounds in half column at k=16. Truncating at eight pools last tail, so final two bins both 512.  
**Artifacts:** REVIEW.tsv row 288, parent REPORT.md L1617–1618; RESULTS_INDEX.md L2419 (FOUR peer root), REPORT.md FOUR-164, critical.py, critical.txt, stagebounds.py, balance.py, outbox.jsonl line 76.   
**Priority:** medium

**R-ONE-289 | FOUR-165 Half-width polynomial placement**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition and binary elimination for even b≥2, dyadic k≥8. Marker, even columns below b/2 and grouped half column with toggle give bk/2−O(log² k) bits at fixed b. Ten recoveries per six settings matched locally, no control_outcome returned. Even groups partition k/2 rows. Four singleton sites supply two ones, others balanced. First-half pins are sums of whole groups. O(log k) central choices each lose O(log k). ring/pinned.  
**Artifacts:** REVIEW.tsv row 289, parent REPORT.md L1619–1628; RESULTS_INDEX.md L1603 (FOUR peer root), REPORT.md FOUR-165, critical.py, critical.txt, stagebounds.py, balance.py, outbox.jsonl line 76; pinned.py, pinned.txt, paritycols.py, unfold.py, scan.py.   
**Priority:** high

**R-ONE-290 | FOUR-166 Four singleton groups**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initial k=8 weight assertion failed locally with one singleton adjustment. Filling two gives k/4 even-row ones. No control_outcome returned. At k=8 all four even rows singleton. One filled gives one instead of two. FOUR-165 fills both specified sites.  
**Artifacts:** REVIEW.tsv row 290, parent REPORT.md L1627–1628; RESULTS_INDEX.md L2653 (FOUR peer root), REPORT.md FOUR-166, critical.py, critical.txt, stagebounds.py, balance.py, outbox.jsonl line 76; pinned.py, pinned.txt, paritycols.py, unfold.py, scan.py, pinned_initial.py, pinned_initial.txt.   
**Priority:** low

**R-ONE-291 | FOUR-167 Odd tracks leave two completions**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary dyadic n≥4, X known, both track weights odd, exact overlaps. Integer sign alignment at lowest order forces W=YX* up to shifted reflection. First higher disagreement yields a half-integer change. Align order two. Fold to first differing d, isolating signed A projection with odd parent sum divided by two. Integrality excludes it. Reflection toggles even mass since W odd. See 170.  
**Artifacts:** REVIEW.tsv row 291, parent REPORT.md L1629–1634; RESULTS_INDEX.md L1609 (FOUR peer root), REPORT.md FOUR-167, oddpair.py, oddpair.txt, unfold.py, scan.py, outbox.jsonl lines 77–79. No control_outcome returned.  
**Priority:** high

**R-ONE-292 | FOUR-168 Linear quadratic reader**  
**Status:** Unconditional  
**Summary & key equation(s):** Same hypotheses as FOUR-167. In the binary cyclic ring ord(M)=1, so v(v+M)=0 has exactly four solutions. Weight and even-index parity of Y select a unique affine root. Derivative at one gives simple zero. One factor must have valuation ≥n−1. Translating by M exchanges factors, giving two complement pairs. n/2 even removes weight ties and preserves parity under complement.  
**Artifacts:** REVIEW.tsv row 292, parent REPORT.md L1635–1640; RESULTS_INDEX.md L517 (FOUR peer root), REPORT.md FOUR-168, oddpair.py, oddpair.txt, unfold.py, scan.py, outbox.jsonl lines 77–79. No control_outcome returned.  
**Priority:** highest

**R-ONE-293 | FOUR-169 Two parity bits for a single marker**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition at q=2n dyadic n≥4 with single odd-track marker. Even-track even-index parity one and odd-index parity zero give n−2 bits. Exhaustive n=4,8,16 and 20 seeded each at 32,64,128 matched locally. No control_outcome returned. Reflection 1−j still exchanges parities. Two checks determine bits 0,1, ensure odd weight ≤n−1 and lighter branch. ring/oddpair.  
**Artifacts:** REVIEW.tsv row 293, parent REPORT.md L1641–1646; RESULTS_INDEX.md L523 (FOUR peer root), REPORT.md FOUR-169, oddpair.py, oddpair.txt, unfold.py, scan.py, outbox.jsonl lines 77–79.   
**Priority:** highest

**R-ONE-294 | FOUR-170 Descending sign attempt corrected**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Integer derivation for FOUR-167. Lower order denominators grow, so the largest differing layer argument fails to isolate an odd numerator. Ascending folds correct this. No control_outcome returned. Scaling at highest disagreement leaves larger denominators below. FOUR-167 repairs via smallest disagreement after alignment.  
**Artifacts:** REVIEW.tsv row 294, parent REPORT.md L1633–1634; RESULTS_INDEX.md L2659 (FOUR peer root), REPORT.md FOUR-170, oddpair.py, oddpair.txt, unfold.py, scan.py, outbox.jsonl lines 77–79.   
**Priority:** low

**R-ONE-295 | FOUR-171 Quadratic kernel at any weight**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary dyadic n≥4, known odd X, arbitrary Y. Nullity min(s+1,n/2) for s=order of M at one. Local exhaustive W at n=4,8,16 and 500 each at 32,64,128 agreed. No control_outcome returned. For s<n/2 one factor must have valuation s and the other ≥n−s. Two disjoint translates. Otherwise both ≥n/2 exactly characterizes kernel. ring/rootlaw.  
**Artifacts:** REVIEW.tsv row 295, parent REPORT.md L1647–1660; RESULTS_INDEX.md L1615 (FOUR peer root), REPORT.md FOUR-171, rootlaw.py, rootlaw.txt, unfold.py, outbox.jsonl line 80.   
**Priority:** high

**R-ONE-296 | FOUR-172 Small mean dimension, exponential mean list**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-171 with uniform Y. Mean dimension 4(1−2^(−n/4)), mean binary list 3·2^(n/4)−2 before exact checks. Odd orders 1+2j give triangular basis for reflected pairs. Thus d/2 is geometric starting at one capped at m=n/4. Sum tail probabilities 2^(1−j) weighted by 2 or 3·4^(j−1).  
**Artifacts:** REVIEW.tsv row 296, parent REPORT.md L1655–1660; RESULTS_INDEX.md L1621 (FOUR peer root), REPORT.md FOUR-172, rootlaw.py, rootlaw.txt, unfold.py, outbox.jsonl line 80. No control_outcome returned.  
**Priority:** high

**R-ONE-297 | FOUR-173 Extra even-weight addresses**  
**Status:** Unconditional  
**Summary & key equation(s):** Single marker, dyadic half-length n≥8. Three population checks give s=3, and exact pair sums kill every nonzero periodic correction. Combined size 3·2^(n−3). All 396 SAM trials matched locally, no control_outcome returned. Folded M all ones at four implies valuation three. Period-four corrections cannot change any class because odd singleton count leaves a fixed bit in each. Orientation p₀ separates. ring/extra.  
**Artifacts:** REVIEW.tsv row 297, parent REPORT.md L1661–1670; RESULTS_INDEX.md L1627 (FOUR peer root), REPORT.md FOUR-173, rootlaw.py, rootlaw.txt, unfold.py, outbox.jsonl line 80, extra.py, extra.txt, oddpair.py, scan.py.   
**Priority:** high

**R-ONE-298 | FOUR-174 Offset swap corrected**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initial n=8 check used −1−i instead of 1−i and yielded multiple survivors locally. Corrected in FOUR-173. No control_outcome returned. Swapping tracks changes reflection by two. At n=8 class zero pairs with one, not three. Correct checks in 173.  
**Artifacts:** REVIEW.tsv row 298, parent REPORT.md L1669–1670; RESULTS_INDEX.md L2665 (FOUR peer root), REPORT.md FOUR-174, rootlaw.py, rootlaw.txt, unfold.py, outbox.jsonl line 80, extra.py, extra.txt, oddpair.py, scan.py, extra_initial.py.   
**Priority:** low

**R-ONE-299 | FOUR-175 Near-complete polynomial addressing**  
**Status:** Unconditional  
**Summary & key equation(s):** Single odd-track marker, unrestricted binary even track of dyadic length n≥4, exact SAM count MSE. Choose dyadic d near √n. Exclude all-singleton blocks and require an odd block. One linear solve and block ranking attain 2^(n−1)(1−2^−Ω(√n)) addresses. Exclude all-singleton blocks then subtract masks whose blocks all even. Remaining mask has s<d and each residue pinned. Orientation removes one free bit. Union bound gives exponentially small loss in √n.  
**Artifacts:** REVIEW.tsv row 299, parent REPORT.md L1671–1682; RESULTS_INDEX.md L529 (FOUR peer root), REPORT.md FOUR-175, almost.py, almost.txt, oddpair.py, unfold.py, scan.py, outbox.jsonl line 81. No control_outcome returned.  
**Priority:** highest

**R-ONE-300 | FOUR-176 Address trials**  
**Status:** Unconditional  
**Summary & key equation(s):** Single odd-track marker, unrestricted binary even track of dyadic length n≥4, exact SAM count MSE. All selected rank tests through 4096 and SAM recoveries through 128 matched locally. At n=4096 formula excludes about 2.33·10⁻¹⁰ of reflection budget. No control_outcome returned. ring/almost. d=64 at 4096 gives 32 blocks length 64, leading loss 2^−32 from all-even masks.  
**Artifacts:** REVIEW.tsv row 300, parent REPORT.md L1681–1682; RESULTS_INDEX.md L2425 (FOUR peer root), REPORT.md FOUR-176, almost.py, almost.txt, oddpair.py, unfold.py, scan.py, outbox.jsonl line 81.   
**Priority:** medium

**R-ONE-301 | FOUR-177 Sharp marker deficit exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** Single odd-track marker, unrestricted binary even track of dyadic length n≥4, exact SAM count MSE. Profile count 2^(n−1)−2^(n−(1+o(1))F) as n grows, F=min dyadic 2≤d≤n of 2n/d+(d/4)(1+log₂(n/d)). One occupied class pair costs 2L plus zero sums on d/2−1 classes by odd separation. Two cost 4L plus divisibility on ≥d/4−2 sibling pairs, matching scale at d/2. Evenness forces cost Ω(d), then central binomial forces competitive d=O(√(n/log n)). Orbit loss ≥1/4 of ambiguous words dominates fixed points.  
**Artifacts:** REVIEW.tsv row 301, parent REPORT.md L1683–1707; RESULTS_INDEX.md L535 (FOUR peer root), REPORT.md FOUR-177, almost.py, almost.txt, oddpair.py, unfold.py, scan.py, outbox.jsonl line 81, outbox.jsonl lines 82–83, optimum.py, optimum.txt. No control_outcome returned.  
**Priority:** highest

**R-ONE-302 | FOUR-178 Exact optimal marker bits**  
**Status:** Unconditional  
**Summary & key equation(s):** Single odd-track marker, unrestricted binary even track of dyadic length n≥4, exact SAM count MSE. Whole-bit optimum n−2 for n≥16 and n−1 for 4,8. Exhaustive local jump census at 4,8,16 gives 10,134,32390 profiles. No control_outcome returned. At d=8,L=4 lower probability ratio 2^8/(8·4^1.5)=4 then increasing. Subtract one fixed-point unit and divide by four, exceeding half. d=4 lower count suffices. ring/optimum checks transition.  
**Artifacts:** REVIEW.tsv row 302, parent REPORT.md L1708–1711; RESULTS_INDEX.md L541 (FOUR peer root), REPORT.md FOUR-178, almost.py, almost.txt, oddpair.py, unfold.py, scan.py, outbox.jsonl line 81, outbox.jsonl lines 82–83, optimum.py, optimum.txt.   
**Priority:** highest

**R-ONE-303 | FOUR-179 Three ones achieve fixed-track optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact binary sampling scan, dyadic n≥64, even track X=1+z+z³. Nonconstant classes mod 8, nonzero M parity at length eight and Y(11) nonzero mod 17 give at least 13/16 of all odd tracks with unique recovery. Hence n−1 bits. Missing order d forces even fold at eight for d≥16, linking signs. 11²=2 mod 17, X(11)=0 but reciprocal nonzero, excluding reflection. Remaining periodic difference killed by mixed classes. Failure sum ≤3/16 at n≥64.  
**Artifacts:** REVIEW.tsv row 303, parent REPORT.md L1712–1727; RESULTS_INDEX.md L547 (FOUR peer root), REPORT.md FOUR-179, asymmetric.py, asymmetric.txt, oddpair.py, unfold.py, scan.py, outbox.jsonl line 84. No control_outcome returned.  
**Priority:** highest

**R-ONE-304 | FOUR-180 Universal fixed-track ceiling**  
**Status:** Unconditional  
**Summary & key equation(s):** Dyadic n≥2, fixed binary X. For nonconstant X, choices X and z⁻¹X for the other track collide. Constant X admits shifts. Thus ≤n−1 whole bits. Shifted copy has same autocorrelation, W switches to shifted reciprocal so mixed sum invariant. Shift fixes only constant tracks, handled by moving singleton.  
**Artifacts:** REVIEW.tsv row 304, parent REPORT.md L1728–1731; RESULTS_INDEX.md L553 (FOUR peer root), REPORT.md FOUR-180, asymmetric.py, asymmetric.txt, oddpair.py, unfold.py, scan.py, outbox.jsonl line 84. No control_outcome returned.  
**Priority:** highest

**R-ONE-305 | FOUR-231 Binary attainability of lattice endpoint**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For five-free q=17k,k>1 binary attainability of FOUR-225 is open. Arithmetic weight conditions alone admit e.g. k=4 weights 25,9. At k=4,16×34=544 fits. But x=6.25 violates FOUR-233. Only first pattern after 232, also exclude k=3 by 239. No general realization follows.  
**Artifacts:** REVIEW.tsv row 305, parent REPORT.md L2189–2203; RESULTS_INDEX.md L2455 (FOUR peer root), REPORT.md FOUR-231, REPORT.md FOUR-230, REPORT.md FOUR-225–230, shortscan.py, shortscan.txt, relations.py, relations.txt, lowrelations.py, lowrelations.txt, minors.py, minors.txt, torsion.py, torsion.txt, short17.py, short17.txt, lift17.py, lift17.txt, outbox.jsonl lines 105–107, short17b.py, short17b.txt, weights17.py, weights17.txt, scan.py. No control_outcome returned.  
**Priority:** medium

**R-ONE-306 | FOUR-232 Second pattern excluded at all lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary 17k-ring second equality pattern in FOUR-225. Linear inequality over 1964 orbit profiles forces normalized lighter weight ≥26/9, impossible. Local exact checks passed, no control_outcome returned. ring/orbitcert covers complemented rotated profiles. Applying lower bound on X and upper on Y gives y≥26/9, above 8.5−√34. No independence of orbits needed.  
**Artifacts:** REVIEW.tsv row 306, parent REPORT.md L2204–2217; RESULTS_INDEX.md L673 (FOUR peer root), REPORT.md FOUR-232, REPORT.md FOUR-230, FOUR-232–236, hull17.py, hull17.txt, orbitcert.py, orbitcert.txt, outbox.jsonl lines 108–109.   
**Priority:** highest

**R-ONE-307 | FOUR-233 First pattern needs heavy weight**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary first equality pattern of FOUR-225, after global complementation to weights ≤17k/2. Heavier weight exceeds 6.4k. Exact integer checks with 48-trit SAMcalc bounds passed locally, no control_outcome returned. ring/orbitdual uses integer outward roots. Combine G₁ on heavy with G₂ on light, cancelling unknown t via D. sin t≤t gives uniform floors. At x=6.4 necessary y≥2.31651737252 exceeds 8.5−√38.41, increasing x only can help.  
**Artifacts:** REVIEW.tsv row 307, parent REPORT.md L2218–2234; RESULTS_INDEX.md L1765 (FOUR peer root), REPORT.md FOUR-233, REPORT.md FOUR-230, FOUR-232–236, hull17.py, hull17.txt, orbitcert.py, orbitcert.txt, outbox.jsonl lines 108–109, spectral17.py, spectral17.txt, orbitdual.py, orbitdual.txt.   
**Priority:** high

**R-ONE-308 | FOUR-234 Orbit-mixture searches**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Binary 17k profiles. Rational simplex lighter-weight first bound 16088/9025 insufficient. Floating spectral refinement at 6.4 led to FOUR-233. Artificial penalties at 5.5 are diagnostic, no control_outcome returned. First lower bound 16088/9025<2.31. Artificial penalty cannot certify exclusion. Rounded dual checked separately at 233.  
**Artifacts:** REVIEW.tsv row 308, parent REPORT.md L2235–2238; RESULTS_INDEX.md L2461 (FOUR peer root), REPORT.md FOUR-234, REPORT.md FOUR-230, FOUR-232–236, hull17.py, hull17.txt, orbitcert.py, orbitcert.txt, outbox.jsonl lines 108–109, spectral17.py, spectral17.txt, orbitdual.py, orbitdual.txt.   
**Priority:** medium

**R-ONE-309 | FOUR-235 Fourfold elimination**  
**Status:** Unconditional  
**Summary & key equation(s):** First pattern on 68 cells, weights 25 and 9. Rotated cosine pruning gives 98 candidates, 40 with nonnegative heavier overlaps, none with nonnegative spectrum. Local result, no control_outcome returned. Frequency two rotations at 68 give 34 phases, nearest ≤π/34. Sorted cosine prefix bounds all completions. ring/orbit4 enforces nonnegative entries before upper spectral tests. Independent exclusion via 233.  
**Artifacts:** REVIEW.tsv row 309, parent REPORT.md L2239–2240; RESULTS_INDEX.md L2467 (FOUR peer root), REPORT.md FOUR-235, REPORT.md FOUR-230, FOUR-232–236, hull17.py, hull17.txt, orbitcert.py, orbitcert.txt, outbox.jsonl lines 108–109, spectral17.py, spectral17.txt, orbitdual.py, orbitdual.txt, orbit4.py, orbit4.txt.   
**Priority:** medium

**R-ONE-310 | FOUR-236 Paired swap search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** First pattern k=4,7,8,9, fixed weights as in report. 100 by 35000 proposals per pair gave best costs 12,18,26,136. k=13 prefiltered. Local search only, no control_outcome returned. Positive swap costs establish no exact witness in those trials. At k=13,71×84 differs from 34×169, so skip was justified.  
**Artifacts:** REVIEW.tsv row 310, parent REPORT.md L2241–2242; RESULTS_INDEX.md L2695 (FOUR peer root), REPORT.md FOUR-236, REPORT.md FOUR-230, FOUR-232–236, hull17.py, hull17.txt, orbitcert.py, orbitcert.txt, outbox.jsonl lines 108–109, spectral17.py, spectral17.txt, orbitdual.py, orbitdual.txt, orbsearch.cpp, orbsearch.txt, orbsearch.   
**Priority:** low

**R-ONE-311 | FOUR-237 Near miss on 51 cells**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, binary overlap search for first pattern, (q,a,b) multiples 1,2,3 of (51,25,8). Local minima attained 2,14,32 in squared residual, no control_outcome returned. Zero weights at k=11 skipped. Residual two motivates exact enumeration 238–239. Multiples change constraints, so elimination at 51 alone does not settle 102 or 153.  
**Artifacts:** REVIEW.tsv row 311, parent REPORT.md L2243–2246; RESULTS_INDEX.md L2701 (FOUR peer root), REPORT.md FOUR-237, orb3.cpp, orb3, orb3.txt.   
**Priority:** low

**R-ONE-312 | FOUR-238 Only 23 heavy targets**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM cosine enclosures with C++ enumeration for 51 cells and first pattern weights 25,8. Relaxed second harmonic phase and nonnegative spectrum leave 206 light sets giving 23 distinct overlap targets. Coprime 2,51 permits π/51 phase. Looser angle keeps valid sets, upper cosines in nonnegative overlap sums cannot reject positive spectra. ring/orbit3.in → orbit3.count 41055 41055 206 23.  
**Artifacts:** REVIEW.tsv row 312, parent REPORT.md L2247–2250; RESULTS_INDEX.md L1771 (FOUR peer root), REPORT.md FOUR-238, orbit3.py, scan.py, orbit3.in, orbit3.cpp, orbit3, orbit3.txt, orbit3.count, outbox.jsonl line 110. No control_outcome returned.  
**Priority:** high

**R-ONE-313 | FOUR-239 No binary equality on 51 cells**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM run enumeration after FOUR-232,233,238. The 23 targets require four or five runs. All 30627950 lists with first run maximal fail locally, no control_outcome returned. Draft shifts changed to unsigned in retained rerun. 25−R(1) counts runs, longest first always possible. Positive compositions include ties. Unsigned cyclic overlap and lag-2,3 mask then all lags. ring/runs51.count sums to 30627950, runs51.txt empty. Other admissible weights 13,4 excluded by 233.  
**Artifacts:** REVIEW.tsv row 313, parent REPORT.md L2251–2264; RESULTS_INDEX.md L1777 (FOUR peer root), REPORT.md FOUR-239, orbit3.py, scan.py, orbit3.in, orbit3.cpp, orbit3, orbit3.txt, orbit3.count, outbox.jsonl line 110, runs51.cpp, runs51, runs51.count, runs51.txt.   
**Priority:** high

**R-ONE-314 | FOUR-240 Five-free robust reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition on binary rings q≥2, 5∤q. Under absolute scan errors <1/17 normalized estimate has weighted squared error <1.56 and pointwise error <.942. At most six nonfixed sites change among ≤463 eligible sites. Exact forward checks recover jumps. Worst δ at q=2 gives 16δ<.942 and 450δ²<1.56. Alternative integer costs ≥.25 and fixed sites cannot flip. 464×.058²>1.56. Rebuilt ring/ordered17.txt gives 205 using descending buckets with relaxed suffixes. Uniqueness uses 225 strict radius.  
**Artifacts:** REVIEW.tsv row 314, parent REPORT.md L2265–2280; RESULTS_INDEX.md L679 (FOUR peer root), REPORT.md FOUR-240, decode17.py, decode17.txt, allscan.py, robust.py, scan.py, list17.cpp, list17, list17.txt, ordered17.cpp, ordered17, ordered17.txt, outbox.jsonl line 111. No control_outcome returned.  
**Priority:** highest

**R-ONE-315 | FOUR-251 Energy-ten and two-fold checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Local exact tests on 91680 energy-ten patterns for odd five-free n=7..65, 264 seeded four- and six-distance cases and three large sparse cases including q=7⁵⁰+2 all passed. No control_outcome returned. ring/sparse23. 13767+77913=91680. Two folds preserve opposite halves and multiples-of-three zeros needed by 244. At 7^50+2 divisibility by three follows from 7≡1.  
**Artifacts:** REVIEW.tsv row 315, parent REPORT.md L2338–2345; RESULTS_INDEX.md L2491 (FOUR peer root), REPORT.md FOUR-251, sparse23.py, sparse23.txt, separator.py, separator_test.py, scan.py, allscan.py, outbox.jsonl line 114.   
**Priority:** medium

**R-ONE-316 | FOUR-252 One size for arbitrary amplitudes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition for nonzero reflection-symmetric zero-sum integer B with even fixed sites, length q≥2, support s, H=ΣB². Find a reading difference ≥max(2/25,2√H/61) in O(s² log q) trigonometric terms and O(s ceil√s) integer terms via normalized P² and 200 ceil√s multiples. P²/H mean one. Halve with error .0004/(1+ceil log₂ q) to lose <.001 total. 60/61+π²/800<√.999 and 2√6/61>.08. Energy four requires two opposite pairs, handled separately by 06.  
**Artifacts:** REVIEW.tsv row 316, parent REPORT.md L2346–2359; RESULTS_INDEX.md L685 (FOUR peer root), REPORT.md FOUR-252, anysize.py, anysize.txt, separator.py, separator_test.py, allscan.py, scan.py, outbox.jsonl line 115. No control_outcome returned.  
**Priority:** highest

**R-ONE-317 | FOUR-253 Amplitude scaling and distance checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-252 all 39200 ordinary lag pairs through length 100, seven zero-versus-one examples with amplitudes 1 and 3⁵⁰⁰, and 140 seeded six-distance cases passed locally. No control_outcome returned. ring/anysize compares integer squares. Common positive scaling cancels in P²/H and scales threshold, matching seven big-integer checks. 20027+19173=39200.  
**Artifacts:** REVIEW.tsv row 317, parent REPORT.md L2358–2359; RESULTS_INDEX.md L2497 (FOUR peer root), REPORT.md FOUR-253, anysize.py, anysize.txt, separator.py, separator_test.py, allscan.py, scan.py.   
**Priority:** medium

**R-ONE-318 | FOUR-254 Universal randomized size**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM scan, arbitrary q≥2 and jump difference with energy H. Uniform residue multiplied independently by p|q with probability 1/(p²+1) each gives expected squared MSE difference ≥H/900. At support s and H>0 probability at threshold a√H is ≥(1/900−a²)/(s/64−a²) for 0≤a<1/30. Σ squarefree k^−2=15/π². Conditioning on m and Jensen in 05 gives 900. Coprime factors permute uniform input. Split expectation at a²H using sH/64 ceiling.  
**Artifacts:** REVIEW.tsv row 318, parent REPORT.md L2360–2369; RESULTS_INDEX.md L691 (FOUR peer root), REPORT.md FOUR-254, REPORT.md FOUR-05, outbox.jsonl line 116. No control_outcome returned.  
**Priority:** highest

**R-ONE-319 | FOUR-255 Minimax sharpness**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM harmonic analysis on symmetric integer zero-sum arrays with even fixed entries. Any size law depending only on length has infimum expected squared MSE difference divided by nonzero jump energy ≤1/900 over lengths and lattice vectors. Smooth exponent boxes on prime rings attain the limit. Translate exponent box at fixed M, boundary fraction O_M(1/L). Even L kills DC, prime dilations are isometries except multiples giving zero. Euler product ζ(4)/ζ(2)=π²/15. Random dilation averages any fixed nonzero law.  
**Artifacts:** REVIEW.tsv row 319, parent REPORT.md L2370–2379; RESULTS_INDEX.md L697 (FOUR peer root), REPORT.md FOUR-255, REPORT.md FOUR-05, outbox.jsonl line 116, outbox.jsonl line 117. No control_outcome returned.  
**Priority:** highest

**R-ONE-320 | FOUR-256 Sharp uniform-size loss**  
**Status:** Unconditional  
**Summary & key equation(s):** Same jump lattice, nonzero input. Supremum across lengths of √H divided by uniform RMS of MSE difference equals 2π²ζ(3/2)/ζ(3), with or without zero. Independent prime valuation shells attain the limit. Preimage factor √k gives squarefree product ζ(3/2)/ζ(3). Independent CRT shells carry equal squared masses except terminal zero. Last occupied shell loses multiplier. Rational approximation before even scaling preserves ratio and fixed parity.  
**Artifacts:** REVIEW.tsv row 320, parent REPORT.md L2380–2391; RESULTS_INDEX.md L1825 (FOUR peer root), REPORT.md FOUR-256, REPORT.md FOUR-05, outbox.jsonl line 116, size_law.py, size_law.txt, outbox.jsonl line 117. No control_outcome returned.  
**Priority:** high

**R-ONE-321 | FOUR-257 Uniform sizes exceed loss 900**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM square roots plus exact rational shell control and SLC. For q=30⁵ rounded shell construction gives H/mean E²≈900.354. Last primes 5,7,11 first exceed 900 at n=5,4,3. FOUR_SIZE_LAW completed POSITIVE, no control_outcome returned. ring/size_law and FOUR_SIZE_LAW.json. Weight ratio between shells t²/p gives finite geometric factors. 900.354×(1−1/24300000)>900. Parent size_return.txt L70 POSITIVE for FOUR_SIZE_LAW. Independent 192-bit GEN5_LOG_EVALUATE ONE_NONZERO_SHELL on conditioned ratio via size_check.py and nonzero.submitted.json returned COMPLETED CERTIFIED_LOG_EVALUATION POSITIVE in ring/nonzero.full.json.  
**Artifacts:** REVIEW.tsv row 321, parent REPORT.md L2392–2395; RESULTS_INDEX.md L1831 (FOUR peer root), REPORT.md FOUR-257, size_law.py, size_law.txt, scan.py, FOUR_SIZE_LAW.json, FOUR_SIZE_LAW.submitted.json, FOUR_SIZE_LAW key in size_return.txt, outbox.jsonl line 117.   
**Priority:** high

**R-ONE-322 | FOUR-258 Binary minimax limit at all lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM systematic scan. On equal floor-half weight binary pairs with H>0 even restricting disagreements to any fixed positive fraction or less, best size-law worst expected E²/H tends to 1/900 through all q. This settles the binary question in FOUR-255. Use 259,260 before choosing law. Ratio of averages bounds minimum nonzero ratio since zero energy contributes neither. Send q large for fixed box and cutoff, then shrink errors. Lower bound 254 independent of pair or weight.  
**Artifacts:** REVIEW.tsv row 322, parent REPORT.md L2396–2443; RESULTS_INDEX.md L703 (FOUR peer root), REPORT.md FOUR-258, REPORT.md FOUR-254–256, FOUR-258–262, outbox.jsonl lines 118–120, binary_power.py, binary_power.txt, allscan.py, scan.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-323 | FOUR-259 Preimages remove the prime hypothesis**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM harmonic analysis. For a fixed smooth exponent box J, signs (−1)^Ω and retained uniform target t away from zero of order >2 max J, U_t(m)=Σ signs [jm=±t], zero on discards. Uniform RMS over targets of AU_t−U_t/30 is o(√(|J|/q)) as box bounds grow in stated order. For fixed m, order cutoff either kills all indicators or makes signed targets disjoint. Estimate translated differences separately on m and km. Subgroup size ≥q/D gives joint lower bound. Uniform tail ≤2b Σ_{k>M}k^−2 before prefactor.  
**Artifacts:** REVIEW.tsv row 323, parent REPORT.md L2404–2425; RESULTS_INDEX.md L709 (FOUR peer root), REPORT.md FOUR-259, REPORT.md FOUR-254–256, FOUR-258–262, outbox.jsonl lines 118–120, binary_power.py, binary_power.txt, allscan.py, scan.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-324 | FOUR-260 Binary sparse spectral approximation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM Fourier analysis. Fixed bounded reflected signed targets supported on boundedly many modes away from zero can be written as scaled binary jump power differences with pointwise error O(log q/q + indicator of support times √(log q/q)). Fixed weight and arbitrarily small fixed fractional disagreement allowed. Half coefficient at Nyquist compensates coincident cosines. Shared uniform thresholds give expected disagreement O(ηq). Hoeffding union bound includes DC, hence repair costs O(√(q log q)). Occupancy probability O(1/q) makes mean squared scaled error o(1/q).  
**Artifacts:** REVIEW.tsv row 324, parent REPORT.md L2426–2443; RESULTS_INDEX.md L715 (FOUR peer root), REPORT.md FOUR-260, REPORT.md FOUR-254–256, FOUR-258–262, outbox.jsonl lines 118–120, binary_power.py, binary_power.txt, allscan.py, scan.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-325 | FOUR-271 One-switch rounding**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM probability records in [1/4,3/4] summing to q/2 with variation O(m), 1≤m≤q. Independent one-switch blocks then weight repair give Fourier jump error fourth moment O(m²) at every frequency. Block switching masses telescope and constants nonnegative since variation ≤1/4. Centered fourth expansion leaves only pairs or quadruples. Count fourth moment O(q⁴/m²) yields jump repair fourth moment O(m²) by averaging run starts.  
**Artifacts:** REVIEW.tsv row 325, parent REPORT.md L2545–2552; RESULTS_INDEX.md L1843 (FOUR peer root), REPORT.md FOUR-271, REPORT.md FOUR-254, FOUR-258–260, FOUR-268–272, outbox.jsonl lines 123–124. No control_outcome returned.  
**Priority:** high

**R-ONE-326 | FOUR-272 High-size isolation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM all lengths under FOUR-268 with d=qW({±m}) and m/(√q(1+d)^6)→∞. Truncated inverse and FOUR-271 give equal-weight binary pairs with normalized efficiency tending to zero. Choose K between 1+d and (m/√q)^(1/6). Subgroup preimage multiplicity ≤k controls weighted inverse tail. A₀=c m/K³ keeps O(K²) modes in range. After 271 both scaled errors vanish since d=O(log q) and K⁶≪m/√q with little-o slack.  
**Artifacts:** REVIEW.tsv row 326, parent REPORT.md L2553–2568; RESULTS_INDEX.md L763 (FOUR peer root), REPORT.md FOUR-272, REPORT.md FOUR-254, FOUR-258–260, FOUR-268–272, outbox.jsonl lines 123–124. No control_outcome returned.  
**Priority:** highest

**R-ONE-327 | FOUR-273 Composite high-density gap**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM under FOUR-268 for composite lengths m/√q→∞ but m/(√q(1+d)^6) bounded, FOUR-272 alone did not settle collapse. Resolved by FOUR-285 and FOUR-289. Scope correction to L48 and index. 285,289 settle prefixes. For one missing size 274 refutes universal collapse. Intermediate classification open at 277.  
**Artifacts:** REVIEW.tsv row 327, parent REPORT.md L2553–2576,2600,2639–2646,2692–2697; RESULTS_INDEX.md L2515 (FOUR peer root), REPORT.md FOUR-273, REPORT.md FOUR-254, FOUR-258–260, FOUR-268–272, outbox.jsonl lines 123–124, REPORT.md FOUR-272 final paragraph. No control_outcome returned.  
**Priority:** medium

**R-ONE-328 | FOUR-274 Adjacent sizes with opposite efficiency**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM binary W design deleting zero and one reflected size. For m=L!, h=floor((log L)^.1), q=(m/h)², as L grows normalized worst efficiency tends to one deleting m and zero deleting m+1, both above √q by diverging factors. Resolves universality in FOUR-273. m/√q=h diverges. h²=O(log^.2 L)=o(D^(1/3)) so 277 protects m. Coprime neighbor satisfies 272 via 275. Both results concern conditioning W.  
**Artifacts:** REVIEW.tsv row 328, parent REPORT.md L2569–2576; RESULTS_INDEX.md L769 (FOUR peer root), REPORT.md FOUR-274, REPORT.md FOUR-268–272, FOUR-274–278, cliffs.py, cliffs.txt, scan.py, outbox.jsonl lines 125–126. No control_outcome returned.  
**Priority:** highest

**R-ONE-329 | FOUR-275 Submultiple density**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM design before reflection. qW(j)=∏_{p|q}(p²+p[p|j])/(p²+1). In FOUR-274 every m/k for 1≤k≤√L has density ≥c log L and m+1 has density ≤1. Local factor 1−1/(p²+1)+p[p|j]/(p²+1). CRT multiplies. k and 2k in factorial leave divisibility after dividing by k≥2. Squarefree harmonic sum ≥H_L/ζ(2).  
**Artifacts:** REVIEW.tsv row 329, parent REPORT.md L2578–2584; RESULTS_INDEX.md L1849 (FOUR peer root), REPORT.md FOUR-275, REPORT.md FOUR-268–272, FOUR-274–278, cliffs.py, cliffs.txt, scan.py, outbox.jsonl lines 125–126. No control_outcome returned.  
**Priority:** high

**R-ONE-330 | FOUR-276 Necessary amplitude for fixed loss**  
**Status:** Unconditional  
**Summary & key equation(s):** One erased reflected size with remaining readings F and 30√(W F²)≤(1−ε)√H for fixed ε>0, H>0 integer jump lattice. Erased amplitude z≥c_ε q and √H≤C_ε z/√q. Inverse norm on erased pair bounds ε√H by C z/√q. Truncate tail at fixed ε then entries from Z bounded by C_K z/q. Nonzero integers cannot lose ε/2 fraction in norm unless z=Ω(q).  
**Artifacts:** REVIEW.tsv row 330, parent REPORT.md L2585–2591; RESULTS_INDEX.md L1855 (FOUR peer root), REPORT.md FOUR-276, REPORT.md FOUR-268–272, FOUR-274–278, cliffs.py, cliffs.txt, scan.py, outbox.jsonl lines 125–126. No control_outcome returned.  
**Priority:** high

**R-ONE-331 | FOUR-277 Binary obstruction at high density**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-268 composite setting. If D→∞, m=o(q), m²/q=o(D^(1/3)), and every squarefree k≤D^(1/3) divides m with qW(m/k)≥D, then R→1 by Parseval on cell spectra. Classification between here and FOUR-272 remains open. Other inverse indices spaced ≥qk/m. Squarefree main terms sum Ω(Jz). Kept cost relative O(J^1.5/√D) small with J=cD^(1/3). Cell Parseval caps sum O(m²), contradicting 276. Matching upper limit by 258.  
**Artifacts:** REVIEW.tsv row 331, parent REPORT.md L2592–2601; RESULTS_INDEX.md L775 (FOUR peer root), REPORT.md FOUR-277, REPORT.md FOUR-268–272, FOUR-274–278, cliffs.py, cliffs.txt, scan.py, outbox.jsonl lines 125–126. No control_outcome returned.  
**Priority:** highest

**R-ONE-332 | FOUR-278 Direct density controls**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM sieve and balls with local rational probability update. All 20099 residues q=2..200 matched. At L=65536 and fixed h=2 density ratio 12.01123855..12.01123856. Local divisibility checks passed, no control_outcome returned. ring/cliffs checks 20100−1 residues and h=2 density ratio. Ratio cancels common denominator factors of 275. Growing h belongs to 274 only.  
**Artifacts:** REVIEW.tsv row 332, parent REPORT.md L2602–2605; RESULTS_INDEX.md L2521 (FOUR peer root), REPORT.md FOUR-278, REPORT.md FOUR-268–272, FOUR-274–278, cliffs.py, cliffs.txt, scan.py, outbox.jsonl lines 125–126.   
**Priority:** medium

**R-ONE-333 | FOUR-279 All erasure patterns on one ring**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM equal floor-half weight binary experiment. As width n grows there exist lengths q with all 2ⁿ masks in disjoint n-size windows near n√q. W conditioned off zero and any displayed deletions has normalized efficiency tending uniformly to one if all deleted sites are marked, zero otherwise. One unmarked deletion suffices by 272 and deleted mass o(1). For protected maximum z, 276 loses N, still Kz≥c n³q. Weighted kept term O(P²√(KN/D)z)=o(Kz). Cell budget O(n²q) impossible.  
**Artifacts:** REVIEW.tsv row 333, parent REPORT.md L2606–2634; RESULTS_INDEX.md L781 (FOUR peer root), REPORT.md FOUR-279, REPORT.md FOUR-272, FOUR-275–277, FOUR-279–284, mask_law.py, mask_law.txt, all_masks.py, all_masks.txt, scan.py, outbox.jsonl lines 127–128. No control_outcome returned.  
**Priority:** highest

**R-ONE-334 | FOUR-280 Disjoint placement with private multiples**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM CRT. Groups with n⁴2ⁿ core primes >n extended until ∏(1+1/p)>10P⁶(n2ⁿ)² for largest core prime P. Reserve prime >P. Product Q gives length Q⁴, each protected u has core lags u/p with density ≥P⁶(n2ⁿ)² and no other displayed multiple. Distinct mask starts separated by reserve prime. Off-group residues i−j or i+1 nonzero mod primes >n. Dividing by core prime loses ≤2 density factor. u/p≫Q+n ensures private multiples.  
**Artifacts:** REVIEW.tsv row 334, parent REPORT.md L2616–2626; RESULTS_INDEX.md L1861 (FOUR peer root), REPORT.md FOUR-280, REPORT.md FOUR-272, FOUR-275–277, FOUR-279–284, mask_law.py, mask_law.txt, all_masks.py, all_masks.txt, scan.py, outbox.jsonl lines 127–128. No control_outcome returned.  
**Priority:** high

**R-ONE-335 | FOUR-301 Priority rounding**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM probability. Joint unbiased bit rounding of a finite fractional vector, optional fixed integral sum. For ordered real linear tests with coefficients bounded by one, expected squared error at most 8i simultaneously at every rank i≥1. 290 covariance separation works since trace N forbids Rayleigh >8 on N/4 dimensions. With sum, N≥2 until done, N−floor(N/4)−1≥N/4. At release N<4i, remaining variance ≤N/4. Martingale orthogonality gives <8i even through bounded face limits.  
**Artifacts:** REVIEW.tsv row 335, parent REPORT.md L2841–2846; RESULTS_INDEX.md L841 (FOUR peer root), REPORT.md FOUR-301, REPORT.md FOUR-290, FOUR-301–304, rank_mix.py, rank_mix.txt, scan.py, outbox.jsonl lines 137–138. No control_outcome returned.  
**Priority:** highest

**R-ONE-336 | FOUR-302 Uniform noise by mixing repeat counts**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM binary periodic centered sums, prime repeat pool g|q, variation ≤V per period. Ideal free counts at least one from bounds with integer interval totals. Mix g with weights 1/(gZ), Z=Σ1/g. Priority cumulative rounding gives expected squared jump-power error ≤2048V²q(1+1/Z) at every frequency relative to chosen ideal. Cumulative count errors have zero endpoints. First difference cancels jump denominator. Two tests cost ≤8(4r−1), multiplier ≤8gV. Weighted sum over d primes cancels rank discount (1+Z)/d. At DC difference zero.  
**Artifacts:** REVIEW.tsv row 336, parent REPORT.md L2847–2860; RESULTS_INDEX.md L1903 (FOUR peer root), REPORT.md FOUR-302, REPORT.md FOUR-290, FOUR-301–304, rank_mix.py, rank_mix.txt, scan.py, outbox.jsonl lines 137–138. No control_outcome returned.  
**Priority:** high

**R-ONE-337 | FOUR-303 Exact rank cost comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM sieve and ternary enclosures with rational Bernoulli generating functions. For primes 3..223, worst multiplier with r=L is 32.23024… versus 1.08783… with priorities and worst tie rank. Local bound comparison only, no control_outcome returned. ring/rank_mix. CRT realizes any hit subset so sum d largest leave-one-out tails at each d. First row 47 primes, worst d=2. Bounds only.  
**Artifacts:** REVIEW.tsv row 337, parent REPORT.md L2861–2864; RESULTS_INDEX.md L2545 (FOUR peer root), REPORT.md FOUR-303, REPORT.md FOUR-290, FOUR-301–304, rank_mix.py, rank_mix.txt, scan.py, outbox.jsonl lines 137–138.   
**Priority:** medium

**R-ONE-338 | FOUR-304 Critical synthesis gap**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For arbitrary size law above C√q, extending FOUR-296 via FOUR-302 still requires suitable ideal spectra under phase permutations and control of high preimages. FOUR-333 uses a different synthesis for limiting curves. Ordering controls rounding variance, not phase response of ideal preimages. 333–337 use different synthesis, see also 325.  
**Artifacts:** REVIEW.tsv row 338, parent REPORT.md L2865–2866; RESULTS_INDEX.md L2551 (FOUR peer root), REPORT.md FOUR-304, REPORT.md FOUR-290, FOUR-301–304, rank_mix.py, rank_mix.txt, scan.py, outbox.jsonl lines 137–138. No control_outcome returned.  
**Priority:** medium

**R-ONE-339 | FOUR-305 Probability cap needed only at sparse exceptional sizes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM q primorial through Y, r=floor(C√q) for fixed sufficiently large C. Best R over laws above r capped per residue by (log q)/q only on FOUR-308 exceptional set has upper and lower limiting bounds of order C⁻⁴ as Y grows. Equal half-weight words. 287 low-band multiplier and integer ℓ¹≤squared ℓ² force ρ≳C^−2 by t≍C^−2. Upper uses 306–310. High costs O(C² log⁶ q/g)=o(1), 36 conditions leave ≥14 parameters. Even gaps preserve totals. Divide O(q) readings by Ω(C⁴q) energy after RMS rounding.  
**Artifacts:** REVIEW.tsv row 339, parent REPORT.md L2867–2872,2953–2964; RESULTS_INDEX.md L847 (FOUR peer root), REPORT.md FOUR-305, REPORT.md FOUR-297–302, FOUR-305–311, outbox.jsonl lines 137–141. No control_outcome returned.  
**Priority:** highest

**R-ONE-340 | FOUR-306 Product of repeat pools**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-305 choose one prime from each of 40 disjoint pools between Y^.50 and Y^.90 by reciprocal weights. Priority by product of hit counts gives O(q) expected squared power rounding error uniformly per frequency for bounded variation patterns as in FOUR-302 under unit permutation. Z_i→log(endpoint exponent ratio)>0. CRT product of hit counts has conditional expectation ≤∏(1+Z_i). Exactly ∏d_i choices contribute, cancelling Markov denominator. Phase permutation preserves internal first difference identity.  
**Artifacts:** REVIEW.tsv row 340, parent REPORT.md L2873–2886; RESULTS_INDEX.md L1909 (FOUR peer root), REPORT.md FOUR-306, REPORT.md FOUR-297–302, FOUR-305–311, outbox.jsonl lines 137–141. No control_outcome returned.  
**Priority:** high

**R-ONE-341 | FOUR-307 Prime phase shift bounds the tail**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-305–306 prime N near C√q/(gT) in stated interval and k cutoff q^.30 give o(q) pointwise expected squared leakage for truncated inverse tail, even on constant-probability conditioning. Each target sign and l admits at most one N per fixed k and argument. RMS tail triangle costs K^−1 times square root of O(g log q/√q), squared after q scaling gives q^.9 times polylogs. Positive probability conditioning harmless.  
**Artifacts:** REVIEW.tsv row 341, parent REPORT.md L2887–2898; RESULTS_INDEX.md L1915 (FOUR peer root), REPORT.md FOUR-307, REPORT.md FOUR-297–302, FOUR-305–311, outbox.jsonl lines 137–141. No control_outcome returned.  
**Priority:** high

**R-ONE-342 | FOUR-308 Outside the repeat support**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** First unrestricted proposal failed analytically, no control_outcome returned. For p|g the preimage (g/p)N lies outside writable multiples. Restrict inverse to gcd(k,g)=1. Remaining d supported on primes of g through q^.30 give q^(.5+o(1)) or fewer exceptional locations whose capped leakage is o(q). p|g permits unwritable preimage gN/p. Coprime inverse leaves only g-smooth dilations by divisor cancellation. At most polylog many per g through K. Cap multiplies squared norm by ≤log q, leaving O(Y^−1/2) relative to C⁴q. 313 uses added submultiples instead.  
**Artifacts:** REVIEW.tsv row 342, parent REPORT.md L2899–2912; RESULTS_INDEX.md L1921 (FOUR peer root), REPORT.md FOUR-308, REPORT.md FOUR-297–302, FOUR-305–311, outbox.jsonl lines 137–141.   
**Priority:** high

**R-ONE-343 | FOUR-309 Moving harmonic synthesis**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-305–308, six isolated intervals with three paired widths and unit phase permutation. For nontrivial alias kj=±l mod L, l≤50, E_N csc²(πNj/L)=O(k log q). Coefficient bounds given for phase counts. Five independent widths give pair masses O(L^−2), coprime event by finite CRT then summable tails. gcd(h,k)|l, N>K excludes zero grid. Reduced-grid reciprocal square mean O(k), prime thinning costs log q. Low β/α²=O(g/C²).  
**Artifacts:** REVIEW.tsv row 343, parent REPORT.md L2913–2934; RESULTS_INDEX.md L1927 (FOUR peer root), REPORT.md FOUR-309, REPORT.md FOUR-297–302, FOUR-305–311, outbox.jsonl lines 137–141. No control_outcome returned.  
**Priority:** high

**R-ONE-344 | FOUR-310 Random rotations and spare intervals**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-309, independent spare start and width with bounded joint counting density yield O(log² L) clipped inverse amplitude cost. Coprime pair rotation average for high waves O(log² L), low correction bounded with high probability subject to endpoint derivative constraints. Use joint triple bound at width edges. Radius bands and arc counts give O(t log(e/t)+1/L), integrate to L. Rotation grid averages of reciprocal and half-power are O(log L),O(1). Low square-root cost summable in |r|^−1.5. High cost uses βs≤π(|r|+dist).  
**Artifacts:** REVIEW.tsv row 344, parent REPORT.md L2935–2952; RESULTS_INDEX.md L1933 (FOUR peer root), REPORT.md FOUR-310, REPORT.md FOUR-297–302, FOUR-305–311, outbox.jsonl lines 137–141. No control_outcome returned.  
**Priority:** high

**R-ONE-345 | FOUR-321 Random singleton reciprocal bound**  
**Status:** Unconditional  
**Summary & key equation(s):** In FOUR-320 outside modes use cutoff min((ek)^4,q^.5). No clipping needed with probability 1−o(1). High k>q^.12 have expected coefficient sum O(Y⁶ g/q^.12), Y=log q. After 313 removes endpoint aliases, gcd(x,q)≤gT. Singleton arc integral loses log B. Union bound uses O(gK) per divisor at q^.5 and Σk/(ek)^4 with e or k growing otherwise. 315 large-k sum gains q^−.12 against Y⁶g.  
**Artifacts:** REVIEW.tsv row 345, parent REPORT.md L3055–3064; RESULTS_INDEX.md L1975 (FOUR peer root), REPORT.md FOUR-321, REPORT.md FOUR-306, FOUR-309–316, FOUR-318–324, odd_clear.py, odd_clear.txt, allscan.py, scan.py, outbox.jsonl line 145. No control_outcome returned.  
**Priority:** high

**R-ONE-346 | FOUR-322 Clearing with separated kernels**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-320–321 convolution with an odd kernel clears old forced sites with zero repeat-class totals and no real cross power. Normalized cost per wave O(1+min(H²N/L,HN/(Lα))) where α=|sin(πx/q)|. Cutoff constant per repeat class gives zero class sums off multiples. Subtract reflection for odd kernel. Separated translates leave only selected marker on forced region. Variation cost HN/L times min(H,1/α). High tail q^.04×q^−.12 beats polylogs.  
**Artifacts:** REVIEW.tsv row 346, parent REPORT.md L3065–3082; RESULTS_INDEX.md L1981 (FOUR peer root), REPORT.md FOUR-322, REPORT.md FOUR-306, FOUR-309–316, FOUR-318–324, odd_clear.py, odd_clear.txt, allscan.py, scan.py, outbox.jsonl line 145. No control_outcome returned.  
**Priority:** high

**R-ONE-347 | FOUR-323 Variable-capacity rounding**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd construction under FOUR-318–322. Cumulative rounding with g′≥g−3 available cells per free phase and one odd gap yields both records of weight (q−1)/2. Expected squared reading O(q) outside erased prefix. Removing two cells preserves parity, singleton fixes sole odd gap. Interior margin follows from g′≥g−3 and small scaling. Class redistribution preserves totals, outside cost O(H²+q)=O(q) in second moment by 316.  
**Artifacts:** REVIEW.tsv row 347, parent REPORT.md L3083–3086; RESULTS_INDEX.md L1987 (FOUR peer root), REPORT.md FOUR-323, REPORT.md FOUR-306, FOUR-309–316, FOUR-318–324, odd_clear.py, odd_clear.txt, allscan.py, scan.py, outbox.jsonl line 145. No control_outcome returned.  
**Priority:** high

**R-ONE-348 | FOUR-324 Exact odd marker tests**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM integer convolution at g,L,H=(5,501,3),(7,1003,5),(11,1501,7), each marker type separately. Local forced cancellation, zero class sums and odd cross-correlation all matched. No control_outcome returned. ring/odd_clear. Six nonzero forced tests use M_y*f so no division. Odd kernel turns autocorrelation into odd cross-correlation. Sharp cutoff tests exact clearing only.  
**Artifacts:** REVIEW.tsv row 348, parent REPORT.md L3087–3090; RESULTS_INDEX.md L2563 (FOUR peer root), REPORT.md FOUR-324, REPORT.md FOUR-306, FOUR-309–316, FOUR-318–324, odd_clear.py, odd_clear.txt, allscan.py, scan.py, outbox.jsonl line 145, outbox.jsonl line 146.   
**Priority:** medium

**R-ONE-349 | FOUR-325 Critical exponent on primes and prime powers**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM q→∞ with at least 50 integers coprime to q in [1,T] for fixed T. For r=floor(C√q), C sufficiently large fixed, optimal R over all remaining size laws for equal floor-half binary pairs has order C⁻⁴ with constants depending on T. Includes all prime powers. 287 lower. 326–330 give bounded ideal. Shifting cleared sites one phase step gains β. Groups 10–19 keep shifted probabilities feasible and cumulative errors dependent only on neighbors, hence Fourier variance O(qβ²). Response 4α²O(1/β+1/α) leaves O(q), versus Ω(C⁴q) energy.  
**Artifacts:** REVIEW.tsv row 349, parent REPORT.md L3091–3096,3162–3171; RESULTS_INDEX.md L871 (FOUR peer root), REPORT.md FOUR-325, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149. No control_outcome returned.  
**Priority:** highest

**R-ONE-350 | FOUR-326 Submultiple cancellation to growing cutoff**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-325 with D=lcm of units through √log q, m=Dnl as specified. Targets m/d at relative d⁻² for d|Dl remove all unit denominators b between 2 and √log q. At b≤q^.26 truncated spectrum has uniform RMS comparable to C²√q, expected squared forward tail o(q) per site. Local divisor sum at b=p^j equals 1[j≤v]−1[j−1≤v] for j≥1, v=v_p(Dl). Thus nontrivial survivors exceed √log q. Triangular primary map uniformly invertible. Prime hit probability q^(−.5+o(1)) gives q^(.98+o(1)) tail square.  
**Artifacts:** REVIEW.tsv row 350, parent REPORT.md L3097–3112; RESULTS_INDEX.md L1993 (FOUR peer root), REPORT.md FOUR-326, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149. No control_outcome returned.  
**Priority:** high

**R-ONE-351 | FOUR-327 Radical denominator**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-326 phase j and physical Nj frequencies at surviving aliases have rational centers of denominators b/gcd(b,l) and rad(b). Average reciprocal physical sine O(log²(2b)) over prime n. hq≡−l mod b implies gcd(h,b)=gcd(l,b). Multiplying by Dn leaves denominator rad b by survivor rule. Prime interval scale q^(.5−o(1)) vs b≤q^.26 permits Brun–Titchmarsh and harmonic sum.  
**Artifacts:** REVIEW.tsv row 351, parent REPORT.md L3113–3120; RESULTS_INDEX.md L1999 (FOUR peer root), REPORT.md FOUR-327, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149. No control_outcome returned.  
**Priority:** high

**R-ONE-352 | FOUR-328 Two marker pairs with short phase shifts**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-325–327 two independent pairs with prime lengths and prime phase shifts near q^.29. With α physical sine, larger response U obeys conditional E(1/U²)≤const·α² log⁸(2b). Two independent primes per pair sample reduced grids larger in interval scale than b. Perturbations o(1/b). Product of reciprocal means O(α log⁴(2b)), then U²≥R₁R₂. Primary displacement contributes O(q^.58/q).  
**Artifacts:** REVIEW.tsv row 352, parent REPORT.md L3121–3131; RESULTS_INDEX.md L2005 (FOUR peer root), REPORT.md FOUR-328, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149. No control_outcome returned.  
**Priority:** high

**R-ONE-353 | FOUR-329 Localized correction for high harmonics**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-325–328 odd convolution by full sum clears forced intervals. Averaged amplitude bound per surviving denominator O(C² log¹¹(2b)/b²), summing to o(1). Stronger start uniform by unit x. Union clipping costs Σb^−4+O(q^−.19 polylog q). Spare interval bound gains β to cancel phase denominator. Two U moments leave one α inverse, 327 raises log power nine to eleven. Tail summed beyond √log q vanishes.  
**Artifacts:** REVIEW.tsv row 353, parent REPORT.md L3132–3149; RESULTS_INDEX.md L2011 (FOUR peer root), REPORT.md FOUR-329, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149. No control_outcome returned.  
**Priority:** high

**R-ONE-354 | FOUR-330 Low-mode compatibility**  
**Status:** Unconditional  
**Summary & key equation(s):** Same setting. Thirty constraints and six gap means leave unit solution in dimension 50. Low rotation kernels bounded by O(log² q/q) on positive probability event. Marker contributions then o(1). Rotation denominator averaged against r^−2 gives O(log q/q), Markov supplies log² q/q. Marker count O(q^.29) harmless. Generic phase centers exclude finitely many linear incidences. h_a≪N and H_a N=o(q) isolate marker cells. 50−36≥14.  
**Artifacts:** REVIEW.tsv row 354, parent REPORT.md L3150–3161; RESULTS_INDEX.md L2017 (FOUR peer root), REPORT.md FOUR-330, REPORT.md FOUR-287, FOUR-297–298, FOUR-309–310, FOUR-318–332, block_shape.py, block_shape.txt, scan.py, allscan.py, outbox.jsonl lines 147–149. No control_outcome returned.  
**Priority:** high

**R-ONE-355 | FOUR-341 Bounded dyadic pulse**  
**Status:** Unconditional  
**Summary & key equation(s):** Dyadic L≥8, symmetric unit target ±3. Real counts bounded by eight. For large primes N with N/L sufficiently large, rounded equal quarter-weight pairs deleting sizes through 3N give W efficiency O((L/N)²+N⁻³). Odd squarefree reciprocal-square sum 12/π². Inverse sine bound uses L sin(π/L)≥3. Quarter sum integral since 8|L. Norm error ratio O(L/N). For N∤m, 339 gives height 1/10 on two classes of mass O(1/L), against energy ≍N³/L.  
**Artifacts:** REVIEW.tsv row 355, parent REPORT.md L3244–3249; RESULTS_INDEX.md L2041 (FOUR peer root), REPORT.md FOUR-341, REPORT.md FOUR-338–342, compressed.py, compressed.txt, pulse_writer.py, pulse_writer.txt, pulse_exact.txt, allscan.py, decode17.py, robust.py, scan.py, outbox.jsonl lines 152–153. No control_outcome returned.  
**Priority:** high

**R-ONE-356 | FOUR-342 Compressed power controls**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM exact weighted ratios via period residues for prime N>3, dyadic L. Three small full-transform checks q=56,208,992 including two sampling_error checks matched locally. No control_outcome returned. Twelve cases through 536866816. ring/pulse_writer. CRT splits N-multiples and remaining residues. Square factors N² and N^−2 by 339. Mask uses inverse N mod L only in nonmultiple count. Three full comparisons and twelve compressed ratios.  
**Artifacts:** REVIEW.tsv row 356, parent REPORT.md L3250–3265; RESULTS_INDEX.md L2047 (FOUR peer root), REPORT.md FOUR-342, REPORT.md FOUR-338–342, compressed.py, compressed.txt, pulse_writer.py, pulse_writer.txt, pulse_exact.txt, allscan.py, decode17.py, robust.py, scan.py, outbox.jsonl lines 152–153.   
**Priority:** high

**R-ONE-357 | FOUR-343 Exact least repeats**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM repeated active half, L divisible by four, equal binary weights. For nonzero rational reflected odd-size shape vanishing at one, least N is primitive inverse count infinity norm. Pulse scale invariant for equal gcd with L. All L=8..60 step four checked, expanded jumps matched for NL<3000 locally. No control_outcome returned. Mirrored averages integral by parity. Bézout forces integral scalar of primitive vector. Parity mismatch implies slack for ±1. Unit permutation fixes D₀ and integrality but may change cumulative maxima. ring/primitive_counts.  
**Artifacts:** REVIEW.tsv row 357, parent REPORT.md L3266–3273; RESULTS_INDEX.md L907 (FOUR peer root), REPORT.md FOUR-343, primitive_counts.py, primitive_counts.txt, compressed.py, compressed.txt, allscan.py, scan.py, outbox.jsonl lines 154–155.   
**Priority:** highest

**R-ONE-358 | FOUR-344 Primitive quarter pulse**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM repeated active half, L divisible by four, equal binary weights. L=4a with odd a>1, quarter pulse, r=rad(a), G=∏_{p|r}(p²−1). Scale aG/(8r), D at even 2i equals (−1)^i ∏(p−[p|i]), odd zero. Odd multiples of a/d form coset of step 2a/d, transform d/(2a) with alternating sign at multiples 2d. Expand to obtain 8r/(aG). CRT independently selects p,p−1 giving gcd one. Count gcd divides D gcd.  
**Artifacts:** REVIEW.tsv row 358, parent REPORT.md L3274–3285; RESULTS_INDEX.md L913 (FOUR peer root), REPORT.md FOUR-344, primitive_counts.py, primitive_counts.txt, compressed.py, compressed.txt, allscan.py, scan.py, outbox.jsonl lines 154–155, quarter_index.py, quarter_index.txt, quarter_index_initial.py, quarter_index_initial.txt. No control_outcome returned.  
**Priority:** highest

**R-ONE-359 | FOUR-345 Missing Fourier denominator**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM repeated active half, L divisible by four, equal binary weights. L=4a with odd a>1, quarter pulse, r=rad(a), G=∏_{p|r}(p²−1). Initial scale G/(8r) failed locally at a=3 with 1/3 versus 1. Corrected in FOUR-344. No control_outcome returned. At a=3, G=8,r=3. Original G/(8r)=1/3 omits Fourier normalization. 344 multiplies by a to give one.  
**Artifacts:** REVIEW.tsv row 359, parent REPORT.md L3286–3287; RESULTS_INDEX.md L2719 (FOUR peer root), REPORT.md FOUR-345, primitive_counts.py, primitive_counts.txt, compressed.py, compressed.txt, allscan.py, scan.py, outbox.jsonl lines 154–155, quarter_index.py, quarter_index.txt, quarter_index_initial.py, quarter_index_initial.txt.   
**Priority:** low

**R-ONE-360 | FOUR-346 Staircase cost**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM repeated active half, L divisible by four, equal binary weights. L=4a with odd a>1, quarter pulse, r=rad(a), G=∏_{p|r}(p²−1). N=max |W_r|/2 depends only on r, W_r(i)=Σ_{d|r} μ(d)(r/d)(−1)^floor(i/d), mean square G. At i divisible by d odd, sign after change equals (−1)^i. Thus ΔW/2=D. Conditioning on parity after dividing by gcd gives correlation gcd²/(de), local second-moment factor 1−2/p²+1/p².  
**Artifacts:** REVIEW.tsv row 360, parent REPORT.md L3288–3299; RESULTS_INDEX.md L2053 (FOUR peer root), REPORT.md FOUR-346, primitive_counts.py, primitive_counts.txt, compressed.py, compressed.txt, allscan.py, scan.py, outbox.jsonl lines 154–155, quarter_index.py, quarter_index.txt, quarter_index_initial.py, quarter_index_initial.txt. No control_outcome returned.  
**Priority:** high

**R-ONE-361 | FOUR-347 Sharp product bound**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM repeated active half, L divisible by four, equal binary weights. L=4a with odd a>1, quarter pulse, r=rad(a), G=∏_{p|r}(p²−1). 2N≤∏(p+1), sharp at single primes and pairs except 3,5 giving N=11. Adjoining p≥2r multiplies peak by p+1. Block length ≥2r covers full period. For close primes q+1 or 3p+1 gives opposite extrema. ring/quarter_index checks r=15 exceptional peak 22.  
**Artifacts:** REVIEW.tsv row 361, parent REPORT.md L3300–3303; RESULTS_INDEX.md L2059 (FOUR peer root), REPORT.md FOUR-347, primitive_counts.py, primitive_counts.txt, compressed.py, compressed.txt, allscan.py, scan.py, outbox.jsonl lines 154–155, quarter_index.py, quarter_index.txt, quarter_index_initial.py, quarter_index_initial.txt. No control_outcome returned.  
**Priority:** high

**R-ONE-362 | FOUR-348 Quarter census**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM repeated active half, L divisible by four, equal binary weights. L=4a with odd a>1, quarter pulse, r=rad(a), G=∏_{p|r}(p²−1). All odd a=3..47 matched SAM inversion locally. At radical 4849845 least repeats 4976788 by recursion. No control_outcome returned. ring/quarter_index compares 23 odd inputs by rational inversion. Recursive expansion splits divisors according to newest prime. Last r=4849845 has peak 9953576.  
**Artifacts:** REVIEW.tsv row 362, parent REPORT.md L3304–3305; RESULTS_INDEX.md L2575 (FOUR peer root), REPORT.md FOUR-348, primitive_counts.py, primitive_counts.txt, compressed.py, compressed.txt, allscan.py, scan.py, outbox.jsonl lines 154–155, quarter_index.py, quarter_index.txt, quarter_index_initial.py, quarter_index_initial.txt.   
**Priority:** medium

**R-ONE-363 | FOUR-349 Unbounded normalized pulse cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, odd squarefree radical r, uniform residue i, Y_r=(−1)^i W_r(i)/(r g_r), g_r=∏_{p|r}(1−1/p²). Conditional mean given i mod s for s|r is Y_s. All primes 3 mod 4 align at (s−1)/2 for their product s. Thus N/r→∞ along odd primorials. Odd lift residue signs average to old sign divided by lift count. Thus normalize by g. At aligned half residue χ₄(d)=μ(d) on 3 mod 4 products. Odd zeta divided by alternating series diverges forcing divergent inverse product, inherited by conditional maxima.  
**Artifacts:** REVIEW.tsv row 363, parent REPORT.md L3306–3322; RESULTS_INDEX.md L919 (FOUR peer root), REPORT.md FOUR-349, REPORT.md FOUR-344–346, quarter_index.py, quarter_index.txt, outbox.jsonl lines 156–157. No control_outcome returned.  
**Priority:** highest

**R-ONE-364 | FOUR-350 Limit with unbounded support**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, odd squarefree radical r, uniform residue i, Y_r=(−1)^i W_r(i)/(r g_r), g_r=∏_{p|r}(1−1/p²). Odd primorials coupled by independent uniform prime residues converge in L² with mean one and second moment π²/8. Upper tail at h≥0 below aligned Y_s=A has mass ≥8(A−h)²/(π²s²). Nested conditional expectation makes increments orthogonal with telescoping norm tending to π²/8 in second moment. On alignment event E[(Y−h)1_event]=(A−h)/s. Drop nonpositive part then apply Cauchy to Y on Y>h for h≥0.  
**Artifacts:** REVIEW.tsv row 364, parent REPORT.md L3323–3326; RESULTS_INDEX.md L2065 (FOUR peer root), REPORT.md FOUR-350, REPORT.md FOUR-344–346, quarter_index.py, quarter_index.txt, outbox.jsonl lines 156–157. No control_outcome returned.  
**Priority:** high

**R-ONE-365 | FOUR-361 Exactly one smooth direction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, limiting demodulated staircase Y of uniform compatible odd primorial residues. Every nonempty finite window has full-measure Hausdorff dimension one, with smooth conditional densities on alternating lines given intervening hit labels. Slope vector determined recursively by fixed neighbor sums. 360 Fourier damping survives deleted residues by O(p^−7/4) correlation error and untouched primes after Taylor truncation. 358 boxes cost x^(2δ+1/2) at side x^−1/2, hence dimension ≤1+4δ. Smooth marginal forces ≥1.  
**Artifacts:** REVIEW.tsv row 365, parent REPORT.md L3431–3436; RESULTS_INDEX.md L961 (FOUR peer root), REPORT.md FOUR-361, REPORT.md FOUR-350–361, staircase_check.py, staircase_check.txt, quarter_index.py, outbox.jsonl line 161. No control_outcome returned.  
**Priority:** highest

**R-ONE-366 | FOUR-362 Infinite hits from one exact product**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, limiting Y under independent uniform odd prime residues. F=∏_{p|i}(1−1/p) determines its complete odd prime hit set almost surely by sparse rational approximation. Each fixed label eventually stabilizes, no stopping certificate. log X gaps make no-hit bands independent with divergent Σδ². For false positives toggle one hit to miss at odds 1/(p−1). On F≥1/n candidate spacing in p is ≥X^−2/3/n, so union over X^δ costs O(X^−2δ). Remaining truncation spacing X^(−1/5−δ) exceeds tail eventually. No finite stopping rule.  
**Artifacts:** REVIEW.tsv row 366, parent REPORT.md L3437–3464; RESULTS_INDEX.md L967 (FOUR peer root), REPORT.md FOUR-362, REPORT.md FOUR-351, FOUR-358, FOUR-360–367, outbox.jsonl lines 162–164, window_predict.py, window_predict.txt, quarter_index.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-367 | FOUR-363 Exact neighbor information**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, limiting Y under independent uniform odd prime residues. Exact neighbor sums and prime hit labels at the same countable list of offsets generate identical information up to null events. All forward sums determine Y almost surely. Each fixed label is a measurable eventual limit under 362. Countable intersection suffices, reverse map by products. First p offsets determine residue mod p, so martingale limit Y measurable under all forward sums.  
**Artifacts:** REVIEW.tsv row 367, parent REPORT.md L3465–3468; RESULTS_INDEX.md L2089 (FOUR peer root), REPORT.md FOUR-363, REPORT.md FOUR-351, FOUR-358, FOUR-360–367, outbox.jsonl lines 162–164, window_predict.py, window_predict.txt, quarter_index.py. No control_outcome returned.  
**Priority:** high

**R-ONE-368 | FOUR-364 Optimal prediction halves variance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, limiting Y under independent uniform odd prime residues. With n consecutive exact forward sums, n log n times conditional variance tends to π²/16 in L¹. Using only residues through n gives twice this leading mean square error. Orthogonal remainder needs two large primes, hence squared cost O((n log n)^−2). At a miss replace Y_s by fixed Y_b using L² contraction and uniform affine background. Length 2b cycles cancel odd signs. Weighted miss sum concentrates since Σp^−4=O(n^−3). Integral 1−1/2 halves π²/8.  
**Artifacts:** REVIEW.tsv row 368, parent REPORT.md L3469–3496; RESULTS_INDEX.md L973 (FOUR peer root), REPORT.md FOUR-364, REPORT.md FOUR-351, FOUR-358, FOUR-360–367, outbox.jsonl lines 162–164, window_predict.py, window_predict.txt, quarter_index.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-369 | FOUR-365 Conditional normal limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, limiting Y under independent uniform odd prime residues. Given n exact forward sums, centered prediction error scaled by √(n log n) converges conditionally in law in probability to N(0,π²/16). Single-prime conditional means through n³ attain optimal leading MSE with decoded labels. Uniform fourth moments from 354 via no singleton primes in surviving products. 355 gives O(p^−4) after centering. Scaled sum O(log² n/n) suffices by subsequence Lyapunov. Beyond n³ variance O(n^−3) even ignoring prime savings. Labels assumed decoded.  
**Artifacts:** REVIEW.tsv row 369, parent REPORT.md L3497–3504; RESULTS_INDEX.md L979 (FOUR peer root), REPORT.md FOUR-365, REPORT.md FOUR-351, FOUR-358, FOUR-360–367, outbox.jsonl lines 162–164, window_predict.py, window_predict.txt, quarter_index.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-370 | FOUR-366 Exact finite threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd squarefree r>1 at uniform position Y_r. For n consecutive forward sums there are ∏_{p|r} min(p,n+1) transcripts, perfect prediction iff n≥largest prime minus one. Each prime contributes hit residues and at most one miss label, independently by CRT. At n=p−2 the two remaining residues split equally. Difference mean −2p/(p²−1), so Jensen gives MSE ≥2p/(p²−1)². Fewer sums cannot improve.  
**Artifacts:** REVIEW.tsv row 370, parent REPORT.md L3505–3516; RESULTS_INDEX.md L2095 (FOUR peer root), REPORT.md FOUR-366, REPORT.md FOUR-351, FOUR-358, FOUR-360–367, outbox.jsonl lines 162–164, window_predict.py, window_predict.txt, quarter_index.py. No control_outcome returned.  
**Priority:** high

**R-ONE-371 | FOUR-367 Prediction census**  
**Status:** Unconditional  
**Summary & key equation(s):** Independent rational checks on first five odd primorials r and n=1 through largest prime minus one. All finite counts and thresholds matched locally. At 15015, 13860 transcripts for n=11 and 15015 for n=12. No control_outcome returned. ring/window_predict groups actual rational transcripts. At n=11,1155×12=13860. Adding last sum distinguishes 1155 more and removes error.  
**Artifacts:** REVIEW.tsv row 371, parent REPORT.md L3517–3520; RESULTS_INDEX.md L2587 (FOUR peer root), REPORT.md FOUR-367, REPORT.md FOUR-351, FOUR-358, FOUR-360–367, outbox.jsonl lines 162–164, window_predict.py, window_predict.txt, quarter_index.py.   
**Priority:** medium

**R-ONE-372 | FOUR-368 Direct position reader**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM GaussianInt.pow_mod composition. Supplied distinct sorted odd primes with maximum P, exact finite Y_r forward sums at n≥P−1. Descending denominator tests and incremental CRT recover position without expanding r. Remove factors descending so no remaining numerator cancels largest prime. Validate entire offset progression. Empty label at p−1 forces zero. Fermat inverse exists as previous product excludes p. ring/hit_reader.py.  
**Artifacts:** REVIEW.tsv row 372, parent REPORT.md L3521–3528; RESULTS_INDEX.md L985 (FOUR peer root), REPORT.md FOUR-368, REPORT.md FOUR-366–370, hit_reader.py, hit_reader.txt, quarter_index.py, outbox.jsonl line 165. No control_outcome returned.  
**Priority:** highest

**R-ONE-373 | FOUR-369 1379-bit period**  
**Status:** Unconditional  
**Summary & key equation(s):** Exhaustive direct recurrence recovery at r=3,15,105,1155 and four product-generated recoveries at r product of 167 odd primes through 997. Removing last of 996 sums at zero gave ambiguous locally. No control_outcome returned. ring/hit_reader. Tiny staircase inputs generated by independent recursion. 167-prime cases use product inputs instead. At zero with 995 sums, 997 leaves 0 or 1.  
**Artifacts:** REVIEW.tsv row 373, parent REPORT.md L3529–3532; RESULTS_INDEX.md L2101 (FOUR peer root), REPORT.md FOUR-369, REPORT.md FOUR-366–370, hit_reader.py, hit_reader.txt, quarter_index.py, outbox.jsonl line 165.   
**Priority:** high

**R-ONE-374 | FOUR-370 Shortest-window precision**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd primorial through P, P−1 sums, worst-case bounded absolute noise. Two central sites allow 2^m assignments for m primes above 3P/5 and separation O(2^−m) for some pair. Ω(P/log P) fractional bits necessary, O(P) sufficient. Central offsets each unique for p>.6P. Pigeonhole in [1/2,1], complementary product map Lipschitz four there. CRT realizes all choices. Midpoint ambiguity yields Ω(P/log P) versus log₂ r=O(P) for grid rounding.  
**Artifacts:** REVIEW.tsv row 374, parent REPORT.md L3533–3536; RESULTS_INDEX.md L2107 (FOUR peer root), REPORT.md FOUR-370, REPORT.md FOUR-366–370, hit_reader.py, hit_reader.txt, quarter_index.py, outbox.jsonl line 165. No control_outcome returned.  
**Priority:** high

**R-ONE-375 | FOUR-401 Spectral subsequence**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of centered unit-residue sawtooths C_q,C_l for q,l≥2 and uniform joint period, gcd g. For u²≠1 mod g project both sides by I−P_u² then n opposite factors each via distinct primes. Dominant conjugate pair forces eventual negativity along a residue class. 397 lift factor cancels probability 1/p. Applying I−P² removes real eigenvalues. At z nonreal doubled phase (1−z)/(1−conj z)=−z has finite order >1. Maximal modulus conjugates share cosine and dominate on negative residue class.  
**Artifacts:** REVIEW.tsv row 375, parent REPORT.md L3833–3852; RESULTS_INDEX.md L2611 (FOUR peer root), REPORT.md FOUR-401, REPORT.md FOUR-397–403, sign_cov.py, sign_cov.txt, outbox.jsonl lines 180–186. No control_outcome returned.  
**Priority:** medium

**R-ONE-376 | FOUR-402 Two-factor parity law**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of centered unit-residue sawtooths C_q,C_l for q,l≥2 and uniform joint period, gcd g. For 9|g and one extra prime per side of inverse residues ±g/3−1, covariance=(2/3)∏_{p|g}(1−p). One extra prime alone cannot force negativity. h²≡0 mod g. Rotation by −u on unit triples has squared changes h²,h²,4h². Hence R numerator −V+h²φ/g. Two-factor expansion gives 4V−gφ/3. Inclusion-exclusion cancels leading term.  
**Artifacts:** REVIEW.tsv row 376, parent REPORT.md L3853–3860; RESULTS_INDEX.md L2191 (FOUR peer root), REPORT.md FOUR-402, REPORT.md FOUR-397–403, sign_cov.py, sign_cov.txt, outbox.jsonl lines 180–186. No control_outcome returned.  
**Priority:** high

**R-ONE-377 | FOUR-403 Unit permutation census**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of centered unit-residue sawtooths C_q,C_l for q,l≥2 and uniform joint period, gcd g. SAM GaussianInt.mod checks g=3..150 pass four-factor sign rule. Thirteen gcds with negative two-factor minima and 648 negative repeated triples. Local direct periods gave 0,−2,−6. No control_outcome returned. ring/sign_cov tests actual lifts including 3,21 correcting 398. Ordered pairs include transpose by inversion. Thirteen negative minima include 14 and 35 outside eventual criterion.  
**Artifacts:** REVIEW.tsv row 377, parent REPORT.md L3861–3864; RESULTS_INDEX.md L2617 (FOUR peer root), REPORT.md FOUR-403, REPORT.md FOUR-397–403, sign_cov.py, sign_cov.txt, outbox.jsonl lines 180–186.   
**Priority:** medium

**R-ONE-378 | FOUR-404 Eventual two-prime classification**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of coprime-restricted centered residues under uniform joint period, gcd g, exactly two distinct additional primes outside g. For all sufficiently large g, negative possible iff 9|g and ω(g) odd. Transpose labels, replace product by negative inverse. Strict sum >1 excludes ±1. 405 error vanishes since local 2p/(p−1) absorbed by p^δ. 406 leaves exactly shifted third family. Dirichlet supplies distinct primes.  
**Artifacts:** REVIEW.tsv row 378, parent REPORT.md L3865–3874,3894–3909; RESULTS_INDEX.md L1063 (FOUR peer root), REPORT.md FOUR-404, REPORT.md FOUR-397–408, direction_cov.py, direction_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 187–188. No control_outcome returned.  
**Priority:** highest

**R-ONE-379 | FOUR-405 Rational direction bound**  
**Status:** Unconditional  
**Summary & key equation(s):** For g≥3, u unit, primitive Bu−A=kg, B>0, |A|,B≤√g and (A,B)=d, normalized unit sawtooth correlation differs from (−1)^ω(d) rad(d)/(AB) by ≤48·2^ω(g)√g/φ(g). Shift grid permutes multiples regardless of gcd(B,g). Variation ≤|A|+B costs E. Surviving Fourier indices (−aj,bj) give Bernoulli integral. Unit phase kx/d average contributes ∏(1−p)/(6dφ(d)). Divide by variance using |R|≤1 for second E.  
**Artifacts:** REVIEW.tsv row 379, parent REPORT.md L3875–3893; RESULTS_INDEX.md L2197 (FOUR peer root), REPORT.md FOUR-405, REPORT.md FOUR-397–408, direction_cov.py, direction_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 187–188. No control_outcome returned.  
**Priority:** high

**R-ONE-380 | FOUR-406 Explicit two-prime threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of coprime-restricted centered residues under uniform joint period, gcd g, exactly two distinct additional primes outside g. For g≥10000 with 24·2^ω(g)√g/φ(g)<0.001, only triple of equal −1±g/3 can yield negative under uvw=−1. FOUR-402 decides sign. Sum >.994 forces top ≥1/3, second ≥1/4 by reciprocal discreteness. For top half, product relations have positive S≥1/8 and short length ≤12, so third negative. Else three thirds necessary. Mod 3 excludes exact single factor three. At 9|g, linear sign sum zero mod three forces identical signs.  
**Artifacts:** REVIEW.tsv row 380, parent REPORT.md L3894–3909; RESULTS_INDEX.md L2203 (FOUR peer root), REPORT.md FOUR-406, REPORT.md FOUR-397–408, direction_cov.py, direction_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 187–188. No control_outcome returned.  
**Priority:** high

**R-ONE-381 | FOUR-407 Unit covariance with mixed moments**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of coprime-restricted centered residues under uniform joint period, gcd g, exactly two distinct additional primes outside g. SAM floor_moments, one call per squarefree divisor per inner product. All units g=3..60 matched direct checks locally. Four g=3^50 times initial products of 5,7,11 gave −4/3,16/3,−32,320. No control_outcome returned. ring/direction_cov. Expand (2i−n)(2(ai mod n)−n) using permutation mean and mixed floor moment. At four prime factors 3×16=48 calls. Signed outputs satisfy 402.  
**Artifacts:** REVIEW.tsv row 381, parent REPORT.md L3910–3917; RESULTS_INDEX.md L2209 (FOUR peer root), REPORT.md FOUR-407, REPORT.md FOUR-397–408, direction_cov.py, direction_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 187–188.   
**Priority:** high

**R-ONE-382 | FOUR-408 Natural density one eighteenth**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of coprime-restricted centered residues under uniform joint period, gcd g, exactly two distinct additional primes outside g. Admissible g have natural density 1/18 by eventual classification and Möbius mean zero. At p≠3 multiplying 1−x by (1−2x)/(1−x)² gives 1−x−x²−…. Absolute b/d summable by missing linear term except at 3. Möbius mean zero yields half of multiples of nine.  
**Artifacts:** REVIEW.tsv row 382, parent REPORT.md L3918–3921; RESULTS_INDEX.md L2215 (FOUR peer root), REPORT.md FOUR-408, REPORT.md FOUR-397–408, direction_cov.py, direction_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 187–188. No control_outcome returned.  
**Priority:** high

**R-ONE-383 | FOUR-409 Universal three-prime construction**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of unit-restricted centered residues under uniform joint period, gcd g≥3, k distinct extra primes outside g, V=unit sawtooth squared norm. If g does not divide 24 choose u²≠1, inverse labels u,u,−u⁻¹ give covariance −‖P_u²f−f‖²/2. Minimum k=2 or 3 with natural densities 1/18,17/18. Oddness turns last factor into I+P⁻¹. Skew part drops leaving ⟨f,(P²−I)f⟩ strictly negative by injectivity. Divisors of 24 have only commuting involutions so excluded. Density complement unchanged.  
**Artifacts:** REVIEW.tsv row 383, parent REPORT.md L3922–3929; RESULTS_INDEX.md L1069 (FOUR peer root), REPORT.md FOUR-409, REPORT.md FOUR-397–412, extremal_cov.py, extremal_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 189–191. No control_outcome returned.  
**Priority:** highest

**R-ONE-384 | FOUR-410 All-order phase bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Lag-zero covariance of unit-restricted centered residues under uniform joint period, gcd g≥3, k distinct extra primes outside g, V=unit sawtooth squared norm. For k≥2 covariance/V≥−2^k cos(π/(k+1))^(k+1). Equality only for common transposed label, k=3 at u²=−1 or k=2,5 at six signed pairs of FOUR-411. Add angle to nearest odd π and use strict log-cos concavity. Equality gives identical labels on f, rational algebraic integer forces k=2,3,5. For cubic relation 411 uses primitive odd characters killing v. Vary exponent by six to force p^e|63 outside 3,7,13. Remaining h=7,21,39 give listed roots verified by residue sums.  
**Artifacts:** REVIEW.tsv row 384, parent REPORT.md L3930–3967; RESULTS_INDEX.md L1075 (FOUR peer root), REPORT.md FOUR-410, REPORT.md FOUR-397–412, extremal_cov.py, extremal_cov.txt, sign_cov.py, sign_cov.txt, outbox.jsonl lines 189–191. No control_outcome returned.  
**Priority:** highest

**R-ONE-385 | Mixed observations remain singular under neighbor sums**  
**Status:** Unconditional  
**Summary & key equation(s):** For any coupling of TWO-68's limiting z with finitely many FOUR-361 neighbor sums, every Lipschitz scalar blend is carried on a set of dimension ≤47/50. First crossings of w=2^a/ρ^(2k)≤h give an equal-scale cover. With independent staircase, a linear blend of z and Y shifts has a smooth density if the alternating coefficient sum on Y is nonzero.  
**Artifacts:** CONNECTIONS.md R-ONE-385, REVIEW.tsv rows 51–53,365–367, replay/pressure. No control_outcome returned.  
**Priority:** highest

**R-ONE-386 | The minima and the individual ratios at quadratic width**  
**Status:** Unconditional  
**Summary & key equation(s):** When n²/m→c>0 finite, all asymptotically minimizing finite pairs are asymptotically minimizing continuous pairs though the largest ratio tends to exp(c/4).  
**Artifacts:** CONNECTIONS.md R-ONE-386, REVIEW.tsv rows 146,150,152,156. No control_outcome returned.  
**Priority:** high

**R-ONE-387 | Ternary schedule and the diamond**  
**Status:** Unconditional  
**Summary & key equation(s):** D=3 from TWO-14 recovers the maximum in TWO-11 by the 2-by-2 folded walk recurrence for each alternating piece.  
**Artifacts:** REPORT.md, CONNECTIONS.md, REVIEW.tsv rows 4,12,15, replay/cert. No control_outcome returned.  
**Priority:** high

**R-ONE-388 | Ordered minors give an alternate spectral argument**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-190–191, m≥2,k≥2. Primitive compound matrices force positive simple eigenvalues of B^(k−1)Bᵀ and H≥λ(T−λ).  
**Artifacts:** CONNECTIONS.md, REVIEW.tsv rows 93,97,118–119. No control_outcome returned.  
**Priority:** high

**R-ONE-389 | Geometric weight recursion**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent THREE-81 display at L1081 uses C_c in the initial backward sweep. At k=1,t=2,c=1 it gives 2 instead of 1. Use C_(k−c). The executable and downstream THREE-86 already use the correction.  
**Artifacts:** REVIEW.tsv rows 199,212, tri/lawcheck.py, tri/lawcheck, tri/shellgame.py, tri/clipped.py, tri/g4096, tri/c4096. No control_outcome returned.  
**Priority:** high

**R-ONE-390 | Prefix versus single-site deletion**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-273 was linked to 285 and 289. The prefix theorems leave the single-site intermediate regime open. FOUR-274 and 277 give adjacent incompatible outcomes and a sufficient protection condition.  
**Artifacts:** REVIEW.tsv rows 326–332, parent FOUR/REPORT.md L48,2553–2601,2639–2646,2692–2697. No control_outcome returned.  
**Priority:** high

**R-ONE-391 | Last protected pin**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent FOUR-50–51, dyadic n≥8 with every order ≥8 protected. Mandatory zeros alone leave a mod-four reflected collision, forcing the last unit in c(4).  
**Artifacts:** CONNECTIONS.md R-ONE-391, REVIEW.tsv row 255, THREE handoff at 1888 seconds, independent ring/protected.py and ring/protected. No control_outcome returned.  
**Priority:** high

**R-ONE-392 | Sharp scalar list ceiling**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 at q≥2, 5∤q, strict error <1/17, original iteration precision. At most 196 candidates and 195 tournament comparisons. Equality for the relaxed scalar rounding budget with prescribed net change. Binary realization remains open.  
**Artifacts:** REVIEW.tsv row 314, CONNECTIONS.md R-ONE-392, ring/tight.cpp, ring/tight.out, ring/debits.py, ring/debits. No control_outcome returned.  
**Priority:** high

**R-ONE-393 | Order-sensitive scan inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 five-free inputs as in R-ONE-392. Nonfixed order second moments exclude all changes at t≤.0966 except up to three sites of order seven. At most 90 surviving candidates, hence 89 tournament comparisons.  
**Artifacts:** REVIEW.tsv row 314, CONNECTIONS.md R-ONE-393, ring/nonfixed.py, ring/nonfixed, ring/nonfixed_list.cpp, ring/nonfixed_list.out. No control_outcome returned.  
**Priority:** high

**R-ONE-394 | Seven singles with a preceding stationary batch**  
**Status:** Unconditional  
**Summary & key equation(s):** In the grouped motion model, THREE-132 gives even fresh capacity and no loss for two singleton spent ends. Neither exceptional condition holds.  
**Artifacts:** REVIEW.tsv row 217, CONNECTIONS.md R-ONE-394, ../FOUR/grouped, tri/endscheck. No control_outcome returned.  
**Priority:** medium

**R-ONE-395 | Combined pushes and common rounding cost**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 for 5∤q with original precision. Bound normalized row norms on PL before estimating remaining primes. A shared nearest budget and individual excess budgets reduce the candidate cap to 41, hence 40 comparisons.  
**Artifacts:** REVIEW.tsv row 314, CONNECTIONS.md R-ONE-395, ring/pushrows.py, ring/pushrows, ring/joint4.cpp, ring/joint4.out. No control_outcome returned.  
**Priority:** highest

**R-ONE-396 | A scalar extremum excluded by doubling**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 as in 395. Common prefixes give sharp scalar cap 36. With a valid source, the exact budget, pair graph and doubling obstruction reduce this to at most 31 candidates, 30 comparisons.  
**Artifacts:** REVIEW.tsv row 314, CONNECTIONS.md R-ONE-396, ring/shared.cpp, shared.out, trial31.cpp, trial31.out, pool32.py, pool32, centroid.py, centroid under ring/. Handoffs from THREE 3383, TWO 3400 and FOUR 3413 seconds. No control_outcome returned.  
**Priority:** highest

**R-ONE-397 | Two inverse rows at arbitrary joint order**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 precision on five-free lengths. For different nonfixed half-lags, absolute error in their sum is below 1.325. Any two same-direction changes require t₁+t₂>.675. Pure pair layer at net ±2 has at most 27 survivors.  
**Artifacts:** REVIEW.tsv row 314, CONNECTIONS.md R-ONE-397, ring/crosscert.py and crosscert, ring/orient.py and orient. TWO’s sign correction at 3771 seconds supersedes ring/crossonce.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-398 | Lag-order eligibility**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240. Edits require nearest distance ≥.200 except orders 7,8,16 requiring .154,.157,.194.  
**Artifacts:** REVIEW.tsv row 314, CONNECTIONS.md R-ONE-398. ring/{cosgrid.py,cosgrid,small.cpp,small.out,large.cpp,large.out,pushrows.py,pushrows,largetail.py,largetail}. FOUR/mesh.py checks curvature and minima. No control_outcome returned.  
**Priority:** high

**R-ONE-399 | Combined list bound**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 valid five-free scans, unknown weight, strict error 1/17 and original precision. At most 23 candidates after the necessary scalar filters, 22 tournament comparisons.  
**Artifacts:** REVIEW.tsv row 314, CONNECTIONS.md R-ONE-399, ring/mixsafe.cpp, mixsafe.log, mixsafe.out, low.py, low under ring/. Shared peer proofs TWO/REPORT.md around 230 and 264–279, THREE/pair23.md, THREE/singleton.md. Independent reconstruction THREE/audit/NOTES.md. No control_outcome returned.  
**Priority:** highest

**R-ONE-400 | Fourier screening of the common list**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 valid-source assumptions. Also require the full residual Fourier magnitude ≤1.7652 at each frequency. Then at most 22 candidates and 21 tournament comparisons. Cost of the extra Fourier screen is separate.  
**Artifacts:** REVIEW.tsv row 314, CONNECTIONS.md R-ONE-400, ring/rectsafe.cpp, rectsafe.out, low22.py, low22 under ring/. TWO/oppshow.out, THREE/pair23.md, FOUR/CONNECTIONS.md R-FOUR-454. No control_outcome returned.  
**Priority:** highest

**R-ONE-401 | At most four locations per exchange**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-ONE-400 any family differing just by the site of one same-direction edit has at most four members. Mean C¹⁰−1.7652² mean C⁸ forces a tripling relation or one of 28 small-order exceptions.  
**Artifacts:** REVIEW.tsv row 314, CONNECTIONS.md R-ONE-401, ring/exchange.py, exchange, exsmall.py, exsmall, cosgrid under ring/. Independent checks THREE/exchange.py, THREE/exclique.py, TWO/exchange_clique.py. No control_outcome returned.  
**Priority:** highest

**R-ONE-402 | Common list with exchange pruning**  
**Status:** Unconditional  
**Summary & key equation(s):** Same Fourier-filtered valid profiles as R-ONE-400. Four choices per one-site extension give a total list cap of 20 and 19 comparisons.  
**Artifacts:** REVIEW.tsv row 314, CONNECTIONS.md R-ONE-402, ring/cap20.cpp, cap20.log, cap20.out and capdeg.cpp, capdeg.out under ring/. No control_outcome returned.  
**Priority:** highest

**R-ONE-403 | Remaining net-two branch**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-240 as in 402. The attempt to reach 19 via high-only rectangles leaves buckets (26,47,47,48) unresolved. No realizability implied.  
**Artifacts:** REVIEW.tsv row 314, CONNECTIONS.md R-ONE-403, FOUR/CONNECTIONS.md R-FOUR-456, ring/cap19.cpp, cap19.out, last.cpp and last.out under ring/. No control_outcome returned.  
**Priority:** medium
