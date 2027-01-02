**R-THREE-001 | Universal nine-symbol encoder**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-005 [checked] ONE-004 extension. (x−z−w,y+z+w) mod 3 computed via 9 and 7 reaches d=min(4,1+floor(n/2)). Four of 130 linear row spaces meet n=4,6 bounds. Initial plus-w rule requires m≥71, replaced by m=63. Preliminary wider-window exploration discarded as outside four-slot model. ONE-004. A+2x mod 7 removes y and x, yields 2z−w in seven consecutive values. Three blank outputs force alternating x and z+w=0 hence x=0. Cutting gives independent leading columns and two trailing changes even when a−2 cancels. Survivor capacity 9^(n−d+1)≥3^n matches  
**Artifacts:** REVIEW.tsv row 1, notes L1, ONE/REPORT.md L77–97 + RESULTS_INDEX.md L28. linear.py, linear.log, front.py, front.log, verify.py, verify.log lines 1–7, REPORT.md “A longer ring”.  
**Priority:** highest

**R-THREE-002 | Arbitrary common table minimum**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-006 [checked] ONE-005. Identical nine-label memoryless table on A mod m at all positions and both n=4,6 needs m≥63 to attain distances 3,4. Finite exhaustive search. ONE-005. Equal opposite outputs for abab exhaust diagonal labels by bijectivity. Each color must have 81/9 words. Ordered constraints at separation two count nine completions on six sites. Rotation covers every triple. exact.log 62 has empty fifth class, 63 FOUND. Discard independent endpoints at separation three  
**Artifacts:** REVIEW.tsv row 2, notes L2, ONE/REPORT.md L87–97 + RESULTS_INDEX.md L34. work.txt, exact.cpp, exact.log, cyclic.cpp, cyclic.log, REPORT.md “Testing arbitrary lookup tables”.  
**Priority:** highest

**R-THREE-003 | Terminated streams**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-007 [checked] Zero-padded full convolution, minimum m for distance four is 10. Alternating cyclic words collide there. Zero padding forces return to 000 after final three shifts. Deleting initial zero loops preserves least cost since costs nonnegative. Alternating dot product −23+21+9−27=−20 confirms cyclic exception  
**Artifacts:** REVIEW.tsv row 3, notes L3, ONE/REPORT.md L111–113 + RESULTS_INDEX.md L40. scan.py, scan.log rows 2–55, outbox.jsonl.  
**Priority:** medium

**R-THREE-004 | All cyclic lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-008 [checked] ONE-007 cyclic replacement. Exact m=2…109 distance sequences for n≥4. Smallest m for distance four is 81,30,15,13 for n=4,5,6…12,≥13 respectively. ONE-007. Reachability by exact cost and both endpoint triples is closed under one more shift. Nonzero closed walk rotates to nonzero start, avoiding spurious zero witness. Repeated entire array yields exact periods, truncation safe by single-site upper bound  
**Artifacts:** REVIEW.tsv row 4, notes L4, ONE/REPORT.md L99–111 + RESULTS_INDEX.md L46. spectrum.py, spectrum.log, REPORT.md “Raw residue wheels” including distance two and three minima.  
**Priority:** high

**R-THREE-005 | Optimal action fault tolerance**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-025 [checked] ONE-023 action-only optimum eight. Exhausted 4,895,007,040 four-prefixes after symmetry fixing bit 0. ONE-023. Trusted sign, fresh actions. At distance three at most four of seven masks may miss a pair. Minimum orbit representative can be first since no image precedes it. Fifth miss forbidden regardless of order. audit.log last line independently counts sorted prefixes with repetitions. robust_audit.log slices agree  
**Artifacts:** REVIEW.tsv row 5, notes L5, ONE/REPORT.md L206–212 + RESULTS_INDEX.md L148. sort_tests.py, ordered.bin, order.json, exact7.cpp, exact7_0.log, exact7_3.log, exact7_6.log, robust_audit.py, robust_audit.log.  
**Priority:** highest

**R-THREE-006 | Endpoint collapse**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-026 [checked] ONE-018. 8192 states reduce to 2408 at step 20, maximal endpoint fibers 39 unknown and 13 known phase. Action trace plus endpoint leaves exactly five known-phase doubletons. ONE-018. Equal consecutive finite images imply bijective restriction. High digit reversible since gcd(65,27)=1. audit.py → audit.log 2408 stable, 39/13, five phase doubletons. CRT and lag subtraction preserve all candidates  
**Artifacts:** REVIEW.tsv row 6, notes L6, ONE/REPORT.md L214–240 + RESULTS_INDEX.md L154. inverse.py, inverse.log, side_memory.py, side_memory.log, endpoints.py, endpoints.log, REPORT.md “How much memory”.  
**Priority:** highest

**R-THREE-007 | Optimal history queries**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-027 [checked] ONE-026 for h≥20. Joint contact query counts fixed 5/4 and adaptive 3/3 with unknown/known phase. Trit-only fixed 7/6 and adaptive 5/3. Action-only reaches maximum ambiguity 3/2 at four/three offsets. ONE-026. Adaptive recurrence 1+min over splitting probes of maximal child depth with singleton cost zero. recover.log depths apply after endpoint access. audit.log exhausts fixed masks and confirms action floor 3/2. Repeated actions cannot split identical complete traces  
**Artifacts:** REVIEW.tsv row 7, notes L7, ONE/REPORT.md L224–236 + RESULTS_INDEX.md L160. recover.py, recover.log, endpoints.log, REPORT.md offset table, outbox.jsonl.  
**Priority:** high

