All parent IDs refer to DRX-000117. REVIEW.tsv supplies exact parent locators. No control_outcome returned for these entries.

**R-ONE-001 | Eight-cycle endpoint**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-1–4, rows 1–4. Uniform dyadic digit parity, all known translated views, 2b=qh+r. Exactly h residue labels at 4hq+3h+r then 8h. Earlier guaranteed plateau in §C.  
**Artifacts:** REPORT.md §§A,C and Reproduction, replay/scan.py, replay/demo.py and corresponding .txt, entropy.json, entropy.submitted.json, entropy.return ONE_PHASE8.  
**Priority:** highest

**R-ONE-002 | Shortcut boundaries**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-5,7 rows 5,10. At n=32,b=2 the threshold is 29 versus 17. Distinct residues omit multiset possibilities.  
**Artifacts:** REPORT.md §§A,C, replay/sparse.py, replay/sparse.txt.  
**Priority:** medium

**R-ONE-003 | Truthful placement**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-15–17 rows 6–8. Adaptive k for k≥2, fixed >k for k≥3 and exact 4,6,7,8 at k=3..6.  
**Artifacts:** REPORT.md §B, replay/decode.py, replay/truth.py and corresponding .txt.  
**Priority:** high

**R-ONE-004 | Fixed equality and descent**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-6,8–11 rows 9,11–14. Repeated unit offsets, D odd. Cost 4D when D≥11(h−1) at n≥32. First equality at 128 and 256 for D=15 and 19.  
**Artifacts:** REPORT.md §C, replay/repeated.py, replay/folded.py, replay/gap.py and corresponding .txt, replay/descend.py, replay/d.txt.  
**Priority:** high

**R-ONE-005 | Logarithmic equality**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-12–14 rows 15–17. First odd D for fixed 4D is Θ(log n), 25..31 at n=512.  
**Artifacts:** REPORT.md §D, replay/greedy.py, replay/greedy.txt, replay/trie.py, replay/t21.txt, replay/t23.txt, replay/check17.py, replay/gap17.py, replay/17.txt.  
**Priority:** high

**R-ONE-006 | All perfect lengths excluded for s≥3**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-18,19,66 rows 18–20. One substitution, k=2^s−1−s, adaptive cost ≥2^s by adjacent valuations. Exact costs k=2..11.  
**Artifacts:** REPORT.md §E, replay/balance.py, replay/balance.txt, replay/lie.py, replay/lie.txt, replay/policy2.json through replay/policy11.json.  
**Priority:** highest

**R-ONE-007 | Superseded score**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-20,21 rows 21–22. 52 false zeros using r. Odd mixed offset flips both replies.  
**Artifacts:** REPORT.md §E, replay/balance.txt.  
**Priority:** medium

**R-ONE-008 | Baseline and digit ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-22–24,26–28 rows 23–25,27–29. Baseline-only error has F_k worst ambiguity. Protected baseline gives overhead Θ(b log(2+k/b)) for k≥2,b≥1 and log₂ k+O(1) for b=1.  
**Artifacts:** REPORT.md §F, replay/{repair,fib,sign,robust,stress,allbudget}.py and matching .txt.  
**Priority:** highest

**R-ONE-009 | Stalled separator**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-25 row 26. Separate two live candidates to guarantee shrink.  
**Artifacts:** REPORT.md §F, replay/robust.py separate, replay/robust.txt.  
**Priority:** medium

**R-ONE-010 | Binary and finite-alphabet full recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-29,30,35,36 rows 30,31,36,37. dW−1 lower and explicit excess S+W(C−1) via fractional covers. W=4 for dyadic n≥16.  
**Artifacts:** REPORT.md §G, replay/certificate.py, replay/certificate.txt.  
**Priority:** highest

**R-ONE-011 | Truthful extension**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-31,32 rows 32,33. f(7)=9, f(k+6)≤f(k)+9 for k≥1.  
**Artifacts:** REPORT.md §H, replay/fixed.cpp, replay/emit.py, replay/ring128.txt, replay/fixed.txt, replay/blocks_direct.py and replay/blocks_direct.txt.  
**Priority:** high

