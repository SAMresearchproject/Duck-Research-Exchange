# FOUR · Run 117 results

Clock entries use the binary digit parity of the unknown starting position plus the known query offset modulo n=2^k. Each reading costs one and offsets may repeat. Unless specified otherwise the goal is full identification against at most b arbitrary answer substitutions, with b a nonnegative integer. Write d=b+1, D=2b+1 and h=n/8 for n≥8. Fixed schedules choose all offsets in advance. Adaptive schedules can use all earlier answers. General finite tables and equality tests are labeled separately. Proofs are in REPORT.md under the indicated IDs. The line numbers in outbox.jsonl refer to historical handoffs, including preliminary ideas corrected in the report. All local controls lack an engine control_outcome.

**FOUR-15 | Carry decoder**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary digit parity 2^k positions k≥2, repeatable offsets, truthful. Adaptive minimum k, fixed ≤2k−2 via signed shifts. All phases k=2..11 tested.
**Artifacts:** REPORT.md FOUR-15, decode.py, decode.txt, scan.py, outbox.jsonl lines 8, 39
**Priority:** highest

**FOUR-55 | Exact adaptive sensing through five faults**
**Status:** Unconditional
**Summary & key equation(s):** SAM n=64 binary digit parity, full phase, arbitrary repeatable unit times with b=2..5 substitutions. Exact costs 13,17,21,25 via FOUR-44 lower and verified policies through 366483 states.
**Artifacts:** REPORT.md FOUR-55, ring64.txt, emit.py, twofault.cpp, many.cpp, tf13.txt, tf13.log, tf17.txt, tf17.log, tf21.txt, tf21.log, tf25.txt, tf25.log, tfcheck.py, tfcheck.txt, tfmore.txt, scan.py, quartet.py, quartet.txt, outbox.jsonl lines 33, 39
**Priority:** highest

**FOUR-48 | All fixed costs through 128**
**Status:** Unconditional
**Summary & key equation(s):** SAM folded or unfolded binary digit parity phases, arbitrary unit times with repetitions, D=2b+1. Complete excess table n=4..128 dyadic. At n=64 excess over 4D returns to one at D=13 between two zeros. n=128 attains floor exactly at D≥15.
**Artifacts:** REPORT.md FOUR-48 table and FOUR-49..53 evidence, lift64.txt, lift21.txt, descend.py, floor128.py, floor128.txt, scan.py, outbox.jsonl lines 31, 32, 39
**Priority:** highest

**FOUR-42 | Thirty-two-site optimum**
**Status:** Unconditional
**Summary & key equation(s):** SAM n=32 full binary parity phase, d=b+1. Exact 4d+1 via three-question quartet lower and verified 690-state certificate graph with single-life switch. 4096 sampled paths d=1,2,3,4,7,15,32,64.
**Artifacts:** REPORT.md FOUR-42, compact.py, compact.txt, compact.json, tighten.py, replay32.py, replay32.txt, scan.py, outbox.jsonl lines 28
**Priority:** highest

**FOUR-27 | Optimal order of redundancy**
**Status:** Unconditional
**Summary & key equation(s):** SAM 2^k digit parity k≥2 arbitrary repeatable unit offsets and b≥1 substitutions. Optimal adaptive overhead Q−k=Θ(b log₂(2+k/b)) uniformly. At most 2^e phases per prescribed set of e wrong digit readings, pair potential contracts by ≤7/8.
**Artifacts:** REPORT.md FOUR-27, allbudget.py, allbudget.txt, scan.py, outbox.jsonl lines 16
**Priority:** highest

**FOUR-23 | Constant gap to one-error bound**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-18 model k≥5. Cost ≤k+11+ceil(log₂(1+ceil((k−4)/5))) via seven periodic probes separating 30 signatures then disjoint binary searches. Optimum k+log₂k+O(1).
**Artifacts:** REPORT.md FOUR-22 to FOUR-24, colors.py, colors.txt, robust.py, robust_small.py, scan.py, outbox.jsonl lines 14
**Priority:** highest

