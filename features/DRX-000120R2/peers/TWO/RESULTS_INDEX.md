**R2-TWO-001 | ONE-041 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Weighted tail reserves 120/ONE-040 construction. Horizon t admits b/(1+E) up to small constant times λ^t/(1+t)^γ. Equal factors yield power sum. — Discount by α^i. Reindex t=R−1−i to sum (α/μ)^t(1+t)^g. At equality integral bounds give Θ(R^(g+1)), otherwise the larger endpoint dominates. Subtracting one before truncation funds F0 even at E=0.  
**Artifacts:** REVIEW.tsv:1, ONE/RESULTS_INDEX.md:241 REPORT.md §ONE-041. full_rate.md. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-002 | ONE-042 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Prepaid continuation lower bound 120/ONE-036,037,040–041. Forced slower growth after excess prepayment ensures positive fraction of rounds available for lower recurrence. Matching capacity upper bound. — A prepaid count ≥b−ki+1 exceeds the later baseline by kl−ki. Thus growth drops to λ−cn/a with forcing O(Dλ^i). Choosing ν above this and 1 gives exponent (1+ε)(ε+logλν)<1, excluding early prepayment. Discounting each remaining debit gives Ω(bR^g λ^−R) over εR steps.  
**Artifacts:** REVIEW.tsv:2, ONE/RESULTS_INDEX.md:247 REPORT.md §ONE-042. full_rate.md. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-003 | ONE-043 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Unbounded correction exponents 120/ONE-040 prepend 5/3 times first price and rescale families with repeated 3/2. Arbitrarily large integer and half-integer γ. — New gap minus M equals (5/3−1−3/2)a<0. For 8,6,2,1 gaps are −1,3,1,1 and tied share 2/4, preserved by scaling.  
**Artifacts:** REVIEW.tsv:3, ONE/RESULTS_INDEX.md:253 REPORT.md §ONE-043. full_rate.md, resonance.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-004 | ONE-044 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Factor classification and repair 120/ONE-040,043 15688 lists, 1449 positive γ. Replaced ineligible tied example with (20,12,9,3). — grid.py reverse-order independent count in grid.log gives 15688,1449,18. Old final gaps 3,3 violate uniqueness. New gaps −4,0,6,3. Twelve logged endpoint pairs agree.  
**Artifacts:** REVIEW.tsv:4, ONE/RESULTS_INDEX.md:259 REPORT.md §ONE-044. resonance_initial.py, resonance_initial.log, resonance.py, resonance.log, rates.py, stages.py. No new control_outcome returned.  
**Priority:** medium

**R2-TWO-005 | ONE-045 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Redundant adaptive sensor 120/ONE-001 weighted occupancy, exactly one occupied among n. Removing the costliest singleton preserves adaptive price (b+1)S+b max_{i<n}(cᵢ−sum earlier). — At pair total 2b both mismatches equal b so one negative kills exactly one. At most b positives protect untouched cheaper sites. Skipping one costs a later elimination ≥ its price. Pair excess b(cx−ci)+(b+1)(cn−cy) stays nonnegative at ties.  
**Artifacts:** REVIEW.tsv:5, ONE/RESULTS_INDEX.md:265 REPORT.md §ONE-045. single.md, singles2.log. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-006 | ONE-046 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Strict fixed benefit 120/ONE-045 fixed savings b max(0,S−cₙ) from costliest sensor. — With minimum t≤b all others need 2b+1−t. Slope cn−S picks endpoint, and t>b is dominated even at b=0.  
**Artifacts:** REVIEW.tsv:6, ONE/RESULTS_INDEX.md:271 REPORT.md §ONE-046. single.md, singles2.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-007 | ONE-047 checked**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Two failed extensions 120/FOUR-019 threshold extension gives 6 vs slope 7 for (2,3,3). Missing cheaper votes in preliminary finite rule caused 42 failures, superseded by 045. No native control declaration. — Threshold two bounds each singleton by two, threshold three separates the cheap site leaving two weights ≤3. Both miss slope 5+2=7. Counted 42 False in singles.log. For (1,3,3) second pivot needs 1+9.  
**Artifacts:** REVIEW.tsv:7, ONE/RESULTS_INDEX.md:277 REPORT.md §ONE-047. ../FOUR/REPORT.md §FOUR-019, single.md, singles.py, singles.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-008 | ONE-048 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Singleton grid 120/ONE-045–046 agree on 615 cases, SAMcalc adaptive full and deleted, fixed full. — Sum C(n+3,3) over n=2..6 times three budgets gives 615, matching 615 True rows. At (2,3,3), b=1 adaptive max(12,11)=12 and fixed min(15,13)=13.  
**Artifacts:** REVIEW.tsv:8, ONE/RESULTS_INDEX.md:283 REPORT.md §ONE-048. singles2.py, singles2.log. No new control_outcome returned.  
**Priority:** medium

**R2-TWO-009 | ONE-049 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Unequal life star 120/ONE-001,045 star with center z+1, leaves x positive and increasing costs. Price Σcx+max_i(cᵢz−Σ_{j<i}cⱼmin(xⱼ,z)). Supersedes cheapest-probe handoff with recentering. — Switch immediately before last suffix quota so z positive replies leave center alive and save at most min(xj,z) elsewhere. Upper negative branch convex in d by positive parts so bounded by endpoints. Positive quota recenters at k with surcharge ≤ck(h−1), including h=1.  
**Artifacts:** REVIEW.tsv:9, ONE/RESULTS_INDEX.md:289 REPORT.md §ONE-049. residual_star.md, star.py, star.log, lives.log. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-010 | ONE-050 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Costliest sensor essential 120/ONE-049 three sites a<b≤c, lives (1,y,1), y≥b/(b−a). Price by+min(a,c−b) versus by+a. Sweep dominance for c_n≥sum others. — Third query costs c+max(ay,b(y−1))=c+b(y−1). After t middle negatives first-site negative costs a+b(y−t), third positive c+b(y−t−1). Sweep simulation charges each wrong simulated report to a disjoint faulty block.  
**Artifacts:** REVIEW.tsv:10, ONE/RESULTS_INDEX.md:295 REPORT.md §ONE-050. residual_star.md, test3.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-011 | ONE-051 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Integer bend 120/FOUR-026 recurrence, 120/ONE-049. Closed evaluation via clipped adjacent integers at y−1−h/d. — Unrolling min recursion stops at m or pays iu then positive part. Slopes u−d and u put minimum at boundary or floor/ceil bend. d=0 forces zero.  
**Artifacts:** REVIEW.tsv:11, ONE/RESULTS_INDEX.md:301 REPORT.md §ONE-051. ../FOUR/REPORT.md §FOUR-026–027, residual_star.md, kink.py. No new control_outcome returned.  
**Priority:** high

