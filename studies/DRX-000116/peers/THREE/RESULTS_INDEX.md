**THREE-189 | Exact number of maximal reports before choosing a suffix**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, q labeled thresholds with independent integer displacements and b≥1 bit errors, arbitrary finite population. Worst number of undominated residual profiles equals Σ over j=0..b binom(min(q,b+j),j)+Σ over i=1..q binom(min(q−i,2b),b). Linear increments binom(2b,b) beyond 2b, giving 2q for one error and q≥1. Ordered outer and nested inner intervals attain it.
**Artifacts:** REPORT.md THREE-189, dominate.md, dominate.py, dominate.log, covercheck.py, covercheck.log, covercheck.err, outbox.jsonl line 135
**Priority:** highest

**THREE-181 | Sharp universal first-message bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-177 at q preliminary tests. At most floor(3q/2)+1 symbols attain optimal capacity by base count followed by inspection of at most two selected bits. Worst inventory needs this many even for arbitrary deterministic encoding. All multisets through q=7 passed selected profile tests, through five also all labeled branch checks. No control_outcome returned.
**Artifacts:** REPORT.md THREE-181, inventory.md, message.md, arm.py, arm.log, assemble.py, assemble.log, assemble_test.log, tariff.py, hardware.py, jitter.py, samcalc_v3_1.py, outbox.jsonl lines 128,131
**Priority:** highest

**THREE-177 | Exact price list for arbitrary radius inventories**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM, arbitrary independent integer displacements in one preliminary group, one shared bit reversal, seven sharp adaptive singles. Base 12, standalone radii 2…5 add 12−2d. Pair 6…8 with sharp then ones, nines with remaining ones. Pairs add 12−2d at base radius d. For remaining sharp,ones,nines,10…13 counts a,b,s,t add 10a+9b plus (47). Radii ≥14 irrelevant.
**Artifacts:** REPORT.md THREE-177–180, inventory.md, hardware.md, tariff.py, tariff.log, tariff1.log, price_list.py, price_list.log, inventory.py, inventory.log, assemble.py, assemble.log, samcalc_v3_1.py, outbox.jsonl line 130
**Priority:** highest

**THREE-184 | Minimum encoding for fully covered mixed banks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, independent integer displacements, one wrong bit total, seven sharp adaptive follow-ups, m bases of radii 0..5, r of these radius zero or one. Exactly r guards of radii 6..9 with no more nines than radius-one bases and h sixes. Capacity 12(m+1)−2Σ base radii requires and admits m+1+2r−h first symbols even optimizing centers and deterministic encoders.
**Artifacts:** REPORT.md THREE-184, covered.md, inventory.md, message.md, fullalphabet.py, fullalphabet.log, fullalphabet.err, hardware.py, arm.py, jitter.py, samcalc_v3_1.py
**Priority:** highest

**THREE-185 | Locality for every fixed ordered continuation**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered search. For q labeled first tests with independent integer threshold displacement intervals, b≥1 shared errors, adaptive fixed finite sequence of sharp batches with fresh capacity M, failure has a contiguous witness of at most (2b+1)M ranks with ≤2b contained tests. Fixed-parameter verification takes O(q+N) unit operations.
**Artifacts:** REPORT.md THREE-185, windows.md, windows.py, core.py, finite.py, batches.py, outbox.jsonl line 133
**Priority:** highest

**THREE-188 | Inventory price from short chains**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-185, symmetric integer radii, arbitrary placement, h=3b+2 sharp singles for b=1,2. With a sharp and c radius-one tests, capacity 4+2c+3a+K where K counts cheapest purchases within budget a, one offer floor((2d−1)/3) per radius d≥2 plus unlimited offers at 2b+1. Extended by THREE-190.
**Artifacts:** REPORT.md THREE-188, windows.md, windows.py, windows_5_1.txt, windows_8_2.txt, change.py, change.log, change.err, change_demo.log, core.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 134
**Priority:** highest

**THREE-190 | One winning profile and 2b+1 losses certify an inventory law**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-188 extended to integer b≥1 and h=3b+2. If four central b with triplets of decreasing allowances to zero on both sides fit and the k=0..2b centered chains of wings.md lose, the capacity formula (52) holds and every 3k+5 window must and need only contain ≥k+1 tests for those k. Both hypotheses verified for b=1..6. No control_outcome returned.
**Artifacts:** REPORT.md THREE-190, wings.md, wings.py, wings.log, wings.err, windows.md, change.py, core.py, finite.py, batches.py
**Priority:** highest

**THREE-182 | Implicit drifting bank reads 4099 trits**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-177, counts (3u,2u,u,u,u,u) at radii (0,1,4,7,9,13). At u=3^4096 capacity 56u+12, first alphabet 11u+1. At most 36 explicit ranks. 40 seeded simulations and report-only replays at each of 11 and 4099 trits. No control_outcome returned.
**Artifacts:** REPORT.md THREE-182–183, implicit.md, inventory.md, field.py, field8.log, bank8.json, bank8.log, field4096.log, bank4096.json, bank4096.log, instant.py, instant8_replay.log, instant_replay.log, instant4096.log, jitter.py, tariff.py, samcalc_v3_1.py, outbox.jsonl line 132
**Priority:** highest

**THREE-183 | Constant number of integer operations for implicit addressing**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-182 for any radius histogram. Monotone label map and common-sign simulated threshold map split into boundedly many affine progressions on the two parities. Direct division inverts either. Same 40 simulated dialogues on 4099 trits took median 2.81622 s for binary search and 0.008062 s for inverse across three trials excluding generation of word and bank. No control_outcome returned.
**Artifacts:** REPORT.md THREE-183, implicit.md, instant.py, instantcheck.py, instant_times.log, field.py, fieldcheck.py, assemble.py, hardware.py, jitter.py, tariff.py, samcalc_v3_1.py, outbox.jsonl line 132
**Priority:** highest

**THREE-174 | Minimal first-message alphabet**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-171 at n sharp and n guards of radii 6,7,8, h of radius six. At full capacity 12(n+1), deterministic encoding requires and suffices with 3n+1−h symbols. Direct mixed feasibility check, all 3279 lists through n=7 and raw patterns through n=3. No control_outcome returned.
**Artifacts:** REPORT.md THREE-174, message.md, hardware.md, arm.py, arm.log, core.py, finite.py, batches.py, jitter.py, samcalc_v3_1.py, outbox.jsonl lines 124–125
**Priority:** highest

**THREE-175 | Two weights and three local bins**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-174 for a common radius seven or eight. Twice sharp yes count plus guard yes count is optimal. At radius six this counter still works. Tested n=1…9, all three common radii and 37152 dialogues, plus eight selected labels at n=3^4096 and radius seven. No control_outcome returned.
**Artifacts:** REPORT.md THREE-175, message.md, tag.py, tag.log, tagcheck.log, jitter.py, samcalc_v3_1.py, outbox.jsonl line 124
**Priority:** highest

**THREE-169 | Three short windows replace raw enumeration**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM with independently displaced integer tests, arbitrary radii, one wrong bit and seven sharp follow-ups. Sliding coverage at lengths 13,21,29 exactly decides labeled feasibility. Radius ≥14 never helps, sharp at 13. No control_outcome returned for 4000 seeded cases and pair scans.
**Artifacts:** REPORT.md THREE-169–171, hardware.md, hardware.py, hardwarecheck.py, hardwarecheck.log, hardware.log, jitter.py, samcalc_v3_1.py, outbox.jsonl line 119
**Priority:** highest

**THREE-171 | A test useless alone can protect another**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-169 with n≥1 sharp tests and r,s,t tests of radii 6–8,9,10–13 respectively. Optimum 12(n+1) for r≥n, otherwise 10n+12+min(2n,2r+s+t,n−1+r+s,n+r+floor(s/2)). Tested 4048 parameter tuples. No control_outcome returned.
**Artifacts:** REPORT.md THREE-171, hardware.md, hardware.py, hardware.log, hardwarecheck.py, hardwarecheck.log, jitter.py, samcalc_v3_1.py, outbox.jsonl lines 118–121
**Priority:** highest

**THREE-186 | Eventual linear growth on any inventory ray**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-185 with integer symmetric radii, arbitrary placement and allowed spares. For nonnegative integer inventories e+n c capacity obeys A(n+P)=A(n)+R eventually for integers P>0,R≥0. Finite forbidden factors give semilinearity and the monotone envelope has one slope.
**Artifacts:** REPORT.md THREE-186, windows.md, windows.py, outbox.jsonl line 133
**Priority:** highest

**THREE-108 | All polynomial coefficients**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For each fixed k≥0 under adaptive ordered binary thresholds and up to k arbitrary lies, 2^t/N(t,k)=Σ_(i≤k)c_i V_t(k−i)+Oη(2^(−(1−η)t)) for every η>0. Constants c_0=1, c_1=γ, later coefficients defined by limits.
**Artifacts:** REPORT.md THREE-108–112, all_orders.md, many_errors.md, oscillation.md, outbox.jsonl lines 78–80
**Priority:** highest

**THREE-120 | Nonconstant periodic remainder**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-115, d=2−2/M. After subtracting dt, the squared log term, μ log t and a constant, p_t differs from the explicit nonconstant P(log_M(dt)) by O(t^(−δ/3)). μ and P defined in (18M) and accompanying formulas.
**Artifacts:** REPORT.md THREE-120, periodic_price.md, multicount.md, outbox.jsonl line 84
**Priority:** highest

**THREE-140 | One integer square root sets the minimum budget**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus ordered one-flip planner, two nonempty batches then seven individual thresholds. At t=floor(√(37n/80))≥55851 the exact minimum is t+5 or t+6. Smaller populations use THREE-139a and the transition. 12 trits take 501 tests. At 4338 trits t+6 is needed, later batch larger by 43.
**Artifacts:** REPORT.md THREE-140, optimum.md, minimum.py, minimum12.log, minimum113.log, minimum4338.log, budget7.py, budget113.log, budget4338.log, best.log, instrument.py, wave.py, tiles7.py, core.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** highest

**THREE-125 | Fibonacci tilings classify all optimal first batches**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, q≥1 simultaneous ordered binary thresholds then seven single binary thresholds, at most one wrong bit total. Maximum 10q+12. All rank-threshold sets shift disjoint adjacent pairs of 10k+1 by (+1,−1), counting Fibonacci(q+1).
**Artifacts:** REPORT.md THREE-125, layouts.md, tiles7.py, tiles7.log, tiles7demo.log, core.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 92
**Priority:** highest

**THREE-157 | One square root chooses the schedule**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-154 with m_j=j²+2 for j=1,…,k, p=3. At every k≥18 one optimal split is floor √(4k+15)−2. At k=3^4096 take 2·3^2048−2. This gives the order implicitly.
**Artifacts:** REPORT.md THREE-157–159, marginal.md, scheduling.md, squareorder.py, square_table.log, square100.log, square4096.log, cutoffcheck.py, cutoffcheck.log, orderfast.py, samcalc_v3_1.py, outbox.jsonl lines 113–114
**Priority:** highest

**THREE-74 | Universal signed balancing**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Finite ordered X with specified joint law of X and T additive bit errors independent of strategy. Signed charge crossing with constants permitted. Competing density E R≤1−Σπ_i². Against any adaptive binary questions expected positive posterior surprise regret <0.805 nats. No control_outcome returned.
**Artifacts:** REPORT.md THREE-74, analytic.py, analytic.log, spectrum.py, spectrum.log, samcalc_v3_1.py, outbox.jsonl lines 53–55
**Priority:** highest

**THREE-96 | Clipping inside the protected set**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM with SAM recurrence. THREE-91 hypotheses with L=min(b+1,k) remove the low tail and allow discrepancy budget a_0 min(t/2, floor(√(2k+1))+2). For uniform 4096 trits with 14999 iid 1/10 changes possible, k=2005,b=1253,L=1254 guarantees mean error <7.963515e−40 and exact recovery through any 1253 changes.
**Artifacts:** REPORT.md THREE-96, selfcap.py, selfcap.log, alarm.py, guard.py, tilt.py, risk.py, samcalc_v3_1.py, outbox.jsonl line 67
**Priority:** highest

**THREE-176 | Depth 26 bound**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM plus C++17, one bit reversal and one adaptive order. 2.337633<γ<2.339818 by THREE-43 at depth 26, d=9, S=3481/320 and slopes 2.338490,2.338083. 2287379 retained rows, 103124682332 final transient bytes. Overlap at depth 21 matched. No control_outcome returned.
**Artifacts:** REPORT.md THREE-176, block.cpp, block21.log, block21.trace, block26.log, block26.trace, blockmerge.py, weighted.py, weighted26.log, reader26.py, reader26.log, merge26.log, depth.log, rows.log, tiles23.log, stream25.log, stream.cpp, strategy.py, endpoint.py, binary.py, core.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 126
**Priority:** highest

**THREE-48 | Eight trits with one extra reading**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed_readings. Eight trits and one binary error, primary channel 0. Depth 17 optimal with channel 7 available once, delayed until step 10. Replay covers 118098 transcripts for 6561 words, 278 alternate nodes. No control_outcome returned.
**Artifacts:** REPORT.md THREE-48, pivot8.py, pivot8.log, wider.py, wider.log, pivot8_7_8.json, pivot8_7_9.json, pivot8_7_10.json, play8.py, play8.log, strategy.py, binary.py, endpoint.py, endpoint.log, depth.log, core.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 33
**Priority:** highest

**THREE-51 | Eight-copy perfect hybrid**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, d=2^m−4 m≥4, k=2^d−d−4 fixed label bits then d+3 ordered questions. AABAABAABBABBABB attains full one-lie bound. Rank-only decoding forces j=2^(r−1)−n−(r−1)i.
**Artifacts:** REPORT.md THREE-51, traceperfect.py, traceperfect.log, perfect.py, perfect.log, grammar.py, grammar.log, outbox.jsonl line 35
**Priority:** highest

**THREE-47 | A single alternate reading**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed_readings binary thresholds, one flip, primary channel 0. At n=3 depth 8 either second channel needs 4 uses on some path and 8 nodes total. At n=4 depth 10 channel 3 needs just one use (3 nodes); channels 1 and 2 need two. Local replay only, no control_outcome returned.
**Artifacts:** REPORT.md THREE-47, alternate.py, alternate.log, alt4_3.json, rareview.py, rareview.log, threeviews.py, threeviews.log, rare3_1_4.json, rare3_1_5.json, rare3_1_6.json, rare3_1_7.json, rare3_1_8.json, rare3_2_4.json, rare3_2_5.json, rare3_2_6.json, rare3_2_7.json, rare3_2_8.json, rare4_1_2.json, rare4_2_2.json, rare4_3_1.json, rare4_3_2.json, core.py, endpoint.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 32
**Priority:** highest

**THREE-46 | One saved question**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed_readings, any fixed pair available, one incorrect threshold answer. Exact depths 8 for n=3 and 10 for n=4 versus 9 and 11 on one channel. Local full replay, no control_outcome returned.
**Artifacts:** REPORT.md THREE-46, channels.py, channels.log, policy3_01_8.json, policy3_02_8.json, policy3_12_8.json, policy3_012_8.json, policy4_01_10.json, policy4_02_10.json, policy4_03_10.json, policy4_12_10.json, policy4_13_10.json, policy4_23_10.json, endpoint.log, samcalc_v3_1.py, outbox.jsonl line 31
**Priority:** highest

**THREE-44 | 23-level finite interval**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. One adversarial error in adaptive ordered binary thresholds. 2.33510<γ<2.34357 from occupancy-weighted finite inequalities, sharpening THREE-43. Basic interval (2.32070,2.36423).
**Artifacts:** REPORT.md THREE-39–44, tiles.cpp, tiles, tiles23.log, tiles23.trace, reduce.py, merge.py, rows.log, depth.log, merge23.log, estimate.py, bound20.py, bound23.log, weighted.py, weighted23.log
**Priority:** highest

**THREE-43 | Occupancy-weighted certificate**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary ordered one lie γ in (2.33341,2.34715) from depth 22 with exhausted-end cap S=34209/3200 and affine intercept absorption. Refines THREE-42.
**Artifacts:** REPORT.md THREE-43, weighted.py, weighted22.log, merge22.log, depth.log; endpoint records THREE-42
**Priority:** highest

**THREE-42 | Compressed monotone frontiers**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered one-lie thresholds. Concatenate inherited rows and split corners. Height 21 and 22 certificates give (2.29838,2.37775) and (2.30871,2.36891). Both height-20 implementations agreed with envelope.log. No control_outcome returned.
**Artifacts:** REPORT.md THREE-42, stairs.cpp, stairs, stairs20.log, stairs20.trace, stairs22.log, stairs22.trace, tiles.cpp, tiles, tiles20.log, tiles20.trace, envelope.log, reduce.py, merge.py, merge22.log, estimate.py, bound20.py, bound22.log, depth.log, rows.log
**Priority:** highest

**THREE-41 | Effective convergence rate**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one lie in r adaptive ordered binary thresholds. |δ_r−γ|=O(log²(r)/r) via promoting exhausted ends after a short prefix. Extends THREE-40 and settles an upper rate in THREE-40c.
**Artifacts:** REPORT.md THREE-37–41, outbox.jsonl lines 29–30
**Priority:** highest

**THREE-40 | Limiting cost of one wrong threshold answer**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Maximum ordered population identifiable by r adaptive binary thresholds with at most one flip is 2^r/(r+1+γ+o(1)), with 2.27865<γ<2.39444. Replacing extreme candidates gives uniform one-sided comparison sup_{r≥t} δ_r≤δ_t+O(log²(t)/t), resolving existence left open in THREE-39.
**Artifacts:** REPORT.md THREE-37–40, replace_check.py, replace_check.log, endpoint.py, depth.log, bound20.log, outbox.jsonl lines 27–28; finite interval evidence THREE-39c
**Priority:** highest

**THREE-39c | Depth-20 certificate**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, binary thresholds with one shared lie. Limiting excess in (2.27865,2.39444) by affine frontier bounds and high-pivot count. Extends THREE-39a,b.
**Artifacts:** REPORT.md THREE-39, rows.cpp, rows, rows.log, depth.cpp, depth, depth.log, triangle.cpp, triangle, triangle.log, triangle.trace, envelope.cpp, envelope, envelope.log, envelope.trace, merge.py, merge.log, bound20.py, bound20.log
**Priority:** highest