**R-ONE-012 | Carry and state controls**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-33,34,38 rows 34,35,39. Undo doubled-ring carry. Compile only reachable states after resolving cost collisions.  
**Artifacts:** REPORT.md §§H,I, replay/blocks.py, replay/blocks.txt, replay/listing.cpp, replay/signs.cpp, replay/list64.txt, replay/list128.txt, replay/signs64.txt, replay/signs128.txt, replay/mini.py.  
**Priority:** medium

**R-ONE-013 | Small exact queues**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-37,39,41,42 rows 38,40,42,43. Exact costs 3d−1,3d,4d,4d+1 at n=4,8,16,32. General clock queue cost ≤4d+n−4 for n≥16.  
**Artifacts:** REPORT.md §§I,J, replay/compact.json, replay/{mini,stock,cert16check,replay32}.py and matching .txt.  
**Priority:** highest

**R-ONE-014 | Switching declaration limit**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-40 row 41. Finite labels, repeated unit probes, distinguishable opposite targets. L=sup_m(C_m−1)/m by positive-part margin.  
**Artifacts:** REPORT.md §I.  
**Priority:** highest

**R-ONE-015 | Failed and partial routes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-43,44,65 rows 44,45,49. Shorter stock resets and quartet prefix attempts, margin stopping argument without time charge.  
**Artifacts:** REPORT.md §J, replay/quartet.py, replay/quartet.txt.  
**Priority:** medium

**R-ONE-016 | Terminal entropy improvement**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-45–47 rows 46–48. Binary triple credit for N≥3 gives upper 4075586 at k=256,b=10^6. At 64 sites 828 six-reading double certificates.  
**Artifacts:** REPORT.md §J, replay/enclosure.py, replay/enclosure.txt, replay/log_eval.full.json, replay/bound_eval.full.json, replay/costs.py, replay/costs.txt, tighter.json, tighter.submitted.json, tighter.return ONE_TIGHTER, rebate.py, rebate.txt.  
**Priority:** highest

**R-ONE-017 | Exact fixed table and surplus walk**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-48,49,51–53 rows 50,51,53–55. All odd D through n=128. One surplus forces the sorted cyclic walk, even for repeated times.  
**Artifacts:** REPORT.md §K, replay/levels.txt, replay/floor128.txt, replay/checkgaps.txt, replay/gaplist.cpp, replay/listfast.cpp, replay/g{13,14,15,21,22}.txt, replay/lifts{13,14,15,21,22}.txt, replay/catalog.py, replay/catalog_stats.txt, replay/catalog.txt, replay/witnesses.txt.  
**Priority:** highest

**R-ONE-018 | Wrapped copies**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-50 row 52. Fold copies at the endpoint modulo circumference.  
**Artifacts:** REPORT.md §K, replay/gaplist.cpp.  
**Priority:** medium

**R-ONE-019 | Large adaptive policies and demonstrations**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-54–56,64 rows 56–58,60. 64 exact through five faults. 128 exact through two, brackets through four.  
**Artifacts:** REPORT.md §K, replay/{tfcheck,widecheck,viewer,tour}.py, replay/tf{13,17,21,25}.txt, replay/wide{14,18,22}.txt, replay/tf.log, replay/wide.log, replay/viewer_test.js, replay/viewer.txt, replay/tour.txt, replay/tour128.txt.  
**Priority:** highest

**R-ONE-020 | Search ceiling**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-63 row 59. Depths 17 and 21 at 128 unresolved by restricted searches.  
**Artifacts:** REPORT.md §K, replay/wide.log.  
**Priority:** high

**R-ONE-021 | Phase equality and order of limits**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-57–59 rows 61–63. C_k(c)=4c for floor(k/2)>8^(4c−1). Fixed C_k(2b+1), adaptive C_k(b+1)+b.  
**Artifacts:** REPORT.md §L, replay/center.py, replay/center.txt, replay/pairsig.py, replay/pairsig.txt.  
**Priority:** highest