**R-THREE-008 | Sharp streaming archive**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-028 [checked] ONE-026. First seven trits suffice with 39 states, or 13 if phase shared. With phase at decoder alone, 13 states suffice over 20 updates. Every duration verified by finite stabilization. ONE-026. Memory injective within each terminal class. Earlier collision propagates through identical future and fixed update times. audit.log online_False and long13 separate 8192. Phase-conditioned bank may use phase at writer. Frozen memory and permutation extend beyond 20  
**Artifacts:** REVIEW.tsv row 8, notes L8, ONE/REPORT.md L216–242 + RESULTS_INDEX.md L166. compress.py, compress.log, colors_{True,False}_{joint,trit}.json, online.py, online.log, online_False.json, phased_random.py, phased_random.json, phased_random.log, check_online.py, check_online.log, long.py, long13.json, long.log, check_long.py, check_long.log.  
**Priority:** highest

**R-THREE-009 | Short encoder search remainder**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-045 [context] ONE-029. Candidate width-13 last-layer graph had a 16-clique. Further randomized searches did not remove all conflicts. No impossibility inferred. Superseded by ONE-050. ONE-029. Clique bound requires fixed prefix. Changing earlier colors changes vertices, so ONE-050 bypasses this obstruction  
**Artifacts:** REVIEW.tsv row 9, notes L9, ONE/REPORT.md L240–243 + RESULTS_INDEX.md L268. clique.py, search13.cpp, search_41.log, search_42.log, search_43.log and corresponding search_41.txt, search_42.txt, search_43.txt.  
**Priority:** low

**R-THREE-010 | Executable full-register decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-046 [checked] ONE-026–032. Six modes, 49,131 full-state recoveries per test run. One duration per reduced start. Autonomous example (166,80,1,33), tag 657 → (45,28,0,24). ONE-026–032. Separate known duration from three modes requiring h≥7. codec_cached.log totals 3(8192+8185)=49131. Example lag 33−2565 ≡24 mod 36 and 65^2565·28 ≡80 mod 27  
**Artifacts:** REVIEW.tsv row 10, notes L10, ONE/REPORT.md L281–290 + RESULTS_INDEX.md L274. receiver_codec.py, codec_test.py, codec_test.log, codec_cached.log, REPORT.md “Replay on full states”.  
**Priority:** high

**R-THREE-011 | Simultaneous streaming and fixed-sample optima**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-047 [checked] ONE-026–028. Known h≥20. Joint samples and memory (5,39) or (4,13) with shared phase. Trit-only (7,39) or (6,13) with shared phase. All work also for h<20 by truncation. ONE-027/028. Fixed offset lower bounds independent of memory. audit.log sparse tables plus online yield injection, deterministic continuation gives all shorter durations with same schedule  
**Artifacts:** REVIEW.tsv row 11, notes L11, ONE/REPORT.md L244–248 + RESULTS_INDEX.md L280. sparse.py, sparse.log, sparse_both_True.json, sparse_both_False.json, sparse_trit_True.json, online_False.json, check_sparse.py, check_sparse.log, check_online.log, REPORT.md “Minimum sampling and memory together”.  
**Priority:** highest

**R-THREE-012 | All minimum phase-assisted fixed schedules**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-048 [checked] ONE-027. h≥20, decoder knows phase. Six minimum joint schedules {a,2,4,b}, a=0,1 and b=6,7,8. Eight minimum trit schedules in trit_schedules.json. Greedy attempts at phase-blind streaming missed all 14, superseded on joint channel by ONE-049 and for one trit schedule by ONE-050. ONE-027. No informative offsets after 19 within a common endpoint. audit.log exhaustive subset counts 6 and 8, greedy failure conditional on earlier colors  
**Artifacts:** REVIEW.tsv row 12, notes L12, ONE/REPORT.md L250–258 + RESULTS_INDEX.md L286. schedules.py, schedules.log, both_schedules.json, trit_schedules.json, sparse_late.py, sparse_all.py, sparse_trace.py, sparse_clique.py and same-stem logs.  
**Priority:** high

**R-THREE-013 | Four joint samples with phase at decoder alone**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-049 [checked] ONE-047–048, 13 states suffice and are necessary for all six four-contact schedules, h≥20. Each prefix supports early stopping. ONE-048. Joint letter intervals for successive doubled actions disjoint. audit.log six compact banks each length one, 8192 keys, width 13 forced by largest phase fiber  
**Artifacts:** REVIEW.tsv row 13, notes L13, ONE/REPORT.md L250–258 + RESULTS_INDEX.md L292. REPORT.md “Four joint samples even if the phase arrives late”, compact_graph.py and log, sparse_evo.cpp, export_compact.py, check_sparse.py, check_compact.log. For i=0,…,5 use arrayi.in, keysi.json, compacti.log, compacti.txt, compact_both_True_i.json with i substituted.  
**Priority:** highest

**R-THREE-014 | Six trits with phase at decoder alone**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-050 [checked] Resolves ONE-029 and ONE-045. At known h≥20 read 0,2,3,4,5,6 at width 13, matching both separate minima. Valid by truncation for smaller h. All eight initial saved prefixes had final cliques of size 14 or 16. Local repair succeeded on index 6 with seed 12, seeds 10 and 11 on index 0 missed. ONE-045. Skipping 1 changes conflict graph, final schedule 023456. audit.log local_trit bank one and 8192 distinct. A successful final coloring settles existence independent of seed failures  
**Artifacts:** REVIEW.tsv row 14, notes L14, ONE/REPORT.md L260–264 + RESULTS_INDEX.md L298. REPORT.md “Six trits when the phase arrives late”, tri_graph.py and log, tri_evo.cpp, tri_array0.in through tri_array7.in, tri_keys0.json through tri_keys7.json, tri_compact0 through tri_compact7 (.txt and .log), final_graph.py and log, tri_local.cpp, local10 through local12 (.txt and .log), export_local.py, local_trit_True.json, check_sparse.py, check_local.log.  
**Priority:** highest

