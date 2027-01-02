**R-FOUR-001 | ONE-01 Carry test**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, calibration. Independent uniform or fixed ternary digits plus constant offset mod 3^a give normalized overlap 1−3^(j−k) at lag 3^j for first fixed k≥j, otherwise 1. All 62 masks through a=5 at offset 5 matched. Offset cancels in autocorrelation. Carry reaches k iff all k−j intervening digits are 2, including certain failure at k=j. replay/output confirms 62.  
**Artifacts:** REVIEW.tsv L1, ONE/RESULTS_INDEX.md L505 • REPORT.md ONE-01–02, probe.py, probe.txt, engine.sha256, samcalc_v3_0.py, HANDOFFS.md and outbox.jsonl lines 1–2  
**Priority:** high

**R-FOUR-002 | ONE-02 Output scale**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** SAMcalc default convolution rounded the example at walk scale. Exact scale-k inputs lifted to 2k preserve products. No control_outcome returned locally. Scale k products have denominator dividing 3^(2k), so zero padding to 2k suffices. replay/probe.py.  
**Artifacts:** REVIEW.tsv L2, ONE/RESULTS_INDEX.md L1027 • first.py, first.log, probe.py, probe.txt, REPORT.md ONE-02, HANDOFFS.md and outbox.jsonl lines 1–2, engine.sha256, samcalc_v3_0.py  
**Priority:** medium

**R-FOUR-003 | ONE-03 Entropy count**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. On 3^a sites with a fixed offset and independent ternary digits each fixed or uniform, with r working digits, entropy is r log 3. Native intervals for r=2,3. Injective base-three encoding gives 3^r masses 3^−r including singleton at r=0. replay/FAULT.json and FULL.json.  
**Artifacts:** REVIEW.tsv L3, ONE/RESULTS_INDEX.md L1033 • REPORT.md ONE-03, probe.py, ONE_SHIFT_FAULT FAULT.json FAULT.submitted.json FAULT.return, ONE_SHIFT_FULL FULL.json FULL.submitted.json FULL.return, HANDOFFS.md and outbox.jsonl lines 1–2, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**R-FOUR-004 | ONE-04 Invalid mass**  
**Status:** Control / Failed-as-declared (parent), context (review)  
**Summary & key equation(s):** SLC rejected nonunit total probability. control_outcome FAILED_AS_DECLARED. replay/BAD.json changes zero to one. Original BAD.return and FOUR_REVIEW_BAD native_BAD.return both FAILED_AS_DECLARED.  
**Artifacts:** REVIEW.tsv L4, ONE/RESULTS_INDEX.md L1159 • REPORT.md ONE-04, probe.py, ONE_SHIFT_BAD BAD.json BAD.submitted.json BAD.return, HANDOFFS.md and outbox.jsonl lines 1–2, samcalc_v3_0.py, engine.sha256  
**Priority:** low

**R-FOUR-005 | ONE-05 Bias recovery**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. With common unordered conditional probabilities per depth, pair and triple collision ratios u,v give the roots of t³−t²+et−(v−u+e)/3 with e=(1−u)/2. Factoring parent mass^r from child sums cancels denominator. v=u−e+3f by summing cubic on roots, valid with zero roots.  
**Artifacts:** REVIEW.tsv L5, ONE/RESULTS_INDEX.md L511 • REPORT.md ONE-05, tree.py, tree.txt, HANDOFFS.md and outbox.jsonl lines 3, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-006 | ONE-06 Six suffice**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. For any finite ternary tree law, nested equality probabilities of six iid copies decide product structure up to node permutations by vanishing quadratic and cubic power-sum residuals at each depth. Two r-blocks sharing parent estimate s², s m^r and m^2r by dropping block constraints. Squared residual zero forces ONE-05 on every nonempty node.  
**Artifacts:** REVIEW.tsv L6, ONE/RESULTS_INDEX.md L517 • REPORT.md ONE-06, tree.py, tree.txt, HANDOFFS.md and outbox.jsonl lines 3, 4–5, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-007 | ONE-07 Sharp five-reading obstruction**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, probability. At depth ≥2, all nested equality laws through five iid draws can coincide for a homogeneous and heterogeneous tree. Equal parent weights and matched mean product with common quadratic sum suffice in the example. Products 168+408=2×288 with fixed sum and squares. Two product factors need degree six even across distinct parents, so uniform injection averages away variation below six.  
**Artifacts:** REVIEW.tsv L7, ONE/RESULTS_INDEX.md L523 • REPORT.md ONE-07, tree.py, tree.txt, HANDOFFS.md and outbox.jsonl lines 3, 4–5, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-008 | ONE-08 Population checks**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. Nine shifts unchanged for varying example, uniform substitution fails both tests, single leaf passes both. Local controls, no control_outcome returned. Symmetric sums agree through degree five then differ. Rotation permutes residue classes. Uniform replacement changes both moments and singleton has no competing parent. replay/tree.log.  
**Artifacts:** REVIEW.tsv L8, ONE/RESULTS_INDEX.md L1039 • REPORT.md ONE-08, tree.py, tree.txt, HANDOFFS.md and outbox.jsonl lines 4–5, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**R-FOUR-009 | ONE-09 Twice the branching number**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, probability. For any b≥2 and depth ≥2, 2b is the minimum worst-case order of iid nested equality laws deciding independence up to local relabeling. Perturbing only the constant coefficient by ±2^(−b−1) gives a matching obstruction. Shifted root brackets checked for b=2–12. Half-integer endpoint modulus ≥2^−b preserves b sign changes. ONE-07 extends by weight b, ONE-06 by Newton through b. replay/radix.log includes binary.  
**Artifacts:** REVIEW.tsv L9, ONE/RESULTS_INDEX.md L133 • REPORT.md ONE-09, radix.py, radix.txt, HANDOFFS.md and outbox.jsonl lines 4–5, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**R-FOUR-010 | ONE-10 Sharp raw sample rate**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. For M equiprobable parents, fixed b≥2, iid draws, fixed variance gap 0<δ≤(b·2^(−b−1)/(b(b+1)/2)^b)²/2 in at least one conditional power sum of orders 2…b, testing common unordered vectors at error 1/3 costs Θ(M^(1−1/(2b))). ONE-09 random signs give variance γ²(1−mean(sign)²), promise failure ≤2/M. Collision union bound n^(2b)/M^(2b−1). Poisson occupancy at this scale gives arbitrarily many uniform distinct eligible parents by increasing constant, negative sampling covariance bounds both moment errors by Chebyshev.  
**Artifacts:** REVIEW.tsv L10, ONE/RESULTS_INDEX.md L529 • REPORT.md ONE-09–10, HANDOFFS.md and outbox.jsonl lines 6  
**Priority:** high

**R-FOUR-011 | ONE-30 Three-site storage change**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. On 3q sites q=3^j≥3 one centered triple per unit up to sign then inert vs complete top jump gives scales q,q−1. Only sites 0,q,2q change, by (−2,1,1)/3^q for raw and (6,−3,−3)/9^q for differences. Exact examples q=3…243 powers of three. Primitive product squared 27/3=9. Odd q/3 representatives above q give negative sign. Primitive character sum m[0]−q[q divides x] times −3/m or 9/m yields both tables.  
**Artifacts:** REVIEW.tsv L11, ONE/RESULTS_INDEX.md L625 • REPORT.md ONE-30, rare.py, rare.txt, passive.py, tree.py, HANDOFFS.md and outbox.jsonl lines 14–15, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-012 | ONE-31 Passive sampling barrier**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. With known n bounding equiprobable independent triple count and known arbitrary cyclic power-of-three size, worst-case error-1/3 current or continuation scale recovery uses 9^(n+o(n)) iid outputs or 81^(n+o(n)) iid isolated differences. Grid rounding succeeds for squared error below mesh²/4 by Markov. Repeating block R gives amplitude 3^(R−Rq), V nearly uniform from lower modes, hence χ² ≤poly(n) times amplitude² or fourth power. Tensorization yields exponents.  
**Artifacts:** REVIEW.tsv L12, ONE/RESULTS_INDEX.md L151 • REPORT.md ONE-24, ONE-30–31, rare.py, rare.txt, HANDOFFS.md and outbox.jsonl lines 14–15, passive.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**R-FOUR-013 | ONE-32 Three synchronized copies suffice**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. One uniformly random anonymous slot independently resampled across copies, all other jumps shared. Relative outputs of two copies cannot identify current scale (three-site counts 15,6,6). Three identify all split counts by template subtraction for known n. 600 local matches, no control_outcome returned. Two-copy off-diagonal counts 2×3=3×2 each direction. Three distinct outcomes isolate translated triples at known 6/27 frequency then residual doubles give split counts.  
**Artifacts:** REVIEW.tsv L13, ONE/RESULTS_INDEX.md L631 • REPORT.md ONE-32, replay.py, replay.txt, passive.py, HANDOFFS.md and outbox.jsonl lines 14–15, 16, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-FOUR-014 | ONE-33 Leakage and weight errors**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** Outside SAM. First grouping failed after 100 three-site checks. Row (0,1,3) sends six trials to a later level. Constant distinct weight two gave 24 instead of 18 and wrong triple counts. Local unexpected failures, no control_outcome returned. Corrected by ONE-32,34. Pair 0,3 alone yields six false late splits.  
**Artifacts:** REVIEW.tsv L14, ONE/RESULTS_INDEX.md L1057 • REPORT.md ONE-33, leak.py, leak.txt, rawweights.py, rawweights.txt, replay.py, counters.py, HANDOFFS.md and outbox.jsonl lines 16, passive.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** medium

**R-FOUR-015 | ONE-33B Constant weights still overcount**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** Outside SAM, three synchronized anonymous replay observations. Constant weight two for distinct observations gave 24 instead of 18 for (0,1,3), and a spurious double count of 18 for (0,1,2). ONE-34 uses split arity. No control_outcome returned. Constant weight gives 12+12 instead of 18.  
**Artifacts:** REVIEW.tsv L15, ONE/RESULTS_INDEX.md L1117 • REPORT.md ONE-33B, REPORT.md ONE-33, leak.py, leak.txt, rawweights.py, rawweights.txt, replay.py, counters.py, HANDOFFS.md and outbox.jsonl lines 16, passive.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** medium

**R-FOUR-016 | ONE-34 Signed nested counters**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. For n independent uniform triple jumps on 3^a sites with a single uniformly selected anonymous slot resampled across copies and other jumps shared, three copies with nested equality observations suffice. Sum of weights per 27 outcomes is 18 times the true active type vector. All 7,380 anchored triples through 81 sites checked. For delayed split 12 early plus 6 all gives 18, late 6−6 cancels. Immediate triple contributes 18−18 doubles and 18 triples.  
**Artifacts:** REVIEW.tsv L16, ONE/RESULTS_INDEX.md L637 • REPORT.md ONE-34, counters.py, counters.txt, replay.py, HANDOFFS.md and outbox.jsonl lines 16, passive.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-FOUR-017 | ONE-35 Quadratic anonymous replay law**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. On 3^a sites with known n independent uniform jump triples, iid trials each independently resampling a single uniformly selected anonymous slot across three copies with other jumps shared, 126n² trials suffice for all forecasts at error ≤1/3. Ω(n²) needed even for current scale with unlimited copies per trial. Second moment 126/27 times (3n/2)²/T controls simultaneous rounding. Adjacent odd/even counts near half give KL O(n^−2) per draw.  
**Artifacts:** REVIEW.tsv L17, ONE/RESULTS_INDEX.md L157 • REPORT.md ONE-34–35, counters.py, counters.txt, HANDOFFS.md and outbox.jsonl lines 16, 17, passive.py, replay.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**R-FOUR-018 | ONE-36 Named random replay**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. Uniform named slot per independent replay with two synchronized outputs and relative difference. Current or all future scales cost Θ(n log n) trials at error 1/3, via arity frequencies and unobserved slots. At first split mismatch 4/9 vs 2/3 permits union bound with logarithmic repetitions. Unseen slots leave binomial scale uncertainty with largest atom O(U^−1/2).  
**Artifacts:** REVIEW.tsv L18, ONE/RESULTS_INDEX.md L643 • REPORT.md ONE-35–36, HANDOFFS.md and outbox.jsonl lines 17  
**Priority:** high

**R-FOUR-019 | ONE-37 Deterministic programmed optimum**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. n≥1 ternary switches, full settings queried, one modular output on 3^a sites a≥1 plus fixed unknown offset. Exactly 2n+1 adaptive worst-case queries for current or all future scales. 200 local examples through 81 levels. Baseline plus two deviations per row suffices. Fewer equations leave nonzero kernel on zero path, offset alone impossible after one query.  
**Artifacts:** REVIEW.tsv L19, ONE/RESULTS_INDEX.md L649 • REPORT.md ONE-37, program.py, program.txt, passive.py, HANDOFFS.md and outbox.jsonl lines 17, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-FOUR-020 | ONE-38 Randomized programming**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. ONE-37 model, worst-case error 1/3. Depth ≥n log₃(3/√5)−log₃(3√2) from affine leaf correlation, hence Θ(n) even for current scale. Affine leaf indicator Fourier l1=1 by subgroup orthogonality. Correlation ≤3^T√2(√5/3)^n contradicts 1/3 for sublinear T.  
**Artifacts:** REVIEW.tsv L20, ONE/RESULTS_INDEX.md L655 • REPORT.md ONE-38, HANDOFFS.md and outbox.jsonl lines 17  
**Priority:** high

**R-FOUR-021 | ONE-39 Replay calibration on 6,561 sites**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM simulation. Seed 11539, n=12, T=18144 anonymous three-copy trials. All active split counts recovered. Original and substitute scales 11 initially, 20 with nine double jumps and 8 after completing missing levels. demo.txt rounding margin at least .464 on displayed counters. Six double and five triple counts imply one inert by subtraction from twelve.  
**Artifacts:** REVIEW.tsv L21, ONE/RESULTS_INDEX.md L661 • REPORT.md ONE-39, demo.py, demo.txt, sensor.json, counters.py, replay.py, passive.py, HANDOFFS.md and outbox.jsonl lines 17, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-FOUR-022 | ONE-40 Optimal erasure-resistant repair**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAMcalc independent integer triple walk, arbitrary ≤r deletions or fixed settings. Enumerate highest initially uncovered s, greedily supply one or r+1 covers per higher level according to exposed cost. Minimal additions for prescribed scale cap, including nonnegative level costs. New-only erasure variant uses protected prefixes. With top exposed each remaining active row raises A by one and clipped saving by at most one. Delete only covers there for worst case. Induction forces r+1 covers exactly when exposed cost exceeds cap, else one above stop.  
**Artifacts:** REVIEW.tsv L22, ONE/RESULTS_INDEX.md L667 • REPORT.md ONE-40, design.py, HANDOFFS.md and outbox.jsonl lines 18–19, passive.py, replay.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-FOUR-023 | ONE-41 Repair enumeration**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAMcalc. Multiset and erasure enumeration compared 2,958 instances at depths 2,3, r≤2 and size/budget limits (4,3),(3,2). Example at 27 sites needs three additions for K=6 and five for K=5 at r=1. Local enumeration, no control_outcome returned. design.txt cap six r=1. Six low doubles force costly exposure at both upper levels after middle coverage, so two middle plus one high cover.   
**Artifacts:** REVIEW.tsv L23, ONE/RESULTS_INDEX.md L673 • REPORT.md ONE-41, design.py, design.txt, replay.py, HANDOFFS.md and outbox.jsonl lines 18–19, passive.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-FOUR-024 | ONE-42 Linear repair design**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAMcalc integer triple walks on 3^a sites, given storage cap and arbitrary deletion of ≤r rows from the final bank. The highest eligible original hole dominates all lower stops. O(a) integer operations on split counts. 400 comparisons with enumerated stops and one 10^100-scale compressed case. Removing additions through highest eligible stop leaves higher coverage intact and can only lower higher exposures by ONE-40. No eligible stop forces full coverage costing a.  
**Artifacts:** REVIEW.tsv L24, ONE/RESULTS_INDEX.md L679 • REPORT.md ONE-42, direct.py, direct.txt, design.py, replay.py, HANDOFFS.md and outbox.jsonl lines 18–19, passive.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-FOUR-025 | ONE-43 Storage distribution under failures**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAMcalc triple walks with independent rational row retention. Track lower active count A and d=floor(D/3^j); add x double and y triple survivors then carry floor((d+x+2y)/3). Highest-hole decomposition gives exact probabilities with O(n²) folded states. Floor nesting floor((floor(D/q)+x+2y)/3) equals direct next carry. Only y=0 exposes, multiply by all higher coverage probabilities. Full coverage contributes a.  
**Artifacts:** REVIEW.tsv L25, ONE/RESULTS_INDEX.md L685 • REPORT.md ONE-43, reliability.py, tree.py, HANDOFFS.md and outbox.jsonl lines 18–19, 20, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-026 | ONE-44 Failure probabilities**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAMcalc. 120 local exact comparisons, no control_outcome returned. At 27 sites retention 9/10 and six low doubles, raising both higher cover counts 1 to 3 lowers P(K>6) from 0.09565938 to 0.001477937421 while maximum rises 7 to 9. At 81 levels with two doubles (2/3) and three triples (3/4) each, peak 1,600 folded states and mean 170.52951732 approximately. Exactly six doubles and one upper cover missing with other present gives .9^6×.18=.09565938. Both absent cost six. Matches reliability.txt.  
**Artifacts:** REVIEW.tsv L26, ONE/RESULTS_INDEX.md L691 • REPORT.md ONE-44, reliability.py, reliability.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 20, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-027 | ONE-45 Rare-hole moment law**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. b complete triples per level, a levels, independent fixed retention p∈(0,1), f=(1−p)^b, a,b→∞ and af→0. For all fixed r>0, E|K/a−1|^r ~ (pb)^r af/(r+1). Uniformity probability tending to one permits diverging relative mean. Highest hole j leaves independent Bin(jb,p) lower count. Divide excess by ab, bounded error O(1/a+1/b) plus binomial fluctuation O((ab)^−1/2) in L1. Uniform continuity on bounded range gives integral 1/(r+1).  
**Artifacts:** REVIEW.tsv L27, ONE/RESULTS_INDEX.md L697 • REPORT.md ONE-45, HANDOFFS.md and outbox.jsonl lines 20  
**Priority:** high

