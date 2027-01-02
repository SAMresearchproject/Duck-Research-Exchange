DRX-000121R TWO. All rows checked. Parent controls retain original status. No control_outcome returned. Shared deduction and open synthesis in CONNECTIONS.md (019,024). Formal gaps and superseded attempts in LEAN_INDEX.md.

**R-TWO-001 | First disputed checkpoint**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-001 Two deterministic full runs, one substitution total, trusted comparisons. Row 1 derivation: equal finals include a clean result even after reconvergence. Otherwise common input before first split is clean and the fault already spent, so one balanced replay selects the clean run within ceil(n/k).  
**Artifacts:** REVIEW.tsv line 1, REPORT.md §ONE-001, leads.txt ONE-001, REPORT.md, audit.py and audit.log where cited.  
**Priority:** high

**R-TWO-002 | Optimal committed partition**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-002 ONE-001, TWO-002. Positive ordered blocks, k≤n, arbitrary independent oracle values, trusted commitment. Row 2: expand sum L_i(b+1+d_i−sum prior d), giving coefficient L_i−suffix. Force b+1 identical before maximum, b:b tie there then one decisive, single suffix. Backwards t→[t+1,2t+D] has no integer gaps for D≥1 hence least D=ceil(n/(2^k−1)), k=1 gives full vote.  
**Artifacts:** REVIEW.tsv line 2, REPORT.md §ONE-002, leads.txt ONE-002, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-003 | Timed geometric verification**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-003 ONE-002, 22 primes, final b=2 substitutions on first copies, whole vs geometric. audit.py → audit.log medians over seven passes. 3·68060+44 vs 5·68060 updates. Split x² low+high congruent mod M and after −2 lies in [−2,2M), one correction. Python agreement retained in harness.  
**Artifacts:** REVIEW.tsv line 3, REPORT.md §ONE-003, bench.log, bench.py, leads.txt ONE-003, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-004 | Local observation witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-004 ONE-003, binary single query price L, b errors. audit.py last loop checks nine prices. Equal b:b transcript admits both, next vote suffices including b=0. ONE_GEOMETRIC_RATIO COMPLETED EXACT_LOG_EXPRESSION log(340300/204224), no control.  
**Artifacts:** REVIEW.tsv line 4, REPORT.md §ONE-004, cert.log, native_return.json, leads.txt ONE-004, REPORT.md, audit.py and audit.log where cited.  
**Priority:** medium

**R-TWO-005 | Slope compression**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-013 ONE-012 discrete X recursion on nested levels. Row 5: maximizing a prefix split selects top a increments because each list descends. Clipping retains sorted slopes with at most one fractional last step. Prior height ≤ prior cap, so equal positive slopes refill the clipped tail to final cap, nonpositive adds nothing. 167940 retained checks, 10^100 planning only.  
**Artifacts:** REVIEW.tsv line 5, REPORT.md §ONE-013, slopes.py, slopes.log, leads.txt ONE-013, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-006 | Historical price application**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-014 ONE-013, THREE-003 historical L97 calibration, K256 pooled 24 superseded by 18. Row 6: sum_{j=0..4}4^j sum_{i≤min(j,b)} binom(j,i) gives 341,1593,3337,4425. After K32 hit a=1,dmax=2,H=ceil(2201·5/2793)=4. Zero X gives 4402+1+4 vs whole 3·2201+4. No wall-clock prediction.  
**Artifacts:** REVIEW.tsv line 6, REPORT.md §ONE-014, historical.log, historical_initial.log, leads.txt ONE-014, REPORT.md, audit.py and audit.log where cited.  
**Priority:** high

**R-TWO-007 | Interleaving lower bound in Lean**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-015 ONE-011, live product pair, false left, endBound, Table.Can. Row 7: potential P minus total coordinate discrepancies drops by ≤ price on false membership answer or maximizing profile answer. At first terminal state endBound leaves b−x truncated reserve covered by pairFloor on previous live query via spare and last. No initial live pair would invalidate that invocation.  
**Artifacts:** REVIEW.tsv line 7, Separation.lean theorem screens and coverage, Separation.log, leads.txt ONE-015, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-008 | Parallel and serial cut placement**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-016 ONE-002 synchronized same-block P>b, reliable commits. Row 8: one wave ambiguous iff adversary can spend P−r≤r with both counts ≤r. Then deficit at least doubles, equality by exact spend. Thus choose largest floor(log2(P/(P−b))) lengths up to k, zero at b=0. Equalizing minimizes top sum. Joint cap extensions [s+1,s+min(L,s+D)] touch, audit.py tests threshold.  
**Artifacts:** REVIEW.tsv line 8, REPORT.md §ONE-016, parallel_model.log, leads.txt ONE-016, REPORT.md, audit.py and audit.log where cited.  
**Priority:** high

