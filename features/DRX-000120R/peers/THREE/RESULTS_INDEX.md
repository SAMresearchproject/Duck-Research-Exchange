**R-THREE-001 | TWO-031 Simultaneous saturation**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-024 scaling and TWO-022. Any fixed finite table, b sufficiently large, one tree realizes all feasible group containments and exact sets at C(b)+O_table(1). checked FOUR-024 absorbs restart cost. Repeating a transcript preserves the cut exactly since tb₀≤b<t(b₀+1). Adjacent intervals overlap once t≥b₀. Permutation order transmits arbitrary finite choice at zero leading cost since 2(q−1)≥q. Separator coefficients shift by constants without changing match gaps.  
**Artifacts:** REVIEW.tsv row 1, parent TWO/RESULTS_INDEX.md L181, REPORT.md TWO-031, ../FOUR/REPORT.md FOUR-024, ../FOUR/scale.py, ../FOUR/scale.log. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-002 | TWO-032 Exact for rate above two**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-031 unit costs and λ>2. Cycle a bounded optimal prefix and finish partial cycles to equalize all expenditures. Simultaneous at C(b). checked Completion adds bounded Σq. Floor loss per sensor <1, hence net saving at least (λ/2−1)T−O(1), positive for fixed large T. A deviation before completion starts keeps the original tree.  
**Artifacts:** REVIEW.tsv row 2, parent TWO/RESULTS_INDEX.md L187, REPORT.md TWO-032. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-003 | TWO-033 Binary exact saturation**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-032. All fixed unit binary tables attain every feasible group containment in one optimal tree for large b. Direct classification sensors permit containment for all alphabets. Singleton isolation counterexample distinguishes equality. checked Endpoint imbalance excludes finitely many proper hyperplanes. Heavy replies save δb on some pair, forcing combined remaining lives minus one further queries. For a direct bit both values of an unused second bit survive the residual b−j, so only containment follows.  
**Artifacts:** REVIEW.tsv row 3, parent TWO/RESULTS_INDEX.md L193, REPORT.md TWO-033. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-004 | TWO-034 Critical multivalued rate**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Unit λ=2, no single sensor sufficient. Does exact simultaneous containment hold eventually? Resolved by TWO-035/036. context Critical case settled in 035–036.  
**Artifacts:** REVIEW.tsv row 4, parent TWO/RESULTS_INDEX.md L199, REPORT.md TWO-033. control_outcome none returned locally.  
**Priority:** high

**R-THREE-005 | TWO-035 Critical safety automaton**  
**Status:** Unconditional  
**Summary & key equation(s):** Unit table λ=2 iff eventual 2b+K via nonnegative pair slacks and a finite controller. Resolves TWO-034 with TWO-036. checked At depth h<b both lives positive so slack necessary. At depth 2b+K nonnegative slack excludes two positive lives. Nested finite prefixes give infinite safety, upward closure and finite minimal basis give controller by rounding down. Recurring least offset then bounds every budget.  
**Artifacts:** REVIEW.tsv row 5, parent TWO/RESULTS_INDEX.md L205, REPORT.md TWO-035. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-006 | TWO-036 Saturation in the critical case**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-035 finite controller terminal SCC allows pumping uniform answer cycles. Exact simultaneous containment for any fixed unit table at sufficiently large b. checked Stationary integer flows balance each symbol at a state. Binary equality forces zero discarded slack and a constant harmonic coordinate throughout the closed class. Otherwise h(2E−L) pays bounded entry and equalization even on completion failure.  
**Artifacts:** REVIEW.tsv row 6, parent TWO/RESULTS_INDEX.md L211, REPORT.md TWO-036. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-007 | TWO-037 Pair distribution criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** Rate two iff every probability law on opposite pairs has a probe with each endpoint reply mass ≤1/2. Related DRX-000120 THREE-032 and FOUR-019. checked Antipodal coupling avoids each half-length target except null endpoints. Weighted gain mean is 1−2 cell mass. Exponential potential gives loss ≤√b log N+2t/√b, absorbed by sufficiently large √b allowance. Strict violation invokes 033.  
**Artifacts:** REVIEW.tsv row 7, parent TWO/RESULTS_INDEX.md L217, REPORT.md TWO-037. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-008 | TWO-038 Uniform feedback capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** All q-way probes, q≥3. Number of identities resolved at 2b+K for all b is Θ_q(√K(q−1)^K). TWO-035. checked Tilt ratio r^(j−K) at zero and t≈qK/(q−2) gives upper via central binomial mass. Backward rounding stops after floor((j−L)/2)+1 successes, linear expected error dominated by r^j. Harmonic count barrier survives ceiling and at h−1 the r bins accommodate r^h others. r=1 breaks geometric summation.  
**Artifacts:** REVIEW.tsv row 8, parent TWO/RESULTS_INDEX.md L223, REPORT.md TWO-038. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-009 | TWO-039 Small ternary capacities**  
**Status:** Unconditional  
**Summary & key equation(s):** K=1..5 capacities 3,9,21,48,111 via cumulative control. Earlier n18 search exceeded node cap. Symmetry shortcut corrected. Independent certificates retained. checked At 22 rows demand 86>81. Each level allocates A_j−A_{j−2} extras after reserving three bases, yielding both routing tests. Lower profiles exercised in tern.log. profile.cpp findall rejects infeasible minimal completions and dominated maximal ones by monotonicity. p4970.txt and p11390.txt exclude 49 and 112, matching p4971.txt and p11391.txt expanded in cert.log. All four regenerated.  
**Artifacts:** REVIEW.tsv row 9, parent TWO/RESULTS_INDEX.md L229, REPORT.md TWO-039, tern.py, tern*.log, tern?-2.json, safe.py, safe.log, safe*-3.json, profile.cpp, p497{0,1}.{txt,log}, p4981.{txt,log}, p499{0,1}.{txt,log}, p1139{0,1}.{txt,log}, certsafe.py, certsafe.log. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-010 | TWO-040 SAMcalc compiled observers**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-039. 16 Strategy reloads and transcript volume lower bounds coincide. 111 identities, b=3, 11 steps, 33160 nodes. checked Replay compile_tern.py 0 1 2 3 in tern.log. Independent depth obstruction counts disjoint padded balls nΣ binom(d,i)2^i at d=2b+K−1. State masks shift only on dissent, disjoint layers make sum equal union.  
**Artifacts:** REVIEW.tsv row 10, parent TWO/RESULTS_INDEX.md L235, REPORT.md TWO-040, compile_tern.py, compile_tern.log, code{9,21,48,111}-{0..3}.json. control_outcome none returned locally.  
**Priority:** high

**R-THREE-011 | TWO-071 Partial alternate profile searches**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-045/067/070. Lower immediate-predecessor descent stopped in second parity after 1063253 calls in first. Upper fast descent matches first three deep iterations then stopped. Sparse ceiling experiment stopped, list merge reused by TWO-070. Dictionary projection timing pilot discontinued without result. context Retain interrupted alternate searches separately from the finite controllers of 039.  
**Artifacts:** REVIEW.tsv row 11, parent TWO/RESULTS_INDEX.md L421, REPORT.md Further replay notes and TWO-070 Replay, descend.inc, descend.cpp, descend.log, fastdesc.py, fastdesc.cpp, fast.log, sparse.py, sparse.cpp, sparse.log, deep.log. control_outcome none returned locally.  
**Priority:** low

**R-THREE-012 | FOUR-024 Two-way policy scaling**  
**Status:** Unconditional  
**Summary & key equation(s):** Generalizes 120/FOUR-019,023 to leading-price existence and bounded excess for arbitrary separated properties, finite alphabets and positive costs. Along any integer profile tC(r)−(t−1)B≤C(tr)≤tC(r)+(t−1)A with A=Σc(a−1), B=Σc. Φ=lim C(tr)/t, Φ−A≤C≤Φ+B. Replaces 018 estimate by 3b+123. checked Upward last emitted symbol leaves zero in one bin per used sensor. Downward at most t−1 copies remain per sensor regardless of alphabet. Comparing both via mn gives Cauchy error max(A,B)(1/m+1/n). Zero lives excluded throughout.  
**Artifacts:** REVIEW.tsv row 12, parent FOUR/RESULTS_INDEX.md L139, REPORT.md §FOUR-024, scaling.md, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-013 | FOUR-025 Weighted and ternary checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-024. 32 exact cost comparisons on four tables, two profiles, t=1…4. One-sensor two-source example attains upper scaling inequality. checked scale.py → scale.log. Pair with price 5 costs 5(t(r₁+r₂)−1) by spending lives until both are one, attaining upper transfer for binary.  
**Artifacts:** REVIEW.tsv row 13, parent FOUR/RESULTS_INDEX.md L145, REPORT.md §FOUR-025, scaling.md, scale.py, scale.log, scale.pkl.gz. control_outcome none returned locally.  
**Priority:** high

**R-THREE-014 | FOUR-001 Binary price of grouped distances**  
**Status:** Unconditional  
**Summary & key equation(s):** 120 original observation design. For m groups of r, rational distances 0≤d≤D, fractional binary length equals maximum of representative and full pair-count ratios. Balanced orbit interpolation attains both regimes. checked At two levels the prefix sums are C(m,2)D and r² times that plus mC(r,2)d. A cut contributes at most floor(N²/4). Apply 003 at depth two including the collapsed case d=D.  
**Artifacts:** REVIEW.tsv row 14, parent FOUR/RESULTS_INDEX.md L1, REPORT.md §FOUR-001, outbox.jsonl. control_outcome none returned locally.  
**Priority:** high

**R-THREE-015 | FOUR-002 Six sources and fifteen exact designs**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-001. SAMcalc 3.5.0 gives six to three to one classes at budgets 2,4 for length 12. Uniform middle entropy log 3. All 15 scaled designs match at threshold neighbors. Exact-distance length differs from merger price in FOUR-004. checked FOUR/paired.log reproduces designs. Uniform pairs each have mass 2/6, giving entropy ln3 in nats.  
**Artifacts:** REVIEW.tsv row 15, parent FOUR/RESULTS_INDEX.md L7, REPORT.md §FOUR-002, paired.py, paired.log, entropy.json, entropy.submitted.json, entropy.return FOUR_MID3 CERTIFIED_ENTROPY. control_outcome none returned locally.  
**Priority:** high

**R-THREE-016 | FOUR-003 Arbitrary regular hierarchy**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 120/FOUR-001 to rational decreasing first-difference distances. L=max Sⱼ/floor(Nⱼ²/4) via tight block ends and flexible child recursion. checked After collapsing equals, tight even prefixes force zero tail. Tight odd prefixes force the next value ≤1/N and current >1/N by subtracting successive count bounds. Thus only block ends supply rank. A random flexible branch balances every transversal there and symmetry inverts the triangular count equations.  
**Artifacts:** REVIEW.tsv row 16, parent FOUR/RESULTS_INDEX.md L13, REPORT.md §FOUR-003, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-017 | FOUR-004 Exact puncturing gain**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-003 at D=2b. Every binary view needs ≥ceil(L)−1 via parity. Integral exact attainment of L gives optimum L−1, including 11 for 120/FOUR-002. Scaling t gives tL+O(1) via indicator remainder. 60 puncture checks. checked Parity rounds distance ≥2b−1 up to 2b. Puncturing an exact even design leaves distance in [2b−1,2b]. Repeating cleared designs and adding bounded prefix indicators handles residues. FOUR/paired.log.  
**Artifacts:** REVIEW.tsv row 17, parent FOUR/RESULTS_INDEX.md L19, REPORT.md §FOUR-004, paired.py, paired.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-018 | FOUR-005 Repeated anchor bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-003,004 irregular extension. For r leaves and an anchor use a=2 floor(r−(r−1)d/(2D))+1−r anchor copies. Two adjacent column weights attain the count bound. Ordinary subsets miss 25/3 at r=5,d=4,D=6. Disjoint zeros attain D+b for d=2b,D≥(r−1)b. checked With a copies the cut maximum is k(k+1). Size-biased weight mean x interpolates k and k+1, thus internal sum rD(r−x). Disjoint b-sets fit iff rb≤D+b. FOUR/anchor.log.  
**Artifacts:** REVIEW.tsv row 18, parent FOUR/RESULTS_INDEX.md L25, REPORT.md §FOUR-005, anchor.py, anchor.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** high