**R-FOUR-028 | ONE-46 Finite mean bounds**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. In ONE-45 at finite a,b, H=1−(1−f)^a, expected highest hole index including zero for full coverage is a−H/f. At a=65536,p=1/2,b=20 expected excess fraction is between 0.27546 and 0.27548. Sum tails 1−(1−f)^(a−i) for i=1..a−1 gives a−H/f. Subtract clipped saving between zero and b/2 only on hole events.  
**Artifacts:** REVIEW.tsv L28, ONE/RESULTS_INDEX.md L703 • REPORT.md ONE-46, holes.py, holes.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 20, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-029 | ONE-47 Carry-only exact mean**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAMcalc, complete banks of size ≤L with common independent retention p. Track mean plus O(L) carry distribution using binomial convolution. Three full-law checks at p=1/2 match. Covered top adds one to prefix mean. Empty top uses unconditional lower mean count minus carry saving as independent. Carry bounded by L via (L+2L)/3.  
**Artifacts:** REVIEW.tsv L29, ONE/RESULTS_INDEX.md L709 • REPORT.md ONE-47, taper.py, taper.txt, reliability.py, tree.py, HANDOFFS.md and outbox.jsonl lines 20, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-030 | ONE-48 Asymptotically optimal bank allocation**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. At a→∞, fixed retention p∈(0,1), independent complete banks, uniformity floor η∈(0,1) fixed, budget aB with B=log(a log a)/c+O(1), r=1−p, c=−log r. Minimum mean relative excess is (p/c)a log(a)r^L(1+z²/r)/2+o(1), L=ceil(B+r/p), z=p(L−B). Uniform floor bounds sum r^b by −log η. Jensen forces prefix cost j log(j/C)/c. Removing last √j levels makes savings negligible. On high range weighted failures bounded by mean excess imply tail failure o(1). Marginal equality x(1−r)r^b=λ gives staircase, integrating x on successive bands gives r^L(1+z²/r)/2. Clamp at 1/log a costs O(1/log a) budget and total failures O(loglog a/log a).  
**Artifacts:** REVIEW.tsv L30, ONE/RESULTS_INDEX.md L715 • REPORT.md ONE-48, HANDOFFS.md and outbox.jsonl lines 21  
**Priority:** high

**R-FOUR-031 | ONE-49 Finite weighted layouts**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. Equal independent p=1/2. Exact greedy weighted failure minimization lowers mean excess at cost of lower uniformity in four cases, e.g. 1,024 levels and mean 13, 0.3292 to 0.2374 and 0.8825 to 0.8440 respectively. Each extra switch halves remaining weighted penalty. Merge decreasing marginal lists. Equal allocation maximizes coverage by concavity of log(1−r^b), so taper can lose coverage.  
**Artifacts:** REVIEW.tsv L31, ONE/RESULTS_INDEX.md L721 • REPORT.md ONE-49, taper.py, taper.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 21, reliability.py, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-032 | ONE-50 Stochastic sorting principle**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. For complete banks of fixed sizes and any exchangeable individual survival law, sorting installed counts upward minimizes every scale exceedance probability among permutations and preserves uniformity probability. Only one empty adjacent bank matters when upper prefix covered. Moving survivors upward lowers exposed cost by clipped floor comparison at u=1 then monotonicity. Binomial ratio C(X,u)/C(Y,u) increases with u.  
**Artifacts:** REVIEW.tsv L32, ONE/RESULTS_INDEX.md L727 • REPORT.md ONE-50, sortedbanks.py, sortedbanks.txt, HANDOFFS.md and outbox.jsonl lines 21, reliability.py, samcalc_v3_0.py, taper.py, tree.py, engine.sha256  
**Priority:** high

**R-FOUR-033 | ONE-51 Exact finite frontiers**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. 7,680 adjacent inversions checked, local comparison with no control_outcome returned. At independent retention 1/2 and uniformity floor 1/2, 199 and 919 partitions give minimum means 11996479/2097152 for 24 switches over six levels and 35358050037/4294967296 for 32 over eight. replay/extra.py and extra.log independently enumerate 199 and 919 sorted layouts using carry-only mean. Both minima and optimizers match. 5×6×4⁴=7680 strict adjacent inversions.  
**Artifacts:** REVIEW.tsv L33, ONE/RESULTS_INDEX.md L733 • REPORT.md ONE-51, sortedbanks.py, sortedbanks.txt, taper.py, tree.py, HANDOFFS.md and outbox.jsonl lines 21, reliability.py, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-034 | ONE-52 One-scalar uniformity test**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. m=3^a, n≥a independent uniform triples, c=3^(n−a), B>c integer. The jump polynomial at B equals c times the repunit mod B^m−1 iff the walk is uniform. Known mass detects any overflow. Three size groups of 21, 1035, 16215 cases matched direct counts. Carry reduces total by B−1, so positive canonical digits c repeated already exhaust mass. B=c+1 gives all maximal digits and requires positive representative even for residue zero.  
**Artifacts:** REVIEW.tsv L34, ONE/RESULTS_INDEX.md L163 • REPORT.md ONE-52, scalar.py, scalar.txt, tree.py, GUIDE.md, HANDOFFS.md and outbox.jsonl lines 22, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**R-FOUR-035 | ONE-53 Singleton carry fibers**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. Nonnegative integer histograms, fixed positive total T, m≥3, radix B≥2. With reduced digits y and k=(T−sum y)/(B−1), uniqueness iff k=0, or k=1 with one occupied site, or k=2 with a single unit. Minimal universal uniform-count base c+1. Checked T≤13,m=3…6,B=2…4. Reverse moves forced twice from singleton unit then two sites. With two singletons m≥3 permits moving away from other site, preserving branching until final move. At B≤c carry and undo elsewhere.  
**Artifacts:** REVIEW.tsv L35, ONE/RESULTS_INDEX.md L739 • REPORT.md ONE-53, fibers.py, fibers.txt, HANDOFFS.md and outbox.jsonl lines 22  
**Priority:** high

**R-FOUR-036 | ONE-54 Partial cyclic reconstruction**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. Fixed nonnegative mass, radix B≥2, consecutive fixed block with r free consecutive bins. Feasibility via least allowed representative's minimal coin count and congruence. Lexicographic maximum by binary search. 891+5728+6175 local checks and one T=10^100 example. Greedy lower digits minimize coins. Adding modulus raises quotient ≥B−1 and loses ≤1 digit sum, nondecreasing even for B=2. r=1 reduces to S=L.  
**Artifacts:** REVIEW.tsv L36, ONE/RESULTS_INDEX.md L745 • REPORT.md ONE-54, partial.py, partial.txt, fibers.py, tree.py, HANDOFFS.md and outbox.jsonl lines 23, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-037 | ONE-55 Count every cyclic fiber**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAMcalc composition. At integer base B≥2, m bins with specified nonempty allowed support, nonnegative integer total T. Binary subset carries use O(m² log(T+2)) circulant products at length R=(B^m−1)/(B−1), excluding kernel setup. Checked totals through 12 in three cases. At m=5,B=2,T=10^100, sizes span four. Each histogram has unique bit subsets. Sum over subset sizes with binary carry to T and cyclic convolution of weighted residues. Missing bins never selected.  
**Artifacts:** REVIEW.tsv L37, ONE/RESULTS_INDEX.md L751 • REPORT.md ONE-55, ambiguity.py, ambiguity.txt, tree.py, fibers.py, HANDOFFS.md and outbox.jsonl lines 23, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-038 | ONE-56 Prime and composite discrepancy**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. Fixed m≥2 full support, radix B≥2, least prime divisor p of m. Vector of residue counts minus mean is quasipolynomial in T of degree m/p−1 and period dividing R. For prime m it repeats every R and vanishes on classes −1,…,−m+1, exactly these when R prime. Character order e gives period g|m via w_(i+j)=w_i+B^i w_j. Nontrivial g≥p gives poles ≤m/p, attained for e=w_p. Nonzero leading Fourier coefficient survives on some residue class by independence of distinct phases.  
**Artifacts:** REVIEW.tsv L38, ONE/RESULTS_INDEX.md L169 • REPORT.md ONE-56, periods.py, periods.txt, HANDOFFS.md and outbox.jsonl lines 24  
**Priority:** highest

**R-FOUR-039 | ONE-57 Information exponents**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. Uniform prior on nonnegative m-bin histograms of total T with m≥2 fixed, p its least prime divisor, fixed radix B≥2, cyclic reading restricted to mass-compatible residues. KL deficit from uniform residues O(T^(−2(m−m/p))) with matching order on some subsequence. For m=3^a≥9 this holds as Θ for all sufficiently large T by chord dominance. Taylor remainder bounded by reciprocal 1±max relative discrepancy. For m≥9 ternary, (B+1)π/w3<π/2 so squared chord dominance persists for powers m/3, precluding leading cancellation.  
**Artifacts:** REVIEW.tsv L39, ONE/RESULTS_INDEX.md L757 • REPORT.md ONE-57, tiny.py, tiny.txt, HANDOFFS.md and outbox.jsonl lines 24, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-040 | ONE-58 Period census and converse**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** Outside SAM. In 16 (m,B) cases through 2R, first-period uniformity only at indicated totals for prime m and absent in sampled composite cases. General converse for prime m with composite R open here. Period census linked to ONE-56.  
**Artifacts:** REVIEW.tsv L40, ONE/RESULTS_INDEX.md L1063 • REPORT.md ONE-58, periods.py, periods.txt, HANDOFFS.md and outbox.jsonl lines 24  
**Priority:** medium

**R-FOUR-041 | ONE-86 Minimum panel decoder**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. ONE-84 twelve-channel frame, at most two unknown bad readings. Five preselected invertible five-row systems guarantee a clean solve and re-encoding identifies the word. No four five-row panels suffice for that guarantee. independent.log covers 66 pairs. Four complements force eight double memberships by 28 incidences. Intersecting edges form star or triangle, violating capacity seven or fourth size.  
**Artifacts:** REVIEW.tsv L41, ONE/RESULTS_INDEX.md L877 • REPORT.md ONE-86, instrument.py, instrument.txt, frames.py, tree.py, HANDOFFS.md and outbox.jsonl lines 36–37, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-042 | ONE-87 Fault replay and native solve**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM. All 66 pairs (+10^100,−1) on the supplied 15-symbol word corrected. Three-fault midpoint ambiguous and locally rejected, no control_outcome returned. Native clean first panel solved with zero residual. instrument.txt first-clean frequencies match independent.py. Six discrepancies split 3+3 imply no radius-two candidate by triangle inequality.  
**Artifacts:** REVIEW.tsv L42, ONE/RESULTS_INDEX.md L883 • REPORT.md ONE-87, instrument.py, instrument.txt, measure.py, ONE_RECOVER panel.json panel.submitted.json panel.return, HANDOFFS.md and outbox.jsonl lines 36–37, frames.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-FOUR-043 | ONE-88 Self calibration with two faults**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. Twelve fixed sign readings of four primitive nonnegative integer lanes with shared positive gain and arbitrary shared offset recover word and calibration under two errors. At most one word per positive ray. Local scale collision at X and 2X, no control_outcome returned. Clean panel identifies gained vector. Primitive integer coordinates have unique positive ray representative by Bézout, zero excluded.  
**Artifacts:** REVIEW.tsv L43, ONE/RESULTS_INDEX.md L889 • REPORT.md ONE-88, calibrate.py, calibrate.txt, instrument.py, frames.py, tree.py, HANDOFFS.md and outbox.jsonl lines 38, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-044 | ONE-89 Value of primitive selection**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM sieve composition. On [0,Q−1]^4 integer lanes, simultaneous fault-tolerant word and calibration capacity in ONE-88 is Q^4/ζ(4)+O(Q³). Direct enumeration checks five sizes. Inclusion-exclusion over gcd removes origin at every divisor. Floor errors sum O(R³∑d^−3), omitted tail O(R).  
**Artifacts:** REVIEW.tsv L44, ONE/RESULTS_INDEX.md L895 • REPORT.md ONE-89, calibrate.py, calibrate.txt, instrument.py, frames.py, tree.py, HANDOFFS.md and outbox.jsonl lines 38, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-045 | ONE-90 Two fixed shifts restore the full alphabet**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. For integer Q≥2 on [0,Q−1]^4, shared positive gain and shared offset, two faults among twelve ONE-88 rows, shifts (1/Q,1,0,0) allow full recovery. Smaller positive integer denominators collide in this family. Local controls returned no control_outcome. Reduced numerator times cancelled factor is 1 mod Q. Factor ≤Q coprime Q hence unique. Smaller denominator d permits (0,0) and (1,d) with ratio d+1.  
**Artifacts:** REVIEW.tsv L45, ONE/RESULTS_INDEX.md L901 • REPORT.md ONE-90, bias.py, bias.txt, calibrate.py, instrument.py, frames.py, tree.py, HANDOFFS.md and outbox.jsonl lines 38, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-046 | ONE-91 Fraction repair and full recovery checks**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** SAM composition. Python integer slash produced a float in a direct test. Explicit Fraction recovered every first pair for 2≤Q≤81 and four words each at k=1,100 across 66 fault pairs with specified rational inputs. No control_outcome returned. Exact Fraction required.  
**Artifacts:** REVIEW.tsv L46, ONE/RESULTS_INDEX.md L1093 • REPORT.md ONE-91, floatbias.py, floatbias.log, bias.py, bias.txt, calibrate.py, instrument.py, frames.py, tree.py, HANDOFFS.md and outbox.jsonl lines 38, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**R-FOUR-047 | ONE-91A The gain became a float**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** Python implementation. Integer division with slash in the exact gain test produced a float without a denominator property. Explicit Fraction restored the direct test in ONE-91. No control_outcome returned. Float slash linked to ONE-91.  
**Artifacts:** REVIEW.tsv L47, ONE/RESULTS_INDEX.md L1177 • REPORT.md ONE-91A, REPORT.md ONE-91, floatbias.py, floatbias.log, bias.py, bias.txt, calibrate.py, instrument.py, frames.py, tree.py, HANDOFFS.md and outbox.jsonl lines 38, samcalc_v3_0.py, engine.sha256  
**Priority:** low

**R-FOUR-048 | ONE-92 Exact minimax stability rule**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, estimation. For N fixed sign rows with arbitrary shared offset, four real lanes, at most f≤N/2 arbitrary faults and otherwise errors ≤e with e>0, optimal worst lane sup error is eK where K is maximum lane size under unit residual on N−2f rows (possibly infinite). Feasible pair shares N−2f rows hence lane diameter ≤2eK. Coordinate midranges attain half. Conversely ±ev with common zero readings and complementary f exceptional rows realizes diameter, including divergent sequence.  
**Artifacts:** REVIEW.tsv L48, ONE/RESULTS_INDEX.md L199 • REPORT.md ONE-92, HANDOFFS.md and outbox.jsonl lines 39  
**Priority:** highest

**R-FOUR-049 | ONE-93 A less redundant frame improves accuracy**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. ONE-92 with N=12, f=2, changing one duplicate all-plus to all-minus reduces K from 2 to 3/2 while distance decreases 6 to 5. For ≥9 common rows both bounds are one. replay/extra.log all 495 four-row deletions leave basis in both designs. Enumerating all independent five-row saturations gives 2 and 3/2 at eight, one at nine. Hyperplane check by parent improved.txt.  
**Artifacts:** REVIEW.tsv L49, ONE/RESULTS_INDEX.md L907 • REPORT.md ONE-93, stability.py, stability.txt, improved.py, improved.txt, instrument.py, frames.py, robust.py, tree.py, HANDOFFS.md and outbox.jsonl lines 39, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-050 | ONE-94 Sharp 12 and 13 reading limits**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, finite enumeration. For four real lanes observed by sign rows with an unknown shared additive offset, bounded good errors and up to two arbitrary faults, every 12-row design has K≥3/2 via predictor discrepancy. Any 13 distinct sign settings achieve optimal K=1 via disjoint pairs. Necessary test survivors start at 13 among N=10 through 16. replay/depth.log and depth.py prune only unreachable discrepancy. Eight matches imply |3r−P|≤2. Thirteen distinct vertices lose at most seven of eight disjoint pairs per lane including faults.  
**Artifacts:** REVIEW.tsv L50, ONE/RESULTS_INDEX.md L913 • REPORT.md ONE-94, depth.py, depth.txt, frames.py, HANDOFFS.md and outbox.jsonl lines 39  
**Priority:** high