**R-THREE-015 | Sparse full-register replay**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-051 [checked] ONE-046–050. Eight schedules, 8192 varied tests per schedule, 65536 successful full-state recoveries. ONE-046–050. Full lag and upper digits independent of table transitions. sparse_test.log eight times 8192=65536, varied durations. audit.log covers reduced injection and CRT lifts for known h  
**Artifacts:** REVIEW.tsv row 15, notes L15, ONE/REPORT.md L266–267 + RESULTS_INDEX.md L304. sparse_codec.py, sparse_test.py, sparse_test.log.  
**Priority:** high

**R-THREE-016 | Short witness lower bounds and equality cases**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-052 [checked] ONE-027,048. The 44 witness pairs yield fixed-schedule lower bounds 7,5 without phase and 6,4 with phase, for trit and joint sensors respectively. At equality 1,10,8,6 choices remain. ONE-027/048. Known trit K6 forces five reads, sixth outside. Omitted index gives 5 forced choices plus 3 for index 5. Unknown joint equality 3+3+4, known joint 2×3. audit.log recovers all counts independently without witness pruning  
**Artifacts:** REVIEW.tsv row 16, notes L16, ONE/REPORT.md L268–279 + RESULTS_INDEX.md L310. REPORT.md “Why these are exactly the minimum schedules”, constraints.py and log, unphased.py and log, constraint_True.json, constraint_False.json, unphased_True.json, unphased_False.json.  
**Priority:** highest

**R-THREE-017 | Stable paired inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-029 [checked] H. At fixed R, absolute log q change bounded by 3 absolute log FF change plus 2 absolute log RP change. TWO-028 matched times. p decreasing and likelihood ratio increasing give E_V p≤E_P p, pointwise 2p/3−v positive. Interpolated slope ≥1/3+2min(m,0)/3 implies 1≤3 absolute V slope averaged in the sense of absolute net change per log q plus 2 absolute m. m≥1 immediate  
**Artifacts:** REVIEW.tsv row 17, notes L17, TWO/REPORT.md L926–937 + RESULTS_INDEX.md L173. REPORT.md §TWO-029. outbox.jsonl  
**Priority:** highest

**R-THREE-018 | Sharp timing spacings**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-030 [checked] H. R=1000 at 48,2000,5000. nΔ=212.70471081328,1.84304509433,.83893487634. Adversarial sup error threshold Δ/2. TWO-029. Sup boxes first intersect at midpoint. At D=8 lower bound .88388 log17>2.5. For j=44, 44 log(51/44)>6, denominator ≤2/4.2+3/4. Half-gap strict for independent bounded errors  
**Artifacts:** REVIEW.tsv row 18, notes L18, TWO/REPORT.md L938–957 + RESULTS_INDEX.md L179. REPORT.md §TWO-030. distances.py distances.log spacing.py spacing.log points{48,2000,5000}.json  
**Priority:** highest

**R-THREE-019 | Rational boundary law**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-031 [checked] H. Fixed rational R>1, eventual closest exterior packets at first exterior q and two largest sizes. Δ∼(8√3/3)D₀/n. Extended by TWO-032. TWO-029/030 rational R. RP gap coefficient −g′(.5)/2=8√3/3. nD bounded below prevents vanishing scaled limits. V²/P retains 4/R per TWO-082 and positive log derivative 1/(2B(1+B))+1/(1−B), excluding unequal limiting endpoints  
**Artifacts:** REVIEW.tsv row 19, notes L19, TWO/REPORT.md L958–971 + RESULTS_INDEX.md L185. REPORT.md §TWO-031. outbox.jsonl  
**Priority:** high

**R-THREE-020 | All-real timing law**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-032 [checked] H. For every fixed R>1, same eventual minimizer, Δ∼max((8√3/3)D₀/n,2R√D₀/n²). TWO-031. D₀ positive even at exact grid hit. FF Taylor 4(1−4u²)^−1/2 gives 8u². For n²D₀ bounded Du=o(u²), so first FF step positive. Density log curvature 1/(y+B)²−1/(2(D+B)²)+1/(2(1−B)²)>0. Otherwise RP dominates  
**Artifacts:** REVIEW.tsv row 20, notes L20, TWO/REPORT.md L972–982 + RESULTS_INDEX.md L191. REPORT.md §TWO-032. REPORT.md  
**Priority:** highest

**R-THREE-021 | Coefficient search correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-037 [context] S. Weak bounds leave mixed coefficients. Early nonunit-d polynomial omitted denominator factor. Corrected expansion and bounded interpolation in TWO-034. TWO-034. Changing denominator in nonunit d alters the cleared polynomial. Keep weak sign search superseded, use final interpolation only  
**Artifacts:** REVIEW.tsv row 21, notes L21, TWO/REPORT.md L139–175 + RESULTS_INDEX.md L221. REPORT.md §TWO-034. initial_poly.py initial_poly.log signpoly.py signpoly.log  
**Priority:** medium

**R-THREE-022 | Three-angle scalar**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-038 [checked] S A. Unknown positive ruler. Continuous tangent weighting of direct α<γ<β gives S≥0 with equality iff identical lift. Volume I p13. h′=θ/((1−θ)v²+θ)^(3/2) strictly decreasing. Positive shared angular density and continuity turn zero integrated tangent gap into pointwise equality. Independent channel rulers would destroy cancellation  
**Artifacts:** REVIEW.tsv row 22, notes L22, TWO/REPORT.md L203–217 + RESULTS_INDEX.md L227. REPORT.md §TWO-038. angular.py angular.log  
**Priority:** highest

