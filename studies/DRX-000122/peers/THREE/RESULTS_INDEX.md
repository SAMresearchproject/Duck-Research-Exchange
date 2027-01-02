# DRX-000122 THREE

**THREE-001 | Thinning counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** Signed ternary, width four channels 0,2. Single-change 9 superseded by true 8 via (-1,-2,0,-1). General solution THREE-002.  
**Artifacts:** REPORT.md opening, masks.py, masks.txt first example, verify.txt.  
**Priority:** high

**THREE-002 | Minimum excessive differences**  
**Status:** Unconditional  
**Summary & key equation(s):** For standard channels and integer limits, X_next=3X−(3^n+1)d and reflected paths give exact minimum. Two f-fault balls meet iff ≤2f excesses at doubled tolerances. 247 masks and 210 mixed checks matched.  
**Artifacts:** REPORT.md THREE-002 and THREE-003, cells.py solve, verify.py, verify.txt, outbox.jsonl.  
**Priority:** highest

**THREE-003 | Exact pair enumerator**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-002 with edge multiplicity 3−|d| and subtraction of diagonal. 60 direct profile checks. Width four adjacent versus alternating ambiguity 270 versus 48 at tolerance four. Width 48 alternating count at 23 disagreements 30630314141519043787528896.  
**Artifacts:** REPORT.md THREE-003, cells.py profile, counts.py, counts.txt, gain.json, gain.submitted.json, gain.txt, gain.full.json THREE_PAIR_GAIN COMPLETED EXACT_LOG_EXPRESSION log(45/8), outbox.jsonl.  
**Priority:** highest

**THREE-004 | Grouped channel compression**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-003 generalized to arbitrary positive block lengths, repeats and auxiliary channels via summing B−|v|. 180 direct comparisons. Regrouped (4,2) profile [0,2448,4032] at limits 8. (1000,2) no joint pass at 3^500−1 as in DRX-000122 FOUR-001.  
**Artifacts:** REPORT.md THREE-004, blocks.py, blockcheck.py, blockcheck.txt, outbox.jsonl, ../FOUR/REPORT.md FOUR-001.  
**Priority:** highest

**THREE-005 | Order distances**  
**Status:** Unconditional  
**Summary & key equation(s):** Standard widths 2–7 exhaustive kth minimum 3^(k−1), joined with DRX-000122 FOUR-001.  
**Artifacts:** REPORT.md THREE-003, scan.py, scan.txt, outbox.jsonl.  
**Priority:** medium

**THREE-006 | Difference input correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Local implementation failure, no native control. Invalid balanced trit −2. Replaced by subtraction in THREE-005.  
**Artifacts:** REPORT.md opening, scan.py diff.  
**Priority:** low

**THREE-007 | One-counter mask inverse**  
**Status:** Unconditional  
**Summary & key equation(s):** Fixed ordinary sensors excluding anchor zero. Sum of threshold events over anchor increments equals sum of 3^(j+1)−1 on mask. Greedy inversion. 510 masks through n=9.  
**Artifacts:** REPORT.md THREE-007, anchor.py, anchor.txt, outbox.jsonl correction.  
**Priority:** highest

**THREE-008 | Pivot corrections**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Superseded by THREE-007. Three attempted limits 2A−2, 2A, N−1 fail at n=3,3,2. Correct physical carry is +2 after pivot and threshold A counts the pivot.  
**Artifacts:** anchor_initial.py, anchor_second.py, anchor_third.py, REPORT.md THREE-007, outbox.jsonl.  
**Priority:** medium

**THREE-009 | Complete placement blindness at the anchor threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Over distinct ordered pairs, product(5+4z_j) minus product(5−2z_j) counts joint events reaching 3^(n−1). All equal-sized masks induce identical count histograms. 1022 mask specializations through width 9 match THREE-004.  
**Artifacts:** REPORT.md THREE-009, symmetry.py, symmetry.txt, outbox.jsonl.  
**Priority:** highest

**THREE-010 | Shift one threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-009 shifted reference threshold A−1 increases second binomial moment by 2(m−1)+4Σ3^j over other retained offsets. First moment supplies m. Arbitrary shifted subset correction and reflection invariance for uniform shifts. Full profiles checked through n=7.  
**Artifacts:** REPORT.md THREE-010, perturb.py, perturb.txt, outbox.jsonl.  
**Priority:** highest