**R-FOUR-051 | ONE-95 Majority lower bound failure**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** Outside SAM, finite search. Majority predictors failed to force K≥2 for 12 readings and two faults. Small odd-sum witness scan gave eight and seven matches on first two survivors, leading to ONE-93. No control_outcome returned. Majority failure motivates richer predictor in ONE-94.  
**Artifacts:** REVIEW.tsv L51, ONE/RESULTS_INDEX.md L1099 • REPORT.md ONE-95, majority.py, majority.txt, best.py, best.txt, frames.py, improved.py, improved.txt, HANDOFFS.md and outbox.jsonl lines 39, instrument.py, robust.py, samcalc_v3_0.py, stability.py, tree.py, engine.sha256  
**Priority:** medium

**R-FOUR-052 | ONE-96 Two resolution scales**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, noisy sensing. Four nonzero-as-a-vector integer lanes in [0,R], unknown gain ≥1 and shared offset, either twelve-row frame, two arbitrary faults and otherwise tolerance e>0. Message capacity Θ(min(R⁴,(1+R/e)³)), loss from primitive count O(e³R⁵), zero for 4KeR<1. Cross minors divisible by d have O((δq/d)^3) nonzero choices each lifting ≤(d+1)^3. Random priority selects ≥V²/(V+2E), matching outer-face packing.  
**Artifacts:** REVIEW.tsv L52, ONE/RESULTS_INDEX.md L919 • REPORT.md ONE-92–96, HANDOFFS.md and outbox.jsonl lines 40  
**Priority:** high

**R-FOUR-053 | ONE-97 Matching disjoint conflict bound**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, integer geometry. ONE-96 loss Ω(e³R⁵) for 3/R≤e≤cR^(−1/3), sufficiently small absolute c, large R, even all signs and zero arbitrary faults. Perpendicular-vector exclusion prevents repeated endpoints. Repeated endpoint forces u×u′ divisible by anchor, quotient bounded by H. Excluded perpendicular shell costs O(hL²), sum O(L²H²) small for small c. Primitive parallel triples equal.  
**Artifacts:** REVIEW.tsv L53, ONE/RESULTS_INDEX.md L925 • REPORT.md ONE-97, near.py, near.txt, tree.py, calibrate.py, instrument.py, frames.py, HANDOFFS.md and outbox.jsonl lines 40, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-054 | ONE-98 Disjoint conflict counts**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM sieve composition. ONE-97 counts verified by construction through four specified cases up to R=64. At R=10^6 and e=0.0021 exact product count 10843259931927079580 by Möbius sums. independent.log lines 5–11. Raw Möbius products 10235 and 27693 require H=1 perpendicular exclusion, giving 3204 and 12852. H=0 million case agrees.  
**Artifacts:** REVIEW.tsv L54, ONE/RESULTS_INDEX.md L931 • REPORT.md ONE-98, near.py, near.txt, tree.py, calibrate.py, instrument.py, frames.py, HANDOFFS.md and outbox.jsonl lines 40, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-055 | ONE-99 Full alphabet at optimal noise order**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. Four lanes 0..Q−1 with Q≥2, adjustments in [0,1], shared gain ≥1 and offset, 13 distinct sign rows, two arbitrary faults. Nested dyadic slopes recover every word with tolerance 1/(9m) for odd m³≥Q. Optimal order Q^(−1/3) at minimal m. Grid doubling preserves residue, 4em/(1−e)<1/2 for m≥3 makes rounding unique. Outer-face dimension three bounds alphabet by O((Q/e)^3).  
**Artifacts:** REVIEW.tsv L55, ONE/RESULTS_INDEX.md L937 • REPORT.md ONE-99, nested.py, nested.txt, tree.py, frames.py, calibrate.py, instrument.py, HANDOFFS.md and outbox.jsonl lines 41, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-056 | ONE-100 Rounding before amplification**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. Nested decoder passed all specified 78-pair cases through 400 symbols. Early rounding to 1/(9m) grid breaks at Q=g=81 with (0,0,0,6) decoded as (0,0,0,2). Local control, no control_outcome returned. Cap T+e at Q before dyadic ceiling. mS′=9×128 and 24/567 give rounded numerator 49, inverse of 128 mod 9 gives digit 2. Exact grid bound ONE-99 applies across fault pairs.  
**Artifacts:** REVIEW.tsv L56, ONE/RESULTS_INDEX.md L943 • REPORT.md ONE-100, nested.py, nested.txt, rounded.py, rounded.txt, amplification.py, amplification.txt, tree.py, frames.py, calibrate.py, instrument.py, HANDOFFS.md and outbox.jsonl lines 41, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-057 | ONE-101 Finite-grid full alphabet**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. For four integer lanes 0…Q−1, shifts in [0,1], shared gain ≥1 and offset, 13 distinct sign rows, two faults and other errors ≤e, a greedy lookup table uses grid 1/D, D=4m, e=1/(10D). For e of order Q^(−1/3), axis messages require D=Ω(Q^(2/9)). Each lower layer forbids one option by interval length m and cell separation. m³≥Q suffices. Axis block length floor(eQ/8) forces distinct small triples by gain matching.  
**Artifacts:** REVIEW.tsv L57, ONE/RESULTS_INDEX.md L949 • REPORT.md ONE-101, lattice.py, lattice.txt, nested.py, tree.py, frames.py, calibrate.py, instrument.py, HANDOFFS.md and outbox.jsonl lines 41, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-058 | ONE-102 Residual filter repair**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** SAM composition. Fixed candidate windows failed uniqueness at Q=8. Shared residual test passed all words Q=3,8 at alternating lane errors and 78 pairs on axis word Q=3,8,12,20. No control_outcome returned locally. Measured T suppresses false small P.  
**Artifacts:** REVIEW.tsv L58, ONE/RESULTS_INDEX.md L1105 • REPORT.md ONE-102, broadmatch.py, broadmatch.log, lattice.py, lattice.txt, nested.py, tree.py, frames.py, calibrate.py, instrument.py, HANDOFFS.md and outbox.jsonl lines 41, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**R-FOUR-059 | ONE-102A Fixed windows admit competing slopes**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** Outside SAM, adjusted four-lane lookup at Q=8. The fixed quarter-unit candidate window failed uniqueness. ONE-102 uses the measured common residual. No control_outcome returned. Window error grows as T/P.  
**Artifacts:** REVIEW.tsv L59, ONE/RESULTS_INDEX.md L1135 • REPORT.md ONE-102A, REPORT.md ONE-102, broadmatch.py, broadmatch.log, lattice.py, lattice.txt, nested.py, tree.py, frames.py, calibrate.py, instrument.py, HANDOFFS.md and outbox.jsonl lines 41, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**R-FOUR-060 | ONE-103 Sharp grid order**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, combinatorial selection. For four integer lanes 0…Q−1, shared gain ≥1 and offset, 13 distinct sign rows, two arbitrary faults and other readings with absolute error at most c Q^(−1/3) for sufficiently small fixed c>0 and grid adjustments in [0,1], D of order Q^(2/9) is necessary and sufficient as Q grows. Rational drift near denominator b yields hit fraction O(1/m+min(1,s/(mt))/b). Cubing and summing centers costs ∑b^−2. After pruning L≈B/2, 4dp≤8B/(50L)<1 suffices by conditional union bound. ONE-101 axis matches.  
**Artifacts:** REVIEW.tsv L60, ONE/RESULTS_INDEX.md L205 • REPORT.md ONE-103, HANDOFFS.md and outbox.jsonl lines 42–43  
**Priority:** highest

**R-FOUR-061 | ONE-122 Rational hidden pairs and integer circles**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** Outside SAM, exact equivalence. Rational ternary trees first differing at nine correspond to two different product triples on one centered integer norm with equal sums and square sums. No reflected match to 100000, no general match to 10^8 across 668976772 tested triples. Unbounded existence open. No control_outcome returned. Integer-circle direction retained.  
**Artifacts:** REVIEW.tsv L61, ONE/RESULTS_INDEX.md L961 • REPORT.md ONE-122, circles.py, circles.txt, rational.cpp, rational.txt, HANDOFFS.md and outbox.jsonl lines 44–46  
**Priority:** high

**R-FOUR-062 | ONE-123 One randomized probability for the whole tree**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. For N leaves, fixed branching and known common denominator D, product codes use O(N² log(D+1)) bits and recover an unlabeled tree from the exact probability of one N-draw randomized event. Initial reversed digit order broke next assertion, no control_outcome returned. Every elementary coefficient ≤(1+M)^b−1, so base K digits decode product first. Recursive child factorization unique up to permutations. Automatic acceptance gives (K+C)/(K+M).  
**Artifacts:** REVIEW.tsv L62, ONE/RESULTS_INDEX.md L421 • REPORT.md ONE-123, reversed_tree.py, reversed_tree.log, scalar_tree.py, scalar_tree.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 44–46, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-063 | ONE-123A The lowest digit is the product**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** SAM composition. Reversing the order of elementary coefficients in the tree decoder failed the leading-digit assertion at the next level. The product belongs in the lowest place as in ONE-123. No control_outcome returned. Reverse order repaired by reading constant term first.  
**Artifacts:** REVIEW.tsv L63, ONE/RESULTS_INDEX.md L1183 • REPORT.md ONE-123A, REPORT.md ONE-123, reversed_tree.py, reversed_tree.log, scalar_tree.py, scalar_tree.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 44–46, samcalc_v3_0.py, engine.sha256  
**Priority:** low

**R-FOUR-064 | ONE-124 A decay spectrum of subtrees**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. For ONE-123 on a supplied finite child grid and branching b, synthesize 2b moments from integer code digits by LinearRecurrence, then recover_decays returns distinct child codes and multiplicities. Tested on two D=11 inputs including repeated empty parents. Two b-atomic candidates differ on ≤2b shifted grid points. First 2b moments invert Vandermonde, positive shift avoids zero-mode loss.  
**Artifacts:** REVIEW.tsv L64, ONE/RESULTS_INDEX.md L967 • REPORT.md ONE-124, scalar_tree.py, scalar_tree.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 44–46, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-065 | ONE-125 Four draws on the elevenths grid**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM-adjacent independent enumeration. Nonnegative nine leaf counts totaling 11 on a ternary tree give 416 unlabeled sources. Laws on 2,3,4 independent readings give 241,415,416 signatures. Lone three-draw pair recorded. No control_outcome returned. replay/extra.log enumerates ordered strings for displayed pair, identical at three and unequal at four. independent.py and ONE-128A establish simultaneous upper bound on 416 rows.  
**Artifacts:** REVIEW.tsv L65, ONE/RESULTS_INDEX.md L427 • REPORT.md ONE-125, onebit.py, smallorder.py, tree.py, smallorder.txt, minimal.json, HANDOFFS.md and outbox.jsonl lines 50, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-066 | ONE-126 Minimum deterministic shape order six**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM matrix check and outside enumeration. Exact probability of one deterministic sorted shape event on ONE-125 grid first suffices at six. All 4,5 masks up to complement failed. 29422/100000 six-masks succeeded. Nine-draw search gave gap 22278/11^9. No control_outcome returned. replay/search.log complement halves subset space. Gray toggles exhaust 2048 and 1048576 masks. Six yields 29422 successes in sample.  
**Artifacts:** REVIEW.tsv L66, ONE/RESULTS_INDEX.md L433 • REPORT.md ONE-126, onebit.py, smallorder.py, tree.py, bitorder.py, bitorder.txt, mask4.txt, positions.py, shapes.json, coincide.py, onebit.txt, onebit.json, mask5.txt, mask6.txt, bitorder.cpp, maskout.txt, positions.txt, test6.json, HANDOFFS.md and outbox.jsonl lines 50, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-067 | ONE-127 Minimum positional order five**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM matrix check and outside enumeration. On ONE-125 grid allowing draw order, all 249704000 four-draw binary choices up to positional multiplicity and complement failed. Five-draw exact yes probability separates all, gap 2/11^5. No control_outcome returned. replay/order4.cpp mixed radix traverses every count up to complement because first multiplicity one. search.log zero of 249704000. independent.log five-draw gap two.  
**Artifacts:** REVIEW.tsv L67, ONE/RESULTS_INDEX.md L439 • REPORT.md ONE-127, onebit.py, smallorder.py, tree.py, bitorder.py, bitorder.txt, mask4.txt, positions.py, order4.cpp, order4.txt, pick5.py, pick5.txt, test5.json, HANDOFFS.md and outbox.jsonl lines 50, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-068 | ONE-128 A trit buys the last reading**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM matrix check and outside enumeration. At four draws on ONE-125 grid deterministic ternary output works. For one binary probability, one fair trit suffices using sorted shapes. All 531441 coin rules fail. With positions a fair coin works after initial random miss. No control_outcome returned. replay/dice.cpp exhaustive base-three traversal gives no coin and ternary mask at 6098. Lower order excluded by ONE-125 pair.  
**Artifacts:** REVIEW.tsv L68, ONE/RESULTS_INDEX.md L109 • REPORT.md ONE-128, onebit.py, smallorder.py, tree.py, bitorder.py, bitorder.txt, mask4.txt, positions.py, fourways.py, fourways.txt, fourways.json, dice.cpp, dice.txt, coin.cpp, coin.txt, ternary_test.py, ternary_test.txt, ternary_test.json, HANDOFFS.md and outbox.jsonl lines 50, coincide.py, pick5.py, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**R-FOUR-069 | ONE-128A A deterministic ternary output**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM and exact enumeration. On the 416 two-level ternary sources with masses in elevenths, the displayed deterministic three-valued report on four-draw shapes has distinct exact probability pairs. No control_outcome returned. independent.py encodes label masses in base 14642 > total. independent.log 416 distinct.  
**Artifacts:** REVIEW.tsv L69, ONE/RESULTS_INDEX.md L1009 • REPORT.md ONE-128A, REPORT.md ONE-128, onebit.py, smallorder.py, tree.py, bitorder.py, bitorder.txt, mask4.txt, positions.py, fourways.py, fourways.txt, fourways.json, dice.cpp, dice.txt, coin.cpp, coin.txt, ternary_test.py, ternary_test.txt, ternary_test.json, HANDOFFS.md and outbox.jsonl lines 50, coincide.py, pick5.py, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-070 | ONE-128B A coin works if draw positions survive**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM and SAM matrix check. On the 416 two-level ternary sources with masses in elevenths, a four-draw positional binary event using one independent fair coin attains minimum numerator spacing two over denominator 29282. A 100000-choice search missed it before the separate successful traversal. No control_outcome returned. Divide by multiplicities then apply h. independent.log 416 distinct gap two, h≤2m throughout.  
**Artifacts:** REVIEW.tsv L70, ONE/RESULTS_INDEX.md L1015 • REPORT.md ONE-128B, REPORT.md ONE-128, onebit.py, smallorder.py, tree.py, bitorder.py, bitorder.txt, mask4.txt, positions.py, fourways.py, fourways.txt, fourways.json, dice.cpp, dice.txt, coin.cpp, coin.txt, ternary_test.py, ternary_test.txt, ternary_test.json, HANDOFFS.md and outbox.jsonl lines 50, coincide.py, pick5.py, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-071 | ONE-129 Half logarithm of the number of parents**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, estimation. M=n/3 bottom sensors on hidden half-click pair with amplitude one and s=CM independent draws each. Unbiased rounding to K+1 angle levels gives root MSE O(M/s+M/K²). Conditional mean unchanged and variance ≤π²/(4K²). ONE-117–118 aggregation multiplies by M so K≈√M suffices.  
**Artifacts:** REVIEW.tsv L71, ONE/RESULTS_INDEX.md L445 • REPORT.md ONE-129, quant.py, quant.txt, rays.py, pilot.py, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, folded.py, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-072 | ONE-130 Integer phase trits**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. Two p inverse trit passes in total for 2p fine digits, cubic integer matrices with O(p) bits after normalization give bottom error ≤3π/(4·3^(2p)). Tested 220 triples at four precisions and ten stratified decisions. Normalization moves ray ≤1 at length ≥H, angle error ≤π/(2H), inverse contractions sum ≤1/2. Add terminal π/(2H). replay/extra.log matches four maxima for 220 rows.  
**Artifacts:** REVIEW.tsv L72, ONE/RESULTS_INDEX.md L451 • REPORT.md ONE-130, quant.py, quant.txt, rays.py, pilot.py, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, folded.py, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-073 | ONE-131 Interval readout lower bound**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, information. For amplitude-one ternary half-click waves on 3M sites, s=CM draws per bottom parent at fixed C>0 and local angle proxies with uniform conditional sub-Gaussian tails at scale 1/√s, common interval thresholds or independent identically distributed ones chosen independently of data with K=o(√M) thresholds give vanishing variation even revealing parent identities. Interior score fourth moment O(s²) gives exponential exceptional information by Cauchy. Gaussian grid sum O(1+M/√s) per threshold times s/M². Send η to zero after M grows.  
**Artifacts:** REVIEW.tsv L73, ONE/RESULTS_INDEX.md L457 • REPORT.md ONE-131, HANDOFFS.md and outbox.jsonl lines 51–52  
**Priority:** high