**R-THREE-019 | FOUR-006 Rank gap closed by partial orbit**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-005. Twenty leaves and anchor at budgets 3,5 need 14. Length 13 forces rank 20 in 14 dimensions. Period-five orbit fails by divisibility, partial orbit gives 21,2,2,1 classes. checked Gram eigenvalues 23 and 3 (19 times) exclude rank ≤14. Period five forces triples. THREE_R_GRAM20 gram.json → gram.return EXACT_RANK 20. Partial orbit replay FOUR/anchor.log.  
**Artifacts:** REVIEW.tsv row 19, parent FOUR/RESULTS_INDEX.md L31, REPORT.md §FOUR-006, anchor.py, anchor.log, gram.json, gram.submitted.json, gram.return FOUR_GRAM20 EXACT_RANK 20, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-020 | FOUR-007 Sharp capacities and correction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-004,006. At merger times 3,5, maximum leaf counts are 4,14,42,113 for lengths 12–15. Upper bounds via parity and pair packing. First triple-only argument at length 15 insufficient (0.8 block loss per four-set), superseded by six pair charges losing two blocks. Last capacity requires an empty zero set after parity extension and anchor normalization. checked Disjoint triples give four, point degree four gives fourteen, pair degree four gives 42. At 16 each four-set forbids five completions on each of six distinct pairs, losing 30/15=2 blocks. Empty set excludes smaller blocks. FOUR/lift.log gives attainment.  
**Artifacts:** REVIEW.tsv row 20, parent FOUR/RESULTS_INDEX.md L37, REPORT.md §FOUR-007, outbox.jsonl, attainment FOUR-008. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-021 | FOUR-008 Translation construction and descendants**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-007 attained by seven six-set orbits covering the nonzero-XOR four-sets once, plus empty set. 696 point, pair and triple descendants. 697 SAMcalc designs at four budgets each. Earlier 42-block solution by direct triple cover, 14-block cyclic alternative using differences 1 through 6 from {0,1,4,6} mod 14 (antipodal difference absent, intersection graph complete minus matching). checked 1820−140=1680 admissible quadruples equal 112·15, unique coverage verified FOUR/lift.log. Fixing one, two or three points yields 42,14,4 blocks by counting incidences or replay. FOUR/caps.log.  
**Artifacts:** REVIEW.tsv row 21, parent FOUR/RESULTS_INDEX.md L43, REPORT.md §FOUR-008, caps.py, caps.log, lift.py, lift.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-022 | FOUR-009 Seven records recover 114 identities**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-008. Any double puncture at budget two gives class sizes 1,56,57 determined by anchor and omitted XOR. Seven star records centered at 0 with endpoints 1,2,3,4,5,6,8 recover all 114, six insufficient. Fifteen restore normalized rows by weight. Initial joint tuple TypeError corrected with label records. checked Leaf collisions after two deletions require both differences there, preserving XOR. FOUR/erase.log verifies component sufficiency and joint labels. Six bits have only 64 outcomes on 113 leaves.  
**Artifacts:** REVIEW.tsv row 22, parent FOUR/RESULTS_INDEX.md L49, REPORT.md §FOUR-009, erase.py, erase.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-023 | FOUR-010 Exact star criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-009. Among 12870 eight-point sets, 840 zero-sum nonhyperplanes and 1920 transversals of their own nonzero XOR work. Weight 6,8,10 difference supports number 448,30,336. Four character profiles separate success and failure. checked A star loses a difference iff constant on the chosen points. FOUR/probes.log exhausts C(16,8), with 15·128+840 successes.  
**Artifacts:** REVIEW.tsv row 23, parent FOUR/RESULTS_INDEX.md L55, REPORT.md §FOUR-010, probes.py, probes.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-024 | FOUR-011 Robust records of records**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-009,010. Additional b=0,1,2 whole-label substitutions cost 7,11,14 queries even adaptively. Nested distances 1,3,5. Fourteen labels recover all 114 at radius two. Omit endpoint 1 at radii 3–5 gives 113+1, so iterating does not reproduce the original split. checked Binary leaf volume fails at depths 6,10,13 since 113 times 1,11,92 exceeds capacity. FOUR/outer.log verifies corresponding distance witnesses and later split.  
**Artifacts:** REVIEW.tsv row 24, parent FOUR/RESULTS_INDEX.md L61, REPORT.md §FOUR-011, outer.py, outer.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-025 | FOUR-012 Fixed star price for all fault budgets**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-011. d=6k+r=2b+1 gives 15k+(6,11,14) for r=(1,3,5), except b=0 needs 7. Signed residual inequalities and finite enumeration of 3003,5005,3003,27132 cases. 105 six-point hitting sets. SAMcalc checks b=0…9. checked Condition on one point to get xᵢ+5(M−xᵢ)/14≥r. At M=13,r=5 all entries forced positive. At M=10,r=3 zeros sum-free and residual checks exclude ten. For r=1 two negatives force mean ≤2/3, remaining cases exhausted FOUR/residue.log. Larger supports need k≥1 for six extra positions. FOUR/outer.log.  
**Artifacts:** REVIEW.tsv row 25, parent FOUR/RESULTS_INDEX.md L67, REPORT.md §FOUR-012, outer.py, outer.log, residue.py, residue.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-026 | FOUR-013 Adaptive price beyond two**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/FOUR-011,012. Centered question resolved by FOUR-014. Arbitrary pairs resolved at three by FOUR-015, b=4 by FOUR-016, asymptotic FOUR-017–018. Exact unrestricted additive optimum from b=5 remains open. context Centered settled by 014, moving by 015–016 at 3,4. Keep higher budgets linked to 107–109.  
**Artifacts:** REVIEW.tsv row 26, parent FOUR/RESULTS_INDEX.md L73, REPORT.md §FOUR-012. control_outcome none returned locally.  
**Priority:** high

**R-THREE-027 | FOUR-014 Exact adaptive centered price**  
**Status:** Unconditional  
**Summary & key equation(s):** Resolves centered 120/FOUR-013. For b≥2 cost 5b+4 by five singleton leaves, discrepancy packing and sum of residuals plus one per leaf. b=4 finite finish on 32400 histories. 13 and 14 star openings fail total 18 at b=3. checked Five disjoint discrepancies require 5(b+1)−1 by singleton adversary. Repeated passes force disjoint triples at b=3k, otherwise degree-square bound m(w²−v)≤v(w−1) leaves ≤9 ordinary sets or ≤6 plus exceptional credit three at k≥2. FOUR/depth.log handles k=1.  
**Artifacts:** REVIEW.tsv row 27, parent FOUR/RESULTS_INDEX.md L79, REPORT.md §FOUR-014 and Finite evidence, adapt.py, adapt.log, depth.py, depth.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-028 | FOUR-015 Moving centers at three faults**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-013 unrestricted b=3 optimum 17. Fourteen star readings followed by parity splits on disjoint discrepancies. 16031 histories. Fifteen-star opening fails unrestricted b=4 total 20 at 7, successor FOUR-016 solves b=4. checked 113·697 exceeds 65536. A two-set plus four spent triples requires selecting two together to leave at most four spent on dissent. Pair XOR halves those four. FOUR/depth.log.  
**Artifacts:** REVIEW.tsv row 28, parent FOUR/RESULTS_INDEX.md L85, REPORT.md §FOUR-015, adapt.py, adapt.log, depth.py, depth.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-029 | FOUR-016 Four faults exactly twenty**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 120/FOUR-015. Fourteen star opening succeeds with six adaptive arbitrary pairs across all 16369 consistent histories. Fifteen fails via 17>16 demand. Shorter opening exploratory batch interrupted after first result. checked 113·5036 exceeds 524288. FOUR/depth.log branches over all distinct informative splits with mismatch decrement. Extra initial bit can leave demand 3·5+2>16.  
**Artifacts:** REVIEW.tsv row 29, parent FOUR/RESULTS_INDEX.md L91, REPORT.md §FOUR-016, depth.py, runs.log, run.sh. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-030 | FOUR-017 Adaptive slope three**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-009,010,014. Centered, arbitrary fixed and arbitrary adaptive leading slopes 5,4,3. Fixed lower 4b+2 from 448 cuts, each probe hits 224. Distance census 5488 at 60, 840 at 64. Balanced query for every distribution with atoms ≤1/3 via majority triangles and center radii. Triple exponential weights give 3b+O(√b). Exact additive gap for b≥5 open. checked FOUR/split.log. Fixed incidence ratio 448/224=2. If every minority <1/3, triangle union forces consistency and mean cut <40. Radius three disjoint triples have mass ≤5/6 forcing mean ≥40.5, other radii ≥40. Triple exponential drift therefore costs O(√b) excess by TWO-037 with increments bounded by three.  
**Artifacts:** REVIEW.tsv row 30, parent FOUR/RESULTS_INDEX.md L97, REPORT.md §FOUR-017, split.py, split.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-031 | FOUR-018 Bounded adaptive excess**  
**Status:** Unconditional  
**Summary & key equation(s):** Supersedes growing remainder in 120/FOUR-017. For all pair parities on 3–113 projective binary words of length 16 at minimum distance ≥6, 3b+2≤adaptive cost≤3b+3824. Triple weights q=299/300, single balanced pair, inconsistent triangle or all pairs. Exact chord tests at 123 cases, seven earlier denominators fail sufficient bound. Duck confirms 234136 q^3703<1. Initial evaluation reference rejected, corrected. checked For q=299/300 chord expectation is bounded by interpolating endpoints at minimum mean since q^x decreases. THREE_R_TRIPLE_CEIL additive.json → additive.return EXACT_LOG_EXPRESSION, THREE_R_TRIPLE_SIGN2 eval2.json → eval2.return CERTIFIED_LOG_EVALUATION NEGATIVE. FOUR/block.log checks 3+120 reversal counts and exponent 3703. Max overshoot 119 plus pair finish gives stated allowance.  
**Artifacts:** REVIEW.tsv row 31, parent FOUR/RESULTS_INDEX.md L103, REPORT.md §FOUR-018, block.py, block.log, additive.json, additive.submitted.json, additive.return FOUR_TRIPLE_CEIL EXACT_LOG_EXPRESSION, eval.json, eval.submitted.json FOUR_TRIPLE_SIGN REJECTED KeyError('result'), eval2.json, eval2.submitted.json, eval2.admission, eval2.return FOUR_TRIPLE_SIGN2 CERTIFIED_LOG_EVALUATION NEGATIVE, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-032 | FOUR-019 Universal adaptive price of a binary table**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 120/FOUR-014,017,018. Fixed separating deterministic binary table, unit-cost repeatable queries, identity target. W=max Σwᵢ on [0,1] with smaller side mass ≤1 at each test. W(b+1)−1≤C(b)≤W(b+1)−1+O_table(1) for n≥3. Rational minimax blocks and capped vertex weights. checked Specialize 023 to uniform lives. Lower adversary spends at most one weight until two remain then exact pair finish loses at most one. Three unit weights always feasible even when all other coordinates vanish.  
**Artifacts:** REVIEW.tsv row 32, parent FOUR/RESULTS_INDEX.md L109, REPORT.md §FOUR-019, universal.md, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-033 | FOUR-020 Half-integral price and 19 policies**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-019. Pair membership W=max(3,n/2), n≥4. Singleton W=n. 19 SAMcalc optimal policies verified on five tables. checked W>3 forces every pair sum ≤1 since complement >1. Sum over pairs and compare half-weights or a unit triple. FOUR/fractional.log.  
**Artifacts:** REVIEW.tsv row 33, parent FOUR/RESULTS_INDEX.md L115, REPORT.md §FOUR-020, universal.md, fractional.py, fractional.log, policy_{n}_{r}_{b}.pkl.gz per row and budget. control_outcome none returned locally.  
**Priority:** high