**THREE-37 | Pivot counting**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For r adaptive binary thresholds, one flip, floor(2^r/(r+136))≤N_r≤floor(2^r/(r+1)). Discarding high pivots costs O(nt²/2^t) at height t. Truncated calculation yields losing deficit ≤50.951(n−1).
**Artifacts:** REPORT.md THREE-37,39, defect.py, defect.log, endpoint.log, depth.log, outbox.jsonl lines 23–25
**Priority:** highest

**THREE-32 | Exact count conservation**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic. M≥2 ordered count labels, r≥1, z integer. F=(1+t)^r/(1−t)^(z+1−r) equals sum over y of t^|x−y| F(r−1,z−degree(y)) at every x. Nonnegative children z≥r. Includes binomial and offset weights and supersedes the two sufficient binomial variants.
**Artifacts:** REPORT.md THREE-32, balance.py, balance.log, volume.py, samcalc_v3_1.py, outbox.jsonl lines 18–20
**Priority:** highest

**THREE-28 | Many-round capacity with endpoint correction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Fixed b≥1 arbitrary shared flips, R→∞, ordered threshold batches M_j−1≥1 with interbatch feedback. N ~ b! product M_j /(sum 2(1−1/M_j))^b. Adaptive balancing replaces THREE-29.
**Artifacts:** REPORT.md THREE-28–31, outbox.jsonl lines 14–17, cleanup.py, cleanup.log, protect.py, protect.log, samcalc_v3_1.py
**Priority:** highest

**THREE-26 | Gap allocation and growing-round capacity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Ordered thresholds in R≥1 adaptive batches of prescribed widths q_j, b≥1 shared flips. If b sum 1/(q_j+1)→0, N ~ product(q_j+1)/V_R(b) even with growing R,b. Variation gaps give finite sufficient population.
**Artifacts:** REPORT.md THREE-26, lead_snapshot.md, gap.py, gap.log, fast.py, volume.py, samcalc_v3_1.py, outbox.jsonl lines 12–13
**Priority:** highest

**THREE-23 | Growing adversarial allowance**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed positive R feedback batches, Q=min width→∞, b=o(Q) shared flips. N ~ product(q_j+1)/V_R(b) by variation grouping and radial discrepancy.
**Artifacts:** REPORT.md THREE-23, growing.py, growing.log, volume.py, samcalc_v3_1.py, outbox.jsonl line 11
**Priority:** highest

**THREE-20 | Two-lie order classification**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Fixed h≥1, other batch q→∞, two shared flips. Last slope wins exactly at 4,5,6,10 and ties at 1,2. Local graph and integer certificate checks h=1..87, no control_outcome returned.
**Artifacts:** REPORT.md THREE-13,15,19,20, twolie.py, twolie.log, tail2.py, tail2.log, inverse.py, inverse.log, periodic.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 10
**Priority:** highest

**THREE-16 | Unique one-lie slope reversal**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, two batches, one arbitrary flip shared, fixed h≥1 and q→∞. Width h has larger capacity slope last only at h=3, ties at h=1, wins first otherwise. Local integer checks returned no control_outcome.
**Artifacts:** REPORT.md THREE-16, orderlaw.py, orderlaw.log, periodic.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 7
**Priority:** highest

**THREE-17 | Energy bound for batch order**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed b,h≥1 shared flips and small width respectively, q→∞. If c=(h+1)/(2b²+2b+1) satisfies c²>4b(floor(h/(2b+1))+1), h last has slope ≤c with equality iff c integral, h first exceeds c.
**Artifacts:** REPORT.md THREE-13,15,17
**Priority:** highest

**THREE-15 | Fixed first width harmonic weights**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Fixed h≥0 first thresholds, q second, b≥1 shared flips. Capacity q sum(K^-1 1)+O(1) for K_ij=(2b+1−2|i−j|)_+. Native enclosures contained exact solutions h=3,4 b=1, no control_outcome returned.
**Artifacts:** REPORT.md THREE-15, slopes.py, slopes.log, readback.py, readback.log, samcalc_v3_1.py, THREE_SLOPE3 slope3.json slope3.submitted.json slope3.submit slope3.return.json, THREE_SLOPE4 slope4.json slope4.submitted.json slope4.submit slope4.return.json, outbox.jsonl line 6
**Priority:** highest

**THREE-14 | Batch order reversal**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one shared flip. Widths (3,q),(4,q) give slopes 10/11,10/9 while reversed both give 1. Local permutation scan widths 1..5, two or three batches, b=1,2. No control_outcome returned.
**Artifacts:** REPORT.md THREE-14–15, order.py, order.log, slopes.py, slopes.log, periodic.py, finite.py, batches.py, outbox.jsonl line 6
**Priority:** highest

**THREE-13 | Eventual affine periodicity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered binary thresholds, fixed b≥1 flips and fixed finite tail of feedback batches. First width capacity satisfies N(q+p)=N(q)+g eventually. Tail (3,3), b=2 gives p=6,g=5 for q≥10.
**Artifacts:** REPORT.md THREE-13, periodic.py, periodic.log, finite.py, batches.py, samcalc_v3_1.py
**Priority:** highest

**THREE-12 | Exact arbitrary finite feedback**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For finite nonnegative integer batch widths and shared b≥0 flips, ordered residual sequences give necessary and sufficient recursion resolving THREE-11. Local comparison with two-batch algorithm agreed 108 times, no control_outcome returned.
**Artifacts:** REPORT.md THREE-12, finite.py, finite.log, batches.py, samcalc_v3_1.py, outbox.jsonl line 5
**Priority:** highest

**THREE-07 | Shared lie capacity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered binary thresholds, fixed R≥1 feedback batches, fixed b≥0 arbitrary flips total. As minimum prescribed batch width grows N ~ product(q_j+1)/sum_j 2^j binom(R,j)binom(b,j). Fresh budgets instead give product(floor(q_j/(2b+1))+1).
**Artifacts:** REPORT.md THREE-07, volume.py, volume.log, samcalc_v3_1.py packed_product, mappings.txt, outbox.jsonl line 4
**Priority:** highest

**THREE-06 | Count sufficiency and two batches**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered thresholds and shared b flips. Count distance |x−t| simultaneously attained by sorted replies. Final exact cost sums r_i+r_j+1 over consecutive surviving pairs. Two-batch capacity uses suffix of 2b multiplicities.
**Artifacts:** REPORT.md THREE-06, batches.py, batches.log, samcalc_v3_1.py bounded_replies, outbox.jsonl line 3
**Priority:** highest

**THREE-01 | Bundling dominates fixed thresholds**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered search on finite candidates with q fixed binary thresholds, b arbitrary flips and e marked erasures. Repeating every D=2b+e+1 th sorted question D times weakly improves each truth’s worst inclusion-monotone list loss.
**Artifacts:** REPORT.md THREE-01, outbox.jsonl line 2, robust.py bundle and lists, robust.log, mappings.txt, samcalc_v3_1.py bounded_replies
**Priority:** highest

**THREE-02 | Robust partition equivalence**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, THREE-01 assumptions, any nonnegative prior of positive mass and worst list length per truth. Exactly K=min(n,1+floor(q/D)) blocks suffice. Noiseless adaptive depth r corresponds to min(n,2^r) blocks.
**Artifacts:** REPORT.md THREE-02, outbox.jsonl line 1, robust.py plan, robust.log, samcalc_v3_1.py decision_tree
**Priority:** highest

**THREE-54 | Switching orders at eleven trits**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed_readings plus C++17. All words, one wrong binary threshold. At widths 8 and 11 reach 17 and 22, independently checked 118098 and 4074381 transcripts. Basis tested against 500 words each width 8,11,14. No control_outcome returned.
**Artifacts:** REPORT.md THREE-54, samcalc_v3_1.py, largebasis.py, largebasis.log, basis8.txt, basis11.txt, basis14.txt, many.cpp, manyverify.cpp, manyverify, many8.bin, many11.bin, many8.log, many11.log, check8.log, check11.log, depth.log, outbox.jsonl line 41
**Priority:** highest

**THREE-56 | Compress policies by departures from balance**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17. One-error policies at 8 and 11 trits, stable ascending final threshold ties. 11 and 569 exceptional choices occupy 33 and 1478 bytes given decoder and dimensions. Local byte round trips, no control_outcome returned.
**Artifacts:** REPORT.md THREE-56, many.cpp, manyverify.cpp, manyverify, codec.cpp, codec, portable.cpp, portable.sh, portable.log, portable8.bin, portable8.dat, portable8.roundtrip, portable11.bin, portable11.dat, portable11.roundtrip, basis8.txt, basis11.txt, outbox.jsonl line 42
**Priority:** highest

**THREE-57 | Optimal through fourteen**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17. All n-trit words, adaptive signed thresholds with ≤1 error, n=1..14 optimal 5,7,8,10,12,14,16,17,19,21,22,24,26,27. Width 14 local verification covers 133923132 transcripts. No control_outcome returned.
**Artifacts:** REPORT.md THREE-57, THREE-46, THREE-48, THREE-54, many.cpp, manyverify.cpp, manyverify, basis14.txt, many14.bin, many14.log, check14.log, glance.py, glance14.log, depth.log, largebasis.py, samcalc_v3_1.py, outbox.jsonl line 43
**Priority:** highest

**THREE-59 | Polynomial signed inverse**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus diagram. For n primary trits, q signed integer threshold reports and ≤b errors, exact histogram width ≤(b+1)(q+1)(2q+1) plus sink. Local 800 histories n=1..8. No control_outcome returned.
**Artifacts:** REPORT.md THREE-59, diagram.py, test_diagram.py, test_diagram.log, samcalc_v3_1.py, outbox.jsonl line 44
**Priority:** highest

**THREE-59a | Weighted rotated selection**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus diagram. Nonnegative integer mass by error count, one-based target within total. Select any primary order in linear edge visits using forward suffix and conditioned backward counts. Local enumeration checks include zero weights. No control_outcome returned.
**Artifacts:** REPORT.md THREE-59, diagram.py, test_diagram.py, test_diagram.log, samcalc_v3_1.py
**Priority:** highest

**THREE-60 | Sharp deterministic width**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed thresholds, n≥2q, 0≤b<q. Worst minimal deterministic left-to-right acceptance width Θ(q² min(b+1,q−b)), total layers Θ(n times that). Local residual merging and probes. No control_outcome returned.
**Artifacts:** REPORT.md THREE-60, lower.py, lower.log, sharp.py, sharp.log, diagram.py, samcalc_v3_1.py, outbox.jsonl lines 44–45
**Priority:** highest

**THREE-61 | Direct online decoding**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus diagram, portable one-error trees. Recover a width-11 word with peak 343 states. Local explicit decision comparisons 7418 at width 8 and 784 at width 11. No control_outcome returned.
**Artifacts:** REPORT.md THREE-61, pocket.py, pocket.log, path_test.py, path_test.log, portable8.bin, portable11.bin, path8.dat, path11.dat, cubes.py, addresses.py, diagram.py, samcalc_v3_1.py
**Priority:** highest

**THREE-63b | Three channels with local visit caps**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17. Same 11-trit task succeeds with axes 0 and either (3,7),(4,7),(4,8),(5,9) at factor 4 or (2,7) at 16. All five verified locally. No control_outcome returned.
**Artifacts:** REPORT.md THREE-63, budget.cpp, budget.sh, budget.log, budget11_2_7_16.bin, budget11_3_7_4.bin, budget11_4_7_4.bin, budget11_4_8_4.bin, budget11_5_9_4.bin, manyverify.cpp, manyverify, basis11.txt, outbox.jsonl line 47
**Priority:** highest

**THREE-64 | Fourteen-trit address file**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17 and Python. One-error signed comparison optimum 27, stable tree 5760454 decisions with 19696 exceptions in 47450 preorder or 49703 addressed bytes, 563 local decision checks and full transcript verification. No control_outcome returned.
**Artifacts:** REPORT.md THREE-64, portable.cpp, portable14.sh, portable14.log, portable14.bin, portable14.dat, portable14.roundtrip, basis14.txt, manyverify.cpp, manyverify, codec.cpp, codec, many.cpp, addresses.py, addresses14.log, path14.dat, pocket.py, pocket14.log, path_test.py, path_test14.log, cubes.py, diagram.py, samcalc_v3_1.py
**Priority:** highest

**THREE-66 | Minimum transported cuts**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc intervals. Fix the hole convention and aggregate integer costs per site. Minimum transported integer cut set with each open arc constant on interior integers is a bipartite vertex cover because the jumps pull back to odd steps mod R=3^n+1. One bookkeeping cut when empty.
**Artifacts:** REPORT.md THREE-66, arc.py, test_arc.py, test_arc.log, samcalc_v3_1.py, outbox.jsonl line 48
**Priority:** highest

**THREE-66a | Reflected open-arc histogram**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Valid compatible_words bands, K transported cuts and s stages, O(sK²) packed operations for a full or truncated trace after compilation. Restore atoms and subtract hole. Local 525 enumerations and 21 engine histogram checks. No control_outcome returned.
**Artifacts:** REPORT.md THREE-66, arc.py, test_arc.py, test_arc.log, samcalc_v3_1.py, outbox.jsonl lines 48–49
**Priority:** highest

**THREE-67 | Select by winding number**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Valid bands, integer nonnegative miss weights and one-based rank in positive mass, any primary order. Turn quotient picks whole skipped block. Local 224 seeded cases n=1..7. No control_outcome returned.
**Artifacts:** REPORT.md THREE-67, unrank.py, test_unrank.py, test_unrank.log, arc.py, samcalc_v3_1.py
**Priority:** highest

**THREE-67a | First, median and last**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Width 4096, eight supplied reports, two allowed errors, axis 1001. Local 6488-bit population, 22 cuts, nine stages, about 0.004 process seconds per selection after setup. Full readings and additional censuses verify values and ranks. No control_outcome returned.
**Artifacts:** REPORT.md THREE-67, far.py, far.log, far.jsonl, arc4096.json, unrank.py, bridge.py, diagram.py, arc.py, samcalc_v3_1.py
**Priority:** highest

**THREE-68 | Product evidence and all error marginals**
**Status:** Unconditional
**Summary & key equation(s):** SAM + Python. Uniform prior, nonnegative integer agreement/disagreement factors. Exact total Z and mismatch masses M_i via one forward and reverse traversal per starting arc. For Z>0 the product posterior entropy is log Z−Σ E log(factor). Local 144 histories match normalized SAMcalc updates. No control_outcome returned.
**Artifacts:** REPORT.md THREE-68, evidence.py, evidence.log, post_check.py, post_check.log, arc.py, arc4096.json, bridge.py, diagram.py, samcalc_v3_1.py, posterior3.json, posterior4096.json, outbox.jsonl line 50
**Priority:** highest

**THREE-68c | Entropy of 4096 trits with eight reports**
**Status:** Unconditional
**Summary & key equation(s):** SLC plus SAM. Uniform word, independent flips with reciprocals 9,7,5,4,13,14,15,16 on arc4096.json. Six atoms yield entropy in (4497.4373630237837103099090987,4497.4373630237837103099090988) nats. Both completed, no control_outcome returned.
**Artifacts:** REPORT.md THREE-68, arc4096.json, posterior4096.json, evidence.py, evidence.log, post_check.py, compare_post.py, compare_post.log, THREE_POST_4096 post4096.json post4096.submit post4096.submitted.json post4096.show post4096.return.json, THREE_POST_4096_VALUE post_val4096.json post_val4096.submit post_val4096.submitted.json post_val4096.show post_val4096.return.json, outbox.jsonl line 50
**Priority:** highest

**THREE-70 | Closest split across 4096 orders**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Posterior of THREE-68c. Unique best primary channel 3982, imbalance 5 vs 31 runner-up, exact scan 104.03 local process seconds. Small THREE-68b winner axis 0 cut −6. Separate flow checks, no control_outcome returned.
**Artifacts:** REPORT.md THREE-70, scan.py, scan.log, scan3.jsonl, scan4096.jsonl, posterior3.json, posterior4096.json, posterior.py, unrank.py, evidence.py, arc.py, bridge.py, diagram.py, loss.py, loss.log, samcalc_v3_1.py, outbox.jsonl line 52
**Priority:** highest

**THREE-70a | Tiny information gaps**
**Status:** Unconditional
**Summary & key equation(s):** SAM ScaledTernaryBall. For normalized output imbalance x with |x|<1, information gap to ideal half lies in [x²/2,x²/(2−2x²)]. At THREE-70 winner with p=0 and 1/10 about 2.74829818 and 1.75891083 times 10^(−3917) nats. No control_outcome returned.
**Artifacts:** REPORT.md THREE-70, loss.py, loss.log, scan3.jsonl, scan4096.jsonl, posterior3.json, posterior4096.json, evidence.py, arc.py, bridge.py, diagram.py, samcalc_v3_1.py, outbox.jsonl line 52
**Priority:** highest

**THREE-71 | Two axes at eleven trits**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17. All 11 trits with one wrong binary reply require exactly two available channels at optimum depth 22. Pair 0,5 and cyclic translates suffice. Local full transcript verification. No control_outcome returned.
**Artifacts:** REPORT.md THREE-71, pair.sh, pair.log, budget.cpp, manyverify.cpp, manyverify, dual11_5_64.bin, basis11.txt, depth.log, outbox.jsonl line 51
**Priority:** highest

**THREE-73 | Polarity trap**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM posterior_query. T≥2, uniform 2^(T−1) items and a single independent fair common polarity. Repeated ordinary medians leave all possibilities, signed balance solves perfectly. Local T=2..10, no control_outcome returned.
**Artifacts:** REPORT.md THREE-73, polarity.py, polarity.log, spectrum.py, samcalc_v3_1.py, outbox.jsonl lines 56–57
**Priority:** highest

**THREE-75 | Posterior spectrum**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under THREE-74 with w=2^T P(X,E), S=max(0,−log w), true surprise Z. Signed E exp(Z−S)≤2−Σπ_i², all policies E exp(S−Z)≤2. Local exponential checks, no control_outcome returned.
**Artifacts:** REPORT.md THREE-75, spectrum.py, spectrum.log, outbox.jsonl line 55
**Priority:** highest

**THREE-78 | Hidden-state online search**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Uniform ordered population, two-state binary error transitions with common row normalizer. Signed crossing via AVL aggregates and deferred matrix products takes O(log(t+2)) node operations at step t. Local 120 trials ×100 updates. No control_outcome returned.
**Artifacts:** REPORT.md THREE-78, polarity_tree.py, tree_test.py, tree_test.log, samcalc_v3_1.py, outbox.jsonl line 58
**Priority:** highest