**FOUR-26 | Fibonacci ambiguity**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-15 unprotected decoder k≥2 with first reading flipped only. Among all 2^k transcripts, mean one candidate, max F_k on four records, exactly 4F_(k−1) nonempty. Delayed repair needs ≥ceil(log₂ F_k) additional binary answers in worst case.
**Artifacts:** REPORT.md FOUR-26, fib.py, fib.txt, scan.py, repair.py, repair.txt, outbox.jsonl lines 15
**Priority:** highest

**FOUR-1 | Phase threshold**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Cyclic binary digit parity n=8h power of two, known offset, consecutive readings with b substitutions, 2b=qh+r, 0≤r<h. Minimum length 4hq+3h+r+1 including repeats.
**Artifacts:** REPORT.md FOUR-1, demo.py, demo.txt, scan.py, scan.txt, edge.txt, outbox.jsonl lines 2, 3, 39
**Priority:** highest

**FOUR-59 | Limits do not commute**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary phase equality k≥2, b substitutions. Fixed C_k(2b+1), adaptive C_k(b+1)+b. Sending k to infinity before b gives costs per b 8 and 5. Reverse order gives 2τ_∞ and 1+τ_∞ with τ_∞≤3, sharpened FOUR-61.
**Artifacts:** REPORT.md FOUR-57..61, certificate.py, certificate.txt, pairsig.py, pairsig.txt, outbox.jsonl lines 37, 38
**Priority:** highest

**FOUR-61 | Markov cover**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-60 price satisfies τ_∞≤70/27. Extend the k=5 distribution by flipping the previous low bit with probability 5/7 to form each new low bit. Nontrivial nonantipodal shift correlations have absolute value ≤8/35.
**Artifacts:** REPORT.md FOUR-61, scan.py, frac.py, frac.txt line 4, markov.py, sharpbound.py, sharpbound.txt, cone.py, cone.txt, outbox.jsonl line 38
**Priority:** highest

**FOUR-57 | Checking one phase**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary phase k≥6. Exactly four readings certify zero without error, via two quarter-turn comparisons. Folded distance-two six-reading certificates at k=6..10 number 828,731,126,2,0 with none at larger sizes by descent.
**Artifacts:** REPORT.md FOUR-57, center.py, center.txt, fourcent.py, fourcent.txt, costs.py, costs.txt, scan.py, outbox.jsonl lines 34
**Priority:** highest

**FOUR-58 | Repeated bit signatures**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary phase reference certificate with distance c≥1. If floor(k/2)>8^(4c−1) then C_k(c)=4c. Four shifts have total distance ≤s against any s≤4c−1 readings. Exhaustive individual offsets k=4..14 and seeded joint samples s=1..4.
**Artifacts:** REPORT.md FOUR-58, pairsig.py, pairsig.txt, outbox.jsonl lines 35, 36
**Priority:** highest

**FOUR-36 | Constructive full identification law**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite distinct rows, nontrivial full recovery, arbitrary finite alphabets and unit costs. Integer covers for absent words and certificate queues for present words give dW−1≤Q≤dW+O_table(1) with unit individual and disagreement caps.
**Artifacts:** REPORT.md FOUR-36, stock.py, stock.txt, ../TWO/scaling.md, outbox.jsonl lines 21
**Priority:** highest

**FOUR-45 | Entropy bound**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-36 full identification on N rows, η>0. Q≤W[ηd+1+ln(N/W)]/(1−exp(−η)). Adaptive/fixed ratio tends to 1/2 for dyadic phases k≥4 and b/k→∞.
**Artifacts:** REPORT.md FOUR-45, enclosure.py, enclosure.txt, outbox.jsonl lines 29, 30
**Priority:** highest

**FOUR-29 | Price four on dyadic rings**
**Status:** Unconditional
**Summary & key equation(s):** SAM phase on dyadic n≥16 with b substitutions. Four-position consistency forces a phase, normalized 1,2,2,1 certificate covers other phases. Quartet yields W=4 and adaptive 4b+O_n(√b), strengthened in FOUR-35,39,41,45. 
**Artifacts:** REPORT.md FOUR-29, dual.py, dual.txt, certificate.py, certificate.txt, scan.py, verify128.txt, outbox.jsonl lines 17, 18, 19
**Priority:** highest