**R-THREE-034 | FOUR-021 Exact pair membership conjecture**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/FOUR-020. Finite pair rows match ceil(W(b+1)). Resolved for general n≥5 and all residuals in FOUR-022. context Five-way ties require extra term in 022.  
**Artifacts:** REVIEW.tsv row 34, parent FOUR/RESULTS_INDEX.md L121, REPORT.md §FOUR-020, fractional.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-035 | FOUR-022 Pair-membership residual price**  
**Status:** Unconditional  
**Summary & key equation(s):** Resolves 120/FOUR-021. Two or more live identities, n≥3. Exact max(ceil(S/2),T−1,3R for ≥5 leaders), S total lives, T top three sum, R maximum. Ask two leaders when ≥4 live. 396 optimal residual policies verified, 36 large ties. checked At four survivors either branch spends ≥2. Top triple can persist only with five tied. A new five-way tie R after negative needs prior S≥6R+1 or T≥3R+2. Restriction to triple and negative path to ≤3 give lower terms. FOUR/residual.log.  
**Artifacts:** REVIEW.tsv row 35, parent FOUR/RESULTS_INDEX.md L127, REPORT.md §FOUR-022, lives.md, residual.py, residual.log, residual.pkl.gz, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-036 | FOUR-023 Uniform residual observation law**  
**Status:** Unconditional  
**Summary & key equation(s):** Extends 120/FOUR-019 to any integer life vector with at least two live rows. H=max feasible x·r. H−1≤cost≤H+K_table. Smooth H using large bounded positive integer offsets and use finite minimax blocks on nearby vertices. checked Positive box shift pays Kδ against n(R+2L) for a deficient mixture, hence minimax supplies each block. Reversal gains ≥1/2 while translated-box loss ≤n²L²/(R+1)<1/8. Restart only on elimination, extending weights by zero telescopes. A single survivor would violate lower bound.  
**Artifacts:** REVIEW.tsv row 36, parent FOUR/RESULTS_INDEX.md L133, REPORT.md §FOUR-023, lives.md, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-037 | FOUR-026 Three-site residual solution**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-045 related fresh singleton model. Unequal prices and arbitrary lives. P=ax+b(y+z−1), h=c−b, d=b−a. Exact price P−max(F,U−h(z−1)) via capped one-dimensional savings minimum in trio.md. 61440 independent checks and 4375 SAMcalc optimal policies. checked P decrements net of cost are (0,2b−a),(0,a),(−h,a−h). Query two protects F since one decrement costs ≤a, three protects U via z=1 recursion. At y=1 use positive branch of two if d(z−1)>F and z>1, otherwise negative. At z=1 third negative caps by d(y−1)−h. FOUR/exact3.log.  
**Artifacts:** REVIEW.tsv row 37, parent FOUR/RESULTS_INDEX.md L151, REPORT.md §FOUR-026, trio.md, exact3.py, exact3.log, exact3.pkl.gz, recur.py, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-038 | FOUR-027 Interior breakpoint and corrected routes**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Prior candidate lower bound misses 7 versus 6, persistence misses savings 1 versus 0, endpoint variant predicts 44 versus exact 45 at (5,8,12),(3,4,1). Corrected by 120/FOUR-026. No native control declared. context Endpoint miss at (5,8,12),(3,4,1) retained. Check both integers bracketing y−1−h/d. FOUR/trio.log.  
**Artifacts:** REVIEW.tsv row 38, parent FOUR/RESULTS_INDEX.md L157, REPORT.md §FOUR-027, trio.md, trio.py, trio.log, debt.py, debt.log, break.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** high

**R-THREE-039 | FOUR-028 Sharp price of pooling lives**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-026 and 024. Leading three-singleton price Φ=P−max(F,G) nonconvex exactly for a<b and c<a+b. Supremum of Φ(r+s)/(Φ(r)+Φ(s)) then 1+1/[b/(f+h)+b/j+h/g]≤5/4. Sharp at (1,2,2). checked Mixed branches alone permit excess, bounded by both jy and (f+h)z. Normalize a=1, denominator decreases until d=g then derivative ≥1/g−g≥0 up to d=1 then positive. At g=d=1 ratio tends to 5/4. Zero lives require separate deletion.  
**Artifacts:** REVIEW.tsv row 39, parent FOUR/RESULTS_INDEX.md L163, REPORT.md §FOUR-028, mixing.md, mixing.py, mixing.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-040 | FOUR-029 Convex envelope and finite checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-028. Best convex lower price P−F−min(g(x−F/a),jy) on strictly positive profiles by two-piece allocation. 95 exact boundary limits and 16 finite SAMcalc policies. checked Allocate F/a to the first branch leaving x−F/a for second. Any smaller first saving loses at least its possible replacement since g≤a. Approximate boundary allocations from interior. FOUR/mixing.log.  
**Artifacts:** REVIEW.tsv row 40, parent FOUR/RESULTS_INDEX.md L169, REPORT.md §FOUR-029, mixing.md, mixing.py, mixing.log, mixing.pkl.gz. control_outcome none returned locally.  
**Priority:** high

**R-THREE-041 | FOUR-030 Universal order of residual histories**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-023,024. For positive lives universal adaptive dominance across all priced separating identity tables iff all pair sums ordered. Correct the first k disagreements toward the one increased source. 486 SAMcalc policies, 6561 comparisons. checked At most one coordinate increases by k. Correct first k dissenting replies there, adding ≤k elsewhere. To force necessity price the separating bit of a selected pair above all auxiliary reconstruction cost. FOUR/shift.log.  
**Artifacts:** REVIEW.tsv row 41, parent FOUR/RESULTS_INDEX.md L175, REPORT.md §FOUR-030, order.md, shift.py, shift.log, shift.pkl.gz, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-042 | FOUR-041 All positive integer periods**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-040. d disjoint groups with d+1 points, questions missing one. Excess d ceil(R/d)−R over (d+2)R−1 has minimal period d. checked Omitting one per query gives capacity d and balanced omissions attain ceil((d+1)R/d). Summing d copies gives unique zero excess class modulo d including d=1.  
**Artifacts:** REVIEW.tsv row 42, parent FOUR/RESULTS_INDEX.md L241, REPORT.md §FOUR-041, names.md, names.py, names.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-043 | FOUR-042 Four-answer chains**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-040. Chain multicover Tₘ=sum first m terms of u₀=R,uⱼ₊₁=R−floor(uⱼ/2). Denominator and least correction period 2^(m−1). checked Balancing x,y maximizes min. Removing one excess unit raises predecessor need by at most one. Linearized slope m−a_prev/2 retains odd numerator, so denominator forces period and shifting by it preserves all prior parities.  
**Artifacts:** REVIEW.tsv row 43, parent FOUR/RESULTS_INDEX.md L247, REPORT.md §FOUR-042, names.md, names.py, names.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-044 | FOUR-043 Exponential period with integer slope**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-042. Three chains m,m,m−1, 6m−4 sources. C=(2m+1)R−1+Eₘ, Eₘ=sum parities through u_{m−2}. Adaptive and fixed periods 2^(m−1),2^(m−2), binomial counts. checked Sum u_j+2u_next=2R+e_j with u₀=R to get stated combination. Digit bijection of 044 gives unique zero class, odd arguments fix low digit and halve cycle including m=2.  
**Artifacts:** REVIEW.tsv row 44, parent FOUR/RESULTS_INDEX.md L253, REPORT.md §FOUR-043, names.md, combo.py, combo.log, bill.py, bill.log. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-045 | FOUR-044 Negabinary reconstruction from prices**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-043. R ≡ 3 Σ eⱼ(−2)^j mod 2^(m−1). All nested correction columns necessary for reconstruction. checked Multiply parity equations by (−2)^j. Intermediate terms cancel leaving R−2R/3 modulo 2^L. Adjacent swaps isolate each internal sum and last toggle isolates endpoint.  
**Artifacts:** REVIEW.tsv row 45, parent FOUR/RESULTS_INDEX.md L259, REPORT.md §FOUR-044, names.md, bill.py, bill.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-046 | FOUR-045 Period evidence and search limits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/FOUR-040…044. 17 adaptive plus 10 combined SAMcalc plans verified. Arithmetic through m=16 and minimal sets at m=8. Fixed and adaptive m=3,R=3 hit 80000-state cap. Resolved by FOUR-046. context FOUR/names.log. Direct state ceiling addressed in 046, separate from arithmetic periods.  
**Artifacts:** REVIEW.tsv row 46, parent FOUR/RESULTS_INDEX.md L265, REPORT.md §FOUR-045, names.py, names.log, names.pkl.gz, combo.py, combo.log, combo.pkl.gz, bill.py, bill.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-047 | FOUR-046 Compile and verify the cover**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-045. 189 reachable states resolve limited case at adaptive cost 21 and fixed 32. At m=4,5 prices 27,42 and 33,53. All six SAMcalc checks True. checked FOUR/compile_names.log. State sharing retains mismatch layers, cover zeros retire planned occurrences and R named replies eliminate anchor. At m=3,R=3 recurrence gives E=1 hence 21. D=5 gives E=2 hence 32.  
**Artifacts:** REVIEW.tsv row 47, parent FOUR/RESULTS_INDEX.md L271, REPORT.md §FOUR-046, compiler.md, compile_names.py, compiled.log, compiled.pkl.gz. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-048 | FOUR-047 Sharp binary guard compilation**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-040 and 120/THREE-035. Hypergraph rank d plus h≥d−1 singleton guards and anchor. Exact binary identity cost τ(R)+(h+1)R−1 via d min(R,u)≤u+(d−1)R. Full core plus singleton example costs max(d+1,h+2)R−1, correcting initial d guard choice. checked At R positives surviving core lives bounded by both dR and du via hits and outstanding cover. Minimum fits u+hR. Full core plus d singletons costs (d+1)R−1 by restriction so h=d−2 fails. FOUR/binary.log.  
**Artifacts:** REVIEW.tsv row 48, parent FOUR/RESULTS_INDEX.md L277, REPORT.md §FOUR-047, binary.md, outbox.jsonl, binary.py, binary.log. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-049 | FOUR-048 Periodic adaptive versus affine fixed**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-047,043. Three copies per point with two private tags and eight guards yield τ(R)+9R−1 adaptive and (2N+8)(2R−1) fixed. Binary adaptive correction period 2^(m−1). checked Each tag replaced by incident column for cover, forced independently for fixed by one-bit pairs. Three copies triple rank to nine so eight guards suffice. FOUR/dual.log.  
**Artifacts:** REVIEW.tsv row 49, parent FOUR/RESULTS_INDEX.md L283, REPORT.md §FOUR-048, binary.md, dual.py, dual.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-050 | FOUR-049 Affine adaptive versus periodic fixed**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-043. t-bit addresses with blank and incidence rows. Adaptive (t+2)R−1 and fixed t(2R−1)+τ(2R−1). Binary fixed period 2^(m−2). checked Blank addresses force each bit D times, paired payloads force D-cover. Adaptive address votes charge dissent against future lives. Odd restriction drops one digit. FOUR/dual.log.  
**Artifacts:** REVIEW.tsv row 50, parent FOUR/RESULTS_INDEX.md L289, REPORT.md §FOUR-049, binary.md, dual.py, dual.log, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-051 | FOUR-050 Binary strategy verification**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-047…049. Nine chain policies plus three direct searches, 36 guard tests and 20 dual-table verifications. m=8,R=3 price pairs 75/470 and 23/114. checked FOUR/binary.log and FOUR/dual.log reproduce counts. m=8 gives N=43, (86+8)5=470, t=6 gives 8·3−1=23.  
**Artifacts:** REVIEW.tsv row 51, parent FOUR/RESULTS_INDEX.md L295, REPORT.md §FOUR-050, binary.md, coverlib.py, binary.py, binary.log, binary.pkl.gz, dual.py, dual.log, dual.pkl.gz. control_outcome none returned locally.  
**Priority:** high