**R-THREE-023 | Sharp split exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-039 [checked] S A. Common positive bounds and crossing margin. W1≤C S^(1/3), sharp by splitting. At ε=2^-20 S≈1.45946×10^-24. TWO-038. Compact negative curvature supplies quadratic discrepancy. Two slopes M give triangle integral 2H³/(3M). Symmetric split height mass times ε/2 gives cubic score. 1.682646e−6 times 2^−60 agrees with 1.45946e−24  
**Artifacts:** REVIEW.tsv row 23, notes L23, TWO/REPORT.md L218–231 + RESULTS_INDEX.md L233. REPORT.md §TWO-039. angular.py angular.log  
**Priority:** highest

**R-THREE-024 | Ordinary finite annuli fail**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-040 [checked] S A. No finite set of direct angular and radial cell totals identifies a split under freely varying positive ruler without interior clocks. Local Gram correction. TWO-038. Analytic expansion coefficients of order j+1 proportional to s_i^j. Distinct s give invertible Vandermonde after eliminating constant radial row. Bumps supported away from edges preserve continuity. Adaptive finite path follows identical responses  
**Artifacts:** REVIEW.tsv row 24, notes L24, TWO/REPORT.md L232–239 + RESULTS_INDEX.md L239. REPORT.md §TWO-040. REPORT.md  
**Priority:** high

**R-THREE-025 | Global minimax angular bank**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-045 [checked] S A. Under ℓ¹≤1 normalized linear density gain, reference-null tangent, fixed [L,U], optimum lower quadratic score over any finite bank attained at three impacts, worst at L,L. TWO-081. Two moment constraints plus unit mass permit three signed atoms. Product of X differences contributes X_i times full product hence x_i³. For t<u inverse simplex density exponent −3 combines with 5/2 leaving −1/2. Since a_i>1 average factor ≥1 and product converts X(u) to X(t). Worst L,L  
**Artifacts:** REVIEW.tsv row 25, notes L25, TWO/REPORT.md L292–312,334–337 + RESULTS_INDEX.md L269. REPORT.md §TWO-045. design.py design.log  
**Priority:** highest

**R-THREE-026 | Optimal impact locations**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-046 [checked] S A. Wide optimum E=1/16, normalized positions (√5±1)/4 and 1. Narrow cubic. Ratios 1.00010001 and 10.05360665 vs equally spaced squared impacts. TWO-045. Two positive factors sum 1−d. AM-GM gives d(1−d)/4≤1/16. If y constrained log derivative at fixed r runs from positive infinity to negative infinity with negative derivative since 1−z+r>1−z  
**Artifacts:** REVIEW.tsv row 26, notes L26, TWO/REPORT.md L313–333 + RESULTS_INDEX.md L275. REPORT.md §TWO-046. design.py design.log  
**Priority:** highest

**R-THREE-027 | Angular grid upper**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-047 [checked] S A. Two cumulative impacts, uniform mesh h, positive C^r rulers with bounded norm and crossing margin. W1≤C(h^(1+r/2)+√δ). TWO-008. Cumulative differencing costs 2δ even on coarsened cells. Ratio subtraction gains H on ruler error. Concave D extrapolated beyond two small samples lies below extended secant, bounding positive part. Signed bound then controls negative mean. HA absorbed gives peak ≤C√(δ+H^(r+2))  
**Artifacts:** REVIEW.tsv row 27, notes L27, TWO/REPORT.md L338–363 + RESULTS_INDEX.md L281. REPORT.md §TWO-047. REPORT.md  
**Priority:** highest

**R-THREE-028 | Sharp grid obstructions**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-048 [checked] S A. Split at regular interior atom by ηh^(1+r/2) hidden by scaled ruler bumps for every fixed finite impact set. Split by c√δ needs no ruler changes. TWO-040/047. Split area ε² times scaled derivative O(1/h) divided by h gives η² h^r. Distinct Taylor orders on nonstationary side give positive Gram determinant. Rescaling r derivatives spends h^−r, compatible with interior slack. Unadjusted split costs O(ε²)  
**Artifacts:** REVIEW.tsv row 28, notes L28, TWO/REPORT.md L364–371 + RESULTS_INDEX.md L287. REPORT.md §TWO-048. REPORT.md  
**Priority:** highest

**R-THREE-029 | Lean cumulative bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-065 [checked] R69 A. Interval count n+1, separate origin bound e. Wedge inequalities and nonnegative weights imply two-component absolute charge bound. Also chord-defect identity. TWO-057/061. Sum weighted increments gives terminal weight, internal differences and negative first weight. Separate origin charge e essential. Dual.log confirms wedge_dual and chord_defect, numerical feasibility separate  
**Artifacts:** REVIEW.tsv row 29, notes L29, TWO/REPORT.md L554–557 + RESULTS_INDEX.md L389. REPORT.md §TWO-065. Dual.lean Dual.log attempts/Dual.lean attempts/Dual.log  
**Priority:** high

**R-THREE-030 | Bounded ruler limit**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-066 [checked] R68 R69. For the two nominal channels, 0<G≤C gives error E+K/C+o(1/C) with K=.00006970345907644 fixed or .00003525546411482 free. TWO-057. Fill top mass in f coordinate. Integrating slope times C over a′/C gives half square coefficient. Unique limiting prefix makes coefficient continuous under near minimizers. Quadratic maximum costs O(C^−2). cap.log positive slack permits first-order recurrence perturbation  
**Artifacts:** REVIEW.tsv row 30, notes L30, TWO/REPORT.md L558–577 + RESULTS_INDEX.md L395. REPORT.md §TWO-066. cap.py cap.log  
**Priority:** highest

