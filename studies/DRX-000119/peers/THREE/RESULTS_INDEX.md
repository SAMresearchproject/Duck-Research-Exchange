# DRX-000119 · THREE

Read first 034–036 (rank threshold), 028–031 (arbitrary ranks), 013–015 (spokes and cactus). P and R are the peer roots in CONNECTIONS.md. Throughout, b is the substitution budget, D=b+1, t=floor(b/2), δ=b mod 2, q=t+1. For the spoke results L_i≥2 are path lengths, S=sum, M=max, m=min, e=S−2M, K=S+bM+t e_+, F=qS+δM and J=S+bM+(b−r+2)_+m. Reported leading costs have explicit additive errors in the cited sources. Checks and controls below are separate from analytic implications. No declared native controls were run, so no control_outcome field was returned.

**THREE-001 | Odd budget witness**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-38 and 117R/R-TWO-108. For r≥4 equal spokes the leading cost with or without shortcuts is F. An aligned reread keeps its earlier outlier as evidence; two conflicts then consume three charges.  
**Artifacts:** SPOKES.md §001, outbox.jsonl L1–2; extended by 013.  
**Priority:** high

**THREE-002 | First unequal bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 001, r≥4 and S≥2M+m+n for second shortest n give upper F plus rim and conflict overhead, matching even lower.  
**Artifacts:** SPOKES.md §002, outbox.jsonl L3; improved by 004.  
**Priority:** medium

**THREE-003 | Two rejected extensions**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 002. Other paths could be unfinished at the longest path's last query. Three-pair payment at lengths 2,4,4,6 costs 24 against 22. Corrected by 004.  
**Artifacts:** SPOKES.md §003. Mathematical counterchecks only.  
**Priority:** medium

**THREE-004 | Switch with one actual error**  
**Status:** Unconditional  
**Summary & key equation(s):** 117R/R-TWO-029, 002–003. For r≥4 and S≥2(M+m), leading price F. Continue with truth after one switch so all other paths still require qL−1. Pair disagreeing shortest copies against each other.  
**Artifacts:** SPOKES.md §004, outbox.jsonl L4–5.  
**Priority:** high

**THREE-005 | Two families of corrections**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-28 and 117R/R-TWO-106. Without shortcuts depth ≥J−(r−2)−D. The single-life estimate after extinction is replaced by at most D unused lives for a sole survivor.  
**Artifacts:** SPOKES.md §005, LAW.md §Lower bounds, ALL_RANKS.md §Lower price.  
**Priority:** high

**THREE-006 | Redundant paths**  
**Status:** Unconditional  
**Summary & key equation(s):** 001,005. r≥max(4,b+2) gives leading K for arbitrary lengths. A single outlier forces the majority.  
**Artifacts:** SPOKES.md §006, outbox.jsonl L6; generalized by 019.  
**Priority:** medium

**THREE-007 | One long path**  
**Status:** Unconditional  
**Summary & key equation(s):** 005, S≤2M, r≥3. Short-path certification gives leading J, a shortcut gives S+bM.  
**Artifacts:** SPOKES.md §007, outbox.jsonl L7.  
**Priority:** high

**THREE-008 | Transcript enumeration**  
**Status:** Unconditional  
**Summary & key equation(s):** 001,004,006. SAMcalc 3.4.0 infer isolated translated target zero in 961,2375,149,4754 reachable binary histories. Worst costs 20,27,22,35 against 21,28,22,36.  
**Artifacts:** replay.py, replay.log, example_2222_3.json, example_2333_3.json, example_2224_2.json, example_2345_3.json, SPOKES.md §008.  
**Priority:** high

**THREE-009 | Prepaid copies**  
**Status:** Unconditional  
**Summary & key equation(s):** 007 extends to S≤2M+m, r≥4 by paying ke+(c−k)_+m≤max(te,cm), c=(b−r+2)_+. Also for r≥5, b≤2r−4 in m<e<2m since c≤t and two shorts cost ≤M. The r=4 extension uses 013.  
**Artifacts:** SPOKES.md §009, outbox.jsonl L8,11.  
**Priority:** high

**THREE-010 | Interrupted known-product session**  
**Status:** Unconditional  
**Summary & key equation(s):** 004–005. With n_i correct-product identical copies, d total faults and k_i=(1+floor(d/2)−n_i)_+, price G=max(sum k_i L_i+(d mod 2) max incomplete length, max incomplete i of (d+1−2n_i)L_i+other blank lengths). Error below r+d+1, above d by 014.  
**Artifacts:** PRELOAD.md, LINEAR.md, outbox.jsonl L9.  
**Priority:** highest

**THREE-011 | All three-spoke lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-38 with 117R/R-TWO-029; 009. r=3 gives J before, K after. Last error by outlier.  
**Artifacts:** SPOKES.md §011, outbox.jsonl L10.  
**Priority:** high