**R2-TWO-012 | ONE-052 checked**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Unequal grid and failed guesses 120/ONE-049–051. 4480 stars, 4375 triples, 455000 Bellman checks. Failed first elimination and candidate formulas superseded by 051. No declared native controls. — Price triples C(15,3) times 1000 gives 455000. Inspected bell2.py pair boundary and both decrement branches, pass in bell2.log. At (3,5,7),(2,3,1), savings min(2,1)=1 from 21, giving 20. star.log zero, kink.log 4375.  
**Artifacts:** REVIEW.tsv:12, ONE/RESULTS_INDEX.md:307 REPORT.md §ONE-052. residual_star.md, lives.py, star.py, test3.py, explore.py, explore2.py, explore3.py, bell.py, bell2.py, kink.py and matching logs, explore.log, explore2.log, explore3.log, kink.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-013 | ONE-053 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Every sensor necessary 120/ONE-049,050 costs (2,3,4) lives (1,3,1) price 10 vs deletions 13,12,11. 59 strict cases across 8855 overlapping comparisons. — Deleted centers 1,2,3 give baselines 13,6,11 with surcharges 0,6,0. Third first costs 4+max(6,6). Overlap counts 4480+4375.  
**Artifacts:** REVIEW.tsv:13, ONE/RESULTS_INDEX.md:313 REPORT.md §ONE-053. omit.py, omit.log, lives.log, test3.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-014 | ONE-054 context**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Costliest first or omitted 120/ONE-049 conjecture V=min(star_n, cost starting n). Resolved by 057. No failures on stated grids and 500 random draws. — At two sites deletion always uses cheapest. top.log ends zero failures, stress.log reaches draw index 475 checkpoint. General recurrence follows from 057.  
**Artifacts:** REVIEW.tsv:14, ONE/RESULTS_INDEX.md:319 REPORT.md §ONE-054. top.md, top.py, top.log, stress.py, stress.log. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-015 | ONE-055 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Shift and rotation 120/FOUR-030 shift implies negative worst at ≥2 lives. Rotation under smaller-state hypothesis and one-life relabeling. — One changed mismatch saves i one error and adds at most one elsewhere. With both positive every queried coordinate loses one, others two, dominated by double negative. At one life each, swapping labels saves the first price difference.  
**Artifacts:** REVIEW.tsv:15, ONE/RESULTS_INDEX.md:325 REPORT.md §ONE-055. top.md, shift.py, shift.log, lip.py, lip.log, ../FOUR/REPORT.md §FOUR-030. No new control_outcome returned.  
**Priority:** high

**R2-TWO-016 | ONE-056 context**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Single remaining boundary 120/ONE-054,055 and 120/FOUR-032 leave only second-costliest one life, negative child nonstrict. Resolved by 057. 728000 candidate recurrence checks. — Only deleting the last leaf can lose a maximizer beyond its baseline charge. frontier.py scans C(16,4)×100×4=728000 such states against the candidate, pass. Closed by 057.  
**Artifacts:** REVIEW.tsv:16, ONE/RESULTS_INDEX.md:331 REPORT.md §ONE-056. frontier.py, frontier.log, ../FOUR/REPORT.md §FOUR-032. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-017 | ONE-057 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Costliest first theorem 120/ONE-049–056 and 120/FOUR-030,032. General singleton V=min(star_n,cₙ+max(V(N),V(P))). Strict positive branch forces all n negatives. Long leaves cost less in total than second-highest price. Resolves 054,056. — Strict need persists down negatives since star grows ≤cn per life. For one-life penultimate i with omissible negative child, az>Σcj min(xj,z) funds long-leaf sweep. Positive child strictly needs n so z negatives plus remaining long baseline cost ≥S−a, contradiction. Other strict children rotate by 055 after reducing n to one.  
**Artifacts:** REVIEW.tsv:17, ONE/RESULTS_INDEX.md:337 REPORT.md §ONE-057. closure.md, ../FOUR/REPORT.md §FOUR-030,032, 2091-second handoff. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-018 | ONE-058 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Linear-memory solver 120/ONE-057 sorted prefix DP O(n² max r) operations, O(max r) memory. 8855 agreements. — At one life a negative drops top and positive advances depletion t. Backward scan overwrites prefix values only after reading them, O(n) star per cell by prefix sums. At maximum depletion U=0.  
**Artifacts:** REVIEW.tsv:18, ONE/RESULTS_INDEX.md:343 REPORT.md §ONE-058. closure.md, singleton_dp.py, singleton_dp.log, omit.py, lives.log, test3.log. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-019 | ONE-059 corrected**  
**Status:** Unconditional  
**Summary & key equation(s):** Weighted quantile stopping 120/ONE-058 U=max(A(τ),max_{j<τ}min(A(j),D(j))) with τ first time remaining price sum ≤top. 8855 matches. — REPORT.md §ONE-059 replaces unrelated jump.md. First A minimum occurs at nonnegative difference. Before index j stopping pays ≥A(j), later risks D(j). First A below or equal to max bound attains it. stopping.py and stopping.log restore 8855 matches.  
**Artifacts:** REVIEW.tsv:19, ONE/RESULTS_INDEX.md:349 REPORT.md §ONE-059. jump.md, jump.py, jump.log, star.py, omit.py. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-020 | ONE-060 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Integral homogeneous singleton price 120/ONE-057–059,120/FOUR-024. Φ=min(S*,qm+max(Aτ,Φprev)), Φ−q≤V≤Φ, slope integral for integral inputs. Sharp distinct prices (2,3,4), lives (2,6,1). — Under 061 savings derivative bound, adding J cancels maximal decline before τ and drops of support only raise savings. Thus intermediate qj+Φj ≤ max(Φ0,Aτ). At j=0 induction absorbs prefix error ≤q, terminal Aτ always available. Star slope ≤q gives same interval. Example Aτ=20, prefix 16, S*=24, stopping.log V=20.  
**Artifacts:** REVIEW.tsv:20, ONE/RESULTS_INDEX.md:355 REPORT.md §ONE-060. envelope.md, endpoints.py, envelope.log. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-021 | ONE-081 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Lean policy repair 120/FOUR-030,120/ONE-055,065. Arbitrary target pair-sum transfer, negative worst singleton and one-life price increment. Checked in Lean. — Two gains violate their own pair bound. For sole gain d redirect first d discrepancies, charging each other survivor ≤d. Singleton.lean and Singleton.log WeightedObservation.pairTransfer, negativeWorst, extraLife use propext, Classical.choice, Quot.sound.  
**Artifacts:** REVIEW.tsv:21, ONE/RESULTS_INDEX.md:481 REPORT.md §ONE-081. transfer.md, Lemma.lean, Lemma.log, Singleton.lean, Singleton.log. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-022 | ONE-082 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** OR and identity coincide 120/ONE-049 star center vs all leaves has same remaining cost as full identity at every positive life vector. — All zero answers retain center so every leaf must expire. During switch a center and leaf remain opposite until decision, hence 049 lower cost unchanged.  
**Artifacts:** REVIEW.tsv:22, ONE/RESULTS_INDEX.md:487 REPORT.md §ONE-082. transfer.md, or_shift.py, or_shift.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-023 | ONE-083 checked**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Output-class transfers fail 120/ONE-081,082. Opposite pairs alone fail 3→4. Total-gain weighted OR fails 4d+3→5d+3. Mathematical controls only. — At z=1 unit leaves (1,1) cost 2+1 versus 4 at z=0. At prices 1,2 baseline 2d+3 plus 2d equals 4d+3, after change baseline 5d+3 alone.  
**Artifacts:** REVIEW.tsv:23, ONE/RESULTS_INDEX.md:493 REPORT.md §ONE-083. transfer.md, color.py, color.log, or_shift.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-024 | ONE-084 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** First grid missed weighted failure 120/ONE-083 initial 1995 comparisons missed ordered leaf lives (3,1), expanded OR grid 18304 verified exact agreements with ONE-082. — or_shift.log has 18304 data rows. C(4,2)×64+C(5,3)×256+C(6,4)×1024=18304. Sorting lives along prices omits inversion 3,1.  
**Artifacts:** REVIEW.tsv:24, ONE/RESULTS_INDEX.md:499 REPORT.md §ONE-084. color.py, color.log, or_shift.py, or_shift.log, star.py. No new control_outcome returned.  
**Priority:** medium