**R-THREE-052 | FOUR-061 Binary generator layers**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-051,058. For integer corrections paired layers with exact weight recurrences realize period p one-or-two patterns in O(p log p) rows and sensors. Improved by FOUR-062. checked Underbid spends <M outside base so one pair tight. Bidirectional exchanges equate copies and force each addition, extras pay each seed. Unit weight needs no addition. Sum of bit lengths O(p log p).  
**Artifacts:** REVIEW.tsv row 52, parent FOUR/RESULTS_INDEX.md L361, REPORT.md §FOUR-061, layers.md, outbox.jsonl. control_outcome none returned locally.  
**Priority:** high

**R-THREE-053 | FOUR-062 Shared binary recurrences**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-061. Using K=ceil(log₂ max J) common entries for all generator weights reduces the period p size to O(p) rows and sensors. checked Backward substitution gives coefficient 2^i per set bit in total common entries plus seed itself. K=0 for weight one. O(p) comparisons.  
**Artifacts:** REVIEW.tsv row 53, parent FOUR/RESULTS_INDEX.md L367, REPORT.md §FOUR-062, layers.md. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-054 | FOUR-063 Optimal binary storage by compatibility**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-062,047. Four tightness layers and two extras realize τ(R)=4R+δ(R) for any prescribed one-or-two nonzero residues and zero at multiples of p. O(√p) rows and columns. Worst-case Ω(p) binary entries by counting. checked At slack <2 one pair tight. Missing e forces period multiple. e alone permits only unit or one compatible pair, contradicting charge two. Counts S²2^S bound menus with ≤S entries. FOUR/square.log.  
**Artifacts:** REVIEW.tsv row 54, parent FOUR/RESULTS_INDEX.md L373, REPORT.md §FOUR-063, square.md, square.py. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-055 | FOUR-064 Joint optimal order**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-056,063. Independent p−1 adaptive bits and q fixed bits at p,q≥2 in Θ(p+q) worst-case binary entries with O(√p+√q) dimensions. checked Odd positions mod 2q give q independent choices disjoint from p−1 adaptive ones by 056. Squared sum of dimensions ≤2 times sum of periods. Counting applies to distinct functions.  
**Artifacts:** REVIEW.tsv row 55, parent FOUR/RESULTS_INDEX.md L379, REPORT.md §FOUR-064, square.md, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-056 | FOUR-065 Compatibility tests**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-063. 8192 exact cover witnesses, three SAMcalc 3.5.0 full verified policies, 1009-phase example with 420 core rows and 306 sensors. checked FOUR/square.log replay. Low plus high weights add to 2+i+mj, so every positive remainder except one has direct digits and one uses s.  
**Artifacts:** REVIEW.tsv row 56, parent FOUR/RESULTS_INDEX.md L385, REPORT.md §FOUR-065, squarecheck.md, square.py, square.log, square.pkl.gz. control_outcome none returned locally.  
**Priority:** high

**R-THREE-057 | FOUR-066 Three levels still take linear storage**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-063. For subadditive periodic δ with δ(0)=0 and other charges 1..3, τ(R)=6R+δ(R) in O(√p) rows and columns via matching at most two pairs. checked Split repeated digits into vertices. Two by two without isolated vertices always matches, since a deficient pair would isolate the other high. Strict saving limits count to two. SIX layers guarantee tight pair.  
**Artifacts:** REVIEW.tsv row 57, parent FOUR/RESULTS_INDEX.md L391, hall.md and REPORT.md §FOUR-066. control_outcome none returned locally.  
**Priority:** high

**R-THREE-058 | FOUR-067 Individual comparisons fail at four levels**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000120 FOUR-066. p=100 first attempt violates its own inequality. Corrected p=400 charge-one residues {2,3,26,66}, R=91, eight layers admit 731 instead of 732. Repair in FOUR-068. Mathematical counterexample with no native control request. context p=100 fails 2≤1. At 400 weights 1+2+5+1+21+61=91, highs 1,3 both need low 4. No two cheap terms give 25 after 66. Thus 731 suffices.  
**Artifacts:** REVIEW.tsv row 58, parent FOUR/RESULTS_INDEX.md L397, hall.md and REPORT.md §FOUR-067, hallfix.md. control_outcome none returned locally.  
**Priority:** high

**R-THREE-059 | FOUR-068 Color refinement for bounded charges**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-062,066,067. For fixed M≥2 and subadditive positive nonzero-residue charges ≤M, τ(R)=2MR+δ(R) with O_M(√p log(2p)) rows and columns. Injective coloring on active digits suffices. checked A separating map on active low labels assigns each color to one label. Integer B counts then supply all neighbors of that label with total exactly its multiplicity, reconstructing a matching. T extra units absorbed by offset T+2. Union bound failure <(m+1)^M/2^T.  
**Artifacts:** REVIEW.tsv row 59, parent FOUR/RESULTS_INDEX.md L403, hall.md and REPORT.md §FOUR-068, hallfix.md. control_outcome none returned locally.  
**Priority:** high

**R-THREE-060 | FOUR-069 Removing the logarithm**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000120 FOUR-068. Can O_M(√p) dimensions suffice at every fixed M≥4? context Logarithm remains open for arbitrary compilations, 070 and 072 concern rectangular arrays only.  
**Artifacts:** REVIEW.tsv row 60, parent FOUR/RESULTS_INDEX.md L409, hall.md and REPORT.md end of §FOUR-068. control_outcome none returned locally.  
**Priority:** medium

**R-THREE-061 | FOUR-070 Universal palette obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-068,069. At M=4, p=m², universal palettes must have T>m/20 or product ≥m/100, requiring Ω(m log m) explicit B columns. Strengthened in FOUR-072. checked Too few signatures put three lows a,b,c in one color. At high total four one needs both c labels, giving low sum ≥2c+a>a+b+c. Shared colors still pass. Palette sum dominates log product.  
**Artifacts:** REVIEW.tsv row 61, parent FOUR/RESULTS_INDEX.md L415, REPORT.md §FOUR-070, colorbound.md. control_outcome none returned locally.  
**Priority:** high

**R-THREE-062 | FOUR-071 Sharp charge ratio for individual neighbor tests**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-066,067. Positive charges l..M with M≤3l suffice for O_M(√p) dimensions by individual comparisons. At M=3l+1 the capped scaled counterexample fails. checked Underbid has fewer than three pairs if M≤3l. Scaling the 067 example then capping at 3l+1 preserves its three-purchase witness and subadditivity.  
**Artifacts:** REVIEW.tsv row 62, parent FOUR/RESULTS_INDEX.md L421, REPORT.md §FOUR-071, colorbound.md. control_outcome none returned locally.  
**Priority:** high

**R-THREE-063 | FOUR-072 One pattern forces the logarithm for rectangular palettes**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-070. Sidon low labels force Ω(√p log p) full rectangular B columns for some p=m² patterns even with adaptive palette choice. See FOUR-073 for alternate representation. checked Sidon check uses 3n² exceeding any pair-square difference, so equal sums give equal index sum and squares. Mixed high sum yₖ+zₖ forces both k labels, impossible low sum by Sidon. Triple collision thus forbidden and signatures ≥n/2.  
**Artifacts:** REVIEW.tsv row 63, parent FOUR/RESULTS_INDEX.md L427, REPORT.md §FOUR-072, colorbound.md, outbox.jsonl. control_outcome none returned locally.  
**Priority:** high

**R-THREE-064 | FOUR-073 Isolating the cheap indecomposable residues**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-066,071,072. For positive subadditive periodic charges bounded by M, use O_M(√p+|I|) dimensions with I the nonsplitting positive residues below M/3 in charge. FOUR-072 family now has O(√p) dimensions. checked Recursing on exact positive equal-cost splits strictly decreases sizes. Other lists cost ≥M/3 per occurrence hence two suffice. Residue wrapping would break exact purchase.  
**Artifacts:** REVIEW.tsv row 64, parent FOUR/RESULTS_INDEX.md L433, REPORT.md §FOUR-073, colorbound.md. control_outcome none returned locally.  
**Priority:** high

**R-THREE-065 | FOUR-074 Fork-sum price law**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-067. For eight-layer individual comparisons the exact saving from 8R+δ(R) is one when δ(R)=4 and R∈U+V+pℕ, zero otherwise. checked With three active pairs and no matching the only possible deficiency is two lows sharing one high, leaving reverse fork. Multiplicity comparison forbids repeated leaves. All three cost one, yielding exactly U+V plus free periods. Conversely forks satisfy individual inequalities.  
**Artifacts:** REVIEW.tsv row 65, parent FOUR/RESULTS_INDEX.md L439, REPORT.md §FOUR-074, fork.md. control_outcome none returned locally.  
**Priority:** high

**R-THREE-066 | FOUR-075 First square-radix transient**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-074. First square-radix failure p=14, S={3,6,8,11}, R=21 costs 171 vs 172. At R=7 no saving. Radix controls for p=14 and 400. checked FOUR/forkcheck.log. U+V=9+12=21 undercuts by one. Reduction to four edges works because coincident central edge allows ordinary matching. Smaller demand seven cannot use this decomposition.  
**Artifacts:** REVIEW.tsv row 66, parent FOUR/RESULTS_INDEX.md L445, REPORT.md §FOUR-075, fork.md, forkcheck.py, forkcheck.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-067 | FOUR-076 Simultaneous radix obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-074. For large p every predetermined list of ≤p^(1/9) radices within factor two of √p fails on one common pattern by independent fork choices. Any fixed exponent below 1/8 works. checked Matching all low coefficients forces each of a,b,c once, giving two x contributions instead of one. Every other bad equation fixes an independent variable. Union O(L^4/√p) vanishes at L≤p^(1/9).  
**Artifacts:** REVIEW.tsv row 67, parent FOUR/RESULTS_INDEX.md L451, REPORT.md §FOUR-076, fork.md. control_outcome none returned locally.  
**Priority:** high