**THREE-012 | Scalable finite policy**  
**Status:** Unconditional  
**Summary & key equation(s):** 010. Unknown-label policy verified 72 budget/profile cases at max(F,J); scaling lengths preserves comparisons. Lengths (2,3,4,6)s and b=7 give 67s before and 66s after a shortcut to bounded error.  
**Artifacts:** polar.py, polar.log, SPOKES.md §012. Earlier attempts 017, successor 013.  
**Priority:** high

**THREE-013 | Arbitrary spokes and budgets**  
**Status:** Unconditional  
**Summary & key equation(s):** 001–012. No shortcut W=max(K,J); any shortcut W=K. Two remaining labels are handled by U≤C+r and C>T implies U≥C+r−1. Depth between W−(r+b+1) and W+(r−1)(2b+1)+3b+1 by 014.  
**Artifacts:** LAW.md, LINEAR.md, REPORT.md §§013–014, outbox.jsonl L12–14.  
**Priority:** highest

**THREE-014 | Linear conflict payment**  
**Status:** Unconditional  
**Summary & key equation(s):** 010,013. Two conflict slots per physical copy replace repeated majority checks and reduce overhead from quadratic to linear, G+d for known offset.  
**Artifacts:** LINEAR.md, outbox.jsonl L15.  
**Priority:** high

**THREE-015 | Five substitutions on all cacti**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-26,27; 117R/R-TWO-123–128. D=6 exact N+5+max_{1≤x≤5 max(a)}[x−1+sum F(a,x)], F counts expanded priorities 5a, 4a down to 3a, 2a down to a per length a+1. Third slow wave leaves at most three lives.  
**Artifacts:** cactus/SIX.md, REPORT.md §015, outbox.jsonl L16–17, checks 016,039.  
**Priority:** highest

**THREE-016 | Native binary minima**  
**Status:** Unconditional  
**Summary & key equation(s):** 015. SAMcalc 3.4.0 strategy, serialized load and verify give depths 11,17,17,23,20,24,24,27. (4,3) reached 150000 and 900000 limits before success at cap 4000000.  
**Artifacts:** cactus/native.py, cactus/native.log, cactus/larger.py, cactus/larger.log, cactus/large4m.py, cactus/large4m.log, cactus/minimax{2,22,3,4,32,33,42,43}.json, cactus/check_saved.py and cactus/check_saved.log (eight hashes and initial depths matched).  
**Priority:** high

**THREE-017 | Priority and state-model diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 010–012. Early reset accounting succeeded on 4/56 before conditional debits gave 56/56. Cheapest, balanced and hybrid priority tests gave 17,39,45 successes of 45. A fresh-label class mistaken for a single label produced 72 vacuous one-state returns. Corrected cheapest gave 59/72; two-path restriction 64/72; full polar 72/72. False is failure of a policy search. Superseded by 012–013.  
**Artifacts:** Each named pair of .py and .log files at peer root: game0, game, greedy, balanced, hybrid, state, poles, polar; vacuous.log corresponds to state.py before adding the fresh-class condition to the live stop.  
**Priority:** medium

**THREE-018 | Native discovery and adapter failures**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Duck 2.3.5 core 0.11.3. THREE_RETAINED_CACTUS FAILED, undeclared payload field; superseding THREE_RETAINED_CATALOG_JOB FAILED, operation outside candidate adapter. No control_outcome. Installed digest matched directly, 1840 objects. Used SAMcalc for table operations.  
**Artifacts:** native_evidence/discover.json, discover.submitted.json, discover.return.json, job.json, retry.json, retry.submitted.json, retry.return.json and catalog.log all in native_evidence/; UPDATE_INDEX.md.  
**Priority:** medium

**THREE-019 | Path-product codes**  
**Status:** Unconditional  
**Summary & key equation(s):** 006,010. With arbitrary finite product code of distance ≥b+2 on r paths, K−(r+b+1)≤depth≤K+b.  
**Artifacts:** CORE.md §019, outbox.jsonl L18.  
**Priority:** high

**THREE-020 | Alternative-route test**  
**Status:** Unconditional  
**Summary & key equation(s):** 019. Same bounds all budgets if a 3-edge-connected core has two disjoint detours costing ≤S−2L_i for each edge i.  
**Artifacts:** CORE.md §020, outbox.jsonl L19.  
**Priority:** high

**THREE-021 | Uniform subdivisions**  
**Status:** Unconditional  
**Summary & key equation(s):** 020. Uniform simple 3-edge-connected cores satisfy the detour condition. A shortest pair exhausting the remainder forces identical orders and parallel consecutive edges.  
**Artifacts:** CORE.md §021, outbox.jsonl L19.  
**Priority:** high