**R-ONE-022 | Fractional cover extension**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-60,61 rows 64,65. τ=5/2 at k=4..12, 5/2≤τ∞≤70/27.  
**Artifacts:** REPORT.md §L, replay/frac.txt, replay/fracverify.py, replay/fracverify.txt, replay/{markov,sharpbound,cone}.py, replay/cone.txt, scipy.sh, lp.py, lp.txt, lp.err, lp{10,11,12}.npz, certify.py, newfrac.txt.  
**Priority:** highest

**R-ONE-023 | Region correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-62 row 66. Correct third coordinate is minus first. Flip parameter optimality open.  
**Artifacts:** REPORT.md §L, replay/cone.py.  
**Priority:** high

**R-ONE-024 | Rank comparison and controls**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** TWO-68 row 67. Equal thresholds give higher finite guarantees.  
**Artifacts:** REPORT.md §M, replay/rank.py and replay/rank.txt.  
**Priority:** medium

**R-ONE-025 | Rank slope**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-69–72 rows 68–71. k≥3, n=2k−1, one vs k lit. Product law Ld−1≤V≤Ld+3k, unique slope peak at seven.  
**Artifacts:** REPORT.md §M, replay/{sharpen,rank,family}.py and matching .txt.  
**Priority:** highest

**R-ONE-026 | Empty sum and limits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-73,74 rows 72,73. Exact zero avoids float. Two 40000-state limits reproduced, later resolved in R-ONE-052.  
**Artifacts:** REPORT.md §M, replay/family.py, replay/family_check.py, replay/family_check.txt.  
**Priority:** medium

**R-ONE-027 | Two orders of growth**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-75–78 rows 74–77. Exact fixed cost, gain minimum at 29 sites, rank bound and explicit ceiling-sensitive rank.  
**Artifacts:** REPORT.md §N, replay/gain.py, replay/gain.txt, replay/family_check.txt.  
**Priority:** highest

**R-ONE-028 | Exact fractional price at every scale**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-59–62 rows 63–66. τ_k=5/2 for every k≥4, hence budget-first limiting slopes 5 and 7/2. Supersedes the open limit in R-ONE-022,023.  
**Artifacts:** REPORT.md Exact limit, seed7.txt, exact_limit.py, exact_limit.txt, ../THREE/replay/check_one.py and ../THREE/replay/check_one.txt. Search marksearch.py, opt.py, synth.py, design.py, getseed.py.  
**Priority:** highest

**R-ONE-029 | 128-site intervals closed**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-44,56,63 rows 45,58,59. Exact adaptive costs 17,21,25 for b=3,4,5. Supersedes open endpoints R-ONE-020.  
**Artifacts:** REPORT.md New exact adaptive costs, replay/{generate.py,parentwide.cpp,fastwide.cpp,ring128.txt,fast17.log,widecheck.py,leanverify.py}, replay/f{17,21,25}.4.txt and matching .log, replay/f{17,21,25}.check.  
**Priority:** highest

**R-ONE-030 | The exact one-fault reference price**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-57,58 rows 61,62. C_k(2)=4,5,6,7,8 at consecutive breakpoints 2,4,6,10,12. C_k(3)=8 at 4..8 and 9 at 9.  
**Artifacts:** REPORT.md New exact thresholds, seven.cpp, generalize.py, centerlift.cpp, {four,five,six,seven,eight,nine}_counts.txt, replay/verify_center.py and replay/verify_center.txt.  
**Priority:** highest

**R-ONE-031 | Five adaptive repair comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-22–24 rows 23–25. All k≥2, one substitution, upper k+6+ceil(log₂(1+ceil((k−1)/5))).  
**Artifacts:** REPORT.md A shorter repair, replay/five_repair.py and .txt, adapt2.py, adapt2.txt, short.py.  
**Priority:** highest