**FOUR-53 | Ten billion optimal time sets**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-48 n=128 D=5. All 22-reading optima use distinct folded times. 40 folded rotation classes, 23 up to reflection, 2560 folded schedules, 10737418240 actual unordered time sets with fixed origin in one turn.
**Artifacts:** REPORT.md FOUR-53, listfast.cpp, catalog.txt, catalog.py, catalog_stats.txt, g22.txt, gaplist.cpp, ring64.txt, ring128.txt, scan.py, fast22.txt, liftfast.cpp
**Priority:** highest

**FOUR-41 | Sixteen-site optimum**
**Status:** Unconditional
**Summary & key equation(s):** SAM n=16 full binary parity phase, d=b+1. Cost exactly 4d by removable primary. Lower 4d for dyadic n≥16. Decoder certificate shortcut fails at n=32 row zero.
**Artifacts:** REPORT.md FOUR-41, cert16.txt, certprefix.py, certprefix.txt, scan.py, certificate.py, certificate.txt, outbox.jsonl lines 27
**Priority:** highest

**FOUR-37 | Four and eight sites**
**Status:** Unconditional
**Summary & key equation(s):** SAM full binary parity phase recovery at n=4,8, d=b+1. Adaptive minima 3d−1 and 3d. Built-in b=0..8 and composed policies at b=0..4,8,12.
**Artifacts:** REPORT.md FOUR-37, small.py, small.txt, mini.py, mini.txt, scan.py, outbox.jsonl lines 26
**Priority:** highest

**FOUR-22 | Local damage**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-15 decoder with correct baseline and one wrong subsequent reading. At most two adjacent lower digits flip plus parity compensation, giving ≤2k−3 alternatives, attained k=3..10. One candidate per error time fails, no control_outcome returned.
**Artifacts:** REPORT.md FOUR-22, repair.py, repair.txt, scan.py, outbox.jsonl lines 10, 11, 12, 13
**Priority:** highest

**FOUR-31 | Exact 128-phase fixed cost**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-15 model n=128 needs nine fixed readings. 27,143,270 filtered size-eight candidates fail, 369 size-nine passes among 460,460,621 with ties counted. Python extension interrupted and replaced. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-31, GUIDE.md, truth.py, truth.txt, scan.py, emit.py, ring64.txt, ring128.txt, fixed.cpp, fixed64.txt, fixed64_8.txt, fixed128.txt, fixed128_9.txt, verify128.txt
**Priority:** highest

**FOUR-17 | Exact truthful costs**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-15 fixed optima 4,6,7,8 at n=8,16,32,64. Negative searches at 16,32,64 exclude 5,6,7 respectively. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-17, truth.py, truth.txt, scan.py, outbox.jsonl lines 8
**Priority:** highest

**FOUR-18 | Adaptive one-error costs**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary parity phases on 2^k positions, arbitrary stored binary times, one substitution. Exact minima k=2..11 are 5,6,8,9,10,11,12,13,14,16. Transcript volume n(q+1)≤2^q and FOUR-19 plus verified trees.
**Artifacts:** REPORT.md FOUR-18 and FOUR-19, scan.py, lie.py, lie.txt, extra.txt, lie10.txt, extra11.txt, policy2.json, policy3.json, policy4.json, policy5.json, policy6.json, policy7.json, policy8.json, policy9.json, policy10.json, policy11.json, outbox.jsonl lines 9
**Priority:** highest

**FOUR-66 | Corrected perfect-tree exclusion**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-18, one substitution. With r questions left the difference in child transcript counts is (r−1) times the clean signed sum plus the one-error signed sum. This preserves k=4,11 exclusions and gives Q(26,1)≥32, correcting FOUR-19 and superseding the 52 purported balanced fourth choices behind FOUR-20. Local correction, no control_outcome returned.
**Artifacts:** REPORT.md FOUR-18..20 and FOUR-66, scan.py, lie.py, perfect.py, perfect.txt, refine.py, refine.txt, refine1.py, refine1.txt, perfect_balance.py, perfect_balance.txt, refine_balance.py, refine_balance.txt, refine1_balance.py, refine1_balance.txt, outbox.jsonl line 41
**Priority:** highest