**THREE-011 | Unequal blocks**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-007,009,010 generalize to consecutive alphabets B_i≥3. One second-moment difference sums 2+2(B0−1)∏_{1..j} B_i over active j>0. 774 small mixed cases plus eight width-1000 masks.  
**Artifacts:** REPORT.md THREE-011, mixed.py, mixed.txt, outbox.jsonl.  
**Priority:** high

**THREE-012 | Optimal aggregate sign recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** Fixed arbitrary signs, labeled cyclic starts, exact simultaneous-firing population query gives one cycle bit. (n−1)^2 queries necessary and sufficient up to row and column flips. Pairs alone leave 2^binom(n−1,2) choices. All normalized designs n≤4 checked.  
**Artifacts:** REPORT.md THREE-012, sign_inverse.py, sign_inverse.txt, outbox.jsonl.  
**Priority:** highest

**THREE-013 | Optimal active sign recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** Chosen pair, all labeled firing bits. Exact diagonal-normalized wiring in binom(n,2) probes, times 2f+1 under f arbitrary corrupted replies and fixed scheduling. Forward distance lower bound. Parity suffices for cycle product. All individual row/pair tests through n=7.  
**Artifacts:** REPORT.md THREE-013, active.py, active.txt.  
**Priority:** highest

**THREE-014 | One tolerance finite search**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-004 at tolerance floor(3^n/7), count of ordered ambiguous pairs distinguishes nonempty masks up to cyclic rotation for n=3..26,28,29. Evaluation at 7 also separates through 14.  
**Artifacts:** REPORT.md THREE-014, fingerprint.py, fingerprint.cpp, stream.cpp, streamcheck.py, streamcheck.txt, finger7.txt, finger0.txt, stream_small.txt, stream_large.txt, outbox.jsonl.  
**Priority:** high

**THREE-015 | Multiple histograms**  
**Status:** Unconditional  
**Summary & key equation(s):** Refining nonempty necklaces by L=A−1 then decreasing 2·3^k separates through n=14. THREE-009 explains initial ties. Simpler successor THREE-014.  
**Artifacts:** REPORT.md THREE-015, identify.py, identify.txt, identify_large.txt.  
**Priority:** medium

**THREE-016 | All widths**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Does THREE-014 hold for every n? Resolved negatively by THREE-022 and THREE-023.  
**Artifacts:** REPORT.md THREE-014.  
**Priority:** high

**THREE-017 | Lean decoding algebra**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-012 decoding identity given pair and triple bits and positive diagonal, THREE-010 mask uniqueness given fixed length and m.  
**Artifacts:** REPORT.md THREE-017, Core.lean, Core.log, WiringInit.lean, WiringInit.log.  
**Priority:** high

**THREE-018 | Import limit**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Lean LM10 -M 1400 import memory exception. Resolved in THREE-017 on Init and then LM10 without the local cap.  
**Artifacts:** Wiring_memory.log, Wiring.lean, Wiring.log, REPORT.md THREE-017.  
**Priority:** low

**THREE-019 | Adaptive corruption optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Under THREE-013 with n≥2, deterministic adaptive labeled probes and ≤f arbitrary corrupted replies, optimum (f+1)binom(n,2)+f. Last edge adversary matches repeat-until-consensus.  
**Artifacts:** REPORT.md THREE-019, outbox.jsonl.  
**Priority:** highest

**THREE-020 | Periodic open cells**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-014 accelerated using nonintegral cuts of period n modulo N+1 and difference of two ordinary traces. 280 overlapping modular trace samples agree. All class counts by fixed points.  
**Artifacts:** REPORT.md THREE-020 and reproduction addendum, halves.py, halves.cpp, halves_small.txt, halves_cross.txt, halves_large.txt, halves30.txt, compare.py, cross.txt, reconcile.py, reconcile.txt, stream_extension.txt, outbox.jsonl.  
**Priority:** high

**THREE-021 | Doubled grid repair**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Incorrect n-step orbit at half-integer cuts gave 2008 versus 3058 at width four mask 1. 2n steps repair. THREE-020 periodic cuts supersede it.  
**Artifacts:** REPORT.md THREE-020, halves_initial.py, halves_initial.txt, debug.dat, halves_double.py, halves_double.txt, halves_trial.py, halves_trial.txt.  
**Priority:** medium