**R-FOUR-074 | ONE-132 One periodic bit per sensor**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM and SAM composition. Amplitude-one angular family, k power of three, r=3k, projection and binomial sign table gives mean λ cos(rψ). Optimal table sign(W) retains constant response at s≥C r². Direction averaging kills nonmatching Fourier modes, surviving real coefficient W/8^s maximized by its sign. Grid size >s+r excludes wrap.  
**Artifacts:** REVIEW.tsv L74, ONE/RESULTS_INDEX.md L115 • REPORT.md ONE-132–135, harmonic.py, harmonic.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**R-FOUR-075 | ONE-133 One-bit tree assembly**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, estimation. With M bottom sensors, half-click pair amplitude one and known response, a periodic bit each suffices at O(M²) total samples using independent sensors, unlabeled grouping and k≈constant times √M. A fixed subset of o(M) sensors with O(M) draws each cannot suffice. k signs share ancestor mean, k≥AM′ funds independent pilots. Inverse cosine quartic tail suffices for fixed endpoint exclusion, retained interior Taylor bias O(1/s_l). Fixed o(M) sensors give total squared Hellinger o(M) by summing O(1/M²) per draw.  
**Artifacts:** REVIEW.tsv L75, ONE/RESULTS_INDEX.md L463 • REPORT.md ONE-133, REPORT.md ONE-115, harmonic.py, harmonic.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-076 | ONE-134 Factorial convolution compiler**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. Degree-r question at s≥r compiles from exact Fourier moments in one convolution. Direct polynomial check all 1≤r≤s≤12. Extra factorial failed divisibility. No control_outcome returned locally. Expanding (8−g)^(s−l) gives coefficient (−1)^(i−l)s!/(l!(i−l)!(s−i)!), exactly reversed convolution divided by s!l!.  
**Artifacts:** REVIEW.tsv L76, ONE/RESULTS_INDEX.md L469 • REPORT.md ONE-134, harmonic.py, harmonic.txt, tree.py, squarefactor.py, squarefactor.log, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-077 | ONE-134A An extra factorial**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** SAM composition. The reversed convolution formula failed exact divisibility with one extra factor s! in the divisor. The correct divisor is s! l! as in ONE-134. No control_outcome returned. Extra factorial fails divisibility.  
**Artifacts:** REVIEW.tsv L77, ONE/RESULTS_INDEX.md L1189 • REPORT.md ONE-134A, REPORT.md ONE-134, harmonic.py, harmonic.txt, tree.py, squarefactor.py, squarefactor.log, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** low

**R-FOUR-078 | ONE-135 Harmonic response limit**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM integration plus analysis. For r→∞, s/r²→c positive finite, optimal projected response tends to (2/π)exp(−1/(2c)) erfc(√(3/(2c))). Certified intervals for five c. Interior beta kernel scaled by √s converges to Gaussian, damping exp(−q(1−q)u′²/(2c)). Endpoint mass vanishes by arcsine integrability. Average absolute cosine 2/π, cot substitution gives Gaussian over 1+x².  
**Artifacts:** REVIEW.tsv L78, ONE/RESULTS_INDEX.md L475 • REPORT.md ONE-135, response.py, response.txt, hierarchy.py, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-079 | ONE-136 Exactly r sensor transitions**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, analysis. For 1≤r≤s the nonzero weight signs change r times. Response bounded by table variation/(πr) and √s/(2r). Orthogonality below r forces ≥r changes by interpolating signs. More would give >r Mellin zeros, impossible by iterated Rolle after weighting at each sign boundary.  
**Artifacts:** REVIEW.tsv L79, ONE/RESULTS_INDEX.md L481 • REPORT.md ONE-136, harmonic.py, harmonic.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-080 | ONE-137 One fewer direction aliases the response**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM intervals. At three specified (s,r) pairs, s+r+1 directions matched three phases, s+r controls gave disjoint intervals at zero. Initial display method unavailable. No control_outcome returned locally. At s+r the extreme Laurent coefficient aliases into constant, nonzero if signed leading coefficient survives. Adding one excludes it.  
**Artifacts:** REVIEW.tsv L80, ONE/RESULTS_INDEX.md L487 • REPORT.md ONE-137, angular_check.py, angular_check.txt, angular_format.py, angular_format.log, hierarchy.py, harmonic.py, harmonic.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-081 | ONE-137A Outward formatting**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** SAMcalc 3.0.0 TernaryBall lacked the attempted scientific formatter. Outward integer endpoint rounding replaced it. Compare the actual intervals before rounding in ONE-137. No control_outcome returned. Outward rounding retained.  
**Artifacts:** REVIEW.tsv L81, ONE/RESULTS_INDEX.md L1195 • REPORT.md ONE-137A, REPORT.md ONE-137, angular_check.py, angular_check.txt, angular_format.py, angular_format.log, hierarchy.py, harmonic.py, harmonic.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** low

**R-FOUR-082 | ONE-138 Streaming sensor compiler**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. For integer 1≤r≤s, variable four-term history gives O(s) arithmetic and O(s) streaming bits. All weights agreed through s=24. At s=59049, r=243 found 243 sign changes. C2 constant 12 gives nonzero forward divisor 12(j+1)(j+2), degree four leaves earliest j−2. Binomial mass bounds |W|≤8^s, fixed polynomial factors add O(log s) bits.  
**Artifacts:** REVIEW.tsv L82, ONE/RESULTS_INDEX.md L121 • REPORT.md ONE-138, fastsensor.py, fastsensor.txt, harmonic.py, harmonic.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**R-FOUR-083 | ONE-139 Exact compiler timing**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. Median of three materialized exact tables at (1458,27) fell from 21.320512 s to 0.025095 s on this machine, matching all weights. At (27,9) convolution faster. timing_sensor.txt sorted triples have middle 21.320512 and .025095, ratio about 850. Machine-specific.  
**Artifacts:** REVIEW.tsv L83, ONE/RESULTS_INDEX.md L493 • REPORT.md ONE-139, timing_sensor.py, timing_sensor.txt, fastsensor.py, harmonic.py, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-084 | ONE-140 Self-contained dial demonstration**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** SAM-derived offline interface. Exact 416 numerators and 2592 relabelings checked. Mock input value type fixed. Headless screenshot attempt failed, layout uninspected. No control_outcome returned. Offline demo context.  
**Artifacts:** REVIEW.tsv L84, ONE/RESULTS_INDEX.md L499 • REPORT.md ONE-140, dial.html, dial_template.html, dial.js, build_dial.py, old_mock.js, old_mock.log, check_dial.js, check_dial.txt, nine0.json, nine1.json, shapes.json, ternary_test.json, rays.py, coincide.py, ternary_test.py, folded.py, onebit.py, pilot.py, positions.py, samcalc_v3_0.py, smallorder.py, tree.py, engine.sha256  
**Priority:** high

**R-FOUR-085 | ONE-140A Mock field type**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** Offline JavaScript check. A numeric mock field value failed a string comparison after the arithmetic checks passed. String conversion restored the event-handler checks in ONE-140. No control_outcome returned. String mock correction.  
**Artifacts:** REVIEW.tsv L85, ONE/RESULTS_INDEX.md L1201 • REPORT.md ONE-140A, REPORT.md ONE-140, dial.html, dial_template.html, dial.js, build_dial.py, old_mock.js, old_mock.log, check_dial.js, check_dial.txt, nine0.json, nine1.json, shapes.json, ternary_test.json, rays.py, coincide.py, ternary_test.py, folded.py, onebit.py, pilot.py, positions.py, samcalc_v3_0.py, smallorder.py, tree.py, engine.sha256  
**Priority:** low

**R-FOUR-086 | ONE-140B Layout inspection unavailable**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** Offline demonstration. The headless screenshot attempt produced no image and the explicit Firefox retry exited with a segmentation fault. The layout remains visually uninspected. No control_outcome returned. Visual inspection gap.  
**Artifacts:** REVIEW.tsv L86, ONE/RESULTS_INDEX.md L1207 • REPORT.md ONE-140B, REPORT.md ONE-140, dial.html, dial_template.html, dial.js, build_dial.py, check_dial.js, check_dial.txt. Browser observation retained in REPORT.md ONE-140B  
**Priority:** low

**R-FOUR-087 | ONE-141 Exact local inverse exponent**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, invariant statistics. For a fixed finite tree regular by level, N leaves, reference x with largest weight-preserving leaf orbit D, two nearby unknown probability trees at N-copy pattern variation δ match to sup error O_x(δ^(1/D)). Child feature projections through b powers recover b roots with error O(η^(1/b)) by clustered contours, choose projection avoiding finitely many difference hyperplanes quantitatively. Child induction multiplies exponent denominator by orbit multiplicity. Integrating B/A isolates H terms since other poles separated.  
**Artifacts:** REVIEW.tsv L87, ONE/RESULTS_INDEX.md L325 • REPORT.md ONE-141, HANDOFFS.md and outbox.jsonl lines 53–55  
**Priority:** high

**R-FOUR-088 | ONE-142 Sharpness and reference comparison**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, invariant statistics. On a fixed finite tree regular by level with N≥2 leaves near reference x of largest weight-preserving leaf orbit D, pairs of trees attain matching error of order δ^(1/D) for N-reading pattern variation δ. With one tree fixed at x the exponent is 1/2 if any positive-mass orbit repeats, otherwise one. Mix with uniform to preserve stabilizer at positive center. Cyclic permutation on maximal orbit kills lower Fourier modes, order D survives. Against fixed center localized squared norm gives square root instead.  
**Artifacts:** REVIEW.tsv L88, ONE/RESULTS_INDEX.md L331 • REPORT.md ONE-142, HANDOFFS.md and outbox.jsonl lines 53–55  
**Priority:** high

**R-FOUR-089 | ONE-143 Sharp panel sampling law**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, invariant statistics. For a fixed regular-by-level N-leaf probability tree near x, D the largest x-preserving leaf orbit, with m independent panels of r≥N draws and labels reset between panels, local minimax matching accuracy at error 1/3 is Θ_x(r^(−1/2)m^(−1/(2D))). Global D=N. Symmetrized product kernel bounded by exp(1/2) gives m^−1/2 discrepancy. ONE-144 inversion and largest-panel localization give rate. Lower mixture expansion starts at D giving squared signal O((rε²)^D).  
**Artifacts:** REVIEW.tsv L89, ONE/RESULTS_INDEX.md L337 • REPORT.md ONE-143, HANDOFFS.md and outbox.jsonl lines 53–55  
**Priority:** high

**R-FOUR-090 | ONE-144 Uniform separation for growing panels**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, invariant statistics. For distributions near x on a fixed N-leaf tree regular by level, D the largest x-preserving leaf orbit and r≥N independent draws, the symmetrized polynomial complex panel means have L² distance ≥c min(1,(√r d)^D) where d is optimal sup matching distance. Cluster recurrence handles unbounded frequencies. Normalize scaled clusters by first 2|G| moments. Characteristic recurrence bounds all higher moments geometrically so factorial limit has nonzero lowest homogeneous term. Diverging frequencies orthogonal by integration by parts. Bounded clusters then use colored matching ONE-141.  
**Artifacts:** REVIEW.tsv L90, ONE/RESULTS_INDEX.md L343 • REPORT.md ONE-144, HANDOFFS.md and outbox.jsonl lines 53–55  
**Priority:** high

**R-FOUR-091 | ONE-145 Unequal panel law**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, invariant statistics. For a fixed regular-by-level N-leaf tree near x with maximum x-preserving leaf orbit D, independent iid panels of arbitrary sizes r_i≥N, nested matches retained only within each panel, sharp sup matching accuracy at failure probability 1/3 is Θ_x((Σ r_i^D)^(−1/(2D))). Globally panels shorter than N may be discarded in the rate, with constant error scale if all are shorter. Within largest-panel ball each √r displacement bounded. Cluster contours isolate signed moments by rational expansion at infinity. Fixed dimensional seminorm gives polynomial covering, chaining sum ∑2^−j√j finite. Squared separation adds as ∑r^D and largest panel ensures no saturation loss.  
**Artifacts:** REVIEW.tsv L91, ONE/RESULTS_INDEX.md L49 • REPORT.md ONE-141–145, HANDOFFS.md and outbox.jsonl lines 53–55  
**Priority:** highest

**R-FOUR-092 | ONE-146 Four-leaf orbit in nine**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM and SLC. At center and perturbations of ONE-146 for integer T>50, first variation 9216/T⁴ at four draws. Randomized-label squared likelihood difference starts with 26542080000 binomial(r,4)/T⁸. At T=729 native fourth-order KL about 8.44623e−15. Positive entries 576+1728+6912=9216, negatives balance. Order 0,3,1,4 alternates parent blocks, squared amplitudes 25=9+16, degree below four invariant under quarter turn.  
**Artifacts:** REVIEW.tsv L92, ONE/RESULTS_INDEX.md L349 • REPORT.md ONE-146, onebit.py, tree.py, panels.py, panels.txt, aligned.json, aligned.submitted.json, ONE_ORBIT_ALIGNED aligned.return, HANDOFFS.md and outbox.jsonl lines 53–55, ternary_test.txt, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-093 | ONE-147 Wrong orbit changes the order**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** SAM and SLC. Initial cross-parent wave order of ONE-147 at T>50 gives variation 48/T² already at two, fourth-order KL about 2.53830e−7 at T=729. Superseded interpretation by ONE-146. No control_outcome returned. Cross-parent order breaks cycle symmetry.  
**Artifacts:** REVIEW.tsv L93, ONE/RESULTS_INDEX.md L1021 • REPORT.md ONE-147, onebit.py, tree.py, panels.py, panels.txt, aligned.json, aligned.submitted.json, ONE_ORBIT_ALIGNED aligned.return, crosspanels.py, crosspanels.txt, orbit.json, orbit.submitted.json, ONE_ORBIT_FOUR orbit.return, HANDOFFS.md and outbox.jsonl lines 53–55, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**R-FOUR-094 | ONE-148 Flat anonymous half-click cost**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, statistics. Known 0<ρ≤1 and cosine waves shifted by π/n on n sites, only site equality across iid observations, error ≤1/3. Sharp cost Θ(n³/(ρ² log² n)) as n grows. Poisson density λ gives σ=n/(ρ√λ). ONE-149 and 150 sandwich transition at log n, de-Poissonization by fixed slack gives nλ.  
**Artifacts:** REVIEW.tsv L94, ONE/RESULTS_INDEX.md L25 • REPORT.md ONE-148–150, HANDOFFS.md and outbox.jsonl lines 56–58  
**Priority:** highest

**R-FOUR-095 | ONE-149 Parity of threshold crossings**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, statistics. For ONE-148, majority over separated half-grid cuts in one Poisson histogram suffices. Opposite singleton endpoints reverse the expectation while interior factors are squares. Near-cut product log loss ∑log(σ/j)=O(σ), Gaussian tails also O(σ). Disjoint truncated windows count ≍n/(σ log n), outweigh exp(−Cσ) attenuation for small log coefficient.  
**Artifacts:** REVIEW.tsv L95, ONE/RESULTS_INDEX.md L289 • REPORT.md ONE-149, HANDOFFS.md and outbox.jsonl lines 56–58  
**Priority:** high

**R-FOUR-096 | ONE-150 Local barycentric lower bound**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, statistics. For ONE-148, sorted root velocity splits into consecutive q-node barycentric velocities with no cancellation. Poisson multiset derivatives vanish to order q−1 locally, giving vanishing variation when σ=n/(ρ√λ) exceeds a large multiple of log n. Barycentric deletion splits parent vector into overlapping consecutive blocks with matching signs by endpoint subtraction. Symmetric Taylor derivative annihilates degrees below q by constant-coefficient root perturbation. Radius √(wmax/λ) gives ratio O(q/σ). q≈log n beats n prefactor.  
**Artifacts:** REVIEW.tsv L96, ONE/RESULTS_INDEX.md L295 • REPORT.md ONE-150, HANDOFFS.md and outbox.jsonl lines 56–58  
**Priority:** high

**R-FOUR-097 | ONE-151 Parity calibration**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. Poisson full-amplitude center-cut expected signs enclosed for sixteen (n,σ) pairs through n=729. At σ=4,n=729 roughly 0.04864 and −0.04780. Adjacent Poisson ratios give geometric tail once <1. Down and up residuals included as intervals starting at zero, valid even across threshold. replay/parity.log matches all sixteen original pairs exactly.  
**Artifacts:** REVIEW.tsv L97, ONE/RESULTS_INDEX.md L973 • REPORT.md ONE-151, parity.py, parity.txt, hierarchy.py, tree.py, HANDOFFS.md and outbox.jsonl lines 56–58, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-098 | ONE-152 Parity yields a cosine**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, statistics. For fixed 0<ρ≤1, interior cuts, σ comparable to log n, anonymous Poisson parity expectation equals 2(−1)^(n−1)(cos α−cos nt+o(1))exp(−γσ). Chebyshev product removes both zeros including coincidences. Smooth log quotient trapezoid error O(β/n), local zero integrals give −2nI/(πβ sin t′).   
**Artifacts:** REVIEW.tsv L98, ONE/RESULTS_INDEX.md L301 • REPORT.md ONE-152, HANDOFFS.md and outbox.jsonl lines 56–58  
**Priority:** high

