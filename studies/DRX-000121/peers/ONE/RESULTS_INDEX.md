# DRX-000121 · ONE results

Each section number refers to REPORT.md. Paths are relative to ONE unless explicitly qualified. Braced indices are instantiated by the tuples in the corresponding logs. EVIDENCE.sha256 lists individual files. Local controls have no engine control_outcome field. Mathematical implications state their observation model. Measurements concern the recorded runs.

**ONE-001 | First disputed checkpoint**  
**Status:** Unconditional  
**Summary & key equation(s):** LL arithmetic, DRX-000121. Two complete chains with at most one transition error, trusted checkpoints. First disagreement identifies the clean stream by one block replay, costing at most 2n+ceil(n/k). Extended by ONE-002.  
**Artifacts:** REPORT.md ONE-001, outbox.jsonl.  
**Priority:** high

**ONE-002 | Optimal committed partition**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121/ONE-001 and TWO-002 endpoint suffix formula. For fixed ordered black-box blocks, trusted voting, b substitutions, exact bill (b+1)n+sum d_i(L_i−S_i). Partition optimum (b+1)n+b ceil(n/(2^k−1)). Ceil-halving attains one extra unit per allowed fault.  
**Artifacts:** REPORT.md ONE-002, Lemma.lean, Lemma.log, Cost.lean, Cost.log, outbox.jsonl.  
**Priority:** highest

**ONE-003 | Timed geometric verification**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121/ONE-002. 22 primes 3000–3200, no M filter. 204224 versus 340300 steps with b=2 late disputes, medians 118.813 vs 197.380 ms. Full residues match Python. All configurations in report.  
**Artifacts:** REPORT.md ONE-003, freeze.md, freeze.sha256, run.sh, ll.c, bench.py, reference.json, bench.log, menu.txt.  
**Priority:** highest

**ONE-004 | Local observation witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc 3.6.0, LM09.Table.exactBill. Nine binary single-block optimum prices (2b+1)L at b=0..2, L=1,3,6. Native log ratio from ONE-003.  
**Artifacts:** REPORT.md ONE-004, cert.py, cert.log, local_{b}_{L}.json. Native ONE_GEOMETRIC_RATIO, native_ratio.json, native_ratio.submitted.json, native_return.json, COMPLETED and EXACT_LOG_EXPRESSION. Preview native_preview.txt truncated. No native control declared.  
**Priority:** medium

**ONE-005 | Overlapping intervals cannot save updates**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121/ONE-002. Zero versus all singleton words, parity interval cost length, b substitutions. Last coverage argument forces (b+1)n+b including simultaneous crossings.  
**Artifacts:** REPORT.md ONE-005, ONE-015, Separation.lean and Separation.log.  
**Priority:** highest

**ONE-006 | Skip exhausted checkpoints**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-002,005. Per-call integer overhead h. Committed D=max(1+h,ceil((n+kh)/(2^k−1))). n=5,h=b=1 committed 17 vs bypass 16. Exact Bellman recurrence for prefix voting with full clean replay upon exhaustion.  
**Artifacts:** REPORT.md ONE-006, dp.py, star_5_1_1.json.  
**Priority:** highest

**ONE-007 | Unrestricted price certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-005,006. 28 full XOR and 44 restricted price matches. Restricted lower plus feasible upper closes 12 full SearchLimit cases. Three strict differences from committed price.  
**Artifacts:** REPORT.md ONE-007, interval.py, interval.log, star.py, star.log, interval_{n}_{h}_{b}.json and star_{n}_{h}_{b}.json indexed in those logs, compare.py, compare.log, dp.py, dp.log.  
**Priority:** high

**ONE-008 | Inverse planning**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-006. h≥1, b=1,2, capacity C_b(y) inverts excess F_b(n) in REPORT. Direct DP matched 12000. n=224872319,b=2,h=1 projected 674617042 units, 77 states, 321036 ns planning only.  
**Artifacts:** REPORT.md ONE-008, fast.py, fast.log, dp.py.  
**Priority:** high

