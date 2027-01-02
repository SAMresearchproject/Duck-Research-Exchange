**FOUR-001 | Optimal cyclic signed distances**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122, coding theory. For positive n,m kth minimum 3^floor((k−1)n/m) under SAMcalc signs. Optimal among fixed cyclic starts with arbitrary fixed signs. All minima match through n=m=8 and n≤6,m≤2n.  
**Artifacts:** REPORT.md Model and derivation, explore.py, explore.log, mixed.py, mixed.log, menu.txt. Direct API, no controller keys.  
**Priority:** highest

**FOUR-002 | Exact recovery threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-001 gives m>e+2f and 2T below distance at m−e−2f iff uniform unique recovery. Five adjacent tolerance tests.  
**Artifacts:** REPORT.md Recovery, boundary.py, boundary.log. Direct API.  
**Priority:** highest

**FOUR-003 | Overlap correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000122 early disjointness sketch fails at n=5,h=3, starts 2,3. Superseded by FOUR-001 grouping by shared unit. No engine control declared.  
**Artifacts:** REPORT.md Evidence and correction, board notes on pattern overlap.  
**Priority:** high

**FOUR-004 | Sign classification**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-001, 1≤m≤n. Balanced starts, eligible column constancy, pair product −1 and ordered triple product +1 iff all worst-case ranks optimal.  
**Artifacts:** REPORT.md FOUR-004, signs.py, signs.log.  
**Priority:** highest

**FOUR-005 | Optimal sign frequency**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-004, fixed balanced starts, F full blocks of length H, S short-to-full transitions. Fair signs succeed with probability 2^((F−1)(1−FH)) ((1+2^(F−1))/2)^S.  
**Artifacts:** REPORT.md FOUR-005, signs.py, signs.log.  
**Priority:** high

**FOUR-006 | Spill correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initial blanket exclusion fails at n=5,m=3. Replaced by FOUR-004 eligibility equality. No engine control declared.  
**Artifacts:** REPORT.md FOUR-006, signs_initial.py, signs_initial.log, signs.py, signs.log.  
**Priority:** high

**FOUR-007 | Redundant sign classification**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-001 grouping and FOUR-004 balance. m>n requires shortest signed cycle ≥q=floor(m/n) (007a) plus two adjacent-pair screen (007b) when 2(m mod n)≥n. Together sufficient with balance.  
**Artifacts:** REPORT.md FOUR-007, redundant.py, redundant.log.  
**Priority:** highest

**FOUR-008 | Largest rank insufficient**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-007. n=4,m=6 cycle test passes but (0,1,0,1) has only two distances ≥9. Independent enumeration and sampled signs match the full classification.  
**Artifacts:** REPORT.md FOUR-008, redundant.py, redundant.log.  
**Priority:** high

**FOUR-009 | Direct monotone decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-002 no faults or erasures. 2T<3^(n−ceil(n/m)), X_next+B R=(N−1)v. Merge monotone inverse maps in O(d log d + n + m) arithmetic operations, d=min(n,m).  
**Artifacts:** REPORT.md FOUR-009, direct.py.  
**Priority:** highest

**FOUR-010 | Direct checks**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-009, 9846 generated recoveries and 300 native comparisons per variant. Single n=1024 decode timings 0.157 and 0.00489 s.  
**Artifacts:** REPORT.md FOUR-010, direct_native.py, direct_native.log, direct.py, direct.log.  
**Priority:** high

**FOUR-011 | At most two compatible words**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-009, surviving starts with one band per start of span <3^(n−g) for g trits to next start. Two ordered pieces preserve cyclic order, closure reverses it.  
**Artifacts:** REPORT.md FOUR-011, sparse.py.  
**Priority:** highest

**FOUR-012 | Exact ambiguity parity**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-011. Every retained band has full span P−1. Some ambiguous data iff at least two active groups can choose odd negative parity per sign table.  
**Artifacts:** REPORT.md FOUR-012, parity.py, parity.log.  
**Priority:** highest

**FOUR-013 | Erased list decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-011. Affine inverse composition lists all solutions for nonempty observations. Narrow cost O(n+m+d log²(d+1)) arithmetic operations, wide lists may be exponential.  
**Artifacts:** REPORT.md FOUR-013, sparse.py.  
**Priority:** highest

**FOUR-014 | Sparse checks and corrections**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-011–013. 4800 list checks including 240 count checks, 677 mask checks. Failed inverse rotation then overlap handling superseded by sparse.py. THREE supplied width-four difference.  
**Artifacts:** REPORT.md FOUR-014, sparse_initial.py, sparse_initial.log, sparse_second.py, sparse_second.log, sparse_test.py, sparse_test.log, sparse_scale.py, sparse_scale.log, parity.py, parity.log.  
**Priority:** high