**R-FOUR-099 | ONE-153 Optimized count cut**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, statistics. In ONE-152, consistent folded cosine measurement at n³/(ρ² log² n) times any constant above 4 inf γ². At ρ=1 this threshold approaches 1.734644. Sharp leading constant remains unknown. Differentiate (1+ρx)/(1−x²) giving ρx²+2x+ρ=0. For ρ=1 boundary infimum. Signal squared times window count diverges iff strict sufficient constant above 4γ² away from equality.  
**Artifacts:** REVIEW.tsv L99, ONE/RESULTS_INDEX.md L307 • REPORT.md ONE-153, HANDOFFS.md and outbox.jsonl lines 56–58  
**Priority:** high

**R-FOUR-100 | ONE-154 Integral and precision tradeoff**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAM composition. Simpson over [0,5] with 4096 panels and analytic tail encloses ∫−log erf≈1.03441557. Normalized 64 trits match printed 384-trit bounds. Unscaled 64 trits failed positivity. No control_outcome returned. Factor out 2t/√π and integrate logarithmic singularity explicitly. Normalized variable powers ≤1 avoid early loss, tail ≤exp(−25)/25. 16I²/π²≈1.73464.  
**Artifacts:** REVIEW.tsv L100, ONE/RESULTS_INDEX.md L313 • REPORT.md ONE-154, attenuation.py, attenuation.txt, normalized.py, normalized.txt, shallow.py, shallow.log, hierarchy.py, tree.py, HANDOFFS.md and outbox.jsonl lines 56–58, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-101 | ONE-164 Cost of each missing interval**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, at any recorded residue split n=P d B, P parents, d anonymous children each with B leaves, large d requires Ω(n B d²/(ρ² log² d)) draws. Analytic child laws replace Poisson factors in ONE-150 at angular scale √(B/λ)/ρ. d times scale must be O(log d) else local derivative sum negligible across parents after 1/P phase contraction.  
**Artifacts:** REVIEW.tsv L101, ONE/RESULTS_INDEX.md L223 • REPORT.md ONE-164, HANDOFFS.md and outbox.jsonl lines 61, 62  
**Priority:** high

**R-FOUR-102 | ONE-165 Sparse sorting construction**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, on n=3^h, use gaps max(1,p+1−floor(log₃((p+1)²))) after depth p capped at h−p. Trimmed inverse ranks attain O(n²/ρ²). d≤CP/(p+1)² gives d e(Pd)=O(1/√(A(p+1))). Trim margins summable and p grows geometrically, so large A preserves interior ranks, affine inverse averaging transports bounded error.  
**Artifacts:** REVIEW.tsv L102, ONE/RESULTS_INDEX.md L229 • REPORT.md ONE-165, sparse_levels.py, sparse_levels.txt, HANDOFFS.md and outbox.jsonl lines 62, halflevels.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**R-FOUR-103 | ONE-166 Sparse rank trials**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAMcalc 72-trit cosine with Python point sampling, ρ=1, fixed C n² draws for n=81,729,6561,19683. Both rules got all 60 per size at C=1024. At 19683 and C=64 scores were 53 and 46. No control_outcome returned for local comparison. replay/sparse_levels.log matches sparse_levels.txt throughout with seed 115163 and Python 3.12.3 binomial draws. At 19683 failures 7 and 14 at C=64.  
**Artifacts:** REVIEW.tsv L103, ONE/RESULTS_INDEX.md L1003 • REPORT.md ONE-166, sparse_levels.py, sparse_levels.txt, halflevels.py, tree.py, HANDOFFS.md and outbox.jsonl lines 62, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**R-FOUR-104 | ONE-167 Optimal fixed-level exponent**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, n=3^h with L fixed chosen nested residue partitions including site equality, the optimal exponent of ρ²m is 2+1/(2^L−1). Minimum max B d² is n 3^ceil(h/(2^L−1)). Writing gap q after depth p gives log₃(Bd²)=h+q−p. Constraint q≤p+t implies p_L≤(2^L−1)t with equality before truncation. ONE-164 and sorting lose only logarithms.  
**Artifacts:** REVIEW.tsv L104, ONE/RESULTS_INDEX.md L319 • REPORT.md ONE-167, HANDOFFS.md and outbox.jsonl lines 61, 63  
**Priority:** high

**R-FOUR-105 | ONE-168 Sharp two-level design**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, statistics. For the iid cosine half-click decision at known 0<ρ≤1, n=3^h, worst error ≤1/3, fixed nested residue partitions including sites, with two levels the optimum costs Θ(n^(7/3)/(ρ² log^(4/3)n)) with Θ(n^(1/3) log^(2/3)n) groups. Sharpens ONE-167. ONE-171 at L=2 gives D=3. σ2 constant implies d2≈√t, d1=n/d2, hence log powers −4/3 and +2/3.  
**Artifacts:** REVIEW.tsv L105, ONE/RESULTS_INDEX.md L217 • REPORT.md ONE-168–170, HANDOFFS.md and outbox.jsonl lines 64  
**Priority:** high

**R-FOUR-106 | ONE-169 Pair cancellation widens the strip**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, Poisson cosine group of b sites, 0<ρ≤1, σ=b/(ρ√λ) sufficiently large and O(log b). Unordered counts have bounded complex absolute sum on |Im φ|≤σ²/√b by pairing reflected neighbors. Gives the ONE-168 lower bound. Exclude O(σ) endpoints, bound their log absolute norm by O((1+σ)y²/σ²) even at zero weights. Else w≳(σ/b)² bounds relative displacement by Cρσ√w/b. Even unordered density removes linear Taylor term, yielding derivative O(σ^−2), product log norm O(by²/σ⁴), bounded at y=σ²/√b.  
**Artifacts:** REVIEW.tsv L106, ONE/RESULTS_INDEX.md L235 • REPORT.md ONE-169, HANDOFFS.md and outbox.jsonl lines 64  
**Priority:** high

**R-FOUR-107 | ONE-170 Parity of comparisons of parity averages**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, statistics. For the iid cosine half-click decision at known 0<ρ≤1, n=3^h, worst error ≤1/3, fixed nested residue partitions including sites, for two levels, normalized interior parity averages with synthetic clipped comparisons attain ONE-168. Model probabilities available. Centered martingale increments have fixed exponential moment after b scaling by Poisson differences. Clipping derivative error ≤C√b exp(−cT²) by score, below main slope √b/T. For cuts k apart truncate at k/3 yielding independent votes with error O((1+S)exp(−ck²/S²)). Summing yields variance O(g(1+S)²), below g²exp(−O(S)) for sufficiently small log coefficient.  
**Artifacts:** REVIEW.tsv L107, ONE/RESULTS_INDEX.md L241 • REPORT.md ONE-170, HANDOFFS.md and outbox.jsonl lines 64  
**Priority:** high

**R-FOUR-108 | ONE-171 Optimal schedule and cost including logarithms**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, statistics. For the iid cosine half-click decision at known 0<ρ≤1, n=3^h, worst error ≤1/3, fixed nested residue partitions including sites, for any fixed L≥1 the best L-level cost is Θ_L(n^(2+1/D)/(ρ² log^(1+1/D)n)), D=2^L−1. Writing σ_i=d_i√(B_i/(λρ²)) for arity d_i, leaves B_i beneath each child and mean sample density λ, optimal placement requires σ₁ of order log n and all later σ_i of constant order. Closes ONE-167. Iterating P_i=(t/n)σ_i²Pprev² gives weights 2^(L−i+1). Conditional on ONE-172 product budget, unique largest weight at first split gives log exponent 2^L/D. Lower arities balance at constant σ by ONE-173.  
**Artifacts:** REVIEW.tsv L108, ONE/RESULTS_INDEX.md L1 • REPORT.md ONE-171–173, HANDOFFS.md and outbox.jsonl lines 65  
**Priority:** highest

**R-FOUR-109 | ONE-172 Hierarchical analytic obstruction**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, statistics. For the iid cosine half-click decision at known 0<ρ≤1, n=3^h, worst error ≤1/3, fixed nested residue partitions including sites, at the ONE-171 budget order, σ_i=d_i√(B_i/t), t=λρ², a successful fixed L schedule requires σ₁ ∏_{i≥2}max(1,σ_i)=O_L(log n) by relative L² on interior subtrees and absolute norms at endpoints. Endpoint children O(1+dr) use ordered norm since distance ≥parent distance/d. Else dr≤16π gives log cost O(d rprev²/(dr)²)=O(max(1,σ)²) as H cancels, see hierarchy.md. For dr large unordered pair disk dr/2 keeps displacements ≤r, evenness gives quadratic cancellation.  
**Artifacts:** REVIEW.tsv L109, ONE/RESULTS_INDEX.md L85 • REPORT.md ONE-172, HANDOFFS.md and outbox.jsonl lines 65  
**Priority:** highest

**R-FOUR-110 | ONE-173 Recursive cosine estimation**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, statistics. For the iid cosine half-click decision at known 0<ρ≤1, n=3^h, worst error ≤1/3, fixed nested residue partitions including sites, for fixed L≥2 using exact population calibrations, average windowed T_d after inverse calibration at every lower split with sufficiently small constant σ_i. Upper parity comparisons at σ₁=η log n for sufficiently small η attain ONE-171. Interior inverse bounded slope gives Lipschitz O(d). Bounded transform and independent averaging propagate tail scale d a_i/√d=a_prev and hence fourth moment. Labeled score times remainder divided by d gives O(σ+ε). Fixed L controls accumulated distortion and ONE-170 comparison applies with scale a1.  
**Artifacts:** REVIEW.tsv L110, ONE/RESULTS_INDEX.md L91 • REPORT.md ONE-173, HANDOFFS.md and outbox.jsonl lines 65  
**Priority:** highest

**R-FOUR-111 | TWO-41 Sharp asymptotic adaptive cost**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-39 access with feedback and unknown positive length, worst-case optimal cost (3/2)log₂ h+O(1) as h grows through the primitive rotations. Lower bound holds even with saturated length and residue permutation given. Initial paired halving reaches √h spacing after half log h stages. Lattice exclusion leaves Ω(h) centers with binary splits only. Joint coarse then separate refinement costs same leading terms, short-length residue ambiguity bounded.  
**Artifacts:** REVIEW.tsv L111, TWO/RESULTS_INDEX.md L331 • REPORT.md TWO-41, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-112 | TWO-42 Exact fixed fault cost**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** TWO-39 access, repeated probes permitted, b₀ wrong states and e erasures. Fixed cost is (2b₀+e+1) times minimum edge cover. U345 triple-panel checks 33372 one-substitution and 33372 two-erasure examples. TWO-39 isolates each level, so required multiplicity 2b+e+1. Alternating matching paths give independent set of edge-cover size, forcing multiplicative cost even with repeats.  
**Artifacts:** REVIEW.tsv L112, TWO/RESULTS_INDEX.md L337 • REPORT.md TWO-42, robust.py, robust.txt, panel.py, carry.py  
**Priority:** high

**R-FOUR-113 | TWO-43 Sharp adaptive lie correction**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** TWO-39 adaptive access, fixed b₀ arbitrary wrong pairs and e marked erasures. Worst-case exact identification cost (3/2)log₂ h + b₀ log₂ log₂ h + e + O_{b₀}(1). Weighted comparison cost charges actual lies per stage. Weighted median shrink (1+1/Q)/2 incurs O(1) accumulated penalty over log h stages. Verification discards false maximal bins, lowering peak by Q only after actual contradictions. Binary tail has Ω(h) messages times binomial(log h,b) disjoint transcripts.  
**Artifacts:** REVIEW.tsv L113, TWO/RESULTS_INDEX.md L151 • REPORT.md TWO-43, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-FOUR-114 | TWO-44 Weighted comparison checks**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Local search component on 21,37,257 ordered candidates and the 11 real-response profiles of length-five U345 actions fixing zero. All scheduled faults within tested position sets recovered. No control_outcome returned for local substitutions or erasures. chain.txt budgets 0,1,2 correspond to 11 times 1,19,171 placements. Ordered threshold map covers all ten boundaries.  
**Artifacts:** REVIEW.tsv L114, TWO/RESULTS_INDEX.md L985 • REPORT.md TWO-44, weights.py, weights.txt, chain.py, chain.txt, panel.py, carry.py  
**Priority:** medium

**R-FOUR-115 | TWO-45 One pair already maximizes guessing accuracy**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** TWO-07 rotation, starting law uniform on fractional groups, independent input block. For any given k≥1 input word the largest posterior final state probability is 1/h. Stationary iid uniform input extends this to the infinite past with entropy log h. Class permutation caps posterior by 1/h. Fewer cuts than groups leaves intact class even at h=5 with four cuts.  
**Artifacts:** REVIEW.tsv L115, TWO/RESULTS_INDEX.md L343 • REPORT.md TWO-45, memory.py, memory.txt, carry.py, threshold.py, all_actions.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-116 | TWO-46 Stationary conditional entropy in two decay terms**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Stationary iid uniform inputs under TWO-07 give H_k=log h+α/3^k−β/9^k for k≥1 via binary cuts and their mutual information. U345 α in [1.028263723018,1.028263723019], β in [0.007047858887,0.007047858888]. Independent residue phases give cut probabilities 1/M and transverse pairs 1/M². Joint entropy subtracts mutual information. FOUR_REVIEW_ALPHA/BETA expressions evaluated by FOUR_EVAL_ALPHA/BETA, evalALPHA.return and evalBETA.return floors 1028263723018 and 7047858887 at 10^12.  
**Artifacts:** REVIEW.tsv L116, TWO/RESULTS_INDEX.md L85 • REPORT.md TWO-46–47, memory.py, memory.txt, carry.py, threshold.py, all_actions.py, evaluate.py, bounds.py, bounds.txt, entropy.return TWO_CARRY_LIMIT, ALPHA.json, ALPHA.submitted.json, ALPHA.return TWO_MEMORY_ALPHA, BETA.json, BETA.submitted.json, BETA.return TWO_MEMORY_BETA, evalALPHA.json, evalALPHA.submitted.json, evalALPHA.return TWO_EVAL_ALPHA, evalBETA.json, evalBETA.submitted.json, evalBETA.return TWO_EVAL_BETA, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-FOUR-117 | TWO-47 Guessing with class information**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Stationary U345 iid uniform inputs. Given final fractional class and k≥1 input pairs, mean best accuracy 1−7/(15M)+1/(30M²), M=3^k. Formal log and guessing checks through k=4 for three rotations. Replace cut entropy by max mass change, using inclusion-exclusion on joint split. memory.txt coefficients give 229/270 at M=3.  
**Artifacts:** REVIEW.tsv L117, TWO/RESULTS_INDEX.md L349 • REPORT.md TWO-47, memory.py, memory.txt, carry.py, threshold.py, all_actions.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-118 | TWO-48 Mismatched guess statistic and local field correction**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** Local discrepancy 164 at U345 k=1 from comparing a global maximum to summed improvements. TWO-45 and 47 separate both tasks. Local input builder corrected to returned.result_ref before evaluation. No control_outcome returned. Global versus classwise maximum retained.  
**Artifacts:** REVIEW.tsv L118, TWO/RESULTS_INDEX.md L991 • REPORT.md TWO-47 reproduction, memory.py, memory.txt, evaluate.py, ALPHA.return TWO_MEMORY_ALPHA, BETA.return TWO_MEMORY_BETA  
**Priority:** medium

**R-FOUR-119 | TWO-49 Exact paired stream memory**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** TWO-07 stationary uniform iid inputs. Each stream individually iid, paired process has exact order ceil(log₃(2(a+b)−1)) and excess entropy H(C). All input words through that length checked for four rotations. Telescoping pairs identify initial residue, so block entropy excess saturates exactly at injectivity. Short collision gives distinct terminal states distinguishable by fixed future. Conditional independence at boundary yields excess H(C).  
**Artifacts:** REVIEW.tsv L119, TWO/RESULTS_INDEX.md L355 • REPORT.md TWO-49, stream.py, stream.txt, memory.py, all_actions.py, threshold.py, carry.py  
**Priority:** high

**R-FOUR-120 | TWO-50 Any nonuniform full-support bias reveals the carry**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** TWO-07 rotation, stationary iid digit pairs with all nine probabilities positive and nonuniform. Past outputs alone recover current state with exponentially small mean error via affinity contraction on inverse state pairs. Affinity row sums ≤1 with equality only for translation symmetries. Nonuniform full support allows at most one line of stabilizers. Axial differences shrink transversely, diagonal digit wrap changes one coordinate by three. Finite reachability of leakage gives uniform exponential contraction.  
**Artifacts:** REVIEW.tsv L120, TWO/RESULTS_INDEX.md L67 • REPORT.md TWO-50, bias.py, bias.txt, shapes.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-FOUR-121 | TWO-71 Certified 9^64-pair statistic**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-64 with f=(1,−1,0), θ=3^−64 and n=9^64, finite chi-square agrees in a 10^−20 decimal bin with TWO-68 for h=5,13. Matrix dimension h+A+B−1, scale 256. Direct comparison at n=7. Low digit congruence fixes j, factor 3p_i p_j from uniform reference. Offset contracts within range. replay/crossover.py direct seven-digit check and 256-trit replay at 9^64, crossover.log lower endpoints 8968546344529313452 and 3137507853948847630 in 10^−20 units.  
**Artifacts:** REVIEW.tsv L121, TWO/RESULTS_INDEX.md L457 • REPORT.md TWO-71, crossover.py, crossover.txt, fisher.py, memory.py, rounded.py, shapes.py, threshold.py, all_actions.py, carry.py  
**Priority:** high