**R-TWO-009 | Three-worker exact chain price**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-025 ONE-023/024 deterministic trusted commitment, fixed arbitrary identity plus one transient. Proof in REPORT.md Three identities. audit.log sums 9258 terminal paths. Unit last block requires seven.  
**Artifacts:** REVIEW.tsv line 9, REPORT.md §§ONE-023,025, hybrid.py, hybrid_check.log, leads.txt ONE-025, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-010 | Persistent verification measured**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-026 ONE-009/025 serial 14 cases, delayed bad 0 plus one worker 1 error at final block. audit.log three-pass medians ns. n total 85532 gives 3n+56=256652 vs 7n=598724 and 9n=769788. hybrid_run_initial.log whole comparator assertion superseded by custom cap.  
**Artifacts:** REVIEW.tsv line 10, REPORT.md §ONE-026, hybrid_run.log, hybrid_run.py, leads.txt ONE-026, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-011 | Static assumptions can change the answer**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** ONE-027 ONE-023 static inversion vs arbitrary identity. Row 11: truth zero static worker 0 inverted incurs first mismatch and worker 2 another, any other choice leaves both later 0-worker ones unexplained. Truth one with worker 1 inverted pays first only. Changing worker 0 rescues zero with transient 2.  
**Artifacts:** REVIEW.tsv line 11, REPORT.md §ONE-027, control.log, leads.txt ONE-027, REPORT.md, audit.py and audit.log where cited.  
**Priority:** high

**R-TWO-012 | Full mixed arithmetic cross-check**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-028 ONE-022/025, FOUR-011, TWO-005, THREE-023. audit.py matches all 671 by integer including six zeros, 432 and 332 byte-prefix overlaps. Recounts delayed faults and 9888525 updates. No identity zero because primes >3. Concurrent elapsed times shared.  
**Artifacts:** REVIEW.tsv line 12, REPORT.md §ONE-028, fullcheck.py, cross.log, full_trials.jsonl, leads.txt ONE-028, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-013 | Affine compiler**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-009 THREE-008, ordered nested S≤L, b≥m, weighted clean vs worst. Row 13: defer unanimous hits to no dearer leaf cover, preserving H spend since H only hits LL. ≤m splits leave positive confirmation count. Each extra b adds terminal mass times cover. At e=373 lowest slope and minimum intercept 1598491−5·259623=300376. 2004 retained matches.  
**Artifacts:** REVIEW.tsv line 13, REPORT.md §THREE-009, affine.log, leads.txt THREE-009, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-014 | Counterexample to unrestricted one-path pricing**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-010 THREE-008 extension fails, prices 4,5,6,7 and weights 10,2,1,1,1. Row 14: b20 slack 6 permits only one H screen. Forced first 6 hit earns 2 then misses 4,5 drive slack to −1. Repeat 6 before 5 earns 2 at added clean cost 2 (two units of type 1 pay 6 instead of 5). Compiled 963+8·70=1523 at cap 293 vs 961+560 at 294. boundary_old.log prefix skip 1556 superseded.  
**Artifacts:** REVIEW.tsv line 14, REPORT.md §THREE-010, boundary.py/log, compiled.log, leads.txt THREE-010, REPORT.md, audit.py and audit.log where cited.  
**Priority:** high