**THREE-022 | Doubled line exception**  
**Status:** Unconditional  
**Summary & key equation(s):** 005,021. n doubled links and a single closing edge, all lengths s. Leading depth max(K,D(n+1)s), by parity-sensitive cancellation and disjoint correction families.  
**Artifacts:** CORE.md §022, outbox.jsonl L20.  
**Priority:** high

**THREE-023 | Separated cut classes**  
**Status:** Unconditional  
**Summary & key equation(s):** 021–022. Contracting all but one representative per series class preserves lifted cycle tests even for separated edges and ordered products. Equal class size s gives the same alternatives.  
**Artifacts:** SERIES.md §Geometry and §§Lower bounds, Upper bound, outbox.jsonl L21.  
**Priority:** high

**THREE-024 | Bridges read last**  
**Status:** Unconditional  
**Summary & key equation(s):** 023. Add h bridges. Q=qS+Dh+δ(s−h)_+. A doubled core also competes with D(r+1)s/2+h; one class with Ds+h. Only bridges cost Dh+b for h>0.  
**Artifacts:** SERIES.md §Paying for the bridges, outbox.jsonl L22.  
**Priority:** high

**THREE-025 | Transmitting class constraints by rank**  
**Status:** Unconditional  
**Summary & key equation(s):** 119/FOUR-025–033, 023. For every finite full-word table with alphabet-power projection sizes the admissible tuples of a class conditional on its exterior coincide with those conditional on any lifted circuit through it. Cocircuits lift to every choice of representatives.  
**Artifacts:** MATROID.md §025, FRONT.md, outbox.jsonl L23–27.  
**Priority:** highest

**THREE-026 | Binary rank, arbitrary alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** 024–025. In a binary simplified dual, triples through a covered point partition the rest into pairs. The exceptional price of 024 holds in that case, ordinary Q otherwise, with error above 2b. Includes the seven-point dual example and noncovered cographic case.  
**Artifacts:** MATROID.md §026, CONNECTIONS.md cographic note, outbox.jsonl L25–26.  
**Priority:** high

**THREE-027 | Nonlinear spokes and cacti**  
**Status:** Unconditional  
**Summary & key equation(s):** 119/FOUR-025, 013,015,025. Path compatibility partitions into common labels by conditional product counts. Independent circuit blocks have quasigroup completions. Transfers unequal-spoke and D=6 cactus laws to all tables of those graphic ranks.  
**Artifacts:** MATROID.md §027, AFTER.md, outbox.jsonl L23–24.  
**Priority:** high

**THREE-028 | Arbitrary uniform rank law**  
**Status:** Unconditional  
**Summary & key equation(s):** 025–027. For s≥2 use 024's Q. With a covered point and m minimum number of dual lines through one covering the rest, take W=max(Q,q(r+1)s+h) for odd b, max(Q,(qr+t−m)s+h) for even b. A last discordant comparison transfers one repeat to the omitted class on the same line. Error bounded by 029.  
**Artifacts:** ALL_RANKS.md, REPORT.md §028, outbox.jsonl L28–29.  
**Priority:** highest

**THREE-029 | Overhead independent of class geometry**  
**Status:** Unconditional  
**Summary & key equation(s):** 028. W−(r+b+1)≤depth≤W+32b. Switch to the m=0 payment at odd residual or ms≤30b. Otherwise two-charge episodes cover their own comparisons except two small allowances.  
**Artifacts:** SLOPE.md §029, outbox.jsonl L31.  
**Priority:** high

**THREE-030 | Exact slope, unequal classes**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/FOUR-36 checked by 117R/ONE §G, 025. If all L_i≥2, slope max(1+h+S/2,max R_i). R_i=L_i+fractional minimum meeting each cocircuit through i on its remaining classes weighted by length. Uniform case exceptional slope max(1+h+S/2,(r+1)s/2).  
**Artifacts:** SLOPE.md §030, THRESHOLD.md reduction, outbox.jsonl L30,32.  
**Priority:** highest

**THREE-031 | Only remote centers can separate**  
**Status:** Unconditional  
**Summary & key equation(s):** 030. With k singleton series classes and h coloops, slope spread ≤(k/2−h−1)_+. Present and distance-one prices are fixed by rank. Improved by 036.  
**Artifacts:** SLOPE.md §031.  
**Priority:** high

**THREE-032 | Three singleton positions**  
**Status:** Unconditional  
**Summary & key equation(s):** 031. Balanced repair components force half-price and rank-four span allows simultaneous transfer. k≤3 yields rank-only slope. Extended by 034,036.  
**Artifacts:** THREE_SINGLETONS.md, outbox.jsonl L33.  
**Priority:** high