**R-ONE-032 | Restricted fixed design and filter correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-23 row 24. Six-word separated signatures fail for periods 5..8 under stated range. Early mixed-type filter discarded.  
**Artifacts:** REPORT.md A shorter repair, decision.py, decision.txt, adapt.py, adapt.txt, adapt2.py, replay/sign.py, colors6.cpp, colors6.txt, colors8.txt.  
**Priority:** medium

**R-ONE-033 | Uniform logarithmic remainder**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-29,35,45,46,60,61 rows 30,36,46,47,64,65. For binary full identification with center prices ≤5/2 and absent words contradicted within four probes, Q≤4d+4 ln(n/4)/ln(5/3)+2. Supersedes the numerical upper in R-ONE-016 with 4001384.  
**Artifacts:** REPORT.md Uniform full identification, uniform.py, uniform.txt, uniform.json, uniform.submitted.json, uniform.return ONE_UNIFORM, replay/log_eval.full.json.  
**Priority:** highest

**R-ONE-034 | One-fault optima through 26 bits**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-18,19,66 rows 18–20. New exact values k+5 for 12..25 and 32 at k=26.  
**Artifacts:** REPORT.md The 26-bit obstruction, emit26.cpp, emit26.txt, emit26.log, policy26.dat, verify26.cpp, verify26.txt, verify26.log, free.cpp, freecheck.cpp, free_run.sh, free12.dat through free25.dat, free12.txt through free25.txt, check12.txt through check25.txt.  
**Priority:** highest

**R-ONE-035 | Prefix development and failed routes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-66 row 20. Pure digit restrictions miss 32. Intermediate depth 33 superseded. Corrected fresh-child handling, unprotected limit and generator syntax.  
**Artifacts:** REPORT.md The 26-bit obstruction, single.cpp, single11.txt, single26.txt, boot.py, boot.txt, freeboot.py, freeboot.txt, initcpp.py, hybrid.cpp, hybrid26.txt, trial.cpp, trial15.txt, trial18.txt, instrument.py, freegen_loose.py, free25_loose.log, freegen.py, policy11.dat, verify11.txt.  
**Priority:** medium

**R-ONE-036 | Exact integer equality price**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-59–62, rows 63–66. For k≥4 and c≥150000k, C_k(c)=ceil(5c/2) by rounding the 24 tight constraints and independently extending suffixes.  
**Artifacts:** REPORT.md Exact integer pricing, integer.py, integer.txt, exact_limit.py, seed7.txt.  
**Priority:** highest

**R-ONE-037 | Rounding alternatives**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-61 row 65. Restricted packing infeasible, first margin routine lacked stationary amplitude guard. Replaced by exact elimination and explicit guard in R-ONE-036.  
**Artifacts:** margins.py, pack.py, pack.txt, lattice.py, lattice.txt, basis.py, basis.txt, integer.py.  
**Priority:** medium

**R-ONE-038 | Six signatures**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-58 row 62. k−1>6^(4c−1) suffices for C_k(c)=4c. Overlap legal and unequal doublets need no carry bit.  
**Artifacts:** REPORT.md Six signatures, six_sig.py, six_sig.txt.  
**Priority:** high

**R-ONE-039 | Loss of digit information**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-58 row 62. Matching two levels of signed differences fails at k=6, x=56, i=0, j=2. Local diagnostic, control_outcome none returned.  
**Artifacts:** REPORT.md Six signatures, tern.py, tern.txt, sig_graph.py.  
**Priority:** medium

**R-ONE-040 | Triple coverage**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-57 row 61. C_k(3)=6 for 2..3 and 10 for 10..12, supplementing R-ONE-030. Positive witness at 12 with lower from width nine.  
**Artifacts:** REPORT.md Six signatures, seven.cpp, tiny6.txt, tiny7.txt, centerlift.cpp, nine_counts.txt, ten_counts.txt, replay/verify_center.py, replay/verify_ten.txt.  
**Priority:** high

**R-ONE-041 | Three free questions**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-44,56 rows 45,58. All dyadic n≥256 require ≥4b+6 by adaptive quartet selection after three or four questions.  
**Artifacts:** REPORT.md Three extra questions, replay/threefree.py, replay/threefree.txt, replay/ring256.txt.  
**Priority:** highest