**ONE-009 | Bypass implementation**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-006,008. Seven positives and next prime neighbors. Every full residue matched. h=1,b=2 worst charged paths 257094 bypass vs 257153 geometric and 427730 whole. Measured ordering across h and b varies.  
**Artifacts:** REPORT.md ONE-009, freeze2.md, freeze2.sha256, execute.sh, execute.py, block.c, ll.c, ref2.json, execute.log.  
**Priority:** high

**ONE-010 | Arithmetic accounting formalized**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-002,006. Lean Chain.bound, debit, win verified from recursive bill and multiplicity hypotheses. Initial distributivity mismatch superseded by expanding the induction hypothesis.  
**Artifacts:** REPORT.md ONE-010, Cost_initial.lean, Cost_initial.log, Cost.lean, Cost.log.  
**Priority:** high

**ONE-011 | Screening separates from internal queries**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121/THREE-001,002 and ONE-005. Screen-only residual prime and anchor a, maximum composite D≥a, screen charges ≥1, all singleton sites per type. Exact adaptive price is screens-only Bellman recursion with terminal (D+1)n+a. 178 SAMcalc replay matches including overlapping screens.  
**Artifacts:** REPORT.md ONE-011, join.py, join.log, join/1.json through join/178.json, ../THREE/REPORT.md, Separation.lean, Separation.log.  
**Priority:** highest

**ONE-012 | Nested residual price**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-011. Heterogeneous nested costs clipped at n. Level prices v, cap S, convolution X. Exact value (a+1)n+a+sum v+X. Includes corrected single-class formula. Matched 151875 direct tables.  
**Artifacts:** REPORT.md ONE-012 and Corrections, stack.py, stack.log, join.py.  
**Priority:** highest

**ONE-013 | Slope compression**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-012. Merge constant slope 2y−n−1 then clip. Repeated equal y grouped. 167940 direct price/action checks and 10^100 planning example.  
**Artifacts:** REPORT.md ONE-013, slopes.py, slopes.log.  
**Priority:** highest

**ONE-014 | Historical price application**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121/THREE-003 and ONE-013. 9696 screen histories retaining prime at b=0..3. At p=2203,b=2 estimated charges after one K32 hit 4407 vs 6607 whole.  
**Artifacts:** REPORT.md ONE-014, historical.py, historical.log, ../THREE/price.py, ../THREE/price.log, ../../../../../output/MP_samcalc35_20261230/bench.py, ../../../../../output/MP_samcalc35_20261230/small.json.  
**Priority:** high

**ONE-015 | Interleaving lower bound in Lean**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-011, LM09.Table.Can and pairFloor. Conditional on left zero, right profile or coordinate membership, price and screen potential inequalities, every winning strategy costs at least P.  
**Artifacts:** REPORT.md ONE-015, Separation.lean, Separation.log, Sep_initial.lean, Sep_initial.log with failed subtraction normalization superseded.  
**Priority:** highest

**ONE-016 | Parallel and serial cut placement**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-002. P>b synchronized replicas. Depth n plus largest floor(log2(P/(P−b))) block lengths, capped at block count. Balanced lengths minimize. Joint P=2,b=1 constraint max length L and serial penalty D solved by s→s+min(L,s+D). 90024 and 819 checks.  
**Artifacts:** REPORT.md ONE-016, parallel_model.py, parallel_model.log.  
**Priority:** high

**ONE-017 | Exact synchronized price**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-016. For b=qP+t and free synchronization, committed unit latency (q+1)n+q+min(n,floor(log2(P/(P−t)))). 13500 matches.  
**Artifacts:** REPORT.md ONE-017, lane.py, lane.log.  
**Priority:** high

**ONE-018 | Parallel arithmetic benchmark**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-009,016. All 14 full residues matched. Two workers, 64 blocks disputed 269.100 ms vs whole 592.373 ms and unprotected 257.230 ms. Includes CPU and all tested k.  
**Artifacts:** REPORT.md ONE-018, freeze3.md, freeze3.sha256, parallel.sh, parallel.c, ll.c, parallel.py, parallel.log, ref2.json.  
**Priority:** highest