**THREE-022 | Infinite mirror family**  
**Status:** Unconditional  
**Summary & key equation(s):** At floor(N/7) any binary gap word over multiples of three ties its reverse. Constant-size transfer and parity correction for all gaps divisible by three. All 241 lattice cases through n=30 checked.  
**Artifacts:** REPORT.md THREE-022, mirror_theorem.md, mirror.py, mirror.txt, mirror_more.txt, binarytrace.py, binarytrace.txt, exacttrace.py, exacttrace.txt, outbox.jsonl.  
**Priority:** highest

**THREE-023 | First exceptions**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-016 resolved. Exactly one pair of rotation classes collides at 27 and one at 30 through n=30. Counts 791597229108006310292018 and 281232566458715173610143920. At 27 coefficients 0 and 1 match and degree 2 separates, constant term remains tied at adjacent tolerances.  
**Artifacts:** REPORT.md THREE-022 and reproduction addendum, collision.py, collision.txt, halves_large.txt, halves30.txt, reconcile.py, reconcile.txt, outbox.jsonl.  
**Priority:** highest

**THREE-024 | Constant-size transfer for all gaps**  
**Status:** Unconditional  
**Summary & key equation(s):** Tolerance floor(N/8). Even and odd 2×2 products plus adjacent odd correction give ambiguous ordered pairs for every mask with ≥2 sensors. All binary gap necklaces tie their reverse. Checks through n=9.  
**Artifacts:** REPORT.md THREE-024, quarter_theorem.md, quarter.py, quartercheck.py, quartercheck.txt.  
**Priority:** highest

**THREE-025 | Exact triple inverse**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-024 for any n≥3 and three survivors identifies layout up to rotation, by reciprocal-power interval bounds and signed Vandermonde orientation. Full finite interval certificate, 512 polynomial comparisons and small-case enumeration.  
**Artifacts:** REPORT.md THREE-025, triplecert.py, triplecert.txt, ranges.py, ranges.txt exploratory estimates superseded by exact bounds, outbox.jsonl.  
**Priority:** highest

**THREE-026 | Normalization correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Replaced 1024 by 256 in THREE-025 correction after (1,2,3) failed.  
**Artifacts:** triplecert_initial.py, triplecert.py, REPORT.md THREE-025.  
**Priority:** medium

**THREE-027 | Arbitrarily many indistinguishable layouts**  
**Status:** Unconditional  
**Summary & key equation(s):** From THREE-022/024, substitutions 1→001011 or 110100 and fixed 0 yield 2^(k−1) dihedral classes with identical count. Nine-sensor block example also works on three letters. Class checks through k=7 and counts through k=4.  
**Artifacts:** REPORT.md THREE-027, hierarchy.py, hierarchy.txt, outbox.jsonl.  
**Priority:** highest

**THREE-028 | LM10 trace reversal**  
**Status:** Unconditional  
**Summary & key equation(s):** Every Boolean product of two arbitrary integer 2×2 matrices has equal trace to the reversal.  
**Artifacts:** REPORT.md THREE-028, Trace.lean BinarySensor.binaryTrace, Trace.log.  
**Priority:** high

**THREE-029 | Six-gap multiset from one uniform limit**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-010 at A−2 gives J and Σ3^(n−g). At most two splits for m≤6 determine multiset. First m=7 tie at example n=23. 27118 short lists tested.  
**Artifacts:** REPORT.md THREE-029, rank_theorem.md, radixsum.py, mask6.py, mask6.txt, outbox.jsonl.  
**Priority:** highest

**THREE-030 | Degree-two orientation**  
**Status:** Unconditional  
**Summary & key equation(s):** For binary nonreversible six-gap orders, ΔH0=ΔH1=0 and ΔH2=(3/32)(x−y)^3[xy(x+y)+2·indicator(both odd)], x=(−3)^a, y=(−3)^b. Nonzero.  
**Artifacts:** REPORT.md THREE-030, moments6.py, moments6.txt, resolve6.py, resolve6.txt, outbox.jsonl.  
**Priority:** highest

**THREE-031 | Four and six sensors**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-024 and DRX-000122 FOUR-025 rank method. Known n, H0 identifies four sensors; H0 plus known multiset identifies all six orders except THREE-030. J,H0,H2 together always reconstruct six up to rotation.  
**Artifacts:** REPORT.md THREE-031, qtree.py, qtree4.txt, qdifferent.py, qdiff4.txt, qcases.py, cases4.txt, rank.cpp, rank4.txt, rankretry.cpp, rankretry4.txt, samecases.py, same6.txt, ranksame.cpp, ranksame6.txt, makeretry.py, ranksame6retry.txt, maketight.py, ranktight.cpp, ranksame6tight.txt, retry.py, last6.txt, rankcheck.py, rankcheck.txt, outbox.jsonl.  
**Priority:** highest

