# THREE · Independent examinations

Rows correspond to REVIEW.tsv in order. Parent status and source index lines remain in batches. The first sentence after Parent scope records the original entry including superseded claims. Review text governs corrections. See PROOFS.md and independent.log for additional evidence and replay details. No control_outcome returned for these local examinations.

**R2-THREE-001 | TWO-004 | Constrained search**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — For (k,b)=(1,0..3),(2,0..1) minimum cost retaining a selector edge 3,5,8,11,4,7 vs ordinary 2,5,8,11,3,7. Led to TWO-003. Review (checked) — In replay/check selector overlap costs follow min over queries and chosen common child of 1+max(constrained child, ordinary sibling). Constant columns admit a truthful unchanged branch and cannot improve. At b=0 one extra query is essential.  
**Artifacts:** REVIEW.tsv row 1, TWO/REPORT.md TWO-004, probe.py, probe.log. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-002 | TWO-005 | History replay**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-003 five trees have 24,112,76,428,256 feasible leaves, two classes each. Last three have 6,6,16 multi-action states, preventing direct state-only serialization. Review (checked) — replay/check regenerates all five leaf and action counts by branching only on nonempty layers. Union within each terminal layer union preserves output. Distinct next queries at identical layers obstruct literal serialization.  
**Artifacts:** REVIEW.tsv row 2, TWO/REPORT.md TWO-005, tree.py, tree.log. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-003 | TWO-009 | Optimal path union**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-001/004. Propagate max feasible remaining budgets over SAMcalc transitions. All 221 four-bit nonconstant classes retain all mono edges b=1,2. Review (checked) — At a reachable state with h steps left both child minima must be <h. Larger h contains all smaller continuations, so taking max across parents is exact. TWO/summary.log four-bit masses 65534 each exhaust nonconstants and loss zero.  
**Artifacts:** REVIEW.tsv row 3, TWO/REPORT.md TWO-009, census.py, c41.log, c42.log, c51.log, c52.log. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-004 | TWO-010 | Five-bit exhaustive census**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-009. Among 616126 orbits, edge loss counts 29838,0,0 for b=0,1,2. Positive-budget conjecture superseded by TWO-011/014. Review (checked) — Recounted u5{0,1,2}.log columns 2 and 4 with awk, each 616126 rows mass 2^32, positive loss 29838/0/0. union.cpp clears only edges with both endpoints live at reachable terminals. Constant class included. TWO-011 breaks extrapolation.  
**Artifacts:** REVIEW.tsv row 4, TWO/REPORT.md TWO-010, replay.sh, layers.py, layers.log, l5{0,1,2}.txt, cube.cpp, cube.log, union.cpp, pilot.txt, pilot{1,2}.log, u5{0,1,2}.log, summarize.py, summary.log, cert.py, cert.log, cert_replay.log (empty certificate obstruction search). Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-005 | TWO-011 | Direct edge counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-010 conjecture breaks for 217 inputs with 142<144 at b=1. 117 affine lines, 2106 maximum caps, 3276 radius-one words. Review (checked) — replay/check verifies 2106 caps and all reports. Ten cap points would require 45×4 plane incidences vs 13×13. Thus eight blocks require 8×18 touches, whereas at most one exceptional reread costs 27 extra above 4×28+3. This excludes direct overlap only.  
**Artifacts:** REVIEW.tsv row 5, TWO/REPORT.md TWO-011, lines.py, lines.log. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-006 | TWO-015 | Finite parameters**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-014. C≤518<546≤P at b=1. Initial bounds overlap b=2,8, resolved for larger m. Review (checked) — faces.py gives 3+3×129+128=518 vs 6×91=546. In more_faces.log at b=2,8 packing/ball exceeds 2n (1244>1024 and 16673>16384), so larger m separates without changing packing. Small m overlap cannot decide.  
**Artifacts:** REVIEW.tsv row 6, TWO/REPORT.md TWO-015, faces.py, faces.log, more_faces.py, more_faces.log. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-007 | TWO-018 | Explicit 199-bit forced label**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-011/014. At b=1, two banks of three length-33 sum-mod-67 blocks give C≤137<138≤P. Grid coefficient nonzero via determinant 47. Review (checked) — independent.py modular elimination gives 47. Exponents sum 176=66+110, each below 22 so grid interpolation detects the coefficient. Repeated absolute values annihilate Vandermonde. Three blocks per bank force 6×23, one exceptional verification costs 33 extra over 104.  
**Artifacts:** REVIEW.tsv row 7, TWO/REPORT.md TWO-018, explicit.py, explicit.log. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-008 | TWO-019 | Formal edge theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-012 upper edge bound ≤2 height(T)−1 verified in Lean for arbitrary nonconstant target and all b. Preliminary elaboration issue corrected. Review (checked) — Lemma.lean preserveEdge uses force then defer on equal terminal labels, distinct supplies the nonconstant height floor. At b=0 the tie prefix is empty. Lemma.log lists propext, Classical.choice, Quot.sound. Scope existential tree only.  
**Artifacts:** REVIEW.tsv row 8, TWO/REPORT.md TWO-019, Lemma.lean, ax.txt, Lemma.log, Lemma.{first,second,third}.log, LEAN_INDEX.md. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-009 | TWO-026 | Sharp logarithmic growth**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-025. log₂ H(d)=(d/2)log₂ d+O(d), second term −d+o(d) along powers of two. Walsh triangular construction. Review (checked) — Switch indicator averages over 2^k characters, so switching subtracts 1/q times coset sum. Other masks lose common bits. Dominance doubles from k=3, total log loss bounded by low degrees O(m²) plus binomial sum (3/2)^m=o(d). TWO-025 upper and block selector loss ≤1 bit per join give stated asymptotics.  
**Artifacts:** REVIEW.tsv row 9, TWO/REPORT.md TWO-026. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-010 | TWO-027 | Dual witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-026. Matching upper and lower weights tested through 2048 positions, direct incidence through 512. d=32 threshold 239761644047. Review (checked) — replay/w reruns walsh.py m=2..11. Transposing triangular elimination prices the last functional, choosing input signs attains its l1 norm, inverse transform yields matching positive mass. Direct row scope ends at 512.  
**Artifacts:** REVIEW.tsv row 10, TWO/REPORT.md TWO-027, walsh.py, walsh.log, walsh{4,8,16,32,64}.json. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-011 | TWO-029 | Threshold census**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-024/025. Exact maxima at d=2..9 are 1,2,4,8,16,33,77,202. Review (checked) — Recounted exactD.txt maxima at column 1+ceil(2^(D−1)/64) for D=2..9, counts 1,2,4,12,56,576,16640,1681100. D9 witness negatives sum −202 and positives 202. Uses TWO-024 chamber completeness and retained solver minima.  
**Artifacts:** REVIEW.tsv row 11, TWO/REPORT.md TWO-029, rooms.py, prices.py, fastprices.py, rooms{2..8}.txt, prices{2..8}.txt, rooms{,8}.log, prices{,8}.log, exact.cpp, exact{2..9}.{txt,log}, checkrooms.py, check{8.pre,8,9}.log. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-012 | TWO-030 | Exact parity gap**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-029. 24 strict d9 objective gaps. Eight supports force m(60h+h mod 2), relaxed 60mh. Four unresolvable pivot systems and two signed dual attempts superseded by positive dual. Review (checked) — frac9.txt column5×7>6 on 24/26. independent.py gives 29/30 column sums and scores all 2 or seven 1 and one 2. XOR excluding 278 zero forces slack per odd block even if block totals differ, since global balance cancels 29. Discard signed dual failures.  
**Artifacts:** REVIEW.tsv row 12, TWO/REPORT.md TWO-030, audit_build.py, audit.cpp, audit.log, frac9.txt, dual.py, dual.log. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-013 | TWO-042 | First imperfect length**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-038/039. K=q exact capacity determined by first-reply volume at b=1. Generic bound misses q=3, handled by controller. Review (checked) — At first reply exact matches add r(q+1) each above n. q=3 gives 21+56≤81 but 22+64>81. Later a≤q^(j−1) implies a+rj ceil(a/q)≤q^j for j≥2 and j≤q. Once-error rows fill leftover slots. Higher layers use perfect.log finite range and TWO-039 for q=3.  
**Artifacts:** REVIEW.tsv row 13, TWO/REPORT.md TWO-042, perfect.py, perfect.log. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-014 | TWO-044 | A size-limited third answer**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-038. If one ternary cell has size ≤h, K lies between J(h)+c n/h−O(1) and J(h)+C n/h+O(1), J=log₂ h−½ log₂log₂(h+2). Freezing groups fails, moving envelope works. Review (checked) — Ordinary random replies give fair increments except ≤h deterministic losses each step. Over t steps positive displacement lower bound n√(t/12)−ht competes with O(√j 2^j)+√(nt) at j near J. Taking √t a small multiple of g yields linear surcharge. Upper also follows from TWO-050 including singleton.  
**Artifacts:** REVIEW.tsv row 14, TWO/REPORT.md TWO-044. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-015 | TWO-045 | Sixth ternary controller**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-039/040. 243≤N₃(6)≤244 (closed by TWO-067), lower 7055 states, SAMcalc heights 6,8,10 with b=0 truthful overpayment and b=1,2 optimal. Original, quick and low-cap attempts superseded by boost. Review (checked) — replay/c independently reruns cert6 on 7055 profiles. Sorted successor domination and two smallest differences summing nonnegative preserve safety. Upper pruning valid since some child reaches mean projection. 3^5=243 explains truthful slack. TWO-067 replaces 244 upper.  
**Artifacts:** REVIEW.tsv row 15, TWO/REPORT.md TWO-045, profile.cpp, speed.py, quick.cpp, boost.py, boost.cpp, p247*.log, q{113,247}*.log, b{113,244,247}*.log and corresponding .txt, cert6.py, cert6.log, compile6.py, compile6.log, code243-{0,1,2}.json. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-016 | TWO-048 | PairCost and pairPrune**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-046, DRX-000120 ONE-088. Lean checked Plan s (B−mD) for s≤r with loss ≥D on each surviving opposite pair. Incorrect wrapper path corrected. Review (checked) — Pair.lean and Pair.log WeightedObservation.savedReply, pairCost, pairPrune all propext Classical.choice Quot.sound. Restriction preserves each live pair difference until death. At last mixed node old residual pair price pays mD extra, so truncation safe even with zero lives. Pair_path.log path issue only.  
**Artifacts:** REVIEW.tsv row 16, TWO/REPORT.md TWO-048, Pair.lean, Pair.log, Pair_path.log, LEAN_INDEX.md. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-017 | TWO-050 | Balancing sorted prefixes**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-044. Integrated W gives n≤4K−2 at h=1 (improved by TWO-054), and K≤J(h)+n/(4(h−1))+O(log(g+1)) with g=n/h for h≥2. Prefix balancing and leader reserve. Review (checked) — A prefix size A requires ≥ceil(A/3) and ≥ceil((A−h)/2) hits in largest cell. Cycling then alternating realizes both bounds simultaneously as their maximum. Substitution A=W(j+1)−W(j−1) gives displayed recurrence. Moving R changes n/(4h) by O(1), J shifts O(log(g+1)). Singleton improved in 054.  
**Artifacts:** REVIEW.tsv row 17, TWO/REPORT.md TWO-050. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-018 | TWO-051 | Cost of a scarce answer**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-044/050/052. Joint h,g→∞, K_h(n)=J(h)+(c+o(1))g. Obstacle heat recurrence F maps n labels to scalar left reach D. Includes explicit finite comparisons. Review (checked) — Dropping leader costs at most one additional unit in averaged W each step. Scaling by 2/(h+2) gives obstacle payment one. Upper reserve H=h−3 or h(1−1/(2g²)) yields z/g→1. Both D terms thus cg+o(g) by 052 and log(g+1)=o(g). Requires both limits.  
**Artifacts:** REVIEW.tsv row 18, TWO/REPORT.md TWO-051. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-019 | TWO-052 | Convergence without extrapolation**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-051. Triple uniform smoothing compares real scales, D(z)/z→c with error O(1/√z). Killed walk gives c≥sup_u uQ(u)√(π/2)>0.213. Review (checked) — Triple box support enlarges edge by 3a plus one grid cell. q/(1+E) continuous unbounded covers large target scales, so limsup bounded from any source grid. a=z^−1/2 gives E=O(z^−1/2) after q→∞. Reverse comparison q≥w bounds error in other direction.  
**Artifacts:** REVIEW.tsv row 19, TWO/REPORT.md TWO-052. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-020 | TWO-053 | Integer heat certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-051/052. Finite D values z=8..8192 by powers of two. D(8192)=1757. Upper area argument at z=8192,A=100,i=524 gives c<0.2156126. Review (checked) — heat2.log D=1757 at 8192. Maxima obey second difference ≥2 on reached nonpositive sites by evaluating neighbors at preceding time. Thus quadratic lower profile. Exact comparison (1078063/5000000−393948833/6144000000)^2 exceeds (1+7243/3000000)×989851938475086298943/43234556422756761600000.  
**Artifacts:** REVIEW.tsv row 20, TWO/REPORT.md TWO-053, heat.cpp, heat.log, heat2.log, reach.cpp, reach{256,1024,4096,8192}.{txt,log}, integral.py, c{1024,4096,8192}.log. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-021 | TWO-054 | Exact singleton capacities**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-039/050. h=1 lower 4K−1 all K, early sequence 3,7,11,15,20. Low caps lose witnesses, unrestricted sphere misses lower bounds, 364 states rechecked. Truncated bal pilot superseded by wedge induction. Review (checked) — At j=K+t, 2W=(4K−1)t−t, leaving (K−t)(K−t−1) nonnegative for integer t. Singleton branch improves all pair sums weakly. nn11.txt has 364 profiles. Upper iteration 18 sing-11-0.log confirms sequence through five, including departure 20>19.  
**Artifacts:** REVIEW.tsv row 21, TWO/REPORT.md TWO-054, bal.py, bal.log, singleton.py, singleton.cpp, nonneg.cpp, sing7.*, sing-{7,8,9,10}-{0,1}.*, nn{10,11,12,13}.*, single20.py, single20.log, singlecode20-{0,1,2,3,4}.json. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-022 | TWO-055 | Singleton sixth capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-054. Exact 25, 4193 profiles. Lower cap 13 gave 24, corrected with cap 14. SAMcalc verified at b=0..4, sphere flags False. Review (checked) — sing-11-0.log iteration 18 sixth slot 25. nn-25-14.txt 4193 profiles versus cap13 restricting attainable lower witnesses. singleplan.log b4 depth14 False consistent with unrestricted sphere ignoring cell cap.  
**Artifacts:** REVIEW.tsv row 22, TWO/REPORT.md TWO-055, sing-11-0.log iteration 18, sing-11-1.log empty at 30, nn-{24,25}-{13,14}.{log,txt}, singleton_compile.py, singleplan.py, singleplan.log, singlecode25-{0,1,2,3,4}.json. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-023 | TWO-056 | Transcript constant attained**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-038, DRX-000120 FOUR-120. Fixed q≥3, r=q−1, v=(q−2)/q. N_q(K)=(1−r^−2)√(2πr/v)√K r^K/q times 1+O_q(log K/K). Cutoff replaced by deficit interpolation and geometric tent. Review (checked) — Tilt mismatch probability 1/q makes score drift −v. At t≈K/v zero mass q/√(2πrt), summing parity tail multiplies by 1/(1−r^−2). Reciprocal gives stated constant. Stopping m before center inflates maximum by O(m/K), absorbed in initial slack. Interpolated leader allowance necessary at critical level.  
**Artifacts:** REVIEW.tsv row 23, TWO/REPORT.md TWO-056, ../FOUR/sharp.md, ../FOUR/interpolate.md, CONNECTIONS.md. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-024 | TWO-057 | Single-budget transition**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-046/056 and DRX-000120 FOUR-123..125. For b≤K/(q−2), d=(1+K/(q−2)−b)/K→0, sphere accuracy O_q(d log(1/d)). Above crossover use pruning. Includes Gaussian scaling and logistic proof. Review (checked) — Substitute b=b*−u to get b−T/q=−vu. Tilt η comparable to (1+u)/K by derivative at 1/q and floor. m logarithmic in inverse η yields stated deficit. Above tie pair pruning saves two per removed common life and universal strategy supplies reverse bound.  
**Artifacts:** REVIEW.tsv row 24, TWO/REPORT.md TWO-057, ../FOUR/critical.md, ../FOUR/moderate.md, 6463-second handoff. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-025 | TWO-058 | All alphabet sizes**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — TWO-038/041/056. Universal ratio to tightest transcript bound tends to one whenever q+K grows. O(1/q) for q large, Poisson and diverging K/q limits. Single-budget truncated mode gives O((b+1)/q) below b₀. Review (checked) — Mode comparison across 2b₀+1 steps loses O((2b₀+1)/K) when K≥q−1. Smaller K needs perfect regime TWO-041. Fixed bounded q follows by 056 on each finite subsequence. Thus all divergent q+K covered.  
**Artifacts:** REVIEW.tsv row 25, TWO/REPORT.md TWO-058. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-026 | ONE-086 | Retry and prune**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-081,085. One life increase costs ≤K, outside decrement saves ≥m down to zero. Unit-price classTransfer verified. Review (checked) — Discard the first mismatch with p and repeat. For p this consumes the extra error, for any other survivor discarding cannot add errors. Pruning stops one step early since a mixed one-query node has at most one life per opposing row.  
**Artifacts:** REVIEW.tsv row 26, ONE/REPORT.md §ONE-086. Unit.lean, Unit.log, Unit_base.lean, Unit_base.log. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-027 | ONE-087 | Private-symbol lower construction**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-082,085 k-site separating star core and extra symbols, R≥2L gives kR−1 original price. Positive total core change forces increase. Review (checked) — 2L replies leave at most one private row, needing L+1 matching replies. Each such reply spends k core lives while all core rows survive before step 2L. Extra expenditure ≥L covers private residual. k=2 already suffices. Binary restriction would remove private replies.  
**Artifacts:** REVIEW.tsv row 27, ONE/REPORT.md §ONE-087. unit_transfer.md, retry.py. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-028 | ONE-088 | Transfer checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-086–087. Four Lean declarations, nine tag profiles, 500 ternary simultaneous transfers, no failures. Review (checked) — replay/retry.log SAMcalc 3.5.0 covers nine k,L combinations and 500 seeded tests. Unit.log budgetMono axiom free, retry prune classTransfer use propext Classical.choice Quot.sound. Core k=2,L=1 starts at 3=2×2−1.  
**Artifacts:** REVIEW.tsv row 28, ONE/REPORT.md §ONE-088. Unit.lean, Unit.log, retry.py, retry.log. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-029 | ONE-089 | Sharp binary price sensitivity**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-086,090,091 binary identity n≥3. Maximum signed price change equals largest subset sum over subsets size ≥3. Nonincrease iff largest three changes sum ≤0. Review (checked) — At coordinate minimum gains turn into zero losses. Removing three smallest losses then restoring gains gives sum of top three changes if ≤3 gains, else all gains. Attainment uses ONE-091 active subset, n=2 instead has pair sum.  
**Artifacts:** REVIEW.tsv row 29, ONE/REPORT.md §ONE-089. binary_law.md, Prune.lean, sharp.log. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-030 | ONE-090 | Triple pruning**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-081 Plan. At least three survivors, pointwise decrease saves minimum sum of decreases on a triple. Lean checked. Review (checked) — At first drop to two survivors retain the third just eliminated. Its old residual equals its loss even at zero. Pair or triple old lower bound thus covers new pair sum minus one plus d. If one survives stop. Prune.log tripleSaving uses standard three axioms.  
**Artifacts:** REVIEW.tsv row 30, ONE/REPORT.md §ONE-090. Binary.lean, Binary.log, Prune.lean, Prune.log. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-031 | ONE-101 | Gain within the sole repeated label**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-098,091. With ≥3 labels and singleton outside classes, maximum increase g minus least loss sum on two other rows including an outsider. Protect A hits on outsider path. Review (checked) — With singleton outsiders every mixed triple of labels contains two outsiders. At collapse to one outsider C protect a hits on A and delete t−d_C other hits when positive. Each other classmate tolerates this by d_j+d_C≥t. Retry pays g.  
**Artifacts:** REVIEW.tsv row 31, ONE/REPORT.md §ONE-101. reverse.md §101, reverse.py, reverse.log. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-032 | ONE-102 | Grouped gains and two labels**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-086,091. At least two gains confined to one class or one gain on two-label task, maximum G minus least outside loss via star or direct label bit. Review (checked) — Two gains permit a star of ≥3 rows centered at minimum loss outsider. Its center path realizes G−h by ONE-091. With only two labels a label column attains max lives on each side summed minus one, selecting dominant rows by initial lives.  
**Artifacts:** REVIEW.tsv row 32, ONE/REPORT.md §ONE-102. reverse.md §102. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-033 | ONE-103 | Multiplicity on both sides**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-097,101. Mixed omission and pair criterion conjectured, refuted by 104–105. 600 and 2000 checks, C++ 8→9 at (2,3,1), no increase on 250000 trials at (3,2,1). Review (checked) — replay/reverse.log and grouped.log rerun seeded tests. group2.log progress to 249000 does not decide universal claim. ONE-104/105 supersede conjecture by a mixed triangle witness.  
**Artifacts:** REVIEW.tsv row 33, ONE/REPORT.md §ONE-103. reverse.md §103, reverse.py, reverse.log, grouped.py, grouped.log, group.cpp, group.log, group2.cpp, group2.log. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-034 | ONE-104 | Triangle law across two repeated labels**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-094,103. Six questions with labels 0,0,1,1,2. For x>3z+b exact V=x−1+max(z+b,ceil(3z/2)). Review (checked) — Zeros on alternating 3,5 reduce E and charge each opponent at least floor(j/2). Thus j+u−floor(j/2)≤ceil(3u/2). Ones paid from A, whose dominance uses x>3z+b. Lower adversary spends at most two middle lives per non-sixth query, requiring triangle term alongside A,C,B.  
**Artifacts:** REVIEW.tsv row 34, ONE/REPORT.md §ONE-104. mixed.md §104, mixedcheck.py, mixedcheck.log. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-035 | ONE-105 | Mixed conjecture falsified**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-104. z=4d,b=d+1, gain 2d, losses d, increase ceil(d/2). Smaller example 10→11. Review (checked) — Before change max(5d+1,6d)=6d even d=1. After max(3d+1,ceil(9d/2))=ceil(9d/2), net ceil(d/2). Smaller witness outside dominance range uses separate mixed.log computation.  
**Artifacts:** REVIEW.tsv row 35, ONE/REPORT.md §ONE-105. mixed.md §105, mixed.log, peer posts. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-036 | FOUR-096 | Hidden entropy bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-095. At truthful fixed bound S, largest hidden log₂ family size is 2^(2^Θ(S)) bits by bipartition counting and construction. Review (checked) — Discarding constant and complement duplicates leaves 2^(n−1)−1 possible columns. Thus log₂ family size ≤2^(n−1)−1, n≤2^S. FOUR-095 realizes q bits at S=O(log log q), matching after inversion.  
**Artifacts:** REVIEW.tsv row 36, FOUR/REPORT.md §FOUR-096, even.md, outbox.jsonl. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-037 | FOUR-097 | Rectangular storage frontier**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-063,095. Equality only on low and recurrence entries gives O(m) identities and O(q/m) sensors for log q≤m≤√q, hence linear storage with logarithmically many identities. Review (checked) — Count per pair 2 bare layers, 2(m+K) copied comparisons, 2K recurrence, two aggregate equalities directions, one e, m compatibility and optional f. At δ(1)=1 save one per pair. Since l≈p/m and K≤O(m), storage linear. Copying high digits would lose this.  
**Artifacts:** REVIEW.tsv row 37, FOUR/REPORT.md §FOUR-097, even.md, rectangle.py. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-038 | FOUR-098 | Opposite erasure records**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-097. 3076 tables and 28672 core checks. Records 1011/0100 with 256 identities and 57 sensors. Ten SAMcalc verified schedules, twenty full distance checks. Review (checked) — replay/rectangle.log regenerates all tables. At p=10 optional f absent, hence 66 rows. Costs alternate odd ordinary and even erased, difference between records at even D is +1,−1,+1,+1,0. Direct distance D tested independently of verify.  
**Artifacts:** REVIEW.tsv row 38, FOUR/REPORT.md §FOUR-098, even.md, rectangle.py, rectangle.log, rectangle.pkl.gz. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-039 | FOUR-099 | Logarithmic sensor count at linear storage**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-062,063,095,097. Dual bit choices and mismatch comparisons encode q corrections with O(m) sensors and O(q/m) identities for log q≤m≤√q. Completes storage aspect ratios with FOUR-097. Review (checked) — At h=1 active high choice forces one bit per pair. Wrong index automatically pays via a mismatching bit. Matching index requires compatible high or f. Writing residue minus k+1 as i+lj fits k bits and j<m. 2^k≤2l bounds rows, and address adds O(log p) sensors.  
**Artifacts:** REVIEW.tsv row 39, FOUR/REPORT.md §FOUR-099, dualbits.md, outbox.jsonl. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-040 | FOUR-100 | Guard bound from truthful depth**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-047. For core truthful depth ≤L, L≥1, and degree d, h≥min(d−1,2L−1) suffices by majority with residual lives ≤min(u,R). Review (checked) — If v≥1 subtract L(2v−1) from u+(2L−1)R−1 to obtain (u−v)+(2L−1)(R−v)+L−1≥0. Otherwise no survivor. Either this or FOUR-047 degree bound suffices.  
**Artifacts:** REVIEW.tsv row 40, FOUR/REPORT.md §FOUR-100, compactguard.md. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-041 | FOUR-111 | Radius two resolves the next four sizes**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-110. n=13..16 stabilize in five iterations with excess two, so price ceil(log₂ n)+3b for 3≤n≤16. At n=29..32 one error forces at least nine, exceeding the formula. Review (checked) — latticetwo.log roots 2 after five passes imply 3(b+1)−1+2 by FOUR-107. Truthful depth four plus pruning matches. At 29, one error needs 261>256 transcripts at eight, so extending next dyadic band fails.  
**Artifacts:** REVIEW.tsv row 41, FOUR/REPORT.md §FOUR-111, clipped.md, latticetwo.py, latticetwo.log, latticetwo.pkl.gz. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-042 | FOUR-112 | Single-representative score certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-109. Monotone defects on a clipped sorted lattice with one verified cut per state lift to a global top-three supersolution. Review (checked) — Third score changes by zero or minus one. Beyond either clip wall the sign relative to that score cannot reverse. Top-three loss depends only on decrements of positives and missing zero slots, preserved by clipping. Outward moves cannot raise E by the inward test. Both replies needed.  
**Artifacts:** REVIEW.tsv row 42, FOUR/REPORT.md §FOUR-112, clamp.md, clamp.cpp, clampcheck.py. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-043 | FOUR-113 | Exact all-subset binary price through 64**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-110–112. All b≥1 costs 3b+K with K=2,3,4,5,6,7 on successive intervals starting at 3 and ending 4,8,16,28,50,64. n=51 first split requires 259>256. Review (checked) — replay/clamp.log verified both replies and inward moves on 2106,196000,11718 states. Root defects 3,4,5 give constants 5,6,7. At 51 majority reply needs 51+8×26=259>256. At 50 equality not excluded. Restriction supplies intermediate sizes.  
**Artifacts:** REVIEW.tsv row 43, FOUR/REPORT.md §FOUR-113, clamp.md, c28.2, c50.3, c64.2, corresponding .log, verify50.log, clampcheck.log. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-044 | FOUR-115 | Golden-ratio window**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-107, TWO-038 tilt. Full binary K=sup_b(V_n(b)−3b) lies between log_φ n−½log_φ log_φ n−O(1) and log_φ n+O(1) by tilted volume and zero-pair stack correction. Review (checked) — Since (1−p)^(t−b)p^b=2^−t φ^(t−3b), central b near pK/v gives √K loss. For upper, target words avoid 00 so erasure after truthful correction removes preceding erroneous bit. Each bad reply loses at most two progress units, adding three steps relative to truthful.  
**Artifacts:** REVIEW.tsv row 44, FOUR/REPORT.md §FOUR-115, golden.md. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-045 | FOUR-117 | Sharp unrestricted binary asymptotic capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-115,116,107 and TWO-038. Capacity at 3b+K for every b is Θ(√K φ^K). No-adjacent-ones words with at most (2j−k)/3 ones allocate rivals of a leader at −k. Resolves FOUR-116. Review (checked) — For score zero at most two, third ≥3 by alignment. Ordinary split uses F(j+2)+F(j−1)=2F(j+1). Leader sum identity follows multiplying word series by 1−t−zt² then 1−zt. Individual inherited counts fit by prefix extension, with j=1,2 separate. Warmup absorbs linear rounding via exponential reserve.  
**Artifacts:** REVIEW.tsv row 45, FOUR/REPORT.md §FOUR-117, fibonacci.md, golden.md, outbox.jsonl. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-046 | FOUR-118 | Color the initial one**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-117. Counting an initial one twice preserves the recurrence and improves ordinary capacities to 2,4,5,8,12,19,… Review (checked) — Coloring an initial one changes numerator only in the word series. Initial totals 1,3 with Fibonacci recursion give 1,3,4,7,11,18 before adding leader slot. At k=1,j=2 child capacities 1+3 fit four.  
**Artifacts:** REVIEW.tsv row 46, FOUR/REPORT.md §FOUR-118, fibonacci.md. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-047 | FOUR-119 | Capacity calculations and additional exact bills**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-113,117,118. 84168 inequality checks per version. Colored K=7,8 certify 65,128. Exact 7+3b at n=65, 8+3b at 90..128 for b≥2. K=256 finite ratios 0.47474 and 0.65608. Review (checked) — replay/fibcheck.log and fibplus.log regenerate 84168 checks each. At K=7,b=2 sphere gives floor(8192/92)=89. Thus 90 requires K≥8 at that b, pruning propagates, colored 128 suffices. 65 requires seven truthful bits.  
**Artifacts:** REVIEW.tsv row 47, FOUR/REPORT.md §FOUR-119, fibonacci.md, fibcheck.py, fibcheck.log, fibplus.py, fibplus.log. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-048 | FOUR-120 | Sharp binary capacity constant**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-115–119. With p=φ^(−2)/2 and C=(1−φ^(−3))√(2πp(1−p)/(1−3p)), N(K)~C√K φ^K, attaining the minimum transcript bound asymptotically. Moving heat plus integer Fibonacci reserve. Review (checked) — Geometric tilted tail ratio φ^−3 at center t≈K/v gives reciprocal factor 1−φ^−3. Warm phase uses J=K−1 offset against P_j≈φ^(j+1). Base surplus positive since 5/2>1+1/.99, paying floor losses away from fixed boundary. FOUR-122 sharpens this same comparison.  
**Artifacts:** REVIEW.tsv row 48, FOUR/REPORT.md §FOUR-120, sharp.md, outbox.jsonl. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-049 | FOUR-121 | Relative error approach**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-120. Relative error O(√(log K/K)) via logistic leader factor and tilted away-from-mean estimate. Review (checked) — A√(K log K) displacement gives polynomial tail suppression adjustable by A. Logistic decrement on leader match is bounded by the gain on mismatch over two levels via convexity in exponential argument. Truncation at K^−4 costs less than K^−3 growth. Later 122 reduces loss.  
**Artifacts:** REVIEW.tsv row 49, FOUR/REPORT.md §FOUR-121, sharp.md. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-050 | FOUR-122 | Relative error O(log K/K)**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-120,121 with TWO notes at 6238 and 6273. Interpolating the word capacities and tilted heat permits a logarithmic threshold strip. N(K)=C√Kφ^K(1+O(log K/K)). Review (checked) — Fourier multiplier for second difference O(θ²) integrates against exp(−ctθ²) to O(t^−3/2). Normalized deficit D≥cm/K then |ΔD|/D≤1/L+O(L/m)=o(1) for L≈√m. Thus child surplus survives interpolation in strip, outside use fixed reserve or moving growth. Requires m=B log K large.  
**Artifacts:** REVIEW.tsv row 50, FOUR/REPORT.md §FOUR-122, interpolate.md, outbox.jsonl. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-051 | ONE-126 | Truthful saving scales**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-086, FOUR handoff 5267. D(r)≥min(r)·D(ones) by threshold repetition. Resolves uniform question. Review (checked) — With R common lives, no wrong answer can reach R occurrences. Across truthful path only R−1 extra probes, so cost ≤Rd+R−1. Subtract from nR−1 then retry each extra life at unit cost. The uniform case resolves the earlier question.  
**Artifacts:** REVIEW.tsv row 51, ONE/REPORT.md §ONE-126. savings.md §126. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-052 | ONE-127 | Cap checks and corrected budgets**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent scope — 120/ONE-124. Inference and insufficient budget arguments corrected. SAMcalc 500 profiles passed. Review (checked) — replay/cap.log passes 500 seeded profiles. Cap_failed needed explicit read equality. Savings_failed used a budget below the sufficient sum bound. With full reduced budget Cap.log sumPlan/removeLife and Savings.log capSavings use propext Classical.choice Quot.sound.  
**Artifacts:** REVIEW.tsv row 52, ONE/REPORT.md §ONE-127. cap.py, cap.log, Cap_failed.lean, Cap_failed.log, Savings_failed.lean, Savings_failed.log, successors Cap.lean and Savings.lean. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-053 | ONE-128 | Row-specific weighted savings**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-123. D_K≥t iff capped at ceil(t/δᵢ), gap from maximum to largest strictly lower cheapest opponent separation or zero. Review (checked) — Row gap δ is positive for finite prices by excluding K. If no cheaper separator exists take δ=K. In ONE-129 baseline branch saving ≥δx and in B−K branch previous saving persists. Retry gives converse. Integral cap via ceiling avoids strict threshold loss.  
**Artifacts:** REVIEW.tsv row 53, ONE/REPORT.md §ONE-128. wcap.md §128, peer posts. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-054 | ONE-129 | Weighted deletion**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-113,124. V(x,v)≤max(0,V(x+1,v)−K,K(M−1)+(K−δₚ)x). Review (checked) — If opponents split M falls at least one, paying K in child induction. Otherwise simulate unanimous reply for free on K probe, spending at most extra life. Cheap probe separating p from all opponents allows replanning with individually cheapest hits ≤L. At x=0 use general sum bound.  
**Artifacts:** REVIEW.tsv row 54, ONE/REPORT.md §ONE-129. wcap.md §129, WeightedCap.lean for common gap. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-055 | ONE-130 | Sharpness and benchmark failure**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-115,128. Pair savings δx attain the cap. Using maximum cheapest separator as benchmark instead gives decreasing savings max(0,p(M−1)−εx). Review (checked) — Pair with x,1 costs (K−δ)x, so t=δx fails after deleting one. ONE-115 alternative benchmark gives positive slope loss ε until zero by subtraction, defeating monotonicity. Benchmark K still supports retry.  
**Artifacts:** REVIEW.tsv row 55, ONE/REPORT.md §ONE-130. wcap.md §130. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-056 | FOUR-128 | Exact leading volume at vanishing error fraction**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-117,126,127. As z=b/(K+3b)→0 the ratio N(K,b)/S(K,b) tends to one. Stop with L=floor(½log₂(1/z)) questions left. Solve positive-error rows by permanent controller, fit zero-error rows into unused leaves. Review (checked) — For each positive-error identity, transcript count on padded tree equals its Hamming volume by first differing fault. Unused leaves can therefore be assigned injectively to zero-error rows via subset membership. At finish λ^−3=O(z), choose L→∞ slowly so 2^L z=o(1). Tilted tail beyond .7L/3 vanishes as p<.7/3. Also follows by 132 eventually.  
**Artifacts:** REVIEW.tsv row 56, FOUR/REPORT.md §FOUR-128, sparseerrors.md. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-057 | FOUR-129 | Sparse residual finishing lemma**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-126,128. With L questions and n_d≤C₁2^L w^d+L³ rows at each remaining allowance 1≤d≤L/10, all solvable when Lw≤c₀(C₁) and L sufficiently large. Review (checked) — At r≥1 summing w^d first contributes w^(a+r)/(1−w), hence (1+w)^t≤exp(c₀). At r=0 remove d=0 to recover O(c₀). Polynomial L³ errors summed over L/10 classes fit exponential base at min score .7L−1. Uses FOUR-126 with small fixed c₀.  
**Artifacts:** REVIEW.tsv row 57, FOUR/REPORT.md §FOUR-129, exactsparse.md. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-058 | FOUR-130 | Exact through square-root error counts**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-129,128 and TWO note 6805. For all large T and 1≤b≤c√T the exact capacity equals the sphere floor or one less, determined by the prefix slack gcd recursion. A one-row slack induction improves the preliminary three-row estimate. Review (checked) — Slack adds across replies. Each child has required residue since replacing default disagreement count changes volume by binomial generators. Minimum feasible residue ≥twice next minimum gives backward m_t. Splitting nearest half loses at most G_t before halving, covered by Pascal at predecessor. Large class counts absorb modular corrections, completion uses 129.  
**Artifacts:** REVIEW.tsv row 58, FOUR/REPORT.md §FOUR-130, exactsparse.md, ../TWO/poiss.py testmenu, outbox.jsonl. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-059 | FOUR-131 | Prefix arithmetic checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-130. b=1..10, T=max(30,6b)..1000, all cases pass the residue test at sphere floor or predecessor. Arithmetic checks only. Review (checked) — replay/residues.log regenerates passing counts from 486 at b1 to 449 at b10 and checks predecessor on every failure. Parent criterion arithmetic only. Sampling starts at 30 or 6b even where asymptotic realization is unavailable.  
**Artifacts:** REVIEW.tsv row 59, FOUR/REPORT.md §FOUR-131, exactsparse.md, residues.py, residues.log. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-060 | FOUR-132 | Exact capacity over a linear range of errors**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-128,130. For large T and 1≤b≤2^−45 T, binary all-subsets capacity equals the sphere floor or one less by the same prefix recursion. Reserved balls, population padding and averaging replace the square-root constraint. Includes every b=o(T). Review (checked) — At high d>.024s reference ≤2^(s−44d)<1. Protected balls consume ≤2^(.293s) leaves. Padded error 2^(.31s) shrinks by ≤2^(−.71 floor(s/2)) below one. Rounding adds ≤s, absorbed at next checkpoint. Terminal geometric ratio (20001)^2/2^44<1/40000. Uses original volume for zero rows. FOUR-134 enlarges range.  
**Artifacts:** REVIEW.tsv row 60, FOUR/REPORT.md §FOUR-132, checkpoint.md, exactsparse.md, outbox.jsonl. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-061 | FOUR-138 | Every b admits a one-bit family**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-136. For k=b+2 floor(log₂ b)+4, T≡2b+1 mod 2^k, T≥2b+1, p_b=1 by central binomial symmetry. Review (checked) — At 2b+1 symmetry leaves exactly t central terms in H_t/2^(t−1), each divisible by G_t. Vandermonde shift changes terms by multiples of 2^(k−r), enough since v₂(G_t)≤popcount(b)≤r+1. First digit parity prevents zero information.  
**Artifacts:** REVIEW.tsv row 61, FOUR/REPORT.md §FOUR-138, bitprefix.md, outbox.jsonl. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-062 | FOUR-139 | Alternating one-bit family**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-136,138. Same k, T≥2b+1, odd b, T≡−1 mod 2^k implies p_b=1 via integer-valued polynomial sums. Review (checked) — Pairing even and odd summands reduces degree by one. Summing Newton basis through m=(b+1)/2 gives binom(m,i+1) divisible by 2^(max(0,v₂m−floor(log₂ t))). Twice this meets gcd valuation. Odd b essential for W(−1)=0.  
**Artifacts:** REVIEW.tsv row 62, FOUR/REPORT.md §FOUR-139, bitprefix.md, digits.py, digitcheck.log, outbox.jsonl. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-063 | FOUR-140 | Information checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-136–139. At b=12 all 12 bit counts occur among T=12300..12363. Test agreement at six populations each for b=1..12 and T=1025b..1025b+63. Review (corrected) — Discovery FOUR/digitcheck.log and 120R TWO/verify.log:16 agree with replay/digitcheck.log. Independent replay/witnesses.py and witness.log show only 1,4,7,8,9,10,11,12 locally. Counts 2,3,5,6 occur at 13426,13337,12549,12441 respectively. Six-population decisions unaffected.  
**Artifacts:** REVIEW.tsv row 63, FOUR/REPORT.md §FOUR-140, bitprefix.md, digitcheck.py, digitcheck.log, residues.py. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-064 | FOUR-141 | Consecutive binomial gcd ratio**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-136. G_t/G_{t+1}=(T−t)/gcd(T−t,lcm(b−t+1..b)) by prime-power counting. Running diagonal gcd gives O(b) integer operations. Review (checked) — Pascal gives unit triangular diagonal transformation. At prime valuation h of T−t choose distance to next multiple of p^min(h,m) with m maximum interval valuation. Numerator binomial unit since earlier offsets have valuation <h, denominator hits min(h,m). Thus ratio valuation (h−m)₊. O(b) operations, not bit complexity.  
**Artifacts:** REVIEW.tsv row 64, FOUR/REPORT.md §FOUR-141, collision.md, merges.py fast, ratios.py, ratios.log, outbox.jsonl. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-065 | FOUR-142 | Necessary terminal collision conditions**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-136,141. At last q_j>a=v₂(n−n′), equal sums for distinct strings require d=v₂(G_j/G_{j+1})=q_j, b−j≥a+1 and 2^(d+floor(log₂ j))≤T−j. Sum plus floor(log₂ T) low bits suffices. Least period 2^p_b. Review (checked) — At last differing level prefix gap ≥2^(j−q_j+a)G_j. If d<q_j plateau recurrence limits remaining length to a+d−q_j. If d>q_j it limits length to a. In each case tail ≤2^j(2^(b−j)−1)G_{j+1} too small. Equality d=q_j requires ≥a+1 remaining and 141 forces T−j≥2^d times largest dyadic ≤j. Positive weights preserve zero period.  
**Artifacts:** REVIEW.tsv row 65, FOUR/REPORT.md §FOUR-142, collision.md. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-066 | ONE-191 | Four-query obstruction certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-190. 410 candidates sum 44, 2627 reachable nodes, 355 candidates used. Exploratory 45s cutoff after L=10, I_10=17/4. Threshold scan L=8…39. Review (checked) — replay/fork uses replay/checkfork.py. At each of 21 queries child witnesses give identical suffix sums for that answer. Inductively every depth-four policy leaves two candidates. 355 of 410 suffice, 2627 cached nodes. blockgame.log L10 integral 17/4, cutoff bypassed by tallgame.log first failure L22.  
**Artifacts:** REVIEW.tsv row 66, ONE/REPORT.md §ONE-191. quote.md §191, blockgame.py, blockgame.log, tallgame.py, tallgame.log, makefork.py, makefork.log, fork22.json, checkfork.py, checkfork.log. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-067 | ONE-192 | Robust adaptive quotation law**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-186,193–196. r=f+1, Q_f∼C_f√(n/6) for fixed f, r√2<C_f≤√(2r(r+1)). Joint n,f→∞ gives Q_f∼r√(n/3). Review (checked) — Fixed f uses ONE-194/195 with ONE-186 upper. Joint regime charge restarts, failed rounds and false successes separately ≤fL each since each requires fresh corruption. Retain successful rounds per candidate. Earliest packing Z(Z−L)≤2A yields (r+2)√(2A)+O(r(L+√(A/L))), L≈A^1/4, negligible excess for growing r.  
**Artifacts:** REVIEW.tsv row 67, ONE/REPORT.md §ONE-192. noisyquote.md §192. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-068 | ONE-193 | Shortest worst-case verification for spaced lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-187. Known-sum h-level vector has prefix certificate of ≤h−1 for h≥1. Sampling open gaps or left endpoints suffices. Spaced distinct lengths require all h−1. Review (checked) — Known block sums and candidate heights differing by ≤1 force every other decreasing prefix sum weakly higher by balancing. Thus alternative suffix T≤S. A positive difference component requires true knots at both ends by second differences, impossible with an interior sample. Inward shift preserves sum and changes just the open gap, even gap two.  
**Artifacts:** REVIEW.tsv row 68, ONE/REPORT.md §ONE-193. noisyquote.md §193. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-069 | ONE-194 | Truthful game controls noisy leading term**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-188,189,193. Truthful paths terminal at distance r from each competitor suffice with restarts. Block integral gives C_f within 4r²/√(LI) of 2√(I/L). Review (checked) — Distance r necessary by simulation. An impossible path spends a lie, so ≤fr(L−1) wasted. Completed distance-r path uniquely identifies. Optimizing pA+I/(pL) gives 2√(AI/L), boundary votes add 4r²√(A/(LI)). Saturation at L+1 forces I linear in L for fixed r.  
**Artifacts:** REVIEW.tsv row 69, ONE/REPORT.md §ONE-194. noisyquote.md §194. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-070 | ONE-195 | Unavoidable knot probes**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — 120/ONE-193,194. Shrinking k=r+1 triple intervals yields b_r(3k·4^(3kr+2),3k)>3kr. Half-radius freeze fails at extreme quarter, replaced by three quarters. Strict integral gain for every fixed f. Review (checked) — Half-radius choice ties at t=d/4. Three-quarter repair gives smaller right gap 3d/4−2t≥d/4 and preserves triple sum. With d≥16 through rh queries all gaps remain spaced. k=r+1 knot hits plus r(h−1) gap hits exceed rh by one, raising envelope at u=r and nearby.  
**Artifacts:** REVIEW.tsv row 70, ONE/REPORT.md §ONE-195. noisyquote.md §195. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-071 | FOUR-149 | Mean loss at most the digit sum**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-137,148. h greatest power of two ≤b. Average b−p_b ≤popcount(b)−1/h from mean capped valuation of a monic polynomial bounded by degree. Review (checked) — A depth i increment of common polynomial valuation has total multiplicity budget b and probability weight 2^−i. Sum ≤b. Subtract factorial valuation b−popcount(b) and mean gcd valuation ≥Σ 1/(h2^k)=1/h over k≥1. Capped increments avoid exceptional roots.  
**Artifacts:** REVIEW.tsv row 71, FOUR/REPORT.md §FOUR-149, atlas.md, outbox.jsonl. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-072 | FOUR-150 | Exact distribution runs through b=70**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-146,148–149. Every count realized b≤70. For b=64, 6189 leaves and 2017 profiles over terminal period 2^69. Mean loss at 27 and 46 differs from popcount(b)−2/h. Review (checked) — replay/atlas.log rebuilds residue tree. Prune when constant valuation strictly below all other coefficients, else split x=2y,2y+1. Leaf weights total 2^L and through eight explicit traversal agrees. b64 has 6189 leaves and 2017 histories. b27,46 means 3.85934,3.92187 differ from 3.875,3.9375.  
**Artifacts:** REVIEW.tsv row 72, FOUR/REPORT.md §FOUR-150, atlas.md, atlas.py, atlas.log, atlas70.log. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-073 | FOUR-151 | Constructing every prefix information count**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-138,139,145,150,152,153. All counts for every odd b, every b≤1048575 and all but O(log B) budgets b≤B. Perturb x₀=2b+1 or −1 by M with v₂M=A−d−p when h>2r+2max(1,d). At −1 odd b derivative valuation equals 2v₂((b+1)/2). Review (checked) — For p≤b−h, k=A−d−p≥h−d. Hence 2k−2r>k+d so linear term controls and t+g_t−k−d maximizes at p. At −1 pairing odd reciprocals a,2m−a contributes 2m times units whose sum has valuation v₂(m)−1 for even m. Odd m immediate. Small b handled by 150.  
**Artifacts:** REVIEW.tsv row 73, FOUR/REPORT.md §FOUR-151, reach.md, atlas70.log, derivative.log, outbox.jsonl. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-074 | FOUR-152 | Geometric separation of exceptional budgets**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-151. D_b=4D_{b−1}+binom(2b,b)/(2b). The difference at gap l divided by the central binomial has numerator of O(l log(2b/l)) bits. High valuations at both endpoints force l=Ω(b). Review (checked) — Differentiating Pascal twice-shift identity at x=2b+1 cancels derivative of the binomial factor. Over l steps all summands positive. Common denominator via binomial and lcm factors has O(l log(2b/l)) bits, so valuation ≥Y/8−O(log Y) excludes l=o(Y). O(1) exceptions per dyadic block.  
**Artifacts:** REVIEW.tsv row 74, FOUR/REPORT.md §FOUR-152, reach.md. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-075 | FOUR-153 | Exact derivative residues and corrected threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-151–152. Through b=1048575 maximum derivative valuation 38. Last-term prediction fails e.g. b=18,34. Replaced preliminary d<b/4 note with FOUR-151 inequality to cover perturbation precision. Review (checked) — replay/derivative.log reproduces max 38 at 1048575 with scale 19 and precision 128. Nonzero residues fix valuations. Last term misses prior carry at 18 and 34. Use h>2r+2max(1,d) to ensure strict k>2r+d, superseding preliminary threshold.  
**Artifacts:** REVIEW.tsv row 75, FOUR/REPORT.md §FOUR-153, reach.md, derivative.py, derivative.log, outbox.jsonl. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-076 | FOUR-164 | Exact large capacities and survey**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-163. 30000 lengths across six b ranges. At T=10^100+5,b=32 sphere debit one, floor mod 2^32 equals 1475586873. Review (checked) — replay/allpairs.log crosschecks all 30000 via backward recursion and all three huge cases using floor modulo 2^b G₁. Each G_t divides G₁. replay/equality_failed.py exposes unequal intermediate thresholds at 1025,1 (1794 vs 1024 with slack 770). Only decisions agree. At 10^100+5 low bits 1475586873, debit one.  
**Artifacts:** REVIEW.tsv row 76, FOUR/REPORT.md §FOUR-164, implementation.md, capacity.log, capacity.py. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-077 | FOUR-165 | Rank implementation bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-130,134. Membership and decoding in poly(T)·2^O(b) via ordered classes, prefix modular cuts and explicit final strategy at max(30,10b). Review (checked) — Matching segment then next-class mismatch segment is disjoint and exhaustive per child. Subtract its start offset to invert using parent counts and recorded reply. Old zero rows fill slots by volume conservation. Explicit work only at s≤max(30,10b), polynomial in 2^s. Membership access, no explicit full subset list.  
**Artifacts:** REVIEW.tsv row 77, FOUR/REPORT.md §FOUR-165, implementation.md, outbox.jsonl. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-078 | FOUR-166 | Verified two-error paths**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-163,165. At T≥2050 finish at 12 questions by 3V(12,4)+9V(12,2)=3093. All 126 rank paths at T=2050,2507,2920 recovered. Review (checked) — V(12,4)=794 and V(12,2)=79 so 3×794+9×79=3093<4096. Greedy decreasing-radius centers fit. replay/ranks.log 42 paths each at 2050,2507,2920, including endpoint ranks. Reverse concatenation restores rank and allowance 2. General class bounds rely on T≥2050.  
**Artifacts:** REVIEW.tsv row 78, FOUR/REPORT.md §FOUR-166, implementation.md, ranks.py, ranks.log. Review control_outcome none returned.  
**Priority:** highest