**R-THREE-068 | FOUR-077 Every balanced radix fails on one dense pattern**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-074,076. For all sufficiently large p one linear-size charge-one set defeats the uncolored eight-layer digit method simultaneously at all 1000≤m≤p/(log p)^4. Geometric intervals and separated centers prevent the fork weights from being three-term sums. checked Center spacing H exceeds combined deviations. Quotient and square sum force identical groups. Only nominal triples near target lie in [4.35,4.45], at least .10 away despite ≤.031 rounding. Dense interval cannot enter a three-term representation.  
**Artifacts:** REVIEW.tsv row 68, parent FOUR/RESULTS_INDEX.md L457, REPORT.md §FOUR-077, bands.md, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-069 | FOUR-078 Arithmetic progression compilation**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-053,062,077. If exact sums of J constant-price progressions of maximum size P₀ generate the bounded correction, prices and correction ≤M, realize 2MR+δ(R) in O_M(J log(2P₀)) rows and sensors. FOUR-077 takes O(log² p). checked Purchase multiplicity bounds each optional digit, distributing each digit independently among copies reconstructs actual progression terms. Cheap triples below p prevent wrap on 077.  
**Artifacts:** REVIEW.tsv row 69, parent FOUR/RESULTS_INDEX.md L463, REPORT.md §FOUR-078, bands.md. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-070 | FOUR-079 Share bits across progression purchases**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-078. Split each interval into two possibly overlapping binary-length blocks. Share optional bits across all eligible bases of each step. O_M(J+(D+1)log(2P₀)) dimensions with D distinct nonsingleton steps. FOUR-077 now O(log p). checked Two power-of-two windows cover interval since twice largest power exceeds length. Shared bits independently distributed to eligible bases, overlap permits duplicates without changing reachable totals.  
**Artifacts:** REVIEW.tsv row 70, parent FOUR/RESULTS_INDEX.md L469, REPORT.md §FOUR-079, bands.md. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-071 | FOUR-080 Exact onset and maximal delay**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-078,079. Free p, positive charges at sizes 1..p−1, fallback M per residue. Lexicographic minimum size Tᵣ at optimal modular cost gives onset max(0,1+max Tᵣ−p). Worst max Tᵣ=max(1,min(p−1,M−1))(p−1). checked Optimal word first fits at Tᵣ and pads freely. Lower charge than fallback uses ≤M−1 letters and no repeated prefix residue, hence ≤p−1 letters. Size p−1 alone attains k(p−1). M=1 immediate.  
**Artifacts:** REVIEW.tsv row 71, parent FOUR/RESULTS_INDEX.md L475, REPORT.md §FOUR-080, onset.md, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-072 | FOUR-101 Enforcing the fixed price with duplicate sensors**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-048,100. For m columns and τ(R)≥2R duplicate columns plus all-ones and missing-bit rows give A=τ(R)+4mR−1 and fixed (6m−1)(2R−1). checked Truncate counts at R. Missing one of duplicated columns loses ≤R from ≥2R. All-ones versus missing-bit pairs force each column D times, guards separately force their singleton tests. FOUR/threeprice.log.  
**Artifacts:** REVIEW.tsv row 72, parent FOUR/RESULTS_INDEX.md L601, REPORT.md §FOUR-101, compactguard.md. control_outcome none returned locally.  
**Priority:** high

**R-THREE-073 | FOUR-102 Three independent price records**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-056,093,097,099–101. q bits each in adaptive, ordinary fixed and one-erasure fixed prices simultaneously in Θ(q) entries with either dimension as small as O(log q). Exact 2q joint price queries to recover all three. checked Use 101 or 048 for adaptive core, 049 for fixed. Disjoint support makes cross distances ≥anchor demands. Odd and even D+e index independent strings. With X fixed each answer reveals ≤1 of 2q bits. FOUR/large.log.  
**Artifacts:** REVIEW.tsv row 73, parent FOUR/RESULTS_INDEX.md L607, REPORT.md §FOUR-102, compactguard.md, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-074 | FOUR-103 Sharp depth-based guard count**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-047,100. h≥min(d−1,L) suffices by charging dissent only once. Depth L alone can require L. Disjoint blocks need maximum block depth. checked At truthful node consume v agreements and reduce future v by dissent. Total ≤Lv+v−1. Core full plus L+1 singleton tests needs L by 047. Across blocks positive supports concern only one block per query, schedule blockwise.  
**Artifacts:** REVIEW.tsv row 74, parent FOUR/RESULTS_INDEX.md L613, REPORT.md §FOUR-103, cheapguard.md. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-075 | FOUR-104 Three-record guarded replay**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-099–103. 14832 checks. X=10,Y=01,Z=11 recovered on tables with 234 then 117 guards. Four adaptive and four ordinary fixed verifications True, eight distance checks. checked FOUR/large.log and FOUR/threeprice.log replay both guard counts. For h=117 subtract (7+117+6)R−1 from 131,260 to recover 2,1. D=1,2,3,4 subtract 196D to recover 1,2,2,2.  
**Artifacts:** REVIEW.tsv row 75, parent FOUR/RESULTS_INDEX.md L619, REPORT.md §FOUR-104, cheapguard.md, threeprice.py, threeprice.log, threeprice.pkl.gz, threeprice-original.log, threeprice-original.pkl.gz. control_outcome none returned locally.  
**Priority:** high

**R-THREE-076 | FOUR-105 Forcing bits grouped by a truthful cover**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-048,103. For n≥2 rows assigned to c covering groups use P=c(ceil(log₂(n+1))+2) tags and P guards. A=τ(R)+(P+1)R−1, fixed 2P(D+e). checked 2^k−1−(k+1)≥n for n≥2. Group bit replaceable by cover column, but reserved neighboring labels force each bit separately. Guards double forced count.  
**Artifacts:** REVIEW.tsv row 76, parent FOUR/RESULTS_INDEX.md L625, REPORT.md §FOUR-105, cheapguard.md. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-077 | FOUR-106 Independent records at doubly logarithmic initial cost**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-096,097,102,103,105. Simultaneous q-bit strings with O(log log q) truthful prices and O(q) entries. Adaptive bills alone can require doubly exponential queries in truthful price S even given every fixed price. checked For O(log q) rows the label and address lengths are O(log log q). Fixed truthful including one erasure uses D+e≤2. At most 2^S rows imply ≤2^(2^S) different binary columns, bounding independent bits by menu encoding.  
**Artifacts:** REVIEW.tsv row 77, parent FOUR/RESULTS_INDEX.md L631, REPORT.md §FOUR-106, cheapguard.md. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-078 | FOUR-107 Unstopped score game**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-019,023, ONE-089 motivation. With T top-three sum, iterate P U=1+min max U(x−D) from T. Supremum equals lim_R(V(R·1+x)+1−3R), with exact eventual equality when finite. checked Before t<min r no elimination. At crossing from three positives third score is zero when two survive, so top sum minus one exactly pays pair. Bellman limit exists by triple majority, integer finite values attained. Uniform shifts add 3R.  
**Artifacts:** REVIEW.tsv row 78, parent FOUR/RESULTS_INDEX.md L637, REPORT.md §FOUR-107, offset.md. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-079 | FOUR-108 Computable stabilization at slope three**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-024,107. Finite iff W=3. U∞−T coordinatewise decreasing in normalized gaps yields finite sublevel bases. Truncated gap supersolution verification and matching finite horizons terminate to determine the exact intercept and onset at any fixed offset. checked One-coordinate increments change horizon values by zero or one. Thus normalized defect sublevels upward closed, finite by coordinate subsequences. Truncating consecutive gaps beyond maximum threshold+3 preserves all one-step tests. W>3 forces divergence via 019.  
**Artifacts:** REVIEW.tsv row 79, parent FOUR/RESULTS_INDEX.md L643, REPORT.md §FOUR-108, offset.md, outbox.jsonl. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-080 | FOUR-109 Finite clipped score search**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-107,108. Clip normalized scores to ±C, maximize Bellman updates over representatives at radius C+1. Stable upper array is a supersolution, and sufficiently large C attains exact limiting values at W=3. checked Use two unordered top offsets from third, since clipping could erase their mutual gap. Each separately decreases defect. Third shifts by ≤1, hence C+1 representatives preserve child class and top increment. Bounded integer upper iteration stabilizes at sufficiently large radius.  
**Artifacts:** REVIEW.tsv row 80, parent FOUR/RESULTS_INDEX.md L649, REPORT.md §FOUR-109, clipped.md, lattice.py. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-081 | FOUR-110 Exact full-menu binary bills through twelve**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000120 FOUR-109, ONE-089. At 3≤n≤12 all-subsets V=ceil(log₂ n)+3b by radius-one certificate and pruning. Radius one upper excess 3 for n=13..16, improved in FOUR-111. Eight SAMcalc verified controls. checked FOUR/latticecheck.log reproduces radius-one values. Triple pruning saves three per uniform decrement, including crossing with just one survivor. Upper adds 3b+2 to origin defects. At thirteen radius one loses one, resolved at radius two in 111.  
**Artifacts:** REVIEW.tsv row 81, parent FOUR/RESULTS_INDEX.md L655, REPORT.md §FOUR-110, clipped.md, lattice.py, lattice.log, lattice.pkl.gz, latticecheck.py, latticecheck.log, latticecheck.pkl.gz. control_outcome none returned locally.  
**Priority:** high

**R-THREE-082 | ONE-031 Budget recurrences**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-025–027 affine progress inequalities and per-stage slack allocation derive 029 uniformly in E. checked Fixed positive price list. Dividing E over nonfinal stages bounds total overshoot. Unique-gap advances multiply k+1+E or contract z+1+E until clipping. Switching gives z_t≥q^t b−(1+E/a)/(1−q), or growth cap at cheapest pivot. For E comparable to b use one-round floor.  
**Artifacts:** REVIEW.tsv row 82, parent ONE/RESULTS_INDEX.md L181, REPORT.md §ONE-031. slack.md. control_outcome none returned locally.  
**Priority:** high

**R-THREE-083 | ONE-032 Three-column rounds**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-023,030 binary gap enumeration, 90 finite price-depth points satisfy lower bound. checked ONE/slack.log. Integer chunk boundaries matter because w increases only at multiples of L. Enumeration uses original staged gaps.  
**Artifacts:** REVIEW.tsv row 83, parent ONE/RESULTS_INDEX.md L187, REPORT.md §ONE-032. slack.py, slack.log, stages.py. control_outcome none returned locally.  
**Priority:** medium

**R-THREE-084 | ONE-033 Uniform staircase theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-030,031 tied maximal gaps. w=1+floor(E/L). R=b/w+O_c(1) uniformly in b and E. Improves logarithmic upper remainder. checked Since E/w<L lower rounding costs O(1). Multiple remaining ties retain (w−1)(L−a). Last tie reserve q/w≤1/[2(1+r/w)^2] sums absolutely by spacing w/2. Strict gap uses u≤w/[4(1+B)] and v≥3w/4, losing ≤1/3 round while kδ pays logarithmic stage via B min(k/w,1).  
**Artifacts:** REVIEW.tsv row 84, parent ONE/RESULTS_INDEX.md L193, REPORT.md §ONE-033. reserve.md, reserve.py, reserve.log. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-085 | ONE-034 Reserve arithmetic and correction**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-033 checks 224 schedules. Tentative logarithmic necessity argument superseded because kδ funds the suffix. checked ONE/reserve.log. The withdrawn logarithmic argument drops a nonnegative reserve growing linearly in k when δ>0. Zero slack w=1 is allowed.  
**Artifacts:** REVIEW.tsv row 85, parent ONE/RESULTS_INDEX.md L199, REPORT.md §ONE-034. reserve.md, reserve.py, reserve.log, stages.py. control_outcome none returned locally.  
**Priority:** high

**R-THREE-086 | ONE-035 Leading logarithmic rate**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-024,031 nonuniform unique maximum. X=1+b/(1+E), depth log_λ X+O_c(1+ln(1+ln X)), factors in report. checked Each listed factor >1 by strict gap. 036 or 037 supplies slowest lower rate. 038 telescopes at finite many stages costing O(log log X) from log(1/η) and bounded loss η log X.  
**Artifacts:** REVIEW.tsv row 86, parent ONE/RESULTS_INDEX.md L205, REPORT.md §ONE-035. rate_theorem.md, rates.py. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-087 | ONE-036 Every expensive prefix**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-027 generalized to all j pricier than pivot. h≤1+E/cⱼ+k(Tⱼ+M)/cⱼ until linear threshold. checked If all intervening coordinates prepaid above b−k then bx−kU>bcₚ+E contradicts budget. Switching last unpaid coordinate forces (b−k+1)Tⱼ+(b−k)M, so h≤1+E/a+k(Tⱼ+M)/a.  
**Artifacts:** REVIEW.tsv row 87, parent ONE/RESULTS_INDEX.md L211, REPORT.md §ONE-036. rate_theorem.md. control_outcome none returned locally.  
**Priority:** high