**R2-TWO-025 | ONE-085 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Universal unit-price transfer 120/ONE-081–083 arbitrary finite alphabets, nonconstant target, fixed signed change for every positive base. Nonincrease iff all gains in one class and every outsider loses their sum or more. — Retry one discrepancy per gain and prune one final mixed level per simultaneous outsider loss. Conversely private symbols repeated ≥L+1 in 2L steps pay for any surviving outsider, so core star at R≥2L costs kR−1. Positive core change violates nonincrease.  
**Artifacts:** REVIEW.tsv:25, ONE/RESULTS_INDEX.md:505 REPORT.md §ONE-085. unit_transfer.md, Unit.lean. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-026 | FOUR-081 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Wrapped versus ordinary progressions DRX-000120 FOUR-075,079,080. Ordinary p=14 menu first missed cyclic target, onset 14. Four additional generators restore it. Threshold sharing, 300 exact cover checks and six True SAMcalc 3.5.0 verified policies including mixed step-three menu. — Largest least-size 27 yields final failure 13. New 2 permits 8+2 and 11+2, new 1,4,5 fill remaining wraps. Threshold indicators sum to charge. 56+56+188=300.  
**Artifacts:** REVIEW.tsv:26, FOUR/RESULTS_INDEX.md:481 REPORT.md §FOUR-081, onset.md, progression.py, progression-first.log, progression.log, progression.pkl.gz. No new control_outcome returned.  
**Priority:** high

**R2-TWO-027 | FOUR-082 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Sharp transient profile DRX-000120 FOUR-080. Sorted exceptional counts q_(i)≤max(0,min(i,M−1)−1). For M≥p total ≤(p−1)(p−2)/2 with equality forcing all optimal sizes to be prefixes of repeated p−1. — Positive prefix costs strictly order residues. Length ≤i and ≤M−1 unless fallback gives zero exceptions. Equality requires size ≥p(p−2)+1=(p−1)^2 hence p−1 identical maximal letters.  
**Artifacts:** REVIEW.tsv:27, FOUR/RESULTS_INDEX.md:487 REPORT.md §FOUR-082, onset.md. No new control_outcome returned.  
**Priority:** high

**R2-TWO-028 | FOUR-083 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Hidden residue in the fixed bill DRX-000120 FOUR-049,079. q+1 equal dimension tables O(log q), common affine adaptive price, fixed (t+4)D+1 plus an optional indicator b≡j mod q. — Odd 2b+1 never free mod 2q. Charge one requires exactly one allowed residue so deleting 2j+1 adds one only for b=j mod q. Duplicate constraints leave covers unchanged under 049 addressing.  
**Artifacts:** REVIEW.tsv:28, FOUR/RESULTS_INDEX.md:493 REPORT.md §FOUR-083, oracle.md. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-029 | FOUR-084 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact randomized identification and decision DRX-000120 FOUR-083. q exact price queries. Error ε<1/2 needs ceil(q(1−2ε)/(1−ε)) for affineness, ceil((1−ε)(q+1)−1) for identification. — Null-path affine decisions occur with probability ≥1−ε and miss fraction ≥1−s/q. Identification has at most s+1 successes per seed. Uniform sampling plus default null probability 1−ε gives exceptional success (s+ε)/q for s<q.  
**Artifacts:** REVIEW.tsv:29, FOUR/RESULTS_INDEX.md:499 REPORT.md §FOUR-084, oracle.md, outbox.jsonl. No new control_outcome returned.  
**Priority:** high