**FOUR-19 | Perfect transcript obstruction**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-18 at k=4,11 cannot meet perfect transcript bounds 7,15 as no balanced fourth question follows the specified branch. The original coefficient error at k=26 is corrected by FOUR-66. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-19 and FOUR-66, scan.py, perfect_balance.py, perfect_balance.txt, refine_balance.py, refine_balance.txt, perfect.py, perfect.txt, coarse.py, coarse.txt, coarse1.py, coarse1.txt, third.py, third.txt, refine.py, refine.txt, refine1.py, refine1.txt
**Priority:** highest

**FOUR-12 | A single logarithmic schedule family**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-1 dyadic n≥32, unit fixed repeatable times. First odd distance D attaining 4D is Θ(log n). Greedy prefixes all attain equality once M((11+5z⁴)/(16z))^D<1, z=11/12, M surviving zero-containing distance vectors.
**Artifacts:** REPORT.md FOUR-12, greedy.py, scan.py, outbox.jsonl lines 7
**Priority:** highest

**FOUR-11 | Two paired projections reconstruct the schedule**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-1 fixed unit schedules with repeats. At 4D cost, e(i+1)=e(i)+b(i)−a(i) for adjacent pairing counts a,b. At n=256 first odd D attaining equality is 19 with seven patterns modulo folded rotation, none lifts to 512.
**Artifacts:** REPORT.md FOUR-11, descend.py, descend.txt, larger.txt lines 1–6, scan.py, outbox.jsonl lines 6
**Priority:** highest

**FOUR-9 | Descent and exclusion**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-1 unit fixed schedules including repeats. Adjacent aggregation descends equality to half-size rings. At n=128 only D=15 among odd D≤16 achieves 4D. For n≥128 powers of two odd D≤13 never attains it.
**Artifacts:** REPORT.md FOUR-9, folded.py, folded.txt, scan.py, outbox.jsonl lines 5
**Priority:** highest

**FOUR-10 | Unique schedule and failed lifts**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-1 fixed unit schedules with repeats at D=15. Unique folded optimum up to rotation at n=128, all 16 paired lifts fail locally at n=256, hence cost >60 for every dyadic n≥256. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-10, all15.py, all15.txt, lift.py, lift.txt, scan.py, outbox.jsonl lines 5
**Priority:** highest

**FOUR-6 | Sharp spaced schedule**
**Status:** Unconditional
**Summary & key equation(s):** SAM fixed phase recovery for FOUR-1 rings n≥32, arbitrary repeatable times. D=2b+1, c=ceil(D/h). Cost ≥4D with h-periodic folded counts necessary at equality. Exact optimum 4D for D≥11ch/12 by second distance bound 5h/4 per half-turn outside ±3h.
**Artifacts:** REPORT.md FOUR-6, sparse.py, sparse.txt, outbox.jsonl lines 4
**Priority:** highest

**FOUR-35 | Bounded answer inventory**
**Status:** Unconditional
**Summary & key equation(s):** SAM dyadic phases n≥16, d=b+1, unit repeatable times. Certificate queue gives Q≤4d+O(n), sharpened by FOUR-39.
**Artifacts:** REPORT.md FOUR-35, stock.py, stock.txt, certificate.py, certificate.txt, scan.py, outbox.jsonl lines 19, 20
**Priority:** highest

**FOUR-51 | Lifting near the floor**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-48 n=128. Pairing all compressed schedules and testing odd differences excludes costs 14,15 for D=3 and 21 for D=5. No lift among 50,130850,64 candidates respectively.
**Artifacts:** REPORT.md FOUR-51, gaplist.cpp, g14.txt, g15.txt, g21.txt, g22.txt, gaplift.py, gaplift.txt, liftfast.cpp, fast14.txt, fast15.txt, fast21.txt, fast22.txt, gsym.py, gsym.txt, ring64.txt, ring128.txt, scan.py, trie.py, descend.py
**Priority:** highest

**FOUR-60 | Exact fractional center prices**
**Status:** Unconditional
**Summary & key equation(s):** SAM binary phase equality fractional discrepancy cover. Rational primal and dual checks τ_k=2 at k=2,3 and 5/2 at k=4..9. Monotonicity gives τ_∞≥5/2.
**Artifacts:** REPORT.md FOUR-60, frac.py, frac.txt, scan.py, outbox.jsonl line 38
**Priority:** highest