**R-THREE-088 | ONE-037 Tail-induced log log**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-030,033 dominant first gap. q=(T+H)/a, γ=L/(T+H). R=[ln X+γ ln(1+ln X)]/ln(1/q)+O_c(1). checked F≥Lz/(t+C)−L by tail staircase. Product of q+L/[a(t+C)] is Θ(q^R R^(L/aq)) by summable squared log errors. Matching reserve with denominator t minus fixed tail overhead gives same exponent. Unique tail uses summable reserve, no power. At (5,2,1) exponent 1/2.  
**Artifacts:** REVIEW.tsv row 88, parent ONE/RESULTS_INDEX.md L217, REPORT.md §ONE-037. rate_theorem.md. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-089 | ONE-038 Passing savings**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-035 reserve η=1/(2+ln X) of available slack and dissent saving. Logarithms telescope. checked D′≥η(D+kδ), hence (1+k/(1+D))Y′/Y≤O_c(1/η) by cancellation. Fixed list bounds all strict δ away from zero. Equal-price pivot block treated separately.  
**Artifacts:** REVIEW.tsv row 89, parent ONE/RESULTS_INDEX.md L223, REPORT.md §ONE-038. rate_theorem.md. control_outcome none returned locally.  
**Priority:** high

**R-THREE-090 | ONE-039 Factor grid**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-035 factor tests 1015 lists, 119 adaptive endpoints agree with 001. checked ONE/rates.log. Endpoint comparison tests optimum, separate from round asymptotics. Factor minimum uses only strict expensive prefix and possible pivot.  
**Artifacts:** REVIEW.tsv row 90, parent ONE/RESULTS_INDEX.md L229, REPORT.md §ONE-039. rates.py, rates.log, stages.py. control_outcome none returned locally.  
**Priority:** medium

**R-THREE-091 | ONE-040 Full logarithmic law**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-035,037,041–042 unique maximum gap. Least factor λ of multiplicity m, γ=m−1 plus pivot fraction if minimal. R=[ln X+γ ln(1+ln X)]/ln λ+O_c(1), X=1+b/(1+E). checked Capacity inversion costs γ log log X since R comparable to log X. Tail reserve convolution gains a power exactly when α=μ. For necessity early prepayment would force multiplier ν<λ and δb≤O((1+E)λ^(εR)ν^R), impossible choosing (1+ε)(ε+log_λ ν)<1. Hence reverting each early batch admits prepaid induction. Dividing recurrence by λ^(i+1) makes each subtraction Ω(b R^g λ^−R), giving extra power over εR steps. Uses 041–042, fixed prices.  
**Artifacts:** REVIEW.tsv row 91, parent ONE/RESULTS_INDEX.md L235, REPORT.md §ONE-040. full_rate.md. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-092 | ONE-061 Depletion inequality**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-060. For s≤τ, qs+Φ(r(s))≤max(Aτ,Φ(r)) by a conditional derivative bound for savings. checked If G_i active its depletion slope C−P with P=2c_i+intermediate sum. For p>P comparison with i=1 caps earlier long mass by c_i−c₁ so H_p≤G_i. Prefix uses (p−q)₊ and H′_q slope (C−2q)₊. Deletion raises savings or preserves it. Adding J cancels adverse slope while below H. ONE/endpoints.log.  
**Artifacts:** REVIEW.tsv row 92, parent ONE/RESULTS_INDEX.md L361, REPORT.md §ONE-061. envelope.md, endpoints.py, endpoints.log. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-093 | ONE-062 One-query approximation**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-059,061. Induction comparing first and terminal continuation values gives 0≤Φ−V≤q. checked At first continuation q+V′≥Φ′ since prefix max price ≤q. At τ terminal contributes A(τ). Every intermediate bounded by 061. Star shifts by ≤q. Taking min preserves interval and scaling divides error by t. ONE/envelope.log.  
**Artifacts:** REVIEW.tsv row 93, parent ONE/RESULTS_INDEX.md L367, REPORT.md §ONE-062. envelope.md, envelope.py, envelope.log. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-094 | ONE-063 Scaling and transient checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-060–062. 40000 endpoint profiles, 8855 finite bounds, 21 ray checks. Initial changes 911, later changes 7 on separate grids. Eventual constancy resolved by 120/FOUR-038–039. context ONE/endpoints.log and ONE/envelope.log separate integer depletion from transient evidence. Later FOUR-038–039 in this parent address offsets.  
**Artifacts:** REVIEW.tsv row 94, parent ONE/RESULTS_INDEX.md L373, REPORT.md §ONE-063. endpoints.py, envelope.py, defect.py, offsets.py, randomoffset.py and matching logs, ../FOUR/REPORT.md §§FOUR-038–039, ../FOUR/late.log, defect.log, offsets.log, randomoffset.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-095 | ONE-064 Price-only deletion criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-045,049,055,058. Maximum price q always dispensable iff q≥sum C of others or others uniform. checked Peak recurrence 065 vanishes identically iff C≤q or d=0 since first arm eventually positive when d>0. M=p requires first price p. Negative singleton histories realize independent lives.  
**Artifacts:** REVIEW.tsv row 95, parent ONE/RESULTS_INDEX.md L379, REPORT.md §ONE-064. benefit.md, gain.py. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-096 | ONE-065 Peak savings**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-064 peak over lives ≤R at (R,…,R,1). G_R=max(0,min(Rd+M−q,C−q+G_{R−1})), d=p−M. First useful R=2+floor((q−p)/d) when q<C,d>0. checked Star increment ≤p≤q minimizes gap penalty at final life one. Raising any earlier life costs ≤its price, so peak at R. Negative branch saves Rd+M−q, positive saves C−q+G_prev. Zero crossing d(R−1)>q−p. Linear unrolling needs only endpoints.  
**Artifacts:** REVIEW.tsv row 96, parent ONE/RESULTS_INDEX.md L385, REPORT.md §ONE-065. benefit.md, gain.py. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-097 | ONE-066 Peak comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-065 bounded 8855 grid entries and attained 4851 peaks. Simultaneous essentiality distinct question. checked ONE/gain.log regenerated using lives.log and test3.log via omit.grid after initial missing-input failure. 441 sorted lists times 11 peaks. Both inequality and attainment assertions pass.  
**Artifacts:** REVIEW.tsv row 97, parent ONE/RESULTS_INDEX.md L391, REPORT.md §ONE-066. gain.py, gain.log, omit.py, singleton_dp.py, star.py. control_outcome none returned locally.  
**Priority:** high

**R-THREE-098 | ONE-067 Simultaneous essentiality**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-049,057,064. Some profile needs every sensor iff strictly cheaper prices are nonuniform and total exceeds highest price q. checked Apply 068 to the strict cheaper prefix then append every q site. If cheaper test fails 069 deletes a longest q site. Removing just one q before testing gives wrong criterion at (1,2,3,3).  
**Artifacts:** REVIEW.tsv row 98, parent ONE/RESULTS_INDEX.md L397, REPORT.md §ONE-067. simultaneous.md, essential_check.log. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-099 | ONE-068 Two long lives**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-067 witnesses by long cheapest and long strictly submaximal site, all other lives one. checked K large makes (p−a)K exceed fixed costs, y then large makes (q−p)y exceed them. Unit top positives save at least C, negatives inherit prior saving. Thus price <B−q while each deletion ≥B−q. ONE/essential_check.log.  
**Artifacts:** REVIEW.tsv row 99, parent ONE/RESULTS_INDEX.md L403, REPORT.md §ONE-068. simultaneous.md, essential_check.py. control_outcome none returned locally.  
**Priority:** high

**R-THREE-100 | ONE-069 Longest tied site dispensable**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-057,064 negative side of 067 by induction on total top lives. Supersedes attempted T dominance. checked After a negative at longest q, X falls by one. Unchanged z lowers all star terms by q. Decreased z lowers cheaper terms by at most c_i since truncated residuals rise. At z=0 use common cheaper baseline. Induction avoids T dominance.  
**Artifacts:** REVIEW.tsv row 100, parent ONE/RESULTS_INDEX.md L409, REPORT.md §ONE-069. simultaneous.md. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-101 | ONE-070 Witness census and correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-067–069. 574 witnesses, 343 negative lists with 108513 comparisons. T dominance fails (1,5,6,6) lives (1,1,4,4) 42 vs 44. No engine control. context ONE/essential_check.log reproduces full grid. Preserve 42 versus 44 as counterexample to intermediate domination only.  
**Artifacts:** REVIEW.tsv row 101, parent ONE/RESULTS_INDEX.md L415, REPORT.md §ONE-070. essential.py, essential.log, essential_check.py, essential_check.log, simultaneous.md. control_outcome none returned locally.  
**Priority:** high