**R2-TWO-030 | FOUR-085 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** One exceptional quote ever DRX-000120 FOUR-083,084. Adding size 2q+2j+1 at charge one removes every exception except b=j. Same bounds even given common infinite tail. — p+d cannot cover d exactly. At d+kp for k≥1 pad with k−1 free copies. Other odd residues already pay one. Tail queries thus give no extra distinguishability.  
**Artifacts:** REVIEW.tsv:30, FOUR/RESULTS_INDEX.md:505 REPORT.md §FOUR-085, oracle.md. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-031 | FOUR-086 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Finite horizon for fixed prices DRX-000120 FOUR-055. At n≥2, r=binom(n,2), H=r^ceil(r/2), L=(2^n+1)H. For some d≤H, F(D+d)=F(D)+αd for D≥(d−1)L via integral cone decomposition. — Floor at most m+1 ray coefficients. Integral residual demand ≤L. Any d positive pieces contain a consecutive multiple of d by prefix residues. Replace at fractional cost and remove one copy from D+d, including d=1.  
**Artifacts:** REVIEW.tsv:31, FOUR/RESULTS_INDEX.md:511 REPORT.md §FOUR-086, oracle.md. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-032 | FOUR-087 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Doubly exponential price learning DRX-000120 FOUR-084–086. Worst-case quote count to decide fixed affineness or learn the fixed bill with fixed truthful price ≤S is 2^(2^Θ(S)), even with adaptive quotes and any fixed error below 1/2. — Truthful S bounds n by 2^S. Two tail periods multiply to ≤H² so agreement across that length fixes slope and correction. Conversely t≤loglog q+O(1) fits q doubly exponential and 084 still costs Ω(q).  
**Artifacts:** REVIEW.tsv:32, FOUR/RESULTS_INDEX.md:517 REPORT.md §FOUR-087, oracle.md, outbox.jsonl. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-033 | FOUR-088 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Isolated quote tests DRX-000120 FOUR-085. 40 SAMcalc 3.5.0 fixed verifications at q=4, plus 48 direct compressed attainment checks at q=65536,2^64. — 40 True in oraclecheck.log. At t=7 null (11)(2b+1)+1=22b+12. Two large q times four cases times six demands gives 48 compressed comparisons, using 085 padding.  
**Artifacts:** REVIEW.tsv:33, FOUR/RESULTS_INDEX.md:523 REPORT.md §FOUR-088, oracle.md, oraclecheck.py, progression.py, oraclecheck.pkl.gz, oraclecheck.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-034 | FOUR-089 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Improved determinant and support bounds DRX-000120 FOUR-086. Binary differences modulo two give Cramer cancellation by 2^max(0,s−n). Minimum support k has 2^k≤(k+1)^(r+1). Use B and L=KB from horizon.md in the horizon law. — Binary cut rank ≤n−1 by constant kernel. Ones replacement adds ≤1 rank, giving common even-row factors. Equal augmented subset sums permit maximal integral exchange killing a support column, so 2^k≤(k+1)^u.  
**Artifacts:** REVIEW.tsv:34, FOUR/RESULTS_INDEX.md:529 REPORT.md §FOUR-089, horizon.md. No new control_outcome returned.  
**Priority:** high

**R2-TWO-035 | FOUR-090 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Two-window affine test DRX-000120 FOUR-087,089. First B budgets and T..T+B certify affineness, T=KB². Double log complexity between S−O(1) and 2S+log₂ S+O(1). — Two d blocks advance odd demand by 2d. Tail T,T+d fix slope. Every residue meets both windows so nonincreasing residual is trapped between equal values, including B=1.  
**Artifacts:** REVIEW.tsv:35, FOUR/RESULTS_INDEX.md:535 REPORT.md §FOUR-090, horizon.md. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-036 | ONE-106 checked**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Two-label transition fails 120/ONE-103. Local test fails 6→5,6→5,8→7. Positive-profile lifts unsuccessful, 1→0 lifts work. Superseded by 107. — ghost.log confirms 6→5 twice and 8→7. An isolated row losing its sole life can simply disappear from the final game, so this lift cannot supply positive final profiles.  
**Artifacts:** REVIEW.tsv:36, ONE/RESULTS_INDEX.md:631 REPORT.md §ONE-106. mixed.md §106, transition.cpp, tr4.log, tr5.log, tr6.log, lift.py, lift2.py, ghost.py and corresponding logs, lift.log, lift2.log, ghost.log. No new control_outcome returned.  
**Priority:** medium

**R2-TWO-037 | ONE-107 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Five-site search 120/ONE-103,106. Random 250000 miss. Mask 1366 found 10→9. SAMcalc checks x=1…11 and 20 large profiles. — mixed.log ends 10→9 on six columns. Reading bits of mask 1366 gives indices 1,2,4,6,8,10 (zero based). At z=3,b=1 the large-x intercept is ceil(9/2)−1=4.  
**Artifacts:** REVIEW.tsv:37, ONE/RESULTS_INDEX.md:637 REPORT.md §ONE-107. mixed.md §107, loss.cpp, loss.log, all5.cpp, all5.log, mixed.py, mixed.log, mixedcheck.py, mixedcheck.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-038 | ONE-108 checked**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Terminal discrepancy correction 120/ONE-104. Tail heuristic 3 instead of 4. Corrected terminal branch suggests ceiling. Question 1 opening fails, replaced by 6. — Two zeros on probe one leave 12−2=10 middle lives. Half costs five, so 2+5>6. Probe six spends three per zero. The ceiling gives 4 instead of 3 at z=3.  
**Artifacts:** REVIEW.tsv:38, ONE/RESULTS_INDEX.md:643 REPORT.md §ONE-108. mixed.md §108, tailprice.py, tailprice.log, tail2.py, tail2.log, peer posts. No new control_outcome returned.  
**Priority:** high