**R2-THREE-079 | FOUR-167 | Lean arithmetic reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-136,163. Under row divisibility, compatible Trace and positive terminal scale balance, reduced numerator debit iff root threshold exceeds slack. Seven Lean theorems including DRX120Four.reduced_trace. Review (checked) — FOUR/Lemma.lean and Lemma.log seven declarations. Reduction preserves quotient mod K and slack since KW/W=K. Row condition makes quotient changes even in digit test. Trace plus positive scale makes nonnegative last equivalent to affordable cost. Does not supply particular trace construction.  
**Artifacts:** REVIEW.tsv row 79, FOUR/REPORT.md §FOUR-167, Lemma.lean, Lemma.log, Reduction.initial.lean, Reduction.initial.log, Trace.initial.lean, Trace.initial.log, Query.lean, Query.log. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-080 | FOUR-168 | Closeout replay of retained evidence**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — DRX-000120 FOUR-020,022,025,050,081,113–114,134–167. 15205 SAMcalc verify calls passed from 23 policy collections. All 43 compressed archives passed gzip integrity. 13 recalculated outputs matched saved logs byte for byte. Review (checked) — Re-added replay_plans, replay_more and replay_remaining logs 521+4463+10221=15205 over 6+11+6 collections. replay.log lists 13 matches. Archive integrity separate from policy checks, empty capped runs do not exclude strategies. Local repeats in replay/ include capacity, ranks, digitcheck and clamp.  
**Artifacts:** REVIEW.tsv row 80, FOUR/REPORT.md §FOUR-168, replay.sh, replay.log, replay_plans.py, replay_plans.log, replay_more.py, replay_more.log, replay_remaining.py, replay_remaining.log, reconcile.py, reconcile.log, evidence_manifest.py, EVIDENCE.sha256. Review control_outcome none returned.  
**Priority:** high

**R2-THREE-081 | Threshold comparison control**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** REVIEW.tsv row 76, FOUR-164. Attempted equality 2m₁=L_b fails at T=1025,b=1. Backward 1794 and forward 1024 both reject slack 770. Compare debit signs.  
**Artifacts:** replay/equality_failed.py, replay/allpairs.py, replay/allpairs.log. No control_outcome returned.  
**Priority:** high