**THREE-033 | Two ternary tests**  
**Status:** Unconditional  
**Summary & key equation(s):** 028,032. SAMcalc 3.4.0 infer, 19683 rows: full and transferred inventories require three errors, removing a repeat lowers each to two. On 177147 rows the three-singleton history has 24 pair repairs and slope 15/2. No Duck control declaration.  
**Artifacts:** EXTRA.md §033; rank/verify.py, rank/verify.log, rank/full.json, rank/one_fewer.json, rank/transfer.json, rank/no_transfer.json, rank/pairs.json.  
**Priority:** high

**THREE-034 | Pair-anchored correction transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** 119/FOUR-025, 032. For repair pair {f,g} and f in T, g outside T, a correction on a subset of T exists iff g belongs to dual closure of T. All supports touching a transferred pair follow.  
**Artifacts:** THRESHOLD.md §Pair transfer, step 3, outbox.jsonl L35.  
**Priority:** highest

**THREE-035 | Five singleton counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** 119/FOUR-027, 029 and 034. Same dual rank over seven symbols using 100 101 102 010 011 114 114 u u. Choosing u=115 gives 9/2, u=153 gives 13/3. Initial expectation of no full-support center for 153 fails; its two imbalanced stars allow a cheaper cover.  
**Artifacts:** THRESHOLD.md §Five positions, rank/five_first.py, rank/five_first.log, rank/five.py, rank/five.log, rank/five_native.py, rank/five_native.log, rank/five_115.json, rank/five_153.json (117649 rows × 50 remote syndromes each, all pair layers matched), outbox.jsonl L37–39.  
**Priority:** highest

**THREE-036 | Sharp rank rigidity threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** 031–035. For k≤2h+4 the adaptive full identification slope depends only on rank for every alphabet-power projection table. Four is the sharp uniform threshold by 035. A center exceeding V₀ forces rank ≥4 on the paired columns and all minimal supports touch them.  
**Artifacts:** THRESHOLD.md §Why the number four arises, REPORT.md opening, outbox.jsonl L35–38.  
**Priority:** highest

**THREE-037 | Splitting restores common slopes**  
**Status:** Unconditional  
**Summary & key equation(s):** 119/FOUR-027,029 and 030. s≥2 pieces per symbol give projection rank |J|−|F|+ρ(F). Both six-coordinate examples now have slope 3s+1, formerly 8/3 and 3.  
**Artifacts:** EXTRA.md §037, outbox.jsonl L34.  
**Priority:** high

**THREE-038 | Fixed optimum after expansion**  
**Status:** Unconditional  
**Summary & key equation(s):** 117/ONE-37, 025. With L_i≥2, b≥1 fixed price ∑[L_i(b+1)−1]+h(2b+1). A basis suffices at b=0.  
**Artifacts:** EXTRA.md §038, outbox.jsonl L39.  
**Priority:** high

**THREE-039 | Third-wave policy verification**  
**Status:** Unconditional  
**Summary & key equation(s):** 015. Signed branch enumeration over 2001 multisets of one to five blocks of lengths 2 through 10 matched the exact work. All three endgame lives exercised. Initial pressure-only macro relaxations left uncovered cases; replaced by direct residual arguments in 015.  
**Artifacts:** cactus/check_six.py 5 9, cactus/check_six.log; superseded exploratory cactus/initial.py and cactus/six.py (the latter supplies F).  
**Priority:** high

**THREE-040 | Open continuation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 117R/R-TWO-125 and 015. General unequal cacti at even D≥8 remain open here. The third-wave argument uses a remainder of at most three lives. For arbitrary unequal rank classes 030 gives the slope; 028 treats equal lengths at finite error and 013 treats spokes. General finite unequal-class leading prices remain open.  
**Artifacts:** REPORT.md, CONNECTIONS.md, cactus/SIX.md, ALL_RANKS.md.  
**Priority:** high

**THREE-041 | Cactus threshold domain correction**  
**Status:** Unconditional  
**Summary & key equation(s):** 015. The earlier display omitted x≤5 max(a). Above that priority every F vanishes so the unrestricted display is unbounded. The corrected range 1≤x≤5 max(a) counts at least one item. The schedule, controller and computed depths are unchanged.  
**Artifacts:** cactus/SIX.md opening, DETAIL.md, REPORT.md §015, cactus/native.py expected, cactus/check_six.py check.  
**Priority:** high

**THREE-042 | Full replay and file checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 008,012,016,033,035,039. All ten program outputs matched saved logs and 19 generated JSON files matched their SHA-256 digests. Initial diff compared a timing footer in rank/verify.log to un-timed stdout. Excluding that footer fixed the comparison.  
**Artifacts:** timing_diff.log, verify_partial.log, verify_close.sh, verify_close.log, recorded.sha256, recorded.log, fixed.sha256 (94 supporting files, excludes REPORT.md and RESULTS_INDEX.md), REPORT.md §Reproducing the checks, assemble.sh.  
**Priority:** medium