**R2-TWO-039 | ONE-109 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Directional price game 120/ONE-086,108. Unit cost, any alphabet. max(V0,x+F)≤V≤max(M−1,x+F) by charging replies matching A and terminal cover. — Each discrepancy costs one and subtracts one from x, cancelling. Matching replies spend other lives. A split starts at M≥2 so ≤M−1 splits before resolution, and pure opponent cover needs τ−1 matches before final pair.  
**Artifacts:** REVIEW.tsv:39, ONE/RESULTS_INDEX.md:649 REPORT.md §ONE-109. direction.md §109. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-040 | ONE-110 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Sharp tail onset 120/ONE-109,090. Constant probes handled at x=1 by pair and retained constant. Threshold M−1−F attained by m-row star plus all ones. — A constant separator makes pure τ=max life. Before last elimination pair cost ≥that life, leaving τ−1 budget after step even when x=1 needs separate comparison. In star z matches kill center and leave ≤z singleton lives, so F≤2z−1. Triple forces equality and mz−1 forces onset.  
**Artifacts:** REVIEW.tsv:40, ONE/RESULTS_INDEX.md:655 REPORT.md §ONE-110. direction.md §110, peer post. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-041 | ONE-111 checked**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Lower envelope need not suffice 120/ONE-109. 500 checks pass, 20 strict lower bounds including binary trial 104 cost 7 versus 6. — direction.log ends 20 misses. At trial 104 max(6,2+4)=6 below 7. M=9 permits upper 8.  
**Artifacts:** REVIEW.tsv:41, ONE/RESULTS_INDEX.md:661 REPORT.md §ONE-111. direction.py, direction.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-042 | ONE-112 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Hardest-pair tail slope 120/ONE-109. Arbitrary positive prices and labels. V=px+F from x≥1+K(M−1)/δ, p maximum cheapest opponent separator, δ nearest distance to a distinct price or zero. — A hardest pair forces px. A matching reply spends an outside life at price ≤p, discrepancies spend x, and at least one last cost is saved at resolution. Thus overhead ≤K(M−1).  
**Artifacts:** REVIEW.tsv:42, ONE/RESULTS_INDEX.md:667 REPORT.md §ONE-112. weightedtail.md §112, peer post. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-043 | ONE-113 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Constant probes collapse 120/ONE-081. W=V−px lies in [0,K(M−1)]. From x≥2 W=min(B,Wprev+c−p). Splits stabilize by induction. — At x≥2 common reply trades one A life against one on every outsider so 081 dominates. Truthful hardest opponent preserves slope on a split. A running minimum or positive drift to a fixed cap stabilizes.  
**Artifacts:** REVIEW.tsv:43, ONE/RESULTS_INDEX.md:673 REPORT.md §ONE-113. weightedtail.md §113. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-044 | ONE-114 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Gap controls onset 120/ONE-113. F−W≤max(0,K(M−1)−δ(x−1)). Local gap replaces global minimum. — Preserving child deficit loses K and gains at most δ relative to parent bound. Smaller slopes contribute ≤K(M−1)−δx<0 at onset, even for resolved children.  
**Artifacts:** REVIEW.tsv:44, ONE/RESULTS_INDEX.md:679 REPORT.md §ONE-114. weightedtail.md §114. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-045 | ONE-115 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Near-sharp delayed onset 120/ONE-112. M unit-life leaves, singleton price p, shared ε surcharge. V=min(p(x+M−1),(p+ε)x). — After j shared positives the final pair adds p(x−j) to j(p+ε)+(M−1)p. If A dies earlier pay x(p+ε). Crossing at p(M−1)/ε gives ceiling including equality.  
**Artifacts:** REVIEW.tsv:45, ONE/RESULTS_INDEX.md:685 REPORT.md §ONE-115. weightedtail.md §115, localgap.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-046 | THREE-087 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Two factors in the norm bound 120/THREE-080,086. For λ/S denominator q, g=gcd(S,q), u=S/g, the bound in bits is [(log₂ 3) log u+2 log g]/G+O(L/G²). — For p≥L charge e log₂3 dominates log₂(2e+1). Above L^(2/3) increments beyond first ≤log₂(5/3)<2log₂3/3. Remaining small primes cost O(L^(2/3)G). Divisor submultiplicativity handles shared factors.  
**Artifacts:** REVIEW.tsv:46, THREE/RESULTS_INDEX.md:519 ratio.md §087.. No new control_outcome returned.  
**Priority:** high

**R2-TWO-047 | THREE-088 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Hidden information at a fixed ratio 120/THREE-082,086,087. Three choices per squared generator and bounded rational recentering give log₂ M_ratio=(log₂ 3)L/G+O_ratio(L/G²) for any fixed rational ratio in the open interval. — Modulo each split prime the two evaluations have zero patterns 10,11,01. Unit multiplication preserves these. Finite compact cover gives one common rational recentering for constant fraction, hence bounded denominator loss on fixed interior arc.  
**Artifacts:** REVIEW.tsv:47, THREE/RESULTS_INDEX.md:525 ratio.md §088 equation (9).. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-048 | THREE-089 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform denominator interpolation 120/THREE-083,087,088. For 6≤h≤N, denominator ≤h, maximum bits [(log₂ 3)log(N/h)+2log h]/G+O(L/G²). Binary choices determine the ratio, ternary choices preserve it. — Common D cancels from slope ratio. Binary half-log norm budget R−C and ternary budget L−R yield b+t log₂3 bits up to bounded selection cost. At h=6 use 7/6. Upper increases with log g since 2>log₂3.  
**Artifacts:** REVIEW.tsv:48, THREE/RESULTS_INDEX.md:531 ratio.md §089 equation (10).. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-049 | THREE-090 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Two finite ratio examples 120/THREE-088,089. SAMcalc distinguishes 2638 bills at fixed 8/7 and 3727 at a mixed ratio by V₁. — ternary.py tests distinct V1 via minimal_sets on constant S. Both ternary.log witnesses distinguish only column 1. For no binary factors u=1,v=0 gives z/S=4/28, confirming 8/7.  
**Artifacts:** REVIEW.tsv:49, THREE/RESULTS_INDEX.md:537 ratio.md §090, ternary.py, ternary.log, sharp.py.. No new control_outcome returned.  
**Priority:** high