**ONE-019 | Executable shared-budget verifier**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-011..014. Exact worst charges attained on 670 binary states, 98614 paths, 992 small real LL paths with synthetic flags and 1990 historical stress verdicts.  
**Artifacts:** REPORT.md ONE-019, verifier.py, exercise.py, exercise.log, historyplay.py, historyplay.log, historyplay.json, block.c.  
**Priority:** highest

**ONE-020 | Screen-first clean frontier**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121/THREE-011 and ONE-012. Cheap nested screens with 2C≤n+1. Positive earns n+1−2C, miss costs C. 1250 generated frontier matches. Historical b=1 clean 559999 cap 5960.  
**Artifacts:** REPORT.md ONE-020, frontier.py, frontier.log, ../THREE/credit.py and ../THREE/REPORT.md.  
**Priority:** high

**ONE-021 | Asymmetric synchronization**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-011,017. D=qP+t≥a. Exact committed latency (q+1)n+max_j[j+floor((t+a−2C_j)/P)], C_j=(P−t)(2^j−1)≤min(t,a), 0≤j<n. P>D implies further serial screens cannot reduce the worst in screen-first policies. 123984 matches.  
**Artifacts:** REPORT.md ONE-021, asym.py, asym.log.  
**Priority:** high

**ONE-022 | Transfer on the mixed panel**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121/FOUR-010 mixed panel and ONE-018,020. Retained single screens on 671 exponents. Clean 4466739 vs best of 16 fixed 4473737. One injected disagreement on each of 331 survivors: 64 blocks median 5.418 s vs whole 10.344 s, excluding live screening. No verdict differences.  
**Artifacts:** REPORT.md ONE-022, freeze4.md, freeze4.sha256, transfer.sh, transfer.py, transfer.log, transfer.jsonl, ../FOUR/mixed.py and ../FOUR/mixed.jsonl.  
**Priority:** highest

**ONE-023 | Arbitrary persistent workers**  
**Status:** Unconditional  
**Summary & key equation(s):** For f arbitrary workers and e further substitutions, P>2f, fixed price 2e+1+2f ceil((2e+1)/(P−2f)). Adaptive P=2f+1 price 2f(e+1)+2e+1 for a block. Static inversion witnesses differ.  
**Artifacts:** REPORT.md ONE-023, workers.py, workers.log, worker_cat.py, worker_cat.log, worker_{P}_{f}_{e}.json, Hybrid.lean, Hybrid.log.  
**Priority:** highest

**ONE-024 | Persistent-state reuse**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-023. Maintain possible bad sets F and allowances e_F. Clean cover H descends on disputes. Bounded additive overhead T(T−1)/2 with per-block cap T. Distinct workers and retirement suffice if P≥2(f+e)+1.  
**Artifacts:** REPORT.md ONE-024, outbox.jsonl.  
**Priority:** high

**ONE-025 | Three-worker exact chain price**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-023,024. For f=e=1, P=3, deterministic committed black-box updates, exact minimax 3n+4. State bounds 2n+3 after first suspect, n after two. 9258 short arbitrary-response paths.  
**Artifacts:** REPORT.md ONE-025, hybrid.py, hybrid_check.py, hybrid_check.log, Hybrid.lean, Hybrid.log.  
**Priority:** highest

**ONE-026 | Persistent verification measured**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-009,025. Same 14-exponent development cohort, serial late dispute 256652 updates (776.260 ms) vs adaptive whole 598724 (1775.488 ms) vs fixed 769788 (2325.247 ms). All complete residues matched.  
**Artifacts:** REPORT.md ONE-026, freeze5.md, freeze5.sha256, hybrid_run.py, hybrid_run.log, ref2.json, Hybrid.lean, Hybrid.log.  
**Priority:** highest

