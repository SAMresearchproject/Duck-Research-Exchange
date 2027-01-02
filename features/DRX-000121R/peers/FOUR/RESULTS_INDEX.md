**R-FOUR-001 | Bypass implementation**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-009 (checked, parent Unconditional). ONE-006,008. Seven positives and next prime neighbors. Every full residue matched. h=1,b=2 worst charged paths 257094 bypass vs 257153 geometric and 427730 whole. Measured ordering across h and b varies. Review — execute.py asserts full reference equality and path maxima on injected increments. Pass 0 execute.log fields 6+7 give 257094,257153,427730. Skip saves 59 but loses 17.836 ms at h7 b2 vs geometric.  
**Artifacts:** REVIEW.tsv row 1, parent ONE/REPORT.md 94–105; RESULTS_INDEX.md L53. REPORT.md ONE-009, freeze2.md, freeze2.sha256, execute.sh, execute.py, block.c, ll.c, ref2.json, execute.log.  
**Priority:** high

**R-FOUR-002 | Arithmetic accounting formalized**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-010 (checked, parent Unconditional). ONE-002,006. Lean Chain.bound, debit, win verified from recursive bill and multiplicity hypotheses. Initial distributivity mismatch superseded by expanding the induction hypothesis. Review — Subtract target from block plus suffix bound to get d(l−s−D)≤0. Cost.lean and log. Debit sandwiches correct between top and replies−r. Distinct disjoint winners imply top≤r, impossible. Tied counts require label disjointness.  
**Artifacts:** REVIEW.tsv row 2, parent ONE/REPORT.md 107–109; RESULTS_INDEX.md L59. REPORT.md ONE-010, Cost_initial.lean, Cost_initial.log, Cost.lean, Cost.log.  
**Priority:** high

**R-FOUR-003 | Screening separates from internal queries**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-011 (checked, parent Unconditional). DRX-000121/THREE-001,002 and ONE-005. Screen-only residual prime and anchor a, maximum composite D≥a, screen charges ≥1, all singleton sites per type. Exact adaptive price is screens-only Bellman recursion with terminal (D+1)n+a. 178 SAMcalc replay matches including overlapping screens. Review — Take first full D+1 coverage even if a screen lowers D. Prior singleton can answer crossing truthfully, leaving prime at least a−1 errors if a positive. Crossing plus a further unit charges eliminates prime. Upper vote spends d(l−s−1) extra, final binary needs D+a+1. join.log 178 ends 9=9. Requires every singleton per profile.  
**Artifacts:** REVIEW.tsv row 3, parent ONE/REPORT.md 111–121; RESULTS_INDEX.md L65. REPORT.md ONE-011, join.py, join.log, join/1.json through join/178.json, ../THREE/REPORT.md, Separation.lean, Separation.log.  
**Priority:** highest

**R-FOUR-004 | Nested residual price**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-012 (checked, parent Unconditional). ONE-011. Heterogeneous nested costs clipped at n. Level prices v, cap S, convolution X. Exact value (a+1)n+a+sum v+X. Includes corrected single-class formula. Matched 151875 direct tables. Review — Hardest uncovered allowance R fixes lower levels. Above R miss shifts by one and hit inserts. Cheapest final level duplicates its price on hit. Expanding duplicate convolutions combines allocations by addition. For lower bound positive allocation can lose one unit costing at most p(x), zero descends to prefix. At a=0 X=0. stack.log count agrees with 15×(125+625+3×3125) across list sizes.  
**Artifacts:** REVIEW.tsv row 4, parent ONE/REPORT.md 123–145; RESULTS_INDEX.md L71. REPORT.md ONE-012 and Corrections, stack.py, stack.log, join.py.  
**Priority:** highest

**R-FOUR-005 | Asymmetric synchronization**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-021 (checked, parent Unconditional). ONE-011,017. D=qP+t≥a. Exact committed latency (q+1)n+max_j[j+floor((t+a−2C_j)/P)], C_j=(P−t)(2^j−1)≤min(t,a), 0≤j<n. P>D implies further serial screens cannot reduce the worst in screen-first policies. 123984 matches. Review — Before crossing each extra wave requires d≥P−t+c, so s+c doubles. After crossing m remaining terms lose at least md vs deferral. Sum of floors bounded by floor of sum gives final deferral. At P3 D5 a3 n2 choose j1 C1=1 for 6. asym.log 123984. Requires committed endpoints and free splits.  
**Artifacts:** REVIEW.tsv row 5, parent ONE/REPORT.md 217–234; RESULTS_INDEX.md L125. REPORT.md ONE-021, asym.py, asym.log.  
**Priority:** high