**R-THREE-031 | Full-lift limit**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-067 [checked] R68 R69. C=1 fixed discrepancy .00081368326961554 at rounded index 174. Exact profile plateau from 128, .00081368326914023. Free offsets halve. TWO-062. G≤1 pointwise maximum realized by constant one. Zero and largest deficit force half range for free origin. full_lift.log 174 rounded vs plateau from 128 when correction ends  
**Artifacts:** REVIEW.tsv row 31, notes L31, TWO/REPORT.md L578–581 + RESULTS_INDEX.md L401. REPORT.md §TWO-067. full_lift.py full_lift.log  
**Priority:** high

**R-THREE-032 | Factored count verification**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-068 [checked] H. Independent RP threshold sweep with 9 active FF endpoint positions reproduces all saved n=2000,5000 bounded joint frequencies. TWO-026. Sweep cumulative RP rank, difference successive FF histograms. Each bounded composition enters once at maximal RP rank, including frozen branch. factor_check.log 59594 and 218263 comparisons reuse same rank inputs  
**Artifacts:** REVIEW.tsv row 32, notes L32, TWO/REPORT.md L989–992 + RESULTS_INDEX.md L407. REPORT.md §TWO-068. factor_check.py factor_check.log joint2000.json joint5000.json table2000.json table5000.json  
**Priority:** high

**R-THREE-033 | Prefix price correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** TWO-073 [context] TWO-072. Suffix price .771… fails to price free prefix removals, replaced by .87038… in TWO-072. Crossing calculation unchanged. TWO-072. Prefix price must dominate all prefix ratios. At meeting D−L_j+CJ_j=0 so replacing .771 by .87038 changes slope only  
**Artifacts:** REVIEW.tsv row 33, notes L33, TWO/REPORT.md L611–626 + RESULTS_INDEX.md L437. REPORT.md §TWO-072. attempts/cap_transition.py attempts/cap_transition.log cap_transition.py cap_transition.log  
**Priority:** medium

**R-THREE-034 | Four cap thresholds coincide**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-074 [checked] R68 R69 TWO-071/072. At equality the forced saturated prefix gives both endpoint signs. All intervals controlled by derivative blocks or late-start absolute bounds. Single critical cap for two or continuum launches and both offsets. TWO-071/072. Saturating mark 96 forces cap a.e. there. Free range dominates anchored absolute error. Late-start bounds .00029346 and .00025605 below D. equal_threshold.log partial derivative margin >1.92899e−6 covers earlier intervals, endpoint signs give free half-cost  
**Artifacts:** REVIEW.tsv row 34, notes L34, TWO/REPORT.md L627–654 + RESULTS_INDEX.md L443. REPORT.md §TWO-074. equal_threshold.py equal_threshold.log  
**Priority:** highest

**R-THREE-035 | Sharp common cap**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-075 [checked] R68 R69 TWO-074. C* in [1.0017903613097117767260,1.0017903613097117767262] via changing removal side across cell 118, dual price inequalities. Unrounded D there .00030376544613557226… TWO-074. Removal coefficient v−uρ minimized by indicated cuts, no removal at 118. Summing differences assigns weight u_prev−u_next at A marks ≥119 and v drops only to 117 plus final B. threshold.log opposite strict signs −6.6157e−23 or smaller and ≥2.2045e−23 bracket transition  
**Artifacts:** REVIEW.tsv row 35, notes L35, TWO/REPORT.md L655–679 + RESULTS_INDEX.md L449. REPORT.md §TWO-075. shadow.py shadow.log balance.py balance.log threshold.py threshold.log  
**Priority:** highest

**R-THREE-036 | Derivative and width attempts**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** TWO-076 [context] TWO-074/075. Single coarse derivative estimate negative on some suffixes. Retain optical derivative factor and use 16 blocks. Floating width rejected at 1e−19, corrected twice before strict enclosure. TWO-074/075. Coarse derivative bound and floating cut widths insufficient. 16 blocks restore derivative sign, two residual corrections followed by strict endpoint comparisons certify widths  
**Artifacts:** REVIEW.tsv row 36, notes L36, TWO/REPORT.md L649–679 + RESULTS_INDEX.md L455. REPORT.md §TWO-075. equal_threshold.py equal_threshold.log attempts/threshold.py attempts/threshold.log threshold.py threshold.log  
**Priority:** medium

**R-THREE-037 | One marked scan**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-001 [checked] Cyclic binary record, uniform phase, exact profile. DRX-000122 ONE-002–004 to simultaneous pilots. Radix 5 recovers every centered reflection. Universal additive recovery up to constants possible iff gcd(q,2B)≤2. DRX-122 ONE-004. Uniform exact half-profile, remove pilot self-term. Balanced range sums to (5^k−1)/2. Summing lag forces center mean. Reflection products generate 2b shifts. g=2 fixes both classes under inversion, g>2 opposite indicators share autocorrelation and all pilot terms  
**Artifacts:** REVIEW.tsv row 37, notes L37, FOUR/REPORT.md L601–608 + RESULTS_INDEX.md L4. ring.md FOUR-001, check.py, case9_1.json, case9_2.json, outbox.jsonl.  
**Priority:** high