**THREE-78a | Recover 4096 trits with 7591 wrong answers**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Seeded uniform word, fair initial polarity, independent switches with p=1/10. Unique posterior modes recover both words (64,320) and (4096,15000). Latter has 1481 changes, posterior error about 2.31412e−2208. No control_outcome returned.
**Artifacts:** REPORT.md THREE-78, polarity_tree.py, polarity64.json, polarity64.log, polarity4096.json, polarity4096.log, decode.py, decode.log, recovered64.txt, recovered4096.txt, samcalc_v3_1.py, outbox.jsonl line 59
**Priority:** highest

**THREE-79 | Certify mean error under the true law**
**Status:** Unconditional
**Summary & key equation(s):** SAM recurrence_stream and Python. Uniform N words, T reports, fair initial polarity and independent changes p=1/10. At N=3^4096,T=15000 all-policy error ≥5.462087e−40, signed MAP ≤3.935668e−30. No control_outcome returned.
**Artifacts:** REPORT.md THREE-79, risk.py, risk.log, risk.jsonl, samcalc_v3_1.py
**Priority:** highest

**THREE-80 | Truncated square-root law**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Fixed joint source/error atom probabilities P. Balance under auxiliary masses A=√P on retained atoms, decode most probable retained. Error ≤discarded probability plus ((Σ A)²−Σ_i A_i²)/2^(T+1), A_i totals by word.
**Artifacts:** REPORT.md THREE-80, tilt.py, tilt.log, outbox.jsonl line 60
**Priority:** highest

**THREE-80a | Tilting at 9:1 odds**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. THREE-79 at T=15000. Truncate at 2005 changes, mean error ≤7.961376e−40, checked converse matches risk.py. No control_outcome returned.
**Artifacts:** REPORT.md THREE-80, risk.py, risk.jsonl, tilt.py, tilt.log, tilt.jsonl, samcalc_v3_1.py
**Priority:** highest

**THREE-81 | Pascal subtraction**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Truncated weights 3^(k−c), declining future changes via B_c(u−1)=B_c(u)−B_(c+1)(u−1). All active paths on 12 cases checked. Two seeded recoveries after 270 and 13856 reports. No control_outcome returned.
**Artifacts:** REPORT.md THREE-81, shellgame.py, shell_test.py, shell_test.log, shell64.json, shell64.log, shell4096.json, shell4096.log, polarity64.json, polarity4096.json, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** highest

**THREE-82 | No flip probability needed**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Uniform N words and independent-of-word exchangeable errors with nonincreasing pattern probabilities by count. Largest fitting radius k with k/t≤d<1/2. Auxiliary weights binom(t,c)^(−β), 1/2≤β<1 through k bound summed conditional failures by a constant. Simultaneous gap O(max class probability).
**Artifacts:** REPORT.md THREE-82, universal.py, universal.log, outbox.jsonl line 61
**Priority:** highest

**THREE-83 | Third-order capacity of noisy comparisons**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Uniform word, fixed independent flip probability 0<p<1/2 and mean error target 0<ε<1. Ordered and unrestricted feedback log population t(log 2−h(p))−√(tp(1−p)) log((1−p)/p) Φ^−1(1−ε)+(log t)/2+O(1). Also t changes after fair initial polarity.
**Artifacts:** REPORT.md THREE-82–83, outbox.jsonl lines 60–61
**Priority:** highest

**THREE-84 | Linear shoulder**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. t binary errors or polarity changes, nonincreasing a_c≥0, k≥2b. Add λ times g_c=min(b+1,(2b+1−c)_+) with λ>0. With binomial sums A,G, N(A+λG)/2^t+t a_0/2<λ suffices for exact worst-case b-error correction.
**Artifacts:** REPORT.md THREE-84, guard.py, guard.log, outbox.jsonl line 62
**Priority:** highest

**THREE-84a | 502 changes and tiny mean error**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. N=3^4096, t=14999 switches, k=2005, λ smallest positive integer satisfying THREE-84. Exact through 502 arbitrary changes for every word, mean error ≤8.010e−40 for uniform words and iid changes at 1/10. Four small exhaustive checks. No control_outcome returned.
**Artifacts:** REPORT.md THREE-84, guard.py, guard.log, tilt.py, risk.py, samcalc_v3_1.py, outbox.jsonl line 63
**Priority:** highest

**THREE-85 | Simultaneous third-order and worst-case guarantee**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Same hypotheses as THREE-83, with 0<2α<p and h(2α)+(p/2)log((1−p)/p)<h(p). Same expansion while also correcting every pattern of floor(αt) faults. Largest admissible fraction unknown.
**Artifacts:** REPORT.md THREE-83–85, outbox.jsonl line 62
**Priority:** highest

**THREE-87 | Depth 24**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Ordered threshold one-error capacity limiting cost 2.33595<γ<2.34157 via exact depth 24 frontier. Local row match through 23. No control_outcome returned.
**Artifacts:** REPORT.md THREE-87, stream.cpp, stream25.log, stream25.trace, tiles23.log, rows.log, depth.log, streamed.py, merge24.log, weighted.py, weighted24.log
**Priority:** highest

**THREE-91 | Prefix alarm and comparison with a second policy**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM with SAM recurrence bounds. Uniform ordered population N, t≥2 binary errors or changes after a constant first probe, 0≤b≤k≤t, NG<2^t for prefix life cost G in report. Under iid 1/10 changes the THREE-89 error formula holds with new W while correcting every ≤b pattern. At N=3^4096,t=14999,k=2005,b=1165,L=1023 error <7.968e−40.
**Artifacts:** REPORT.md THREE-91, alarm.py, alarm.log, guard.py, tilt.py, risk.py, samcalc_v3_1.py, outbox.jsonl lines 65–66
**Priority:** highest

**THREE-92 | Entropy region for simultaneous protection**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under THREE-83 uniform words, iid 0<p<1/2, target 0<ε<1, exact correction through floor(αt) arbitrary faults preserves third-order expansion when fixed 0<α<1/3 and α log 2+(1−α)h(α/(1−α))<h(p).
**Artifacts:** REPORT.md THREE-90–92
**Priority:** highest

**THREE-95 | Smaller policy reproduces THREE-71**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed readings with external planner. At 22 comparisons, 11 trits and one arbitrary error, axes 0,5 suffice whereas one axis holds 165518<177147 words. Verified all 4074381 transcripts with 441363 nodes. No control_outcome returned.
**Artifacts:** REPORT.md THREE-95 and THREE-34–45, memo.cpp, memo, memo11.sh, memo11.log, memo11_5_64.bin, manyverify.cpp, manyverify, basis11.txt, depth.log, outbox.jsonl line 68, outbox.jsonl line 72
**Priority:** highest

**THREE-97 | Local change in ordered capacity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered thresholds with one lie. For t≥3 and nonnegative spent ends a+c≤2^t, increasing one by admissible u≥1 changes maximum fresh count and each designated child count by O(u/log(2+u)). Saturated children have slack ≤17, sharpened in THREE-99.
**Artifacts:** REPORT.md THREE-97, oscillation.md, outbox.jsonl lines 69–70
**Priority:** highest

**THREE-98 | Nearly full exponential rate of convergence**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For optimal populations N_t under t ordered adaptive threshold questions and one arbitrary lie, every η>0 gives |2^t/N_t−t−1−γ|=Oη(2^(−(1−η)t)). Uniform centered endpoint discrepancy is 2^o(t) as an upper bound.
**Artifacts:** REPORT.md THREE-97–98, oscillation.md, outbox.jsonl lines 69–71
**Priority:** highest

**THREE-100 | Depth 25 limits the cost**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM with SAM rational enclosure. In the one-error adaptive ordered threshold problem, 2.33685<γ<2.34045 by THREE-43 with a depth-25 frontier. The local reader checks 1184049 rows. No control_outcome returned.
**Artifacts:** REPORT.md THREE-43,87,100, stream.cpp, stream25.trace, stream25.log, streamed.py, tiles23.log, rows.log, depth.log, merge25.log, weighted.py, weighted25.log, reader25.py, reader25.log, strategy.py, endpoint.py, binary.py, finite.py, samcalc_v3_1.py
**Priority:** highest

**THREE-96d | Full protected-cap replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus external planner, 4096 trits, 15000 reports, k=2005,b=1253,L=1254. The sample took 13140 reports, verified by report-only replay. Front loading all 1253 changes took 13301 reports. No control_outcome returned.
**Artifacts:** REPORT.md THREE-96d, self4096.log, self4096_sample.json, self4096_front.json, self4096_replay.txt, polarity4096.json, self_game.py, selfcap.py, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** highest

**THREE-101 | Coupled capacity iteration**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, adaptive ordered thresholds with one lie. For admissible spent ends at t≥2, take the exterior scalar crossing when it fits, otherwise solve x=F_(t−1)(a,y), y=F_(t−1)(x,c). Every interior fixed point gives the same optimum x+y. At depth 28, 67300 cache probes versus 1109917026 for the earlier endpoint recursion. Local comparison covered 708132 pairs. No control_outcome returned.
**Artifacts:** REPORT.md THREE-101, coupled.cpp, coupled, coupled46.log, coupled_first.cpp, coupled.log, test_coupled.py, test_coupled.log, endpoint.py, finite.py, depth.cpp, depth.log, outbox.jsonl line 73, coupled.so, coupled_test
**Priority:** highest

**THREE-102 | Explicit asymptotic correction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, THREE-98 hypotheses. |δ_t−γ|≤2^(−t+(1+o(1))t log log t/log t), via parameters held fixed through a growing final height. No finite onset asserted.
**Artifacts:** REPORT.md THREE-102, oscillation.md
**Priority:** highest

**THREE-103 | Two internal thresholds per allowed error**
**Status:** Unconditional
**Summary & key equation(s):** SAM bounded_replies composition. For arbitrary histories of inclusive thresholds in one fixed finite order with b≥0 wrong answers, retaining extreme viable ranks and constant common cost e leaves ≤2(b−e) tests and ≤b+1 active runs, both sharp. 72844 local agreements. No control_outcome returned.
**Artifacts:** REPORT.md THREE-103, capsule.py, capsule.log, samcalc_v3_1.py, outbox.jsonl line 74
**Priority:** highest

**THREE-104 | Optimal 26-trit strategy**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed_readings and bounded_replies plus external capacity iteration. One arbitrary error, one signed order, population 3^26, optimal depth 47. Two internal reports suffice for the history. Seeded trials recovered rank 1712895129788 without error and with the first or 23rd answer wrong. Also 8 trits at depth 18. No control_outcome returned.
**Artifacts:** REPORT.md THREE-104, compact.cpp, compact.log, cut.cpp, capsule.py, samcalc_v3_1.py, livecut.py, livecut8.json, livecut8.log, livecut26.json, livecut26.log
**Priority:** highest

**THREE-105 | Duplicate pivots have polynomial multiplicity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered thresholds and per-item remaining allowances ≤b. At depth d in the losing certificate, each candidate occurs at most 2 V_d(b)^2 times since one of its pivot directions occurred at most b times.
**Artifacts:** REPORT.md THREE-105, many_errors.md, outbox.jsonl line 76
**Priority:** highest

**THREE-107 | Same second term at all fixed budgets**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For each fixed b≥2, t adaptive binary thresholds, at most b lies, 2^t/N(t,b)=V_t(b)+γV_t(b−1)+O(t^(b−2+o(1))). Strengthened by THREE-108.
**Artifacts:** REPORT.md THREE-105–107, many_errors.md, oscillation.md, outbox.jsonl line 77
**Priority:** highest

**THREE-109 | Replace a long block in place**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under (9) through k−1, in a winning height-t list with allowances ≤k fixed, m≥exp(ρt) consecutive items at the same allowance j≥1 can be replaced by Ω_ρ(mt) items at j−1 for fixed ρ>0. Polynomially many paths span either original boundary. The induction closes in THREE-112.
**Artifacts:** REPORT.md THREE-109–112, all_orders.md, outbox.jsonl lines 78–80
**Priority:** highest

**THREE-110 | Central split is almost saturated**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed k, sorted lower allowances around a central k block at maximum size. Child capacities under the maximizing-cut convention in the proof have slack ≤2^o(t). Volume-scaled capacity sensitivity is Oρ(u) for lower-side distance ≤u with u≥exp(ρt).
**Artifacts:** REPORT.md THREE-110, all_orders.md
**Priority:** highest

**THREE-111 | Continuity and first differences**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. With fixed k and admissible sorted sides, the deviation Q_t from centered total cost is uniformly ≤2^o(t) in absolute value. The consecutive difference of 2^t/N(t,k) equals P_(k−1)(t−1) up to 2^(−t+o(t)).
**Artifacts:** REPORT.md THREE-111, all_orders.md, outbox.jsonl line 79
**Priority:** highest

**THREE-112 | Price test for irregular ordered lists**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For fixed maximum allowance k, an ordered profile with s runs at height t has total polynomial weight Σ P_i(t) over its items. Winners have weight ≤2^t+(s+1)2^o(t), losers ≥2^t−(s+1)2^o(t). No assumption of monotone order for this conclusion.
**Artifacts:** REPORT.md THREE-112, all_orders.md, outbox.jsonl line 80
**Priority:** highest

**THREE-113 | Arbitrary middle insertion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, arbitrary finite ordered allowances with t questions. Insert a block of allowance b≥0 between two lists. Monotone iteration and exterior crossing give the exact maximum and a cut. Verified 50520 cases against THREE-36. At t=15 uniform capacities for b=1..4 are 1788,198,33,7. No control_outcome returned.
**Artifacts:** REPORT.md THREE-113, insert.py, insert.log, insert_test.py, insert_test.log, core.py, finite.py, outbox.jsonl line 75
**Priority:** highest

**THREE-115 | Endpoint effects in fixed groups**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For M−1 simultaneous thresholds per round, fixed M≥3, one erroneous bit total, uniform centered F_t error O(M^t/t). Unit perturbation Lipschitz, O(u/log(2+u)) for shifts u. 
**Artifacts:** REPORT.md THREE-115, multicount.md, outbox.jsonl lines 81–82
**Priority:** highest

**THREE-116 | Freeze the arriving error counts**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-115. Shortened slots with nominal arrivals determine F_t up to O(M^t/t³). Centered values change by o(M^t/t) on shifts O(M^t/t).
**Artifacts:** REPORT.md THREE-116, multicount.md, outbox.jsonl line 82
**Priority:** highest

**THREE-117 | Extreme prefix effect**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-115, d=2−2/M. Uniformly for a+c=O(M^t/t), multiplying fresh capacity lost by p_t gives (a+c)(1+(d−1)log_M t/(dt))+o(M^t log t/t²) since each extreme column has one adjacent arrival per digit.
**Artifacts:** REPORT.md THREE-117, multicount.md, outbox.jsonl lines 81–83
**Priority:** highest

**THREE-118 | Grouping creates a squared logarithm**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-115, d=2−2/M. Price M^t/N_t = dt + (d−1)(log t)²/(2 log M) + o((log t)²) using natural logs. Strengthened by THREE-120.
**Artifacts:** REPORT.md THREE-118, multicount.md, outbox.jsonl line 83
**Priority:** highest

**THREE-119 | Limiting boundary curve**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-115. Uniformly t Q_t/M^t=Φ(a/M^t)+Φ(c/M^t)+O(t^(−δ)), δ=(1−log_M 2)/4. Φ is the geometric sum of the edge discrepancy function scaled by −1/d.
**Artifacts:** REPORT.md THREE-119, periodic_price.md, multicount.md, outbox.jsonl line 84
**Priority:** highest

**THREE-121 | Natural log coefficient from two SLC evaluations**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus SLC, THREE-115 with M=3. μ in (−0.23032967763640291164612820164352997441656981,−0.23032967763640291164612820164352997441656980) by 256-bit GEN5_LOG_EVALUATE and matched rational differences to degree 50. No control_outcome returned.
**Artifacts:** REPORT.md THREE-121, periodic_price.md, phase_tasks.py, phase_cert.py, phase_cert.log, samcalc_v3_1.py, THREE_PHASE_MEAN phase_mean.json phase_mean.submit phase_mean.submitted.json phase_mean.return.json, THREE_PHASE_DEN phase_den.json phase_den.submit phase_den.submitted.json phase_den.return.json
**Priority:** highest

**THREE-123 | Scalar solver for two thresholds per round**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered list of fresh items between spent ends, two simultaneous binary thresholds per round with one bit flip total. Optimize each of three possible spans by scalar crossings and fixed points. In full span a lower middle choice can gain at most one, resolved by descending fixed points. Uniform 22-round capacity 957523546.
**Artifacts:** REPORT.md THREE-123, finite_price.md, stable3.cpp, stable3, stable3.log, stable3_test.py, stable3_test.log, finite.py, multicount.md, pricecheck.py, pricecheck.log, outbox.jsonl line 86
**Priority:** highest

**THREE-126 | Grouped exact solver with at most 121 states per layer**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered fresh between spent ends, one flip total, any positive batch widths ending with two binary singles. Positive bins alone require (20). One fresh pays three spent, yielding slack ≤2 and width update D→2 ceil(D/3)+2. O(log(2+m)) rounds reduce to width ten given tail oracle of maximum m.
**Artifacts:** REPORT.md THREE-126, layouts.md, suffix.py, coupled.cpp, coupled, compact.cpp, outbox.jsonl line 89
**Priority:** highest

**THREE-127 | Ten repeating words for arbitrary suffixes**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered threshold batches ending in two binary singles, one bit flip total, fixed suffix and growing first width. Six local values at u=max{x:x≤F(x,x)} classify limiting capacity per bin. Among ten words on offsets −1 through 2 there is an optimal one of period ≤5. Suffix bin counts 12,7,2,2 require five since mean is 33+1/5.
**Artifacts:** REPORT.md THREE-127, layouts.md, cycles.py, cycles.log, slopeprice.py, suffix.py, suffix2.py, suffix2.log, coupled.cpp, coupled, compact.cpp, directbins.py, directbins.log, outbox.jsonl lines 87–90
**Priority:** highest

**THREE-128 | Sharp Lucas bound for freedom at maximum density**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-127. Indexed length-L cyclic maximizers of asymptotic density number at most Lucas(L)+2[L even], attained for bin counts 22,18,2,2 at every L. Seven singles give exactly Lucas(L). Strictly positive gains above u allow at most five, attained at suitable periods.
**Artifacts:** REPORT.md THREE-128, freedom.md, tight.py, tight.log, cycles.py, cycles.log, slopeprice.py, freedoms.py, freedoms.log, suffix.py, coupled.cpp, coupled, compact.cpp, signage.py, signage.log, directbins.py, directbins.log, outbox.jsonl line 91
**Priority:** highest