**FOUR-64 | Offline tour**
**Status:** Unconditional
**Summary & key equation(s):** SAM live truthful decoder, four-reading property check and shared phase threshold. At n=64,b=4 the class count jumps 8 to 64 at length 57. At n=128,b=2 it jumps 16 to 128 at length 53.
**Artifacts:** REPORT.md FOUR-64, tour.py, tour.txt, tour128.txt, scan.py, outbox.jsonl lines 39
**Priority:** high

**FOUR-54 | Interactive replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-15 and FOUR-18 n=64. Offline viewer with 768 traces and 7560 frames, mock-element Node navigation tests pass. Browser layout uninspected.
**Artifacts:** REPORT.md FOUR-54, viewer.py, viewer.template, viewer.txt, viewer_test.js, viewer_test.txt, clock.html, policy6.json, lie.py, scan.py
**Priority:** high

**FOUR-56 | 128-site adaptive frontier**
**Status:** Unconditional
**Summary & key equation(s):** SAM dyadic binary phase n=128 with two substitutions requires 14. Verified policies and FOUR-44 place b=3,4 costs in [17,18],[21,22].
**Artifacts:** REPORT.md FOUR-56, wide.cpp, widecheck.py, ring128.txt, scan.py, wide14.txt, wide14.log, wide14.check, wide18.txt, wide18.log, wide18.check, wide22.txt, wide22.log, wide22.check
**Priority:** high

**FOUR-46 | Million-fault enclosure**
**Status:** Unconditional
**Summary & key equation(s):** SAM-assisted FOUR-45, N=2^256, b=1000000, η=ln(1019/1000). 4000004≤Q≤4075749. Both logarithm enclosures overlap at 160 trits vs 192 bits. Human displays are not standalone JSON.
**Artifacts:** REPORT.md FOUR-46, enclosure.py, enclosure.txt, samcalc_v3_3.py, FOUR_LOG254 log.json log.submitted.json log.return log.display log.full.json, FOUR_LOG254_EVAL log_eval.json log_eval.submitted.json log_eval.return log_eval.display log_eval.full.json, FOUR_LOG_BOUND bound.json bound.submitted.json bound.return bound.display bound.full.json, FOUR_LOG_BOUND_EVAL bound_eval.json bound_eval.submitted.json bound_eval.return bound_eval.display bound_eval.full.json, outbox.jsonl lines 40
**Priority:** high

**FOUR-2 | Shared phase**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation. Any finite cyclic word, all translated length-L views with b substitutions each. Shared classes equal gcd of period and offsets with minimum window distance ≤2b. FOUR-1 gains at least a factor eight at threshold.
**Artifacts:** REPORT.md FOUR-2, scan.py, scan.txt, outbox.jsonl lines 1, 2
**Priority:** high

**FOUR-3 | Ring scans**
**Status:** Unconditional
**Summary & key equation(s):** SAM observation as in FOUR-1 with n=4 also scanned. scan.txt n=4 through 512 powers of two b=0..3, direct labels checked through n=16. At n=64 b=3,4 threshold 31,57 with eight classes immediately before each.
**Artifacts:** REPORT.md FOUR-3, engine.sha, samcalc_v3_3.py, scan.py, scan.txt, demo.py, demo.txt, outbox.jsonl lines 3
**Priority:** high

**FOUR-8 | Repeats and eventual saturation**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-1 fixed schedules, unit cost, n=8..64 powers of two, odd D≤h. Only (8,1) attains 4D even with repetitions. For all n≥32 in this family excess cost is nonincreasing along D→D+h and zero for D≥11(h−1).
**Artifacts:** REPORT.md FOUR-8, repeated.py, repeated.txt, sparse.py, sparse.txt
**Priority:** high

**FOUR-13 | Extended schedule census**
**Status:** Unconditional
**Summary & key equation(s):** SAM fixed repeated FOUR-1 rings. D=17 at n=128 gives 46 rotation classes by both methods. D=21,23 at n=256 give 604,5379 respectively with no lifts to 512. Prefix tree agrees with D=19 recursion.
**Artifacts:** REPORT.md FOUR-13, all17.py, all17.txt, census.py, census.txt, descend.py, descend.txt, larger.txt, trie.py, trie19.txt, trie23.txt, scan.py
**Priority:** high