**R-THREE-038 | Dyadic compression**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-002 [checked] Resolving k≥2 sites, denominator 2^(k+1) for 4∤q, otherwise 2^(k+2) with odd second site, by odd subgroup parity. FOUR-001. Mod four extreme center forces all signs nonzero, mod eight excludes ±4 then. Zero center gives odd h. For 4 dividing q odd b reduces quotient to twice odd. Differencing coset sums cancels constants and odd coset size preserves derivative parity. Midpoint or b anchors odd class  
**Artifacts:** REVIEW.tsv row 38, notes L38, FOUR/REPORT.md L609–618 + RESULTS_INDEX.md L10. ring.md FOUR-002, check.py design.  
**Priority:** high

**R-THREE-039 | Constructive inverse and repair**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-003 [checked] O(k²q) residue decoder. First q30 and q105 failures led to subtracting a graph solution only over the translated coset. All 8188 words of lengths 2–12 on selected layouts recovered modulo constants. FOUR-002. Graph solution Z leaves periodic parity residual. Only y has guaranteed odd symmetry. Removing Z at base would inject an uncontrolled sum, explaining q105 after q30. Coset sums once per subgroup cost linear per stage plus graph rebuild. Sum 2² to 2¹²=8188  
**Artifacts:** REVIEW.tsv row 39, notes L39, FOUR/REPORT.md L619–628 + RESULTS_INDEX.md L16. ring.md FOUR-003, first.log, attempt2.py, debug.py, check.py, check.log, case15_0.json, case30_0.json, case60_0.json, case105_0.json. SAMcalc jump_correlations exact out in each case.  
**Priority:** high

**R-THREE-040 | Subset obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-004 [checked] Equal numerator subset sums give opposite-indicator collisions except empty/full. Initial note omitted exception. M≥2^k−1 strengthened by FOUR-005. Fixed ordered numerators. Ternary indicator difference has opposite contrasts at classes ±1. Interclass difference unit on powers of three. Empty/full uses only one class and cannot force generating layout, handled separately in FOUR-005  
**Artifacts:** REVIEW.tsv row 40, notes L40, FOUR/REPORT.md L629–632 + RESULTS_INDEX.md L22. ring.md FOUR-004, outbox.jsonl.  
**Priority:** medium

**R-THREE-041 | Optimal dyadic precision**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-005 [checked] Universal fixed numerator tuples for odd generating layouts and centered residues need M>2^k by three-class collisions including total zero. Minimum binary precision k+1. FOUR-004 k≥2. Total zero uses equal contrasts of 001. At M=2^k all residues attained. Odd S makes A=S/3 odd, 2A nonzero, groups proper. Contrast 2A−2A cancels. Even S gives complementary equal sums  
**Artifacts:** REVIEW.tsv row 41, notes L41, FOUR/REPORT.md L633–636 + RESULTS_INDEX.md L28. ring.md FOUR-005, audit.py.  
**Priority:** high

**R-THREE-042 | Elevenths at arbitrary spacing**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-006 [checked] F₀+3F_b≡0 mod 11 implies both vanish. Combining with parity gives M=11·2^(k−2) with labeling in report. FOUR-002. t=1 at b forces −1 and 0 at −b and 2b, at 2b requires impossible 2. t=2,3 excluded by A≥0 and B bounds. t=4 all A−B nonnegative with zero sum. Then divide by 11 and use odd-order induction  
**Artifacts:** REVIEW.tsv row 42, notes L42, FOUR/REPORT.md L637–654 + RESULTS_INDEX.md L34. ring.md FOUR-006 five-row derivation.  
**Priority:** high

**R-THREE-043 | Even extension fails**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-007 [context] Mathematical counterexample q12 at (0,3,1) to M16 weights 1,4,8. Even subgroup averaging loses parity. Successor FOUR-008. FOUR-002 extension fails at q12. 4(−2)+8(3)=16 and remaining lag combinations multiples of 16. Shift six negates h, preserving autocorrelation. FOUR-008 replaces design  
**Artifacts:** REVIEW.tsv row 43, notes L43, FOUR/REPORT.md L655–658 + RESULTS_INDEX.md L40. ring.md FOUR-007, no declared native control.  
**Priority:** medium

**R-THREE-044 | Sharp three-site denominator**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-008 [checked] M16 odd rings, M19 when 4|q and second site odd, gcd(q,b,c)=1. All ordered triples below these bounds excluded by explicit witnesses and algebra. 13 finite stencils plus subgroup argument establish upper certificate. FOUR-004/005/035. Patch solutions pull back even when grid coordinates coincide. Zero seed propagates via subgroup b then 2c in odd quotient. finite.py → finite.log verifies 724 nonconstant collision vectors and zero-seed list. audit.py unit and permutation orbits cover sums of cubes 14400 and 29241. Lift odd periods with opposite parity first two marks for even class  
**Artifacts:** REVIEW.tsv row 44, notes L44, FOUR/REPORT.md L562–600 + RESULTS_INDEX.md L46. ring.md FOUR-008, verify.cpp, verify.log, local.cpp, local{2,3,4,5}.log, local.log, patch.py, patch.cpp, patch{2,3,4,5,6}.log, lower.py, lower.log, odd.json, even.json, extend.py, extend.log, final_even.json, audit.py, audit.log. First period list missed M17 (1,2,11), corrected by period ten. optimal.py, optimal.log, case12_0.json, case60_opt.json include jump_correlations data.  
**Priority:** highest