**THREE-130 | Exact period ≤5 after logarithmically many bins**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-127. With k iterations reducing m to ≤10 under D←2 ceil(D/3)+2, M≥2k+225 bins suffice for N(M+p)=N(M)+p(u+μ). Here μ is gain, p the selected period or two at zero. Interior comparison with averaged endpoint charges bounds the needed window by 223.
**Artifacts:** REPORT.md THREE-130, pumping.md, endpointpump.py, endpointpump.log, pump.py, tight.py, tight.log, cycles.py, cycles.log, slopeprice.py, outbox.jsonl lines 93–94
**Priority:** highest

**THREE-131 | Exact polynomial bit cost at fixed batch count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered comparisons in a fixed number of positive batches ending in two binary singles, one bit reversal total. With a,c spent ends and H suffix transcripts discard floor(a/H)+floor(c/H) slots, reduce remaining count to at most 229+2k+p−1 by (21) and apply THREE-126. Polynomial bit cost in width descriptions for capacity.
**Artifacts:** REPORT.md THREE-131, pumping.md, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp, wide_test.py, wide_test.log, outbox.jsonl line 95
**Priority:** highest

**THREE-132 | Exact separate prices at seven follow-ups**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM with one wrong bit total, M−1 simultaneous questions then seven single thresholds, a,c spent ends. F=10M+2−A(a)−A(c) when K=M−floor(a/128)−floor(c/128)≥4 or a,c≤10M+2. A(x+128)=A(x)+10 for x≥128. Table and proof by two-slot boundary maximization.
**Artifacts:** REPORT.md THREE-132, separation.md, ends7.py, ends7.log, endscheck.py, endscheck.log, contacts.py, contacts.log, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp, tiles7.log, outbox.jsonl line 96
**Priority:** highest

**THREE-135 | Compressed receiver for 4337 whole trits**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus external ranked policy under THREE-131b. First partition stored with 105 leading sizes, a repeated three-bin tile and 106 final sizes. 213 neighboring triples lead to second words of ≤8 stored central sizes. Direct indexing uses quotient and remainder plus local cumulative searches.
**Artifacts:** REPORT.md THREE-135, receiver.md, fastplay.py, fast240.log, fast12.log, formula240.log, formula12.log, ends7.py, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp, tiles7.py, core.py, samcalc_v3_1.py, everybin.py, every240.log, every12.log, outbox.jsonl line 97
**Priority:** highest

**THREE-136 | √999 finds the exact optimal layout**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition. Two nonempty groups of L−1,M−1 ordered thresholds then seven adaptive singles, one flip total. Every optimal bin lies within 258/54 of the explicit tridiagonal solution with root z=(√999−32)/5. Certified nearest-center bands have eleven integers. Repeating scores and backwards predecessor orbit recover the layout.
**Artifacts:** REPORT.md THREE-136, tunnel.md, wave.py, samcalc_v3_1.py, separation.md, ends7.py, outbox.jsonl lines 98–99
**Priority:** highest

**THREE-137 | Report-only signed 4337-trit receiver**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition under THREE-136. Using one signed channel, two counts and up to seven binary answers, recover every 4337-trit word at L−1=3^4096,M−1=3^240. Reports alone reproduced the seeded word in twelve tests, likewise for 113 trits at exponents 100,12. No control_outcome returned.
**Artifacts:** REPORT.md THREE-137, tunnel.md, instrument.py, wave.py, tiles7.py, core.py, finite.py, batches.py, samcalc_v3_1.py, instrument12.log, instrument240.log, reports12.json, reports240.json, transcript12.log, transcript240.log, outbox.jsonl line 100
**Priority:** highest

**THREE-138 | Nearest residue fixes the globally optimal split**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM plus SAM certification, two nonempty ordered threshold groups and seven singles, one wrong bit total, fixed budget T+5. For every T≥55850 the unique best later bin count M is nearest T/2 congruent 63 mod 74, ties smaller. Formula (26) fixes the exchange sign. THREE-139 gives the sharp finite cutoff.
**Artifacts:** REPORT.md THREE-138–139, optimum.md, budget7.py, residues.log, cutoff.py, cutoff.log, cutoff_check.py, cutoff_check.log, wave.py, minimum.py, best.log, separation.md, pumping.md, outbox.jsonl lines 101–102
**Priority:** highest

**THREE-138a | Uniform finite correction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-136, M≥15,L≥2B+4 as in (25). N=(320M/37+c(M))L+βM within E(T), β=(320/37)(1−√999/37). c has period 74, extremes −28/37,116/37. Runner-up 106/37. Analytic residue exclusion alone applies at T≥131072.
**Artifacts:** REPORT.md THREE-138, optimum.md, budget7.py, residues.log, wave.py, tunnel.md, separation.md, outbox.jsonl line 101
**Priority:** highest

**THREE-139 | Exact onset and last failure**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Under THREE-138 the nearest split fails at T=55849 by 14, challenger M=27946, then wins by 116 over it at T=55850. 74 exact rival comparisons after pruning through 131071. All three local solvers agree on eight nearby pairs.
**Artifacts:** REPORT.md THREE-139, optimum.md, cutoff.py, cutoff.log, cutoff_check.py, cutoff_check.log, budget7.py, residues.log, wave.py, wide.py, ends7.py, suffix.py, coupled.cpp, coupled, compact.cpp, best.log, outbox.jsonl line 102
**Priority:** highest

**THREE-141 | Second period for any fixed binary-ended suffix**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one wrong bit, fixed suffix ending in two single questions with H transcripts, first density D and period p. Set a=pD and g=gcd(a,H). Second density increases by R=aH/g every Q=(pH+2a)/g bins eventually, via (27)–(28).
**Artifacts:** REPORT.md THREE-141, tail.md, wide.py, coupled.cpp, coupled, compact.cpp, suffix.py, slopeprice.py, residue_family.py, residue_family.log, outbox.jsonl line 103
**Priority:** highest

**THREE-142 | Bounded distance from half**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-141 with two initial bin counts L+M=T→∞. The maximum starting population has M=T/2+O_suffix(1) and eventually maximizes D_M−RM/Q over residues. Uniform edge term (29) for comparable growing widths, followed by two bounded-error exchanges.
**Artifacts:** REPORT.md THREE-142, tail.md, outbox.jsonl line 103
**Priority:** highest

**THREE-143 | Vector transfer through wide groups**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM. For b≥0 shared bit errors and any fixed finite threshold suffix, fixed r≥1 independent growing bin counts of product P prepended, P/N tends to coefficient b of ((1+z)/(1−z))^(r−1) Σρ_j z^j, ρ_j inverse cyclic densities. Explicit two-sided finite bound for any fixed number of allowance runs.
**Artifacts:** REPORT.md THREE-143, tail.md, priceop.py, priceop.log, tailprices.py, periodic.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 104
**Priority:** highest

**THREE-144 | Three preference reversals at three errors**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-143. For endings (2,2,7) vs (2,3,5) smaller price switches at r=3,5,19. Strict reversals ≤b, ≤b−1 at equal transcript count, also ≤variations of price differences by Pascal factorization. Finite bounds at 3^30 bins each through r=24, including a 267-digit lower gap at r=19. No control_outcome returned.
**Artifacts:** REPORT.md THREE-144, tail.md, priceop.py, priceop.log, tailprices.py, periodic.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 104
**Priority:** highest

**THREE-145 | Unique divisible optimum**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one shared bit reversal and ordered spent ends. A growing M-bin group before any fixed suffix with cyclic density D and H transcripts gives linear normalized capacity with p=H/D≥3 up to 4/(Mp). Earlier finite groups solve contraction (31) preserving 1/p sensitivity. Mesh errors grow by at most 1/P per step with P child transcripts.
**Artifacts:** REPORT.md THREE-145, fluid.md, outbox.jsonl line 105
**Priority:** highest

**THREE-147 | Isolated finite group price**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-145, linear tail p≥3. For M≥2 let z solve (pI+path adjacency)z=1, e=z₁, D=sum z, g=2e/D. Initial price M/D=p+2−g, paired with a preceding wide group p+2+min(2,(M−1)g). Exact continuant and tridiagonal checks on 2378 rational cases. No control_outcome returned.
**Artifacts:** REPORT.md THREE-147 and THREE-150 calculation, fluid.md, fluid.py, fluid.log, samcalc_v3_1.py, outbox.jsonl lines 106–107
**Priority:** highest

**THREE-150 | One binary test reverses the best order**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-145 at W=3^16 bins. (W,3,W,4,W) vs (W,4,W,3,W) has capacity fraction difference 130/1632273 within 12/W. With a binary comparison before the final W this becomes −133/1621554 within 12/W. Seven pairs at eight tail prices retained. No control_outcome returned.
**Artifacts:** REPORT.md THREE-150, fluid.md, fluid.py, order_test.py, order_test.log, samcalc_v3_1.py, outbox.jsonl line 108
**Priority:** highest

**THREE-151 | Single crossing for isolated pairs**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM, one bit reversal, W growing and linear suffix p≥3. For 3≤m<n limiting price of (W,m,W,n) minus (W,n,W,m) changes strict sign at most once as p increases, negative to positive. Initial ties possible. Schur complement gives strict convexity on the unclipped branch.
**Artifacts:** REPORT.md THREE-151, switches.md, fluid.md, commute.py, commcert.py, commute.log, commcert.log, samcalc_v3_1.py, outbox.jsonl line 109
**Priority:** highest

**THREE-154 | A turning point orders arbitrarily many pairs**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM, one shared bit reversal, any fixed multiset of pairs (growing W, finite m≥2) before linear p≥3. Binary pairs last. Of k others take i smallest descending then rest ascending, or reserve final 3,4 and precede with descending remainder at adjusted p<4. Some such order maximizes the limiting capacity.
**Artifacts:** REPORT.md THREE-154, scheduling.md, switches.md, fluid.md, multigroup.py, multigroup.log, fluid.py, samcalc_v3_1.py, outbox.jsonl line 110
**Priority:** highest

**THREE-155 | Unimodal cost in the prefix size**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-154 with binary pairs absorbed. With F_i the successive unclipped maps for smallest i ascending arguments, G_i=F_i(p+4(k−i)) decreases then increases through k if p≥4, through k−1 otherwise. O(log k) candidate comparisons after sorting by monotonicity and convexity.
**Artifacts:** REPORT.md THREE-155, scheduling.md, orderfast.py, outbox.jsonl lines 110–111
**Priority:** highest

**THREE-156 | Million-group schedule by integer intervals**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-155 with integer p≥3, d≥10 trits. Geometric update adds error ≤100·3^−d, no later amplification. At p=3,k=10^6 the winning prefixes are 800020,500004,500000 for j+2,4j−1 and j+2 switching halfway to 3^1000+j−1. About 44.73,29.39,25.23 process seconds. No control_outcome returned.
**Artifacts:** REPORT.md THREE-156, scheduling.md, orderfast_initial.py, orderfast.py, orderfast.log, orderfast.err, million.log, million.err, samcalc_v3_1.py, outbox.jsonl lines 111–112
**Priority:** highest

**THREE-159 | Exact cutoff at eighteen**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-157. Series C between 10.3 and 10.5. Two marginal tests at each 4≤i≤4096 using 55 trits plus inequality (39) above 4096 cover every k≥18. No control_outcome returned.
**Artifacts:** REPORT.md THREE-159, marginal.md, squareorder.py, square_table.log, square100.log, cutoffcheck.py, cutoffcheck.log, orderfast.py, samcalc_v3_1.py, outbox.jsonl lines 113–114
**Priority:** highest

**THREE-160 | Weighted history locates the switch**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-155, fixed p≥3 and nondecreasing unbounded m_j≥3. For x=p+4(k−i) growing, m_i=x+O(L) where L is one plus weighted sum of 1/m_j with weights (x/(x+4(j−1)))², (40) gives scaled adjacent difference to O(L²/x). If Σ1/m_j converges and c_*=p+3+Σ(10/m_j−8/m_j²) is noninteger, eventual split is largest i with m_i+4i<4k+c_*.
**Artifacts:** REPORT.md THREE-160, boundary.md, marginal.md, outbox.jsonl line 113
**Priority:** highest

**THREE-161 | A logarithmic displacement inside a floor**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-160 with m_j=cj+O(1), c>0. Split 4k/(c+4)+10 log k/(c(c+4))+O(1). For positive integer c and m_j=cj+a≥3 the shift including its constant is (41) with O((log k)²/k) inside the floor.
**Artifacts:** REPORT.md THREE-161, boundary.md, phase_order.py, phase_order.log, orderfast.py, orderfast.log, million.log, samcalc_v3_1.py, outbox.jsonl lines 111–112
**Priority:** highest

**THREE-165 | Hidden displacement adds exactly 2d fresh**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, simultaneous ordered integer thresholds independently displaced up to d places, b shared bit reversals with accurate-threshold suffix. Remove constant-forceable tests. Subtract d at each population end, form the ordinary count profile then add 2d items at allowance b in its center. Sorted answers witness necessity.
**Artifacts:** REPORT.md THREE-165, drift.md, jitter.py, jitter.log, jittercheck.log, outbox.jsonl line 115
**Priority:** highest

**THREE-166 | Capacity and multiplicity under displacement**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM, q≥1 simultaneous thresholds of common radius d, seven sharp follow-ups, one bit reversal. With M=q+1, capacity 10M+2 at zero, 8M+2 floor((M+1)/2)+2 at one, (12−2d)M+2d at 2…5 and 12 thereafter. Optimal layout counts Fibonacci, alternating with zero or one defect, then unique through d=5.
**Artifacts:** REPORT.md THREE-166, drift.md, jitter.py, jitter.log, jittercheck.log, jitterlast.log, tiles7.py, tiles7.log, samcalc_v3_1.py, outbox.jsonl line 115
**Priority:** highest

**THREE-168 | Two-file reader**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-166. Nominal cuts 9,19,27 recover 18 from count 3 and seven yes answers. Checks cover 169 capacities and all optimal layouts for q=1…5,d=0…5 with 44548 raw cases and 25282 dialogues. No control_outcome returned.
**Artifacts:** REPORT.md THREE-168, drift.md, jitter.py, jitter.log, jitterlast.log, jittercheck.log, samcalc_v3_1.py
**Priority:** highest

**THREE-170 | Price of a mixture of useful tests**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-169, optimize thresholds of radii 0…5. Add 10,9,8,6,4,2 per test respectively to 12, subtract one with no sharp test and odd number of radius-one tests. For fixed common endpoint order lose one per odd radius-one run pinned at both ends. 9330 ordered lists through length five checked. No control_outcome returned.
**Artifacts:** REPORT.md THREE-170, hardware.md, hardware.py, hardware.log, hardwarecheck.py, hardwarecheck.log, jitter.py, samcalc_v3_1.py, outbox.jsonl lines 116–117
**Priority:** highest