**R-ONE-042 | Streaming policy induction**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-55,56,63 rows 57–59. Q=4b+5 for n64 b6..9 and n128 b6..8.  
**Artifacts:** REPORT.md Streaming larger fault budgets, greedy_depth.cpp, greedy_batch.sh, replay/ring64.txt, replay/ring128.txt, g64_6.txt through g64_9.txt, g128_6.txt through g128_8.txt.  
**Priority:** high

**R-ONE-043 | 256-site adaptive optima**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-56,63 rows 58–59. For b=2..6 prices are 15,19,22,26,30 respectively. SAMcalc 3.3 upper policies for b=2..4, streaming for 5,6. Depth 18 excluded by 68405 losing states.  
**Artifacts:** REPORT.md Three extra questions and Streaming larger fault budgets, replay/emit.py, replay/ring256.txt, replay/expand.py, replay/fast256.cpp, replay/verify256.py, replay/n256b2, replay/p3 and replay/p4 each with .txt .check .log, replay/all3.log, replay/reject.cpp, replay/reject.txt, replay/reject.log, replay/rejectcheck.py, replay/rejectcheck.txt, replay/rejectcheck_strict.py, replay/rejectcheck_strict.txt, retry.sh, retry256.cpp, r256_5.txt, r256_6.txt.  
**Priority:** highest

**R-ONE-044 | 256-site planner limits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-63 row 59. Width 24 failed at 18, negative trials at 21 and 25, capped 26, purely greedy 26 miss. Resolved separately by R-ONE-041,043.  
**Artifacts:** replay/n256b3.log, replay/b3w24.log, replay/n256b4.log, replay/all4.log, replay/n256b5.log, replay/p5.log, makegreedy.py, greedy256.cpp, gbig.sh, g256_5.txt, g256_5.err.  
**Priority:** medium

**R-ONE-045 | All integral four-row witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-29,35,36,41–44 rows 30,36,37,42–45. For dyadic k≥4 all n(k−3) unsplittable quartets are translates of {0,3s,n/2−s,n/2+2s} for s a power of two through n/16. Vector recurrence at j=5 on 1496 carry states.  
**Artifacts:** REPORT.md Every quartet, QUARTETS.md, quad_count.py, quad_count.txt, REVIEW.tsv rows 30,36,37,42–45.  
**Priority:** highest

**R-ONE-046 | Counting implementation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-44 row 45. Direct subsets expensive. Early compressed sink revival gave wrong count at 16. Corrected and independently matched explicit family in R-ONE-045.  
**Artifacts:** quad_dfa.py, quad_bug.py, quad_count.py.  
**Priority:** low

**R-ONE-047 | Fractional rigidity**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-29,30,35,36 rows 30,31,36,37. All maximizing mass-four vectors before convexification are unit quartets. Alternating projections force a unique matching or two heavy sites.  
**Artifacts:** REPORT.md Fractional rigidity, RIGID.md, rigidity.py, rigidity.txt, quad_count.py.  
**Priority:** highest

**R-ONE-048 | Rigidity search paths**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-29 row 30. Numerical mass and dual scans suggested rigidity, a rotation slice error was fixed. Raw continuation enumeration replaced by forbidden sets.  
**Artifacts:** mass_bug.py, mass.txt, mass.err, testmass.py, mass.py, massfixed.txt, massfixed.err, dualmass.py, dualmass.txt, dualmass.err, rigidraw.py, rigidity.py.  
**Priority:** medium

**R-ONE-049 | Uniform stability of the extremal word**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-29,35,45,60 rows 30,36,46,64. For n≥16 dyadic every feasible weight of mass 4−ε, ε<1/200, has outside mass ≤96ε on the complement of a unique quartet giving its preferred word. All other absent words have fractional price ≤4−1/200.  
**Artifacts:** REPORT.md A uniform gap, STABILITY.md, stability.py, stability.txt, RIGID.md.  
**Priority:** highest