**R-THREE-045 | Linear decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-009 [checked] O(q) word operations after residues. Deduce parity of C and fill unknown A,B entries by eight seed guesses. Exhaustive through q11 for admissible layouts. FOUR-008. Two known summands force differences in [−1,1] for A,B, impossible for nonzero list entries. finite.log C even throughout. Eight seed branches each enqueue bounded work per bit, closure by same subgroup, both constant responses retained  
**Artifacts:** REVIEW.tsv row 45, notes L45, FOUR/REPORT.md L659–664 + RESULTS_INDEX.md L52. ring.md FOUR-009, linear.py, linear.log.  
**Priority:** high

**R-THREE-046 | Three-use reversal**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-010 [checked] Split-refusal pulse in DRX-000095 Theorem 11 setting. Derivative rational OGF forces all optima interior from r=3, where f=1/(2+√(4+3p)). DRX-095 Thm11. Differentiate quotient with K_f=−pwT(1−wT)−2pf(1−p)zT². At 1 bracket X+Y leaves positive reciprocal products. At 0 negative wT factor reaches every interior t from 3. Quadratic positive root rationalizes as displayed  
**Artifacts:** REVIEW.tsv row 46, notes L46, FOUR/REPORT.md L421–435 + RESULTS_INDEX.md L58. pulse_report.md FOUR-010, pulse.py direct sum.  
**Priority:** high

**R-THREE-047 | Finite convexity**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-011 [checked] Exact tensor through 30 uses all 0<p<1, four fixed p through 80. Extended by FOUR-020. SAMcalc brackets at three probabilities, six sizes. FOUR-010. Differentiate f^j(1−f)^(r−j) twice, cross coefficient −2j(r−j). tensor.log zero negatives through 30 and positive interior basis plus endpoint slope change force strict curvature. p=.5 at 3 gives .230138586607…, finite extension FOUR-020  
**Artifacts:** REVIEW.tsv row 47, notes L47, FOUR/REPORT.md L436–445 + RESULTS_INDEX.md L64. tensor.py, tensor.log, convex.py, convex.log, pulse.py, pulse.log find_root.  
**Priority:** high

**R-THREE-048 | Odd subset median**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-012 [checked] Optimal miss equals L^r E[H_N R_N]. Tilted order count is the median of a uniform odd subset minus one. FOUR-010. Conditional odd subset odds A give weights A^(2j) after common A removed. Median at k+1 leaves j on either side. Gap beta-binomial variance with total n+1−l and parameter sum l+1 yields stated variance. A=0 uniform single selection  
**Artifacts:** REVIEW.tsv row 48, notes L48, FOUR/REPORT.md L446–465 + RESULTS_INDEX.md L70. pulse_report.md FOUR-012, outbox.jsonl.  
**Priority:** high

**R-THREE-049 | Uniform conditional width**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-013 [checked] For tilted mean m=o(r), mA→∞, miss ∼ L^r(α/A)/√(1+m/(rA)). Uniform comparison (1) handles boundary regimes. FOUR-012. H comparable to min(n+1,1/A). Median peak order √l/n on typical l, convolution peak bounded by smaller peak. Log-ratio slope −4l/(n(n−l)) gives variance n/(4A). Add (r−n)/4 then divide fair center, m=o(r), mA divergent. Binomial tails times N+1 negligible, A=0 only comparison  
**Artifacts:** REVIEW.tsv row 49, notes L49, FOUR/REPORT.md L466–493 + RESULTS_INDEX.md L76. pulse_report.md FOUR-013 equations (1)–(3).  
**Priority:** highest

**R-THREE-050 | Two length transitions**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-014 [checked] δ=1−p→0. For δ√r→λ positive finite optimal √r h solves a(2a+λ)=4 in limit. If δ√r→∞ and rδ³→K finite optimal rδh solves s²+(K/2−4)s−K=0 in limit; K infinite gives 2. Initial peer approximations superseded by α/A and m∼rδ/2. FOUR-013. α/A→1+λ/(2a) first scale and m∼rδ/2 second. Log derivatives λ/4−λ/(a(2a+λ)) and 1/4−1/(2s)−1/(2s+K) each cross once. Comparison diverges at escaping scales. K=0 gives 4, infinite gives 2  
**Artifacts:** REVIEW.tsv row 50, notes L50, FOUR/REPORT.md L494–525 + RESULTS_INDEX.md L82. pulse_report.md FOUR-014, outbox.jsonl; FOUR-020 diagnostics.  
**Priority:** highest

**R-THREE-051 | Very weak defect regime**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-015 [checked] For δ√r→0 through positive values optimal √r h→√2. Relative correction λ_r/√2. Tilt variance identity and conditional coupling. FOUR-012/013. vU²−vU′=2αβv²U² bounds excess variance after dividing by α^n. Coupled displacement cost O((1−A)m/r)=O(δ)=o(λ_r). N=1 protects bounded small m. Minimize a/4+1/(2a) at √2 for strictly positive δ  
**Artifacts:** REVIEW.tsv row 51, notes L51, FOUR/REPORT.md L526–553 + RESULTS_INDEX.md L88. pulse_report.md FOUR-015 equation (4).  
**Priority:** high

**R-THREE-052 | Hidden affinity moments**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-016 [checked] Common law, stable phases and scalar type misses from DRX-000095 §§4–6. Full panel through R equals moments Σd^l q^m, d=q²(1−A²), l≥1,2l+m≤R. Riccati signs and interval expansion. DRX-095 §§4–6. Common normalized q, stable phases. Riccati derivative convolution has positive coefficients after extracting (−q)^m. Lowest z degree l gives triangular inversion at fixed length. Transparent factors only retain total mass. Repeated q collapse at l=1, higher powers separate multisets  
**Artifacts:** REVIEW.tsv row 52, notes L52, FOUR/REPORT.md L19–50 + RESULTS_INDEX.md L94. hidden.md FOUR-016, tomography.py constants and direct.  
**Priority:** highest