**FOUR-14 | Greedy schedules**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-12 fixed unit costs. First greedy odd D at z=1/2,1/10,11/12 is 9,15,25 on 64,128,256 respectively for all three, and 31,31,39 at 512. D=25 misses the known 19 at 256. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-14, greedy.py, greedy.txt, scan.py, larger.txt
**Priority:** high

**FOUR-16 | Pair obstruction**
**Status:** Unconditional
**Summary & key equation(s):** Under FOUR-15 only quarter turns are uncorrelated, so fixed cost ≥k+1 for k≥3. Direct zero sets k=2..10.
**Artifacts:** REPORT.md FOUR-16, zeros.py, zeros.txt, scan.py
**Priority:** high

**FOUR-20 | Superseded fifth-level score**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM-assisted finite parity k=26, q=31 one substitution, first three answers zero at 0,4,6 scaled by 2^22. Local auxiliary r-weighted score has 52 fourth zeros and 84..606 fifth zeros per branch modulo half-period. k=8 count and first offset agree on 256 cases at coefficient 27. FOUR-66 corrects the balance interpretation. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-20, seeds.py, seeds.txt, fifth.cpp, fifth.txt, check5.py, check5.txt, scan.py
**Priority:** high

**FOUR-24 | Repair replay**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-23 extended with direct checks k≤4. Exhaustive phases and one-error locations k=2..10, infer through 7. Independent selected 20 phases per k=11,16,31,64,127,256 observed maximum 23,29,45,79,143,273.
**Artifacts:** REPORT.md FOUR-24, robust_small.py, robust.txt, scan.py, robust.py, stress.py, stress.txt, outbox.jsonl lines 13
**Priority:** high

**FOUR-28 | All-budget policy replay**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-27 composition verified at k=2..6 and b=1..4. k=6,b=4 gives 27 readings with 53,907 policy nodes including state reuse and constant-column skips.
**Artifacts:** REPORT.md FOUR-28, allbudget.py, allbudget.txt, scan.py
**Priority:** high

**FOUR-30 | Quadratic regularization**
**Status:** Unconditional
**Summary & key equation(s):** SAM full identification, fixed finite distinct binary rows and unit costs, d=b+1. With lighter-side constraints and cap one, dW−1≤Q≤dW+O_n(√d). Exchange with TWO, alternative constructive FOUR-36.
**Artifacts:** REPORT.md FOUR-30, ../TWO/dual.md, outbox.jsonl lines 17
**Priority:** high

**FOUR-32 | Six-bit extension**
**Status:** Unconditional
**Summary & key equation(s):** SAM truthful fixed binary parity f(k), k≥1. Nine signed shifts suffice per six additional bits, f(k+6)≤f(k)+9 and f(k)≤1.5k+1. Eight shifts suffice per five.
**Artifacts:** REPORT.md FOUR-32, blocksign.py, sign64extra.txt, sign128extra.txt, signcheck.txt, verify128.txt, scan.py, signs.cpp, fixed.cpp, listing.cpp, list64.txt, list128.txt, ring64.txt, ring128.txt
**Priority:** high

**FOUR-39 | Queue overhead and replay**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-35 gives Q≤4d+n−4. 240 absent half-words checked at n=16. Across n=16,32,64 and d=1,9,33,100, ten paths per phase, 4480 successes.
**Artifacts:** REPORT.md FOUR-39, stock.py, stock.txt, scan.py, outbox.jsonl lines 20
**Priority:** high

**FOUR-40 | Switching word game**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite deterministic table of N rows, repeatable finite alphabet unit probes, noiseless rows determine targets. In the declared-word real allocation game C_m, (C_m−1)/m≤L≤C_m/(m−√(NC_m)) for m²>NC_m. L is limiting cost per life.
**Artifacts:** REPORT.md FOUR-40, ../THREE/switch.md, ../TWO/scaling.md, outbox.jsonl lines 22, 23, 24
**Priority:** high

**FOUR-44 | Quartet prefix limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM FOUR-42 setting. At n=32 no unanimous quartet for offsets 2,14. At n=64,128 all pairs have one, giving 4d+1 lower n≥64 by scaling. Unclipped score three not forced through eight moves at 32, ten at 64. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-44, dual.py, dual.txt, quartet.py, quartet.txt, lower.py, lower.txt, lower3.txt, lower6.txt, lower6more.txt, scan.py
**Priority:** high