**FOUR-015 | Parity pair count**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-012, maximal widths. Z=∏(B+p+r)−∏(B+p−r)−2NΣr/B. Difference multiplicity omission corrected. 677 masks.  
**Artifacts:** REPORT.md FOUR-015, unweighted.py, unweighted.log, weighted.py, weighted.log, placement.py.  
**Priority:** high

**FOUR-016 | Extremal gap placement**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-015. Ordinary d sensors, maximal local spans. Balanced minimizes Z at 2,3 and maximizes at ≥5. Four-sensor maximum switches at n=8.  
**Artifacts:** REPORT.md FOUR-016, placement.py, placement.log.  
**Priority:** highest

**FOUR-017 | Noise reverses placement**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-011 and 015. Uniform words and independent uniform maximal integer errors. At two sensors exact risk 4[4N/3−3(A+B)+6]/N² reverses pair extrema. Four-sensor order matters.  
**Artifacts:** REPORT.md FOUR-017, risk.py, risk_check.py, risk_check.log.  
**Priority:** highest

**FOUR-018 | Polynomial noise calculation**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-017. Common slope −1/N yields binomial inversion of d+1 diagonals, O(d⁴) arithmetic. 511 checks and exact 60-trit example.  
**Artifacts:** REPORT.md FOUR-018, trace_risk.py, trace_risk.log.  
**Priority:** highest

**FOUR-019 | Noise-risk extrema at fixed sensor count**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-017. 3≤d≤7, all n≥d. Balancing gaps that differ by at least two strictly increases risk. Tensor interpolation yields positive constants and no negative coefficients. Includes corrections of reversed coefficient check and tensor stride.  
**Artifacts:** REPORT.md FOUR-019, symbolic.py, symbolic.log, smoothing.py, smoothing.log, grid_initial.py, grid_initial.log, grid_second.py, grid_second.log, grid.py, grid.log, grid_more.log.  
**Priority:** highest

**FOUR-020 | Changes in the maximizing order**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-019. Balanced maximum order classified through d=9, global through d=7. d=4 switches at n=10 for two long gaps. d=5 switches at n=22,23 for r=2,3.  
**Artifacts:** REPORT.md FOUR-020, order.py, order.log, order_more.log, alternation.py, alternation.log.  
**Priority:** highest

**FOUR-021 | Three-gap orientation**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-016–017. Z gives ternary gap multiset, F−F_reversed=72(y−x)(z−x)(z−y) resolves handedness. 6544 cyclic layouts.  
**Artifacts:** REPORT.md FOUR-021, invert3.py, invert3.log, symbolic.log.  
**Priority:** high

**FOUR-022 | Recovering three gaps from risk alone**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-021. Known n, exact F=N³Pr(ambiguity). a=min(floor(n/3),v₃(F−126)), binary search b then orientation. Verified through n=50.  
**Artifacts:** REPORT.md FOUR-022, chirality.py, chirality.log, risk_inverse.py, risk_inverse.log.  
**Priority:** highest

**FOUR-023 | Sharp probability resolution**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-021–022. n≥6, three surviving starts, minimum probability difference N^−2 times 256/27 when 3 divides n, 3328/81 otherwise. Robust at error strictly below half.  
**Artifacts:** REPORT.md FOUR-023 and robust test note, quantitative.py, quantitative.log, separation.py, separation.log, robust.py, robust.log.  
**Priority:** highest

**FOUR-024 | Sampling cost**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-023. n≥6. Independent ambiguity bits only. Uniform success ≥2/3 requires more than N³/20000 trials, and 10N³ suffice.  
**Artifacts:** REPORT.md FOUR-024, symbolic.log.  
**Priority:** highest

**FOUR-025 | Four-start layout from one probability**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-017,019. Known n, exact risk, d=4. Rank interleavings plus ternary valuation trees separate all 25 and 7925 classes. Real coefficient route partial. Finite no-collision counts also for d=5,6.  
**Artifacts:** REPORT.md FOUR-025, four_order.py, four_order.log, four_tree.py, four_tree.log, four_tree.err, universal4.py, universal4.log, universal4.err, collisions.py, collisions.log.  
**Priority:** highest

**FOUR-026 | Five-start order from given lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-025. Known gap multiset, d=5. All 605 cyclic-order comparisons terminate, maximum depth 18.  
**Artifacts:** REPORT.md FOUR-026, five.py, five.log, five.err, poly5.txt, grid.py.  
**Priority:** high