**R-THREE-102 | ONE-091 Binary core attainment**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-049,089. All-ones outsider rows on k−1 core probes, private binary isolation probes, core lives sufficiently large. Achieves exact signed maximum. checked Outsider survival through 2L forces ≥L ones. Each one spends k−2≥1 extra core lives, covering outsiders. Core lives ≥2L+1 prevent premature loss of that credit. Restriction supplies reverse inequality.  
**Artifacts:** REVIEW.tsv row 102, parent ONE/RESULTS_INDEX.md L541, REPORT.md §ONE-091. binary_law.md, sharp.py. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-103 | ONE-092 Binary sensitivity checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-089–091. 3000 seeded comparisons and 46 signed profiles matched. Five Lean declarations. checked ONE/triple.log, ONE/sharp.log and ONE/Prune.log. Binary majority spends at most one of three, supporting pruning at transition. Five axiom reports reproduced, scoped in LEAN_INDEX.md.  
**Artifacts:** REVIEW.tsv row 103, parent ONE/RESULTS_INDEX.md L547, REPORT.md §ONE-092. triple.py, triple.log, sharp.py, sharp.log, Prune.lean, Prune.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-104 | ONE-093 Three labels defeat triple pruning**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-089 extension. Five sites 7→8, six and seven 8→9, four none in 150000 seeded trials. Superseded by 094. context 094 with (x,y,z)=(2,2,4 each) gives 1+6=7. After (4,1,3 each), 3+5=8. Thus preserving best triple fails.  
**Artifacts:** REVIEW.tsv row 104, parent ONE/RESULTS_INDEX.md L553, REPORT.md §ONE-093. fan.md, strata.cpp, strata4.cpp, strata5.cpp, strata6.cpp, strata.log, strata4.log, strata5.log, strata6.log, simplify.py, simplify.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-105 | ONE-094 All-but-one cover with a third label**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-090,093. A,B,Cᵢ table in fan.md. V=x−1+max(y+M,⌈S/(m−1)⌉) by repeated first question and integer schedule. checked On y zeros either at most m−1 C rows survive or their sum drops by (m−1)y. Hence Σ(T−wᵢ)≥T and omissions fit. On x ones last bit separates B from C. Triple and zero path supply both lower terms. m=2 schedule still valid.  
**Artifacts:** REVIEW.tsv row 105, parent ONE/RESULTS_INDEX.md L559, REPORT.md §ONE-094. fan.md §094. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-106 | ONE-095 Unbounded increase preserving best triple**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-094,086. (+2d,−d,…) gives d−floor(d/(m−1)) increase and reaches upper d when m>d+1. Pruning alone saves d+floor(d/(m−1)). checked Choose Z divisible by m−1 and large. Ceiling decreases by floor(md/(m−1)) while x gains 2d. Best triple changes by zero. At m>d+1 net d.  
**Artifacts:** REVIEW.tsv row 106, parent ONE/RESULTS_INDEX.md L565, REPORT.md §ONE-095. fan.md §095, peer post. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-107 | ONE-096 Cover formula verification**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-094. 150 grid and 300 seeded SAMcalc checks agree. checked ONE/triangle.log and ONE/fan.log. First question spent zeros reduce all except one C, so residual scheduling uses denominator m−1.  
**Artifacts:** REVIEW.tsv row 107, parent ONE/RESULTS_INDEX.md L571, REPORT.md §ONE-096. triangle.py, triangle.log, fan.py, fan.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-108 | ONE-097 Sharp signed singleton law**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-089,095. At least three labels, gain g on singleton, losses d elsewhere. Binary unit price maximum increase g−t with t minimum pair loss and within-class subset sum divided by subset size minus one rounded down. checked 098 yields saving t before retry. 099 attains it by minimizing pair or same-class subset. For equal losses subset cost d+floor(d/(k−1)) decreases with k, singleton classes leave pair bound.  
**Artifacts:** REVIEW.tsv row 108, parent ONE/RESULTS_INDEX.md L577, REPORT.md §ONE-097. fan2.md §097. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-109 | ONE-098 Deletion via omissions**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-090,086. On transition to two labels N≥wᵢ+t and Σ(t−dᵢ)₊≤t permit simultaneous t deletions on singleton path. checked At exit disappearing third label has old life ≥d_j, even zero permits pair bound. N≥w_i+t gives enough omissions. Required deletions sum ≤Σ(t−d_i)₊≤t by applying subset rule to positive deficits. Their union fits, fill arbitrarily.  
**Artifacts:** REVIEW.tsv row 109, parent ONE/RESULTS_INDEX.md L583, REPORT.md §ONE-098. fan2.md §098. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-110 | ONE-099 Extremizers for all loss vectors**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-091,094. Pair star or subset cover plus grouped outsiders attains g−t. checked Pair star forces all leaf lives on center path. For subset choose common large multiple of k−1 so ceiling dominates outsider sum plus max both times. Membership stage spends outsider sum or maximum J each turn, preserving ceiling. Divisibility gives exact floor loss.  
**Artifacts:** REVIEW.tsv row 110, parent ONE/RESULTS_INDEX.md L589, REPORT.md §ONE-099. fan2.md §099. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-111 | ONE-100 Signed singleton checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-097. 1500 seeded binary tables satisfy sharp upper. checked ONE/signedfan.log checks 1500 seeded cases. Largest class controls uniform losses, variable losses require sorted prefixes per class.  
**Artifacts:** REVIEW.tsv row 111, parent ONE/RESULTS_INDEX.md L595, REPORT.md §ONE-100. signedfan.py, signedfan.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-112 | ONE-131 Weighted cap evidence**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-128–129. Lean common natural price gap. SAMcalc 500 row-specific tests, 439 have strict local improvement. checked ONE/WeightedCap.log and ONE/WeightedSavings.log rerun natural common gap with room K+t≤KΣs. ONE/wcap.log checks row-specific gaps, 439 counts strict gap improvements only.  
**Artifacts:** REVIEW.tsv row 112, parent ONE/RESULTS_INDEX.md L781, REPORT.md §ONE-131. WeightedCap.lean, WeightedCap.log, checkweighted.sh, WeightedSavings.lean, WeightedSavings.log, checkws.sh, wcap.py, wcap.log. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-113 | ONE-132 Static price near full cost**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-123, TWO-047. n≥2t+2, D≥t iff static default cover plus reserve saves t. Exact price below saving floor((n−2)/2). checked Default exit with survivor u needs pair budget ≥u immediately before exit, paying u−1 beyond path. Static certificate suffices by 133. At deficit strictly below floor((n−2)/2) test next integer to force equality.  
**Artifacts:** REVIEW.tsv row 113, parent ONE/RESULTS_INDEX.md L787, REPORT.md §ONE-132. kernel.md §132, peer post. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-114 | ONE-133 Ordering the cover**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-132. After j default probes saving h<t current largest hits m≥2 satisfy m+j≤t+1 unless immediate success. Singleton finish. checked j(m−1)≤t−1 implies m+j≤t+1 for j≥1, so nondefault spends ≥t−h+1. First probe uses largest cell. Once hits single, outside sum plus max inside pays each step.  
**Artifacts:** REVIEW.tsv row 114, parent ONE/RESULTS_INDEX.md L793, REPORT.md §ONE-133. kernel.md §133. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-115 | ONE-134 Sharp source threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-132. At 2t+1 sources disjoint pairs and singleton menu give t static versus t+1 actual cost for t≥2. t=1 majority reversal. checked After t−1 negatives three identities remain needing two probes. Pair sweep plus singleton attains t+1. At t=1 majority flips.  
**Artifacts:** REVIEW.tsv row 115, parent ONE/RESULTS_INDEX.md L799, REPORT.md §ONE-134. kernel.md §134, kernelcheck.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-116 | ONE-135 Parameter algorithm for savings**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-123,132. Capacitated matching leaves core mass <2t, clipped demand states <4^t times polynomial for n≥2t+2. Otherwise residual state count ≤(t+1)^(2t+1). checked Pair life units, not just rows. t pairs supply 2t hits and any never-hittable rows share label. Else saturated core mass <2t. Outside group purchases commute, product(1+r)≤2^mass. ONE/kernelcheck.log.  
**Artifacts:** REVIEW.tsv row 116, parent ONE/RESULTS_INDEX.md L805, REPORT.md §ONE-135. kernel.md §135, kernel.py. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-117 | ONE-136 Majority reversal and checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-134,135. 210 agreements and five boundary values. First row matching replaced by life pairing. t=1 expectation corrected. context ONE/kernelcheck.log preserves majority reversal and compares thresholds with full minimax.  
**Artifacts:** REVIEW.tsv row 117, parent ONE/RESULTS_INDEX.md L811, REPORT.md §ONE-136. kernelcheck.py, kernelcheck.log, kernel_before.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-118 | ONE-137 Signed static comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/TWO-047, ONE-132. At least two gaining labels. ΔP≤G−d by reserve switch. ΔV same bound if new savings below floor((n−2)/2). Unrestricted case unresolved here. checked Gaining reserve label needs only max increase there. Nongaining reserve decreases by d or switch when u≤d since old hits cover losses. Apply 132 to new deficit only. Unrestricted case remains distinct.  
**Artifacts:** REVIEW.tsv row 118, parent ONE/RESULTS_INDEX.md L817, REPORT.md §ONE-137. staticgain.md, handoff to TWO. control_outcome none returned locally.  
**Priority:** high

**R-THREE-119 | ONE-138 Structure of possible signed failures**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-137, TWO-047. Minimal counterexample by gain sum must have one-label dissent among gains for every probe by charging k−1 against d. checked For k spent gains across labels no label loses more than k−1 redundancy. Hence 1+G−k−(d−k+1)=G−d. If gains vanish in a class use plain retry since d≤k−1.  
**Artifacts:** REVIEW.tsv row 119, parent ONE/RESULTS_INDEX.md L823, REPORT.md §ONE-138. obstruction.md §138. control_outcome none returned locally.  
**Priority:** high

**R-THREE-120 | ONE-139 Prepayment and extinction obstruction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 120/ONE-138,086. Off-default can preserve largest gain. Extinction prevents retry, absent center to one life costs m. Unrestricted signed comparison open. context Off-path extinction can remove a row needed for retry. 138 only restricts a minimal witness.  
**Artifacts:** REVIEW.tsv row 120, parent ONE/RESULTS_INDEX.md L829, REPORT.md §ONE-139. obstruction.md §139, peer handoff, follow-up ../TWO/REPORT.md §TWO-066, ../TWO/extras.log. control_outcome none returned locally.  
**Priority:** medium

**R-THREE-121 | ONE-140 Single-exponential savings decision**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-135,141–142. Unit D≥t decidable within 56^t times polynomial input and t. checked Special repeated singleton compresses to one because negative worst and retry keep deficit constant throughout restored box. Other updates consume ≥k/2 saving or delete compressed singleton. For n≤2t+1 generating bound base (2+1/.37)^2/.63²<56. Larger n uses 135.  
**Artifacts:** REVIEW.tsv row 121, parent ONE/RESULTS_INDEX.md L835, REPORT.md §ONE-140. jump.md §140. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-122 | ONE-151 Dense core deletion**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-150. Delete all core rows sharing dissent with ≥6T outsiders at unchanged budget. Replace dead neighbors’ probes on lifting. checked Each deleted vertex has ≥6T−(T+2)−(3T−3−R)=2T+1+R eligible dead neighbors. Greedy distinct assignment therefore covers all R deletions. Swapped probe costs K, and a displaced hit already redundant stays redundant as other lives only decrease. 150 pays nondefault via outsider count.  
**Artifacts:** REVIEW.tsv row 122, parent ONE/RESULTS_INDEX.md L901, REPORT.md §ONE-151. fastwk.md §151, peer posts. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-123 | ONE-152 Slot matching and exact prefix**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-135,151. Only O(T²) coupled rows. Sort pure demands within labels and match fresh label blocks. Exact or lower-bounded group demand DP. checked Coordinatewise sorted feasibility follows by exchanging inversions. Distinct new labels require bipartite matching. Each pure depletion costs K, so any matched realization has identical total and residual menu up to renaming. Exact survivor groups must stop spending on owner at target. Core states ≤2^(3T).  
**Artifacts:** REVIEW.tsv row 123, parent ONE/RESULTS_INDEX.md L907, REPORT.md §ONE-152. fastwk.md §152, fastwk.py. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-124 | ONE-153 Weighted algorithm verification**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-149. 152 comparisons passed incl 86 prefix tests. Last threshold failure after dense deletion. checked ONE/fastcheck.log reproduces 81 successful plus five negative prefix cases. Threshold failure after deletion retained as decision false.  
**Artifacts:** REVIEW.tsv row 124, parent ONE/RESULTS_INDEX.md L913, REPORT.md §ONE-153. fastcheck.py, fastcheck.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-125 | ONE-154 Pair-probe exact price**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-090,134. Binary full identification with one side ≤2 rows, arbitrary lives. V+1=max(N−t,H+e). Reserve two distinct spare rows in maximum life matching, H top triple, e top tie of five. checked 155–157 give matching lower and inductive upper at F−1. Reserve two distinct rows to ensure residual pair certificate, not just two units. At two or three H=N. Singleton restrictions remain usable. ONE/five.log.  
**Artifacts:** REVIEW.tsv row 125, parent ONE/RESULTS_INDEX.md L919, REPORT.md §ONE-154. pairgraph.md §154, peer posts. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-126 | ONE-155 Three independent lower bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-154. Default transcript pairs until 2–3 rows. Triple lower. Five tying rows force extra one. checked At most two losses on zero, so crossing to ≤3 from ≥4 keeps two reserve rows. Double losses form disjoint unit matches. Majority on any triple spends ≤1. Five leaders preserve a whole maximizing triple through first zero.  
**Artifacts:** REVIEW.tsv row 126, parent ONE/RESULTS_INDEX.md L925, REPORT.md §ONE-155. pairgraph.md §155. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-127 | ONE-156 Paired edge selection**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-154. Choose edge hitting every tight triple and avoiding new five-way tie. Uses N≤2F−2. checked For H=F no selected edge above third level implies d=(a+b−3)h+z. Endpoint budget bh+z minus outside spare for a=1 forces a+b≤4. At four need both tied endpoints since d>z. If F=3q+1 and H=F, high plus four q requires high-to-q edge else 2q+z pairs saturate all but high. If H<F, five or six q leaders force touching one or two respectively.  
**Artifacts:** REVIEW.tsv row 127, parent ONE/RESULTS_INDEX.md L931, REPORT.md §ONE-156. pairgraph.md §156. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-128 | ONE-157 Nondefault matching repair**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-156. Removing m=n−2 lives kills at most m−1 pairs with two spare rows by three-case allocation. checked On one spend outside spares first. Two buy one pair drop for reserves. Zero imply outside pair by mass ≥d beyond triple and uv already paired. One outside spare w leaves spare at u, then either spend outside pair together or free partner at v or w since u has <d remaining pairs. New tie costs covered since ≥3 decremented leaders. On zero retain d−1 directly.  
**Artifacts:** REVIEW.tsv row 128, parent ONE/RESULTS_INDEX.md L937, REPORT.md §ONE-157. pairgraph.md §157. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-129 | ONE-158 Missed five-way tie**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-154. Disjoint block discovery. Graph rule without e passed 600, failed complete five lives 2,3. Corrected rule passed 12 complete and 1000 seeded cases. context ONE/graph.log and ONE/five.log. Complete five at R=2 has N=10,t=4,H=6, hence prediction five without e, six with it. See FOUR-022.  
**Artifacts:** REVIEW.tsv row 129, parent ONE/RESULTS_INDEX.md L943, REPORT.md §ONE-158. pairsparse.py, pairsparse.log, blocks.py, blocks.log, graph.py, graph.log, five.py, five.log. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-130 | ONE-159 Parity of computational difficulty**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-154, FOUR-047. Edge words of subcubic G plus two P4. V+1=4R+floor(R/2)b+(R mod 2)a for double and ordinary vertex cover sizes b,a. checked At 2h sum over double matching, each vertex used ≤twice, giving hb. At odd 2h+1 vertices above h cover, and subtracting their indicator preserves 2h even when both high. Two P4 give 4R via 160. ONE/parity.log.  
**Artifacts:** REVIEW.tsv row 130, parent ONE/RESULTS_INDEX.md L949, REPORT.md §ONE-159. parity.md §159, peer posts. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-131 | ONE-160 Cover compiler without anchor**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/FOUR-047,103 and ONE-154. Width k and disjoint guard block of cover gR and price gR−1 for all R, g≥k, gives V+1=τ+gR. Two P4 suffice for k≤4. checked Zero path plus u final covers costs ≤V+1 via last pair. At R positives core mass ≤k min(u,R) fits u+(g−1)R. Completing with h<R positives leaves guard price ≤g(R−h)−1. P4 pair menus reserve one row per component.  
**Artifacts:** REVIEW.tsv row 131, parent ONE/RESULTS_INDEX.md L955, REPORT.md §ONE-160. parity.md §160. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-132 | ONE-171 Parity lines**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-170. Integer slope envelope, even offsets ≤2 and odd ≤max(3,floor(n/3)); strict deviations ≥2. checked Using 165,170 unequal two-row component replaced by deleting smaller side gains ≥R versus parity bit. Other contributing components need ≥3 vertices. Same parity as N forces strict excess ≥2 and slope deficit ≥1 hence odd R≤B−2. Even intercept ≤2 precludes strict excess.  
**Artifacts:** REVIEW.tsv row 132, parent ONE/RESULTS_INDEX.md L1021, REPORT.md §ONE-171. exactray.md §171. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-133 | ONE-172 All dimensions attain**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-169. Complete graph n=6–8 and weighted disjoint cliques for n≥9 give odd correction max(R,k). Sharpens 167. checked Complete n=6…8 gives 2H−N=1 at unit scale and parity reserve 3. Larger clique construction gives 2a+2m−1−W=1, largest weight ≤half per component and odd totals. Pair two largest greedily. Hence odd correction max(k,R), last exception k−2.  
**Artifacts:** REVIEW.tsv row 133, parent ONE/RESULTS_INDEX.md L1027, REPORT.md §ONE-172. exactray.md §172. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-134 | ONE-173 Ray checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-169–171. 150 seeded comparisons to SAMcalc and reserved formula through prior threshold. checked ONE/exactray.log compares reserved and deficiency expressions. Equality d=D_i traps all unmatched at i. Otherwise partner switch frees another row when d≥2. Direct optimal comparisons cover sampled rays.  
**Artifacts:** REVIEW.tsv row 134, parent ONE/RESULTS_INDEX.md L1033, REPORT.md §ONE-173. exactray.py, exactray.log, ray.py. control_outcome none returned locally.  
**Priority:** high