**R2-TWO-050 | THREE-091 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact symmetric gap formula 120/THREE-038. Unit weights, all binary words, arbitrary target of Hamming weight. Equation (12) removes dominated gaps. Eventual bill by 4n³, slope from one distant quote after public parameters. — Coefficient of r is floor(b/h)−b≤0. Substituting h=1 gives full slope. Otherwise distinct slopes differ ≥1/n² and penalties ≤2n, so at 4n³ the largest slope wins and its one-sided interval excludes all others.  
**Artifacts:** REVIEW.tsv:50, THREE/RESULTS_INDEX.md:543 gaps.md §091, gaps.py, gaps.log.. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-051 | FOUR-123 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Single-budget transition DRX-000120 FOUR-110,120–122. With u=max(0,pK/v−b)=O(√K), ratio N(K,b)/(C√Kφ^K)=exp(v³u²/(2Kp(1−p)))·(1+O(log K/√K)). Flat side relative O(log K/K). — At terminal displacement vu the Gaussian penalty is (vu)^2/(2(K/v)p(1−p)). Strip width O(log K) changes it by O_D(log K/√K). Above the peak prune to floor b* and use 122.  
**Artifacts:** REVIEW.tsv:51, FOUR/RESULTS_INDEX.md:733 REPORT.md §FOUR-123, critical.md, outbox.jsonl. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-052 | FOUR-124 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Transcript efficiency on the whole approach from below DRX-000120 FOUR-122,123 and TWO notes 6450,6469. For b≤pK/v with difference o(K), N(K,b) asymptotically attains the transcript bound. Use a moving logistic center and cut the heat at k>j/3. — Tilting gives odds ρ^−3. With ν≥c/√K the strip first difference O(ν+1/√K) is o(νm). Logistic derivative ratio e^.3<2 pays the shorter forward interval. At cutoff e^−.02j beats .99^(2j/3). Large moving term forces s=O(j+1/ν), so exponential scale error loses to inverse-square surplus.  
**Artifacts:** REVIEW.tsv:52, FOUR/RESULTS_INDEX.md:739 REPORT.md §FOUR-124, moderate.md. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-053 | FOUR-125 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Minimum tilt removes the window split DRX-000120 FOUR-124,122 and TWO note 6484. For η=max(1/K,(pK/v−b)/K)→0 from b≤pK/v, the relative error to the exact transcript bound is O(η log(1/η)). — Floor ν at D/K shifts τz by O(1) only on lifted cases. Curvature O(1/K+ν/√K+ν²)=O(ν). Over √m steps with nonnegative deficit the adjacent relative change is O(1/√m), restoring comparison even at u=0.  
**Artifacts:** REVIEW.tsv:53, FOUR/RESULTS_INDEX.md:745 REPORT.md §FOUR-125, moderate.md. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-054 | FOUR-126 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Constant-factor efficiency away from criticality DRX-000120 FOUR-120,124. For every fixed ζ>0, N(K,b) is at least c_ζ times the transcript bound when b/(K+3b)≤p−ζ. Restrict thresholds to j≤s−1 for s questions left and change attenuation at z=1/7. — Reachable j≤s−1 keeps λ power nonpositive. At κ=0 exponential sums ≈1.983 and 1.892 below 2. Cutoff loss .009 beats −2log(.99)/3. Individual ratio 1/.78 exceeds exp(.20) with room. For r>.39t use j>J+.17t and t≥K−O(1) on leader paths.  
**Artifacts:** REVIEW.tsv:54, FOUR/RESULTS_INDEX.md:751 REPORT.md §FOUR-126, global.md. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-055 | FOUR-127 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Universal bounded price error DRX-000120 FOUR-110,122,125,126. K₀ least K with all transcript bounds at j≤b permitting n gives V_n(b)=3b+K₀+O(1) uniformly n≥3. Error ≤1 eventually for K₀→∞ and liminf b/(K₀+3b)≥p. — Pascal adds at most half the previous volume for t≥3j, hence all bounds grow ≥4/3 per K. Taking subsequences below, at and above p gives uniform c. Near plateau one extra step beats any o(1) loss.  
**Artifacts:** REVIEW.tsv:55, FOUR/RESULTS_INDEX.md:757 REPORT.md §FOUR-127, global.md. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-056 | FOUR-133 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Translation of protected balls DRX-000120 FOUR-130,132. For large T and 1≤b≤T/4097 the binary prefix criterion is exact. Common random translation reduces padding to 3% of the class-specific deviation allowance. Strengthened by FOUR-134. — Uniform translation intersects a given transcript set with probability ≤U V(s,d)/2^s by union bound. Expected normalized losses <.03 force simultaneous losses ≤floor(.03E). Geometric deviation sum swaps binomial and tail sums, valid through s=72.  
**Artifacts:** REVIEW.tsv:56, FOUR/RESULTS_INDEX.md:793 REPORT.md §FOUR-133, translate.md. No new control_outcome returned.  
**Priority:** high

**R2-TWO-057 | FOUR-134 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Finite exact binary capacity DRX-000120 FOUR-128,130,133,135. Every T≥1025b, b≥1. Capacity A−[2^T−AW<2m₁(A)] for unrestricted binary subsets. Affine rounding allowance (s−10d+10)/4 and geometric padding leave at most three maximal rows to reserve. Extends FOUR-130,132,133. — At l=s−10d the linear remainder (l+9)/4−(2l+10)/8=1 pays both roundings. For s≥40 multiples f_s<.5 gives at most three protected rows. Prefix error exponent .05 is below available .95s/T. Restoring translated balls leaves zero class by completion.  
**Artifacts:** REVIEW.tsv:57, FOUR/RESULTS_INDEX.md:799 REPORT.md §FOUR-134, explicit.md, exactsparse.md, sharpen.py, sharpen.log, outbox.jsonl. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-058 | FOUR-135 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Rational bounds at small horizons DRX-000120 FOUR-134. At s=30 normalized base sum <73/100. At s=40 through 210 by tens translation bound <12/1000. — Inspected and replayed sharpen.py locally, sharpen.log byte identical. Exact fractions give base 0.72688831938 and maximum 0.011640132712 at 40. Split multiplier 51·125·1025/(50·128·1024)<1.  
**Artifacts:** REVIEW.tsv:58, FOUR/RESULTS_INDEX.md:805 REPORT.md §FOUR-135, explicit.md, sharpen.py, sharpen.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-059 | FOUR-136 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Prefix information as a population residue DRX-000120 FOUR-130,134. For T≥2b+1 the forward slack correction L_b is a weighted bit sum. Its ordered digits through depth j encode n modulo 2^p_j exactly, p_j=max_{t≤j}(t−v₂(H_t/G_t)), H_t=W−2^tV(T−t,b−t). — H increment divisible by u_t as G_t divides the binomial term. Smaller child gives cumulative debit e_t u_t. Equal strings force 2^t to divide population difference times H_t/G_t, and induction gives converse.  
**Artifacts:** REVIEW.tsv:59, FOUR/RESULTS_INDEX.md:811 REPORT.md §FOUR-136, bitprefix.md, digits.py. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-060 | FOUR-137 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact full-information density DRX-000120 FOUR-136. p_b=b iff G₁/G_b odd. Density in T equals 2^−popcount(b) plus 1/(2b) for powers of two. — Only t=b can supply b bits. Pascal leaves H_b/G_b congruent to G1/Gb modulo two. When Gb even, valuation difference floor(log₂b)−v₂b vanishes only for powers of two. Extra residue disjoint from bit containment, including b=1.  
**Artifacts:** REVIEW.tsv:60, FOUR/RESULTS_INDEX.md:817 REPORT.md §FOUR-137, bitprefix.md, digitcheck.py, digitcheck.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-061 | ONE-163 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parity checks and guard overlap 120/ONE-159, FOUR-047. 186 comparisons and core R through five pass. Prior width proof recognized. Unequal core demands ≤R and guard mass ≥(k−1)R, individual guards ≤R, with anchor yield τ+G+R−1. — A guard reaching zero stays absent. At the Rth positive in guard phase each residual ≤scheduled remaining negatives, also for absent guards. Core-phase peak leaves none and k min(u,R)≤u+G by splitting at R. If guards finish first anchor alone survives.  
**Artifacts:** REVIEW.tsv:61, ONE/RESULTS_INDEX.md:973 REPORT.md §ONE-163. parity.py, parity.log, parity.md §163, correction post. No new control_outcome returned.  
**Priority:** high