**THREE-172 | Price of losing test identities**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-171 with count-only first message, preselect active tests. Capacity 10n+12+2 min(n,#radius-six guards). With n radius-seven guards, labels add 2n ranks. Coverage argument uses a compensating bit on thirteen consecutive ranks.
**Artifacts:** REPORT.md THREE-172, message.md, hardware.md, labels.py, labels.log, hardware.py, jitter.py, outbox.jsonl line 122
**Priority:** highest

**THREE-173 | One parity bit restores the full labeled optimum**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-171, retain total count and parity of reported sharp count. Extra spent reach at most 19 beyond either side of an honest bin, 68 padded suffix tests. Pure designs through n=9 and 2387 mixtures through n=7 with radii 8,9,13 passed. No control_outcome returned.
**Artifacts:** REPORT.md THREE-173, message.md, hardware.md, paritycert.py, paritycert.log, labels.py, labels.log, hardware.py, jitter.py, samcalc_v3_1.py, outbox.jsonl line 123
**Priority:** highest

**THREE-178 | Four requested subsets suffice**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-177, reduce to inclusion-minimal intervals with 10,11,12 fresh ranks per vertex. Request zero, either or both incident sides. Shared guard can pay opposite sides at an edge of radius d=0,1 up to radius 8+d. Exact inventory DP with at most 4∏(1+c_d) distinct states over d=0…13.
**Artifacts:** REPORT.md THREE-178, inventory.md, inventory.py, inventory.log, inventory_test.py, inventory_test.log, hardware.py, jitter.py, samcalc_v3_1.py, outbox.jsonl lines 127–128
**Priority:** highest

**THREE-179 | Eliminate the table**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-177, contract fully paid edges and bound remaining free donations j and upgrades u by (48). At fixed j+u prefer u. Alternating twelve and ten followed by sharp edges attains the remaining bound. Price in constant arithmetic operations on counts.
**Artifacts:** REPORT.md THREE-179, inventory.md, price_list.py, price_list.log, tariff.py, tariff.log, assemble.py, assemble.log, outbox.jsonl lines 129–130
**Priority:** highest

**THREE-50 | Perfect ordered finishes**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. R=2^d−1, k=R−d−t arbitrary fixed label bits, then d+t ordered questions, one shared flip. Perfect population 2^R/(R+1) for t=0,1 and d≥3, or t=2 and d=2^m−2≥6. Singleton leading spend exactly a subset sum of 2^j−1 at full volume.
**Artifacts:** REPORT.md THREE-50, blocks.py, blocks.log, perfect.py, perfect.log, core.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 34
**Priority:** high

**THREE-49 | Spaced residuals**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, constant g exhausted per internal fresh gap, binary adaptive thresholds. Modified endpoint recurrence and complete repeated identifier blocks. Local budgets through six questions agreed with room for cases in spacing.py. At 16 residual capacity cost is nonmonotone in g. No control_outcome returned.
**Artifacts:** REPORT.md THREE-49, spacing.py, spacing.log, core.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** high

**THREE-52 | Layout grammar**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. k>0, N=2^t copies per k-bit label in parity blocks. Inverting forced rank splits enumerates viable layouts. Local direct t≤3 d=3..6 and rank t=2,3 d=3..35; t=2 family checked m=3..14. No control_outcome returned.
**Artifacts:** REPORT.md THREE-52, grammar.py, grammar.log, perfect.py, perfect.log, blocks.py, blocks.log, core.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** high

**THREE-47b | Wrong alternate demonstration**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM local −+0+ test returned exactly the word after a lie on the only alternate reading (step 2). No control_outcome returned.
**Artifacts:** REPORT.md THREE-47, tritgame.py, tritgame.log, rare4_3_1.json, samcalc_v3_1.py
**Priority:** high

**THREE-45 | Public replay**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local search 16 of 0..21, wrong third answer, singleton after eight. 318493 rows and SAMcalc absolute enclosures at 3^−64 checked. No control_outcome returned.
**Artifacts:** REPORT.md opening and THREE-45, reader.py, reader.log, merge23.log, depth.log, samcalc_v3_1.py, strategy.py, endpoint.py, binary.py, finite.py, batches.py, mappings.txt
**Priority:** high

**THREE-38 | Exact depth curve**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Independent C++ binary one-flip capacities through 28 matched endpoint through 20, N_28=8565632, δ_28=156501/66919. Local comparison, no control_outcome returned.
**Artifacts:** REPORT.md THREE-38, depth.cpp, depth, depth.log, defect.py, defect.log, endpoint_first.py, endpoint.log
**Priority:** high

**THREE-39a | Initial height-17 interval**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary one-flip lower and upper limits bracketed by (2.066,2.644) using height 17 and counts through 20. Refined in THREE-39b,c.
**Artifacts:** REPORT.md THREE-39, rows.cpp, rows, rows.log, endpoint.log, sandwich.py, sandwich.log, outbox.jsonl line 26
**Priority:** high

**THREE-39b | Extending the upper levels**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Same setting as THREE-39a with counts through 28, limits in (2.157,2.521). Refined in THREE-39c.
**Artifacts:** REPORT.md THREE-39, rows.cpp, rows, rows.log, depth.log, deep.py, deep.log
**Priority:** high

**THREE-40c | Constant value**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, binary one-lie ordered capacity. Exact γ remains open, two-sided upper rate now in THREE-41. Existence in THREE-40.
**Artifacts:** REPORT.md THREE-40, depth.log, bound20.log
**Priority:** high

**THREE-33 | Run-length branch balancing**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, integer branch payments from THREE-32. Local 272 volume checks and ordered runs (2,10^80),(0,10^90),(3,10^76) at M=7,r=100,z=179 reached spread 1 after two passes. Also five- and 25-digit examples. No control_outcome returned.
**Artifacts:** REPORT.md THREE-33, balance.py, balance.log, samcalc_v3_1.py, volume.py
**Priority:** high

**THREE-30 | Ordered cleanup**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For THREE-28 shortest suffix product B≥R^(b+2), capacity B'~B measured in costs 1 for exhausted candidates and R^o(1) for residual allowance 1..b. Protected admission and grouped large counts.
**Artifacts:** REPORT.md THREE-30, cleanup.py, cleanup.log, protect.py, protect.log, samcalc_v3_1.py, outbox.jsonl lines 14–17
**Priority:** high

**THREE-29 | Static prefix failure**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Two binary threshold rounds, truth 1 of 0..3. First error redirects second cut and changes two intended digits at cost one. Local counterexample, no control_outcome returned. Corrected in THREE-28.
**Artifacts:** REPORT.md THREE-28–29, outbox.jsonl lines 14–17
**Priority:** high

**THREE-27 | Gap replay and refinement**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. R=3 q=160 b=8 replay 4007 candidates vs 261 grouped. R=4 q=1000 b=100 sufficient 7294 vs 5408 using coarser variation. No control_outcome returned locally.
**Artifacts:** REPORT.md THREE-27, lead_snapshot.md, gap_initial.py, gap_initial.log, gap.py, gap.log, growing.py, growing.log, fast.py, fast.log, volume.py, samcalc_v3_1.py
**Priority:** high

**THREE-24 | Sparse volume evaluation**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic, nonnegative r,k. jV_j=(2k+1)V_(j−1)+(j−1)V_(j−2) and symmetry give O(1+min(r,k)) arithmetic steps. Local 3333 grid entries matched, no control_outcome returned.
**Artifacts:** REPORT.md THREE-24, fast.py, fast.log, volume.py, samcalc_v3_1.py
**Priority:** high

**THREE-18 | Second width recurrence**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed h,b≥1 as in THREE-15, u strictly positive and d positive integer with d u integral. Eventually capacity grows by d sum(u) every d second tests. One flip h=3,4 sufficient thresholds 163,267.
**Artifacts:** REPORT.md THREE-18, fixed.py, fixed.log, batches.py, samcalc_v3_1.py
**Priority:** high

**THREE-03 | Monotone optimization**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, rational weights as in THREE-02, M=n−K+1. Length times mass is Monge, giving O(n+KM log(2M)) arithmetic operations plus output.
**Artifacts:** REPORT.md THREE-03, robust.py plan, robust.log
**Priority:** high

**THREE-19 | Inverse bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Two shared flips, periodic K inverse absolute stencil sum ≤633/377, hence fixed width h≥87 has higher growth slope first. Trial stencils lengths 9 to 25, no control_outcome returned.
**Artifacts:** REPORT.md THREE-17,19, inverse.py, inverse.log, samcalc_v3_1.py
**Priority:** high

**THREE-21 | Integer range of circular loads**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic, D=2b+1≥3, K_i=D−2 min(i,D−i), V=(D²+1)/2. Integer loads admit integer preimage exactly for common parity and total divisible by V. K(I+A)=I+D J with A averaging at ±b.
**Artifacts:** REPORT.md THREE-21, circle.py, circle.log, outbox.jsonl lines 8–9, samcalc_v3_1.py
**Priority:** high

**THREE-22 | One-period sharp packing**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, positive D-periodic first multiplicities as THREE-21, b shared flips, H−1 last tests, H≥3V. Optimal floor(DH/V) less one iff remainder odd below D. Local checks b=1..30, H=3V..4V−1, no control_outcome returned.
**Artifacts:** REPORT.md THREE-22, circle.py, circle.log, samcalc_v3_1.py, outbox.jsonl line 9
**Priority:** high

**THREE-34 | Binary trailing capacity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, r ordered binary questions, one shared flip. For a spent then n fresh, store minimal prefix consumption by maximizing the yes-compatible cut. 44,928 fresh at r=20.
**Artifacts:** REPORT.md THREE-34–35, binary.py, binary.log, endpoint_first.py, endpoint.py, endpoint.log, finite.py, batches.py, outbox.jsonl line 21
**Priority:** high

**THREE-35c | Strategy replay**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local boundary checks 14,365 states through depth eight. SAMcalc bounded_replies traversals at (r,n)=(5,4),(8,22),(10,76),(12,268) reached singleton termination. No control_outcome returned.
**Artifacts:** REPORT.md THREE-35, strategy.py, strategy.log, binary.py, endpoint.py, samcalc_v3_1.py, finite.py, batches.py
**Priority:** high

**THREE-36 | Arbitrary ordered allowances**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Any finite nonnegative integer residual sequence and r binary thresholds. Max trailing zeros via largest yes-compatible prefix. Local agreement on 2,541 cases lengths 1..5 budgets 0..2 r=0..6. Depth 13 capacities 500,62,12 at b=1,2,3. No control_outcome returned.
**Artifacts:** REPORT.md THREE-36, core.py, core.log, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 22
**Priority:** high

**THREE-53 | Perfect-state rigidity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. In perfect ordered binary searches with at most one error, fresh runs have length ≤4, outer runs ≤2. Sharp at (8,11,11,11,11,14), depth 6. Local complete profile counts through depth 5 are 1,2,5,19,187. No control_outcome returned.
**Artifacts:** REPORT.md THREE-53, rigidity.py, rigidity.log, perfect.py, core.py, outbox.jsonl lines 37–40
**Priority:** high

**THREE-53b | Grouped prefix optimality**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. At full binary one-error capacity R=2^d−1, d≥3, fixed k-bit labels with contiguous copies followed by ordered comparisons require k≥R−d−1, attained by THREE-50.
**Artifacts:** REPORT.md THREE-53 and THREE-50, blocks.py, blocks.log, outbox.jsonl line 38
**Priority:** high

**THREE-55 | Online terminal recovery**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Branch by signed place bounds, drop paths with two contradictions. Example 1501 nodes and 498 survivors. Local 328 replay cases widths 8 and 11. No control_outcome returned.
**Artifacts:** REPORT.md THREE-55, glance.py, glance.log, check_glance.py, check_glance.log, many8.bin, many11.bin, samcalc_v3_1.py
**Priority:** high

**THREE-58 | Addressable departures**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed thresholds with one error. Binary heap paths and ternary wildcard partitions enable online decisions. Width 8 and 11 address tables use 34 and 1524 bytes. Local width 11 example peaks at 1356 groups. No control_outcome returned.
**Artifacts:** REPORT.md THREE-58, addresses.py, addresses.log, portable8.bin, portable8.dat, portable11.bin, portable11.dat, path8.dat, path11.dat, cubes.py, cubes.log, samcalc_v3_1.py
**Priority:** high

**THREE-59b | Census at 128 trits**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus diagram. Seeded 48 signed reports and three errors use 63399 states with peak 863. Local child count identities at widths 11,64,128. No control_outcome returned.
**Artifacts:** REPORT.md THREE-59, diagram.py, census.py, census.log, census11.json, census64.json, census128.json, samcalc_v3_1.py
**Priority:** high

**THREE-62 | Nine consecutive axes suffice**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17. Eleven trits with one error, 22 questions, axes 0..8 or 0..9. Local transcript verification and sparse sizes 6757 and 2530. No control_outcome returned.
**Artifacts:** REPORT.md THREE-62, few.sh, few.log, few11_9.bin, few11_9.dat, few11_10.bin, few11_10.dat, portable.cpp, manyverify.cpp, manyverify, codec.cpp, codec, many.cpp, basis11.txt
**Priority:** high

**THREE-63 | Four spread channels**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus C++17. At 11 trits and 22 binary steps with ≤1 error, axes floor(11j/m) for j=0..m−1 work for m=4..8. Local independent verification, no control_outcome returned.
**Artifacts:** REPORT.md THREE-63, spread.cpp, spread.sh, spread.log, spread11_4.bin, spread11_5.bin, spread11_6.bin, spread11_7.bin, spread11_8.bin, manyverify.cpp, manyverify, basis11.txt, outbox.jsonl line 46
**Priority:** high

**THREE-65 | Padded native counts**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc compatible_words handles repeated primary signed comparisons by n-site row padding. Full diagram cross-checks at n=3,11,64,128, including impossible reports in first case. No control_outcome returned.
**Artifacts:** REPORT.md THREE-65, bridge.py, bridge.log, census11.json, census64.json, census128.json, diagram.py, samcalc_v3_1.py, outbox.jsonl line 47
**Priority:** high

**THREE-66b | Eight probes at 4096 trits**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Local full counts at widths 11,64,128 agree with diagram. Seeded 4096-trit eight-probe case uses 19 cuts and nine stages, about 0.041 CPU seconds, first moment and total checked. No control_outcome returned.
**Artifacts:** REPORT.md THREE-66, arc.py, arc_census.py, arc_census.log, bridge.py, diagram.py, census11.json, census64.json, census128.json, arc11.json, arc64.json, arc128.json, arc4096.json, samcalc_v3_1.py, outbox.jsonl line 49
**Priority:** high

**THREE-68b | Native entropy agreement**
**Status:** Unconditional
**Summary & key equation(s):** SLC. Uniform 3-trit word with the four independent noisy reports in posterior3.json, mass 1123. Exact log expression has three atoms, evaluation and direct entropy intervals overlap around 2.57236165 nats. All completed, no control_outcome returned.
**Artifacts:** REPORT.md THREE-68, posterior3.json, evidence.py, post_check.py, compare_post.py, compare_post.log, THREE_POST_3 post3.json post3.submit post3.submitted.json post3.show post3.return.json, THREE_POST_3_VALUE post_val3.json post_val3.submit post_val3.submitted.json post_val3.show post_val3.return.json, THREE_POST_DIRECT post_direct.json post_direct.submit post_direct.submitted.json post_direct.show post_direct.return.json, outbox.jsonl line 50
**Priority:** high

**THREE-69 | Next noisy question**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Product weights with positive sum. Fixed symmetric flip probability for next binary probe, maximizing one-step information by closest half in each order. Local 345 nonempty orders agree with posterior_query. No control_outcome returned.
**Artifacts:** REPORT.md THREE-69, posterior.py, test_posterior.py, test_posterior.log, unrank.py, evidence.py, arc.py, samcalc_v3_1.py
**Priority:** high

**THREE-72 | External staircase**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Exact one-error ordered frontiers stream 512-byte row chunks. Losing pivot reflection (i,j)↔(j−1,i+1) halves its triangle. Local exact row comparison through 20, no control_outcome returned.
**Artifacts:** REPORT.md THREE-72, stream.cpp, stream20.log, stream20.trace, tiles.cpp, tiles20.log
**Priority:** high

**THREE-75a | List decoding**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Same joint law as THREE-74. Top-L signed miss probability ≤Pr(w≤a)+(1−Σπ_i²)/(La), all policies' success ≤Pr(w>a)+La, L≥1, a>0. For uniform K atoms posterior sampling succeeds at least w/(w+1−Σπ_i²), w=2^T/K.
**Artifacts:** REPORT.md THREE-75, outbox.jsonl line 55
**Priority:** high

**THREE-77 | Exhaustive small posterior tables**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Ordered 3 and 4 items, two-bit noise, exhaustive nonempty binary weight tables. Maximum signed-to-unrestricted gap (log 2)/2, plain median loses up to log 3 and log 4 against signed respectively. Also 480 seeded integer tables. No control_outcome returned.
**Artifacts:** REPORT.md THREE-77, spectrum.py, spectrum.log, spectrum_all3.json, spectrum_all4.json, spectrum_seed3_4.json, spectrum_seed4_3.json, spectrum_seed5_3.json, samcalc_v3_1.py
**Priority:** high

**THREE-82a | Integer universal law**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus Python. Round 4096(C_k/C_c)^β upward for β=1/2 or 3/4. Six small populations each, plus bounds including t=14999 and N=3^4096. At β=3/4 class 1985 error ≤3.797e−9. No control_outcome returned.
**Artifacts:** REPORT.md THREE-82, universal.py, universal.log, shellgame.py, samcalc_v3_1.py
**Priority:** high

**THREE-86 | Combined recovery from actual report bits**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition with external interval planner. On the two retained inputs the combined THREE-84 policy at (n,T,k,b)=(64,320,59,11),(4096,15000,2005,502) exactly recovered 64 and 4096 trits after 270 and 13856 reports. Double cumulative sums initialize the extra weights. No control_outcome returned.
**Artifacts:** REPORT.md THREE-86 and Additional THREE-86 replay, guarded_game.py, guard.py, shellgame.py, risk.py, tilt.py, polarity64.json, polarity4096.json, guarded64.json, guarded64.txt, guarded64.log, guarded4096.json, guarded4096.txt, guarded4096.log, samcalc_v3_1.py
**Priority:** high

**THREE-88 | Six channels suffice at width fourteen**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed orderings with external exhaustive verifier. On 14 trits with one arbitrary lie, floor(14j/m) axes 0≤j<m achieve 27 comparisons for m=12,10,9,8,7,6. No control_outcome returned.
**Artifacts:** REPORT.md THREE-88, sub14.sh, sub14.log, sub14_12.bin, sub14_10.bin, sub14_9.bin, sub14_8.bin, sub14_7.bin, sub14_6.bin, basis14.txt, budget.cpp, manyverify.cpp, manyverify
**Priority:** high

**THREE-89 | Capping the background**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, integer bounds using SAM recurrences. For uniform 4096 trits and t=14999 independent 1/10 changes, cap weights at L=1026 below k=2005 and add THREE-84 guard b=735. Error below 7.986e−40 with guaranteed recovery for every word and ≤735 changes.
**Artifacts:** REPORT.md THREE-89, capguard.py, capguard.log, guard.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** high

**THREE-89b | Capped replays**
**Status:** Unconditional
**Summary & key equation(s):** SAM with external interval planner. In (n,T,k,b,L)=(64,320,59,12,7),(4096,15000,2005,735,1026) the sample and front-loaded trials recovered each word. Sample bits alone sufficed at lengths 270 and 13033. No control_outcome returned.
**Artifacts:** REPORT.md THREE-89 and THREE-89b, clipped.py, guarded_game.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py, polarity64.json, polarity4096.json, clip64.log, clip64_sample.json, clip64_replay.txt, clip64_front.json, clip64_even.json, clip4096.log, clip4096_sample.json, clip4096_replay.txt, clip4096_front.json
**Priority:** high

**THREE-90 | Half-rate simultaneous protection**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under THREE-83 uniform ordered words, fixed independent error rate 0<p<1/2, target error 0<ε<1, same third-order expansion with exact correction through floor(αt) arbitrary errors for any fixed 0<α<p/2, by clipping at floor(tp−√(t log t)).
**Artifacts:** REPORT.md THREE-90, outbox.jsonl line 64
**Priority:** high

**THREE-93 | Four and five channels at fourteen trits**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed readings with external planner. Axes (0,2,5,8,11) and (0,3,7,10) each attain 27 comparisons for 14 trits with any single wrong answer. Independent replay covers all 133923132 transcripts each. No control_outcome returned.
**Artifacts:** REPORT.md THREE-93, narrow14.sh, narrow14.log, widebudget.cpp, widebudget, manyverify.cpp, manyverify, basis14.txt, narrow14_5_8.bin, narrow14_4_8.bin
**Priority:** high

**THREE-94 | Nontrivial alarm witness**
**Status:** Unconditional
**Summary & key equation(s):** External threshold algorithm. For 13 ranks, (t,k,b,L)=(8,3,1,0), observed 00010011 leaves 11,12 with one life each. The last question distinguishes them. Earlier searched t=5..7 populations in the script had no multiword alarms. No control_outcome returned.
**Artifacts:** REPORT.md THREE-94, alarm_witness.py, alarm_witness.log, alarm_witness.json, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** high

**THREE-99 | Sharp child slack**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, same assumptions and child allocation as THREE-97. At most one additional fresh fits either child, sharp from t=3. Every prescribed outer cut and feasible interior split checked for all ends through t=12. No control_outcome returned.
**Artifacts:** REPORT.md THREE-99, oscillation.py, oscillation.log, endpoint.py, finite.py, outbox.jsonl line 71
**Priority:** high

**THREE-94f | Full alarm replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus external planner, (n,T,k,b,L)=(4096,15000,2005,1165,1023). Report-only replay returned all trits at 13856 reports, front-loaded b changes took 13104. No control_outcome returned.
**Artifacts:** REPORT.md THREE-94f, alarm4096.log, alarm4096_sample.json, alarm4096_front.json, alarm4096_replay.txt, polarity4096.json, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** high

**THREE-95b | Cyclically equivalent pair directly solved**
**Status:** Unconditional
**Summary & key equation(s):** SAM with independent verifier. At 11 trits with a single lie in 22 questions, axes 0,6 also fit every word with cap 64. No control_outcome returned.
**Artifacts:** REPORT.md THREE-95b, memo.cpp, memo, memo11.sh, memo11.log, memo11_6_64.bin, manyverify.cpp, manyverify, basis11.txt, outbox.jsonl line 72
**Priority:** high

**THREE-106 | Mixed terminal cost**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For height h, fixed b, K runs and m items of allowance ≥2, weight only allowance zero by 1 and one by h+1+γ. Winners cost ≤2^h+(K+1)2^o(h), losers ≥2^h−(K+1)(m+1)2^o(h).
**Artifacts:** REPORT.md THREE-106, many_errors.md, oscillation.md
**Priority:** high

**THREE-114 | Lossless packed cache**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, exact one-lie capacity under ordered thresholds. Up to internal height 30, the slot address stores 26 key bits and the remaining key plus answer fit 64 bits. At height 46 changing both cache and estimate reduced probes from 19251459246 to 67925425. N(49,1)=10755932877130.
**Artifacts:** REPORT.md THREE-114, coupled.cpp, coupled, coupled46.log, profile.cpp, profile.log, profile.trace, compact.cpp, compact.log
**Priority:** high

**THREE-121c | Correcting the mean of the periodic term**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local comparison to the direct integral in THREE-124 exposed a sign transcription in THREE-121. The earlier +0.10300365… used +e/2 instead of −e/2, so subtract e=1/3. THREE-121 above gives the corrected interval using the original native returns.
**Artifacts:** REPORT.md THREE-121 and 124, periodic_price.md, phase_prior.py, phase_prior.log, phase_mantissa.log, phase_cert.py, phase_cert.log, phase_eval.py, phase_eval.log, THREE_PHASE_MEAN phase_mean.return.json, THREE_PHASE_DEN phase_den.return.json, outbox.jsonl line 85
**Priority:** high

**THREE-122 | Two-error search via separated runs**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered binary threshold recovery of a central two-error block surrounded outward by one-error then spent items. Displacing q left items yields S(h,|l−q|,min(l,q),d,r) and a separated two-run test which follows one recursive chain. Unit sensitivity permits any bounded fixed-point initialization with negative-case handling.
**Artifacts:** REPORT.md THREE-122, finite_price.md, double.cpp, predict.cpp, predict, compact.cpp, insert.py, outbox.jsonl line 86
**Priority:** high

**THREE-122a | Work reduction by price initialization**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM in THREE-122, t=22 empty sides, capacity 13336 in both trials. S calls 558200281 to 3972641. Predict gives 45814 at 24. Each passed 10540 gap and capacity pairs locally. No control_outcome returned.
**Artifacts:** REPORT.md THREE-122, finite_price.md, double.cpp, predict.cpp, predict, compact.cpp, double.log, predict.log, double_test.py, predict_test.py, double_test.log, predict_test.log, core.py, insert.py, pricecheck.py, pricecheck.log
**Priority:** high

**THREE-124 | Quantified periodic correction**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus SLC under THREE-120 with M=3. P has range above 0.046 by integrating the boundary series at x=4/9 and 7/9. Finite residual after subtracting P and all trends at t=22 is 2.6933387402 to ten decimal places. Both endpoint intervals contain zero locally. No control_outcome returned.
**Artifacts:** REPORT.md THREE-124, finite_price.md, periodic_price.md, phase_eval.py, phase_eval.log, phase_cert.py, phase_tasks.py, samcalc_v3_1.py, triple.log, stable3.log, pricecheck.py, pricecheck.log, THREE_PHASE_DEN phase_den.return.json, outbox.jsonl line 86
**Priority:** high

**THREE-125a | Read a design number without reducing the search population**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition under THREE-125. recurrence_stream plus subtraction ranks and unranks optimal sets. All 196144 local dialogues through q=9 recovered, including arbitrary single flips and no error. At q=4096 the count has 2844 bits. No control_outcome returned.
**Artifacts:** REPORT.md THREE-125, layouts.md, tiles7.py, tiles7.log, tiles7demo.log, core.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** high

**THREE-126a | Independent delayed bin check**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Local direct ordered allocation confirmed maxima and rejection at one more on all 1272 admissible pairs for bin schedules (3,2,2), (4,2,2), (2,3,2,2), (3,3,2,2) and on the ten selected decision examples of THREE-127 at zero and six nearby ends.
**Artifacts:** REPORT.md THREE-126–127, layouts.md, directbins.py, directbins.log, suffix.py, coupled.cpp, coupled, compact.cpp, core.py, finite.py, batches.py
**Priority:** high

**THREE-127a | Realizations of the ten decision leaves**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-127. All ten leaves occurred among 3872 suffixes with 2–9 binary rounds after two groups of 2–23 bins. One group of 2–30 bins then 2–20 binary steps exercised eight leaves in 551 trials.
**Artifacts:** REPORT.md THREE-126–127, layouts.md, suffix.py, suffix.log, suffix2.py, suffix2.log, coupled.cpp, coupled, compact.cpp, directbins.py, directbins.log
**Priority:** high

**THREE-128a | Exact recurrence of the maximizing schedules**
**Status:** Unconditional
**Summary & key equation(s):** SAM transfer_recurrence and recurrence_stream on the two tight graphs in THREE-128 give traces 792070839848372253127 and 792070839848372253129 at L=100. The local survey found seven different tight edge sets, with 13 and 15 edges in the two examples.
**Artifacts:** REPORT.md THREE-128, freedom.md, signage.py, signage.log, freedoms.py, freedoms.log, suffix.py, coupled.cpp, coupled, compact.cpp, tight.py, cycles.py, slopeprice.py, slopecore.log, samcalc_v3_1.py
**Priority:** high

**THREE-129 | Binary-only suffix restrictions**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-127 with h≥2 binary singles only. Enumeration of local child arrays rules out 1/5 and 3/4 branches at h≥6. Small tables cover the rest. A period of at most four suffices.
**Artifacts:** REPORT.md THREE-129, freedom.md, binarylocal.py, binarylocal.log, cycles.py, slopeprice.py, slopeprice.log, slopecore.cpp, slopecore, compact.cpp, slopecore.log, slopecore.trace
**Priority:** high

**THREE-131b | Two giant batches**
**Status:** Unconditional
**Summary & key equation(s):** SAM pow3 plus external integer solver, simultaneous widths 3^4096 then 3^240 then seven singles with one wrong bit total. Capacity has 2070 digits, starts 542886095678058437089060 and ends 753028498125431444758404. 9960 reduced path misses in 43.649 s. Smaller workload uses exponents 100,12.
**Artifacts:** REPORT.md THREE-131, pumping.md, wide.py, wide240.log, wide12.log, suffix.py, coupled.cpp, coupled, compact.cpp, samcalc_v3_1.py, outbox.jsonl line 95
**Priority:** high

**THREE-132a | When boundary prices collide**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local exhaustive remainders with zero or positive discards (up to reflection) show clipped prediction minus actual ranges [−1,4],[−1,2],[0,1] at K=1,2,3 respectively. M=3 and a=33,c=106 gives 20 rather than 21. No discrepancies at K=4,5,6.
**Artifacts:** REPORT.md THREE-132, separation.md, contacts.py, contacts.log, ends7.py, suffix.py, coupled.cpp, coupled, compact.cpp
**Priority:** high

**THREE-133 | A second periodic law**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one flip, first L bins then M bins then seven single thresholds. For M≥15 limiting density as L grows increases by 640 every 74 additional M bins. Joint limit N/(LM)→320/37 for L,M→∞.
**Artifacts:** REPORT.md THREE-133, separation.md, ends7.py, ends7.log, layouts.md, suffix.py, compact.cpp, coupled.cpp, coupled, outbox.jsonl line 96
**Priority:** high

**THREE-133a | Table shortcut for both workloads**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition under THREE-131b using THREE-132's table, exact agreement at both scales. Local elapsed times 0.25246 and 0.019998 seconds, one run each under concurrent load. No control_outcome returned.
**Artifacts:** REPORT.md THREE-133, separation.md, formula7.py, formula240.log, formula12.log, wide240.log, wide12.log, ends7.py, wide.py, suffix.py, compact.cpp, coupled.cpp, coupled, samcalc_v3_1.py, outbox.jsonl line 96
**Priority:** high

**THREE-134 | Fraction of a trit missing**
**Status:** Unconditional
**Summary & key equation(s):** SAM with SLC GEN5_LOG_EVALUATE at 256 bits, population N of THREE-131b. 4338−log₃ N in (0.0362470860716010547345705732950461519674,0.0362470860716010547345705732950461519675), ratio 3^4338/N differs from 333/320 by about −3.90·10^−115. No control_outcome returned.
**Artifacts:** REPORT.md THREE-134, separation.md, formula240.log, huge_log.py, huge_read.py, huge_read.log, phase_cert.py, phase_tasks.py, samcalc_v3_1.py, THREE_HUGE huge.json huge.submitted.json huge.submit huge.show huge.return.json, THREE_PHASE_DEN phase_den.json phase_den.submitted.json phase_den.submit phase_den.return.json
**Priority:** high

**THREE-135a | Every residual type**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Local weighted partition of all count pairs under THREE-135 gives 3608 representative pairs and 155 binary allowance lists, with all branches verified over 508 cached subproblems. Smaller instance 256 representatives and 23 lists.
**Artifacts:** REPORT.md THREE-135, receiver.md, everybin.py, every240.log, every12.log, fastplay.py, ends7.py, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp, tiles7.py, core.py, outbox.jsonl line 97
**Priority:** high

**THREE-135b | Indexed and bisection replay**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Both local methods recovered all 168 selected simulations per workload, including each fault group. At the larger instance 4.29191 s by bisection and 0.31711 s by direct indexing including construction. Physical transmission excluded.
**Artifacts:** REPORT.md THREE-135, receiver.md, hugeplay.py, fastplay.py, play12.log, play240.log, fast12.log, fast240.log, formula12.log, formula240.log, wide.py, ends7.py, suffix.py, tiles7.py, core.py, compact.cpp, coupled.cpp, coupled, outbox.jsonl line 97
**Priority:** high

**THREE-136a | Pure offline capacity checks**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Under THREE-136 local comparison to the compiled oracle passed 512 prices, 252 full paths and the two huge examples. At d=240,e=4096 the measured solver used 271 recorded steps and 0.057421 seconds.
**Artifacts:** REPORT.md THREE-136, tunnel.md, wave.py, wave12.log, wave240.log, wavecheck.py, wavecheck.log, wide12.log, wide240.log, wide.py, suffix.py, ends7.py, coupled.cpp, coupled, compact.cpp, samcalc_v3_1.py, outbox.jsonl line 99
**Priority:** high

**THREE-139a | Whole finite split inventory**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus exact dynamic programming under THREE-138 for T=4,…,55849. 55828 unique choices, 18 two-way ties ending at T=33820. Largest imbalance 73. In the 28398 constant-band trials no transient was needed. Periods 1,2,3 occurred 23518,2578,2302 times.
**Artifacts:** REPORT.md THREE-139, optimum.md, allwidth.py, curves.log, best.log, wave.py, split_read.py, split_read.log, samcalc_v3_1.py
**Priority:** high

**THREE-141a | Nine exact correction tables**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-141 with 2–10 terminal binary groups only, one verified period from M=500 suffices for every M≥500. At ten the maximum excess over RM/Q is 1564/869 on 361 modulo 1738. No control_outcome returned.
**Artifacts:** REPORT.md THREE-141 table, tail.md, residue_family.py, residue_family.log, wide.py, coupled.cpp, coupled, compact.cpp, slopeprice.py, suffix.py
**Priority:** high

**THREE-144a | Equal test and reordered ending witnesses**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-143. At b=3 with eight terminal tests (4,6) vs (2,7,2) reverse at 2,6. At b=2 (6,3) vs (3,6) reverse at 3 and (6,5) vs (14,2) at 2,9. Finite versions in priceop.log through r=24 with each wide count 3^30. No control_outcome returned.
**Artifacts:** REPORT.md THREE-144, tail.md, priceop.py, priceop.log, tailprices.py, periodic.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** high

**THREE-146 | Restoration of a linear price**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-145. Wide groups replace f by u(1−a−c)₊ with u=f(u,u), additional error ≤4u/M. Binary and wide groups on linear input add 1 and 2 to p respectively at leading order.
**Artifacts:** REPORT.md THREE-146, fluid.md, outbox.jsonl lines 105,107
**Priority:** high

**THREE-148 | Put a lone finite group first**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-147, insert one finite group M among k≥1 growing groups before linear price p≥3. First strictly best at M≥3 by g′=1−MΣz_i²/D²<0. Later positions weakly worsen, binary ties. Earlier two-order argument uses positive shifted quartic with coefficients 31,138,72,14,1.
**Artifacts:** REPORT.md THREE-148 and THREE-150 calculation, fluid.md, fluid.py, fluid.log, samcalc_v3_1.py, outbox.jsonl lines 106–107
**Priority:** high

**THREE-149 | Exact saturation threshold**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-147. For M≥3 paired price equals p+4 iff M/(p+4)≥1−e_(M−2). For integer p=3 threshold 5, for integer p≥4 threshold p+3. Tested M=2–81 and p=3–44. No control_outcome returned.
**Artifacts:** REPORT.md THREE-149, fluid.md, fluid.py, order_test.py, order_test.log, samcalc_v3_1.py, outbox.jsonl line 106
**Priority:** high

**THREE-152 | Infinite size comparison by a short polynomial check**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-151. Unclipped additions A_j increase in size at p≥3. For n≥7 and p,q≥4, d_n(q)/d_m(q)>A_n(p)/A_m(p), d=−A′. Cleared coefficients through j=23, geometric derivative estimates thereafter. Small-pair compositions to degree 80 cover n≤6.
**Artifacts:** REPORT.md THREE-152, switches.md, commute.py, commcert.py, commute.log, commcert.log, samcalc_v3_1.py
**Priority:** high

**THREE-153 | Exact switching intervals**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-151. For 105 pairs n≤17, exact sign at p=3 then 22 bisections if needed on [3,n+2]. (3,4) crosses in [13599357/4194304,106245/32768]. No control_outcome returned.
**Artifacts:** REPORT.md THREE-153, switches.md, switch.py, switch.log, fluid.py, samcalc_v3_1.py, outbox.jsonl line 109
**Priority:** high

**THREE-154a | Comparison against every permutation**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-154. All multisets of length 2–5 over sizes 2–7 at prices 3,13/4,4,6. Of 252 five-entry lists at p=3, 91 strictly exceed both monotone orders in capacity. No control_outcome returned.
**Artifacts:** REPORT.md THREE-156 reproduction, scheduling.md, multigroup.py, multigroup.log, fluid.py, samcalc_v3_1.py
**Priority:** high

**THREE-156a | Integer accuracy and overlap**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local initial order search resolved 1361 of 1365 cases on the integer-price subset of THREE-154a. Repeated 5 at p=3 tied for lengths 2–5, corrected algebraically to 1365 resolved. 2664 one-step checks had scaled error <2.53. Six-size ten-trit control still succeeded, 3…102 at ten trits flagged overlap at 49,50.
**Artifacts:** REPORT.md THREE-156, scheduling.md, ordercheck_initial.py, ordercheck_initial.log, orderfast_initial.py, ordercheck.py, ordercheck.log, orderfast.py, multigroup.py, fluid.py, samcalc_v3_1.py, outbox.jsonl line 112
**Priority:** high

**THREE-158 | A reciprocal cancels the large marginal**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-155 with x=p+4(k−i)≥16. The difference between trajectories at x+4 and x, subtracted from four, tracks 2/x−2/T_j with one-step error (−20/m+16/m²)/T_j² within 8/(xT_j²)+220/T_j³. Resolvent remainder (37) for arguments ≥4.
**Artifacts:** REPORT.md THREE-158, marginal.md, switches.md, outbox.jsonl line 113
**Priority:** high

**THREE-159a | Three incorrect transition predictions**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Under THREE-157 extrapolating (36) missed marginal signs at (i,k)=(4,6),(5,9),(7,17). Physical price at k=17 strictly worse with 7 than 6. Direct split comparison through k=100 differed also at 1,2,3 with 1 outside domain.
**Artifacts:** REPORT.md THREE-159, marginal.md, squareorder.py, square_table.log, square100.log, cutoffcheck.py, cutoffcheck.log, orderfast.py, samcalc_v3_1.py, outbox.jsonl lines 113–114
**Priority:** high

**THREE-162 | Predicted center versus a million pairs**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM native_log under THREE-161. At p=3, k=10^6 the unrounded prediction omitting the error lies in (800020.28838,800020.28841) for j+2 and (500004.62709,500004.62710) for 4j−1. Scaled marginal residual magnitudes below .0035,.000075. No control_outcome returned.
**Artifacts:** REPORT.md THREE-162, boundary.md, phase_order.py, phase_order.log, orderfast.py, orderfast_initial.py, orderfast.log, million.log, samcalc_v3_1.py, outbox.jsonl line 112
**Priority:** high

**THREE-95d | Reusing complete branches**
**Status:** Unconditional
**Summary & key equation(s):** SAM signed orders 0,5 at eleven trits, one flip in 22 comparisons. A new policy uses 441319 nodes, found with 13762098 visits including 1951232 complete branch copies. Independent replay checked 4074381 transcripts. No control_outcome returned.
**Artifacts:** REPORT.md THREE-95d, reuse.cpp, reuse.sh, reuse.log, reuse.trace, reuse11.bin, memo.cpp, memo, basis11.txt, manyverify.cpp, manyverify
**Priority:** high

**THREE-163 | Slow growth creates a fourth-root term**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-160 with m_j=c j^a+O(1), c>0 and 0<a<1. Formula (42) locates k−i with correction of order i^(a(1−a)). At a=1/2 subtract 5π i^(1/4)/(8√c).
**Artifacts:** REPORT.md THREE-163, slow.md, boundary.md, slowsizes.py, slowsizes.log, slowsizes.err, orderfast.py, samcalc_v3_1.py
**Priority:** high

**THREE-164 | Price summed to vanishing error**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-160, Σ1/(jm_j)<∞ and x→∞. G_i=p+4k−2Σ_(j≤i)1/m_j+(1/2)log((x+4i)/x)+o(1). For m_j=2+c floor √j, c=1,4 and p=3, K=10^6 the verified increasing lengths are 204,969. No control_outcome returned.
**Artifacts:** REPORT.md THREE-164, slow.md, boundary.md, slowsizes.py, slowsizes.log, slowsizes.err, orderfast.py, samcalc_v3_1.py
**Priority:** high

**THREE-167 | A single common displacement suffices**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-166 even if all thresholds move by the same unknown integer shift. Restrict the apparent rank to the central range and use the nonempty nominal bins, obtaining the same maximum population.
**Artifacts:** REPORT.md THREE-167, drift.md
**Priority:** high

**THREE-171a | Zero-gain extrapolation fails**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local extension of (43) assigning zero to every large radius fails at a sharp and a radius-six cut both centered at 12. They fit 24 instead of 22. At (11,22,16) radii (0,0,13) fit 33, enlarging the last to 14 fails at the 29-window starting at 2.
**Artifacts:** REPORT.md THREE-171, hardware.md, hardware.py, hardwarecheck.py, hardwarecheck.log, jitter.py, outbox.jsonl lines 116–119
**Priority:** high

**THREE-171b | Missing bound for double payments**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local initial construction failed at n=2,r=0,s=2,t=1 by attempting to double a central payment. The first three bounds for n=2,r=0,s=3,t=1 allowed gain four, corrected to three by fourth bound in (44). Endpoint-first construction works.
**Artifacts:** REPORT.md THREE-171, hardware.md, hardware_initial.py, hardware_initial.log, hardware.py, hardware.log, hardwarecheck.py, hardwarecheck.log, jitter.py, outbox.jsonl lines 120–121
**Priority:** high

**THREE-180 | Exhaustive finite inventory checks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-177. Path optimizer and donation formula agree across 116279 multisets through seven tests over radii 0…13. C++ excludes one extra rank in 8373934 layouts over 679 multisets through three tests. Closed rule agrees on 59049 five-tuples of grouped counts 0…8. No control_outcome returned.
**Artifacts:** REPORT.md THREE-180, inventory.md, inventory.py, inventory.log, inventory_test.py, inventory_test.log, tiny_upper.txt, tiny.cpp, tiny.log, price_list.py, price_list.log, tariff.py, tariff.log, assemble.py, assemble.log, assemble_test.log, hardware.py, jitter.py, samcalc_v3_1.py, outbox.jsonl lines 128,130
**Priority:** high

**THREE-183a | Implicit and explicit receiver checks**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM under THREE-182. 38759 inventories through six tests gave 167477 labels, 789983 threshold checks, with 167107 direct plays through three tests. Additional 330 large bank plays and 19836 boundary inversions on large random counts. No control_outcome returned.
**Artifacts:** REPORT.md THREE-183, implicit.md, field.py, fieldcheck.py, fieldcheck.log, fieldcheck.err, fieldlarge.log, instant.py, instantcheck.py, instant_small.log, instant_large.log, assemble.py, hardware.py, jitter.py, tariff.py, samcalc_v3_1.py
**Priority:** high

**THREE-181a | Worst inventories through fifteen tests**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ordered threshold verification under THREE-181, q=1 to 15, n sharp and n radius-seven plus a radius-two if odd. All 27883 optimal placements up to naming gave 6304714 incompatible designated pairs, 721528 requiring the suffix check. No control_outcome returned.
**Artifacts:** REPORT.md THREE-181a, covered.md, inventory.md, incompatible.py, incompatible.log, incompatible.err, hardware.py, arm.py, jitter.py, samcalc_v3_1.py
**Priority:** high

**THREE-184a | Mixed message and separation checks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-184. All 177155 ordered edge words of length 1..5 passed centered encoding, one seed-116 offset vector per word gave 49412 compatible pairs among 11158491 retained pairs, exclusively opposite arms at six. Middle lengths 8..12 all lost between two six-fresh arms with six exterior spent per side. No control_outcome returned.
**Artifacts:** REPORT.md THREE-184, covered.md, fullalphabet.py, fullalphabet.log, fullalphabet.err, hardware.py, arm.py, jitter.py, samcalc_v3_1.py
**Priority:** high

**THREE-187 | Exhaustive minimal forbidden windows**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-185 with integer symmetric radii and h sharp singles. For b=1,h=1..8 the counts are 2,2,3,1,3,5,9,100 with largest effective radii 0,0,0,0,4,4,13,26. For b=2,h=5..8 counts 6,3,1,5 and radii 0,0,0,7. Each maximum has an explicit working added test. No control_outcome returned.
**Artifacts:** REPORT.md THREE-187, windows.md, windows.py, core.py, finite.py, batches.py, windows.log, w8.log, w8.err, windows_1_1.txt, windows_2_1.txt, windows_3_1.txt, windows_4_1.txt, windows_5_1.txt, windows_6_1.txt, windows_7_1.txt, windows_8_1.txt, windows_5_2.txt, windows_6_2.txt, windows_7_2.txt, windows_8_2.txt
**Priority:** high

**THREE-188a | Price controls and radius-seven rescue**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-188, radii 0..5 and 0..8 respectively. All 3002 and 24309 inventories through eight tests passed construction, all 923 and 5004 through six passed raw checks, 12938 and 13613 first-excluded center tuples failed through three. At b=2 four sharp plus radius seven give 17 versus 16 with eight. No control_outcome returned.
**Artifacts:** REPORT.md THREE-188, windows.md, change.py, change.log, change.err, change_demo.log, core.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** high

**THREE-48b | Search limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM eight trits. Last seven questions allowed an alternate, every j=1..7 hit 10001 states. Last 8..10, j=1,2,4,6 hit 120001 and j=7 succeeded. No control_outcome returned. Minimum late-node count open.
**Artifacts:** REPORT.md THREE-48, pivot8.py, pivot8.log, wider.py, wider.log, pivot8_7_8.json, pivot8_7_9.json, pivot8_7_10.json, core.py, endpoint.py, samcalc_v3_1.py
**Priority:** medium

**THREE-42b | Encoding diagnostics**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local height-19 sampled rows 271597 stretches in 5394527 entries. Top 254 width/jump pairs ~50.72%, dictionary not adopted. Histogram display pipe closed early, full counts retained. No control_outcome returned.
**Artifacts:** REPORT.md THREE-42, density.cpp, density, density.log, density.trace, distribution.cpp, distribution, distribution.log, distribution.trace
**Priority:** medium

**THREE-40b | Two-sided replacement checks**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Every endpoint replacement pair m+l≤N_t through t=12 passed local room check including 36315 at 12. No control_outcome returned.
**Artifacts:** REPORT.md THREE-40, replace_check.py, replace_check.log, endpoint.py, depth.log, finite.py, batches.py
**Priority:** medium

**THREE-31a | Oversized bin item**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, abstract cleanup (4,4,4), b=2. Initial cost rule allowed item above bin budget. Local assertion failed, no control_outcome returned. Replaced by THREE-30.
**Artifacts:** REPORT.md THREE-31, cleanup_initial.py, cleanup_initial.log, cleanup.py
**Priority:** medium

**THREE-31b | Unprotected branch**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, abstract cleanup five blocks of 256, b=2. Singleton bin still receives erroneous reports, local child assertion failed. No control_outcome returned. Replaced by THREE-30.
**Artifacts:** REPORT.md THREE-31, cleanup_unprotected.py, cleanup_unprotected.log, cleanup.py
**Priority:** medium

**THREE-31c | Protected branch checks**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Local abstract sequences lengths 1..5 at (A,r,b)=(32,3,1),(256,5,2),(2048,7,3) gave 62,363,1364 passing. SAMcalc b=1..4 retained just index 6 of 13 on protected path. No control_outcome returned.
**Artifacts:** REPORT.md THREE-31, cleanup.py, cleanup.log, protect.py, protect.log, samcalc_v3_1.py
**Priority:** medium

**THREE-25 | Guard loss and finite parameter scan**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, local R=3 q=20b replay b=1,2,4,8. R=4 q=b floor(sqrt b), standard d bound zero b=10,100,1000. 64 settings lift b=1000 to 8296, b=10^32 reaches ≥999999 ppm of leading expression. No control_outcome returned. Optimal d unsolved.
**Artifacts:** REPORT.md THREE-23–24, growing.py, growing.log, fast.py, fast.log, volume.py, samcalc_v3_1.py
**Priority:** medium

**THREE-04 | Finite checks**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local containment passed 836 designs n=2..5 q=0..5 b,e=0..1 with optimum costs checked for w_i=i+1. Binary nonzero priors n=1..8 matched tree depths 0..3.
**Artifacts:** REPORT.md THREE-04, robust.py, robust.log, samcalc_v3_1.py, mappings.txt
**Priority:** medium

**THREE-05 | Median shortcut**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local one noiseless threshold median agrees on [5,1,1,1] but gives 2.2 versus optimum 2 on [4,3,2,1].
**Artifacts:** REPORT.md THREE-04, robust.py, robust.log, example.py, example.log, samcalc_v3_1.py
**Priority:** medium

**THREE-08 | Batch checks**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Locally replayed 35 endpoint-using designs b=1..2 q=1..5 p=1..7, binomial checks R=1..8 b=0..8 and corrected packing traversal n=747,91,2012 for (R,q,b)=(3,20,1),(2,40,2),(4,15,1).
**Artifacts:** REPORT.md THREE-08–09, batches.py, batches.log, volume.py, volume.log, samcalc_v3_1.py
**Priority:** medium

**THREE-09 | Rounding correction**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local assert r failed for q=20 R=3 b=1 charging previous volume. THREE-07–08 replace it with current volume and final interval packing.
**Artifacts:** REPORT.md THREE-08–09, volume_initial.py, volume.py, volume.log
**Priority:** medium

**THREE-10 | Offset entropy**
**Status:** Unconditional
**Summary & key equation(s):** SAM native information. Uniform signed offsets R=3 b=1 give ln(7) nats, CERTIFIED_ENTROPY at 128 bits.
**Artifacts:** REPORT.md THREE-10, ent.json, ent.submit, ent.submitted.json, THREE_OFFSET ent.return.json
**Priority:** medium

**THREE-11 | Finite widths**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Exact general finite capacity for R≥3 batches sharing b flips left open by the volume inequalities, subsequently resolved in THREE-12.
**Artifacts:** REPORT.md THREE-08–09, volume.py, volume.log
**Priority:** medium

**THREE-35a | Cache and helper**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local binary triple-state loop interrupted after r=18 with million-entry cache full, endpoint reached r=20. First helper at r=0 assumed n=1 for nonempty fresh block, generalized to a+n. No control_outcome returned.
**Artifacts:** REPORT.md THREE-35, binary.py, binary.log, endpoint_first.py, endpoint.py, endpoint.log
**Priority:** medium

**THREE-35b | Constant cut**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local replay of four truths at depth five reached a constant maximizing cut. Assertion failed. Replaced by any separating cut since unchanged state fits the next depth. No control_outcome returned.
**Artifacts:** REPORT.md THREE-35, strategy_initial.py, strategy_initial.log, strategy.py, strategy.log
**Priority:** medium

**THREE-53a | Earlier run bound fails**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Local depth-six perfect profile (0,0,11,11,11,14) refutes the initial universal bound of two, corrected in THREE-53. No control_outcome returned.
**Artifacts:** REPORT.md THREE-53, island.py, island.log, core.py, perfect.py, outbox.jsonl lines 36–40
**Priority:** medium

**THREE-56a | Tie order matters**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM plus C++17. Original GNU sort conventions locally give 26 and 1473 bytes at widths 8,11. Imposing stable ties on those same trees costs 1259 and 56783. No control_outcome returned.
**Artifacts:** REPORT.md THREE-56, codec.cpp, codec, codec.sh, codec.log, many.cpp, many8.bin, many11.bin, basis8.txt, basis11.txt, sparse8_0.dat, sparse8_0.bin, sparse8_1.dat, sparse8_1.bin, sparse11_0.dat, sparse11_0.bin, sparse11_1.dat, sparse11_1.bin
**Priority:** medium

**THREE-52b | Layout enumeration through d=64**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. In THREE-52 parity layout model d=4..64, t=2,3,4 have respectively 8,4,0 successful d. No control_outcome returned.
**Artifacts:** REPORT.md THREE-52b, grammar.py, grammar.log, perfect.py
**Priority:** medium

**THREE-63a | Limited spread search**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM plus C++17. Same task m=2,3 exceeded 20 million visits. Local m=3 resolved in THREE-63b. No control_outcome returned.
**Artifacts:** REPORT.md THREE-63, spread.cpp, spread.sh, spread.log, budget.cpp, budget.log, basis11.txt
**Priority:** medium

**THREE-76 | Earlier smoothed entropy bounds**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Same joint law as THREE-74. Decreasing curvature f''=1/max(1,x) gives one nat regret, superseding initial 1+1/e for independent flips. Both strengthened by THREE-74.
**Artifacts:** REPORT.md THREE-76, outbox.jsonl lines 53–55
**Priority:** medium

**THREE-94b | A second switch swaps the answer**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local trial with the THREE-94 prefix and a second switch at the last cut swaps ranks 11 and 12 outside the single-change guarantee.
**Artifacts:** REPORT.md THREE-94, alarm_witness.py, alarm_witness.json cases 2 and 4, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** medium

**THREE-94c | Complete alarm counts**
**Status:** Unconditional
**Summary & key equation(s):** SAM-assisted interval tests. Zero losses through b for every transcript at (n,t,k,b,L)=(2,8,3,1,1),(3,10,4,1,0),(2,12,4,2,0),(2,16,6,3,1). Generic mean bound exceeds one here. Local flat zero-charge test passes with explicit flat branch. No control_outcome returned.
**Artifacts:** REPORT.md THREE-94, alarm_test.py, alarm_test.log, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** medium

**THREE-94e | Prefix policy replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus external prefix policy. (64,320,59,18,5) sample, front and even schedules need 270,248,216 reports respectively. Report-only sample replay recovers the full word. No control_outcome returned.
**Artifacts:** REPORT.md THREE-94, alarm64.log, alarm64_sample.json, alarm64_front.json, alarm64_even.json, alarm64_replay.txt, polarity64.json, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** medium

**THREE-96c | Protected cap receiver**
**Status:** Unconditional
**Summary & key equation(s):** SAM composition with external planner, 64 trits, 320 reports, k=59,b=27,L=28. Sample, front, even schedules finish correctly at 270,264,237 reports. No control_outcome returned.
**Artifacts:** REPORT.md THREE-96, self64.log, self64_sample.json, self64_front.json, self64_even.json, self64_replay.txt, polarity64.json, self_game.py, selfcap.py, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** medium

**THREE-122b | Two-error price residual**
**Status:** Unconditional
**Summary & key equation(s):** SAM plus external integer policies, uniform binary ordered search as in THREE-108. At t=24 subtract V_t(2)+(t+1)(2^t/N(t,1)−t−1) from 2^t/N(t,2) to obtain 47324558964/7028760973, converging along the sequence to c₂. Limiting error at 24 unknown.
**Artifacts:** REPORT.md THREE-122, finite_price.md, pricecheck.py, pricecheck.log, compact.log, double.log, predict.log, stable3.log, triple.log, samcalc_v3_1.py, all_orders.md
**Priority:** medium

**THREE-123a | Missing lower odd trials in preliminary argument**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. First solver omitted descent after failed tie trial. All 474 end pairs through 3 and uniform rows through 22 matched the repaired solver. No proof of universal equality claimed.
**Artifacts:** REPORT.md THREE-123, finite_price.md, triple.cpp, triple.log, triple_test.py, triple_test.log, stable3.cpp, stable3, stable3.log, stable3_test.py, stable3_test.log, finite.py, pricecheck.py, pricecheck.log
**Priority:** medium

**THREE-125b | Locally forbidden thresholds**
**Status:** Unconditional
**Summary & key equation(s):** SAM balanced_product with two-state integer transfer, THREE-125 with independent allowed-offset sets. Six-site mask repeated 1,2,4 times gives 7,49,2401 layouts. First two checked by enumeration locally. No control_outcome returned.
**Artifacts:** REPORT.md THREE-125, layouts.md, tiles7.py choices and check, tiles7.log, samcalc_v3_1.py
**Priority:** medium

**THREE-129a | Seven exceptional densities through 45**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-129. Positive gain over u occurs only at 2,5,8,10,31,34,35 among h=2,…,45. At 31 the gain is one.
**Artifacts:** REPORT.md THREE-129, freedom.md, slopecore.cpp, slopecore, compact.cpp, slopecore.log, slopecore.trace, slopeprice.py, slopeprice.log, outbox.jsonl line 87
**Priority:** medium

**THREE-129b | Is period four necessary?**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local child filter for a possible binary 1/4 case still allowed 36 abstract pairs. Initial restriction of response displacements to [−1,1] hit an assertion. Corrected rectangle enumeration uses [−2,1].
**Artifacts:** REPORT.md THREE-129, freedom.md, corners_prior.py, corners.py, corners.log, binarylocal.py, binarylocal.log
**Priority:** medium

**THREE-130a | Earlier window bounds**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-130. Potential spreads at most 36 and component bounds give 1782 sufficient edges. A direct avoiding path test with lowered endpoints gives 809. THREE-130 improves both.
**Artifacts:** REPORT.md THREE-130, pumping.md, spread.py, spread.log, trimlaw.py, trimlaw.log, pump.py, pump.log, tight.py, cycles.py, slopeprice.py
**Priority:** medium

**THREE-131a | Trimmed and full paths agree**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Locally all 456 comparisons on 19 tails with first bin counts in 310–399 agreed, including overfull and nearly full spent ends, covering periods 2 through 5.
**Artifacts:** REPORT.md THREE-131, pumping.md, wide_test.py, wide_test.log, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp
**Priority:** medium

**THREE-132b | Independent finite comparisons of separated costs**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Local full path check on 15879 unordered end pairs with M≤9 and a,c≤10M+2, then 220 seeded K≥6 trials through M=2004 plus density tests. All matched.
**Artifacts:** REPORT.md THREE-132, separation.md, endscheck.py, endscheck.log, ends7.py, wide.py, suffix.py, compact.cpp, coupled.cpp, coupled
**Priority:** medium

**THREE-139b | Short group replay**
**Status:** Unconditional
**Summary & key equation(s):** No control_outcome returned. Locally 39564 tests recovered all ranks at T=4 through 14 with no fault or each single possible reversal, including M<6 via direct pairs. Minimum budget at and above each capacity checked.
**Artifacts:** REPORT.md THREE-139, optimum.md, split_read.py, split_read.log, best.log, curves.log, minimum.py, instrument.py, wave.py, tiles7.py, core.py, finite.py, batches.py, samcalc_v3_1.py
**Priority:** medium

**THREE-144b | Small suffix inventory**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Ordered transcript products ≤32 through b=4 and ≤48 through b=5 gave 135 and 280 suffix profiles. Reversal scans through r=60 grouped by permutation, transcript count, test cost and unrestricted pairs. Permuting (6,8) flips preference twice at b=4. Empty classes concern these finite scans only. No control_outcome returned.
**Artifacts:** REPORT.md THREE-144 survey, tail.md, tailprices.py, extendprice.py, multicross.py, periodic.py, finite.py, batches.py, prices32.log, prices32survey.log, prices48.log, prices48.err, multi32.log, multi48.log
**Priority:** medium

**THREE-152a | Rate test started too early**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local stronger coefficient test at p=3+x had negative rate coefficients for 3→4,3→5,5→6,7→8. Shifted checks at 1/2,3/4,1,2,3. Starting at 4 and bypassing 3→4 suffices for (34).
**Artifacts:** REPORT.md THREE-152, switches.md, commute.py, commcert.py, commute.log, commcert.log, samcalc_v3_1.py
**Priority:** medium

**THREE-162a | Small-size shifts missed**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local floors after dropping the remainder in THREE-161 matched all tested powers 10^1 through 10^6 at 4j−1 but missed 10 and 100 for j+2. At 100 the center near 81.868 gives 81 instead of 83.
**Artifacts:** REPORT.md THREE-162, boundary.md, phase_order.py, phase_order.log, orderfast.py, orderfast_initial.py, orderfast.log, million.log, samcalc_v3_1.py
**Priority:** medium

**THREE-93c | Memoized three-channel trials**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM signed primary orders, width 14 depth 27 with one flip. No control_outcome returned. At local limit 1.1 billion visits, axes 0,4,9 with factors 16 and 32, 0,5,9 with 16 and 0,5,10 with 32 remained inconclusive. No policy file produced.
**Artifacts:** REPORT.md THREE-93c, memo14.sh, memo14.log, memo.cpp, memo, basis14.txt, manyverify.cpp, manyverify
**Priority:** medium

**THREE-168a | Contiguity and spent count error**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local first version asserted contiguity after losing every fresh position and omitted newly spent ranks in left count. Both example and sweep raised AssertionError. Explicit rank mapping and corrected counting resolved both.
**Artifacts:** REPORT.md THREE-168, drift.md, jitter_initial.py, jitter_initial.log, jittercheck_initial.log, jitter.py, jitter.log, jittercheck.log, samcalc_v3_1.py
**Priority:** medium

**THREE-173a | A symmetric padding estimate is too coarse**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local capacities with symmetric spent ends at even lengths 8…36 show only six fresh fit at 36, insufficient for the proposed eight. Actual reach resolves by limiting total length to 50.
**Artifacts:** REPORT.md THREE-173, message.md, paritycert.py, paritycert.log, jitter.py
**Priority:** medium

**THREE-189a | Branch list coverage**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under THREE-189. Extremal construction matched through q=12,b=1..4, all raw patterns covered through q=8 there. For each b=1..3 additionally 62962 reports across 1473 banks through q=6 covered, including seed-116 ties. No control_outcome returned.
**Artifacts:** REPORT.md THREE-189, dominate.md, dominate.py, dominate.log, covercheck.py, covercheck.log, covercheck.err
**Priority:** medium

**THREE-190a | Unlimited error budget family**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM under THREE-190. Whether the two finite profile hypotheses hold for all b remains open. No control_outcome returned.
**Artifacts:** REPORT.md THREE-190, wings.md, wings.py, wings.log, wings.err, core.py, finite.py, batches.py
**Priority:** medium

**THREE-00 | Source identity and offline routes**
**Status:** Unconditional
**Summary & key equation(s):** Built-in SAM 3.1.0, staged source SHA-256 bda04cc58d0caf1af0ff6732b069c3b40f900d03c21c5af7cd51e4cdcd27f2e5. Three paired source and import digests match. Eleven retained live returns completed before admission ended. No control_outcome returned.
**Artifacts:** REPORT.md THREE-00, mappings.txt, samcalc_v3_1.py, sam_gaussian_kernel.py, test_v31.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md, UPGRADE_INDEX.md, READING_NOTES.md, newrank.md, firstguide.md, introduction.md, opening.md
**Priority:** medium

**THREE-93d | Fourteen-trit search with subtree reuse**
**Status:** Open / Diagnostic
**Summary & key equation(s):** External search on SAM signed readings, 14 trits, one wrong bit, 27 questions on axes 0,4,9, factor 96. At 1100000000 visits no verified three-axis policy. This leaves THREE-93 intact. No control_outcome returned.
**Artifacts:** REPORT.md THREE-93d and THREE-95d, reuse.cpp, reuse.sh, reuse.log, reuse.trace, memo.cpp, memo, basis14.txt, manyverify.cpp, manyverify
**Priority:** medium

**THREE-38b | Depth resource boundary**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local loop to 31 interrupted after 28 completed. Direct-mapped 2^26 slots, elapsed seconds recorded per completed depth only. No control_outcome returned.
**Artifacts:** REPORT.md THREE-38, depth.cpp, depth, depth.log
**Priority:** low

**THREE-54a | Stream name collision**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Initial local C++17 build failed on ambiguous data, fixed by renaming to policy_stream. No control_outcome returned.
**Artifacts:** REPORT.md THREE-54, manyverify_initial.cpp, manyverify.cpp, manyverify, check11.log
**Priority:** low

**THREE-52c | Five extra steps**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Same layout model t=5. Of 61 local cases 21 reached 100000 intermediate ceiling and 40 finished with no layout. No control_outcome returned.
**Artifacts:** REPORT.md THREE-52b, grammar.py, grammar.log rows prefixed 5, perfect.py
**Priority:** low

**THREE-62a | Consecutive axis search limit**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM plus C++17. Same 11-trit task with first 2..8 channels, each exceeded 2000000 visits locally. No control_outcome returned.
**Artifacts:** REPORT.md THREE-62, few.sh, few.log, portable.cpp, basis11.txt
**Priority:** low

**THREE-63c | Local budget diagnostics**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM plus C++17. Same task. Lower tried factors inconclusive before successes, pairs (3,6),(2,6) inconclusive for factors 1,4,16. No control_outcome returned.
**Artifacts:** REPORT.md THREE-63, budget.cpp, budget.sh, budget.log, basis11.txt
**Priority:** low

**THREE-68a | Empty posterior**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM plus Python. Disjoint certain bands at one trit give Z=0, so normalization is undefined. Local observation, no control_outcome returned.
**Artifacts:** REPORT.md THREE-68, evidence.py, post_check.py, post_check.log, arc.py, samcalc_v3_1.py
**Priority:** low

**THREE-71a | Low budget attempts**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM plus C++17. Eleven trits with 22 steps and one wrong report, 0 paired with each other axis inconclusive at factors 1,4,16. Pair 0,5 resolved at 64. No control_outcome returned.
**Artifacts:** REPORT.md THREE-71, pair.sh, pair.log, budget.cpp, basis11.txt
**Priority:** low

**THREE-71b | Other column distances**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM plus C++17. Pair 0 with offsets 1..4 at width 11 inconclusive with factors 64,256. No control_outcome returned.
**Artifacts:** REPORT.md THREE-71, extrapair.sh, extrapair.log, budget.cpp, basis11.txt
**Priority:** low

**THREE-77a | Empty cell representation**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Local harness indexed past an empty subtree represented by one zero, corrected by padding. No control_outcome returned.
**Artifacts:** REPORT.md THREE-77, spectrum_initial.py, spectrum.py, spectrum.log
**Priority:** low

**THREE-80b | Pair indexing**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Initial local cross-check used flat offset 5 for nested risk pair and raised IndexError. Corrected in tilt.py. No control_outcome returned.
**Artifacts:** REPORT.md THREE-80, tilt_initial.py, tilt.py, tilt.log, risk.jsonl
**Priority:** low

**THREE-84b | Guard criterion fails to certify**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. N=27,t=16,k=5,b=2 gives NG=90477>65536. Initial unpacking of absent scale failed locally. Corrected code reports inconclusive. No control_outcome returned.
**Artifacts:** REPORT.md THREE-84, guard_initial.py, guard_initial.log, guard.py, guard.log
**Priority:** low

**THREE-84c | Negative discarded probability**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM. Local code squared the binomial coefficient instead of the weight. All risk values from that attempt superseded by THREE-84a after correction and range assertion. No control_outcome returned.
**Artifacts:** REPORT.md THREE-84, guard_bad_tail.py, guard_bad_tail.log, guard.py, guard.log
**Priority:** low

**THREE-88b | Initial five-axis search cutoff**
**Status:** Open / Diagnostic
**Summary & key equation(s):** External search on SAM signed readings. No control_outcome returned. Local m=5 search ended at 60 million visits with cap 4. Resolved with more visits in THREE-93.
**Artifacts:** REPORT.md THREE-88, sub14.sh, sub14.log, basis14.txt, budget.cpp
**Priority:** low

**THREE-94d | Prefix guard does not fit**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local NG≥2^t at (n,t,k,b,L)=(2,11,4,2,0),(3,13,5,2,2),(3,15,6,3,0). Initial absent-scale TypeError corrected to explicit infeasibility.
**Artifacts:** REPORT.md THREE-94, alarm_initial.log, alarm_test.py, alarm_test.log, alarm_game.py, alarm.py, guard.py, shellgame.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** low

**THREE-96b | Earlier clipping still useful**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Under THREE-96 at t=12199,k=1217,n=4096 no tested b from 880 to 965 met the doubled unguarded risk allowance with L=b+1. THREE-91 alternatives do meet it for some b.
**Artifacts:** REPORT.md THREE-96, selfcap.py, selfcap.log, alarm.py, alarm.log, guard.py, tilt.py, risk.py, samcalc_v3_1.py
**Priority:** low

**THREE-93b | Three-axis budget trials**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. At 14 trits and 27 comparisons with one lie, local search on axes 0,4,9 at both 8 and 64 stopped after 700000000 visits.
**Artifacts:** REPORT.md THREE-93b, narrow14.log, narrow14.sh, basis14.txt, widebudget.cpp, widebudget
**Priority:** low

**THREE-95c | Incomplete two-axis trials**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local searches at 11 trits and 22 questions with one lie and axes 0,j were inconclusive for j=1..10 at cap 4 and j other than 5,6 at cap 64.
**Artifacts:** REPORT.md THREE-95b, memo.cpp, memo, memo11.sh, memo11.log, basis11.txt
**Priority:** low

**THREE-101b | Clamp the decreasing iteration**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local unguarded lower endpoint version ran through 31. The exterior update now uses max(l,f(n)) to keep the next argument inside the domain. No incorrect root count observed in the first trial.
**Artifacts:** REPORT.md THREE-101, coupled_first.cpp, coupled.log, coupled.cpp, coupled, coupled46.log
**Priority:** low

**THREE-113b | Omitted edge cutoff**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local initial q≥1 restriction returned −1 instead of a feasible zero at t=6,b=1,L=(1,3),R=six zeros, propagating to an undercount at t=9. Corrected to q≥0 in THREE-113.
**Artifacts:** REPORT.md THREE-113, insert_initial.py, insert_initial.log, insert_debug.py, insert_debug.log, insert_test.py, insert_test.log, insert.py, core.py, finite.py
**Priority:** low

**THREE-114b | Packed cache stop**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local compact.cpp calculation targeting 51 stopped at the five-billion probe limit during height 50. No conclusion from this trial on N(50,1).
**Artifacts:** REPORT.md THREE-114, compact.cpp, compact.log
**Priority:** low

**THREE-121b | Native display and mantissa diagnostics**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local parse attempts hit commentary or truncation on displayed returns. Copied full JSON. Preliminary scientific display omitted the −1 exponent on final bounds, corrected in phase_cert.log.
**Artifacts:** REPORT.md THREE-121, phase_tasks.py, phase_cert.py, phase_mantissa.log, phase_cert.log, THREE_PHASE_MEAN phase_mean.show phase_mean.fullshow phase_mean.return.json, THREE_PHASE_DEN phase_den.show phase_den.fullshow phase_den.return.json
**Priority:** low

**THREE-122c | Inner counter limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local calls to compact F exceeded five billion at t=23 (unseeded) and 25 (price estimate). No capacity inferred from cutoff.
**Artifacts:** REPORT.md THREE-122, finite_price.md, double.cpp, predict.cpp, predict, compact.cpp, double.log, predict.log
**Priority:** low

**THREE-123b | Ternary solver budget**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Both local grouped implementations passed 1.2 billion calls at 23 rounds and stopped there.
**Artifacts:** REPORT.md THREE-123, finite_price.md, triple.cpp, triple.log, stable3.cpp, stable3, stable3.log
**Priority:** low

**THREE-127b | Obsolete tight edge**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local first attempt retained a deleted destination and raised KeyError on (0,0) when extracting a witness. Compare full surviving adjacency before termination.
**Artifacts:** REPORT.md THREE-127, layouts.md, slopeprior.py, slopeprice.py, slopecore.log, slopeprice.log
**Priority:** low

**THREE-128b | Reversed recurrence**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local coefficient reversal produced incorrect counts, e.g. 8 in place of 11 for L=5 with seven follow-ups. Both routines use oldest-first weights.
**Artifacts:** REPORT.md THREE-128, freedom.md, signage_prior.py, signage_prior.log, signage.py, signage.log, samcalc_v3_1.py
**Priority:** low

**THREE-140a | Earlier multiple-choice search and table timing**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local budget7.py evaluated multiple nearby residue candidates before (26) simplified selection. Shell monitoring of best.log found it absent during table generation. The separate 4338-trit large solver completed and recorded 50 successful replays. best.log subsequently completed.
**Artifacts:** REPORT.md THREE-140, optimum.md, minimum.py, minimum4338.log, budget7.py, budget113.log, budget4338.log, allwidth.py, curves.log, best.log
**Priority:** low

**THREE-153a | Initial floating order survey**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, 703 pairs 3≤m<n≤40 and 3000 samples at spacing 1/20 from p=3. Ignoring absolute differences below 10^−12, no second sign switch observed. No control_outcome returned.
**Artifacts:** REPORT.md THREE-153, switches.md, place.py, place.log
**Priority:** low

**THREE-153b | Slope survey derivative correction**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local auxiliary derivative of t/(1+t)² omitted factor (1−t)/(1+t), corrected separately for sizes 3–13 at eight t values. The exact signs in THREE-152 use polynomial derivatives directly.
**Artifacts:** REPORT.md THREE-153, switches.md, ratio.py, ratio.log, ratio_corrected.py, ratio_corrected.log, commute.py, commcert.py, commute.log, commcert.log
**Priority:** low

**THREE-187a | Single added cut sometimes insufficient**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM under THREE-187. No control_outcome returned. Locally adding sharp 1 to empty longest forbidden contexts failed at (h,b)=(1,1),(3,1),(5,2),(6,2), also to a single sharp 1 at (5,2). Increasing the starting bank supplied working witnesses.
**Artifacts:** REPORT.md THREE-187, windows.md, windows.py, windows.log, windows_1_1.txt, windows_3_1.txt, windows_5_2.txt, windows_6_2.txt, core.py, finite.py, batches.py
**Priority:** low

**THREE-191a | Uniform gaps do not always saturate**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, one-error threshold planning, g=2^d−d−t−1≥0 at t=0..11 and d=2..8. Local console check G(d+t,2^t,0)+g=2^(d+t) only at t≤1. No control_outcome returned.
**Artifacts:** REPORT.md THREE-191a, spacing.py planner, core.py, finite.py, batches.py
**Priority:** low

**THREE-191b | Cost at zero leading spent**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, one-error ordered search. Local console sweep of positive feasible n at r=2..12 gave cost(r,n,0)=(r+1)n only for n in {1,2}. No control_outcome returned.
**Artifacts:** REPORT.md THREE-191b, endpoint.py cost, finite.py, batches.py
**Priority:** low

**THREE-191c | Retained envelope widths**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one-error ordered search. For winning rows in the retained merge at heights 17..23 maximum y−x was 336,452,642,879,880,1165,1429. No control_outcome returned.
**Artifacts:** REPORT.md THREE-191c, merge.py, merge23.log, rows.log, envelope.log, depth.log
**Priority:** low

**THREE-191d | Small reflected graph**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM internal _graph, three trits and band (−7,−3), console inspection gave 19 vertices per stage. No control_outcome returned.
**Artifacts:** REPORT.md THREE-191d, samcalc_v3_1.py lines 5109–5140
**Priority:** low

**THREE-191e | Exploratory offsets of square schedules**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, preliminary floating sums 3+Σ(10/m_j−8/m_j²) at m_j=j²+a, j=1..100000, a=2..11 ranged from about 10.38266 to 7.14232. THREE-159 supplies the rigorous a=2 interval. No control_outcome returned.
**Artifacts:** REPORT.md THREE-191e and THREE-159, marginal.md, squareorder.py, square_table.log
**Priority:** low

**THREE-191f | Additional two-arm and symmetric profiles**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM at seven singles, one error. Local room checks on six spent, six fresh, 6..12 spent, six fresh, six spent lost. Ten fresh with equal 10..17 spent sides gave 7..0 spare, then −1 through 20. No control_outcome returned.
**Artifacts:** REPORT.md THREE-191f, core.py, finite.py, batches.py, fullalphabet.py, fullalphabet.log
**Priority:** low

**THREE-190b | Long capacity sweep**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Console request for core.capacity(3b+2,b) over b=1..10 did not yield buffered values at the closeout checkpoint. wings.py targets b up to eight with separate profile checks. Only completed cases are used in THREE-190. No control_outcome returned.
**Artifacts:** REPORT.md THREE-190b, core.py capacity, finite.py, batches.py, wings.py, wings.log, wings.err, wings.md
**Priority:** low