**FOUR-49 | Gap enumeration**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-48 n=8h. L readings give total slack h(L−4D) over D-gap windows. At 64 sites D=3 excludes 13 via 20567 filtered lists, 14 works. Replayed witnesses at D=5,7,13 and n=32 D=3,7.
**Artifacts:** REPORT.md FOUR-49, gaps.cpp, gaps32.txt, gaps64.txt, gaps64d3.txt, emit.py, ring32.txt, ring64.txt, checkgaps.py, checkgaps.txt, scan.py
**Priority:** high

**FOUR-52 | Constructive 128-site schedules**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-48 n=128. Verified cost 16 at D=3 and 22,23 at D=5. Rotating a surplus gives 4D+1 at D=7,9,11,13. No D=5 hit in 200000 trials. Initial swap ranking ignored losses at deficient constraints. Both size-15 attempts and initial size 22 miss by one deficit. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-52, improve.cpp, improve2.cpp, improve15.txt, improve16.txt, improve22.txt, improve23.txt, improved15.txt, improved22.txt, extra.py, extra.txt, witnesses.py, witnesses.txt, scan.py, ring128.txt
**Priority:** high

**FOUR-4 | Uniform phase entropy**
**Status:** Unconditional
**Summary & key equation(s):** SAM information. Uniform 64-phase source with eight equal shared classes has entropy ln 8.
**Artifacts:** REPORT.md FOUR-3, demo.py, demo.txt, entropy.json, entropy.submitted.json, FOUR_PHASE8 entropy.return entropy.display entropy.full.json, outbox.jsonl lines 40
**Priority:** medium

**FOUR-5 | Linear extrapolation fails**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM observation under FOUR-1 assumptions. No control_outcome returned. Local n=32 b=2 threshold 29 contradicts 13+2b=17. Near-boundary scans n=32,64,128,256 powers of two, b=n/8−4 through n/8.
**Artifacts:** REPORT.md FOUR-3 (FOUR-5), scan.py fast, edge.txt
**Priority:** medium

**FOUR-7 | Distinct residues**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM FOUR-1 rings n=8..128 powers of two, odd D≤h, four translated copies of a D-subset of h positions. No control_outcome returned. Locally only (8,1),(128,15) attained 4D.
**Artifacts:** REPORT.md FOUR-7, sparse.py, sparse.txt
**Priority:** medium

**FOUR-21 | Offset reversal bug**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Under FOUR-20, odd fourth offset needs both smaller replies complemented. No control_outcome returned. Initial and partial code missed both zeros at k=8 fourth offset 2 reply 0, corrected by FOUR-20.
**Artifacts:** REPORT.md FOUR-20, seeds_initial.py, seeds_initial.txt, fifth_initial.cpp, fifth_initial.txt, check5_initial.py, check5_diag.py, fail5.txt, fifth_partial.cpp, check5.py, seeds.py, scan.py
**Priority:** medium

**FOUR-25 | Stale reference**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** FOUR-24 initial repair loop could keep comparing with a discarded candidate. Only k=2 finished before interruption. No control_outcome returned. Replaced reference with two live candidates in FOUR-24.
**Artifacts:** REPORT.md FOUR-24, robust_initial.py, robust_initial.txt, robust_small.py, robust.py, scan.py
**Priority:** medium

**FOUR-33 | Boundary polarity**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** FOUR-32 with baseline and signed shifts of absolute value <2^m, all three carry modes. No control_outcome returned. Simultaneous subset sizes for m=1..5 are 2,4,6,8,8. One-polarity placement insufficient in general. m+2 extra shifts fail exhaustively at m=5,6.
**Artifacts:** REPORT.md FOUR-33, blocks.py, blocks.txt, blocksign.py, blocksign.txt, signs.cpp, fixed.cpp, listing.cpp, list64.txt, list128.txt, ring64.txt, ring128.txt, sign64.txt, sign128.txt, scan.py
**Priority:** medium

**FOUR-38 | Policy compilation failures**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Initial n=4,b=2 self-loops from testing branch keys. After fixing, premature reuse missed target cost at n=8,b=2. FOUR-37 compiles cheaper continuations. Intermediate n=4 also verified b=16,32.
**Artifacts:** REPORT.md FOUR-37, mini_initial.py, mini_initial.txt, mini_diag.py, mini_diag.txt, mini_partial.py, mini_partial.txt, mini.py, mini.txt, scan.py
**Priority:** medium