**R2-TWO-062 | ONE-168 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Opening and graph verification 120/ONE-154,164–166. 2096388 price and 13844952 action checks. SAMcalc 100 deficiency checks. — Inspected allpair.cpp then built locally g++ -O2. localpair.log matches. count.py and count.log independently sum actions (4^k−1)(4^(n−k)−1) for each k-probe and both modes. Minimal singleton count n minus distinct incidence codes. Totals agree including 13703760 new at five.  
**Artifacts:** REVIEW.tsv:62, ONE/RESULTS_INDEX.md:1003 REPORT.md §ONE-168. allpair.cpp, allpair.log, ray.py, ray.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-063 | ONE-181 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact uniform price spectrum 120/ONE-169,175. All n≥9 common-life pair menus characterized by λ,b,c, finite curvature m, weight Σ(6h+4)m_h and one first-price exception. — At λ=1,b=0 odd n forces floor three against line one at R=1. If floor alone wins E0=1, E1=0 by convex descent to zero. Otherwise residual deletion slope −s costs ≥s+3(2E0+s) with s≥E0−E1. Hence W fits except single m1.  
**Artifacts:** REVIEW.tsv:63, ONE/RESULTS_INDEX.md:1081 REPORT.md §ONE-181. spectrum.md §181, corrected peer handoffs. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-064 | ONE-183 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Every permitted sequence constructed 120/ONE-176,181. Isolates or three-vertex path, b triangles, hub components and edge padding realize the entire spectrum. — Path leaves R surplus without original isolate. Hub of 2h+1 triangles uses 6h+4 vertices giving odd excess (2h+1−R)+. Residual n−u−3b−W even ≥0 accepts edges including zero padding. Omit unique exceptional hub and use floor at R=1.  
**Artifacts:** REVIEW.tsv:64, ONE/RESULTS_INDEX.md:1093 REPORT.md §ONE-183. spectrum.md §183. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-065 | ONE-184 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Finite uniform capacities 120/ONE-181,178–179. B=n−2−parity. Maximum family P4(B). Independent bits largest q with 6q²+2q+2≤B, fixed quotes 1+floor((B−8)/12) for B≥10, zero otherwise. — For j=0 swap empty and part one, j=1 swap two ones and part two, later swap j,j against j−1,j+1. Second differences isolate exactly E_j at maximal weights 10,20,12j+8. Each pair alone forces quote j. Sum first q weights 6q²+2q+2. Two parts beyond J would cost ≥12J+20>B.  
**Artifacts:** REVIEW.tsv:65, ONE/RESULTS_INDEX.md:1099 REPORT.md §ONE-184. spectrum.md §184. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-066 | FOUR-143 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Intermediate bit loss and recovery DRX-000120 FOUR-136. T=151,b=15,n=1,3. L₈ differs, L₉ and L₁₀ coincide, L₁₁ differs. — bits.py direct diagonal sums give difference 6360749563136 at 7 and 8, zero at 9 and 10, then 7624512512 at 11. See bits.log.  
**Artifacts:** REVIEW.tsv:66, FOUR/RESULTS_INDEX.md:853 REPORT.md §FOUR-143, collision.md, ratios.log, ratios.py. No new control_outcome returned.  
**Priority:** high

**R2-TWO-067 | FOUR-145 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary precision in the sphere volume DRX-000120 FOUR-136,137. h=2^r≤b<2h. On classes s=(T−1) mod 2h containing the bits of b−h, v₂(ΔW)=v₂(ΔT)−r. p_b=b for s≥h, else max(s+1,b−v₂W). All counts b−h+1..b occur. — Only i=h maximizes v₂i in Vandermonde and residual factor odd by containment. For s<h gcd valuation persists through s+1 then odd B at s+2 if present. W/2 permutes X residues, supplying counts from c+1 on eligible classes collectively.  
**Artifacts:** REVIEW.tsv:67, FOUR/RESULTS_INDEX.md:865 REPORT.md §FOUR-145, spectrum.md, spectrum.py. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-068 | FOUR-146 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Complete power-of-two information spectrum DRX-000120 FOUR-138,145. For b a power of two, density of p_b≤k equals k/(b·2^(b−k)), 1≤k≤b. Least period b·2^(b−1) with one parity-only class. Mean loss 1−2/b+2^(1−b)/b. — For k<b multiply k/(2b) by 2^(1−b+k). Differencing yields mass (k+1)2^(k−1)/(b2^b), including k=1. Geometric sum gives zero loss at b=1.  
**Artifacts:** REVIEW.tsv:68, FOUR/RESULTS_INDEX.md:871 REPORT.md §FOUR-146, spectrum.md, outbox.jsonl. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-069 | FOUR-147 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Spectrum enumeration DRX-000120 FOUR-145–146. Eligible formula comparisons through b=64. Double-period cumulative counts k·2^k at b=1,2,4,8,16. — spectrum.py compares recurrence on eligible classes over 512 lengths per b. spectrum.log b=16 ends 557056, equal 17·32768. Cumulative difference k2^k−(k−1)2^(k−1) recovers every listed bin.  
**Artifacts:** REVIEW.tsv:69, FOUR/RESULTS_INDEX.md:877 REPORT.md §FOUR-147, spectrum.md, spectrum.py, spectrum.log. No new control_outcome returned.  
**Priority:** high

**R2-TWO-070 | FOUR-148 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Polynomial compression of all information histories DRX-000120 FOUR-136,141. For each b, histories (p₁,…,p_b) over T have exact density distribution computable in polynomial bit time with ≤1+(b+v₂b!)(b−1+b(b−1)/2) residue classes. Normalize by B_t and subdivide by reduced polynomial root multiplicities. — Dividing by B_t and multiplying C_t gives diagonal products and leading coefficient one for Q. After bit split a root of multiplicity m limits child reduced degree to m. Total active degree ≤(b−1)+b(b−1)/2 over L<2b levels, yielding cubic leaves.  
**Artifacts:** REVIEW.tsv:70, FOUR/RESULTS_INDEX.md:883 REPORT.md §FOUR-148, atlas.md, atlas.py. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-071 | FOUR-154 context**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Full attainability for even budgets DRX-000120 FOUR-150–153. Are any bit counts absent for even b>1048575? Only O(log B) possible exceptions through B by FOUR-152. — reach.md §152 positive numerator requires Ω(Y) bits against O(l log(2b/l)), forcing spacing Ω(Y), hence logarithmically many potential exceptions. Survey through 2^20−1 leaves larger even allowances open.  
**Artifacts:** REVIEW.tsv:71, FOUR/RESULTS_INDEX.md:919 REPORT.md §FOUR-154, reach.md. No new control_outcome returned.  
**Priority:** high