**ONE-027 | Static assumptions can change the answer**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** ONE-023. Static policy returns one on trace (0,0),(1,0),(0,1),(0,1),(2,1) even though zero fits one arbitrary worker plus one transient. Local control, no native control_outcome.  
**Artifacts:** REPORT.md ONE-027, control.py, control.log, worker_3_1_1.json.  
**Priority:** high

**ONE-028 | Full mixed arithmetic cross-check**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-022,025, FOUR-011, THREE-023 and TWO-005. All 671 full residues agree with direct Python and FOUR despite 1960 corruptions. 432 TWO and 332 THREE overlaps match. p mod 3 yields identities 1 and 2.  
**Artifacts:** freeze6.md, freeze6.sha256, fullcheck.py, fullcheck.log, full_trials.jsonl, full_reference.jsonl, paircheck.py, paircheck.log, cross.py, cross.log.  
**Priority:** highest

**ONE-029 | Halving and positive setup boundaries**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** n=3 would need 3 floor-first blocks vs 2 ceiling-first. Corrected before ONE-003. Committed overhead price need not be global: ONE-006 beats it. At n=6,h=1,b=1 arbitrary subsets cost 18 vs intervals 19. Literal subset policy does not transfer.  
**Artifacts:** freeze.md, freeze.sha256, REPORT.md ONE-002,006 and Corrections, relax.py, relax.log, star_6_1_1.json.  
**Priority:** medium

**ONE-030 | Fixed threshold and anchor corrections**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initially ignored anchor decreases, 10 vs actual 9. Incorrect minimum of required prices gave 3 vs 4. Fixed-price envelope missed adaptive choice, 24 vs 23. Superseded by ONE-012,013.  
**Artifacts:** outbox.jsonl, REPORT.md Corrections, nested_initial.py, nested_initial.log, nested.py, nested.log, stack.py, stack.log.  
**Priority:** high

**ONE-031 | Historical pairing correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Mixing sieve settings at K256 yielded 24. Matching L97 restored 18 in ONE-014.  
**Artifacts:** historical_initial.py, historical_initial.log, historical.py, historical.log, REPORT.md ONE-014.  
**Priority:** medium

**ONE-032 | Asymmetric price failure**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** P=3,D=5,a=3,n=2 simple remainder substitution gave 5 instead of 6, corrected in ONE-021.  
**Artifacts:** asym_initial.py, asym_initial.log, asym.py, asym.log.  
**Priority:** medium

**ONE-033 | Implementation and proof corrections**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Exploratory hard-state search omitted its terminal horizon, superseded by counting in ONE-023. Whole comparator accidentally asserted the shorter schedule bound, corrected in ONE-026. Hybrid proof reserved identifier and unnormalized product fixed before final axiom checks.  
**Artifacts:** explore_initial.py, explore.py, hybrid_original.py, hybrid_run_initial.py, hybrid_run_initial.log, Hybrid_initial.lean, Hybrid_initial.log, Hybrid_second.lean, Hybrid_second.log, Hybrid.lean, Hybrid.log.  
**Priority:** medium

**ONE-034 | Remaining optimality questions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Positive-charge unrestricted interval equality with ONE-006 for general n,h,b remains open. General P>2f+1 adaptive persistent price beyond finite instances and sharp chain overhead for arbitrary f,e remain open. No natural fault-frequency estimate in these stress panels.  
**Artifacts:** REPORT.md ONE-007,009,023–026, workers.log.  
**Priority:** high

**ONE-035 | Certificate and receipt replay**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-004,007,011,023 and formalizations. All 268 serialized SAMcalc certificates replay, 12 final axiom reports checked. Rebuilt reference files, frontier and Lean logs matched byte for byte. Geometric 118.083 vs whole 196.785 ms on replay.  
**Artifacts:** REPORT.md ONE-035, audit.py, audit.log, replay.sh, replay.log, replay/run.log, replay/execute.log, replay/parallel.log, replay/hybrid_run.log, replay/audit.log.  
**Priority:** high