**R-FOUR-122 | TWO-72 Marginal and pairing information**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** TWO-07 rotations with stationary iid pair law (1+θ f)/9 for centered real f. Fisher information at zero is Σ(Vα_k+Jβ_k) for marginal and interaction variances V,J. Limits 1/h² and D_pair given by subgroup correlation. U345 1/25 and 4/25. Checked response at seven levels on four rotations with independent U345 enumeration through three. Uniform translates make distinct depth scores orthogonal by conditioning low digits. Quarter turns equate axial and diagonal conjugate pairs respectively. Triangular overlap gives G, geometry.py evaluates h² times average.  
**Artifacts:** REVIEW.tsv L122, TWO/RESULTS_INDEX.md L463 • REPORT.md TWO-72, axes.py, axes.txt, direction.py, direction.txt, memory.py, all_actions.py, threshold.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-123 | TWO-73 Sharp pairing sensitivity bound**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-72 over all primitive rotations, D_pair≥1/h² and limsup h D_pair=1/2. Fourier lattice argument attains the bound at b=1, even a not divisible by three. Fixed bounded short coordinates give collinear vectors by determinant h. Tails controlled by progression spacing h and ∑m^−2. Two sectors times 729/(64π⁴) times 2(1−3^−4)ζ(4)=1/2. TWO-79 strengthens lower bound.  
**Artifacts:** REVIEW.tsv L123, TWO/RESULTS_INDEX.md L469 • REPORT.md TWO-73, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-124 | TWO-74 Exact switch for b=1**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** TWO-72 for b=1 positive even a. h³D_pair=3h−2 for 3 dividing a, otherwise (h²+4h+a bal3(a)−3)/2. Degree-six argument plus exact evaluation a=2,4,…,66. geometry.py verifies all even a through 80. Piecewise polynomial in residue class by splitting affine t intervals and summing quadratic weights, seven values determine degree ≤6 after stable cutoffs.  
**Artifacts:** REVIEW.tsv L124, TWO/RESULTS_INDEX.md L475 • REPORT.md TWO-74, directional_law.py, directional_law.txt, direction.py, carry.py, threshold.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-125 | TWO-75 Logarithmic directional sum**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** TWO-72 parameters. Compute h³D_pair with degree-three binomial floor moments in O(log h) arithmetic operations. Matches 186 primitive pairs with a≤30. At a=10^100,b=3^170, 2776 distinct calls replace more than 10^200 lattice terms. Hockey-stick summation over floor levels subtracts prefix length ceil(((t+1)m−b)/a), exchanging denominator and remainder. Total degree fixed so Euclidean recursion logarithmic with cached moments.  
**Artifacts:** REVIEW.tsv L125, TWO/RESULTS_INDEX.md L481 • REPORT.md TWO-75, floor_response.py, floor_response.txt, direction.py, threshold.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-126 | TWO-76 Complete positive accumulation set**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-72 as h→∞ the positive limits of hD_pair are exactly 1/(2r) with r a positive sum of two integer squares, 3∤r, exponent of two even or one. Seven large witnesses through r=16. Bounded m and n/√h force fixed primitive direction by norm identity, r=m²(i²+j²). Primitive even norm has valuation one and forces m odd. Conversely gcd extraction and line progression avoid odd common primes by CRT.  
**Artifacts:** REVIEW.tsv L126, TWO/RESULTS_INDEX.md L157 • REPORT.md TWO-73, TWO-76–77, peaks.py, peaks.txt, floor_response.py, direction.py, carry.py, threshold.py, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-FOUR-127 | TWO-77 Peak counts from lines**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** TWO-72 fixed R>0, h≤X, hD_pair≥1/(2R). Union of admissible signed lines with (i²+j²)m²≤R up to O_R(1) extra rotations. Explicit √X coefficient in TWO-77. Finite threshold gives bounded line labels by TWO-76. Equality retained because finite denominator d−m²/h<d. Parameter interval length √(X/d), remove forbidden residues by CRT, distinct lines intersect at most once.  
**Artifacts:** REVIEW.tsv L127, TWO/RESULTS_INDEX.md L487 • REPORT.md TWO-77, peaks.py, peaks.txt, floor_response.py, direction.py, threshold.py, carry.py  
**Priority:** high

**R-FOUR-128 | TWO-78 Finite peaks off the lines**  
**Status:** Control / Failed-as-declared (parent), context (review)  
**Summary & key equation(s):** No control_outcome returned (local). At X=10000 in TWO-77 the zero-exception extrapolation misses (5,4) for R=5 and nine pairs for R=10. Exact census also at X=100,1000. Finite off-line exceptions preclude dropping O_R(1).  
**Artifacts:** REVIEW.tsv L128, TWO/RESULTS_INDEX.md L1009 • REPORT.md TWO-77 finite exceptions, peaks.py, peaks.txt, floor_response.py, direction.py, threshold.py, carry.py  
**Priority:** medium

**R-FOUR-129 | TWO-79 Sharp minimum of relative pairing sensitivity**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** TWO-72 equal input variances, primitive rotations. R=h²D_pair≥109/37 with unique minimum at (6,1). Stronger six-residue table and exact equality criterion by near-balanced rectangular counts. Conditioned mean uv/h. Integer variance minimized by adjacent integers since (c−t)(c−t−1)≥0. Parseval gives R=(81E C²−h²−4)/4. Residue 1 requires h≥37 and TWO-74 attains bound.  
**Artifacts:** REVIEW.tsv L129, TWO/RESULTS_INDEX.md L97 • REPORT.md TWO-79, boxes.py, boxes.txt, threshold.py, floor_response.py, direction.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-FOUR-130 | TWO-80 Small response and occupancy census**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Among 1314 primitive pairs through a=80, exactly 13 have R<3. All are (6k,1). Only those and (2,1) attain the respective TWO-79 bounds. Cube-root profiles and six window examples retained. geometry.py triangular weights direct exact census 1314, thirteen below three. geometry.log minimum 109/37.  
**Artifacts:** REVIEW.tsv L130, TWO/RESULTS_INDEX.md L493 • REPORT.md TWO-80, low.py, low.txt, roots.py, roots.txt, boxes.py, boxes.txt, floor_response.py, direction.py, threshold.py, carry.py  
**Priority:** high

**R-FOUR-131 | TWO-111 Cost census through n²**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-110 with h≤n² exactly n/3 designs have a+b=n and odd t=a−b in [1,n) prime to three. h=(n²+t²)/2. Complete enumeration checked through ℓ=5. h≤n² forces only a+b multiple n. Odd units below n number n/3. Substitution gives state formula from TWO-110.  
**Artifacts:** REVIEW.tsv L131, TWO/RESULTS_INDEX.md L607 • REPORT.md TWO-111, delay_size.py, delay_size.txt, threshold.py, carry.py  
**Priority:** high

**R-FOUR-132 | TWO-112 Flat-middle test cannot extend the range**  
**Status:** Control / Failed-as-declared (parent), context (review)  
**Summary & key equation(s):** No control_outcome returned. With primitive n=3^v₃(AB), the unique-representative regime h<6n leaves only h=5,13,17,41,53. All already covered by TWO-67. Flat middle control retained.  
**Artifacts:** REVIEW.tsv L132, TWO/RESULTS_INDEX.md L1171 • REPORT.md TWO-112, delay_size.py, delay_size.txt, threshold.py, carry.py  
**Priority:** low

**R-FOUR-133 | TWO-113 Memory cost versus pairing information**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** In primitive a+b=n=3^ℓ families with TWO-72 pairing perturbation, b=1 versus a−b=1 gives D_pair ratio asymptotic to n²/36 and carry-count ratio tending to two. Exact census through ℓ=8. h near n²/2 gives 9/(2h²)≈18/n⁴ while b=1 gives 1/(2n²), ratio n²/36.  
**Artifacts:** REVIEW.tsv L133, TWO/RESULTS_INDEX.md L613 • REPORT.md TWO-113, TWO-74, TWO-85, family_peak.py, family_peak.txt, floor_response.py, threshold.py, direction.py, carry.py  
**Priority:** high

**R-FOUR-134 | TWO-114 Almost periodic total pairing response**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Over all primitive a+b=n=3^ℓ designs, Σ n²D_pair=P(ℓ)+2 log(n)/(3n)+O(1/n). P is the absolutely convergent series of TWO-114 over coprime s,u prime to three. Boundary s=1 explains why a plain O(1/n) approximation fails. Small |m| fixes sign through least residue and b=(ni−m)/s. Summand dominated by 8/(s²u²). Odd periodic correction for s>1 cancels complete blocks leaving O(log(s)/(ns³)), s=1 contributes harmonic density 2/3.  
**Artifacts:** REVIEW.tsv L134, TWO/RESULTS_INDEX.md L619 • REPORT.md TWO-114, TWO-76, family_peak.py, family_peak.txt, comb_profile.py, comb_profile.txt, floor_response.py, threshold.py, direction.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-135 | TWO-115 Two separated accumulation points**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** For TWO-114, P(1)>1.036 and P(2)<0.996 via B=400 intervals with 7/B tail. Subsequence indices r+L! attain each limiting value for r=1,2. geometry.log exact rational B400 sums 1.03648 vs .97796. Even 7/400 tail separates. Factorial eventually divisible by each finite period.  
**Artifacts:** REVIEW.tsv L135, TWO/RESULTS_INDEX.md L625 • REPORT.md TWO-115, comb_profile.py, comb_profile.txt, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-136 | TWO-116 Persistent odd-even separation**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** For TWO-114, P(even)<0.99882, P(odd)>1.00397. Neither parity subsequence converges. Clock table extrema use gcd classes modulo 2520 and the proved 3/B tail. parity1200.txt upper adjusted by −4/1200 gives .998819155, odd lower 1.00397027345. gcd compatibility necessary and sufficient for individual rows. geometry.log separates 1 from 5 and 2 from 6.  
**Artifacts:** REVIEW.tsv L136, TWO/RESULTS_INDEX.md L631 • REPORT.md TWO-116, TWO-114–115, parity.py, parity.txt, parity720.txt, parity1200.txt, comb_profile.py, comb_profile.txt, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-137 | TWO-117 A parity detector from length three onward**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** For the TWO-114 complete family and ℓ≥3, Σ n²D_pair exceeds one exactly for odd ℓ. At ℓ=2 the sum exceeds one. Small lengths by direct sums and intervals, ℓ≥14 by explicit discrepancy. early_parity.txt all five intervals strictly on claimed sides. At 3^14 total (30(1+log n)/n+124/(n−4))<.00014 decreasing. Smaller delays use family_peak.txt.  
**Artifacts:** REVIEW.tsv L137, TWO/RESULTS_INDEX.md L637 • REPORT.md TWO-117, TWO-113–116, early_parity.py, early_parity.txt, family_peak.py, family_peak.txt, floor_response.py, direction.py, threshold.py, carry.py, parity.py, parity1200.txt, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-138 | TWO-118 Independent parity envelopes overlap**  
**Status:** Control / Failed-as-declared (parent), context (review)  
**Summary & key equation(s):** No control_outcome returned. For TWO-116 with T=2 the independent row extrema overlap at B=240,720,1200. Conditioning on more clock residues and tightening the tail resolves the overlap. Independent extrema lose shared phase constraint.  
**Artifacts:** REVIEW.tsv L138, TWO/RESULTS_INDEX.md L1177 • REPORT.md TWO-116, parity.py, parity.txt, parity720.txt, parity1200.txt  
**Priority:** low

**R-FOUR-139 | TWO-119 Single-rotation parity**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** At n=3^ℓ, ℓ≥3, b nearest 2n/5 and a=n−b, TWO-72 gives n²D_pair>1/20 iff ℓ odd. The ℓ=2 exception persists. Odd m magnitude one gives n²/(2N²)>1/18. Even magnitude two gives ≤1/32. Four-step increment 16n divisible by six preserves residual coefficients. Check even boundary ℓ=4 separately.  
**Artifacts:** REVIEW.tsv L139, TWO/RESULTS_INDEX.md L103 • REPORT.md TWO-119, fifth.py, fifth.txt, compact_grid.py, exact_grid.py, grid_limit.py, floor_response.py, direction.py, threshold.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-FOUR-140 | TWO-120 Any prescribed period in the scaled response**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** For integer r≥2, s=3^r+1, n=3^ℓ≥20s⁵, a=n−b with b nearest n/s prime to three, 2((s−1)²+1)h D_pair determines ℓ modulo r by nearest reciprocal square. Absolute readout error ≤1/(2s³) allowed. Two periods each checked at r=2 through 10. Nearest unit displacement |m|=1 or s−3^t via 3^r=−1 mod s. Distinct inverse squares separated ≥1/s³. Error O(s^6/n²) below half spacing at 20s⁵.  
**Artifacts:** REVIEW.tsv L140, TWO/RESULTS_INDEX.md L37 • REPORT.md TWO-120, period_read.py, period_read.txt, threshold.py, floor_response.py, direction.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-FOUR-141 | TWO-141 Exact linear stability for each rotation**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-13 for unconstrained estimates the sharp factor is 3/2 if b=1 or a−b=1, two otherwise. Normalized views suffice for the lower bound. Probability recovery with low totals and m=0 has sharp factor two when a−b,b>1. Corner exclusion b(a−b)<a leaves square or missing-corner rectangles or plain cross. replay/fixed_factor.log exact signed dual LP matches 58 and 273. Square change (−1,3,−1,−1)/2 and TWO-14 rectangle (−1,1,0,−1,2,−1) sum zero and attain 3/2 and 2.  
**Artifacts:** REVIEW.tsv L141, TWO/RESULTS_INDEX.md L727 • REPORT.md TWO-141, TWO-14, TWO-138–140, adjacent.py, adjacent.txt, fixed_factor.py, shapes.py, certificate.py, threshold.py, carry.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-142 | TWO-142 Local shape census**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Primitive a≤40. Local dual optima give 58 rotations with maximum 3/2 and 273 with maximum two. Group multiplicities retained through a=5. geometry.log 58 exceptional and 331−58=273 other primitive parameters, conditional on TWO-141 shape theorem.  
**Artifacts:** REVIEW.tsv L142, TWO/RESULTS_INDEX.md L1069 • REPORT.md TWO-142, fixed_factor.py, fixed_factor.txt, shapes.py, certificate.py, carry.py  
**Priority:** medium

**R-FOUR-143 | TWO-143 Complete fixed-rotation stability table**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** For primitive rotations with three nonnegative views within known ε of a common probability law and probability-valued output, sharp normalized factor is 3/2 if b or a−b is one, 2 otherwise. Table includes low, high and unrestricted totals via TWO-144–145. replay/skinny.log sum-view weights (0,0,1) give nonpositive excess for every selected subset by maxima over sizes. Normalization cancels total residual, TWO-146 intervals meet simplex. TWO-141 zero-sum witnesses supply lower bounds. Other totals TWO-144–145.  
**Artifacts:** REVIEW.tsv L143, TWO/RESULTS_INDEX.md L31 • REPORT.md TWO-143–145, TWO-138–141, skinny.py, skinny.txt, partial.py, hit.py, shapes.py, certificate.py, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-FOUR-144 | TWO-144 Sharp exceptional-family cost without normalization**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-143 with b=1 or a−b=1 and N states, unrestricted, all high or all low reported totals have sharp factor 2−2/N. Shared mass budget bounds nonempty selected-group excess by min(0,T−2). replay/skinny_budget.log all E and E−T+2 maxima zero, so aggregate E−T≤−2≤−2k/N. High point masses force 2−2/N. Low reference mass 2ε each loses any one site to normalize, forcing (1/N)/ε same.  
**Artifacts:** REVIEW.tsv L144, TWO/RESULTS_INDEX.md L733 • REPORT.md TWO-144, skinny_budget.py, skinny_budget.txt, skinny.py, partial.py, hit.py, shapes.py, certificate.py, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-145 | TWO-145 Sharp unrestricted cost at every other rotation**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-143 with b,a−b>1 and m upper-left crosses including reversals, unrestricted or all high totals have factor 2+max(0,m−4)/(4m), interpreted as 2 at zero. All low totals give 2+max(0,m−4)/N. replay/cross_budget.log E≤0 through three and E≤min(1,T/4) thereafter. Optimize at T=0,4 then k≥4p. Corner change (−1,2,−1,−1,2,3) totals four and bin increments in [0,2]. Active maxima sum 13m ε so (13m−4m−4)/(4m) attained with reserves.  
**Artifacts:** REVIEW.tsv L145, TWO/RESULTS_INDEX.md L739 • REPORT.md TWO-145, TWO-134–135, TWO-138, cross_budget.py, cross_budget.txt, skinny_budget.py, skinny.py, partial.py, hit.py, shapes.py, certificate.py, raw_bounds.py, raw_bounds.txt, handoffs.md, outbox.jsonl  
**Priority:** high