**THREE-032 | Uniform polynomial terms**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Omitted correction terms in initial rank comparison restored before different-multiset run. The same four-sensor comparisons still close. Superseded by THREE-031.  
**Artifacts:** REPORT.md THREE-031, qtree_initial.py, qtree_initial.txt, qtree.py, qtree4.txt.  
**Priority:** medium

**THREE-033 | Unknown sensor count**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-029 J lies in disjoint ranges for all m at fixed n≥2, first recovering m.  
**Artifacts:** REPORT.md THREE-033, outbox.jsonl.  
**Priority:** high

**THREE-034 | Lean orientation**  
**Status:** Unconditional  
**Summary & key equation(s):** LM10 checks both Vandermonde identities and the correction inequality for THREE-025.  
**Artifacts:** REPORT.md THREE-034, Orientation.lean, Orientation.log.  
**Priority:** high

**THREE-035 | Uniform hidden sign sampling**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-012 hidden independent uniform pair, one all-fire bit per trial. Minimax Θ(9^n n² log(n/δ)), n≥4, 0<δ≤1/4. Edge-cube entropy argument.  
**Artifacts:** REPORT.md THREE-035, sample_theorem.md, samplebound.py, samplebound.txt, outbox.jsonl.  
**Priority:** highest

**THREE-036 | Five sensors from one integer**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-024,031 and DRX-000122 FOUR-025. At known n and five sensors H0 determines the oriented layout up to rotation. 4215 same-multiset tests; 15747418 different-multiset mode tests across 1113227 orders. 25350 referrals closed by wide pass.  
**Artifacts:** REPORT.md THREE-036, qtree.py, qtree5.txt, qcases.py, cases5.txt, rank.cpp, rank5.txt, rankwide.cpp, wide5.txt, last5.txt, outbox.jsonl.  
**Priority:** highest

**THREE-037 | Sparse hidden sign sampling**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-035 with adjustable i.i.d. symmetric differences. Minimax Θ(n^5 log(n/δ)), n≥6, 0<δ≤1/4. Independent weighted comparisons at widths 2–6.  
**Artifacts:** REPORT.md THREE-037, sparsecheck.py, sparsecheck.txt, outbox.jsonl.  
**Priority:** highest

**THREE-038 | Hellinger-optimal sparse design**  
**Status:** Unconditional  
**Summary & key equation(s):** Fixed k≥2, p=c/n, limiting scaled deficit (c/2)^k(1−sqrt(1−exp(−2c))). Optimal c≈0.9604232541 and 1.4800495397 for k=2,3. Finite enclosures through n=96.  
**Artifacts:** REPORT.md THREE-038, affinity.py, affinity.txt, SAMcalc TernaryBall scale 220, outbox.jsonl.  
**Priority:** highest

**THREE-039 | Targeted hidden sign sampling**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-035 with arbitrary joint magnitudes and independent fair signs. Minimax Θ(n² log(n/δ)), n≥5, 0<δ≤1/4.  
**Artifacts:** REPORT.md THREE-039.  
**Priority:** highest

**THREE-040 | Hidden sign calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-038,039 seeded finite experiments and 1% error-budget plans. Sparse and targeted n=8 and targeted n=16 recover exact normalized matrices. Other rows are plans.  
**Artifacts:** REPORT.md THREE-040, hidden.py, hidden.txt, hidden8.json, hidden16.json, hidden32.json, hidden64.json.  
**Priority:** high

**THREE-041 | Full constant-size transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-024. H(z)=Σ_T H0(T)z^(m−|T|)(1−z)^|T|. Sectors of dimensions 6,4,8 handle all subsets in O(m²) arithmetic after powers, fixed-degree prefix O(m). 144 nonempty classes through n=9 matched plus four larger prefix checks.  
**Artifacts:** REPORT.md THREE-041, profile8.py, profilecheck.py, profilecheck.txt, outbox.jsonl.  
**Priority:** highest