**R-TWO-015 | Exact slack recursion**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-011 THREE-002/005/010 ordered nested truthful composite prefix h≤b. Row 15: hardest missed-by-all has b−t allowance, anchor b−h, requiring 2b+1−h−t LL. Each crossed positive depth restores one required separation at its price. Subtract paid C and new residual gives −C miss, 2(L−C) hit before terminal. Tightest unanimous column in residual list covers contradictory miss. LL neutral. 1500 matches and MP through 100.  
**Artifacts:** REVIEW.tsv line 15, REPORT.md §THREE-011, credit.log, leads.txt THREE-011, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-016 | General affine compiler**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-012 THREE-009/011 arbitrary ordered positive costs. Row 16: each missed split permanently removes its boundary, total debit ≤S. After D positive-credit unanimous hits Dδ≥S so any further unanimous confirmations can move to cheaper terminal covers. Zero-credit hits defer immediately. b≥m+D suffices, example 4+ceil(15/2)=12. 1208 retained matches.  
**Artifacts:** REVIEW.tsv line 16, REPORT.md §THREE-012, compiled.log, leads.txt THREE-012, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-017 | Shared LL accounting**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-017 THREE-015/016 same per-p LL ledger, five rotations, selection billed to 0010. audit.log identical shared ns and differences of medians 808004 and 1252617 ns. Ex-post fixed 0020 incurs zero selection. Not independently timed LL totals.  
**Artifacts:** REVIEW.tsv line 17, REPORT.md §THREE-017, paired.py, paired/{2501,4001}_{0..4}_{0010,0020}.json, leads.txt THREE-017, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-018 | Type prices and selector cost**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-018 THREE-005/015–017 additive type-dependent ordered costs. Row 18: root cost sum over live rows, then independent disjoint child minima by induction. audit.log saving 585259 ns disappears with 1260354 vs 56105 selection. Replacing 1260354 by 28092 yields 30249183851 ns before 1073811947 training, retrospective only. 400 comparisons retained.  
**Artifacts:** REVIEW.tsv line 18, REPORT.md §THREE-018, train.json, typed.log, paired/11001_{0..8}_{1020,0010,0220}.json, leads.txt THREE-018, REPORT.md, audit.py and audit.log where cited.  
**Priority:** high

**R-TWO-019 | Transcript reuse and regret**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-019 THREE-015/016 truthful normalized binary, strict costs for necessity. Row 19: each used split cuts one interval, LL separates prime, yielding s+2. Omitted adjacent types need different cheapest first hits on pure samples. Group masses independently maximize v−u at one row each. audit.py enumerates 81 vectors, mask 11 merges types 2,3 giving 68250 vs 0 for 15.  
**Artifacts:** REVIEW.tsv line 19, REPORT.md §THREE-019, reuse.py/log, fibers.json, leads.txt THREE-019, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-020 | Joint robustness**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-020 THREE-019, FOUR/richer.py, m≥2, L≥3S worst, ordered positive prices clean. Row 20: b false LL negatives on H force b+1 later positives plus deepest to separate neighbor. Remaining (r+d)L covers (2r+1)S for r≥1 or d=1, else truthful miss fixes H. Prune unanimous nodes, binary adjacent pair needs b extra copies per side. Rich first hit identifies i so b cheapest repeats against H suffice, H still needs deepest and LL, prime LL. Clean recovery may restart, separate from worst. 1832 retained matches.  
**Artifacts:** REVIEW.tsv line 20, REPORT.md §THREE-020, joint.log, leads.txt THREE-020, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-021 | Four price thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-009 FOUR-008 integer LL price, ordered subsequences, historical masses. audit.py tests all 16 lines at both ends of each interval. Affine differences nonnegative throughout, last slope 91 minimal by all-miss count. Tie 3495 selects 5 then 11, restoring K256. Depth.initial.log unsplit tactic superseded.  
**Artifacts:** REVIEW.tsv line 21, REPORT.md §FOUR-009, Depth.lean/log, leads.txt FOUR-009, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-022 | Timed screen selection**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-010 FOUR-008 no errors, 671 exponents excluding 1 mod 64, selection included. audit.log three-pass median 5.231042 s vs 10.288723 direct and 5.155392 mask 9 best among 24. All six wins identical throughout. Fixed comparator target missed.  
**Artifacts:** REVIEW.tsv line 22, REPORT.md §FOUR-010, mixed.jsonl, mixed.py, leads.txt FOUR-010, REPORT.md, audit.py and audit.log where cited.  
**Priority:** highest

**R-TWO-023 | Paired accounting and actual repeats**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-011 FOUR-010 shared median LL ledger vs 12 actual alternating pairs. audit.log variable 5.179807 vs fixed 5.198586 charged, 5.172441 vs 5.171078 integrated. Seven wins but sum fixed minus variable −0.068269 s, 105 sign matches retained. Consistent advantage open.  
**Artifacts:** REVIEW.tsv line 23, REPORT.md §FOUR-011, paired.jsonl, repeat.log, independent.log, leads.txt FOUR-011, REPORT.md, audit.py and audit.log where cited.  
**Priority:** high

**R-TWO-024 | Replacement radius and regret**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-012 FOUR-008/010 five labels, unrestricted replacement. Row 24: for R≤10 all counts ≥R so exact gain R·range(d) for each competitor, attainable by moving minima to maxima. audit.py recomputes every R=1,5,10 minimax, all unchanged. Mask 11 strictly beaten after one change in 12 and two in 590.  
**Artifacts:** REVIEW.tsv line 24, REPORT.md §FOUR-012, shock.py, shock.json, leads.txt FOUR-012, REPORT.md, audit.py and audit.log where cited.  
**Priority:** high