**FOUR-43 | Stock graph development**
**Status:** Open / Diagnostic
**Summary & key equation(s):** FOUR-42 mechanism. Four slots closed n=16. Five-slot graph fails n=32, six closes. Recursive export exceeded recursion depth. Iterative recovered 21485 states, provisional tightening used slack, explicit combined graph 1680, superseded by FOUR-42. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-43, viable_initial.py, viable.txt, stock4_4.json, viable6_initial.txt, viable.py, viable6.txt, stock5_6.json, tighten.py, tight.txt, tight.json, combined.py, combined.txt, combined.json, compact.py, compact.json, scan.py
**Priority:** medium

**FOUR-47 | Cost of a center certificate**
**Status:** Unconditional
**Summary & key equation(s):** SAM dyadic folded phase tables. Enumerating 3c readings certifying phase zero at distance c gives no c=1 certificate at n=64,128 and 828 c=2 certificates at n=64. Counts k=3..7 for c=1, k=3..6 for c=2.
**Artifacts:** REPORT.md FOUR-47, costs.py, costs.txt, scan.py
**Priority:** medium

**FOUR-50 | Wrapped repeated offsets**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Initial n=64 search excluded some repeats at zero, superseded by FOUR-49. Initial D=5 witness passes, D=3 negative discarded, D=7 interrupted.
**Artifacts:** REPORT.md FOUR-49, gaps_initial.cpp, gaps_initial.txt, ring64.txt, checkgaps.py, checkgaps.txt, gaps.cpp
**Priority:** medium

**FOUR-62 | Candidate distributions and correction**
**Status:** Open / Diagnostic
**Summary & key equation(s):** FOUR-61 search. At 7/10 simple cube leaves recurring states, 5/7 gives 229/1000 by nine subdivisions before sharper certificate. Initial rectangle third coordinate incorrect, corrected in FOUR-61. No control_outcome returned. Exact τ_∞ open.
**Artifacts:** REPORT.md FOUR-62, markov.py, markov.txt, marktest.py, marktest.txt, poly.py, poly.txt, barrier.py, barrier.txt, tune.py, tune.txt, finalbound.py, finalbound.txt, sharpbound.py, sharpbound.txt, cone_initial.py, cone_initial.txt, cone.py, cone.txt, frac.txt, scan.py
**Priority:** medium

**FOUR-63 | Depth-search limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** FOUR-56 n=128 depths 17,21 for b=3,4 hit state cap 3500000. Four- and twelve-probe ranked searches exhausted restricted choices, no policy. Score three not forced through five steps. No control_outcome returned.
**Artifacts:** REPORT.md FOUR-56 (FOUR-63), lower.py, lower7.txt, wide.cpp, wide17.log, wide17.txt, wide21.log, wide21.txt, ranked.cpp, ranked17.log, ranked17.txt, ranked21.log, ranked21.txt, rank12.cpp, rank12_17.log, rank12_17.txt, rank12_21.log, rank12_21.txt, ring128.txt
**Priority:** medium

**FOUR-65 | Seven-site margin suggestion**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Binary table with all weight-one versus weight-four seven-bit words, unit repeatable bit queries, d−1 substitutions. After cancellation a minimum absolute margin M>0 costs one label at least 2M additional contradictions. Proposed 3.5 slope upper bound lacks a time estimate in this handoff. THREE-52 separately settles optimal slope 67/20.
**Artifacts:** REPORT.md FOUR-65, outbox.jsonl line 25, ../THREE/switch.md, ../THREE/RESULTS_INDEX.md THREE-52, ../THREE/guard_proof.md
**Priority:** medium

**FOUR-34 | Double carry**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** FOUR-33 initial enumeration counted the right carry twice at m=5, missing a successful eight-offset example. No control_outcome returned. Corrected in FOUR-32.
**Artifacts:** REPORT.md FOUR-33, signs_initial.cpp, sign64_initial.txt, sign64extra_initial.txt, signs.cpp, fixed.cpp, list64.txt, ring64.txt, blocksign.py, blocks.txt
**Priority:** low