**THREE-042 | Layout decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-029–033 and 041 implemented n≥2, m≤6, ordered distinct counts. Correct across 142 layouts via original cells and four constructed large examples up to n=3003.  
**Artifacts:** REPORT.md THREE-042, recover_layout.py, layouts.txt, layoutcheck.py, layoutcheck.txt, largecheck.py, largecheck.txt.  
**Priority:** highest

**THREE-043 | Tight orientation spacing**  
**Status:** Unconditional  
**Summary & key equation(s):** At n≥6 closest triples have (d,e)=(1,1),(1,2),(2,1) by residue. Δ=N times 4/3 or 28/9 minus even correction. Checked n=6..90.  
**Artifacts:** REPORT.md THREE-043, spacing.py, spacing.txt, triplecert.txt, outbox.jsonl.  
**Priority:** highest

**THREE-044 | Gaussian recovery transition**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform distinct samples, T/N²→t>0, all-pass optimum limit Φ(κ√t/(2√(p0(1−p0)))) with p0=343/4096. 95% design constants 0.4670784391 and 0.0857899174.  
**Artifacts:** REPORT.md THREE-044, gaussian.py, gaussian.txt, SAMcalc scale 170, outbox.jsonl.  
**Priority:** highest

**THREE-045 | Parity alone recovers the triple**  
**Status:** Unconditional  
**Summary & key equation(s):** P=4H0−2ΣH(pair)+3H(single) identifies all oriented triples. Minimum gap 4Δ for n≥10. Widths 7,8,9 have 15360,75336,9600.  
**Artifacts:** REPORT.md THREE-045, parity_theorem.md, evencert.py, evenbounds.py, evenbounds.txt, evenverify.py, evenverify.txt, parityspacing.py, parityspacing.txt, outbox.jsonl.  
**Priority:** highest

**THREE-046 | Optimal current-sample bit**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-044 trial law, adaptive binary functions of K without private history. Parity optimal in sharp limit, retaining 1323/1387 of full information, using 1387/6811 of all-pass trials.  
**Artifacts:** REPORT.md THREE-046, parity.py, parity.txt, outbox.jsonl.  
**Priority:** highest

**THREE-047 | Independent checks and rank replay**  
**Status:** Unconditional  
**Summary & key equation(s):** Direct SAMcalc replay all 124 masks n=2..6, 320 active references. Early quarter scans through 120,50,32 for r=4,5,6, superseded by THREE-031 and 036. All 25350 wider referrals independently resolved with Python integers.  
**Artifacts:** REPORT.md THREE-047, population.py, population.txt, quarter_scan.py, q4.txt, q4more.txt, q5.txt, q6.txt, rank5.txt, retry_live.py, retry5.txt. Pilot tree runs: ranktest.txt, rankpilot.txt, rankretry_pilot.txt, widepilot.txt, wide4.txt, sample.txt, test_retry.txt, probe6.py.  
**Priority:** high

**THREE-048 | Entire profile through width 34**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-041 at floor(N/8). Every mask separated up to rotation through n=34. 505294127 nonempty classes there. Width 33 residue tie in 24-sensor bin resolved by exact H0 values.  
**Artifacts:** REPORT.md THREE-048, profilebatch.cpp, batch17.txt, batch17large.txt, batch31.txt, batchverify.py, batchverify.txt, profileextend.cpp, makeextend.py, extendcheck.txt, extend3233.txt, extend34a.txt, extend34b.txt, extend34c.txt, verifyextend.py, verifyextend.txt, extendties.py, extendties.txt, outbox.jsonl.  
**Priority:** highest

**THREE-049 | Unbounded full histogram question**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Does the full fixed eighth-denominator histogram determine the oriented mask at every width? THREE-048 resolves widths through 34. THREE-027 concerns the constant term alone.  
**Artifacts:** REPORT.md THREE-048 and THREE-027.  
**Priority:** highest

**THREE-050 | Closing replay**  
**Status:** Unconditional  
**Summary & key equation(s):** Signed overflow and shift diagnostic rebuild reproduced all five-sensor totals and referrals, six-sensor main and wide outputs, and five-sensor wide pass. The 12000-character native display cap was handled by retaining the underlying full JSON.  
**Artifacts:** REPORT.md THREE-050, replay_checked.sh, replay_checked.log, checkedpilot.txt, checked5a.txt, checked5b.txt, checked5c.txt, checked5wide.txt, checkedfail.txt, checked6.txt, checked6retry.txt, checked6tight.txt, gain.preview.txt, gain.full.json, closingcheck.py, closingcheck.txt.  
**Priority:** high