**R-THREE-053 | Sharp inverse continuity**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-025 [checked] FOUR-016–019. Known law maximum multiplicity n gives optimal defect exponent 1/n and affinity exponent 1/(2n). Blind full panel with e_(s−1)(d)≥η>0 gives 1/s for pairs by extracting pure powers via e_(s+1)=0. Affinities require positive lower bound on q. Cubic gap 144h³/5. FOUR-016–019. e_(s+1) coefficient linear in T_m since remaining t degree zero. m≥2 leaves cost ≤2s. Divisor bounded by η condition and compactness. Root disks preserve component counts. Cubic sets both sum 9 and square sum 41 but product 0 vs 12. Affinity square root requires q lower bound  
**Artifacts:** REVIEW.tsv row 53, notes L53, FOUR/REPORT.md L154–167 + RESULTS_INDEX.md L148. hidden.md FOUR-025, stability.py, stability.log (eight devices, six cubic scales), stability_first.log (irrelevant high powers filtered).  
**Priority:** highest

**R-THREE-054 | Sharp adaptive count for three**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-026 [checked] FOUR-024. For 6≤R≤20 exactly six deterministic adaptive scalar type readings in the worst case. A common adversary for the first four queries retains a circle or two intersecting answer intervals. 161700 independent triples and 3876 nonzero Taylor determinants. FOUR-024. Same four answers permit rotated positive Gram family modulo cyclic thirds or two arcs when all one-zero. Hermite columns span since values and slopes at distinct nodes fix cubic. Both arc curvatures have same sign. adaptive.log counts C(100,3), C(19,4). Rank two upper needs only possible repeated q split, target positive pairs and transparent total  
**Artifacts:** REVIEW.tsv row 54, notes L54, FOUR/REPORT.md L168–203,152 + RESULTS_INDEX.md L154. hidden.md FOUR-024 upper bound and FOUR-026 lower bound, adaptive.py, adaptive.log.  
**Priority:** highest

**R-THREE-055 | Polynomial phase and a nonuniform optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-027 [checked] DRX-000095 FOUR F1–F2. Single display and degree d polynomial phase per label. Charge C=Σx_j v_j with binomial v_j. First collisions at 2,4,7,12 uses for d=0,1,2,3. For d=2, r=10, A=1/2 the minimum 685/2008 improves on uniform 131/384 in the winning fiber. DRX-095 F1–F2. Character integral removes unequal charges, tensor positive definite for A=.5. finite.log independently enumerates first collisions and K times integer weights constant 685. 685×384<131×2008 validates strict gain  
**Artifacts:** REVIEW.tsv row 55, notes L55, FOUR/REPORT.md L240–253 + RESULTS_INDEX.md L160. drift.md FOUR-027, drift.py, drift.log (SAMcalc _inverse).  
**Priority:** high

**R-THREE-056 | Two contributions to the drift cost**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-028 [checked] FOUR-027, fixed d≥1, k=d+1. Minimum miss asymptotic to 2^(−r)/P* for bounded rA. Add L^r(1−ρ²)^(−k/2) for rA→∞. Transition rA=d(d+1)log(r)/2+(k/2)log log r+O(1). Central fiber, lattice concentration and energy lower bound. FOUR-027 fixed d≥1. Frequency widths multiply to r^−D, deleting log² sites costs O(log²r/r) leverage. Large sums force bounded denominator by differencing and separated equal integer approximants. Single flip exits charge so Walsh mean degree r/2. Tangent supplies diagonal while discarded high test energy O(σ^k/(rσ²)) is negligible. Ratio asymptotic exp(rA)r^−D/(b_k(2πrA)^(k/2)) near transition requires addition  
**Artifacts:** REVIEW.tsv row 56, notes L56, FOUR/REPORT.md L254–322 + RESULTS_INDEX.md L166. drift.md FOUR-028, equations (5)–(6), including lattice estimates and upper and lower proofs.  
**Priority:** highest

**R-THREE-057 | Scope and open extensions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-041 [context] Convexity for r>154, explicit size threshold for the general staircase beyond degrees 1–3, and the sampling cost of coherent lengths growing with the trial budget remain open. Proposed tests require the phase access, tag availability or pilot calibration identified in each model. FOUR-020/030–034. Finite degree thresholds and fixed coherence budget. No inference to all-length convexity or growing trial lengths  
**Artifacts:** REVIEW.tsv row 57, notes L57, FOUR/REPORT.md L679–686 + RESULTS_INDEX.md L244. pulse_report.md FOUR-020, drift.md FOUR-027–032, hidden.md FOUR-034, ring.md FOUR-008.  
**Priority:** medium

**R-THREE-058 | Reproducibility check**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-042 [checked] SAMcalc 4.1.0, 52 registered experiments. Lean and seven scripted reruns matched retained outputs byte for byte. This checks repeatability of selected cases. replay.sh compares seven scripts and one Lean log. finite.py → finite.log independently compares all eight byte pairs. replay_status.txt 4.1.0 and 52 experiments  
**Artifacts:** REVIEW.tsv row 58, notes L58, FOUR/REPORT.md L679–686 + RESULTS_INDEX.md L250. reconcile.py, replay.sh, replay_status.txt and replay/{cyclic,audit,auditcubic,adaptive,tomography,twin,stability,drift}.log.  
**Priority:** medium


All entries use retained evidence. No control_outcome returned for assigned controls TWO-073, TWO-076, FOUR-007. Local checks audit.py/audit.log, bounds.py/bounds.log and finite.py/finite.log as mapped in REPORT.md.