**R2-TWO-072 | FOUR-155 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Information loss coupled to carries DRX-000120 FOUR-136,141,149. F=b−p_b, Z=v₂ binom(T−1,b). Mean absolute difference O(2^−v₂b). Mean F lies between popcount(b)−ε_b and popcount(b)−1/h with explicit ε_b in carries.md. — Diagonal loss U costs ≤2^−v₂b Σj²2^−j. Gcd correction split at h costs ≤2/h+(h+2)2^−h. Use |F−Z|=2max(Z−F,0)+F−Z, and 149 mean bound.  
**Artifacts:** REVIEW.tsv:72, FOUR/RESULTS_INDEX.md:925 REPORT.md §FOUR-155, carries.md, outbox.jsonl. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-073 | FOUR-156 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Fixed odd part limit DRX-000120 FOUR-155. For b=2^k m fixed m, F converges in total variation at O(2^−k) to the carry count for adding m to random bits. Extended by FOUR-159. — Zero low k bits and no incoming carry force k deterministic zeros. Remaining carry count has m law. Integer mismatch probability ≤mean absolute difference, bounding total variation. For m=1 tail halves.  
**Artifacts:** REVIEW.tsv:73, FOUR/RESULTS_INDEX.md:931 REPORT.md §FOUR-156, carries.md. No new control_outcome returned.  
**Priority:** high

**R2-TWO-074 | FOUR-157 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Gaussian limit for many runs DRX-000120 FOUR-155. R one-runs, R≤σ²=Var Z≤4R. If R→∞ then (F−popcount(b))/σ tends to standard normal by active-step martingale. Otherwise bounded R gives tight centered laws. — Summing 2Cnext−C−bit telescopes to centered Z. Covariance halves per lag giving Var A≤3ΣVar C=Var Z. Chebyshev controls stop at twice mean activity. Bounded stopped cosine reciprocal tends in mean to exp(u²/2). Uniform L1 transfer suffices.  
**Artifacts:** REVIEW.tsv:74, FOUR/RESULTS_INDEX.md:937 REPORT.md §FOUR-157, carries.md, outbox.jsonl. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-075 | FOUR-158 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Local correction by the volume ratio DRX-000120 FOUR-155. F=v₂W with probability 1−O(1/b). Y=v₂(W/binom(T−1,b)) has E|Y|≤2, determined up to error probability O(1/k) by k low bits of T,b. — Negative ratio valuation controlled by extended U, positive mean by monic bound. With gcd loss zero and W valuation below b/4, t=b attains minimum. At s=floor(k/8) two denominators cost ≤2s precision, leaving ≥s. Markov costs O(1/s).  
**Artifacts:** REVIEW.tsv:75, FOUR/RESULTS_INDEX.md:943 REPORT.md §FOUR-158, limits.md. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-076 | ONE-213 context**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Finite nonuniform row inverse 120/ONE-199,211. Determine exact minimum rows at given curvature with arbitrary base lives. Resolved by ONE-214–216. — fullfactor.md §211 allows nine slack rows by counting added lines separately. minimum.md §§214–216 remove this slack through strict initial descent and ordered crossings.  
**Artifacts:** REVIEW.tsv:76, ONE/RESULTS_INDEX.md:1273 REPORT.md §ONE-213. fullfactor.md §211. No new control_outcome returned.  
**Priority:** medium

**R2-TWO-077 | ONE-214 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact inverse and common-tail family 120/ONE-199,207–213,215–216. For n≥9 all curvature m possible iff W+g≤n+1. Exact M(n) counts these vectors. All share 14nR−1 eventual prices. Resolves 213. — Nonzero vectors cost W+g−1 rows from 215 and attain this by 216. Second differences recover m independently of eventual line. Common tail fixes the affine terms so each vector gives exactly one bill per fixed tail.  
**Artifacts:** REVIEW.tsv:77, ONE/RESULTS_INDEX.md:1279 REPORT.md §ONE-214. minimum.md §214. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-078 | ONE-215 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Sharp transition count 120/ONE-208,210,211. Initial p₃<card(A₁) on line change. All strict excess beyond R=1 uses unreserved lines. Thus n≥W+g−1 at n≥9. — At initial switch 3k′≤Q′≤3u/2 gives k′<u for u>0. With u=0 signed sets agree via 210. At R≥3 a slope loss of one absorbs intercept ≤3. One terminal switch yields g≤|A1|+1 and n≥W+g−1.  
**Artifacts:** REVIEW.tsv:78, ONE/RESULTS_INDEX.md:1285 REPORT.md §ONE-215. minimum.md §215. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-079 | ONE-216 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Replace final hub by triple 120/ONE-170,172,199. Last group K odd-mass cliques with total table mass 28n−m and top triple 14n supplies threshold mR. Across all dimensions only one index-one part has smaller minimum six. — Mass 28n−m and top triple 14n give doubled slope m. Earlier positive deficits imply K>mR, so max(mR,K+D)=mR+(K−mR)+ plus D where parentheses denote positive part. At six rows (2,1,1,1,1,1) gives max(R,3) on odds. 171 excludes smaller cases.  
**Artifacts:** REVIEW.tsv:79, ONE/RESULTS_INDEX.md:1291 REPORT.md §ONE-216. minimum.md §216. No new control_outcome returned.  
**Priority:** highest

**R2-TWO-080 | ONE-217 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Enumerating exact inverse 120/ONE-216. 1112 vectors W≤121 checked at three sizes. M(100)=432 with zero. — Reviewed sorted recursion and replayed optimal.py locally. optimal.log matches 1112 nonempty, 432 including zero at 100. Grouping consumes h,h+1 together, incrementing g once. First weight nine fits n=9.  
**Artifacts:** REVIEW.tsv:80, ONE/RESULTS_INDEX.md:1297 REPORT.md §ONE-217. optimal.py, optimal.log, minimum.md §217, compress.py. No new control_outcome returned.  
**Priority:** high