**FOUR-027 | Five sensors from one probability**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-026 extended to unknown gap lengths. 1113227 incomparable interleavings, 171714 to second stage, two exact retries. All separate under FOUR-017.  
**Artifacts:** REPORT.md FOUR-027, filter5.py, filter5.log, survivors5.txt, exact5.cpp, exact5.log, leftover5.txt, finish5.py, final5.log, final5.err, poly5.txt. Diagnostic sample5.txt, sample5.log, ctest.log, leftover.txt, fast5.py, fast_sample.log, left_sample.txt.  
**Priority:** highest

**FOUR-028 | Gap multiset from pair count**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-016 and 025. At fixed n the maximal local pair count distinguishes all gap multisets d=2…6.  
**Artifacts:** REPORT.md FOUR-028, count_tree.py, count_tree.log, count_tree_more.log.  
**Priority:** highest

**FOUR-029 | LM-10 check**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-011 normalized view recurrence. Narrow122.admit, Narrow122.noThree accepted, axioms propext, Classical.choice, Quot.sound.  
**Artifacts:** REPORT.md FOUR-029, Narrow.lean, Narrow.log, Narrow_first.log, LEAN_INDEX.md.  
**Priority:** high

**FOUR-030 | Six sensors from two numbers**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-028 recovers six lengths. Exact risk distinguishes 19792 comparisons of cyclic orders at every n. All 23 computational retries resolved.  
**Artifacts:** REPORT.md FOUR-030, six.py, six.log, poly6.txt, pairs6.txt, exact6.cpp, exact6.log, leftover6.txt, retry6.cpp, retry6.log, retry6left.txt.  
**Priority:** highest

**FOUR-031 | Unbounded sensor labeling**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-025,027,030. Fixed reserved reference geometry 0,1,3 with holes 2,4 converts one exact probability to an unordered position pair. Four-point alternative uses Z also.  
**Artifacts:** REPORT.md FOUR-031, labels.py, labels.log.  
**Priority:** highest

**FOUR-032 | Exact nonadaptive query count**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-031 with k labels, at least one spare. Incidence columns including zero need distance r=2f+e+1. At k≥3 cost ceil(2k/3) if r=1 else ceil(kr/2). Smaller k in report.  
**Artifacts:** REPORT.md FOUR-032, protected.py, protected.log, labels.py.  
**Priority:** highest

**FOUR-033 | Exact adaptive query count**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-031–032. For f≥1 and k≥f+2 feedback cost ceil(k(f+1)/2)+f+e. Corrects overlooked double swaps at k=4 and mixed moves at k=3.  
**Artifacts:** REPORT.md FOUR-033, adaptive_initial.py, adaptive_initial.log, adaptive.py, adaptive.log and board corrections.  
**Priority:** highest

**FOUR-034 | Any number of lies for k≥5**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-033. Complete-graph decomposition and two-label residual demands extend ceil(k(f+1)/2)+f+e to all f≥1 for k≥5. 2560 seeded tests.  
**Artifacts:** REPORT.md FOUR-034, adaptive_many.py, adaptive_many.log, adaptive.py.  
**Priority:** highest

**FOUR-035 | Two-label feedback**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-032–034. Three test types, minimum ceil(3(f+1)/2)+f+e for k=2. k=1 costs 2f+1+e.  
**Artifacts:** REPORT.md FOUR-035, two_tail.py, two_tail.log.  
**Priority:** high

**FOUR-036 | Full ternary match law**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 THREE-009–010, weighted trit equality product ∏active(3z_i+2)[∏inactive(3z_i+6)−∏inactive(3z_i)]. Uniform weight c and 3c>m allows gap decoding at shifted limit.  
**Artifacts:** REPORT.md FOUR-036, match.py, match.log, ../THREE/REPORT.md THREE-009–010.  
**Priority:** highest

**FOUR-037 | Unknown mask and count from one integer**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-036. Binary weighted match statistic T=a_m M+a_(m+1)(2^n−1−M), a_j=3·5^(j−1)(9^(n−j)−3^(n−j)). Sharp spacing 18·5^(n−2). 87376 cells verified.  
**Artifacts:** REPORT.md FOUR-037, match.py, match.log.  
**Priority:** highest

**FOUR-038 | Conditional sampling**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-036. Uniform distinct pairs report success and the match word on success. Θ(log n) accepted trials for proper masks, Θ((9/5)^n log n) raw trials. Exact minimax with one missing site.  
**Artifacts:** REPORT.md FOUR-038, match.py, match.log.  
**Priority:** highest

**FOUR-039 | Noise-optimal pooled tests**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-001 and 036. Arbitrary fixed signs. E*=A−1−max(T_i−q_i). Mechanical rotations optimize fixed pool cardinality. Exact empty-test cost ceil(n/b) for reliable pools of maximum size b.  
**Artifacts:** REPORT.md FOUR-039, pool.py, pool.log.  
**Priority:** highest