**R-FOUR-146 | TWO-146 Exact minimax radius for one set of readings**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Primitive rotations, three compatible views with known absolute bin error, probability output. Groupwise mass projection and coordinate extrema give the exact radius as maximum of half width, average upper capacity deficit and sorted lower endpoint excess. O(N log N) rational operations on enumerated support. Global mass imposes complementary interval on each group since independent sums fill intervals. Radius boxes intersect simplex iff nonempty and lower sum ≤1≤upper sum. Sorting u reduces lower sum to prefix maxima.  
**Artifacts:** REVIEW.tsv L146, TWO/RESULTS_INDEX.md L745 • REPORT.md TWO-146, minimax.py, minimax.txt, probability.py, certificate.py, shapes.py, tomography.py, carry.py  
**Priority:** high

**R-FOUR-147 | TWO-147 All three radius terms can dominate**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-146 three U345 cases each have a different unique maximizing term. Normalized perturbation checks give factors 3/2 at (2,1) and 2 at (5,2). 3/80<1/21, 20/21>1/2 and 3/200>1/84. Parent minimax.py triples isolate all three obstructions.  
**Artifacts:** REVIEW.tsv L147, TWO/RESULTS_INDEX.md L751 • REPORT.md TWO-147, minimax.py, minimax.txt, probability.py, certificate.py, shapes.py, tomography.py, carry.py  
**Priority:** high

**R-FOUR-148 | TWO-148 Local feasibility without global normalization**  
**Status:** Control / Failed-as-declared (parent), context (review)  
**Summary & key equation(s):** No control_outcome returned. U345 exact views from measures of masses zero and two pass all local constraints but both trigger inconsistent global total. Zero and double mass each violate exact simplex total.  
**Artifacts:** REVIEW.tsv L148, TWO/RESULTS_INDEX.md L1075 • REPORT.md TWO-148, minimax.py, minimax.txt, probability.py, certificate.py, shapes.py, tomography.py, carry.py  
**Priority:** medium

**R-FOUR-149 | TWO-149 Exact smallest compatible bin budget**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** For three rational x,y,x+y views on a primitive carry support, monotone local dual cuts give the smallest uniform absolute error allowing a common probability law and construct it. Finite termination with rational operations. Nonnegative dual yields necessary affine bound touching current optimum. Violated slope positive by eventual feasibility. Fixed basis set finite, cuts permanent as t grows. Common interpolation realizes total one.  
**Artifacts:** REVIEW.tsv L149, TWO/RESULTS_INDEX.md L757 • REPORT.md TWO-149 and TWO-152, fit.py, fit.txt, fit_revised.txt, minimax.py, probability.py, certificate.py, shapes.py, tomography.py, carry.py  
**Priority:** high

**R-FOUR-150 | TWO-150 Optimal compatible estimate can cost more**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-146 imposing original bin constraints on the estimate gives radius between R and 2R. Two of ten U345 examples at budget 1/25 show strict increase. In case zero 431/8400 rises to 31/600. Adding endpoint constraints gives exact compatible radius. Diameter ≤2R by triangle inequality. Case zero gap 31/600−431/8400=1/2400.  
**Artifacts:** REVIEW.tsv L150, TWO/RESULTS_INDEX.md L763 • REPORT.md TWO-150, fit.py, fit.txt, fit_revised.txt, minimax.py, probability.py, certificate.py, shapes.py, tomography.py, carry.py  
**Priority:** high

**R-FOUR-151 | TWO-191 Unrestricted sparse minimax law raises universal lower bound**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** At (8,3) with TWO-180 labels of counts 1,1,1,Q−3 for integer Q≥12, among shortest optimal common-tolerance cycles the minimum worst absolute systematic site error equals 2−2(floor(Q/3)+1)/Q, approaching 4/3. No run restrictions. All distances checked for Q=12…500. Double hit iff circular distance of starts <M. Farey neighbor gap ≤1/(2(K−1))<2/Q in interior for Q≥12, initial bracket uses 1/K. Consecutive triple has maximal distance two, first hit strictly after Q/3.  
**Artifacts:** REVIEW.tsv L151, TWO/RESULTS_INDEX.md L919 • REPORT.md TWO-191, TWO-180, TWO-175, sparse_arc.py, sparse_arc.txt  
**Priority:** high

**R-FOUR-152 | TWO-192 Four rare slots raise the unrestricted lower bound to 7/5**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** At (8,3) under TWO-180 labels with counts 1,2,1,Q−4, odd Q≥101 with K=floor(Q/5)+1 odd, minimum worst site error over systematic samples on shortest one-draw optimal cycles is 2−3K/Q. The limiting lower bound 7/5 improves TWO-191. Odd K controls half-end gap. Pair costs force B and AC distances ≤2. Cross pairs ≤3 force four consecutive sites. Missed triple near half costs 3M/Q>T. Construction 0,2,3,4 attains.  
**Artifacts:** REVIEW.tsv L152, TWO/RESULTS_INDEX.md L925 • REPORT.md TWO-192, TWO-191, TWO-180, sparse4.py, sparse4.txt  
**Priority:** high

**R-FOUR-153 | TWO-193 Finite four-slot search and parity exception in argument**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** Ten odd Q between 13 and 127 in sparse4.txt all admit the optimal slots A=0,C=2,B={3,4}. For even K the naive Farey gap estimate near 1/2 misses by up to one denominator step. TWO-192's exact formula in that remaining class was initially unresolved and is settled by TWO-194. Even K exception linked to TWO-194.  
**Artifacts:** REVIEW.tsv L153, TWO/RESULTS_INDEX.md L1123 • REPORT.md TWO-192 and TWO-194, sparse4.py, sparse4.txt  
**Priority:** medium

**R-FOUR-154 | TWO-194 Exact minimax for every odd Q≥101**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-192 remove the K odd restriction. For even K the only possible escaping cross distance (Q−3)/2 cannot occur simultaneously on all four cross pairs. Resolves TWO-193. One exceptional cross implies four because within-pair distances ≤2. Two common far neighbors force 2x=2y and hence x=y at odd Q.  
**Artifacts:** REVIEW.tsv L154, TWO/RESULTS_INDEX.md L931 • REPORT.md TWO-194, TWO-192, sparse4.py, sparse4.txt  
**Priority:** high

**R-FOUR-155 | TWO-195 Complete four-slot law including even periods**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-192 for every Q≥5 the exact minimax error is 2−3(floor(Q/5)+1)/Q except Q=5,8,10,11,14,20 where numerators over Q are 6,9,12,14,18,26. Uniform proof from 46 and finite enumeration through 45. Extends TWO-194. For Q≥46 close classes transitive, two distinct centers sharing far neighbors would be antipodal contradicting closeness. slots.py exhaustive Q=5..45 checks both extrema and reproduces all six exceptions.  
**Artifacts:** REVIEW.tsv L155, TWO/RESULTS_INDEX.md L121 • REPORT.md TWO-195, TWO-192, TWO-194, sparse4.py, periods4.py, periods4.txt, even4.txt  
**Priority:** highest

**R-FOUR-156 | TWO-196 Five rare slots retain the four-slot optimum**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-180 with counts 1,2,2,Q−5 and Q≥101, shortest optimal cycles have minimum worst systematic site error 2−3(floor(Q/5)+1)/Q. Each three-slot set with strictly smaller error must be consecutive. Ten finite searches at 13…127 match the four-slot costs. Odd near-third M overlaps far triple, even odd M below half misses it. Consecutive AB and AC leave BC gap at M just below 2Q/5 with loss 4M/Q>T.  
**Artifacts:** REVIEW.tsv L156, TWO/RESULTS_INDEX.md L937 • REPORT.md TWO-196, TWO-195, TWO-192, sparse5.py, sparse5.txt, sparse4.txt  
**Priority:** high

**R-FOUR-157 | TWO-197 Standalone engine demonstration**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAMcalc 3.0.0 U345 with all nine balanced input pairs from zero closes at 21 carries. In the stated loop order the eighth state is 1/5−3i/5. replay/demo2.py and demo2.log. Denominator invertible mod three, subtract balanced residues then divide. BFS exhausts 21 with eighth 1/5−3i/5.  
**Artifacts:** REVIEW.tsv L157, TWO/RESULTS_INDEX.md L943 • REPORT.md Try it with the engine alone, overview.md, first_steps.py, first_steps.txt, carry.py, carry.txt, GUIDE.md, CAPABILITIES.md, UPGRADE_INDEX.md, record_check.py, record_check.txt  
**Priority:** high

**R-FOUR-158 | TWO-198 Rare-pair graph bandwidth survey**  
**Status:** Control / Failed-as-declared (parent), context (review)  
**Summary & key equation(s):** No control_outcome returned. Local survey of 205,140,307 affinely independent template sets with 5–7 choices and bin ranges ≤1, one dominant choice, others once, found no rare-pair graph of linear bandwidth three. Maximum bandwidths 2,1,2 respectively. Graph survey retained.  
**Artifacts:** REVIEW.tsv L158, TWO/RESULTS_INDEX.md L1129 • REPORT.md TWO-198, rare_graph.py, rare_graph.txt, runs.py, reorder.py, placing.py, boxsets.py, minors.py, certificate.py  
**Priority:** medium

**R-FOUR-159 | TWO-199 Exact three-point sampling frontier**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** On (5,2) full rectangle with prime Q≥47, dominant af, one each cf,be,ad,adf,acf, completion to total three and shortest optimal one-draw cycles. For r=1,2,3 broken edges, undominated uniform-phase and uniform-size summed squared losses (7+r)(1−1/Q²)/6 pair with worst absolute systematic site losses 2−2(floor(Q/(6−r))+1)/Q. Additional small enumerations Q=17,23,31. Prime gcd weights price each extra run equally. One break forces distance four, two breaks cannot use only steps ≤2 with three unit and two double steps by parity. Five-cycle needs nonunit step. Farey first hit bounds attained by displayed lists.  
**Artifacts:** REVIEW.tsv L159, TWO/RESULTS_INDEX.md L115 • REPORT.md TWO-199, TWO-198, TWO-178, TWO-191, TWO-192, frontier.py, frontier.txt, first_hit.inc, sparse_arc.py, rare_graph.py, rare_graph.txt, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-FOUR-160 | TWO-200 Missing double-hit helper**  
**Status:** Control / Failed-as-declared (parent), context (review)  
**Summary & key equation(s):** No control_outcome returned. Missing input filename to sed omitted first in local frontier.py, causing NameError before results. Corrected via first_hit.inc from sparse_arc.py. Missing helper retained.  
**Artifacts:** REVIEW.tsv L160, TWO/RESULTS_INDEX.md L1201 • REPORT.md TWO-199, frontier.py, frontier.txt, first_hit.inc, sparse_arc.py  
**Priority:** low

**R-FOUR-161 | TWO-201 Complete composite-period sampling frontier**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under TWO-199 with any Q≥121, the three standard distance lists remain optimal. A fourth undominated cost pair appears exactly for Q≡5 mod 10 (111EE) or Q≡4,6 mod 8 (112EE), E=floor(Q/2)−1. The proof reduces to 28 even and 30 odd walk types and 120 residue classes. geometry.py signed walks excluding repeated sites give 28/30 multisets, all 120 residue classes pass. G(E±1) depends only on small gcds or Q²/4. Ordering stabilizes by leading quadratic gap over bounded residues.  
**Artifacts:** REVIEW.tsv L161, TWO/RESULTS_INDEX.md L49 • REPORT.md TWO-201, TWO-199, TWO-195, TWO-178, composite.py, composite.txt, handoffs.md, outbox.jsonl  
**Priority:** highest

**R-FOUR-162 | THREE-60 Integrated programming and readout**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** SAMcalc 3.0 composition at nine sites. Opposite target words of order four produced one summary [7,38] and scale seven. The same damaged observation gives costs (+,−)=(1,2) for either target. No control_outcome returned. replay/word.log first two exact_walk returns opposite words at scale seven. Signed supports 1−z−z³+z⁴=(1−z)(1−z³) gives order four.  
**Artifacts:** REVIEW.tsv L162, THREE/RESULTS_INDEX.md L637 • REPORT.md THREE-60, intro-extra.md, GUIDE.md, CAPABILITIES.md, lab.py, lab_examples.sh, lab.log, thinbuild.py, optimal.py, realize.py, readout.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-FOUR-163 | THREE-61 Several final trits per site**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** m=3q=3^a, a≥2, k≥1, q≤r<m. A common sufficiently long class of level-zero doubles writes every residue vector mod 3^k of mod-three order r with q-spaced fiber sums zero. Exactly 2·3^(m−r−1+2q(k−1)) messages. Zero-fold lift is (z^q−1) times degree <e polynomial, hence modulus 3^k maps exactly to π^(ek+q). Leading order fixes r zeros and sign at mod three, each additional digit e free. THREE-62 supplies unit adjustment.  
**Artifacts:** REVIEW.tsv L163, THREE/RESULTS_INDEX.md L151 • REPORT.md THREE-61–63, layers.py, layers.log, observe.py, realize.py, samcalc_v3_0.py, outbox.jsonl lines 25–26.  
**Priority:** highest

**R-FOUR-164 | THREE-62 Local unit generation by row ratios**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** THREE-61, ζ primitive m-th root over the 3-adics. Translation, (2+ζ^(4b))/(2+ζ^b) and (1+ζ^c+ζ^(dc))/(2+ζ^c), b=4^i, c=±b, d=3 or q generate all finite principal unit quotients. Norm descent to the cube-root field and cyclic lifting. Norm of translation handles torsion. δ=2^q+1 has valuation a by cubing, real ratio differs by valuation a. Conjugate quotient logarithm −6(ω−ω²) primitive. Norm-one telescoping gives σ(y)/y. Quotient stable by unit ratios over b, σ−1 surjective yet nilpotent mod cubes, hence trivial.  
**Artifacts:** REVIEW.tsv L164, THREE/RESULTS_INDEX.md L217 • REPORT.md THREE-62, layers.py, layers.log, observe.py, realize.py, samcalc_v3_0.py, outbox.jsonl lines 25–26.  
**Priority:** high

**R-FOUR-165 | THREE-63 Finite higher-digit programs**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-61 the given inventory suffices in O(m²3^k+mk) rows. Twenty-one local examples agreed with exact_walk for (m,k)=(9,2),(9,3),(9,4),(27,2), pivot counts 11,17,23,35. No control_outcome returned. Depth min(3s,e+s) reaches 3q after a cubings then gains e each time. O(m) types times m3^(k−1) plus baseline. Six orders times three precisions plus three =21.  
**Artifacts:** REVIEW.tsv L165, THREE/RESULTS_INDEX.md L817 • REPORT.md THREE-63, layers.py, layers.log, observe.py, realize.py, samcalc_v3_0.py.  
**Priority:** medium

**R-FOUR-166 | THREE-64 Constant two-guard normalized products**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Any finite list of uniform integer triples on a cyclic ternary ring, k≥1. After complete top removal, reduce each normalized product modulo 3^(k+2) to get the last k trits exactly, for every multiplication tree. Cyclic product count O(∑log(1+n_i)) for multiplicities n_i. Clipped content defect ≤2 since reduced orders <3q. Weight loss e per division exactly charged to order decrease, discarded terms weight e(k+2)≥r+ek+q+1 forces final k digits unchanged.  
**Artifacts:** REVIEW.tsv L166, THREE/RESULTS_INDEX.md L139 • REPORT.md THREE-64, guard.py, guard.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 27.  
**Priority:** highest

**R-FOUR-167 | THREE-65 One guard fails at fifteen repeats**  
**Status:** Control / Failed-as-declared (parent), context (review)  
**Summary & key equation(s):** Nine sites, binary powering of (0,0,1), k=1,2,3 first miss at repeat 15 with one guard. Seeded local suite of 1500 lists matched with two, retained zero/one-guard misses. No control_outcome returned. One-guard negative retained.  
**Artifacts:** REVIEW.tsv L167, THREE/RESULTS_INDEX.md L823 • REPORT.md THREE-65, minimal.py, minimal.log, guard.py, guard.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 27.  
**Priority:** medium