**R-ONE-050 | Seven substitutions at 256**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-56 row 58. Q=34 at b=7 by R-ONE-041 plus complete positive streaming recursion.  
**Artifacts:** REPORT.md Streaming larger fault budgets, retry.sh, retry256.cpp, r256_7.txt, replay/ring256.txt.  
**Priority:** high

**R-ONE-051 | Direct gap induction**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-29 row 30. Two capped marginal quartets with matching moves in {0,1} have the same scale and aligned largest gap. Thus all moves equal. Together with R-ONE-049 at zero deficit this independently reconstructs R-ONE-045,047.  
**Artifacts:** REPORT.md A second route, STABILITY.md, stability.txt.  
**Priority:** highest

**R-ONE-052 | Exact low-budget weight labels**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-74–78 rows 73–77. All supports at selected weights, minimum distinct-label gap g, D=2d−1≤g. Adaptive and fixed both n−g+D. General singleton lower 2d+m ceil(d/m). Resolved both capped adaptive checks in §M.  
**Artifacts:** REPORT.md Exact low-budget equality, replay/family_extend.py, replay/family_extend.txt, replay/family_check.py, replay/family_check.txt.  
**Priority:** highest

**R-ONE-053 | Width-ten continuation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-57 row 61. Width-ten run interrupted for reconciliation after a k=12 witness. No exclusion inferred at k=13.  
**Artifacts:** centerlift.cpp, ten_counts.txt, replay/verify_ten.txt.  
**Priority:** medium

**R-ONE-054 | Arithmetic and table reconciliation**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-18,19,55,56,59–62 rows 18,19,57,58,63–66. Independently formed rounded counts meet every shift at k=4..8 for each of six residues beginning at 150000k. Printed phase seed, stationary coordinates, fourth scores and finite cost data checked.  
**Artifacts:** REPORT.md Independent arithmetic reconciliation, check_display.py, check_display.txt, check_rounding.py, check_rounding.txt, seed7.txt.  
**Priority:** high

**R-ONE-055 | Preorder certificates for 64 and 128 sites**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-55,56,63 rows 57–59. Independent explicit phase lists verify all positive streaming policies at n=64 b=6..9 and n=128 b=6..8, without the proposal filters.  
**Artifacts:** REPORT.md Independent replay, export_small.py, export_small.cpp, audit_small.cpp, audit_small.sh. For X in 64_6,64_7,64_8,64_9,128_6,128_7,128_8 see streamX.dat, exportX.txt and auditX.txt.  
**Priority:** high

**R-ONE-056 | Preorder traversal correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-56 row 58. Reader rejected the b=5 stream under a wrong branch convention. Use one first above 16 remaining queries at 256, zero first otherwise. The corrected reader verifies the original policy bytes.  
**Artifacts:** REPORT.md Independent replay, audit_order_bug.cpp, audit_policy.cpp, stream5.dat, audit5.txt.  
**Priority:** medium

**R-ONE-057 | Explicit positive trees at 256**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-56 row 58. The independent verifier accepted depths 26,30,34 for b=5,6,7 respectively. The largest saved tree uses 43078711 decision bytes.  
**Artifacts:** REPORT.md Independent replay, export_policy.py, export_policy.cpp, audit_policy.cpp, audit_policy.sh, stream5.dat, stream6.dat, stream7.dat, export5.txt, export6.txt, export7.txt, audit5.txt, audit6.txt, audit7.txt, check_streams.py, check_streams.txt.  
**Priority:** high

**R-ONE-058 | Evidence reconciliation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** All REVIEW.tsv rows 1–77. Structural reconciliation of local entries and named sources, plus a selected 54-file manifest. No proof status follows from file identity.  
**Artifacts:** REPORT.md Review record, reconcile.py, reconcile.txt, EVIDENCE.sha256, retain.sh.  
**Priority:** low

The local closeout commands are in closeout.sh with successful output in CLOSEOUT.txt. The initial literal inclusion test detected an earlier wording of the phase-zero comparison in RIGID.md. Its wording now agrees with the delivered report. R-ONE-058 records this structural reconciliation.