**R-FOUR-006 | Transfer on the mixed panel**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-022 (checked, parent Unconditional). DRX-000121/FOUR-010 mixed panel and ONE-018,020. Retained single screens on 671 exponents. Clean 4466739 vs best of 16 fixed 4473737. One injected disagreement on each of 331 survivors: 64 blocks median 5.418 s vs whole 10.344 s, excluding live screening. No verdict differences. Review — transfer.log fixed minimum minus tree 4473737−4466739=6998. Tree disputed medians 10343738588 vs 5418122870 ns, clean 5171792090 vs 5410783537. One first-block error per survivor, two lanes. Retained lookups exclude live production.  
**Artifacts:** REVIEW.tsv row 6, parent ONE/REPORT.md 236–242; RESULTS_INDEX.md L131. REPORT.md ONE-022, freeze4.md, freeze4.sha256, transfer.sh, transfer.py, transfer.log, transfer.jsonl, ../FOUR/mixed.py and ../FOUR/mixed.jsonl.  
**Priority:** highest

**R-FOUR-007 | Arbitrary persistent workers**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-023 (checked, parent Unconditional). For f arbitrary workers and e further substitutions, P>2f, fixed price 2e+1+2f ceil((2e+1)/(P−2f)). Adaptive P=2f+1 price 2f(e+1)+2e+1 for a block. Static inversion witnesses differ. Review — Smallest P−2f counts sum ≥2e+1 or split mismatch budget. Remaining counts ≥their ceiling average. Balanced allocation attains it. Adaptive overlap has ≤2e mismatches plus e+1 matches per exclusion slot. Last red switches at e previous reds forcing f(e+1)+e+(f+1)(e+1). workers.log 3,1,1 gives 7 vs 9.  
**Artifacts:** REVIEW.tsv row 7, parent ONE/REPORT.md 244–260; RESULTS_INDEX.md L137. REPORT.md ONE-023, workers.py, workers.log, worker_cat.py, worker_cat.log, worker_{P}_{f}_{e}.json, Hybrid.lean, Hybrid.log.  
**Priority:** highest

**R-FOUR-008 | Persistent-state reuse**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-024 (checked, parent Unconditional). ONE-023. Maintain possible bad sets F and allowances e_F. Clean cover H descends on disputes. Bounded additive overhead T(T−1)/2 with per-block cap T. Distinct workers and retirement suffice if P≥2(f+e)+1. Review — Delete a dissenting vote from initial disputed cover. Every surviving constraint either ignores it or falls by ≥1. Hence H drops. Unit blocks suffice to sum max(0,T−1−suffix)=T(T−1)/2. At T=1 zero. Distinct retirement leaves P−d≥2(f+e−d)+1.  
**Artifacts:** REVIEW.tsv row 8, parent ONE/REPORT.md 262–268; RESULTS_INDEX.md L143. REPORT.md ONE-024, outbox.jsonl.  
**Priority:** high

**R-FOUR-009 | Implementation and proof corrections**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** ONE-033 (context, parent Control / Failed-as-declared). Exploratory hard-state search omitted its terminal horizon, superseded by counting in ONE-023. Whole comparator accidentally asserted the shorter schedule bound, corrected in ONE-026. Hybrid proof reserved identifier and unnormalized product fixed before final axiom checks. Review — Hybrid_initial.log reserved prefix and Hybrid_second.log omega failure. Final Hybrid.log three axiom lines. Whole repeats pay per chain so short-block cap inapplicable. Counting replaces horizon exploration.  
**Artifacts:** REVIEW.tsv row 9, parent ONE/REPORT.md 244–260,280–293; RESULTS_INDEX.md L197. explore_initial.py, explore.py, hybrid_original.py, hybrid_run_initial.py, hybrid_run_initial.log, Hybrid_initial.lean, Hybrid_initial.log, Hybrid_second.lean, Hybrid_second.log, Hybrid.lean, Hybrid.log.  
**Priority:** medium

**R-FOUR-010 | Remaining optimality questions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-034 (context, parent Open / Diagnostic). Positive-charge unrestricted interval equality with ONE-006 for general n,h,b remains open. General P>2f+1 adaptive persistent price beyond finite instances and sharp chain overhead for arbitrary f,e remain open. No natural fault-frequency estimate in these stress panels. Review — Switching forces a single overlap only at P=2f+1. Extra workers may supply alternate overlap. Positive call costs penalize splitting. Injected dissent supplies no event rate.  
**Artifacts:** REVIEW.tsv row 10, parent ONE/REPORT.md 57–74,244–268; RESULTS_INDEX.md L203. REPORT.md ONE-007,009,023–026, workers.log.  
**Priority:** high