**R-FOUR-168 | THREE-66 Hundred-trit compressed program**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** THREE-61 on nine sites, r=3, k=2,10,40,100, each target realized by 11 row types. At k=100 exact length 13915193059764305937984450503671774362956903094021. First depth-based bound underestimated a final multiply in some trees. Corrected with one extra level and checked by independent constant-guard replay. No control_outcome returned. replay/word.py independently normalized cyclic products and orders by binary multiplicity. All four target vectors exact including 100-trit length in word.log. K=D−floor((D−3)/6).  
**Artifacts:** REVIEW.tsv L168, THREE/RESULTS_INDEX.md L223 • REPORT.md THREE-66, depth-first.py, compressed.py, compressed.log, program-2.json, program-10.json, program-40.json, program-100.json, guard.py, guard.log, layers.py, realize.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-FOUR-169 | THREE-67 Complete future last-digit invariant**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-01 for k≥1 include projected normalized coefficients v_i in y=z−1 modulo 3^(k+[i<r]) at each uncovered level with r=2qK−S. This is necessary and sufficient for all continuation scales and last k site digits. One additional probe per uncovered level beyond the projected readings suffices. Probe y^(m−r) kills exactly degree ≥r after one division. For r>e folding drops ≥2 since c≤w+1 gives c+floor((3(D−cq)−q)/(2q))≥w+2, larger c direct. y^q divisible by three on fold, so low terms forced mod 3^(k+2).  
**Artifacts:** REVIEW.tsv L169, THREE/RESULTS_INDEX.md L145 • REPORT.md THREE-67, tails.py, tails.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 27.  
**Priority:** highest

**R-FOUR-170 | THREE-67a Superseded second prefix**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** With all projections in THREE-67, the earlier sufficient state retained k+[i<r]+[i<r−2q] digits of each transformed coefficient and allowed two probes beyond the current reading. THREE-67 proves that one additional prefix and one additional probe suffice. The multiplication rule of THREE-64 still requires two guards. Earlier prefix contains current sufficient data. Fold implication THREE-67 makes its second digit redundant, preserving sufficiency.  
**Artifacts:** REVIEW.tsv L170, THREE/RESULTS_INDEX.md L955 • REPORT.md THREE-67a and THREE-67–68, outbox.jsonl line 27, tails.py, tails.log, guard.py, guard.log, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-FOUR-171 | THREE-68 Last-digit probe partitions**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Three-site shift example separates after a unit double. Nine-site canonical three-row multisets, k=1, give 1886 summary/current classes and 3930 continuation classes. k=2 yielded 7129 for both. Local comparisons had no control_outcome returned. (2+z)^2 gives (4,4,1) mod z³−1. Cube gives (9,12,6), after division (3,4,2) and translate separate.  
**Artifacts:** REVIEW.tsv L171, THREE/RESULTS_INDEX.md L829 • REPORT.md THREE-68, tails.py, tails.log, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-FOUR-172 | THREE-99 Preliminary design and threshold failure**  
**Status:** Control / Failed-as-declared (parent), context (review)  
**Summary & key equation(s):** Under THREE-98 the preliminary 2a design passed through depth 8. Moving threshold two off the bottom with all others above three collapsed a lone C₀ and D₁. The corrected optimum passed all representative histories at depths 1–9,16,24. Local tests, no control_outcome returned. Threshold failure motivates new two-step correction.  
**Artifacts:** REVIEW.tsv L172, THREE/RESULTS_INDEX.md L877 • REPORT.md THREE-99 (failed variant described there), pair_probe.py, pair_probe.log, pair_exact.py, pair_exact.log, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-FOUR-173 | THREE-100 Two batches for two steps**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-98 with two batches, b intervals for 1≤b≤a+1 give b−1+2 ceil((a+1)/b)+2 calls via cumulative counts of virtual locations i,min(a,max(i+1,j)) for i≤j including inert padding at a. Two doubles together incur extra division, matching delayed second virtual position. Two intervals cost 2L plus boundary thresholds, minimize b+2a/b at √(2a).  
**Artifacts:** REVIEW.tsv L173, THREE/RESULTS_INDEX.md L883 • REPORT.md THREE-100, two_round.py, two_round.log, pair_probe.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 41.  
**Priority:** medium

**R-FOUR-174 | THREE-101 Matching two-batch leading constant**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-100 deterministic worst-case exact optimum (2√2+o(1))√a as a grows. A sliding pair of intervals leaves a rectangle whose edge pairs must be separated by the second batch. Geometric scale selection makes exceptional cuts o(k), harmonic mean gives ≥(2−o(1))a/k. Simultaneous split along both edges can affect only first y pair removed. AM-GM gives 2√2.  
**Artifacts:** REVIEW.tsv L174, THREE/RESULTS_INDEX.md L553 • REPORT.md THREE-101, two_round.py, two_round.log, pair_probe.py, observe.py, samcalc_v3_0.py.  
**Priority:** high

**R-FOUR-175 | THREE-102 Virtual count replay**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-100 checked all interval counts through depth 9, additional choices at 12,24,48. At 48 levels 4753 histories required at most 8+13 calls. No control_outcome returned. At depth 48 two types per level give 1+96+96×97/2=4753 multisets. Nine intervals give eight boundaries and 2ceil(49/9)+2=14 upper, observed 13.  
**Artifacts:** REVIEW.tsv L175, THREE/RESULTS_INDEX.md L889 • REPORT.md THREE-102, two_round.py, two_round.log, pair_probe.py, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-FOUR-176 | THREE-103 Sparse recovery by scale rises**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-35 each new split forces a strict increase in projected scale. With 1≤n≤a the leading n log₂(a/n)+O(n) adaptive query bound is attainable with no probe longer than a+3 rows. Folding cannot increase scale. Each new split raises it and total scale ≤n. Plateau implies D_j<3^j hence no saving, propagate summary without further measurement.  
**Artifacts:** REVIEW.tsv L176, THREE/RESULTS_INDEX.md L559 • REPORT.md THREE-103, plateau.py, plateau.log, bounded.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 42.  
**Priority:** high

**R-FOUR-177 | THREE-104 All fixed rounds for fixed bounded histories**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** At most n≥1 active rows, R≥1 adaptive rounds, both fixed, a→∞. Exact worst-case deterministic scale recovery takes Θ_(n,R)(a^(1/R)) calls by subdivision before a restricted fixed final design. Only n rising intervals per round. Nested ceilings reduce to b, marking successors handles first plateau. One-step decision tree needs (calls+1)^R≥a.  
**Artifacts:** REVIEW.tsv L177, THREE/RESULTS_INDEX.md L565 • REPORT.md THREE-104, plateau.py, plateau.log, bounded.py, single.py, batches.py, optimal.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 42.  
**Priority:** high

**R-FOUR-178 | THREE-105 Probe length versus calls**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** On the same seeded a=81,n=2 histories as THREE-36, peak adaptive calls 36→28, peak length 252→84. At a=n=4 calls increased 15→18 with length 25→7. All summaries matched, no control_outcome returned. plateau.log at 81 matches 28,84,197. Call drop 8, length drop 168, small-depth increase retained.  
**Artifacts:** REVIEW.tsv L178, THREE/RESULTS_INDEX.md L895 • REPORT.md THREE-105, plateau.py, plateau.log, bounded.py, sparse.py, sparse.log, observe.py, samcalc_v3_0.py.  
**Priority:** medium

**R-FOUR-179 | THREE-106 Two digits retain all messages indefinitely**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-71 or THREE-73, unit pulses forever distinguish all messages by two normalized digits per site. At t=1+l+2qn, 0≤l<2q, n≥0, one digit shows 3^(2q−1−l) patterns. At t=0 just one. At order q folds vanish mod nine since c≤2w gives gap ≥w+1. Unit cycling preserves all low words. Current equality mod nine implies next order-q equality mod three through at most one division. y^l deletes l free coefficients.  
**Artifacts:** REVIEW.tsv L179, THREE/RESULTS_INDEX.md L25 • REPORT.md THREE-106, broad.py, broad.log, pulse.json, walkview.py, walkview.log, walk.html, walkview.html.in, repair.py, reveal.py, samcalc_v3_0.py, outbox.jsonl line 43.  
**Priority:** highest

**R-FOUR-180 | THREE-107 Offline catalogue explorer**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** 26,487 exact_walk tables for all nine-site catalogue inputs and t=0…108. Node DOM fixture checked 52,974 displays, example controls and 4374 single errors. Local checks, no control_outcome returned. Rendering diagnostics THREE-108–109. 243×109=26487, times two precisions 52974. Single-error placements 243×9×2=4374. DOM fixture distinct from screenshot.  
**Artifacts:** REVIEW.tsv L180, THREE/RESULTS_INDEX.md L349 • REPORT.md opening and THREE-107, walk.html, walkview.html.in, walkview.py, walkview.log, walkview_check.js, walkview_check.log, pulse.json, repair.py, reveal.py, samcalc_v3_0.py, outbox.jsonl line 43.  
**Priority:** high

**R-FOUR-181 | THREE-108 Firefox preview stopped**  
**Status:** Open / Diagnostic (parent), context (review)  
**Summary & key equation(s):** Outside SAM, optional headless screenshot attempt terminated with a segmentation fault including on about:blank. No control_outcome returned. Layout unchecked. Firefox diagnostic retained.  
**Artifacts:** REVIEW.tsv L181, THREE/RESULTS_INDEX.md L991 • REPORT.md THREE-108, preview.sh, preview.log, preview-version.log, preview-blank.log, walk.html.  
**Priority:** low

**R-FOUR-182 | THREE-119 Optimal minimum harmonic separation**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-118 picking the largest first-harmonic magnitude at each word maximizes minimum squared separation at 0.0000598679833361687… . All nine closest pairs are forced rotations. SAMcalc 96-trit finite certificate, no control_outcome returned. Floating search superseded. replay/word.log checks all 243 bright means against rotated alternatives, nine nearest pairs forced. Any design contains those pairs hence no greater separation. Floating cross-check, exact intervals in bright.log.  
**Artifacts:** REVIEW.tsv L182, THREE/RESULTS_INDEX.md L445 • REPORT.md THREE-119, catalog_probe.py, catalog_probe.log, alternatives.py, alternatives.log, alternatives.json, bright.py, bright.log, bright.json, forced.json, sampling.py, pulse.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 46.  
**Priority:** high

**R-FOUR-183 | THREE-120 Near-optimal four-step sample cost across all encoders**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Over deterministic encoders in THREE-118, at 216 pulses and iid endpoints with worst-message error ≤10%, optimum (1093700000000000,1094300000000000]. Lower by 108 forced messages, upper by bright.json, >58.9% saving over THREE-113. Local numerical checks, no control_outcome returned. At μ=1.09e14 jitter terms <2.78e−6. Parent bright_plane.log forced prior and full worst risks clear .1 by >2.8e−5 before transfer. Restriction gives universal lower and constructive upper after total margin.  
**Artifacts:** REVIEW.tsv L183, THREE/RESULTS_INDEX.md L79 • REPORT.md opening and THREE-120, bright_plane.py, bright_plane.log, bright_weights.json, bright_probe.py, bright_probe.log, plane_refine.py, geometry_probe.py, pulse.json, bright.json, forced.json, alternatives.json, bright.py, bright.log, samcalc_v3_0.py, outbox.jsonl line 47.  
**Priority:** highest

**R-FOUR-184 | THREE-121 Every subsequent clock repeat**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-113 and THREE-120 at any t≥216 extra pulses multiply both endpoints by ρ^(−2(t−216)), rounding upper up. Every 108-step repeat scales the bounds by 141156.52692209739… . Pulse multiplies leading mean by ρ times a rotation. Information Nρ^(2t) fixed under rescaling, higher-mode ratios decrease. Extra 108 costs ρ^−216.  
**Artifacts:** REVIEW.tsv L184, THREE/RESULTS_INDEX.md L451 • REPORT.md THREE-121, recurrence_price.py, recurrence_price.log, plane.py, plane.log, bright_plane.py, bright_plane.log, pulse.json, weights.json, bright.json, bright_weights.json, forced.json, samcalc_v3_0.py, outbox.jsonl line 48.  
**Priority:** high

**R-FOUR-185 | THREE-122 Binary sensor beats original full readings**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-120 with preplanned partitions and randomized decoding, rotating a four-site binary mask gives ≤2641463209577214 trials, fewer than original full-site pulse.json needs. Any binary design needs ≥2636638619240086 trials. Four consecutive sites and complement attain η₂. Three rotations cancel anisotropy, 1.095e15/.41454296847≈2.64146e15 below original lower.  
**Artifacts:** REVIEW.tsv L185, THREE/RESULTS_INDEX.md L457 • REPORT.md THREE-122–127, sensors.py, sensors.log, sensor_plane.py, sensor_plane.log, sampling.py, bright.json, bright_weights.json, bright.log, forced.json, plane.log, samcalc_v3_0.py, outbox.jsonl line 49.  
**Priority:** high

**R-FOUR-186 | THREE-123 Exact partition efficiencies**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-122 with 2≤b≤9 labels, η=∑|∑_A ζ^j|²/(9|A|) over classes is maximized by balanced contiguous arcs. Three rotations average the first-mode matrix to ηI. η₂≈0.414543, η₃≈0.712386. No control_outcome returned. Projection selects largest s cosines, hence contiguous arcs. replay/word.log enumerates partitions. Averaging symmetric tensor over three rotations kills traceless component.  
**Artifacts:** REVIEW.tsv L186, THREE/RESULTS_INDEX.md L463 • REPORT.md THREE-123, sensors.py, sensors.log, sampling.py, samcalc_v3_0.py.  
**Priority:** high

**R-FOUR-187 | THREE-124 Constructive count at all alphabets**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-122–123 the bright.json schedule attains error ≤0.1 per message with 3 ceil(1095000000000000/(3η_b)) trials. Transfer costs <0.000045, worst error upper <0.099946531. No control_outcome returned. Balanced schedule has reference expectation ≥1.095e15/27>4e13 per cell. Isotropic norm 2Nη|u|² transfers full decoder with slack.  
**Artifacts:** REVIEW.tsv L187, THREE/RESULTS_INDEX.md L469 • REPORT.md THREE-124, sensor_plane.py, sensor_plane.log, sensors.py, sensors.log, sampling.py, bright.json, bright_weights.json, samcalc_v3_0.py.  
**Priority:** high

**R-FOUR-188 | THREE-125 Converse for all preplanned sensors**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-122–123 N≤1093000000000000/η_b cannot achieve 0.1 worst-message error, even for randomized preplanned maps with known seed. Forced rotated pairs have mean reference information ≤6.5682, tangent lower bound exceeds 0.1. Mean J bounded by rotation trace, second derivative of entropy controls KL, mean value controls variance. Tangent intercept .21247 below small-J .249 bound. .10001097−.000003>.1 even after mixing seeds.  
**Artifacts:** REVIEW.tsv L188, THREE/RESULTS_INDEX.md L475 • REPORT.md THREE-125, sensors.py, sensors.log, sampling.py, bright.py, bright.log, bright.json, forced.json, samcalc_v3_0.py.  
**Priority:** high

**R-FOUR-189 | THREE-126 Self-contained normal error estimate**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Outside SAM, probability. Sum of independent centered variables of total variance one and absolute individual bounds d has distribution function within 12d of standard normal. Used with d=2.3·10^(−7). Clipped b yields weighted small-ball probability ≤2d by independence. Stein derivative errors twice d(√(π/2)+4) <12d, one-sided limit permits atoms.  
**Artifacts:** REVIEW.tsv L189, THREE/RESULTS_INDEX.md L481 • REPORT.md THREE-126 proof and THREE-125 application.  
**Priority:** high

**R-FOUR-190 | THREE-127 Optimal fixed alphabet is ternary**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** At 216 pulses over four-step encoders of THREE-118, preplanned b-cell sensors 2≤b≤9, iid endpoints and error ≤10% per message, b=3 uniquely minimizes fixed recording cost N log₂ b. Three adjacent blocks of three suffice within the certified bracket. No control_outcome returned. replay/word.log ternary upper 2.43623 versus binary lower 2.63664 and all others ≥2.64602 in 10^15 bits, rounding harmless.  
**Artifacts:** REVIEW.tsv L190, THREE/RESULTS_INDEX.md L91 • REPORT.md THREE-127, sensors.py, sensors.log, sensor_plane.py, sensor_plane.log, sampling.py, bright.json, bright.log, bright_weights.json, forced.json, samcalc_v3_0.py, outbox.jsonl line 49.  
**Priority:** highest

**R-FOUR-191 | THREE-128 One balanced endpoint trit works, the other is silent**  
**Status:** Unconditional (parent), checked (review)  
**Summary & key equation(s):** Under THREE-118 the low site trit has identical uniform law for every message and pulse time. The high site trit is a rotation of the optimal three-block partition for THREE-122–127 at t=216. Balanced low groups are residue fibers uniform by lower cover, invariant under convolution. High groups contiguous triples achieve η3 with isotropic symmetry without changing setting.  
**Artifacts:** REVIEW.tsv L191, THREE/RESULTS_INDEX.md L109 • REPORT.md THREE-128, bright.py, bright.log, sensors.py, sensors.log, sensor_plane.py, sensor_plane.log, bright.json, bright_weights.json, samcalc_v3_0.py.  
**Priority:** highest

## Shared review evidence
R-FOUR-101 through 110 use hierarchy.md, including the derived allocation penalty. R-FOUR-048 and 146–150 use CONNECTIONS.md for the simplex extension. R-FOUR-004 uses FOUR_REVIEW_BAD, control_outcome FAILED_AS_DECLARED. R-FOUR-116 uses FOUR_REVIEW_ALPHA, FOUR_REVIEW_BETA, FOUR_EVAL_ALPHA and FOUR_EVAL_BETA. No other local control_outcome returned. REPORT.md maps receipt and replay paths. UPDATE_INDEX.md records the local failures and repairs for 002, 116 and 182.