**R-THREE-135 | ONE-174 Entropy at fixed eventual price**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-171. Maximum number M(n) of distinct pair-menu sequences sharing tail has natural log ∼π√n/3 even for common lives. checked By 175 each sequence injects into progression partitions. 176 realizes the lower family at one common tail. Both logs agree by 177 since fixed shifts leave leading density 1/6.  
**Artifacts:** REVIEW.tsv row 135, parent ONE/RESULTS_INDEX.md L1039, REPORT.md §ONE-174. entropy.md §174, peer posts (preliminary constant corrected). control_outcome none returned locally.  
**Priority:** highest

**R-THREE-136 | ONE-175 Curvature partition**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-171. Odd excess E_j=Σ(h−j)₊m_h with m nonnegative integers and Σ(6h+3)m_h≤n for n≥9. checked Second differences telescope with vanishing terminal slope. R=1 maximizing line slope deficit s implies E₀−E₁≤s and intercept ≥2E₀+s. Thus 3(3E₀−E₁)≤n, precisely weighted curvature.  
**Artifacts:** REVIEW.tsv row 136, parent ONE/RESULTS_INDEX.md L1045, REPORT.md §ONE-175. entropy.md §175. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-137 | ONE-176 Hub realization**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-167. Σ(6h+4)m_h≤n−10 suffices via sparse hub triangles and cycle padding. Common tail ceil(nR/2). checked Odd R below 2h+1 leaves at least 2h+1−R untouched odd triangles. Distinct hub hits attain this. Above threshold assign one to each but first, rest to first, leaving even pairable triples. Even R concentrate all hits. Two baseline triangles supply distinct odd spares. Cycle length ≥4.  
**Artifacts:** REVIEW.tsv row 137, parent ONE/RESULTS_INDEX.md L1051, REPORT.md §ONE-176. entropy.md §176. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-138 | ONE-177 Sharp partition count**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-175–176. Progression parts 6h+3 and 6h+4 both have log counts ∼π√n/3 by geometric concentration. checked Spacing 6 gives A=π²/36 from log partition integral. Choosing u²=A/((1−ε)N) gives variance O(N^1.5)=o(N²), so typical mass band has exp((2√A−o(1))√N) words after ε→0. Exponential moment at u²=A/N matches.  
**Artifacts:** REVIEW.tsv row 138, parent ONE/RESULTS_INDEX.md L1057, REPORT.md §ONE-177. entropy.md §177. control_outcome none returned locally.  
**Priority:** high

**R-THREE-139 | ONE-178 Sharp isolated-bit capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-175–176. q∼√(n/6) optimal. Curvature variation lower bound. Robust fixed (2f+1)q and adaptive (f+1)q+f. checked Replace two h=j by j±1, isolating one quote. Expected curvature costs ≥half weighted absolute second difference, 12j+6 per bit away from boundary. Fixed neighbor separation needs 2f+1 each. Last bit with f truthful answers can be contested f more times, matching repeat-to-f+1.  
**Artifacts:** REVIEW.tsv row 139, parent ONE/RESULTS_INDEX.md L1063, REPORT.md §ONE-178. entropy.md §178, entropy.py. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-140 | ONE-179 Price reconstruction gap**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-175,178. With tail given, worst fixed n/12+O(1), adaptive Θ(√n). Convex midpoint test and baseline ambiguity. checked Two parts beyond J violate mass bound, so E_J locates remaining one. Convex chord equality closes unsplit intervals. At length L distinct bends cost ≥Lr(r−1)/2 so geometric sum O(√n). Single switches need each fixed index.  
**Artifacts:** REVIEW.tsv row 140, parent ONE/RESULTS_INDEX.md L1069, REPORT.md §ONE-179. entropy.md §179. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-141 | ONE-180 Partition and switch checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-174–179. Counts through n=10000, 300 switches, six SAMcalc adaptive checks. checked ONE/entropy.log. Compare adjacent hinge pairs via second differences. Size 12j+8 unchanged, unit excess confined to j. Six finite observers concern selected switches.  
**Artifacts:** REVIEW.tsv row 141, parent ONE/RESULTS_INDEX.md L1075, REPORT.md §ONE-180. entropy.py, entropy.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-142 | ONE-221 Nine rows and fixed probes**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-214,219. Three triangles and (4,3,2,u,u,1,1,1,1) at u=1,2 give common 9R−1 except second adds one at R=1. SAMcalc costs 8,9 both verified. checked Each triangle pairs to parity floor. N=(13+2u)R and 2H−N=(5−2u)R. Odd baseline 3 wins strictly only at u=2,R=1. ONE/smallinverse.log verifies 8 and 9. Total masses differ here.  
**Artifacts:** REVIEW.tsv row 142, parent ONE/RESULTS_INDEX.md L1321, REPORT.md §ONE-221. fixedmenu.md §221, smallinverse.py, smallinverse.log. control_outcome none returned locally.  
**Priority:** high

**R-THREE-143 | ONE-222 Disclosed menu costs**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-179,186,192,220. Same adaptive asymptotic constants and fixed (2f+1)n/12 asymptotic with table and total mass given, arbitrary positive base lives. checked Using 186,192 and 220. Fixed ε in 189,194 leaves linear margin n(1−(1+ε)^−2)+o(n), exceeding 30n^(3/4). Nested hubs cannot reach earlier groups, so prefix cut retains hinge lower bound with mass 2n. Each isolated index demands 2f+1 repeats, omitting O(n^.75) indices leaves leading constant. Upper ignores disclosure.  
**Artifacts:** REVIEW.tsv row 143, parent ONE/RESULTS_INDEX.md L1327, REPORT.md §ONE-222. REPORT.md §ONE-222. control_outcome none returned locally.  
**Priority:** highest

**R-THREE-144 | ONE-223 Earlier singleton boundary grid**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-056. No strict improvement against star in 643500 tuples conditional on negative child allowing omission. Superseded by 057. context ONE/cases.log returns none. C(13,4)·225·4=643500. Conditional boundary only, replaced by 057.  
**Artifacts:** REVIEW.tsv row 144, parent ONE/RESULTS_INDEX.md L1333, REPORT.md §ONE-223. cases.py, cases.log, frontier.py, frontier.log. control_outcome none returned locally.  
**Priority:** low

**R-THREE-145 | ONE-224 Closeout replays**  
**Status:** Unconditional  
**Summary & key equation(s):** 120/ONE-002,056,081–092,123–131,154–185,191,197,202,212,217–218,221,223. 34 matching logs including 11 Lean sources. ONE_RETAIN unchanged FAILED without control_outcome. checked 23 Python comparisons plus 11 Lean comparisons independently repeated, see repeat.tsv. Original retained.json status FAILED, control_outcome absent. Scope is output equality.  
**Artifacts:** REVIEW.tsv row 145, parent ONE/RESULTS_INDEX.md L1339, REPORT.md §ONE-224. replay.sh, replay.log, replay_tables.sh, replay_tables.log, replay_extra.log, retained.json. control_outcome none returned locally.  
**Priority:** medium

**R-THREE-146 | ONE-225 Expected failure replay**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** 120/ONE-122,224. 26 ordinary matches and one reproduced edge-only failure. Exit pair 1 0, target 2 vs edges 3. No new native task. context ONE/pairedge.status is 1 0 0 with intermediate tee. ONE/pairedge.err shows target 2 versus edges 3. ONE/pairstrong.log matches repaired route. Other historical comparisons in parent replay_other.log.  
**Artifacts:** REVIEW.tsv row 146, parent ONE/RESULTS_INDEX.md L1345, REPORT.md §ONE-225. replay_other.sh, replay_other.log, pairedge_replay.err, pairedge_replay.status, pairedge.log, pairstrong.log. control_outcome none returned locally.  
**Priority:** medium

**R-THREE-147 | Monetary safety at the pair rate**
**Status:** Unconditional
**Summary & key equation(s):** For fixed separated repeatable tables with commensurable positive prices and nonconstant target, if λ=2c for cheapest informative price c, then C(b)=2cb+K eventually, with finite query controller. Safe pair slack implies affordability by matching one live endpoint.
**Artifacts:** CONNECTIONS.md, REVIEW.tsv rows 5 and 12, TWO-035 and FOUR-024. No control_outcome returned.
**Priority:** highest

**R-THREE-148 | Boundary payments**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Extending 147 above rate 2c by replacing pairs with triples loses affordability after elimination. FOUR-107 instead uses the exact pair cost at first crossing for binary identities.
**Artifacts:** CONNECTIONS.md, REVIEW.tsv rows 5, 41 and 78. No control_outcome returned.
**Priority:** high