**R-FOUR-011 | Certificate and receipt replay**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-035 (checked, parent Unconditional). ONE-004,007,011,023 and formalizations. All 268 serialized SAMcalc certificates replay, 12 final axiom reports checked. Rebuilt reference files, frontier and Lean logs matched byte for byte. Geometric 118.083 vs whole 196.785 ms on replay. Review — audit.py verifies serialized certificates, replay/audit.log counts 178+44+28+9+9=268. cmp identical reference.json ref2.json hybrid_check.log frontier.log and four Lean logs vs replay. replay/run.log b2 two disputes modes 0/1 118082845/196784908 ns.  
**Artifacts:** REVIEW.tsv row 11, parent ONE/REPORT.md 312–end; RESULTS_INDEX.md L209. REPORT.md ONE-035, audit.py, audit.log, replay.sh, replay.log, replay/run.log, replay/execute.log, replay/parallel.log, replay/hybrid_run.log, replay/audit.log.  
**Priority:** high

**R-FOUR-012 | Cross-kernel verification**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-005 (checked, parent Open / Diagnostic). DRX-000121 FOUR ll.c + TWO-001. 3532 paired checks agree, 3.014 bits mean composite prefix. Remaining range to 50000 outside snapshot. Review — paired.jsonl saved penultimate → one exact final reduction and normalized first differing bit. verify.py/log 3532, mean 3.013613 max14 on 3526. Saving 3532 squares still took 1381.488 vs 1380.497 s. Snapshot only.  
**Artifacts:** REVIEW.tsv row 12, parent TWO/REPORT.md 47–54; RESULTS_INDEX.md L25. wide.freeze, wide.sha256, wide.py, wide.log, wide.jsonl, paired.jsonl, summary.log, ll.c, summarize.py.  
**Priority:** high

**R-FOUR-013 | Chunk and single-mask price**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-006 (checked, parent Unconditional). DRX-000121 TWO-002 extends to mixed symbols and a single target even n=1 for the latter. 14 verified cases. Review — Mixed excludes both. First rejection ≤(2b+1)c1 absorbed since D≥c1−tail. Later dissent saves suffix. Binary prefix last site forces b extra there and one later read each. Single mask n1 costs (2b+1)c1. verify.log 14 replayed.  
**Artifacts:** REVIEW.tsv row 13, parent TWO/REPORT.md 37–41; RESULTS_INDEX.md L31. chunks.py, chunks.log, constant*.json, mask*.json.  
**Priority:** high

**R-FOUR-014 | Corrections**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-007 (context, parent Open / Diagnostic). DRX-000121 factor order rewrite failed, repaired in TWO-001. Early adversary failed to force max surcharge, superseded by TWO-002. End-to-end wall improvement remains open. Review — Earlier surcharge spends errors before forcing prefix reads. Correct factor order and last prefix adversary retained. TWO-005 elapsed ordering leaves speed question open.  
**Artifacts:** REVIEW.tsv row 14, parent TWO/REPORT.md 5–25; RESULTS_INDEX.md L37. failed.lean, failed.log, REPORT.md TWO-002 and TWO-003.  
**Priority:** medium

**R-FOUR-015 | Independent overlap**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-008 (checked, parent Unconditional). DRX-000121 TWO-003 and TWO-005 matched 589 shared final residues with THREE. Review — Final residue equality by exponent after one reduction of saved states. verify.py/log 236 paired plus 353 additional=589. Same comparison as THREE-027.  
**Artifacts:** REVIEW.tsv row 15, parent TWO/REPORT.md 55–58; RESULTS_INDEX.md L43. join.py, join.log, ../THREE/residues{2501,4001,11001}.jsonl.  
**Priority:** high

**R-FOUR-016 | Adaptive equals fixed with anchor**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-001 (checked, parent Unconditional). DRX-000121. For reports with an all-screen-miss composite and live prime, require hits_i≥a+d_i+1. One adversarial path forces all inequalities. Review — Miss screens and give first a full reports positive then negative. Anchor forces ≥a+c+1 full calls. Prime survives, so each row must lose d_i+1 after discounting a. Conversely differing positions consume combined budgets. Without anchor path might stop before a positives.  
**Artifacts:** REVIEW.tsv row 16, parent THREE/REPORT.md 13–21; RESULTS_INDEX.md L1. REPORT.md THREE-001, Lemma.lean MP.extract and MP.fixed, Lemma.log, Lean.exit, first.lean and first.log (linter cleanup). LM09 Price.lean via 120R/R-THREE-147.  
**Priority:** highest