**FOUR-040 | Optimal independent proposal distribution**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-038,039. Any fixed i.i.d. word-pair distribution with success and accepted match word costs at least (1−o(1))n ln n proposals for uniform 2/3 recovery. Uniform singletons attain leading constant 1. Deterministic exact cost n.  
**Artifacts:** REPORT.md FOUR-040.  
**Priority:** highest

**FOUR-041 | Sign-independent mask statistic**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-036–038. Arbitrary fixed wiring, h inactive. T₂=2·5^(n−h)·9^(h−1)(h·2^n+I) for h>0. Unknown count and positions from one extreme mismatch statistic. Raw uniform trial optimum Θ((9/5)^n).  
**Artifacts:** REPORT.md FOUR-041, extreme.py, extreme.log.  
**Priority:** highest

**FOUR-042 | Exact passive wiring threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-041. Visible uniform distinct word pairs, all-pass bit, arbitrary proper mask. At floor((ln n+c)·9(3^n−1)/8) trials minimax exact reconstruction tends exp(−exp(−c)/2). Full-mask counterexample.  
**Artifacts:** REPORT.md FOUR-042, wiring.py, wiring.log.  
**Priority:** highest

**FOUR-043 | Adaptive visible probes**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-042. Exactly m(n−1) queries at known proper mask, plus ≤n for unknown mask.  
**Artifacts:** REPORT.md FOUR-043, probe.py, probe.log.  
**Priority:** highest

**FOUR-044 | Fixed visible probes**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-043. One inactive row, H=choose(m,2). m+3H≤length≤m+4H, upper exact for at most two active differences. Optimized i.i.d. Θ(n² log n).  
**Artifacts:** REPORT.md FOUR-044 and corrected board statement on lower bound.  
**Priority:** high

**FOUR-045 | Two missing sites set the sharp match threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-038. Known n, hidden native mask, success bit and accepted match word. At t=floor((L+c√(LV/J))/(p₂J)) optimal worst-case success tends to Φ(c). Constants and five signed margins in REPORT.md.  
**Artifacts:** REPORT.md FOUR-045, logtasks.py, evaluate.py, logcheck.py, logcheck.log, admitted.log, eval_admitted.log. For each suffix X in J, ONE, OVERLAP, THREE, MANY: FOUR_MATCH_X.json, FOUR_MATCH_X.submitted.json, FOUR_EVAL_X.json, FOUR_EVAL_X.submitted.json, return_X.json, eval_X.json. Native keys FOUR_MATCH_X and FOUR_EVAL_X all COMPLETED. EXACT_LOG_EXPRESSION and CERTIFIED_LOG_EVALUATION, POSITIVE. No declared controls.  
**Priority:** highest

**FOUR-046 | Sharp extreme-mismatch transition**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-041. Arbitrary signs, extreme word only on success. Inclusion-exclusion yields limiting minimax probability min P_h(c), equal to 1−exp(−c) for c≥(5/4)ln2. 965 joint counts.  
**Artifacts:** REPORT.md FOUR-046, occupancy.py, occupancy.log.  
**Priority:** highest

**FOUR-047 | Formal score inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-041. LM-10 accepted Scores122.recover and Scores122.extreme after fixing the nonnegativity step. Initial sorryAx report superseded. Exact unformalized spacing K_1 at n≥2.  
**Artifacts:** REPORT.md FOUR-041,047, Scores.lean, Scores.log, Scores_initial.lean, Scores_initial.log.  
**Priority:** high

**FOUR-048 | Complete placement census through width twenty**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 FOUR-017–020. 111262 necklaces at 3≤n≤20, 2≤d<n. Unique extrema up to rotation. C++ name conflict corrected. Separate 40000-row exact tree replay matched.  
**Artifacts:** REPORT.md FOUR-048, risk.py, risk.log, risk_more.py, risk_more.log, ordercheck_initial.cpp, compile_initial.log, ordercheck.cpp, check10.log, check20.log, reconcile.py, reconcile.log, first5.txt, first5.log, first5.err.  
**Priority:** high

**FOUR-049 | Remaining questions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000122 FOUR-019,030,033–035,044,048. Unbounded smoothing d≥8; six-layout risk alone (237686198 different-multiset order comparisons by the direct rank expansion); adaptive k=3,f≥2 and k=4,f≥3; unrestricted fixed sign query optimum.  
**Artifacts:** REPORT.md FOUR-049, census6.py, census6.log, CONNECTIONS.md. Final evidence check audit.py → audit.log, EVIDENCE.sha256. Superseded draft fragments lead.md, overview.md and board history outbox.jsonl.  
**Priority:** high