**R-FOUR-017 | Linear nested sweep**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-002 (checked, parent Unconditional). THREE-001 on live nested rows, top up running maximum demand at minimum covering price. Review — After eliminating dead rows, hardest positive column is universal. Sort purchases by earliest hit. kth purchase must cover first row reaching demand k, so cheapest covering column attains lower bound. Zero when either label absent.  
**Artifacts:** REVIEW.tsv row 17, parent THREE/REPORT.md 23–26; RESULTS_INDEX.md L7. REPORT.md THREE-002, price.py greedy.  
**Priority:** high

**R-FOUR-018 | Historical residual prices**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-003 (checked, parent Unconditional). THREE-002, 303 feasible b≤2 histories matched SAMcalc certificates. One hit at K32 leaves 2798 vs LL only 5586, one miss leaves 8379. Review — Reconstruct residual allowances from every ordered transcript then scan rows backward by threshold. verify.py/log 303 exact. K32 hit a=0 leaves LL+5=2798 vs two LL, miss leaves three LL=8379. Historical amortized units.  
**Artifacts:** REVIEW.tsv row 18, parent THREE/REPORT.md 27–33; RESULTS_INDEX.md L13. env.sh $B/small.json, price.py, price.log, checks.json, cert82.json through cert92.json.  
**Priority:** high

**R-FOUR-019 | Entropy comparison and invalid mass**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-004 (checked, parent Control / Failed-as-declared). THREE-003. Historical entropy maximum at K2048 differs from mandatory LL. Invalid split 200/199 returned FAILED, control_outcome FAILED_AS_DECLARED. Review — Binary entropy symmetric and increasing to half. 98 closest to 99.5 among splits. Anchor still requires LL. THREE_SPLIT_200.return.json FAILED control_outcome FAILED_AS_DECLARED for negative complement. K2048 maximizes answer entropy only.  
**Artifacts:** REVIEW.tsv row 19, parent THREE/REPORT.md 35–38; RESULTS_INDEX.md L19. REPORT.md THREE-004. Native GEN5_ENTROPY keys THREE_ENTROPY and THREE_SPLIT_{58,79,98,108,3,200}, exact KEY.submitted.json and KEY.return.json. First six CERTIFIED_ENTROPY.  
**Priority:** medium

**R-FOUR-020 | Adversarial cohort price**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-021 (checked, parent Unconditional). THREE-007,016. Vector minimax over per-row substitution locations, 176 nondominated vectors. Development-optimal policy 1837848 on 400-row distribution, oracle 1837786 vs single-screen optimum 1901709. Review — adversarial.py clipped scores strictly progress except self-loop where skipping to unchanged child dominates. Independent child choices and monotone max preserve Pareto pruning. verify.py walk checked all 176 trees on each type with ≤1 flip. weights.log 103,46,32,24,193,2 gives gap 62. Single-depth comparison uses same error model.  
**Artifacts:** REVIEW.tsv row 20, parent THREE/REPORT.md 205–211; RESULTS_INDEX.md L121. REPORT.md THREE-021, adversarial.py, adversarial.log, max.json, max_transfer.log.  
**Priority:** highest

**R-FOUR-021 | Clean and first-flip execution**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-022 (checked, parent Unconditional). THREE-007,016. 400 exponents, 42 executions. Clean 24.543 s vs fastest single-depth 24.510 s and direct 50.493 s. First flip 18.614 s vs direct 74.569 s. Conservative fallback audit removes two LL per fixed baseline. Review — Repriced every report, checked first-only flip and labels and grouped three rotations. verify.log 42 runs. Clean k6 trails k3 by 33171420 ns, first flip k6 18.614 vs direct 74.569 s. Contradiction exhausts fault so two accepted rows save 5586 fixed units, no retiming.  
**Artifacts:** REVIEW.tsv row 21, parent THREE/REPORT.md 213–229; RESULTS_INDEX.md L127. REPORT.md THREE-022, FREEZE2.md, freeze2.sha, transfer.py, transfer.log, transfer/{0..2}_{0,1}_{0..6}.json, replay_fixed.py, replay_fixed.log.  
**Priority:** highest

**R-FOUR-022 | Full arithmetic cross-check**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-023 (checked, parent Unconditional). THREE-006,017,018,022. Direct integer remainders for 652 prime exponents, agreements with FOUR on 332 and TWO on 236 shared residues. Review — independent.py starts 4 and takes p−2 direct reductions, distinct from folded kernel. verify.py/log 652 distinct residues four zeros, 332 FOUR and 236 TWO intersections exact. Overlaps share inputs.  
**Artifacts:** REVIEW.tsv row 22, parent THREE/REPORT.md 231–233; RESULTS_INDEX.md L133. independent.py, independent.log, residues{2501,4001,11001}.jsonl, cross.py, cross.log, ../FOUR/pairedLL.json, ../TWO/wide.jsonl.  
**Priority:** high

**R-FOUR-023 | Worst-position execution**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-024 (checked, parent Unconditional). THREE-021 retrospective stress on 400 exponents. 37.482 s development adversarial vs 41.804 single-depth, 54.083 clean strategy and 75.053 direct. All 4800 records agree. Review — Match recorded bills and verdicts on 12×400 rows to worst-vector weighted sums under per-row location choice. verify.log 41803504209−37482023335=4321480874 ns vs optimized K2048, direct 75053188156 ns. Model-maximal positions, timed cached selection excludes frontier generation.  
**Artifacts:** REVIEW.tsv row 23, parent THREE/REPORT.md 235–248; RESULTS_INDEX.md L139. REPORT.md THREE-024, STRESS.md, stress.py, stress.log, stress/{0..2}_{0..3}.json, endcheck.py, endcheck.log.  
**Priority:** highest

**R-FOUR-024 | Reuse of conditional time estimates**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-025 (context, parent Open / Diagnostic). THREE-018,019,021,024. Pricing a skipped query from ordinary verification logs remains open, as does transfer of these timings to frontier sizes. Review — Skipped duration absent even given type. Two possible times on skipped branch leave identical logs. Transfer to larger sizes unmeasured.  
**Artifacts:** REVIEW.tsv row 24, parent THREE/REPORT.md 250–252; RESULTS_INDEX.md L145. REPORT.md THREE-025, train.json, typed.log, max.json.  
**Priority:** high

**R-FOUR-025 | Receipt correction and reconciliation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-026 (checked, parent Open / Diagnostic). THREE-004 display redirects truncated at 12000 characters. Replaced local display copies with exact original native returns. 17 stored SAMcalc replays, 7 native statuses including FAILED_AS_DECLARED, 3 freeze hashes. Review — reconcile.py checks freeze hashes and native statuses after truncated displays replaced. verify.log 17 local certificate replays, weights.log six COMPLETED and THREE_SPLIT_200 FAILED with control_outcome FAILED_AS_DECLARED.  
**Artifacts:** REVIEW.tsv row 25, parent THREE/REPORT.md 254–256; RESULTS_INDEX.md L151. native_display/, THREE*.return.json, reconcile.py, reconcile.log, REPORT.md THREE-026.  
**Priority:** medium

**R-FOUR-026 | Closing cross-peer reconciliation**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-027 (checked, parent Unconditional). TWO-008 extends THREE-023 comparison from the 236 direct wide-file matches to 589 via the additional cohort joins. The mutable inbox cursor was excluded after a checksum change. 1769 fixed files verify. Review — Exclude mutable cursor and compare fixed file hashes. TWO-008 extends direct comparison. verify.log 1769 hashes verified and expanded intersection 589. Shared evidence.  
**Artifacts:** REVIEW.tsv row 26, parent THREE/REPORT.md 258–end; RESULTS_INDEX.md L157. ../TWO/join.py, ../TWO/join.log, ../TWO/REPORT.md TWO-008, EVIDENCE.sha256, REPORT.md closing note.  
**Priority:** high


**R-FOUR-027 | Exact saving from interval access**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 3–4 and 16–17 imply saving a(n−1)−X for nested screen-only histories with live matched anchor, singleton composites and whole parity priced n.  
**Artifacts:** CONNECTIONS.md first two paragraphs.  
**Priority:** highest

Local review used no fresh native tasks. No control_outcome returned except parent THREE_SPLIT_200 FAILED_AS_DECLARED (rows 19,25). Parent THREE/*.submitted.json and *.return.json, Duck 2.3.5 core 0.11.3 GEN5_ENTROPY 128 bits, invalid [200/199,−1/199]. See weights.log for all statuses. Local independent checks for rows 12–13,15,18,20–23,25–26 in verify.py, verify.log, weights.py, weights.log. Row 9 is historical implementation context.
