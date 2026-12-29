**R-FOUR-001 | ONE-01 One scan inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, q≥2, 1≤m≤q, known origin. Systematic counts equal in information the residue sums modulo q/gcd(q,m), by cyclic differencing and total. Review checked. Each numerator 0..mq−1 occurs once so sum C=m sum x. Permuting jumps by h mod d integrates F up to constant fixed by sum, including m=q.  
**Artifacts:** REVIEW.tsv row 1, steps L1. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1183 REPORT.md ONE-01, inspect_cycle.py unfold, checks.py, checks.txt, outbox.jsonl line 1 | REPORT.md L109. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-002 | ONE-02 Sharp sparse scan distance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, discrete tomography. On fixed binary cycles q≥2 with ≤k faults (1≤k≤q), labeled scans of sizes 1..q, D is the minimum number of sizes coprime to a product of r distinct prime divisors of q, r=min(ω(q),k.bit_length()). Arbitrary b scan errors and e erasures are correctable iff 2b+e<D. Review checked. ONE-01. Minimal distinguishing CRT projection has zero line sums, hence two disjoint slices recursively doubling support to 2^s≤2k. Top-digit binary cube parity cancels even under partial digit loss. Splitting disagreements after erasure gives converse including D=0.  
**Artifacts:** REVIEW.tsv row 2, steps L2. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L61 REPORT.md ONE-02, inspect_cycle.py plan, demo.txt, outbox.jsonl lines 2–3 | REPORT.md L115. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-003 | ONE-03 Sparse decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, under ONE-02 and 2b+e<D, majority and successive smaller positive splits isolate each fault with at most floor(log₂ k) conditioning coordinates. Review checked. ONE-02. Each nontrivial partition has positive class ≤half, so conditioning plus final coordinate costs ≤bit_length(k), capped by dimension. Subtracting a known point preserves vote margin.  
**Artifacts:** REVIEW.tsv row 3, steps L3. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L277 REPORT.md ONE-03, inspect_cycle.py decode, demo.txt, checks.py, checks.txt, outbox.jsonl line 3 | REPORT.md L129. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-004 | ONE-04 Reverse allocation blocks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, under ONE-01 equal m/q weights in rounding_schedule give the phase blocks in reverse order. Review checked. ONE-01. Difference of floors counts multiples in (km+ag,(k+1)m+ag], hence zero-based residue −ag−1, descending by g.  
**Artifacts:** REVIEW.tsv row 4, steps L4. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1189 REPORT.md ONE-04, inspect_cycle.py scan, samcalc_v3_1.py, checks.py, checks.txt | REPORT.md L133. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-005 | ONE-05 Rank of systematic inspection**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, under ONE-01 complex rank counts frequencies divisible by at least one scan gcd. At q=30 and sizes 2,3,5 the engine returned EXACT_RANK 22. Review checked. ONE-01. Fold d reads Fourier indices q/d times integers. Complement count at 30 is 1·2·4=8 hence 22.  
**Artifacts:** REVIEW.tsv row 5, steps L5. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1195 REPORT.md ONE-05, inspect_cycle.py, rank_input.py, ONE_SCAN30.json, ONE_SCAN30.submitted.json, admission.txt, rank.json, ONE_SCAN30.return.json key ONE_SCAN30 | REPORT.md L137. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-006 | ONE-06 Offline checks and collision**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, binary inputs. All q=2..9 layouts match direct floors for every size. All 6370 stated sparse layouts decode. No control_outcome returned for local collision at q=30,k=4 or injected scan damage. Review checked. checks.py and checks.txt. Floor intervals partition each phase as in 04, unfold by 01 and MSE unchanged by uniform repeats. Combination counts 13+4526+1831=6370. Collision folds agree modulo 15,10,6 by direct reduction.  
**Artifacts:** REVIEW.tsv row 6, steps L6. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1957 REPORT.md ONE-06, SOURCE.txt, samcalc_v3_1.py, sam_gaussian_kernel.py, test_v31.py, regression.txt, inspect_cycle.py, demo.txt, checks.py, checks.txt, GUIDE.md, CAPABILITIES.md | REPORT.md L141. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-007 | ONE-07 Phase sum conjecture corrected**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local counterexample at q=30 sizes 2,3,5, singleton 0 versus 15 differs on 16 phases rather than 20. Corrects outbox line 2. Review context. ONE-08 replaces outbox line 2. Shift 15 vanishes modulo 15 only so 2(3+5)=16. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 7, steps L7. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1951 REPORT.md ONE-07, outbox.jsonl lines 2–3, inspect_cycle.py, demo.txt | REPORT.md L151. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-008 | ONE-08 Individual phase distance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-02 for divisor sizes and equal totals. Minimum differing phases equals min over prime subsets S of size 1..r of 2^|S| times sum of retaining sizes. At q=30 sizes 2,3,5 singleton and two-fault minima 10 and 8. Review checked. ONE-02. Projection cannot enlarge support. Divisor scan repeats each cell m times. Parity realizes every candidate. At 30 removing 5 leaves 2(2+3)=10 and removing 3,5 leaves 4·2=8.  
**Artifacts:** REVIEW.tsv row 8, steps L8. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1201 REPORT.md ONE-08, phase_check.py, phase.txt, inspect_cycle.py, outbox.jsonl line 4 | REPORT.md L155. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-009 | ONE-09 Transfer dominance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-01. A size m=gh scan with g=gcd(q,m) is a permuted sliding h-sum of size-g blocks. At equal site cost h repetitions of g have at least its Hamming distance for every pair. All impulses checked q=2..12. Review checked. ONE-04. Impulse k hits j=hk+[0,h) mod d, hence each changed cell affects ≤h blocks, equality on impulses including h=1. phase.txt.  
**Artifacts:** REVIEW.tsv row 9, steps L9. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1207 REPORT.md ONE-09, phase_check.py, phase.txt, inspect_cycle.py, outbox.jsonl line 5 | REPORT.md L165. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-010 | ONE-10 Balanced prime allocation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-02, only noncoprime sizes, one count per block, uniform site cost with free storage and resets. N=floor(budget/q) scans balanced over w prime divisors maximize scan and block distances with L(j)=N−j floor(N/w)−min(j,N mod w). Review checked. ONE-09. Refinement partitions each coarse cell. Exchanging donor for recipient in any gaining top-j subset bounds new sum by old maximum. w=1 forces zero distance.  
**Artifacts:** REVIEW.tsv row 10, steps L10. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L289 REPORT.md ONE-10, outbox.jsonl line 5 | REPORT.md L169. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-011 | ONE-11 Disjoint box voting**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-12 conditions. Inclusion-exclusion supplies 2^j votes per retaining scan from smaller marginals. At q=30 k=3 and three copies each of 2,3,5 all 600 seeded cases decoded. No control_outcome returned for local error injections. Review checked. ONE-03,12. Expand product of mismatch indicators as product(1−match), target coefficient ±1. Disjoint boxes charge damage once per cell. At 30 votes 9,12,12 give margins 1 for four errors or known-total five plus erasure.  
**Artifacts:** REVIEW.tsv row 11, steps L11. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L283 REPORT.md ONE-11, robust.py, robust.txt, inspect_cycle.py, outbox.jsonl line 6 | REPORT.md L177. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-012 | ONE-12 Joint damage threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For ONE-02 divisor scans, one count per block, B bad and E erased scans plus b bad and e erased blocks, uniform correction iff 2^j(L(j)−2B−E)>2b+e at every order 0..r, skipping zero for supplied total. L(j) is minimum retaining count. Review checked. ONE-02,11. Each lost scan costs 2^j votes and substitution twice that. Cube parity has exactly that many discrepancies per retaining scan, divisible between adversaries after deleting E and covering 2B scans. j=0 singleton versus empty.  
**Artifacts:** REVIEW.tsv row 12, steps L12. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L247 REPORT.md ONE-12, robust.py, robust.txt, outbox.jsonl line 6 | REPORT.md L187. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-013 | ONE-13 Exact gain from auxiliary MSE**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-02, add exact systematic mean squares at sizes 1..floor(q/2). With minimum prime hitting number t, first collision weight is 3·2^(t−2) for even t with no minimum set containing 2, otherwise 2^(t−1). No collision if a coprime size is present. Review checked. ONE-02 and FOUR-01. Tail sum bounded strictly by telescoping 1/[k(k−1)]. Equal spectra force equal projected autocorrelations. Below lifted threshold only unit parity survives. Reflection fixes signed parity for even t, so outward differences require 2^t corner payments with multiplicity ≤2 (only one 3-axis). Common mass ≥2^(t−2). Directed triangle versus reverse times parity attains it.  
**Artifacts:** REVIEW.tsv row 13, steps L13. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L295 REPORT.md ONE-13, ../FOUR/REPORT.md FOUR-01, hybrid.py, inspect_cycle.py, hybrid.txt, outbox.jsonl lines 7–9 | REPORT.md L195. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-014 | ONE-14 Enumeration and reflection controls**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Period 15 with sizes 3,5 yields 75 signatures for 105 two-fault layouts and all 105 with MSE. Local reflection or translation pairs at q=12,15,30,45 have identical hybrid data. No control_outcome returned. Review checked. hybrid.txt. Two unordered coordinate multisets give 6·15−15=75. ONE-13 gives all 105. Pair sums under matching reflection modulo q are constant (15:0,30 triple-axis:1,12 translation by 6,45:0,30 two-axis:0). No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 14, steps L14. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1213 REPORT.md ONE-14, hybrid.py, hybrid.txt, inspect_cycle.py | REPORT.md L226. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-015 | ONE-15 Adaptive histogram completion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM in lifted ONE-13 case with mass <3·2^(t−2). Small slices and alternating corner completion leave at most two candidates per missing t-marginal. One adaptive exact MSE per minimum hitting set suffices using circular interval overlap predictions. Review checked. ONE-13. Three levels imply smallest slice below ambiguity in n−1 dimensions. Two-level kernel generated by alternating cube, span ≥2 requires mass ≥2^n. At t only, distinguish two candidates via autocorrelation. Writing i=a+ml shifts floor by ld so lifted query preserves variance.  
**Artifacts:** REVIEW.tsv row 15, steps L15. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L301 REPORT.md ONE-15, adaptive.py, adaptive.txt, inspect_cycle.py, outbox.jsonl line 10 | REPORT.md L230. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-016 | ONE-16 Single fixed separation meter**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, two sites, odd part d≥3 of q, all odd prime-power marginals and their joint marginals with the power of two known. MSE at q(d−1)/(2d) resolves every pair with absolute error <1/d via nearest integer. For odd q only half size or complement distinguishes all nonzero distances alone. Review checked. ONE-15. Sum of squared counts 2h+2(h−ρ) fixes ρ even at projected coincidence. Odd axes disallow sign ties except coincidence. Clipping gives ≤h′ nonzero-lag levels for a unit and ≤1+d/6 for nonunits, strictly insufficient from 9.  
**Artifacts:** REVIEW.tsv row 16, steps L16. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L307 REPORT.md ONE-16, one_meter.py, meter.txt, inspect_cycle.py, outbox.jsonl line 11 | REPORT.md L250. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-017 | ONE-17 Hybrid decoding checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. All 8760 two-site cases across periods 15,30,45,60,105 decoded by fixed meter. Adaptive checks include 8 and 11 sites on 1155 with one question each. Supersedes input in ONE-18. Review checked. meter.txt and adaptive.txt. Sum of binomials 105+435+990+1770+5460=8760. ONE-16 covers each. At 1155 parity offsets 540,441,561,595,715,616,1 with zero are distinct from 2,3,4. Recorded queries 34 and 13 respectively.  
**Artifacts:** REVIEW.tsv row 17, steps L17. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1219 REPORT.md ONE-17, adaptive.py, adaptive.txt, one_meter.py, meter.txt, inspect_cycle.py | REPORT.md L262. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-018 | ONE-18 Duplicate test site**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local assertion failed when binary input collapsed two copies of position 1 at q=1155. Replace extras 1,2,3 by 2,3,4 as in ONE-17. Review context. adaptive_failed.txt versus ONE-17. Adding 1 again leaves support ten instead of eleven. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 18, steps L18. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2185 REPORT.md ONE-18, adaptive_failed.txt, adaptive.py final test loop, adaptive.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-019 | ONE-19 Logarithmic noisy profile sampling**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For fixed k≥2 and binary cycles of length q with ≤k faults, Θ_k(log q) fixed sizes suffice and are necessary to distinguish all distinct full MSE profiles at absolute errors <1/100. Jump autocorrelation difference has Euclidean norm at most 44 times RMS profile difference. Review checked. ONE-13. Dilations repeat at most gcd(n,q) times so inversion costs ≤2π²ζ(1.5)/ζ(3)<44 (verified.txt). Integer nonzero lag difference yields RMS >1/44. Bounded variance k²/4 forces positive fraction above .02. Union bound over padded pairs and midpoint packing of floor(q/2) profiles match orders.  
**Artifacts:** REVIEW.tsv row 19, steps L19. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L313 REPORT.md ONE-19, ../FOUR/REPORT.md FOUR-01/05, verify_opt.py, verified.txt, outbox.jsonl line 12 | REPORT.md L270. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-020 | ONE-20 Minimum noisy two-site meters**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Fixed sizes for two binary sites with pairwise maximum MSE gap ≥1/10 across all circular separations require exactly 1,3,3,3,4 readings at periods 15,45,105,165,315 respectively by finite enumeration. Review checked. ONE-15. independent.py gap and independent.txt L1–5 enumerate all lists one shorter, testing 20 times clipped distance difference against q. Complement folding and padding include shorter designs.  
**Artifacts:** REVIEW.tsv row 20, steps L20. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1225 REPORT.md ONE-20, noisy.py, noisy.txt, adaptive.py energy, inspect_cycle.py, optimum.py, optimum.txt, verify_opt.py, verified.txt, outbox.jsonl line 13 | REPORT.md L288. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-021 | ONE-21 Greedy selection loses at 315**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local comparison under ONE-20 at 315 gives five greedy sizes with smaller-size tie breaking versus four optimal, both gap 32/315. Review context. independent.txt L5. Greedy remaining counts 1515,264,27,1,0 versus four sufficient ONE-20. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 21, steps L21. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1963 REPORT.md ONE-21, noisy.py, noisy.txt, adaptive.py, inspect_cycle.py, optimum.py, optimum.txt, verify_opt.py, verified.txt | REPORT.md L302. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-022 | ONE-22 Coprime clock alignment**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For clean known-direction cyclic scans with independent starts, integer total W coprime to q, overlap shifts and generalized CRT recover all labeled observations up to common rotation. Review checked. ONE-01. Nonidentity period forces orbit length dividing W and q. Thus unique relative residues. gcd(d,lcm prior) equals lcm of pairwise gcds by taking valuations, so lift freedom is global.  
**Artifacts:** REVIEW.tsv row 22, steps L22. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1231 REPORT.md ONE-22, sync.py, sync.txt, inspect_cycle.py, hybrid.py, outbox.jsonl line 14 | REPORT.md L306. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-023 | ONE-23 Three-fault clock ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. At least two distinct prime divisors, all full prime-power pairs covered by clean independently shifted scans. Up to rotation one or two faults are determined, three leave ≤2 options. With exactly primes 3,p,r and those sizes there are (p−1)(r−1) doublets. Review checked. ONE-02. Order-three discrepancy costs four rows. Only possible moving axis has orbit length W, leaving (W−1)! orders. For three distinct outside rows both singleton differences must vanish upon dropping their respective top digits else rows jointly labeled. Product (p−1)(r−1).  
**Artifacts:** REVIEW.tsv row 23, steps L23. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L319 REPORT.md ONE-23, sync.py, sync.txt, clockless.py, clockless.txt, outbox.jsonl lines 14–16 | REPORT.md L312. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-024 | ONE-24 Universal one-third measurement**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-23. In every ambiguous case q=3L, one MSE at L−1 unless L≡1 mod 3 then L+1 separates both options by at least 2/q. Exact arc checks include 156861 directed triples. Review checked. ONE-23. At z=L and ε=1 both overlaps contribute so G=L, consistent with min formula even though second overlap need not vanish at equality (L≡1 excludes this admissible edge). For short positive gaps mixed branches give 3b+ε, same branches ε,q or 3(a+b)+2ε−q, all nonzero. Half turn cannot exhaust three gaps.  
**Artifacts:** REVIEW.tsv row 24, steps L24. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L253 REPORT.md ONE-24/26, third.py, third.txt, adaptive.py, clockless.py, sync.py, inspect_cycle.py, hybrid.py, outbox.jsonl lines 16–17 | REPORT.md L322. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-025 | ONE-25 Near-half failure and size search**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Size 115 on q=231 misses a three-site doublet. Local search finds a single successful coprime size on each of 12 tested periods. Resolved by ONE-24. Review context. ONE-24. At 231 size 115 clipped separations for first triple use lags 130,11,119 and second 88,53,35. Circular transformed distances sum 65+110+56=231 and 44+89+98=231. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 25, steps L25. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1237 REPORT.md ONE-25, clockless.py, clockless_failed.txt, clockless.txt, clockplan.py, clockplan.txt, adaptive.py, sync.py | REPORT.md L334. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-026 | ONE-26 Alignment fixtures and missing coverage**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. At q=70 sizes 6,10,14 gave no vote on axis 2, corrected to 6,15,21. 90 seeded alignment cases recovered. Exhaustion of q=30,60,70,105 yielded 4,4,0,24 three-fault doublets. Early coverage diagnostic missing in original decode. Review context. ONE-22. At 70 every even size drops binary axis. Replacing by 6,15,21 gives folds 35,14,10 covering pairs. Add coverage diagnostic. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 26, steps L26. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1969 REPORT.md ONE-26, sync_failed.txt, sync.py, sync.txt, inspect_cycle.py, hybrid.py | REPORT.md L338. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-027 | ONE-27 Clock-free reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-23. At most six permutations per column suffice, then ONE-24. All 7352 rotation classes at weights 1–3 on q=210 decoded on each of two schedules. Pair-only schedule needed 260 extra meter calls versus zero with triple coverage. Review checked. ONE-23,24. Pair margins force each extension modulo equal rows. independent.txt L7–12 counts 1+105+7246 classes, 130 doublets only on second schedule hence 260 calls. free.txt confirms.  
**Artifacts:** REVIEW.tsv row 27, steps L27. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L325 REPORT.md ONE-27, free_start.py, free.txt, third.py, clockless.py, adaptive.py, sync.py, hybrid.py, inspect_cycle.py | REPORT.md L344. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-028 | ONE-28 Four-site criterion with independent starts**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Four binary faults, clean independently rotated known-direction scans covering all full axis pairs. With exact MSE, uniqueness up to rotation iff all odd triples are covered and, if 4 divides q, all triples containing the even axis too. At most two adaptive MSE readings suffice. Review checked. ONE-13,23. Order-four step reduces to swappable order two after one digit loss. With triples, cyclic 2-group stabilizers nest, or a balanced swap exchanges two indistinguishable rows. For q=2n odd n, two chord inner product contains cos(πj/n), never zero since 2j cannot equal odd multiple of n.  
**Artifacts:** REVIEW.tsv row 28, steps L28. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L331 REPORT.md ONE-28, parity4.py, parity4.txt, sync.py, hybrid.py, inspect_cycle.py, outbox.jsonl lines 18–19 | REPORT.md L350. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-029 | ONE-29 Reflected doublets and resolved triples**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. All 14 surviving doublets at 60 with sizes 2,3,5 are reflections. At 210 with 2,15,21,35 all 4603 doublets and 48 triples separate by lag multiplicities. No control_outcome returned for local parity witnesses. Review checked. independent.py census, independent.txt L6,13. Canonical translation of every folded multiset plus unordered lag multiset leaves 14 reflected pairs at 60 and separates all 4603 doublets and 48 triples at 210. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 29, steps L29. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1243 REPORT.md ONE-29, four.py, four.txt, inspect4.py, inspect4.txt, parity4.py, parity4.txt, sync.py, hybrid.py, inspect_cycle.py | REPORT.md L381. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-030 | ONE-30 Prime weight synchronizes from triple views**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Prime W≥5 binary faults. If clean independently rotated scans cover all full coordinate sets up to order 1+floor(log₂ W), then the layout is determined up to rotation. Review checked. ONE-02. W prime forces nonrigid singleton to be a single free orbit. Nonconstant column has period W, hence anchors every triple since r≥3. Constant case unique.  
**Artifacts:** REVIEW.tsv row 30, steps L30. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1249 REPORT.md ONE-30, outbox.jsonl line 20 | REPORT.md L387. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-031 | ONE-31 Relative orientation threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Binary q=2n with n odd, size-2 scan, odd singleton origins rigid, independent rotations. If first missing outside order jointly with binary axis is finite s≥2, first ambiguity has weight 2^floor(s/2)+2^ceil(s/2). Review checked. ONE-02. Half sum and difference separate supports. Every signed projection kills one so minimal orders sum ≥s. Convexity balances cube costs. Three-axis in smaller group prevents equal zero and side counts when sizes differ.  
**Artifacts:** REVIEW.tsv row 31, steps L31. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L337 REPORT.md ONE-31, colors.py, colors.txt, outbox.jsonl lines 21–22 | REPORT.md L391. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-032 | ONE-32 Rigidity below one and a half cubes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Finite 0,±1 table of first nonzero marginal order a≥1 and support <3·2^(a−1) is an alternating cube with extra coordinates constant or relabeled copies. Residual support argument corrects an insufficient slice estimate. Review checked. ONE-02. Complement Walsh degrees by parity to obtain affine level sums. Two nonzero slopes violate binary values on ≥1/4 vertices costing ≥2 excess each. Remaining ideal lift differs on ≤2(N−2^a) cells, below minimum nonzero support.  
**Artifacts:** REVIEW.tsv row 32, steps L32. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L343 REPORT.md ONE-32, outbox.jsonl lines 23–24 | REPORT.md L405. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-033 | ONE-33 Mean-square lift for relative orientation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-31 plus exact half-range MSE. First ambiguity unchanged for odd s, six at s=2, and 5·2^(s/2−1) for even s≥4. Review checked. ONE-31,32,13. Below bound both cubes have r factors so phases differ by integer π/n, never orthogonal. Odd W fixes orientations. Replacing square by directed triangle adds two cells per remaining bit pattern and reverses inversion parity. At r=1 larger prime ≥5 permits disjoint ±1 and ±2 levels.  
**Artifacts:** REVIEW.tsv row 33, steps L33. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L349 REPORT.md ONE-33, colors.py, colors.txt, outbox.jsonl line 25 | REPORT.md L415. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-034 | ONE-34 Witnesses and omitted zero bins**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local origin test omitted zero bins at q=210, then was corrected. Witnesses at q=30,210,2310,30030 match predicted independent starts and lag comparisons. Review context. ONE-33. Equal positive counts alone miss zero levels. Predicted base/lifted weights 4/6 and 8/10 for s=2,4 versus unchanged 6,12 for s=3,5. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 34, steps L34. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1975 REPORT.md ONE-34, colors.py, colors_failed.txt, colors.txt, sync.py, hybrid.py, adaptive.py, inspect_cycle.py | REPORT.md L435. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-035 | ONE-35 Sparse strided inspection moments**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_moments composition. Known k binary sites on a q-cycle, size 1..q, integer stride and offset, N≥0. Two floor_moments evaluations per phase block suffice for time-weighted histograms. At period 1000000000000037 first 10^20+1 ticks included 40000000000398521 hits. Local blind schedule at period 30, no control_outcome returned. Review checked. ONE-04. For y=at+b, floor((y−u)/q)−floor((y−v)/q) tests residue in [u,v), including negative y. Multiply by t^j before summation. replay/log L5 confirms count, at 30 intervals [2,4),[10,12) miss every multiple of six.  
**Artifacts:** REVIEW.tsv row 35, steps L35. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L67 REPORT.md ONE-35, sparse.py, sparse_test.py, sparse_test.txt, sparse_demo.py, sparse_demo.txt, samcalc_v3_1.py, outbox.jsonl line 26 | REPORT.md L439. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-036 | ONE-36 Return gaps via backward cuts**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_sum composition under ONE-35 with positive integer count threshold and full reachable orbit. At most 3k distinct inter-hit gaps. O(k² log d) floor_sum calls for reachable period d≥2. Largest gap 8648 in ONE-35 example. Review checked. ONE-35. Adjacent returns differing first at j straddle boundary e so no intervening hit before backward cut e−jh. ≤2k cuts plus k components, each search sums k intervals. replay/log L6 confirms max and weighted sum.  
**Artifacts:** REVIEW.tsv row 36, steps L36. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L355 REPORT.md ONE-36, sparse.py, sparse_test.py, sparse_test.txt, sparse_demo.py, sparse_demo.txt, outbox.jsonl line 27 | REPORT.md L451. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-037 | ONE-37 Five gaps for two faults**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-36 with k=2. Reflection of two equal arcs caps distinct gaps at five, attained at q=1009 size 11 stride 756 sites 492 and 990. Review checked. ONE-36. Negative common perturbation places all grid samples off endpoints. Reversal pairs equal return lengths. Invariant pieces inject via middle iterate into two fixed points per parity because previous hit fixes excursion. Six pieces force one pair. replay/log L8 direct enumeration.  
**Artifacts:** REVIEW.tsv row 37, steps L37. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L235 REPORT.md ONE-37, gap_search.py, gap_search.txt, sharp.py, sharp.txt, sparse.py, outbox.jsonl lines 27,29 | REPORT.md L459. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-038 | ONE-38 Sharp three gaps per fault**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Under ONE-36 for all positive k except two, threshold one can attain 3k lengths. Five samples per phase suffice at k≥8 by explicit perturbed lattice. Corrects invertibility oversight in initial sketch. Review checked. ONE-36. replay/log L7–13 covers small cases. For k≥8 first two shifts −5,4 coincide only at 9, replaced there by −13,10 distinct mod 9. B divisible by 3 and 5, q at 9 coprime to 23. e differences recover signed offset by nearest multiple of 2k² after scaling, then seed. Wrap noise ≤2 cannot merge multiples of ten.  
**Artifacts:** REVIEW.tsv row 38, steps L38. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L241 REPORT.md ONE-38, sharp.py, sharp.txt, sparse.py, gap_search.py, gap_search.txt, outbox.jsonl lines 28–29 | REPORT.md L467. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-039 | ONE-39 Sparse checks, timing and search shortfall**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. All q≤8 binary cycles and 1500 strided cases passed stated comparisons. For q=10007 five sites and three sizes, dense 1.131–1.145 s versus sparse 0.000373–0.000388 s. Local checker falsely assumed search reached 3k at k=8,9, replaced by construction. No control_outcome returned. Review checked. replay/log L14–22 direct tests passed. sparse_demo.txt at 10007 ranges round as stated. k8,9 finite shortfall replaced by ONE-38, no control_outcome returned.  
**Artifacts:** REVIEW.tsv row 39, steps L39. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1255 REPORT.md ONE-39, sparse.py, sparse_demo.py, sparse_demo.txt, sparse_test.py, sparse_test.txt, gap_search.py, gap_search.txt, gap_more.py, gap_more.txt, sharp_failed.txt, sharp.py, sharp.txt | REPORT.md L477. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-040 | ONE-40 Every-window optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Binary periodic faults, 1≤m≤q samples per pass. Stride m simultaneously minimizes maximal and maximizes minimal visit totals on every k-subset for all windows N. First guaranteed detection within ceil((q−k+1)/m) ticks for k≥1. Review checked. ONE-04. Step m telescopes visit indicators with remainder r extra visits on r sites. Smoothing extreme counts improves both subset extrema. Detection occurs once uncovered sites <k even when m=q.  
**Artifacts:** REVIEW.tsv row 40, steps L40. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L361 REPORT.md ONE-40, fair.py, fair.txt, sparse.py, outbox.jsonl line 30 | REPORT.md L483. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-041 | ONE-41 Shortest balance certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Infinite schedule, d=q/g, h=min(m,q−m)/g, g=gcd(m,q). At h≥2 only windows n=floor(d/h) and n+1 need testing, forcing stride ±h after compression. No shorter maximum horizon works. At h=1 test d, at h=0 automatic. Review checked. ONE-40. Incoming arc covers all slack and overlaps only departing arc. Since 2h<d their difference is connected. New gap forces old neighbor to depart next as newcomer last. Repeating n arcs defeats shorter tests.  
**Artifacts:** REVIEW.tsv row 41, steps L41. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L367 REPORT.md ONE-41/42, fair.py, fair.txt, horizon_search.py, horizon_search.txt, outbox.jsonl lines 30–31 | REPORT.md L491. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-042 | ONE-42 Finite schedule inventory**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-41, h≥2. Balanced compressed words of length L>n through horizon n+1 number 2d·max(0,2n−L)!. At L≤n there are d(L−1)! binom(d−Lh+L−1,L−1). The d and inverse horizon test is sufficient but longer. Review checked. ONE-41. Ordered slack compositions among L gaps times cyclic anchor d and (L−1)! permutations. After t extensions orientation fixed and first min(t,n) departures forced. At t=1 count 2d(n−1)!.  
**Artifacts:** REVIEW.tsv row 42, steps L42. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1261 REPORT.md ONE-42, fair.py, fair.txt, outbox.jsonl line 30 | REPORT.md L501. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-043 | ONE-43 Schedule enumeration and growth limit**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. Unrestricted suffix search interrupted after d=18 as disjoint prefixes grew. Bounded allocation enumeration matched ONE-42 through 2n+1 for d=3..17 and n≤6. No control_outcome returned for local checks. Review context. fair.txt and ONE-42. d17 h5 slack 2 for L3 gives 17·2·6=204 then 68,34. Bounded replacement for interrupted prefix search. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 43, steps L43. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1981 REPORT.md ONE-43, fair.py, fair.txt, sparse.py, horizon_search.py, horizon_search.txt | REPORT.md L515. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-044 | ONE-44 Optimal inspection with arbitrary whole-pass erasures**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Period q, m samples, L fixed passes, 0≤E<L losses, g=gcd(q,m), d=q/g, H=m/g. Starts g floor(id/L) maximize worst distinct coverage simultaneously for every E. Intermediate regime H=ceil(d/L), LH>d, uses balanced path count c and guarantee g[(L−E)(H−1)+c]. Review checked. ONE-41. Sorted gaps telescope for floor starts. Dense separate losses merge by one ceiling slack. Intermediate arbitrary gaps minus H−1 have positive drift R, first crossings partition L into R paths even with negative increments. Prefix span bounded by (l−1)(H−1). Top-c lengths dominate balanced ones, attaining bound even H=1.  
**Artifacts:** REVIEW.tsv row 44, steps L44. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L373 REPORT.md ONE-44, resilient.py, resilient.txt, erase.py, swaps.py, outbox.jsonl lines 32–35 | REPORT.md L519. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-045 | ONE-45 Nonconsecutive erasure obstruction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local case d=13,H=2,L=8,E=2 needs four missed cells even though merged gap and volume give three. Compression correction to earliest sketch in outbox line 32. Review context. ONE-44. R=5 gives parts 2,2,2,1,1. Six survivors cost 6+3=9 cells leaving four. g=6 at q30 makes K7 require four compressed labels. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 45, steps L45. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1267 REPORT.md ONE-45, resilient.py, resilient.txt, outbox.jsonl lines 32–33 | REPORT.md L547. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-046 | ONE-46 Survivor enumeration and dynamic calculation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-44. Maximizing positive excess over merged gaps gives a finite dynamic calculation. 896 exhaustive reduced cases matched, 1694 initial formula checks and 31 shuffle cases recorded. No control_outcome returned for local comparisons. Review checked. ONE-44. Cut at surviving start among E+1. Each transition adds max(0,merged gap−H), closures enumerate all deletion patterns. Sum totients to 10 is 32 times 28 budgets =896 (resilient.txt). erase.txt records 1694. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 46, steps L46. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1273 REPORT.md ONE-46, resilient.py, resilient.txt, erase.py, erase.txt, swaps.py, swaps.txt | REPORT.md L551. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-047 | ONE-47 Cost of detecting any deviation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Deterministic repeatable Boolean probes, known null, fixed nonempty alternative family with finite (j+1)-cover lengths N_j. With b flips and e flagged erasures the adaptive optimum is N_b+b+e and fixed optimum N_(2b+e). Review checked. ONE-44. First e erasures then N_b−1 NO admit some alternative, next b truthful replies fit null. Repeating YES until NO spends ≤b extras before final decision. Fixed transcript splits disagreements.  
**Artifacts:** REVIEW.tsv row 47, steps L47. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L259 REPORT.md ONE-47, feedback.py, feedback.txt, resilient.py, erase.py, outbox.jsonl line 36 | REPORT.md L557. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-048 | ONE-48 Optimal detection in limited batches**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-47, e=0. R≥1 batches always attain adaptive cost through b=2^(2R−1)−2. Supersedes credit-only and constant-six bounds via untouched-column doubling. Review checked. ONE-47. Omitted credit c raises alternative cost to b+1. Otherwise positive c leaves one initially positive column untouched by NO, doubling every full batch. j'=2j+2c iterated R−1 times with c≥2^(R−1)+1 gives 2^(2R−1)−2.  
**Artifacts:** REVIEW.tsv row 48, steps L48. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L379 REPORT.md ONE-48, feedback.py, feedback.txt, outbox.jsonl lines 37–38,40 | REPORT.md L568. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-049 | ONE-49 Matching universal batch lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For singleton Boolean probes of N≥4b+4 sites, null versus exactly b+1 faults, no erasures, b>2^(2R−1)−2, R batches cannot attain optimal N+b tests. Includes two-batch obstruction at seven flips. Review checked. ONE-48. Backward all-NO branch leaves ≤p new sites per trailing batch since varying x forbids fresh duplicates. Y plus unseen and fillers exhausts pair budget. Replacing i by filler costs 2+j_i, forcing j_i'≤2j_i+2. p=2^(R−1)+1 yields repeat cap p(2^R−2)<b. At R2,b7 cap six.  
**Artifacts:** REVIEW.tsv row 49, steps L49. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L385 REPORT.md ONE-49, outbox.jsonl lines 39,41 | REPORT.md L586. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-050 | ONE-50 Feedback checks and fixture correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Exhaustion of b=0..4 on cover lists b+3, 700 seeded trials on 31 sites, full-depth examples through eight batches. No control_outcome returned. Initial fixture used contiguous flips instead of splitting them between batches. Corrected input retained. Review checked. feedback.txt. Multiply (2+n+n(n−1)/2) by sum binom(n+b,i) through b for n=b+3. Gives 8,72,493,2990,16860. Seven budgets times 100. Split flips preserve initial p and force doubling through threshold 32766. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 50, steps L50. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1279 REPORT.md ONE-50, feedback.py, feedback_failed.txt, feedback.txt, resilient.py, erase.py | REPORT.md L604. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-051 | ONE-61 Exhausting remote aliases**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-59 on unit rate and phase square. Exactly two count regions, closures exchanged by (a,b)↦(1−a,12/13−b), with actual lower-closed and upper-open inequalities. Finite clipping through 32 and block extension through N. Review checked. ONE-60. global_grid.py and global_grid.txt. Lower boundaries permit small positive perturbation in both parameters, preserving strict uppers. Vertex-time corner bounds extend by separate affinity. Width <2/13 prevents skipping to another same-output lift. Reflection swaps 1,11 and 3,9 then reapply endpoint rules.  
**Artifacts:** REVIEW.tsv row 51, steps L51. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L421 REPORT.md ONE-61, global_clock.py, global_pre.txt, global_grid.py, global_grid.txt, polygon.py, drift.py | REPORT.md L773. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-052 | ONE-62 Minimum fractional register sizes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM in ONE-59 example. Minimum independent summed parameter widths 115 binary, 74 ternary, 36 decimal by vertical strip grid counting on both orientations. Review checked. ONE-61. replay/clockcheck.py and clocks.log L7–9 enumerate bounding rectangle grid points on every split at winning totals. Unique hits strict interior and at least one numerator odd or nonmultiple of radix in each coordinate, so nested shorter grids impossible.  
**Artifacts:** REVIEW.tsv row 52, steps L52. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L427 REPORT.md ONE-62, registers.py, registers.txt, global_grid.py, global_grid.txt, register_test.py, register_test.txt, outbox.jsonl lines 51–52 | REPORT.md L781. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-053 | ONE-63 Least accumulator modulus**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-59. The full trace is reproduced by increment 627013566048 and initial state 89043803232 modulo 1513744654945. No smaller denominator enters even the open rate projection of four necessary constraints in either orientation. Review checked. ONE-61,67. replay/clocks.log L6,15. Open count −floor(−dH)−floor(dL)−1 summed to Q−1 is zero. Winning clock interior. Mirror preserves denominators.  
**Artifacts:** REVIEW.tsv row 53, steps L53. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L223 REPORT.md ONE-63, modulus.py, modulus.txt, clock_certificate.py, certificate.txt, global_grid.py, global_grid.txt, outbox.jsonl line 52 | REPORT.md L791. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-054 | ONE-64 Least immediate period**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-59 allowing arbitrary stored word repeated from tick zero. Minimum period 994309609247 by prefix matching and phase interval counts. Review checked. ONE-63. replay/clocks.log L1–4. Mesh <1/13 excludes distant shifts, since first zero arc retains ≤1/26 overlap for shifts [2/13,1/2]. Dyadic minimum overlap bands give just shifts 1,25,−4 in Q units. Only last survives exact overlap.  
**Artifacts:** REVIEW.tsv row 54, steps L54. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1303 REPORT.md ONE-64, replay.py, replay.txt, drift.py, global_pre.txt, lasso.py, lasso.txt, outbox.jsonl line 52 | REPORT.md L801. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-055 | ONE-65 Minimal autonomous state count**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-59. Deterministic single-successor single-output states, no external counter. Minimum 746528853616 states attained by 119515287568 startup states and 627013566048 cycling states. Two boundary margins exclude a longer repeated suffix. Review checked. ONE-64. replay/clocks.log L5. Residues Q−9 and 6 in scaled edge lattice forbid a nonzero grid shift at J−1. p²=−1 mod Q gives +1 unit lag shift at J, zero summed crossings. First state repetition forces equal suffix by determinism.  
**Artifacts:** REVIEW.tsv row 55, steps L55. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L433 REPORT.md ONE-65, lasso.py, lasso.txt, replay.py, clock_certificate.py, certificate.txt, outbox.jsonl line 53 | REPORT.md L809. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-056 | ONE-66 Clock controls and equality correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local equality case incorrectly used ceil minus one in initial vertex oracle. Fixed nonpositive branch. Random 500 draws including constant skips, 360 grid checks and five direct suffix comparisons retained. Review context. drift_test_failed.txt and REPORT.md ONE-66. At exact integer equality ceil−1 differs from floor. Nonpositive branch restores it. Suffix length 30 outside implementation mesh. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 56, steps L56. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1309 REPORT.md ONE-66, polygon.py, polygon_before.txt, polygon.txt, drift_test.py, drift_test_failed.txt, drift_test.txt, register_test.py, register_test.txt, lasso.py, lasso.txt | REPORT.md L819. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-057 | ONE-67 Projection by pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, geometry. A finite feasible family of lifted half-open affine strips with bounded rate projection needs ≤4 ticks for the same open rate interval by comparing every lower with every upper line. Review checked. Finite max lower < min upper iff every ordered pair passes. Open bounded endpoints each attained by one pair of constraints, no additional phase box assumed.  
**Artifacts:** REVIEW.tsv row 57, steps L57. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1315 REPORT.md ONE-67, outbox.jsonl line 54, REPORT.md ONE-63 | REPORT.md L837. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-058 | ONE-68 Sharp five-contact upper bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, lattice geometry. A finite feasible lifted strip list with minimum integer modulus M and rate and initial phase in [0,1) needs ≤5 ticks to certify M. Parity yields six, superseding the preliminary seven, then the empty polytope width theorem excludes six. Review checked. Uses cited Howe width-one theorem. Strict relaxation keeps private contacts. Homogenized boundary segments primitive, every other intermediate lattice point violates exclusion. Parity limits to eight vertices. Six contacts require two empty parallelograms. Opposite origin vertex must be optimum by additivity. Choose signs of other layer edges matching coefficients of U, forcing exposing functional positive on U, impossible.  
**Artifacts:** REVIEW.tsv row 58, steps L58. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L229 REPORT.md ONE-68, outbox.jsonl lines 54–56, REPORT.md ONE-69 | REPORT.md L845. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-059 | ONE-69 Five private witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted enumeration. Specified unequal bins at ticks 0,4,8,9,11 require all five to certify modulus 46 even on fixed lifts. Exhausted normalized smaller clocks. Review checked. replay/clockcheck.py and clocks.log L10–14. All smaller triples excluded even modulo seven. Private mismatches exactly singleton indices 0 through 4. Combined with ONE-68 sharp.  
**Artifacts:** REVIEW.tsv row 59, steps L59. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1321 REPORT.md ONE-69, hunt.py, hunt.txt, verify5.py, verify5.txt, five.py, five.txt, five_check.py, five_check.txt, outbox.jsonl line 56 | REPORT.md L859. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-060 | ONE-69a Boundary conversion**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local conversion admitted modulus 25 even after adding 2/5. Moving 761/1000 down to 7605/10000 repairs the witness in ONE-69. Review context. 35/46 is between .7605 and .761 while 19/25 is below both. Boundary change separates readings. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 60, steps L60. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2191 REPORT.md ONE-69a, five_before.txt, five_mid.txt, five.py, five.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-061 | ONE-70 One-bit linear certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, clock inference. Gate [0,1/N), rate 1/N from zero, N ticks without turns need 1+floor(N/2) labels for minimum modulus when N≥3, one when N=2. Local multiple checks through 64. Review checked. Every smaller period has last positive multiple ≥ceil(N/2). Rate 1/j repeats uniquely there. Zero needs constant-zero witness modulus two only for N≥3. N=2 tick one alone.  
**Artifacts:** REVIEW.tsv row 61, steps L61. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1327 REPORT.md ONE-70, five_check.py, five_check.txt, outbox.jsonl line 57 | REPORT.md L873. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-062 | ONE-71 Sparse equal bins attain five**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted enumeration. K=61, ticks 2,4,5,7,9 of (54,78,83) need all five to certify minimum 83 on fixed lifts and on residues. Exhaustive smaller grid. Review checked. replay/clocks.log L16 exhaustive normalized triples below 83 and five single mismatch lists even retaining lifts. Thus ONE-68 sharp for sparse uniform bins.  
**Artifacts:** REVIEW.tsv row 62, steps L62. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1333 REPORT.md ONE-71, uniform.cpp, uniform, uniform.txt, uniform_check.py, uniform_check.txt, outbox.jsonl line 58 | REPORT.md L879. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-063 | ONE-71a Oversized mask**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local candidate generator used an unsafe shift at the upper range. ONE-71 caps n at 61 and checks independently. Review context. Unsafe bit shift invalidates lead search, capped replacement independent of exhaustive clockcheck.py verification of ONE-71. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 63, steps L63. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2197 REPORT.md ONE-71a, uniform_unsafe.txt, uniform.cpp, uniform.txt, uniform_check.py, uniform_check.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-064 | ONE-71b Sparse binary maximum**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. Restricted seeded search with two equal bins found at most four required lifted ticks. Whether five are needed remains open. Review context. Restricted binary search supplies no exclusion beyond searched range. ONE-68 caps lifted count at five. Need fifth private witness or universal four bound. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 64, steps L64. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1993 REPORT.md ONE-71b, binary.cpp, binary, binary.txt. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-065 | ONE-72 Four lifted readings preserve the cell**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, affine digitization with SAM example. Every realizable consecutive floor(B+iA) record of finite positive length needs ≤4 ticks to preserve every real solution by the mirror argument. Four needed even for minimum modulus at K=7, (4,1,11). Review checked. ONE-67. At reduced slope tie the minimal fraction <1/q. Mirrored index exists because i<q and i+q present. Earlier competing lower would hit mirrored upper simultaneously. Negate strict interiors for upper. replay/clocks.log L17 verifies four indispensable.  
**Artifacts:** REVIEW.tsv row 65, steps L65. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L439 REPORT.md ONE-72, consecutive.py, consecutive.txt, consecutive_fast.py, consecutive_fast.txt, ladder.py, ladder.txt, outbox.jsonl line 58 | REPORT.md L883. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-066 | ONE-73 Logarithmic selection without turns**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed with SAM floor_sum. For consecutive N≥2 real clock readings in K≥2 equal bins, ≤2+c ceil(log₂(N−1)) labels force the whole record, c=6 binary or 4 otherwise. Constant record requires ≥log_(2K) N. Finite tests at K=2,3,4,7 for lengths 3,6,10,17,33 through modulus 15. Review checked. ONE-72. Normalized increments determined by residues. Binary first carry guard fixes sign via predecessor and parity increment. Pigeonhole difference plus half-bin shift breaks full agreement as subgroup reaches distance ≥1/3 from center.  
**Artifacts:** REVIEW.tsv row 66, steps L66. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L217 REPORT.md ONE-73, ladder.py, ladder.txt, outbox.jsonl lines 59–61 | REPORT.md L897. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-067 | ONE-74 Compile a trillion readings from 138**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For positive modulus m rational reference and consecutive N≥2 readings in K≥2 equal bins, Euclidean crossing recursion costs O((1+log m)log N) levels plus O(log² N) floor_sum guard calls. The indicated binary example uses 138 labels for N=10^12. 1200 seeded comparisons matched. Review checked. ONE-73. Crossing floor((d−j)/s)=−x_j by strict left and closed right constraints. Euclidean denominator descent terminates, common carry sign supports prefix bisection. replay/long.json 138 labels.  
**Artifacts:** REVIEW.tsv row 67, steps L67. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L445 REPORT.md ONE-74, jump.py, jump.txt, jump12.json, ladder.py, outbox.jsonl line 62 | REPORT.md L913. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-068 | ONE-75 Exact horizon for one added label**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, affine digitization. Given normalized consecutive lifted prefix through t≥1 the largest universal horizon for one residue to determine its lift is t ceil(K/2) for K≥3, floor(3t/2) for oriented K=2 and t≥2, or 2 at binary t=1. Sharp constructions and binary search over prefixes through t=37. Review checked. ONE-73. r chunks give difference ≤2r−2. Binary difference two forces common prefix periods i,i+1 hence constant increments when 2i≤t. At t=2 sharp pair gives lifts 3,1 at j4. t1 fails first at 3.  
**Artifacts:** REVIEW.tsv row 68, steps L68. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L451 REPORT.md ONE-75, ambiguity.py, ambiguity.txt, halfjump_check.py, halfjump_check.txt, outbox.jsonl line 63 | REPORT.md L929. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-069 | ONE-76 73 binary samples force a trillion**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Consecutive constant-rate clocks with K≥2 equal bins, N≥1, need Θ(1+log N/log K) selected labels in the worst case to force all readings. At most two support ticks exceed midpoint. Reference (1414213562373,31,3201000000001) at N=10^12 needs at most 73 binary labels. Compared through modulus 12 on six alphabets and four lengths. Review checked. ONE-72,74,75. At tie earlier index <q so <h/2. Apply to prefix ending at last support since same feasible set. Two new supports suffice when t≥s/2. replay/short.jsonl returns 73,58,57,37,21.  
**Artifacts:** REVIEW.tsv row 69, steps L69. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L457 REPORT.md ONE-76, halfjump.py, halfjump.jsonl, halfjump_check.py, halfjump_check.txt, halfjump_initial.py, halfjump_initial.jsonl, jump.py, ladder.py, outbox.jsonl lines 64–65 | REPORT.md L939. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-070 | ONE-77 Finite constant-word criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. In K≥2 equal bins through h≥1, sampled zeros force the full zero record iff endpoints included and no reduced a/d with 2≤d≤h puts the samples in an arc of floor((d−1)/K) steps modulo d. Spread minimization reduces real alternatives to ties. Review checked. Endpoint omission permits slow drift. Minimal spread has tied extrema on at least one side, denominator divides tick difference. Integral minimizer would force proportional lifts. Conversely period d≤h visits full residue set, defeating full match even at d=K=2 by strict width.  
**Artifacts:** REVIEW.tsv row 70, steps L70. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1339 REPORT.md ONE-77, constant.py, constant.txt, array_check.py, array_check.txt, outbox.jsonl line 66 | REPORT.md L957. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-071 | ONE-78 Fewer samples for a longer recording**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted exact enumeration. Binary zero records through 17 and 20 need respectively seven and six samples. Exact minima through h=44,49,40 at K=2,3,4. At 17 all 1820 six-site choices including endpoints covered by 75 alternatives. Review checked. ONE-77. array.py and array.log independently hit every rational counterarc via recursive branching on an uncovered mask. All 133 minima agree. At h17 choose 4 from 16=1820, parent array_check.txt reports 75 witnesses.  
**Artifacts:** REVIEW.tsv row 71, steps L71. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L463 REPORT.md ONE-78, constant.py, constant.txt, array_check.py, array_check.txt, outbox.jsonl line 66 | REPORT.md L967. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-072 | ONE-79 Multiplicative reach**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For K≥2 equal bins, constant forcing arrays of positive horizons h,g compose by union after multiplying second array by h. Repeating r-site array n≥1 times needs 2+n(r−2) labels, correcting earlier count. Binary factor 20^(1/4). Review checked. ONE-77. First block fixes affine turn trend leaving <1 bin displacement per h. Same progression residues then force equal residual lifts since K≥2. Two shared endpoints give cost r−2 each scale.  
**Artifacts:** REVIEW.tsv row 72, steps L72. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1345 REPORT.md ONE-79, outbox.jsonl lines 66–67, constant.txt, array_check.py, array_check.txt | REPORT.md L973. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-073 | ONE-80 Packing charges pair distances**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, geometry. Every d+2 distinct sites through h≥1 forcing constant output on K≥2 equal bins obey (d+1)h≤sum of pair distances≤(2K)^d by packing the projected cube. Three sites attain h=K. Review checked. ONE-77. Primitive t permits quotient lattice. Overlapping translated projected cubes create nonaffine integer turns with spread <1/K. Complementary minors are pair distances by unimodular expansion. Endpoint contributions alone give (d+1)h.  
**Artifacts:** REVIEW.tsv row 73, steps L73. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L469 REPORT.md ONE-80, outbox.jsonl line 66, array_check.py, array_check.txt | REPORT.md L979. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-074 | ONE-81 Consecutive pair array**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For K≥2 congruent to 2 modulo 3, sites 0,2K−2,2K−1,2K(2K−1)/3 force equal-bin zero record through last site. Checked all such K through 20. Review checked. Middle readings agree on turn because real slope magnitude <1 bin. Turn one would require l strictly between (2K−1)/3 and (2K+2)/3 consecutive integers. At K2 sites 0,2,3,4 work.  
**Artifacts:** REVIEW.tsv row 74, steps L74. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1351 REPORT.md ONE-81, outbox.jsonl line 67, array_check.py, array_check.txt | REPORT.md L991. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-075 | ONE-82 Sharp asymptotic constant reach**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, sampling. Fixed d≥1, K equal bins tending to infinity. Maximum horizon forced by d+2 samples for zero record is asymptotic to (2K)^d/(d+1). Construction for d≥2 uses M=(d+1)floor((2K−3d−4)/(d+1))≥2(d+1) with h=M^d/(d+1). Review checked. ONE-80. Relations give integer n with sum divisible by d+1. Diameter <M+3d+2<2K leaves only one nonzero sign of unit magnitude so sum zero forces n=0. Recurrence fixes turns up to proportionality, gcd one makes slope integral. h=M^d/(d+1).  
**Artifacts:** REVIEW.tsv row 75, steps L75. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L475 REPORT.md ONE-82, outbox.jsonl line 68, array_check.py, array_check.txt | REPORT.md L1001. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-076 | ONE-82a Array domain guard**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local example (10,3) tripped s≥2 as s=1. Changed to (11,3) in ONE-82. Review context. ONE-82. floor((20−9−4)/4)=1 violates s≥2. K11 gives 2. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 76, steps L76. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2203 REPORT.md ONE-82a, array_failed.txt, array_check.py, array_check.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-077 | ONE-83 Centered verification schedule**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Any realizable consecutive K≥3 equal-bin word through h≥1 is forced by ≤floor(log_{ceil(K/2)} h)+6 samples via centered powers and four supports. Also a constant array for floor(K/2) plus supports suffices for K≥4. Review checked. ONE-72. Power recurrence error diameter 2r−2<K. Centering bounds extrapolation weights by r≤K−1. Shifted difference at supports bounded in bin units by max(1,K/floor(K/2)−1)≤K−1. replay/centered.jsonl.  
**Artifacts:** REVIEW.tsv row 77, steps L77. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L481 REPORT.md ONE-83, centered.py, centered.jsonl, centered_check.py, centered_check.txt, jump.py, ladder.py, outbox.jsonl lines 69–70 | REPORT.md L1023. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-078 | ONE-84 Fifty-five binary readings**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. On oriented binary consecutive words the first change after p steps allows backward selection through t=ceil((s+p+1)/2) for last support s>p+1. Same trillion-tick case as ONE-76 uses 55 labels. Finite checks through modulus 12 on six bin counts at four lengths. Review checked. ONE-75. Required periods force 2t−j identical initial increments, impossible once ≥p+1. Fallback when t=s via ONE-75. replay/centered.jsonl and centered.log give 55 and 24 finite comparisons.  
**Artifacts:** REVIEW.tsv row 78, steps L78. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L487 REPORT.md ONE-84, centered.py, centered.jsonl, centered_check.py, centered_check.txt, jump.py, ladder.py | REPORT.md L1035. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-079 | ONE-85 Blind reading in logarithmically many queries**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Unknown real clock, random access to N≥2 consecutive labels in K≥2 uniform bins. Centroid support queries reconstruct all labels in O(log N) queries uniformly in K. Binary trillion case uses 107. Cross-checks on the normalized family of ONE-87. Review checked. ONE-72,75,86. Polygon lift range consecutive by convexity. True full cell contains triangle area ≥1/(2(N−1)^3) by integer line determinants. Each mismatch excludes original centroid even after successful cuts. replay/blind.jsonl confirms 107 binary with 49 failures.  
**Artifacts:** REVIEW.tsv row 79, steps L79. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L7 REPORT.md ONE-85, blind.py, blind.jsonl, blind_check.py, blind_check.txt, jump.py, ladder.py, outbox.jsonl line 71 | REPORT.md L1043. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-080 | ONE-86 Centroid area guarantee**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, plane geometry. A half-plane excluding a convex polygon centroid keeps at most 5/9 of positive area by slice comparison. Used to bound failed predictions in ONE-85. Review checked. Slice concavity orders positive-side surplus before deficit at equal mass. Moment balance bounds left tail by inside deficit. Triangle total 9cf(0)/8 versus right cf(0)/2 yields 4/9 removed. Equality for triangle.  
**Artifacts:** REVIEW.tsv row 80, steps L80. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1357 REPORT.md ONE-86, blind.py, blind.jsonl, outbox.jsonl line 71 | REPORT.md L1065. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-081 | ONE-97 Bounded forecast and phase-zero crossing**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For fixed uniform K≥2, N≥2 and modulus bound M, extremize ONE-95 over 2K classes by one coefficient increase per extremum. Seven-bin trillion case at original bound departs exactly at 1142919862147. Exhaustive comparisons for four K, four N through modulus 12. Review checked. ONE-91,95. Left departure monotone in β/γ and right in α/γ, so spare K steps go to just one coefficient. replay/forecast_check.txt validates four K, four lengths and phase-zero tick by signed crossing split.  
**Artifacts:** REVIEW.tsv row 81, steps L81. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L547 REPORT.md ONE-97, forecast.py, forecast.txt, forecast_check.py, forecast_check.txt, blind.jsonl, fibers.py, physical.py, period.py, jump.py, ladder.py | REPORT.md L1195. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-082 | ONE-98 Infinite mean prediction lifetime**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. Uniform area on a fixed lifted cell of area A, N≥2. Survival through H equals (1/(D+lq)+1/(E+rq))/(2q² A) ∼1/(q² A H). Almost sure departure but infinite mean. Example 00011. Review checked. ONE-96. Triangle height factor D→D+lq gives area ratio D/(D+lq); right analogous. Both denominators H+O(1), so harmonic tail nonintegrable. At q3,A=1/12 constant 4/3.  
**Artifacts:** REVIEW.tsv row 82, steps L82. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L553 REPORT.md ONE-98, outbox.jsonl line 77, forecast.py, forecast.txt | REPORT.md L1213. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-083 | ONE-99 Finite conditional mean**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. Fixed K≥2 and lifted cell from N≥2 readings. Uniform integer clock triples through M on this lift conditioned to depart have mean waiting time log(M)/(q² A)+O(1) by uniform boundary counts. Review checked. ONE-98. Bounded perimeter uniformly gives O(M²) cumulative lattice discrepancy against Θ(M³). Central segment same error. γ≥1 caps delay by M+O(1), hence cumulative normalized error bounded. Conditioning removes infinite atom.  
**Artifacts:** REVIEW.tsv row 83, steps L83. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1369 REPORT.md ONE-99, REPORT.md ONE-91, ONE-95, ONE-98 | REPORT.md L1223. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-084 | ONE-100 All available time-indexed probes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_sum composition. Given finite lifted population with phase spread below one at both interval ends, sorted neighbors and crossing times enumerate all observable partitions. For the 28 binary clocks through modulus 3201000000001 after the trillion prefix, 10 nonconstant partitions through tick 10^15−1 distinguish 11 infinite futures. Review checked. ONE-93. Affine differences bounded at endpoints bound spread everywhere. Unit spread makes adjacent floor jumps indicators. replay/probe.txt four intervals, ten cuts, 11 column classes, horizon beyond periodicity bound.  
**Artifacts:** REVIEW.tsv row 84, steps L84. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L559 REPORT.md ONE-100, probe.py, probe.txt, forecast.py, fibers.py, physical.py, period.py, jump.py, ladder.py, blind.jsonl, outbox.jsonl line 78 | REPORT.md L1231. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-085 | ONE-101 Four adaptive versus ten fixed**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Same population and horizon as ONE-100. Ten private pairs force ten fixed readings. Chronological four suffice and are optimal by earliest deadline 3654308251468. Restricting probes to first occurrences needs five. Replayed all 28 physical clocks. Review checked. ONE-100. Private pairs require all ten masks. Eleven leaves demand depth four. replay/chronology.txt and timeline_check.txt verify chronological tree through 3654308251468 and all physical transcripts. First-occurrence restriction requires separate decision tree.  
**Artifacts:** REVIEW.tsv row 85, steps L85. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L565 REPORT.md ONE-101, probe.py, probe.txt, probe_policy.py, probe_policy.txt, chronology.py, chronology.txt, timeline_check.py, timeline_check.txt, outbox.jsonl line 78, entropy inputs and returns in ONE-102 | REPORT.md L1237. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-086 | ONE-102 Entropy-optimal probe loses earliest finish**  
**Status:** Unconditional  
**Summary & key equation(s):** SLC-assisted. Uniform physical prior in ONE-100, GEN5_ENTROPY at 192 bits. Earliest, best individual and future entropies 0.519579839131, 0.682908104700, 2.304619384821 nats. Waiting for best loses four pairs by the earliest deadline. No controls declared. Review checked. ONE-100. Increasing binary entropy up to half picks 6/14. replay/timeline_check.txt L3 identifies four lost pairs. Duck 2.3.5 core 0.11.3 GEN5_ENTROPY 192 bits FOUR_REVIEW_{EARLY,LATE,FUTURE}, corresponding {EARLY,LATE,FUTURE}.submitted.json and .return.json give 0.519579839131,0.682908104700,2.304619384821. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 86, steps L86. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L571 REPORT.md ONE-102, probe.py, probe.txt, probe_policy.py, probe_policy.txt, timeline_check.py, timeline_check.txt, outbox.jsonl line 78, ONE_EARLY EARLY.json EARLY.submitted.json EARLY.return.json, ONE_LATE LATE.json LATE.submitted.json LATE.return.json, ONE_FUTURE FUTURE.json FUTURE.submitted.json FUTURE.return.json | REPORT.md L1258. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-087 | ONE-103 Four fixed probes finally catch up**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For the ONE-100 binary population starting at tick 10^12 four fixed readings first distinguish the 11 infinite futures at tick 720096377071838102901398. Exact fixed-budget frontier through ten probes checked independently by pair cover. Review checked. ONE-104. replay/circular_check.txt checks all 55 pair requirements by branching on a remaining pair. At four readings first 60 masks fail, 61 succeed at 720096377071838102901398. Earlier equivalent masks suffice for fixed times.  
**Artifacts:** REVIEW.tsv row 87, steps L87. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L211 REPORT.md ONE-103, circular.py, circular.txt, circular_check.py, circular_check.txt, probe.py, probe.txt, outbox.jsonl line 79 | REPORT.md L1272. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-088 | ONE-104 Relative crossings suffice**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For finite rational affine bin lines and finite integer times, sweep pairwise integer difference crossings. Each cyclic gap counts one translated probe pattern by floor_sum. 109 intervals, 89 nonconstant binary masks through 10^24−1 in ONE-103. Direct check on 200 seeded populations. Review checked. ONE-100. Pairwise integer crossings stabilize fractional order up to fixed offsets. Cyclic adjacent floor differences telescope to one, including all-equal case. replay/circular.txt and circular_check.txt verify 109 intervals,89 masks and 200 signed cases.  
**Artifacts:** REVIEW.tsv row 88, steps L88. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L577 REPORT.md ONE-104, circular.py, circular.txt, circular_check.py, circular_check.txt, probe.py, probe.txt, outbox.jsonl line 79 | REPORT.md L1295. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-089 | ONE-104a Signed time reindexing**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM composition. No control_outcome returned. Local negative-length ValueError on signed time tests. Reindexed first in probe.py by adding slope times start to intercept. Corrected in ONE-104. Review context. ONE-104. Write t=L+i and absorb aL into intercept before floor_sum. Avoids negative length for negative L. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 89, steps L89. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2209 REPORT.md ONE-104a, circular_failed.txt, probe.py, circular.py, circular_check.py, circular_check.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-090 | ONE-105 Exact four-site maxima**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For uniform K=2..50 and constant zero words, exhaustive tied-pair tests give maximal last tick with four fixed samples. At K=50 h=3300, 18 maximizing arrays up to reversal. Review checked. ONE-77,80. Three endpoint charges plus interior gap c impose 3h+c≤4K². At tied pair translate to zero. Remaining representatives within ±L must also differ by ≤L. four_ticks.py loops all such pairs incl nonprimitive fractions. four_ticks.txt final row 3300 and 18.  
**Artifacts:** REVIEW.tsv row 90, steps L90. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1375 REPORT.md ONE-105, four_ticks.py, four_ticks.txt, REPORT.md ONE-77–82 | REPORT.md L1305. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-091 | ONE-106 Unbounded waiting advantage with four clocks**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted construction. For h≥33 divisible by three, four clocks of modulus 2h², start 0, increment h+k for k=0..3 and two uniform bins, optimal two-probe adaptive deadline is 2h−1 and fixed deadline h²/3+h−2. Fixed checks through h=300 by threes. Review checked. ONE-107. k0,1 agree through 2h−2. First new balanced nonthreshold split needs s(h+3)≥h², giving h−2 by division. replay/family.txt confirms through 300.  
**Artifacts:** REVIEW.tsv row 91, steps L91. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L205 REPORT.md ONE-106, family.py, family.txt, outbox.jsonl line 80 | REPORT.md L1311. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-092 | ONE-107 Linear versus quadratic deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted construction. m=2^b,b≥2, h≥2m² integer, same family. Optimal b-probe adaptive finish T(b,m−1) for b≥3, 2h−1 for b=2. Fixed needs spread above one and finishes by h² when m divides h. Tested b≤11 at h=3m². Review checked. Threshold order decreases per block so all higher path needs b blocks. Delayed cut 1 only affects all lower path. Fixed b cuts give b+1 transcripts until spread exceeds one. h divisible by m makes dyadic baseline even. replay/family.txt.  
**Artifacts:** REVIEW.tsv row 92, steps L92. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L583 REPORT.md ONE-107, family.py, family.txt, outbox.jsonl line 80 | REPORT.md L1319. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-093 | ONE-108 Partial block chronological capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted finite decision trees. Offset 1/(2h) bin, m≥2, integer h≥2m², ceil(log₂ m)≤d≤m−1. First feasible block B minimal with sum_{i≤B} binom(d,i)≥m. Rank of first remaining weight-B leaf determines exact deadline. Checked all m≤16 and computed 10^100 candidates at d=400. Review checked. ONE-107. Higher answer consumes current block. Lex ordered padded leaves have weight ≤B. Retain earliest light leaves by deleting earliest surplus heavy leaves, maximizing last block threshold. replay/blocks.txt.  
**Artifacts:** REVIEW.tsv row 93, steps L93. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L589 REPORT.md ONE-108, blocks.py, blocks.txt, outbox.jsonl line 81 | REPORT.md L1331. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-094 | ONE-109 Exact fixed-probe deadline constants**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted exhaustive finite geometry. For zero-start family ONE-107 m=2^b and fixed budget b=2..6, optimal deadline/h² tends to 1/3,1/3,1/3,5/18,5/19 respectively with O(1/h) normalized error. Pattern realization checks at h=5m²,10^10. Review checked. ONE-89. Trial intercept sweeps one bin at excess slope 2/h to 4/h, rounding cost <2/h. replay/masks.py independently reproduces all 3487 balanced lower endpoints by Farey chamber mediants. balanced.cpp halves one child since parent balanced. balanced.txt cutoff 1350/1351.  
**Artifacts:** REVIEW.tsv row 94, steps L94. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L595 REPORT.md ONE-109, alphabet.py, alphabet.txt, balanced.cpp, balanced, balanced64.txt, balanced.txt, alphabet_check.py, alphabet_check.txt, outbox.jsonl line 82 | REPORT.md L1345. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-095 | ONE-109a Python bisection search stopped**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local Python search was interrupted after listing 3487 candidates at b=6 for cost. C++ replacement completed b=6 in ONE-109. Review context. ONE-109. Interrupted Python depth search supplied list only. C++ retained population-count recursion completes. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 95, steps L95. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2215 REPORT.md ONE-109a, alphabet.py, alphabet.txt, balanced.cpp, balanced, balanced64.txt, balanced.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-096 | ONE-110 Dyadic pair observation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ordered binary tests. For b=2..6,m=2^b and b probes with slope and offset on the 1/m grid, slopes in (0,1/2], exhaustive minimum maximum numerators are 2,3,6,9,17. Half-bin offsets recur at b=6. Review checked. ONE-109. Grid masks normalized by phase mod one. After d splits next mask must hit each part in m/2^(d+1) points, sufficient inductively. replay/dyadic.txt numerators 2,3,6,9,17.  
**Artifacts:** REVIEW.tsv row 96, steps L96. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1381 REPORT.md ONE-110, dyadic.py, dyadic.txt, alphabet.py | REPORT.md L1372. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-097 | ONE-111 Four separated bits from two quadrant pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For every b≥5 the 2^b ordered inputs are distinguished by b binary floor tests of slope at most 1/4+2^(−b), via complementary quadrant sums. Exhaustive through b=16 and 12 seeded tests each at 32,128,512. Review checked. ONE-109. Fractional arguments on step 2/m sum modulo one to 1−2/m, too small individually to carry twice. Thus U+V=k−1. Low odd bit and bit b−2 determine carry, leaving bit2 and top. replay/quarters.txt.  
**Artifacts:** REVIEW.tsv row 97, steps L97. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L601 REPORT.md ONE-111, quarters.py, quarters.txt, dyadic.py, dyadic.txt, outbox.jsonl line 83 | REPORT.md L1376. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-098 | ONE-112 Seven dyadic bits**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For 128 ordered inputs and seven parity floor tests with slopes multiples of 1/128, exact minimum maximum nonnegative slope 33/128. All 924 balanced masks through numerator 32 exhausted. Upper bound ONE-111. Review checked. ONE-111. Intercept restricted to grid by flooring 128 times intercept. dyadic7.cpp checks all balanced offsets and recursively filters each child at half size, complement automatic. dyadic7.txt 924 patterns, no solution.  
**Artifacts:** REVIEW.tsv row 98, steps L98. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1387 REPORT.md ONE-112, dyadic7.cpp, dyadic7, dyadic7.txt, quarters.py, quarters.txt | REPORT.md L1390. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-099 | ONE-113 Off-grid seventh width**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Seven binary floor probes, 128 ordered inputs, nonnegative slopes strictly below 1/4 yield 9701 balanced masks. All root ranges exhausted without a perfect seven-mask selection, hence infimum at least 1/4. Review checked. ONE-109. replay/masks.py and masks.log independently recover all 9701 masks and exact candidate counts at 16+2523+2559 retained roots. limit7.cpp prunes only when reversal decreases minimum index. replay/limit7review.cpp adds a pair XOR popcount 64 filter necessary by bisection. Every DFS node count matched in replay/limit7pilot.txt, limit7even.txt, limit7odd.txt. At equality small negative slope perturbation after intercept interiorization preserves word.  
**Artifacts:** REVIEW.tsv row 99, steps L99. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1393 REPORT.md ONE-113, alphabet.py, limit7.py, limit7.txt, limit7.cpp, limit7, limit7pilot.txt, limit7even.txt, limit7odd.txt | REPORT.md L1394. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-100 | ONE-114 A random clock remembers half**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, geometric probability with SAM checks. Independent uniform rate and start, N≥2 consecutive uniform K≥2 labels. Shortest increment period Q_N has exact mean N/2. Increase from q to s>q has probability 1/(qs(s−q)) iff s≤N<q+s and gcd(q,s)=1. Matched all transitions through N=21. Review checked. ONE-95,96. Left area loss 1/(2qDs) doubles by reflection. Farey insertion replaces 1/(qs) by 1/(q(q+s))+1/(s(q+s)), preserving 1/2 increment from N2. replay/periodlaw.txt through 21.  
**Artifacts:** REVIEW.tsv row 100, steps L100. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L193 REPORT.md ONE-114, periodlaw.py, periodlaw.txt, period.py, jump.py, ladder.py, outbox.jsonl line 85 | REPORT.md L1398. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-101 | ONE-115 Second moment and change frequency**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Under ONE-114, E Q_N²=sum_{k<N}(N−k)φ(k)/k over positive k. Expected number of increases through X is log²(X)/(2ζ(2))+O(log X). Finite second moments checked through N=21. Review checked. ONE-114. Multiply jump probability by s²−q², each endpoint has φ(k) partners. Full lifetimes bracketed by s≤X/2 and s≤X. Möbius diagonal subtraction changes only bounded part. replay/periodlaw.txt.  
**Artifacts:** REVIEW.tsv row 101, steps L101. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L607 REPORT.md ONE-115, periodlaw.py, periodlaw.txt, period.py, REPORT.md ONE-114 | REPORT.md L1416. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-102 | ONE-115a Double-counted initial second moment**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. First local assertion added one to a formula already including Q₂² and failed at N=2. Corrected in ONE-115. Review context. Initial k1 term already contributes 1 at N2. Extra constant removed. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 102, steps L102. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2221 REPORT.md ONE-115a, periodlaw_failed.txt, periodlaw.py, periodlaw.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-103 | ONE-116 Exact period distribution**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted geometry. Under ONE-114, sum f_N(q,D)/(q²D) over 1≤D<N coprime to q gives P(Q_N=q) with the contact count of REPORT. Exact cell checks through N=21 and normalized moments at powers of two 32..512. Review checked. ONE-114. Overlap of [0,q) with [N−q−D,N−D) gives tent. Neither contact repeats for j≥N−q and j<q−D, remove positive length. q1 contributes 1/(N−1). replay/periodlaw.txt.  
**Artifacts:** REVIEW.tsv row 103, steps L103. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L613 REPORT.md ONE-116, periodlaw.py, periodlaw.txt, period.py, jump.py, ladder.py, outbox.jsonl line 84 | REPORT.md L1430. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-104 | ONE-117 Limiting period density**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. Under ONE-114, Q_N/N converges in law on (0,1) with density [(1−2x)log|1−2x|−2(1−x)log(1−x)]/(ζ(2)x²), continuous convention at x=1/2 and second moment 1/(2ζ(2)). Review checked. ONE-116. q small gives D>N/2, D small gives q>3N/8 and tent minus overlap ≤2D. Hence truncation error linear in discarded widths. Integrate ramp terms using ∫(y−a)/y=y−a log y. Odd first term integrates to zero about 1/2.  
**Artifacts:** REVIEW.tsv row 104, steps L104. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L619 REPORT.md ONE-117, REPORT.md ONE-116, periodlaw.py, periodlaw.txt, outbox.jsonl line 84 | REPORT.md L1440. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-105 | ONE-118 Cubic word entropy from quadratic sums**  
**Status:** Unconditional  
**Summary & key equation(s):** SLC-assisted. Under ONE-114 normalized increment entropy H_N=3 log N+O(1), using ≤2N integer log arguments. Label entropy H_N+log 2 binary, H_N+2log K−log(2)/(N−1) otherwise. Direct and collected enclosures overlap for N=8. At N=64 H_N≈9.728991315251893. Review checked. ONE-116. Reciprocal cell area 2q²DE/(D+E). Two floor changes per j range suffice. K≥3 ambiguity only affine, conditional cost log2/(N−1). Small denominator bounds integrate logarithmic deficit. replay/wordinfo.txt and compare_info.txt overlap ONE_DIRECT8 and ONE_EVAL8 at 3.775315103019768. ONE_EVAL64 9.728991315251893. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 105, steps L105. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L625 REPORT.md ONE-118, wordinfo.py, wordinfo.txt, periodlaw.py, infoeval.py, compare_info.py, compare_info.txt, outbox.jsonl line 84, ONE_INFO8 ONE_INFO8.json ONE_INFO8.submitted.json ONE_INFO8.return.json, ONE_INFO64 ONE_INFO64.json ONE_INFO64.submitted.json ONE_INFO64.return.json, ONE_EVAL8 ONE_EVAL8.json ONE_EVAL8.submitted.json ONE_EVAL8.return.json, ONE_EVAL64 ONE_EVAL64.json ONE_EVAL64.submitted.json ONE_EVAL64.return.json, ONE_DIRECT8 ONE_DIRECT8.json ONE_DIRECT8.submitted.json ONE_DIRECT8.return.json | REPORT.md L1452. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-106 | ONE-119 Seventh fixed deadline constant**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted finite geometry. In ONE-109 m=128 seven fixed probes have optimal deadline/h² tending to 9/35. Extends ONE-113. Reverse-root coverage checked, and integer times realized at h=81920 and 10^10. Review checked. ONE-109,113. replay/seven_check.txt verifies suffix equality, 220 new roots, two realization scales. Reverse preserves slope interval by reversing index and negating lift. First successful root 37 has maximum L=9/35, excluded endpoint but approachable.  
**Artifacts:** REVIEW.tsv row 106, steps L106. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1399 REPORT.md ONE-119, next7.py, next7.txt, next7.cpp, next7, next7run.txt, seven_check.py, seven_check.txt, alphabet.py, alphabet_check.py, limit7.py, limit7.txt, limit7.cpp, limit7pilot.txt, limit7even.txt, limit7odd.txt | REPORT.md L1474. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-107 | ONE-120 Only the times of period changes matter**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted geometry. N≥2 normalized lifted records (slope in [0,1], initial floor zero) correspond two-to-one to shortest-period change time lists. First increment resolves complement. Under ONE-114 timing entropy H_N−log 2. Exhaustive comparisons through N=18. Review checked. ONE-95,96. After q>1 lower and upper residues differ because p invertible and remainders 0,q−1. At q1 first bit forces side. Reflection pairs event lists equiprobably. replay/events.txt.  
**Artifacts:** REVIEW.tsv row 107, steps L107. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L631 REPORT.md ONE-120, events.py, events.txt, forecast.py, physical.py, periodlaw.py, period.py, jump.py, ladder.py, outbox.jsonl line 86 | REPORT.md L1480. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-108 | ONE-121 Logarithmic runs of period changes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For ONE-120, maximal same-side change runs have O(log N) total binary description and can be computed from rational source with O(log N) exact steps. 500 seeded comparisons, 17 runs at a trillion, two runs for N−3 changes at N=10^100. Review checked. ONE-96. Repeated active ray addition consumes α+β per event. Strict lower branch subtracts one before division, upper includes equality. Every second period grows by ≥1+r so sum log run lengths bounded by twice log final period. replay/events.txt.  
**Artifacts:** REVIEW.tsv row 108, steps L108. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L637 REPORT.md ONE-121, events.py, events.txt, forecast.py, fibers.py, physical.py, periodlaw.py, period.py, jump.py, ladder.py, outbox.jsonl line 87 | REPORT.md L1486. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-109 | ONE-121a All-one increment guard**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. First local event encoder rejected normalized slope one. ONE-121 allows this endpoint. Review context. Canonical slope one realizes all ones, so guard must include upper endpoint. replay/events.txt includes complementary pair. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 109, steps L109. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2227 REPORT.md ONE-121a, events_failed.txt, events.py, events.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-110 | ONE-122 Geometric word addresses**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, enumeration. For normalized N≥2 consecutive words except all-one increments, valid coordinates (q,j,i) are the two contact intervals minus overlap with gcd(q,i−j)=1. Unsieved size F(N)=(N³−N)/6 before extra word. Review checked. ONE-116. Forbidden corner is exactly no repeated contact, remaining i>j. Inverse of i−j recovers p except affine q1, c fixed by i. Removed squares sum leaves (N³−N)/6. replay/addresses.txt.  
**Artifacts:** REVIEW.tsv row 110, steps L110. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L643 REPORT.md ONE-122, addresses.py, addresses.txt, periodlaw.py, outbox.jsonl line 88 | REPORT.md L1503. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-111 | ONE-123 Polylogarithmic near-tight ranking**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. ONE-122 words, primes through L. For N=dt+r the count with common divisor d is (d−r)F(t)+rF(t+1). Extra slots ≤N³/(6L). Choosing L of order log log N yields o(1) excess log bits before rounding. Address checks through N=20, count comparisons through 300. Review checked. ONE-122. Residue-class subsequences have lengths t or t+1 giving W_d. Defect t(1−3z+3z²)+z³ nonnegative via minimum 1/4 of quadratic. Union tail Σd>L d^-2≤1/L. replay/scalecheck.txt and addresses.txt.  
**Artifacts:** REVIEW.tsv row 111, steps L111. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L649 REPORT.md ONE-123, addresses.py, addresses.txt, scalecheck.py, scalecheck.txt, periodlaw.py, period.py, jump.py, ladder.py, outbox.jsonl lines 88–89 | REPORT.md L1513. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-112 | ONE-124 Prime cutoff lost one trit**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM composition. No control_outcome returned. At N=10^12 the L=37 address range requires 75 trits. Local lower assertion failed because 74 remained feasible. Resolved by ONE-125. Review context. L37 excludes too few holes to fit 74 trits. Doubling 101876569627334767834102898001284753 exceeds 3^74. Replaced by ONE-125. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 112, steps L112. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1999 REPORT.md ONE-124, tritclock_failed.txt, addresses.py, addresses.txt, scalecheck.py, scalecheck.txt, tritclock.py, tritclock.txt | REPORT.md L1531. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-113 | ONE-125 Optimal 74-trit trillion-label codec**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. All binary half-turn words from constant real rate and phase, length known. Using 7324 nonnegative-multiplicity expansion terms, 74 trits or 118 bits at N=10^12 and 628 trits or 995 bits at N=10^100 are optimal fixed widths. Reconstructed all 107 probes and length-18 clocks through modulus 12. Review checked. ONE-123. Bonferroni multiplicity (s−1)(s−2)/2 never negative. 4·1831 terms. Doubling L37 count minus tail inside doubling exceeds next lower radix powers. replay/tritclock.txt checks 74/118 and 628/995 plus 107 probes.  
**Artifacts:** REVIEW.tsv row 113, steps L113. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1 REPORT.md ONE-125, tritclock.py, tritclock.txt, blind.py, blind.jsonl, addresses.py, scalecheck.py, scalecheck.txt, period.py, jump.py, ladder.py, outbox.jsonl line 90 | REPORT.md L1535. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-114 | ONE-126 Self-contained random access**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM. With the ONE-125 codebook fixed at N=10^12, standalone decoder recovers (609345887281,13,1379223221360) and labels 0,0,1,1 at ticks 0,1,2,N−1. Review checked. ONE-125. Invert centered integer then parity for initial bit, unrank coprime contacts. replay/read74.txt recovers stated triple. 2·609345887281+13 below modulus but above half so tick two yields 1.  
**Artifacts:** REVIEW.tsv row 114, steps L114. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L655 REPORT.md ONE-126, read74.py, read74.txt, tritclock.txt | REPORT.md L1555. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-115 | ONE-127 Worst-case future deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM with SAM checks. K≥2 equal bins, normalized integer clocks through M≥2K. For Q largest ≤M−K coprime to K, maximum common length L before distinct futures equals 2Q for 2Q>M, M+1 at equality, and lies in [2Q,M] otherwise. Review checked. ONE-128,129. Congruence makes both increments physical. Floors change together at Q, only first changes at 2Q. Upper convex term ≤2Q for positive integer excess, ≤M for deficit.  
**Artifacts:** REVIEW.tsv row 115, steps L115. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L661 REPORT.md ONE-127, REPORT.md ONE-128–130, deadline.py, deadline.txt, deadline_sharp.py, deadline_sharp.txt, outbox.jsonl lines 91–93 | REPORT.md L1636. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-116 | ONE-128 Off-center modulus restriction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, lattice geometry. Under ONE-127 and common length >M off-center triples must be V+kX with k≥1 and modulus coprime to K. L≤max(M,2Q,M+1+floor((2Q−M)/K)), improving initial 4Q≥3M result. Review checked. ONE-90. 2q+D≥h+2 forces coefficient sum one, determinant ±1 gives modulus unit. Same side k gap ≥K. Central partner yields convex endpoint bound. Opposite sides force A|u via intercept, or u=0 gives D+E=q and min(k,l)=1. Then K|1+2l bounds q.  
**Artifacts:** REVIEW.tsv row 116, steps L116. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1405 REPORT.md ONE-128, REPORT.md ONE-90, ONE-95, deadline_check.py, deadline_check.txt, deadline_sharp.py, deadline_sharp.txt, outbox.jsonl lines 91–93 | REPORT.md L1654. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-117 | ONE-129 Exceptional equality witness**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted construction. Under ONE-127 with 2Q=M necessarily even K and odd Q, physical rays 2V and V+(K/2)X_right agree for M+1 ticks. 70 equality witnesses through K=120. Review checked. ONE-128. Odd K would permit 2Q coprime. At even K,Q odd choose aQ=1+K mod 2K, p=(aQ−1)/2≡K/2 mod K. E2 gives departure Q+1+Q. replay/deadline_sharp.txt.  
**Artifacts:** REVIEW.tsv row 117, steps L117. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1411 REPORT.md ONE-129, deadline_sharp.py, deadline_sharp.txt, outbox.jsonl line 93 | REPORT.md L1680. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-118 | ONE-130 Finite worst-case comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted enumeration. All normalized clocks K=2..10,M=2..max(24,6K) examined. Among 243 exhaustive cases M≥2K the bounds coincide in 232. Intermediate upper attained 229 times. The raw 248 rows also count five large constructions. See ONE-131. Review checked. Sorted word adjacent pairs attain maximum LCP because prefix classes contiguous. replay/deadline.txt and deadline_check.txt count five constructions separately hence 234−5=229 and 237−5=232.  
**Artifacts:** REVIEW.tsv row 118, steps L118. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1417 REPORT.md ONE-130, deadline.py, deadline.txt, deadline_check.py, deadline_check.txt, deadline_sharp.py, deadline_sharp.txt, outbox.jsonl lines 91–93 | REPORT.md L1690. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-119 | ONE-131 Complete physical deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted geometry. K≥2 equal bins, normalized clocks bounded by M≥2K. Q largest coprime ≤M−K. Maximum shared length L=M for M=2K, otherwise 2Q if 2Q>M, else K even and L=max(2Q+1,2P) with P largest ≤M/2 having P+K/2 coprime to K. All 243 exhaustive comparisons match, 7378 attaining pairs checked. Resolves ONE-127, clarifies ONE-130 counts. Review checked. ONE-128,129. If excess beyond 2Q+1, nonunit off-center divides coefficients by d with m/d>L/2 so d=2. Then m/2 even, K/2 odd, m/2+K/2 unit. Unit case only A2,q>Q survives convex bounds, forcing k=K/2,D=1. replay/complete.txt.  
**Artifacts:** REVIEW.tsv row 119, steps L119. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L667 REPORT.md ONE-131, complete.py, complete.txt, deadline.py, deadline.txt, deadline_sharp.py, deadline_sharp.txt, deadline_check.py, deadline_check.txt, REPORT.md ONE-127–130, outbox.jsonl line 94 | REPORT.md L1696. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-120 | ONE-132 Intermediate sensor deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted normalized affine clocks, K<M<2K equal bins K≥2. R largest coprime to K through M. Maximum shared prefix L=R for odd K and max(R,2P) for even K with P largest positive ≤M/2 having P+K/2 coprime to K or zero if absent. 4950 attaining pairs, 45 exhaustive comparisons. Review checked. ONE-128,131,133. For K≥11 endpoint R>5M/6−1 forces nonunit d=2 and q>M/3. Same side gap K/2 requires D1. Opposite repetition count ≤2, lower repetition contradicts g₀ not dividing p, else g₀|1+2u impossible by u<M/12−1/2. replay/middle.txt covers low K and empty P.  
**Artifacts:** REVIEW.tsv row 120, steps L120. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L673 REPORT.md ONE-132, middle.py, middle.txt, deadline.py, deadline.txt, outbox.jsonl line 95 | REPORT.md L1726. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-121 | ONE-141 Unit step upper bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Farey geometry. Under ONE-140 hypotheses unit steps require a gap through order d. Interior gaps force K≤C, edges reduce to the coprime optimization or force K≤C directly. Review checked. ONE-140. Determinant one identifies sites at r by CRT. Both signs exclude endpoint rational ties. Interior h=2 forces K≤(floor(m/j)n−m)/2, bounded by C via 2n−m for A2,m<n. Edge yields dB+e≤m once endpoint 1/d excluded for odd t.  
**Artifacts:** REVIEW.tsv row 121, steps L121. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1441 REPORT.md ONE-141, REPORT.md ONE-138, ONE-140, fine_table.py, fine_table.txt | REPORT.md L1822. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-122 | ONE-142 Double steps excluded by parity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Farey geometry. Under ONE-140 hypotheses with floor((M−e)/d)=2, odd cross differences exclude odd denominators, even differences exclude ordinary fractions or odd numerators after doubling. Merged gaps force K≤C. Review checked. ONE-140. Odd progression sees odd denominators. Removing even ones merges only adjacent pairs as determinant one forbids neighboring evens. Critical half gap gives 2K≤m+n. Even progression centered at half requires doubling, then same argument with odd numerators and merged integer gap.  
**Artifacts:** REVIEW.tsv row 122, steps L122. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1447 REPORT.md ONE-142, REPORT.md ONE-138, ONE-140–141, fine_table.py, fine_table.txt, outbox.jsonl line 99 | REPORT.md L1838. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-123 | ONE-143 Subpolynomial sensor search**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted normalized clocks, equal bins, 4≤t=2d+e<M, e=0 or 1. For A=floor((M−e)/d), u=Ad+e<M minimize Ai+j for coprime u+j,M−i with i,j≥0. At u=M use M,M−1. O(16^ω(M)) gcd tests, no factorization. Review checked. ONE-138. B<A loses at least one n term exceeding slack benefit. Minimum penalty ≤M−1−u via consecutive pair. Inclusion exclusion at 4^w yields positive survivor, triangular search O(16^w). At u=M choose M−1 as partner.  
**Artifacts:** REVIEW.tsv row 123, steps L123. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L697 REPORT.md ONE-143, last_sensor.py, last_sensor.txt, fine_table.py, fine_table.txt, sensor_snippet.py, sensor_snippet.txt, outbox.jsonl line 100 | REPORT.md L1848. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-124 | ONE-144 Two boundary checks and a trillion-scale block**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM floor_sum, ONE-143 assumptions. Maximizing m,n at K=An−m, nx−my=1. Exact match at multiples −floor(m/A) through ceil(m/A)−1 certified by eight calls. M=10^12,t=731234567890 gives K=1268765432109 in two search gcd tests. Review checked. ONE-143. nx−my=1 reduces Kx/m and Ky/n to A/m,1/n after subtracting common integer. Negative side includes equality at −1, positive excludes +1. last_sensor.txt reproduces 1891 and trillion example.  
**Artifacts:** REVIEW.tsv row 124, steps L124. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L703 REPORT.md ONE-144, sensor_snippet.py, sensor_snippet.txt, last_sensor.py, last_sensor.txt, fine_table.txt, outbox.jsonl line 100 | REPORT.md L1856. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-125 | ONE-145 Unbounded sensor penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, simultaneous congruences. For every positive B, some odd t<M with A=2 has minimum penalty ≥B. B=8,16 realized with 21,74 gcd tests. Review checked. ONE-143. Allocate fresh odd primes independently to finite triangle. CRT parity free, interval for M eventually exceeds product. Then m,n each divisible by corresponding prime. last_sensor.txt penalties 8 and 16.  
**Artifacts:** REVIEW.tsv row 125, steps L125. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2017 REPORT.md ONE-145, last_sensor.py, last_sensor.txt | REPORT.md L1891. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-126 | ONE-145a Bracketed row reader**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local parser raised ValueError on '[6]' before comparisons. No control_outcome returned. JSON list reader fixed in ONE-144. Review context. Parsing [6] as decimal fails before testing. JSON list preserves row. ONE-145 unaffected. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 126, steps L126. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2245 REPORT.md ONE-145a, last_sensor.py, last_sensor.txt, fine_table.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-127 | ONE-146 Every two-reading failure by one division**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted normalized affine clocks, modulus ≤M, equal bins K≥M≥2. With s=M−floor(K/M) and q=K mod M, two readings can fail iff s≥2 and 4q≤s². Consecutive moduli with increments both +1 or both −1 always witness failure. For 2≤K<M failure always occurs. Review checked. ONE-135. Defect uv+ua+vb≤S²/4 by completing product. S≥s and decreasing square gives necessity. j(s−j)+b spans consecutive intervals with shared endpoints. Reflect when a=0 for correct closed side.  
**Artifacts:** REVIEW.tsv row 127, steps L127. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L709 REPORT.md ONE-146, unsafe.py, unsafe.txt, fine.py, fine.txt, first_safe_small.txt, outbox.jsonl line 101 | REPORT.md L1897. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-128 | ONE-147 First safe count and temporary windows**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted two consecutive equal-bin observations, normalized clocks of modulus ≤M≥3. S=min(M−1,floor√(4M−5)). First safe K=floor((2M−S)²/4)+1. Temporary windows total asymptotically (4/3)M^(3/2) resolutions. Review checked. ONE-146. Safe suffix exists exactly if s²<4(M−1). Largest integer s is floor sqrt(4M−5) capped M−1. Summing M−1−floor(s²/4) through 2√M gives leading 4/3.  
**Artifacts:** REVIEW.tsv row 128, steps L128. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1453 REPORT.md ONE-147, unsafe.py, unsafe.txt, first_safe_small.txt, fine.py, fine.txt, outbox.jsonl line 101 | REPORT.md L1918. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-129 | ONE-148 Constructed collision audit**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc floor_sum with integer root selection. All 4623 decisions match graph at 2≤M≤24, M≤K≤M². At M=10^12 one bin below first safety a backward unit pair on 999999000002 and 999999000001 collides. Review checked. ONE-146. Smaller quadratic root locates touching interval, clamp endpoint on even s. unsafe.txt graph count Σ(M²−M+1)=4623. At M=10^12 predecessor backward fractions share bin.  
**Artifacts:** REVIEW.tsv row 129, steps L129. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2023 REPORT.md ONE-148, unsafe.py, unsafe.txt, fine.py, fine.txt, first_safe_small.txt | REPORT.md L1926. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-130 | ONE-149 Exact three-reading obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted affine clocks K≥M≥2. Three matches can precede separation iff two distinct reduced phases through M in one bin are both interior or closer than half a bin. Equivalent to mn−K=am+bn for distinct coprime m,n≤M and nonnegative a,b not both zero with ab>0 or 2K<mn. Review checked. ONE-135,140. With no interior or short collision nonzero scaled gaps in [1/2,1) up to sign. Step ≥1/4 cannot fit three there. Opposite gaps require shared center with gcd≤2, reflection flips boundary inclusion. Interior and short-boundary constructions use −1,0,1 or 0,1,2 respectively.  
**Artifacts:** REVIEW.tsv row 130, steps L130. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L715 REPORT.md ONE-149, three_bins.py, three_bins.txt, three_small.txt, fine.py, fine.txt, unsafe.py, outbox.jsonl line 102 | REPORT.md L1928. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-131 | ONE-150 Three-reading replay**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc floor_sum and supplementary search. All 4623 cases 2≤M≤24, M≤K≤M² agree with graph. M=10,K=45 needs three readings, two first suffice at 57. Review checked. ONE-149. three_bins.txt checks 4623. At 10,45 remainder 5,s6 gives two-tick failure. At 57 remainder 7,s5 gives first safety by ONE-147.  
**Artifacts:** REVIEW.tsv row 131, steps L131. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2029 REPORT.md ONE-150, three_bins.py, three_bins.txt, three_small.txt, fine.py, fine.txt, unsafe.py | REPORT.md L1945. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-132 | ONE-150a Boundary orientation**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local first replay M=4,K=4, x/m=3/4,y/n=2/3 put the boundary on the upper phase. No control_outcome returned. Reflected in ONE-150. Review context. At K4 floors of 3/4,2/3 are 3,2. Reflected 1/4,1/3 both yield 1. ONE-150 repaired orientation. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 132, steps L132. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2251 REPORT.md ONE-150a, three_bins.py, three_bins.txt, REPORT.md ONE-150. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-133 | ONE-151 Centered determinant-one hypothesis**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM-related affine clocks with K≥M≥2. Centered unit pair maximum agrees with 4623 graphs M≤24 through M² and 25341 graphs M≤100 through 6M with K≥4. Initial diagnostic. General equality subsequently established in ONE-154. Review context. ONE-154 resolves conjecture. Short exits govern centered signed block by half-open convention. Initial graph evidence shared with ONE-158. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 133, steps L133. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1459 REPORT.md ONE-151, central.py, central.txt, central_scan.py, central_scan.txt, fine.py, fine.txt, fine_table.py, outbox.jsonl line 103 | REPORT.md L1949. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-134 | ONE-152 One small obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, affine clocks K≥M,K≥4,t≥4 matches. Unit cross determinant admits centering. Any closed scaled Farey subinterval through M excluding denominator ≤floor(t/2) suffices. At most one such rational in the common feasible rate interval. Review checked. ONE-141. One-sided block hits a multiple of each smaller denominator. Two small rational slopes impose two periods with t−1≥q+r−1. Cyclic shift by r preserves first q−1 entries and sum hence last, forcing common mean.  
**Artifacts:** REVIEW.tsv row 134, steps L134. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1465 REPORT.md ONE-152, central.py, central_scan.py, central_scan.txt, REPORT.md ONE-141, outbox.jsonl line 103 | REPORT.md L1955. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-135 | ONE-153 Normalized minima**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local graph diagnostics M≤24 and M≤K≤M². L(floor(K/M)+1)≥M fails even restricted to L≥4 at M=16,K=42 and M=22,K=87. No control_outcome returned. Review context. ONE-155. Products 5·3=15<16 and 5·4=20<22 disallow proposed normalized lower bound. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 135, steps L135. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2035 REPORT.md ONE-153, lower_scan.txt, lower_ratio.txt, fine.py, fine.txt. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-136 | ONE-153a Empty lower-bound test**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local first restricted minimum over L≥4 at M=2 raised ValueError. No control_outcome returned. Corrected lower_ratio table begins M=5. Review context. M=2 has no four-match case so minimum over empty set undefined. lower_ratio starts M5. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 136, steps L136. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2257 REPORT.md ONE-153a, lower_ratio.txt, fine.txt, fine.py. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-137 | ONE-154 Worst agreement always includes simultaneous zero**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted normalized affine clocks M≥2, K≥M equal bins. Maximum common length L before separation equals maximum over centered signed multiples of nx−my=1 with coprime m,n≤M, baseline one. Resolves ONE-151. Proof includes finite computations. Review checked. ONE-155 caps any excess; ONE-156,157 construct centered blocks to that cap after arithmetic repair in 157. ONE-158 fills finite domain by integer witnesses plus full graph comparisons on 58 exceptions. This establishes equality, not a pointwise formula T=L.  
**Artifacts:** REVIEW.tsv row 137, steps L137. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L37 REPORT.md ONE-154, REPORT.md ONE-151–152, ONE-155–158, central.py, central.txt, central_scan.py, central_scan.txt, fine_table.py, fine.py, fine.txt, center_bound.cpp, center_bound, center_bound.txt, center_count.txt, center_exceptions.py, center_exceptions.txt, integral_z.py, integral_z.txt, outbox.jsonl line 104 | REPORT.md L1963. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-138 | ONE-155 Counterexample length bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, affine clocks K≥M≥2. Any match of length t beating the centered maximum would have t≤ceil(M(M−1)/K) and t≤floor(M/2) for M>100 by rate reduction and contact spacing. Review checked. ONE-152. Nonunit spread forces t−1<H/K. For t>M/2 intervening small rational has g≥q+1 for q≥2, gD,gE<M and D+E≥2q imply q<√M. Then t<M/3+3 or M/4+2√M. At q1 reflect to lower boundary.  
**Artifacts:** REVIEW.tsv row 138, steps L138. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1471 REPORT.md ONE-155, REPORT.md ONE-152, ONE-154, ONE-89, center_bound.cpp, center_bound | REPORT.md L1967. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-139 | ONE-156 Consecutive grids at high resolution**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. M≥1000, K≥28M, T=ceil(M(M−1)/K)≥4. Reciprocal sites around K/a or ONE-157 supply T centered matches, with ONE-158 handling residual finite cases. Integral K/a needs a shift, verified on 24036992 cases for 1000≤M≤4000, K>30M, T≥5. Review checked. ONE-157,158. Noninteger z supplies two sites within 1.5 on same side so scaled offsets <1/d via d/R≤.6. Integral replacements tested by 3b²d<2K−3b. T4 at most 14 half-steps plus five doubled boundaries by divisor spacing. integral_z.txt.  
**Artifacts:** REVIEW.tsv row 139, steps L139. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1477 REPORT.md ONE-156, integral_z.py, integral_z.txt, REPORT.md ONE-157–158 | REPORT.md L1985. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-140 | ONE-157 Coprime shortcut with elementary sieve**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Every 60 consecutive integers contain one coprime to K for ω(K)≤7, length ≤√K/10 suffices for ω(K)≥8. For M>4000, M≤K<28M or the four-divisor case ONE-156 with T≥5, K=Bn−m gives the requisite centered witness. Review corrected. ONE-157 final paragraph delete “times a”. At a=29 the printed product 360·29/(31·32)>10. B=a+1 cancels from 60B/M using M>(a+1)(a+2)(a+3)/6, giving <360/(31·32)<.37. Recomputed sieve deletion maxima 34,17,31,31,15,15,28,13 and 139,69,132,132,65,65,124,60. ONE-154 unchanged.  
**Artifacts:** REVIEW.tsv row 140, steps L140. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1483 REPORT.md ONE-157, REPORT.md ONE-156, ONE-154, center_bound.cpp, center_bound | REPORT.md L2003. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-141 | ONE-168 Mean and certified information**  
**Status:** Unconditional  
**Summary & key equation(s):** SLC-assisted limiting K=3z,M=2z uniform scale. Correction mean 2.8932487571111898 ticks, entropy 2.1457338467715062 nats. ONE_SCALE360 GEN5_ENTROPY returned COMPLETED, CERTIFIED_ENTROPY on first 360 plus tail. Full entropy correction ≤1024Q+10^(−200), Q<1.7·10^(−51). Review checked. ONE-167. replay/tail_bound.txt compares all 83 masses against retained ONE_SCALE360 at 256 bits, CERTIFIED_ENTROPY NATS. Conditional relative entropy against normalized d^-2 gives ≤2E[log δ;δ>360]. Splitting at exp512 costs 1024Q+6/4 exp(−2048/3). Mean uses δ×2/3 through 3000. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 141, steps L141. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L751 REPORT.md ONE-168, scale_law.py, scale_law.json, scale_law.txt, tail_bound.py, tail_bound.txt, scale360.json, scale360.submitted.txt, scale360.submitted.json, ONE_SCALE360 scale360.return.json returned.result.output, outbox.jsonl line 108 | REPORT.md L2149. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-142 | ONE-168a Truncated native previews**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Local preview limit 12000 characters for ONE_SCALE360 including --full. No control_outcome returned. Complete returned JSON retrieved from indicated file. Review context. Full replay/scale360.return.json needed for weighted terms. Preview truncation concerns display only. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 142, steps L142. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2263 REPORT.md ONE-168a, scale360.preview.txt, scale360.fullpreview.txt, scale360.submitted.json, scale360.json, ONE_SCALE360 scale360.return.json. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-143 | ONE-169 Universal irrational search law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, fixed irrational λ>1, M uniform 2..X, K=floor(λM). Winning coprime search offset converges in distribution and all positive moments to first site avoiding one independent uniform forbidden residue per prime p, active with probability 1/p. Immediate success mass 6/π². Review checked. ONE-162,170. On a fixed M class modulo l the phase advances by irrational λ modulo one. Plateau change M=BN+s−K uniform modulo Bl induces uniform (N mod l,s,K mod l). CRT gives independent prime tests, success ∏(1−p^-2).  
**Artifacts:** REVIEW.tsv row 143, steps L143. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L757 REPORT.md ONE-169, REPORT.md ONE-170–175, universal.py, universal.txt, irrational.py, irrational.txt, outbox.jsonl lines 109–110 | REPORT.md L2166. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-144 | ONE-170 Removing all large primes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ONE-169 hypotheses, M in [Y,2Y), D≤half minimum endpoint N. Aside from one smallest-denominator direction, any gcd>P across first D candidates hits proportion Oλ(D/P) by reduced fraction spacing. One exception loses one candidate. Uniform faster than polynomial search tails. Review checked. ONE-169. Compare all fractions to smallest denominator to absorb additive one in dyadic spacing bound. Multiply O(DV²/Y) by O(Y/V), sum to Y/P and divide by Y. Exceptional rational costs one offset only. D^a cutoff plus factorial tail for >log₂(D)/4 active primes yields all moments.  
**Artifacts:** REVIEW.tsv row 144, steps L144. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L763 REPORT.md ONE-170, REPORT.md ONE-169, ONE-166, outbox.jsonl line 109 | REPORT.md L2176. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-145 | ONE-171 Universal mean correction on each branch**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ONE-169 hypotheses, realized K/M. Correction MF−L eventually 2J+g(K mod B) plus 2s/B on plateaus with s=(M+K) mod B. Mean tends to 2 E[J] plus (B−1)/B on plateau only. Review checked. ONE-169. Writing K/B as integer plus h/B, floor+ceil rounding yields g; sum over h=1..B−1 cancels. Plateau incurs twice mean remainder divided by B. Uniform integrability from ONE-170.  
**Artifacts:** REVIEW.tsv row 145, steps L145. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1513 REPORT.md ONE-171, REPORT.md ONE-169–170, ONE-173, irrational.py, irrational.txt, plateau.py, outbox.jsonl line 110 | REPORT.md L2182. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-146 | ONE-172 Ternary universal sieve**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM native_pi, TernaryBall 220 trits and supplementary masks. For ONE-169 limiting law, finite differences of products (1−k/p²) give tails. Even zeta recurrence and necklace factorization bound products. Partial expectation at 20 approximately 0.574772878891587. Review checked. ONE-169. For p≥d forbidden events on k selected sites disjoint, miss probability 1−k/p². Primitive cyclic word counts give Euler exponents. Geometric log tail starts at degree 29. replay/universal.txt confirms 220-trit partial sum.  
**Artifacts:** REVIEW.tsv row 146, steps L146. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1519 REPORT.md ONE-172, universal.py, universal.txt, REPORT.md ONE-169 | REPORT.md L2191. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-147 | ONE-173 Fifteen decimal places of search cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM intervals, ONE-169 limiting law. E[J]=1.5 E[Jₒ]+0.25 by prime-two split. E[J] in [0.574772909277031898381,0.574772909277032303987]. Review checked. ONE-172. Even sieve inactive half gives Jₒ, active half gives 2Jₒ plus uniform parity. Thus 1.5E[Jₒ]+.25. replay/odd_tail.txt and guard_mean.txt bracket scaled endpoints 574772909277031898381,574772909277032303987.  
**Artifacts:** REVIEW.tsv row 147, steps L147. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L769 REPORT.md ONE-173, universal.py, odd_tail.py, odd_tail.txt, guard_mean.py, guard_mean.txt, sieve_tail.py, REPORT.md ONE-174, outbox.jsonl line 110 | REPORT.md L2212. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-148 | ONE-174 Certified long tail**  
**Status:** Unconditional  
**Summary & key equation(s):** Supplementary probability proof, ONE-169 odd-prime law. Forcing six primes active and exact Chernoff products gives d=256 and 4096 tails below 10^(−25),10^(−123) respectively. All d≥256 contribute below 10^(−21) including factor 3/2. Review checked. ONE-173. Conditioning on translate leaves independent large primes. Convex chord from 0 to cₚ gives mgf majorant. replay/guard_mean.txt 45,780 survivors yield 1.221e−26 and 8.566e−126 upper bounds. 1.5(3840·1e−25+exp160·1e−123) below 1e−21.  
**Artifacts:** REVIEW.tsv row 148, steps L148. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1525 REPORT.md ONE-174, guard_mean.py, guard_mean.txt, odd_tail.py, odd_tail.txt, sieve_tail.py, sieve_tail.txt, universal.py | REPORT.md L2224. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-149 | ONE-174a Exploratory tilt overflow**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local floating search guard overflowed at d=1024, corrected to log comparison. No control_outcome returned. Exact rational route in ONE-174. Review context. Logarithmic tilt comparison avoids forming overflowing powers. ONE-174 uses rational bounds independently. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 149, steps L149. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2269 REPORT.md ONE-174a, sieve_tail.py, sieve_tail.txt, guard_mean.py, guard_mean.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-150 | ONE-175 Five irrational sweeps**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc isqrt_floor with Python gcd searches. At λ=√r for r=2,3,5,10,13 and M=2..1000001 means of J range 0.574643 to 0.574838. Every multiple of 10000 in range agreed with exact solver on each ratio. Review checked. replay/irrational.txt. Exact square root floor on rM² avoids drift, five million scales with 500 exact branch comparisons. Finite means span .574643 to .574838.  
**Artifacts:** REVIEW.tsv row 150, steps L150. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2047 REPORT.md ONE-175, irrational.py, irrational.txt, plateau.py, centered_solver.py | REPORT.md L2234. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-151 | ONE-176 Sublinear tuning restores the universal law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Reduced u/v>1 rational, fixed 0<α<1, K=floor(uM/v)±floor(M^α) with fixed sign, uniform M≤X excluding M<2 or K<M. Winning J has ONE-169 limit and all positive moments converge, approach from corresponding branch. Realized correction means differ by 2/3 at 4/3 and 2. Review checked. ONE-169,170. Monotone block lengths telescope residue imbalance to O(X^(1−α)+X^α). Eliminate M from simultaneous divisibility to get nonzero ±vl−h+u(s+Bj). Summing product of two progression counts leaves D/P plus logarithmic power errors. Choose η below min(α,1−α) divided by desired moment plus two.  
**Artifacts:** REVIEW.tsv row 151, steps L151. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L775 REPORT.md ONE-176, detune.py, detune.txt, plateau.py, centered_solver.py, REPORT.md ONE-169–171, outbox.jsonl line 111 | REPORT.md L2238. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-152 | ONE-177 Integer ratios always delay after adding one bin**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted, fixed integer k≥2, sufficiently large M. R(x)=floor(x/(k+1))+ceil(x/(k+1)), j first positive offset making M−j coprime kM. L(kM)=R(M)−2j, L(kM+1)=R(M−1). Mean correction at k=2 is three. Review checked. ONE-162. At kM+1 gcd with M is one so saved 2j exceeds R decrement ≤1. For k2 parity alternates j=1,2 and mod3 rounding averages zero. replay/notch.txt.  
**Artifacts:** REVIEW.tsv row 152, steps L152. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1531 REPORT.md ONE-177, notch.py, notch.txt, plateau.py, centered_solver.py, outbox.jsonl line 111 | REPORT.md L2255. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-153 | ONE-178 Unbounded one-bin penalty on both sides**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted equal bins, normalized clocks M=2z with sufficiently large z≡4 mod6. L(3z±1)=(4z−1)/3 both sides, exceeding L(3z) by 2J+1≡3 mod4, J distance back from (5z−2)/3 to first coprime 3z. Ω(log z) on subsequence. Review checked. ONE-164. Neighbor Bézout remainders 1 and 2 certify coprimality since upper odd. Central endpoint even forces odd J. Penalty 2J+1 and δ=2+3J imply logarithmic subsequence.  
**Artifacts:** REVIEW.tsv row 153, steps L153. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L199 REPORT.md ONE-178, notch.py, notch.txt, rational_plateau.py, plateau.py, centered_solver.py, REPORT.md ONE-164, outbox.jsonl line 112 | REPORT.md L2264. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-154 | ONE-179 Timing examples and sweeps**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc floor_sum, isqrt_floor, icbrt_floor. Forced penalties 11,47,171 on both sides. Twelve million-scale sweeps M=1000000 through 1999999 as ONE-176 with ratios 4/3,2,3/2 both signs and α=1/2,1/3. Sampled multiples of 10000 agree with exact solver. Review checked. replay/notch.txt and detune.txt. Three values at 320320 differ by 11. Twelve signed root sweeps each check 100 spaced scales. Finite detuning below two explains smaller observed mean without changing ONE-176.  
**Artifacts:** REVIEW.tsv row 154, steps L154. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1537 REPORT.md ONE-179, notch.py, notch.txt, rational_plateau.py, detune.py, detune.txt, plateau.py, centered_solver.py, outbox.jsonl lines 111–112 | REPORT.md L2275. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-155 | ONE-180 Unequal rate error floor**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-related normalized affine clocks K≥M≥2. Distinct rates disagree on at least half the joint period and at least min(N−M+1,N/3) of N≥M labels by grid injectivity. Review checked. Distinct periods imply at most min(p,q) matches per lcm via unique label positions, minimum ratio at half-period remainder. Equal periods on different grids give phase spacing ≥2/K so no adjacent matches. replay/distance_direct.txt.  
**Artifacts:** REVIEW.tsv row 155, steps L155. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1543 REPORT.md ONE-180, REPORT.md ONE-185–186, distance_direct.py, distance_direct.txt, hamming.py, hamming.txt, outbox.jsonl lines 113–114 | REPORT.md L2281. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-156 | ONE-181 Exact same-rate substitution distance**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-related clocks K≥M, reduced denominator p≤M. g=gcd(K,p), P=p/g,A=K/g,B=floor(M/p), c=min(P,d(A,B)) with d least positive rank gap. Minimum disagreements over equal rates of this period and distinct futures is floor(N/P)c+max(0,N mod P−P+c). Review checked. ONE-180. Residue At mod P cycles once. Last h residues cause carry. Unit lift by CRT on primes missing from P and common start shift concentrate mismatches at end. replay/distance_direct.txt.  
**Artifacts:** REVIEW.tsv row 156, steps L156. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L781 REPORT.md ONE-181, hamming.py, hamming.txt, phase_gap.py, distance_direct.py, distance_direct.txt, outbox.jsonl line 113 | REPORT.md L2295. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-157 | ONE-182 Closest phase ranks in constant arithmetic**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_div and ceil_div. A≥1,B≥2, H=B(B−1). For A<H least positive Farey label gap d=1. Else r=floor(A/H)+1, S=rB−floor(A/B), d=r−1 iff S>r and A mod B≤max over integer j of j(S−rj), otherwise d=r. Consecutive grids suffice. Review checked. ONE-135. Completing square bounds correction by max i(S−ri); consecutive grids fill successive increments S−r(2i+1). For A<H choose first h, reflect at l=h. replay/phase_gap.txt.  
**Artifacts:** REVIEW.tsv row 157, steps L157. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L787 REPORT.md ONE-182, phase_gap.py, phase_gap.txt, outbox.jsonl line 115 | REPORT.md L2309. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-158 | ONE-183 First unit rank separation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM integer roots. For A≥1, t=ceil√(8A), first B≥2 with d=1 is max(floor((1+√(1+2A))/2)+1,ceil((t+√(t²−8A))/4)). Review checked. ONE-182. At r2 integer maximum floor(S²/8) by checking S mod4. Substitute S=2B−floor(A/B) to get (2B+floor(A/B))²≥8A. First strict test selects larger root.  
**Artifacts:** REVIEW.tsv row 158, steps L158. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1549 REPORT.md ONE-183, phase_gap.py, phase_gap.txt, REPORT.md ONE-182, outbox.jsonl line 114 | REPORT.md L2334. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-159 | ONE-184 Rank gap sweep**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM integer arithmetic versus Python sorted sets. 88560 cases 1≤B≤40,1≤A≤4B². At A=10^12 first B≥2 admitting unit gap is 707664. Review checked. replay/phase_gap.txt. Sum 4B² to 40 gives 88560. Root step at 707664 for 10^12 changes gap 2 to 1.  
**Artifacts:** REVIEW.tsv row 159, steps L159. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2053 REPORT.md ONE-184, phase_gap.py, phase_gap.txt | REPORT.md L2342. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-160 | ONE-185 Exact Hamming recovery deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted K≥M≥2. p* largest positive coprime to K through M/B₁(K), assume p*≥3 and ≥4M/(3√K). Distance floor(N/p*) if N−M+1≥floor(N/p*). For K=M,M+1 exact first e-error deadline max(M+2e,(2e+1)p*). Assumptions eventual for M≤K≤M^(2−ε), fixed ε>0. Review checked. ONE-180–183. Nonoptimal d<P forces p≤M/3, so floor(N/P)≥.75N/P. d/P>√g·d/(Z√(d+1))≥1/Z unless d=g=1. p* realizes floor(N/p*); diagonal M−1 common prefix supplies other bound. replay/hamming.txt.  
**Artifacts:** REVIEW.tsv row 160, steps L160. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L181 REPORT.md ONE-185, REPORT.md ONE-180–184, hamming.py, hamming.txt, phase_gap.py, distance_direct.py, distance_direct.txt, outbox.jsonl lines 114,116–117 | REPORT.md L2346. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-161 | ONE-186 Trillion-grid noise witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed floor_sum and integer roots. At M=K=10^12, N=10^13 distance 7076645, p*=1413099. At M=1000 sufficient condition misses but equal-rate scan gives 1/39. First M=K passing is 351. Review checked. replay/hamming.txt. 10^13 div 1413099 gives 7076645; residue p*−1 puts partial period before mismatch. At 1000 use period scan since sufficient inequality fails.  
**Artifacts:** REVIEW.tsv row 161, steps L161. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1555 REPORT.md ONE-186, hamming.py, hamming.txt, phase_gap.py, outbox.jsonl line 116 | REPORT.md L2370. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-162 | ONE-187 Physical phase repair**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM ceil_div, floor_div plus Farey search and event depth. K≥M≥2, 4e<N−1, candidate periods including true p. Adjacent votes and integer rank overlap recover a clock under uniqueness and ≤e substitutions. Review checked. ONE-181. Clean adjacency votes ≥N−1−2e strict majority. p≤M/2 gives rounding error strictly below half. Negate half-open rank interval for Farey search. replay/repair_short.txt.  
**Artifacts:** REVIEW.tsv row 162, steps L162. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L793 REPORT.md ONE-187, repair.py, repair_short.py, centered_solver.py, repair_test.py, repair_test.txt, repair_short.txt, outbox.jsonl lines 116–117 | REPORT.md L2379. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-163 | ONE-188 Twenty-period list**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted clock repair, K≥M≥2, N≥M+2e, 6e<N and ≤e substitutions. Two previous appearances yield C(p)≥(N−p)/6 for true period, at most 6e new edges outside p,2p, hence at most 20 periods survive. Review checked. ONE-187. Surviving original gap needs two insertions to lose both-neighbor edge. For p>N/2 endpoints disjoint. At most 6e new edge lengths counted with multiplicity, each extra period requires e/3, hence ≤18 plus p,2p.  
**Artifacts:** REVIEW.tsv row 163, steps L163. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L799 REPORT.md ONE-188, repair_short.py, repair.py, repair_short.txt, repair_test.py, outbox.jsonl line 117 | REPORT.md L2389. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-164 | ONE-189 Correcting deliberately corrupted labels**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM solver. 2136 small sources one sampled substitution each. At M=K=351,N=375 seven substitutions unique and eight ambiguous in split example. At M=K=10^6,N=1010000 corrected 364 targeted substitutions. Review checked. replay/repair_short.txt. At N375 discrepancies 15=375/25, split 7 and 8. At million bound 364 substitutions yield (722,834633,998526). Small counts 4Σ_{M=3..8}Σ_{q≤M} q²=2136.  
**Artifacts:** REVIEW.tsv row 164, steps L164. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1561 REPORT.md ONE-189, repair_test.py, repair_test.txt, repair_test.err, repair_short.py, repair_short.txt, repair.py, hamming.py, phase_gap.py, centered_solver.py | REPORT.md L2397. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-165 | ONE-189a One substitution destroys three returns**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local false threshold N−p−2e excluded period two at M=K=3,N=9, central one changed to zero. No control_outcome returned. ONE-188 uses two previous occurrences and corrected N−p−3e. Review context. Replacing middle one deletes both adjacent one gaps and splits zero gap. ONE-188 uses corrected baseline. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 165, steps L165. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2059 REPORT.md ONE-189a, repair_first.err, repair_bad.err, repair.py, repair_short.py, repair_test.py, repair_short.txt, outbox.jsonl line 117 | REPORT.md L2401. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-166 | ONE-189b Periodic bottleneck dominates early test**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local M=K=351,N=365 distance 14, too small for seven substitutions. No control_outcome returned. ONE-189 tests seven at 375 and six at 363. Review context. 365 div 25=14 permits 7+7 split. 375 reaches 15, and 363 reaches 14 sufficient for six. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 166, steps L166. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2065 REPORT.md ONE-189b, repair_partial.txt, repair_short.err, repair_test.py, repair_test.txt, hamming.py | REPORT.md L2403. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-167 | ONE-190 Direct Hamming checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM independent enumeration vs composed formulas. 2≤M≤9,M≤K≤2M all distinct stream pairs. Equal-rate minimum checks 0≤N≤2M. Unequal-rate lower bounds through max(2M,joint period). Review checked. replay/distance_direct.txt. Least-period words deduplicate equivalent sources. Pair comparisons through 2M include 245654 at M9; joint-period test controls repeats.  
**Artifacts:** REVIEW.tsv row 167, steps L167. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2071 REPORT.md ONE-190, distance_direct.py, distance_direct.txt, hamming.py, phase_gap.py, REPORT.md ONE-180–181 | REPORT.md L2405. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-168 | ONE-191 Sharp untimed deletion deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted normalized labels K≥M≥3. N≥(e+1)M guarantees recovery up to cyclic shift after e untimed deletions, sharp at K=M or M+1 by sorted alphabet inclusion. Review checked. ONE-181. Each label survives e losses. N−e−1>2e yields majority step. Nested diagonal alphabets permit deletion of one symbol per M and suffix padding below deadline.  
**Artifacts:** REVIEW.tsv row 168, steps L168. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1567 REPORT.md ONE-191, lost.py, lost.txt, repair.py, centered_solver.py, outbox.jsonl line 118 | REPORT.md L2407. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-169 | ONE-192 Period contraction after deletions**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted K>2M,N≥M, ONE-185 conditions and (1/2−M/K)p*≥8. First ambiguity after floor(N/p*) untimed deletions. Period by iterating sum of nearest rounded sorted gap counts with error at least halved each step. Review checked. ONE-185. Missing fraction ≤2e/N. Rounding deficit summed over nonsingle gaps ≤2ρ(p−s)/η, at most half previous deficit. Fixed index alignment bounds disagreements by deletions. Unit rank gap not rotational since shifts multiples of A.  
**Artifacts:** REVIEW.tsv row 169, steps L169. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L805 REPORT.md ONE-192, lost.py, lost.txt, repair.py, hamming.py, phase_gap.py, centered_solver.py, outbox.jsonl line 119 | REPORT.md L2417. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-170 | ONE-193 Count all schedules hiding a loss**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM and integer combinatorics. Known cyclic word period p with distinct labels, n≥1 survivors, nonnegative slack H after minimal span, J=floor(H/p). Dates (H+1)binom(J+n−1,n−1)−p(n−1)binom(J+n−1,n), origins min(p,H+1). Review checked. Extra j periods distributed among n−1 gaps give stars-and-bars times H−pj+1. Absorb j by binomial shift then hockey stick. n1 gives H+1, origins saturate at p.  
**Artifacts:** REVIEW.tsv row 170, steps L170. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1573 REPORT.md ONE-193, lost.py, lost.txt | REPORT.md L2435. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-171 | ONE-194 Recover an uninterrupted 1425-label loss**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted 4836 single deletions, three exact date counts, and K=4M,N=M for M=10^4,10^5,10^6. Last period trace 998575,999998,1000000 after 1425 lost labels. Sparse case leaves unique dates. Review checked. replay/lost.txt. Single-deletion count Σ(M+1)2MΣq²=4836 over M3..5. Constant period gives binom(28,3)=3276. Million-site trace ends at 1000000 with 1426 starts.  
**Artifacts:** REVIEW.tsv row 171, steps L171. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1579 REPORT.md ONE-194, lost.py, lost.txt, lost.err, hamming.py, phase_gap.py, repair.py, centered_solver.py | REPORT.md L2443. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-172 | ONE-195 Deletion distance phase transition**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted K≥max(40000,M), p* as ONE-185 at least 34 and ≥4M/(3√K), N=lM positive integer multiple. Ambiguity cost up to rotation min(l max(1,K−M),floor(N/p*)). Crossover near √(M/2) extra bins. Review checked. ONE-185,196. Different periods lose ≥floor(N/q)d. Same period different alphabets imply unique match offset by 1/p spacing. Distinct steps spoil adjacent matches. Complement grids C,C+1 share only zero when C(C+1)<K, attaining lC.  
**Artifacts:** REVIEW.tsv row 172, steps L172. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L811 REPORT.md ONE-195, transition.py, transition.txt, hamming.py, phase_gap.py, repair.py, lost_general.py, lost_general.txt, REPORT.md ONE-196, outbox.jsonl line 120 | REPORT.md L2447. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-173 | ONE-196 Nearly equal alphabets force large grids**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Fourier analysis. K≥40000, p<q≤M≤K cycle sizes, d number of q labels missing from p. Unless p+q=K, d≥min(p,K−p)/16. If d<q/17 and d≤3√K/4, d≥max(1,K−M), including exceptional case. Review checked. Compare frequency p. Unless p+q=K second coefficient has reduced frequency distance ≥2, costing ≥(1/π−1/4)K sin(πp/K). Small d forces u≤16d; unequal complementary intersections would imply u<√K then uv<K contradiction. Exceptional unshifted intersection gcd(p,q).  
**Artifacts:** REVIEW.tsv row 173, steps L173. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1585 REPORT.md ONE-196, transition.py, transition.txt, REPORT.md ONE-195, outbox.jsonl line 120 | REPORT.md L2461. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-174 | ONE-197 Exact cyclic ambiguity decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floors and rational search. K≥M≥3, N≥M, e deletions, N−e−1>2e. At most e+1 periods tested, rank splitting finds up to two cycles per period and detects uniqueness. Review checked. ONE-193. At most e missing distinct labels, so e+1 periods. Majority gives step, minimum span feasible iff slack nonnegative. Two ranks in interval length P cannot differ by positive multiple of A≥P. replay/lost_general.txt.  
**Artifacts:** REVIEW.tsv row 174, steps L174. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1591 REPORT.md ONE-197, lost_general.py, lost_general.txt, lost.py, transition.py, centered_solver.py | REPORT.md L2481. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-175 | ONE-198 Transition checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM with independent integer tests. 1602018 translated comparisons K=3..60 plus unshifted exceptional cases. M=40000,N=120000 K=40145,40149,40150 thresholds 435,441,439. K=40200 outside the sufficient condition. Review checked. replay/transition.txt. 1602018 tests. At K40145 three times excess is 435. K40149 and 40150 use same-rate 441,439. K40200 outside hypothesis.  
**Artifacts:** REVIEW.tsv row 175, steps L175. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2077 REPORT.md ONE-198, transition.py, transition.txt, transition.err, hamming.py, phase_gap.py, repair.py | REPORT.md L2487. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-176 | ONE-198a One cycle per period hides ambiguity**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local tests at K=40149,50000,M=40000,N=120000 returned one representative even at two-phase ambiguity. No control_outcome returned. ONE-197 splits ranks. Review context. Period alone loses equal-rate ambiguity. ONE-197 splits the feasible ranks; at K40149 the two modulus quotients both yield period 272. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 176, steps L176. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2083 REPORT.md ONE-198a, lost_periods.py, lost_periods.txt, lost_general.py, lost_general.txt | REPORT.md L2489. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-177 | ONE-198b At the limit**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted M=40000,N=120000, K=40000,40010,40145,40149,50000. Corrected solver gives one cycle one deletion below threshold and two at threshold for each example. Review checked. replay/lost_general.txt. Five adjacent budget pairs change from one to two cycles. At 50000 threshold 497 the distinct starts occur on 39524 and 39765.  
**Artifacts:** REVIEW.tsv row 177, steps L177. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1597 REPORT.md ONE-198b, lost_general.py, lost_general.txt, lost_general.err, transition.py, lost.py, repair.py, hamming.py, phase_gap.py, centered_solver.py. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-178 | ONE-199 Exact mixed error deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted cycles K=M,M+1, p*≥34 and ≥4M/(3√K), e deletions and h substitutions. H=2h. Last ambiguous length max((e+H+1)p*−1,e+H+p(e+1+Rₚ)), Rₚ=min(H,floor((H+(p+1)e)/p²)), p=M−1 and also M−2 at K=M. Review checked. ONE-200–202. Most frequent shortest-span label forces H≥max(r,p²r−(p+1)e) for c=e+1+r. Other labels occur ≤c−1 inside span. Only top two shorter periods can compete. Extra transitions with Σv=max(r,pr−e) attain both bounds. replay/mixed_tests.txt.  
**Artifacts:** REVIEW.tsv row 178, steps L178. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L817 REPORT.md ONE-199, REPORT.md ONE-200–203, mixed_clock.py, mixed_clock.txt, hamming.py, phase_gap.py, repair.py, outbox.jsonl lines 121–123 | REPORT.md L2491. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-179 | ONE-199a Superseded small-loss shortcut**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local exploratory formulas in handoffs 121–122 omit negative re-alignment or second-neighbor pair. No control_outcome returned. At M=K=944, e=942,h=1 negative shift adds 943. At e=940,h=472 second neighbor adds one. ONE-199 replaces both as all-budget rule. Review context. At 944,e942,H2 numerator 2+944·942=943²+1 admits extra block. At e940,H944 p942 gives 889248 beating 943 by one. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 179, steps L179. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2089 REPORT.md ONE-199a, REPORT.md ONE-199–203, mixed_clock.py, mixed_clock.txt, outbox.jsonl lines 121–123. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-180 | ONE-200 Repeated agreement variation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, partial alignment of distinct periodic labels (one occurrence per period) periods p<q, s=q−p≤p, e deletions each. Agreements C≤p(1+e/s)+sN/q by offset variation. Under ONE-199 any counterexample requires s=1. Review checked. ONE-195. Positive and negative variation each cost ≤e per label. For Δ≤0 use vs−Δ≥p; positive Δ below s needs vs≥p. Sum over repeats and ≤p labels. For s≥2, C≤3N/4+N/17<33N/34.  
**Artifacts:** REVIEW.tsv row 180, steps L180. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1603 REPORT.md ONE-200, REPORT.md ONE-199, mixed_clock.py, mixed_clock.txt, outbox.jsonl lines 121–123 | REPORT.md L2508. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-181 | ONE-255 Sevenths locate the lie**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. ONE-254 assumptions. Three repeating sevenths at base 5/32 after folding identify the primary index for j≥5. Truncation after r bits tests j<r exactly. Earlier bits directly tested. Review checked. ONE-254. At most one lie makes confirmed positive decisive. Folded baseline between 5/32 and .3 turns leaves 1/7 harmless and truncated 4/7 decisive for either sign. Doubling primary gives absent 1/7. Truncating at r removes shift iff r≤j.  
**Artifacts:** REVIEW.tsv row 181, steps L181. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L967 REPORT.md ONE-255, fast_lie.py, fast_lie.txt, fast_lie.err, lie_ring.py, lie_ring.txt, lie_ring.err, ring_probe.py, outbox.jsonl lines 154–155 | REPORT.md L3160. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-182 | ONE-256 Phase search with one false answer**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For H=2^(L−2) ordered phase sites, one possible lie, weights r+1 and 1 leave at most two sites after log₂ H+bit_length(log₂ H+2)+1 probes. Review checked. Weight conserved by clean r+1→r,1 and spent 1→1,0. Half largest difference rounding accumulates Σmax(1,r−1)/2^r=1.5 so final integer count ≤2.  
**Artifacts:** REVIEW.tsv row 182, steps L182. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1741 REPORT.md ONE-256, fast_lie.py, fast_lie.txt, fast_lie.err, lie_ring.py, lie_ring.txt, lie_ring.err, ring_probe.py | REPORT.md L3178. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-183 | ONE-257 Single-error reader checks and earlier locator**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Every canonical odd clock through L=6 and eight per larger tested L, each single-error placement. L=160 tested maximum 337 with sevenths vs 387 with 1/48 and 1/96 uncertainty-strip method. Review checked. replay/fast_lie.txt. Every first wrong answer lies on clean transcript and remainder truthful. 2688 replays peak 337 at L160. Prior locator retains seven-bit uncertainty strip (lie_ring.txt).  
**Artifacts:** REVIEW.tsv row 183, steps L183. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1747 REPORT.md ONE-257, fast_lie.py, fast_lie.txt, fast_lie.err, lie_ring.py, lie_ring.txt, lie_ring.err, ring_probe.py, outbox.jsonl lines 152–155 | REPORT.md L3186. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-184 | ONE-257a Incorrect reflection baseline**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** In the original local run L=12, u=319, v=2560 was decoded as 2367,2561. Corrected reflected baseline to zero. No control_outcome returned. Review context. Reflection N−1−x preserves half-label modulo 2N. L12 failure repaired by zero baseline in ONE-257. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 184, steps L184. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2311 REPORT.md ONE-257a, REPORT.md ONE-257, lie_ring_old.py, lie_ring_old.txt, lie_ring_old.err, fast_lie.py, fast_lie.txt, fast_lie.err, lie_ring.py, lie_ring.txt, lie_ring.err, ring_probe.py. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-185 | ONE-258 Optimal leading error penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Binary 2^L ring, odd step and arbitrary phase, fixed e≥1 false replies in adaptive readings with repeats. Optimal worst case 2L−2+e log₂ L+O_e(log log L). Review checked. ONE-254,259–263. Signed weight k pays for disjoint successful blocks. False midpoints outside original estimate pay for restarts. Each remaining lie charges phase search instead. Binomial transcript packing gives same e log₂ L coefficient.  
**Artifacts:** REVIEW.tsv row 185, steps L185. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L169 REPORT.md ONE-258, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py, outbox.jsonl lines 156–159 | REPORT.md L3196. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-186 | ONE-259 Ordered phase weights for multiple lies**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. H ordered possibilities with f fixed false threshold answers. Binomial weights leave ≤f+2 candidates after log₂ H+f log₂(log₂ H+2)+O_f(1) probes. Review checked. Pascal splits site weight with difference binom(r−1,c). Sum normalized rounding by r, each c contributes one by generating function z^(c+1)/(1−z)^(c+1) at half. Thus f+2 candidates.  
**Artifacts:** REVIEW.tsv row 186, steps L186. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1753 REPORT.md ONE-259, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py | REPORT.md L3206. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-187 | ONE-260 Local signed correction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition with Fourier bound. Under ONE-258, signed nonadjacent digits below l≥6 known, phase cell width ≤M/128, learn through h−1 via O_e(log(h−l+2)) probes. Each pair separated on >8% of times on reduced grid. Review checked. Even neighbor cheaper by signed-weight recursion. Odd digit needs one lookahead. Distinct candidates equal mod4 preclude ±1 frequency aliases. Robust disagreement ≥1/π−1/6−2(2/128+2/128)>.08. Pair averaging ensures constant elimination.  
**Artifacts:** REVIEW.tsv row 187, steps L187. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1759 REPORT.md ONE-260, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py | REPORT.md L3218. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-188 | ONE-261 Coarse phase reference**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. ONE-258, m=min(L,bit_length((1+2L)^e)+13). Establish low ratio and phase cell using m−2+O_e(log(m+2)) additional readings. Review checked. ONE-260,259. Seven low bits allow grid thresholds by odd inversion. First six signed digits then fixed. Refinement costs logarithmic in m plus m−2 phase bits. At L≤7 full majority constant.  
**Artifacts:** REVIEW.tsv row 188, steps L188. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1765 REPORT.md ONE-261, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py | REPORT.md L3230. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-189 | ONE-262 Two tests for a sparse interval**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Under ONE-261 for unknown indices [l,h) with l≥m and h−l>w+4, choose odd residue avoiding boundary neighborhoods for every nonzero sparse shift except exact half turn. Two majority probes detect emptiness. Review checked. Odd multiplier forbidden probability ≤128δ per sparse shift, total <1 by w. Adding j/2^l preserves every shift and positions base within δ/16 of target. Exact half swaps both labels.  
**Artifacts:** REVIEW.tsv row 189, steps L189. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L973 REPORT.md ONE-262, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py, outbox.jsonl lines 156–157 | REPORT.md L3234. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-190 | ONE-263 Nonmonotone error localization**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. In ONE-258 bisection on unequal answers to truncations identifies a short block or consumes a lie. Charges at most e long searches including final phase penalty in units log₂ L. Review checked. Verified opposite endpoints permit bisection regardless of monotonicity. Equal verified last pair charges fresh lie. Absent nearby digit gives truncation movement ≤δ/8, contradicting ONE-262 separation. Lower recursion first preserves prefix.  
**Artifacts:** REVIEW.tsv row 190, steps L190. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L979 REPORT.md ONE-263, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py, outbox.jsonl lines 156–159 | REPORT.md L3242. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-191 | ONE-282 Three clocks reveal parity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM with interval check. In ONE-281 for every fixed s≥3, odd and even n+1 have disjoint limiting ranges. At s=3 the normalized bounds are 4.154661 rounded and 21/5. Review checked. ONE-281. Odd m retains all powers of two in B. Even m loses all. replay/pulse_bands.txt separates 4.154661 upper and 4.2 lower for r4. For r≥6 multiply tail by r, each term decreases.  
**Artifacts:** REVIEW.tsv row 191, steps L191. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1021 REPORT.md ONE-282, pulse_bands.py, pulse_bands.txt, coincidence.py, outbox.jsonl line 168 | REPORT.md L3523. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-192 | ONE-283 Finite interval support with singular probabilities**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For fixed integer s≥3 under ONE-281 the limit set across lengths is a finite union of nontrivial closed intervals. Uniform lengths converge to an atomless law on a set of dimension zero. Review checked. Uniform product tails. Later primes in (p,Hp] contribute ≫p^(2−r)/log p dominating p^(1−r) jump. Nested branch intervals shrink and fixed tail prime gives uniform lower width. ONE-280 covers dimension via simultaneous truncation.  
**Artifacts:** REVIEW.tsv row 192, steps L192. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1027 REPORT.md ONE-283, multi_run.py, multi_run.txt, multi_run.err, exact_run.py, coincidence.py, wordinfo.py, outbox.jsonl line 168 | REPORT.md L3531. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-193 | ONE-284 Unbounded band counts**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM with integer certificate. Under ONE-281 the number of components grows unbounded with s. At s≥9 a first-difference tail bound separates all divisibility patterns through a certified D. Review checked. Least divisibility discrepancy prime power d has coefficient gap ≥λ−1 at s≥9. Integral remainder after scaling at fixed d decays exponentially versus 8/r. Independent capped valuations multiply possibilities. replay/pulse_bands.txt.  
**Artifacts:** REVIEW.tsv row 193, steps L193. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1825 REPORT.md ONE-284, pulse_bands.py, pulse_bands.txt, coincidence.py, outbox.jsonl lines 167–168 | REPORT.md L3541. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-194 | ONE-285 Run counts and band certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Second differences and direct formulas agree n=2..23, K=2..4 and s=2..7. At least 960 and 296868139499520 limiting bands at orders 64 and 1024 respectively. Review checked. replay/multi_run.txt and pulse_bands.txt. Second difference subtracts both endpoint extensions and restores joint extension. 22·3·6 cases, D20 yields 5·3·2^6=960.  
**Artifacts:** REVIEW.tsv row 194, steps L194. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1831 REPORT.md ONE-285, multi_run.py, multi_run.txt, multi_run.err, exact_run.py, coincidence.py, wordinfo.py, pulse_bands.py, pulse_bands.txt, coincidence.py, outbox.jsonl line 168 | REPORT.md L3549. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-195 | ONE-285a Ternary truncation boundary**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Display of 21/5 by identical truncated decimal prefixes failed because the endpoint lies on a decimal boundary. Switched to the exact fraction. No control_outcome returned. Review context. 21/5 terminates in decimal. Opposite enclosure truncations differ even for tiny radius. Exact fraction display retained. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 195, steps L195. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2329 REPORT.md ONE-285a, REPORT.md ONE-285, pulse_bands.py, pulse_bands.txt, coincidence.py. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-196 | ONE-286 Finite Euler interval algorithm**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition for exact-duration pulses of s=3,4,5 independent continuous uniform phase/rate clocks with K≥2 equal bins. Prime overlap beyond 7,23,31 permits a finite cap and reduction to 24,1920,15360 intervals. Review checked. ONE-283. Off-branch later gains exceed full local factor increase. At H=1048576 prime count bound H/(2 log(4H))>32768. Caps preserve overlap by uniform width. replay/band_extra.txt.  
**Artifacts:** REVIEW.tsv row 196, steps L196. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1033 REPORT.md ONE-286, band_extra.py, band_extra.txt, band_extra.err, band_edges.py, band_edges.txt, band_edges.err, coincidence.py, samcalc_v3_1.py, band_count.py, band_count.txt, band_count.err, outbox.jsonl line 169 | REPORT.md L3557. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-197 | ONE-287 Certified component counts**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM ternary enclosure at 160 trits under ONE-286 gives 5,701,5856 connected components respectively with adjacent gaps above 0.001822, 1.2602·10^−9 and 7.6733·10^−13. Review checked. replay/band_edges.txt and band_extra.txt. Union grows only on strict overlap of certified inner endpoints, outer gaps separate clusters. Counts 5,701,5856. Euler sieve composed with SAMcalc 3.1.0 ternary intervals.  
**Artifacts:** REVIEW.tsv row 197, steps L197. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L115 REPORT.md ONE-287, band_extra.py, band_extra.txt, band_extra.err, band_edges.py, band_edges.txt, band_edges.err, coincidence.py, samcalc_v3_1.py, band_count.py, band_count.txt, band_count.err, band_weights.py, band_weights.txt, band_weights.err, outbox.jsonl lines 169–170 | REPORT.md L3593. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-198 | ONE-288 Minimal periods and band densities**  
**Status:** Unconditional  
**Summary & key equation(s):** For ONE-286 leading pulses the band containing F(n+1) has least period 12, 5354228880 or 72201776446800 respectively by sensitivity to single exponent increments. At s=3 gcd(n+1,12) suffices with 2 and 12 merged. Review checked. CRT weights sum to p^j locally. Last changing valuation h requires p^h in period by congruent witnesses modulo every smaller divisor. replay/band_extra.txt gives 12,5354228880,72201776446800.  
**Artifacts:** REVIEW.tsv row 198, steps L198. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1039 REPORT.md ONE-288, band_extra.py, band_extra.txt, band_extra.err, band_edges.py, band_edges.txt, band_edges.err, coincidence.py, samcalc_v3_1.py, band_count.py, band_weights.py, band_weights.txt, band_weights.err, outbox.jsonl line 170 | REPORT.md L3597. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-199 | ONE-289 Single-residue duration band**  
**Status:** Unconditional  
**Summary & key equation(s):** For ONE-286 at s=5 band 4381 occurs exactly at n+1 ≡ 36100888223400 mod 72201776446800, attaining the lower endpoint at the smallest such positive argument. Review checked. replay/band_edges.txt and pulse_rare.txt. Only 2-adic exponent one below cap, all other prime powers saturated. Exactly L/2 modulo L, first occurrence no large factors.  
**Artifacts:** REVIEW.tsv row 199, steps L199. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1045 REPORT.md ONE-289, band_extra.py, band_extra.txt, band_extra.err, band_edges.py, band_edges.txt, band_edges.err, coincidence.py, samcalc_v3_1.py, pulse_rare.py, pulse_rare.txt, multi_run.py, exact_run.py, outbox.jsonl line 170 | REPORT.md L3611. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-200 | ONE-290 Finite run probabilities identify the calendar**  
**Status:** Unconditional  
**Summary & key equation(s):** Analysis under ONE-286. At n≥10^9 normalized exact duration probability W differs from F(n+1) by less than 17000/n, 100/n and 70/n respectively. Nearest-band classification detects the rare class for n≥3·10^13. Review checked. ONE-287. Small-q error at most 20[ζ(r−2)+λζ(r−1)]/n. Large-q term at s3 is 16384/n. At s5 twice 70/(3·10^13) below 9.87·10^-12 nearest rare gap. Thus nearest rule valid at first occurrence.  
**Artifacts:** REVIEW.tsv row 200, steps L200. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L121 REPORT.md ONE-290, band_extra.py, band_extra.txt, band_extra.err, band_edges.py, band_edges.txt, band_edges.err, coincidence.py, samcalc_v3_1.py, multi_run.py, exact_run.py, pulse_rare.py, pulse_rare.txt, outbox.jsonl line 171 | REPORT.md L3615. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-201 | ONE-291 First oriented finite correction**  
**Status:** Unconditional  
**Summary & key equation(s):** For independent continuous uniform clocks s≥3 with K≥2 equal bins, r=2s−2 and m=n+1, W=F+(s+2)(H_s+J_r)/n+O_s(log(2n)/n²). J is odd under m→−m while H and F are even. The correction is positive and K-independent. Review checked. ONE-290. Shared coefficients combine with weights 4/(s−1),1 giving t coefficient 4+s−2=s+2. Affine terms cancel. Remaining q^(3−r) harmonic only at s3; large q gains extra nA≤16/n. q2 forces strict positivity.  
**Artifacts:** REVIEW.tsv row 201, steps L201. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L127 REPORT.md ONE-291, duration_bias.py, bias_corrected.txt, bias_corrected.err, multi_run.py, exact_run.py, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 172 | REPORT.md L3651. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-202 | ONE-292 Numerical resolution of the odd term**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_div and TernaryBall composition, ONE-291 at s=3,4,5 and n=300,3000,30000,30001. At s=3,n=30000 the K=3 residual is about 0.347087 and truncated J≈−0.014535. Review checked. ONE-291. Omitting q>m leaves only coprime tail bounded by (λ+.5)∫x^(1−r). replay/bias_corrected.txt confirms orientation reversal at 30000,30001.  
**Artifacts:** REVIEW.tsv row 202, steps L202. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1837 REPORT.md ONE-292, duration_bias.py, bias_corrected.txt, bias_corrected.err, multi_run.py, exact_run.py, coincidence.py, samcalc_v3_1.py | REPORT.md L3686. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-203 | ONE-292a Negative decimal display**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local control, no control_outcome returned. Unsigned display joined floor integer to remainder for negative inputs. Corrected by rendering positive magnitude and sign in ONE-292. Review context. Floor sign with positive remainder misdisplays negatives. Separate sign on magnitude preserves enclosure. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 203, steps L203. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2335 REPORT.md ONE-292a, duration_unsigned.py, duration_bias.txt, duration_bias.err, duration_bias.py, bias_corrected.txt, bias_corrected.err, multi_run.py, exact_run.py, coincidence.py, samcalc_v3_1.py. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-204 | ONE-293 From dimension zero to full-dimensional smooth density**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, harmonic analysis of ONE-291 under uniform durations 2 through N as N grows. For d distinct orders ≥3 the leading vector has Hausdorff dimension zero and the first residual vector has smooth compactly supported density even conditional on almost every exponent profile. Their joint law has dimension d. Review checked. ONE-291. Choose geometric prime block avoiding finitely many pair crossovers. Two residue fifths separate phases by ≥.6−2(.11+.01), below 2 radians. Interaction cost O(X^a(X^(1−a))²) tends to zero. Dyadic Markov bounds summable, conditional characteristic function rapidly decreasing. Bounded correction box adds exactly d dimensions by projection and covering.  
**Artifacts:** REVIEW.tsv row 204, steps L204. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L31 REPORT.md ONE-293, REPORT.md ONE-280, ONE-286, ONE-291, outbox.jsonl lines 172–173 | REPORT.md L3692. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-205 | ONE-294 Different radicals need not be orthogonal**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local failed inclusion-exclusion. No control_outcome returned. Uniform centered unit residues at q=3,l=6 have covariance 1/3, and 98 of the pairs 2≤q≤l≤40 contradict the zero prediction for distinct radicals. Corrected by ONE-295. Review context. At 3,6 unit residues 1,5 give product one each so mean 1/3. Distinct radicals do not force independence. ONE-295 restores permutation. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 205, steps L205. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2113 REPORT.md ONE-294, radical_trial.py, radical_trial.txt, exact_run.py, samcalc_v3_1.py | REPORT.md L3720. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-206 | ONE-295 Filtered pair covariance by degree-two floor moments**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition under uniform residues, q,l≥2, integer lag and supplied factors. At most 2^(ω(q)+ω(l)) floor_moments calls via congruence conditioning. Direct counts and reversal check match for 3900 cases. Review checked. Condition on t mod G; reduced lifts independent by CRT. Expand j=Ai+B−G floor((Ai+B)/G), yielding mixed degree-two term. replay/residue_cov.txt compares 3900 including negative lag.  
**Artifacts:** REVIEW.tsv row 206, steps L206. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1051 REPORT.md ONE-295, residue_cov.py, residue_cov.txt, residue_cov.err, radical_trial.py, exact_run.py, samcalc_v3_1.py, outbox.jsonl line 174 | REPORT.md L3724. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-207 | ONE-296 Projection by prime permutations**  
**Status:** Unconditional  
**Summary & key equation(s):** For ONE-295 at zero lag, project centered residues onto common units mod g=gcd(q,l)>1 via one I−P_p per exclusive prime. Equal radicals R yield φ(R)(g²+2μ(R)R)/(12R). Review checked. Extra squarefree divisor a gives conditional multiples probability 1/a canceling sawtooth scale a. Shared units leave product of permutation differences. Single extra permutation satisfies inner product = half squared displacement.  
**Artifacts:** REVIEW.tsv row 207, steps L207. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1843 REPORT.md ONE-296, residue_cov.py, residue_cov.txt, residue_cov.err, radical_trial.py, exact_run.py, samcalc_v3_1.py, cov_sign.py, cov_first.py, cov_first.txt, outbox.jsonl line 174 | REPORT.md L3741. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-208 | ONE-297 First negative covariance**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-296, 2≤q≤l≤42. Only (35,42) is negative, giving −2. The broader disjoint prime extension sweep in cov_sign.py has 69417 negatives in 355900 pairs. Review checked. Doubled vectors dot to −56, divide by 4·7 gives −2. replay/cov_first.txt and cov_sign.txt distinguish exhaustive through 42 from extended search.  
**Artifacts:** REVIEW.tsv row 208, steps L208. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1849 REPORT.md ONE-297, residue_cov.py, residue_cov.txt, residue_cov.err, radical_trial.py, exact_run.py, samcalc_v3_1.py, cov_sign.py, cov_sign.txt, cov_sign.err, cov_first.py, cov_first.txt, outbox.jsonl line 174 | REPORT.md L3755. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-209 | ONE-298 Only missing leading frequency**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM analysis and SAM symbol scan. For ONE-291 any reduced h/k, Fourier coefficient of F proportional to φ(k)+λμ(k), vanishing exactly at s=5,k=3. H also vanishes there. Review checked. Character average on multiples d vanishes unless k divides d. Euler tails for φ and μ share same denominator. Cancellation needs μ=−1, φ=2 and λ=2 giving k3,s5. Same reasoning at r−1 preserves hole for H.  
**Artifacts:** REVIEW.tsv row 209, steps L209. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L151 REPORT.md ONE-298, three_line.py, line_more.txt, line_more.err, band_extra.py, coincidence.py, exact_run.py, multi_run.py, samcalc_v3_1.py, outbox.jsonl line 175 | REPORT.md L3766. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-210 | ONE-299 Orientation on residues modulo three**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-291 under uniform durations. Conditional mean of J_r at each residue equals −χ(m)ζ(r)/(2·3^r L(r,χ)), χ the nontrivial character mod 3. D₈≈0.000153635412674. Review checked. ONE-296. Unit sawtooth on three is −χ/2. Each extra prime multiplies by 1−χ(p), hence ζ(r)/L(r,χ) after summing exponents. replay/line_more.txt and CONNECTIONS.md for stronger pointwise rounding.  
**Artifacts:** REVIEW.tsv row 210, steps L210. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1855 REPORT.md ONE-299, three_line.py, line_more.txt, line_more.err, band_extra.py, coincidence.py, exact_run.py, multi_run.py, samcalc_v3_1.py, outbox.jsonl line 175 | REPORT.md L3778. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-211 | ONE-308 Recover six quadratic density values from durations**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM TernaryBall and PairedPrimeEngine inversion of ONE-307 at s=3 using m=3..2600, P=5, cubic taper at two scales and reflection. Six-point maximum absolute error below 0.0001. Review checked. ONE-307. replay/recover_fast.txt at P5,N2600 floor upper error in millionths 99, implying strict <.0001. Two scales cancel leading inverse-length bias, reflection removes antisymmetric error.  
**Artifacts:** REVIEW.tsv row 211, steps L211. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1075 REPORT.md ONE-308, weighted_data.py, weighted_data.txt, weighted_data.err, recover_rates.py, recover_rates.txt, recover_rates.err, recover_fast.py, recover_fast.txt, recover_fast.err, band_extra.py, weighted_duration.py, weighted_duration.txt, weighted_duration.err, wordinfo.py, periodlaw.py, multi_run.py, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 179 | REPORT.md L3888. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-212 | ONE-308a Fine grids amplify residuals**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. In ONE-308 at N=2600, P=23 two-scale error exceeds 0.15 on the same six points. Plain P=5 average misses by over 8. Review context. Same table P23 error .1513985 at x0 alone; recover_rates.txt plain P5 −8.03558. Refinement amplifies rather than automatically improving. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 212, steps L212. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2125 REPORT.md ONE-308a, weighted_data.py, weighted_data.txt, weighted_data.err, recover_rates.py, recover_rates.txt, recover_rates.err, recover_fast.py, recover_fast.txt, recover_fast.err, band_extra.py, weighted_duration.py, weighted_duration.txt, weighted_duration.err, wordinfo.py, periodlaw.py, multi_run.py, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 179. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-213 | ONE-308b Half-grid integration correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Earlier interpolation used the wrong polynomial at shared panel boundaries. Revised Simpson calculation fixes each stencil through its endpoints. Review context. Shared endpoint may have different extrapolants. Simpson exact for each quadratic only using that panel's stencil throughout. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 213, steps L213. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2347 REPORT.md ONE-308b, weighted_data.py, weighted_data.txt, weighted_data.err, recover_rates.py, recover_rates.txt, recover_rates.err, recover_fast.py, recover_fast.txt, recover_fast.err, band_extra.py, weighted_duration.py, weighted_duration.txt, weighted_duration.err, wordinfo.py, periodlaw.py, multi_run.py, coincidence.py, samcalc_v3_1.py, recover_prelim.py, recover_prelim.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-214 | ONE-309 Consecutive probabilities identify folded histograms**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM rational response for K≥3, one unknown rate population and s−1 uniform references with independent uniform phases, s=2..4. With folded density constant on d equal half-period bins, bracketed probabilities at lengths 1..d−1 give nonsingular systems for d=2..30. Review checked. ONE-271. Integrating 2(1−z) gives clipped fraction. Z1,Z2 fixed make second-difference inversion triangular. replay/rate_hist.txt rational inversion for 29·3=87 matrices.  
**Artifacts:** REVIEW.tsv row 214, steps L214. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1879 REPORT.md ONE-309, rate_hist.py, rate_hist.txt, rate_hist.err, wordinfo.py, samcalc_v3_1.py, outbox.jsonl line 180 | REPORT.md L3909. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-215 | ONE-310 Certified consecutive probability inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-309, s=K=3, densities (2i+1)/d for d=3,4,10,20,30. BallMatrix.solve_verified gives width below 10^−50 and the d=30 raw error gain rounds up to 3103209335949. Review checked. ONE-309. First raw bracket is (9−2+Z3)/81. Thus subtract seven after scaling. replay/rate_cert.txt confirms verified widths and ceiling 3103209335949.  
**Artifacts:** REVIEW.tsv row 215, steps L215. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1885 REPORT.md ONE-310, rate_cert.py, rate_cert.txt, rate_cert.err, multi_run.py, weighted_duration.py, coincidence.py, rate_hist.py, rate_hist.txt, rate_hist.err, wordinfo.py, samcalc_v3_1.py, outbox.jsonl line 180 | REPORT.md L3917. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-216 | ONE-310a Correction to survival scaling check**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Initial local comparison omitted 81 on the raw reference side, corrected in ONE-310. Review context. Uniform raw versus scaled survival differs by 3^4=81. Corrected in ONE-310. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 216, steps L216. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2353 REPORT.md ONE-310a, rate_cert.py, rate_cert.txt, rate_cert.err, multi_run.py, weighted_duration.py, coincidence.py, rate_hist.py, rate_hist.txt, rate_hist.err, wordinfo.py, samcalc_v3_1.py, rate_unscaled.py, rate_unscaled.err, rate_unscaled.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-217 | ONE-311 Three ticks read the triangle transform**  
**Status:** Unconditional  
**Summary & key equation(s):** For one unknown and s−1 uniform reference rates, s≥2, independent uniform phases and K≥3 bins, agreement probability on 0,k,2k affinely gives ∫ B(x)(1−2||kx||) dx. Binary triples are uninformative. Review checked. Equal successive increments conditional probability |1−2{x}|. Uniform increment patterns 00,11 together give half mass, aliased affine slopes combine for K≥3. Binary pairwise independence and sign reversal force all triples uniform.  
**Artifacts:** REVIEW.tsv row 217, steps L217. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1081 REPORT.md ONE-311, triple_rates.py, triple_rates.txt, triple_rates.err, triple64.txt, triple64.err, samcalc_v3_1.py, outbox.jsonl line 181 | REPORT.md L3936. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-218 | ONE-312 Continuous profile by odd Möbius inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-311 for all k≥1 determines every continuous folded density. Rescaled centered readings Σ_{j odd} C_(kj)/j² invert by the same sum with μ(j) multipliers. Review checked. ONE-311. Twice integrating gives odd 4/(π²j²). Absolute convergence permits grouping by product, odd divisor sum of μ kills all but one. Fejér kernels recover even continuous profile.  
**Artifacts:** REVIEW.tsv row 218, steps L218. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1891 REPORT.md ONE-312, REPORT.md ONE-311, outbox.jsonl line 181 | REPORT.md L3945. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-219 | ONE-313 Optimal number of triple measurements**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-311 for every d≥2, uniform folded bins on half-period with arbitrary density heights. k=1..d−1 suffices and is minimal among fixed scalar linear measurements. Worst density error gain from rescaled y is Θ(d). Review checked. ONE-312. Endpoint sines give signed a/n alias; absolute row tail ≤π²/8−1. Inverse DCT costs ≤π(d−1) by sinc. Opposite two-bin perturbation affects each scalar by ≤δ/d. Dimension lower bound applies inside positive simplex.  
**Artifacts:** REVIEW.tsv row 219, steps L219. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L25 REPORT.md ONE-313, triple_rates.py, triple_rates.txt, triple_rates.err, triple64.txt, triple64.err, samcalc_v3_1.py, outbox.jsonl line 181 | REPORT.md L3954. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-220 | ONE-314 Certified rational triple reader**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_div and BallMatrix at 96 trits for ONE-313, s=K=3. Raw probability gain ceiling 46724 at d=30, widths ≤10^−35 for increasing profiles at nine tested sizes through d=64. Review checked. ONE-313. Derivative of primitive on second half 2t−1. Raw scaling 1296/3 at K=s=3 gives ceil(432·108.15694846)=46724. replay/triple_rates.txt.  
**Artifacts:** REVIEW.tsv row 220, steps L220. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1087 REPORT.md ONE-314, triple_rates.py, triple_rates.txt, triple_rates.err, triple64.txt, triple64.err, samcalc_v3_1.py, rate_cert.txt, outbox.jsonl line 181 | REPORT.md L3968. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-221 | ONE-315 Four binary readings reduce to parity**  
**Status:** Unconditional  
**Summary & key equation(s):** One unknown and s−1 uniform reference rates, s≥2 with independent uniform phases, K=2. At 0,k,Lk,(L+1)k, integer L≥2,k≥1, parity kernel 1−4 min(||x||,||Lx||) gives agreement by two reference word probabilities 1/12 and 1/24. Review checked. Pair mismatch arcs translated by Lx have symmetric difference twice minimum circular distance. Bernoulli quadratic combination has zero curvature and matching jumps. Uniform mean parity 1/3 gives word masses (1±1/3)/16.  
**Artifacts:** REVIEW.tsv row 221, steps L221. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1093 REPORT.md ONE-315, binary_rates.py, binary_rates.txt, binary_rates.err, samcalc_v3_1.py, outbox.jsonl line 182 | REPORT.md L3982. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-222 | ONE-316 Dilation operators for binary data**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315. Removing the common Möbius-invertible sum gives A_L=2I+2X_L−X_(L−1)−X_(L+1) on cosine coefficients. For d equal folded bins, D_k=kC_k is odd periodic mod 2d. Review checked. ONE-315. Bernoulli cosine coefficient 1/(π²j²). Multiplying by k converts j^-2 to j^-3 and dilation l to X_l/l. Endpoint sine formula gives odd 2d periodicity.  
**Artifacts:** REVIEW.tsv row 222, steps L222. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1897 REPORT.md ONE-316, binary_rates.py, binary_rates.txt, binary_rates.err, samcalc_v3_1.py, outbox.jsonl lines 182–183 | REPORT.md L4003. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-223 | ONE-317 Binary four consecutive criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315 for L=2 and d≥2 equal folded bins. k=1..d−1 suffices iff 3∤d. For 3|d a step perturbation is invisible at all k. Continuous null series supported on powers of two. No control_outcome returned for local singular cases. Review checked. ONE-316. Multiply by three and reduce mod3 leaving signed permutation iff 3∤d. For 3|d sinusoid changes sign on doubling and vanishes on tripling. Powers-of-two coefficients cancel by geometric recursion. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 223, steps L223. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1099 REPORT.md ONE-317, binary_rates.py, binary_rates.txt, binary_rates.err, samcalc_v3_1.py, outbox.jsonl lines 182–185 | REPORT.md L4016. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-224 | ONE-318 All binary histograms at four ticks**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315 for any d≥2 equal folded bins. L=3 gives identification at k=1..d−1 by strict dominance on D. L=2d gives linear error gain. Review checked. ONE-316. Perturbation 17/12<2 for L3. L2d aliases ±1 and zero giving scalar 2+2/(L²−1), remaining tail ζ(2)−1<1.  
**Artifacts:** REVIEW.tsv row 224, steps L224. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1105 REPORT.md ONE-318, binary_rates.py, binary_rates.txt, binary_rates.err, samcalc_v3_1.py, outbox.jsonl lines 182–183 | REPORT.md L4024. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-225 | ONE-319 Sharp Fourier decay threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315 with L=3 and all positive k. The condition C_n=O(n^−α) ensures uniqueness exactly for α>0.6609630351624921329635961… given by 3^−α+(2^−α+4^−α)/2=1. The equality counterexample is continuous. Review checked. ONE-316. Weighted dilation norm j^-α yields strict contraction above root. Smooth-number support 2^a3^b closed under relevant inverse dilations, geometric product summable. Equality null by root definition. smooth_bound.txt.  
**Artifacts:** REVIEW.tsv row 225, steps L225. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1111 REPORT.md ONE-319, smooth_bound.py, smooth_bound.txt, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 184 | REPORT.md L4034. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-226 | ONE-320 One randomized binary probability suffices at each scale**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315, all k, continuous folded density. L=2,3 together suffice. A single uniform mixture on L=2,3,4 instead gives inverse norm ≤3/2 after the Möbius filter. For d≥2 equal folded bins just d−1 probabilities give O(d) gain. Review checked. ONE-316. A3+2A2 factors via X2²=X4, bounded null recurrence dies on c0. Uniform mixture leaves off-diagonal norm ≤1 against diagonal 5/3. Histogram extension a/n never enlarges errors.  
**Artifacts:** REVIEW.tsv row 226, steps L226. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L91 REPORT.md ONE-320, REPORT.md ONE-315, ONE-316, outbox.jsonl lines 182,186 | REPORT.md L4042. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-227 | ONE-321 Certified binary rate reader**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_div and BallMatrix under ONE-315 with s=3, L=2,3,2d and d=2,3,4,5,6,10,12,20,30. All nonsingular coordinate widths ≤10^−35. Singular at L=2 and d=3,6,12,30. No control_outcome returned. Review checked. Primitive derivative t²−t+1/6. binary_rates.txt confirms L2 singular exactly listed multiples three and gain ceilings 61944,43244. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 227, steps L227. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1903 REPORT.md ONE-321, binary_rates.py, binary_rates.txt, binary_rates.err, samcalc_v3_1.py, triple_rates.py, triple_rates.txt, triple_rates.err, triple64.txt, triple64.err, samcalc_v3_1.py, outbox.jsonl line 185 | REPORT.md L4052. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-228 | ONE-322 Independent integration of labels**  
**Status:** Unconditional  
**Summary & key equation(s):** Python rational check of ONE-309,311,315 at d=2..6, s=3 using increasing profile. All 45 binary schedules, 30 triples and 40 survival checks match. No control_outcome returned. Review checked. Midpoint integration exact between cut crossings since lengths affine there. rate_check.txt compares 45+30+40 schedules without frequency inversion. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 228, steps L228. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1909 REPORT.md ONE-322, rate_check.py, rate_check.txt, rate_check.err, rate_hist.py, wordinfo.py, triple_rates.py, binary_rates.py, samcalc_v3_1.py | REPORT.md L4056. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-229 | ONE-323 Sharp decay law for every spacing**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315 with integer L≥2. The condition C_k=O(k^−α) ensures uniqueness exactly above the root 2L^−α+(L−1)^−α+(L+1)^−α=2. Every L≥3 suffices for all folded histograms. Review checked. ONE-316. Prime in L coprime to neighbors gives phase π/a at that prime. Multiplicativity yields annihilation at threshold, real part survives at 1. Root decreases by pointwise monotonicity.  
**Artifacts:** REVIEW.tsv row 229, steps L229. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1117 REPORT.md ONE-323, binary_mix.py, binary_mix.txt, binary_mix.err, binary_rates.py, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 187 | REPORT.md L4060. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-230 | ONE-324 Optimal spacing mixture for the contraction bound**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315 random L in {2,…,M}, M≥2. Maximum diagonal minus off-diagonal absolute sum on the filtered dilation operator is 2−4/floor(M²/4), attained by triangular weights. At M=4 these are 1/4,1/2,1/4. Review checked. Summation by parts gives Σt_i u_i=1. Positive mass ≥1/max u, attained with single positive curvature. M4 gives (7I+2X3−X5)/4. binary_mix.txt.  
**Artifacts:** REVIEW.tsv row 230, steps L230. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L1915 REPORT.md ONE-324, binary_mix.py, binary_mix.txt, binary_mix.err, binary_rates.py, coincidence.py, samcalc_v3_1.py | REPORT.md L4070. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-231 | ONE-352 Hidden-step coefficient**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For ONE-265 two batches on a binary 2(2b²+2b+1)a² ring with fixed b false replies, dyadic a and hidden unit step, the leading logarithmic overhead coefficient is unresolved. Review context. ONE-265. Distinguish unknown step from known-step allocations. Leading two-batch penalty still requires matching construction and lower bound.  
**Artifacts:** REVIEW.tsv row 231, steps L231. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2149 REPORT.md ONE-352, REPORT.md ONE-265–270, batch_fault.py, batch_fault.txt | REPORT.md L4504. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-232 | ONE-353 Duration band growth**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Under ONE-281 for independent continuous uniform clocks the asymptotic number of normalized duration support components as s grows remains open. Exact counts at s=3,4,5 and lower bounds from ONE-284 are available. Review context. ONE-284 gives unbounded lower growth through valuation patterns. ONE-287 finite counts do not determine asymptotic growth.  
**Artifacts:** REVIEW.tsv row 232, steps L232. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2155 REPORT.md ONE-353, REPORT.md ONE-281–288, pulse_bands.py, pulse_bands.txt, band_extra.py, band_extra.txt, band_edges.py, band_edges.txt | REPORT.md L4505. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-233 | ONE-354 Consecutive rank at larger orders**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For one unknown folded d-bin density and s−1 uniform references at K≥3, general invertibility of the bracketed-duration system from lengths 1..d−1 is open beyond ONE-309. Review context. ONE-309 finite consecutive rank only. ONE-313 resolves spaced triples, leaving full consecutive determinant open.  
**Artifacts:** REVIEW.tsv row 233, steps L233. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2161 REPORT.md ONE-354, REPORT.md ONE-309, rate_hist.py, rate_hist.txt, rate_cert.py, rate_cert.txt | REPORT.md L4506. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-234 | ONE-355 Intermediate separation and statistical cost**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For odd N equal bins with heights in [1/2,3/2], M fresh independent uniform-phase trials and binary pairs with adjustable offsets, optimum risk between spans one and floor(N/2) remains open. Review context. Pair-offset estimation between unit span and half-grid remains open. Need uniform risk dependence on allowed span.  
**Artifacts:** REVIEW.tsv row 234, steps L234. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2167 REPORT.md ONE-355, REPORT.md ONE-339–340, ONE-345, ONE-348, short_pairs.py, short_pairs.txt, short_shift.py, short_shift.txt | REPORT.md L4507. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-235 | ONE-356 Native receipt register**  
**Status:** Unconditional  
**Summary & key equation(s):** Duck 2.3.5 core 0.11.3. All eleven peer tasks completed. None declared as control, no control_outcome returned. Later status reported admission closed. The later compositions are offline. Review checked. one_records. Parsed eleven retained returns individually. All COMPLETED without control_outcome, consistent with native_list.txt. Offline work after native_close.txt.  
**Artifacts:** REVIEW.tsv row 235, steps L235. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2173 REPORT.md ONE-356, native_list.txt, native_close.txt, ONE_SCAN30 ONE_SCAN30.json ONE_SCAN30.submitted.json ONE_SCAN30.return.json, ONE_EARLY EARLY.json EARLY.submitted.json EARLY.return.json, ONE_LATE LATE.json LATE.submitted.json LATE.return.json, ONE_FUTURE FUTURE.json FUTURE.submitted.json FUTURE.return.json, ONE_INFO8 ONE_INFO8.json ONE_INFO8.submitted.json ONE_INFO8.return.json, ONE_INFO64 ONE_INFO64.json ONE_INFO64.submitted.json ONE_INFO64.return.json, ONE_DIRECT8 ONE_DIRECT8.json ONE_DIRECT8.submitted.json ONE_DIRECT8.return.json, ONE_EVAL8 ONE_EVAL8.json ONE_EVAL8.submitted.json ONE_EVAL8.return.json, ONE_EVAL64 ONE_EVAL64.json ONE_EVAL64.submitted.json ONE_EVAL64.return.json, ONE_SCALE360 scale360.json scale360.submitted.json scale360.return.json, ONE_CARRY carry.json carry.submitted.json carry.return.json | REPORT.md L4511. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-236 | ONE-356a Rank transcript format**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. The local whole-file JSON parse of rank.json failed because of a footer after the object. The full ONE_SCAN30 receipt supplies machine-readable data. Review context. one_records raw_decode leaves preview footer beginning left out of this view. ONE_SCAN30.return.json parses directly. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 236, steps L236. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2377 REPORT.md ONE-356a, rank.json, ONE_SCAN30.json, ONE_SCAN30.submitted.json, ONE_SCAN30.return.json (ONE_SCAN30), native_list.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-237 | ONE-357 Offline provenance and evidence coverage**  
**Status:** Unconditional  
**Summary & key equation(s):** Unmodified SAMcalc 3.1.0 and staged companion/test files mapped byte-identically in SOURCE.txt, 14 offline tests passed. Index reconciliation uses the retained evidence and native receipt records. Review checked. one_records verifies all six SOURCE.txt hashes, matching each staged pair. regression.txt records 14 tests. Local replay engine identical.  
**Artifacts:** REVIEW.tsv row 237, steps L237. Local replay directory replay/. Parent ONE RESULTS_INDEX.md L2179 REPORT.md ONE-357, SOURCE.txt, READING_NOTES.md, samcalc_v3_1.py, sam_gaussian_kernel.py, test_v31.py, regression.txt, CAPABILITIES.md, GUIDE.md, UPDATE_INDEX.md, UPGRADE_INDEX.md, order_index.py, reconcile.py, coverage.txt, native_list.txt, outbox.jsonl | REPORT.md L4533. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-238 | TWO-46 Inverted scale and incompatible starts**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. First abstract search erroneously multiplied by g instead of 2/g. Its route optima superseded by TWO-44. Direct physical checks found no shared start and finish for three initial pairs tried. TWO-45 adds AA to enable both loops. Review context. TWO-44. Primitive normalization of A uses gcd(2,p−q), scalar 2/g. Ratio equality does not ensure common supports. AA prefix in TWO-45 addresses that obstruction. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 238, steps L238. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2035 REPORT.md TWO-46, routes_first.py, routes_first.txt, witnesses_first.txt, physical.py, physical.txt, routes.py, witnesses.py, witnesses.txt, loops.py, loops.txt, compare.py, compare.txt. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, geometry.py, labels.py, line.py, program.py, reach.py, samcalc_v3_1.py, scan.py, support.py, words.py | REPORT.md L549. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-239 | TWO-47 Reset-inclusive route optimization**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-30 single transcript from zero to a prescribed posterior. Pointwise mass dominance up to last point label closes after 544 pops. Ratio 32/17 on support 1 gives efficient times 14,15 with relative gain 8/3. At 85/44 on support 2 gain is 256/3. Local direct replay, no control_outcome returned. Review checked. TWO/full.txt. Support dominance propagates through positive edges only for point target normalization. Last reset separates suffix. Loop removal at ratio two costs factor 2/3. (704/88)/3=8/3, (88576/346)/3=256/3.  
**Artifacts:** REVIEW.tsv row 239, steps L239. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L253 REPORT.md TWO-47, full.py, full.txt, inventory.py, inventory.txt, physical.py, routes.py, dense.py, reach.py, alphabet.py, labels.py, family.py, line.py, geometry.py, control.py, support.py, back.py, scan.py, samcalc_v3_1.py, outbox.jsonl line 30 | REPORT.md L551. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-240 | TWO-48 Support-independent efficient routes**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-30 from zero, single specified branch, variable posterior ratio r≥1 rational. Except r=1,2 all fifteen supports have identical efficient (time,probability) pairs attainable after two certain steps without further resets. Scalar recursion matched physical search at all reduced 3≤p≤100, 1≤q≤p. No control_outcome returned. Review checked. TWO-47. Ratio3 via A at one beats B at two. Every other inverse path must pass 3 before base exception. Both predecessor types available on every target. TWO/front.txt matches through 100.  
**Artifacts:** REVIEW.tsv row 240, steps L240. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L109 REPORT.md TWO-48, front.py, front.txt, auditfront.py, auditfront.txt, full.py, full.txt, transfercheck.py, transfercheck.txt, physical.py, dense.py, line.py, samcalc_v3_1.py, outbox.jsonl line 31. Local imports include alphabet.py, back.py, control.py, family.py, geometry.py, labels.py, reach.py, routes.py, scan.py, support.py | REPORT.md L570. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-241 | TWO-49 Five efficient stopping times**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-48 reduced ratios with numerator 3…1500. Counts by frontier size 1…5 are 578976,99535,5441,227,1. At 1423/610 efficient times 34…38 each add a probability factor 4/3. Three example frontiers replayed on all supports. No control_outcome returned. Review checked. TWO/large.txt. Primitive recursion dominance compares powers of 2 and 3 exactly. At 1423/610 each extra tick adds two scale bits, ratio 4/3. Counts sum 684180.  
**Artifacts:** REVIEW.tsv row 241, steps L241. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L259 REPORT.md TWO-49, large.py, large.txt, front.py, front.txt, auditfront.py, auditfront.txt, full.py, full.txt, inventory.py, inventory.txt, physical.py, dense.py, line.py, samcalc_v3_1.py, outbox.jsonl line 31. Local imports include alphabet.py, back.py, control.py, family.py, geometry.py, labels.py, reach.py, routes.py, scan.py, support.py | REPORT.md L578. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-242 | TWO-50 Unbounded tradeoffs for repeated operations**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-40 nonreset words required to realize the same projective map M on all entering ratios at each of m checkpoints. Exactly m+1 efficient choices, time 45m+3j, probability multiplier (32/27)^j over all-short. From zero add common three-step preparation, intermediate supports free. Local replays m=1,2,3,5,10. No control_outcome returned. Review checked. TWO/checkpoints.txt. Projective equality implies proportional matrices. Determinant fixes scale ratio 2^5. Independent stages multiply by 32/27 per three extra ticks. Dominated replacements preserve checkpoint ratios.  
**Artifacts:** REVIEW.tsv row 242, steps L242. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L241 REPORT.md TWO-50, checkpoints.py, checkpoints.txt, efficient.py, efficient.txt, exactmat.py, quotient.py, words.py, examine.py, front.py, full.py, physical.py, dense.py, line.py, samcalc_v3_1.py, outbox.jsonl line 32. Local imports include alphabet.py, back.py, control.py, family.py, geometry.py, labels.py, reach.py, routes.py, scan.py, support.py | REPORT.md L584. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-243 | TWO-51 First two unrestricted powers**  
**Status:** Unconditional  
**Summary & key equation(s):** Removing TWO-50 checkpoints leaves two and three efficient zero-start choices at M(3),M²(3) respectively. M² as an all-input map has three efficient choices as well. Review checked. TWO-53 replay in TWO/prune.txt subsumes k1,2. After A common prefix remove one step to obtain map lengths 90,93,96. Applying any competing map at 3 preserves dominance.  
**Artifacts:** REVIEW.tsv row 243, steps L243. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L247 REPORT.md TWO-51, powerseed.py, powerseed.txt, powers.py, powers.txt, efficient.txt, exactmat.py, quotient.py, words.py, examine.py, front.py, checkpoints.py, checkpoints.txt, outbox.jsonl line 32. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, full.py, geometry.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py | REPORT.md L610. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-244 | TWO-51D Third power resource ceiling**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-51 third powers interrupted under eight and twelve second exploratory limits and 1200000 KiB virtual-memory ceiling. Unbounded unrestricted frontier unresolved. No control_outcome returned. TWO-53 resolves the bounded cases through four. Review context. TWO-53 resolves third-power resource ceiling through four. Unbounded unrestricted powers still separate from TWO-58 spaced products. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 244, steps L244. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2023 REPORT.md TWO-51, powers.py, powers.txt, powerseed.py, powerseed.txt, front.py, examine.py, exactmat.py. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, full.py, geometry.py, labels.py, line.py, physical.py, quotient.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py, words.py. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-245 | TWO-52 Quotient search and shortcuts**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Bounded matrix quotient searches for TWO-50. Initial pairs dominated in full-map comparison. Keeping two suffix symbols and pruning dominated prefixes yielded reusable alternatives. Short word and seed scans in REPORT. No global minimality claim. No control_outcome returned. Review context. Suffix preservation can reveal alternatives while prefix pruning requires identical map for extension. TWO-50 exact inverse search supersedes bounded search. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 245, steps L245. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2029 REPORT.md TWO-52, quotient.py, quotient.txt, examine.py, examine.txt, words.py, exactmat.py, exactmat.txt, efficient.py, efficient.txt, repeat.py, repeat.txt, seeds.py, seeds.txt, front.py. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, full.py, geometry.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py | REPORT.md L614. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-246 | TWO-52C Inverse recursion depth**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local Python recursion failed on long B runs in the matrix prefix search. Forced B batching succeeded. No control_outcome returned. Review context. Forced B run at p>3q subtracts q until p≤3q. Batching avoids recursion-depth fault. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 246, steps L246. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2287 REPORT.md TWO-52, exactmat_first.py, exactmat.py, efficient.py, efficient.txt. Local imports include quotient.py, words.py. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-247 | TWO-53 Pruning the unrestricted frontier**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-48 a reduced prefix p/q at binary scale e needs h≥e+ceil(log₂(p+q))−1 letters. This closes the unrestricted M^k(3) and all-input M^k frontiers through k=4 with k+1 pairs, superseding TWO-51D at k=3. No control_outcome returned. Review checked. Sum starts at 2 and at most doubles per letter. h≥e+ceil(log₂(p+q))−1 implies suffix bound since 2/3<1. TWO/prune.txt through 1674663 ratios, replacing TWO-51D.  
**Artifacts:** REVIEW.tsv row 247, steps L247. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L229 REPORT.md TWO-53, prune.py, prune.txt, checkpoints.py, checkpoints.txt, front.py, outbox.jsonl line 33. Local imports include alphabet.py, back.py, control.py, dense.py, exactmat.py, examine.py, family.py, full.py, geometry.py, labels.py, line.py, physical.py, quotient.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py, words.py | REPORT.md L620. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-248 | TWO-61 Constructive spacing for unbounded frontiers**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-58 with integer stage i≥1, K=68i, J=ceil(log₂(K+4)), C=J+23, F=K+C+(K+C+1)C, R=57i+F+C+2, Lᵢ≥F+R+C+J+4. Equality gives Ω(√(log q / log log q)) efficient choices along these reduced denominators. Twelve stages yield 13 efficient times 388118…388154 by threes. Local checks, no control_outcome returned. Review checked. TWO-58,59. Limiting adjugate error ≤S(P)2^(w+C₀). Extra J controls K+4. Halvings and bounded doublings give F. Clearing determinant forces shear zero since R−b+w_A exceeds 2(m−1)+F+C₀. TWO/stagespace.txt.  
**Artifacts:** REVIEW.tsv row 248, steps L248. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L469 REPORT.md TWO-58,59,61, stagespace.py, stagespace.txt, prune.py, barriers.py, barriers.txt, barriercheck.py, barriercheck.txt, outbox.jsonl line 39. Local imports include exactmat.py, quotient.py, words.py | REPORT.md L738. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-249 | TWO-61D Initial spacing comparison**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Preliminary spacing without J in last sum generated times 388009…388045 at stage twelve. Extra J adopted for the bound on (K+3)y−x in TWO-61. Local only, no control_outcome returned. Review context. Missing J failed to cover K+4 multiplier. Replace 388009 by 388118 as earliest stage twelve. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 249, steps L249. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2353 REPORT.md TWO-61D, spacing_first.py, spacing_first.txt, stagespace.py, stagespace.txt. Local imports include prune.py | REPORT.md L774. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-250 | TWO-62 Square-root growth in denominator bits**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-61 replace F by K+C+(min(K,4C)+C+1)C. Then Lᵢ can be linear in i and maximum frontier for reduced targets with ≤B denominator bits is Ω(√B). Twelve stages give 13 efficient times 138598…138634. Local checks, no control_outcome returned. Review checked. TWO-61. Completed B block last subtraction reduces sum by ≥5/4, hence <4C₀ blocks. Thus F=O(i+log²i), total Θ(m²). TWO/linearspace.txt.  
**Artifacts:** REVIEW.tsv row 250, steps L250. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L475 REPORT.md TWO-58–62, linearspace.py, linearspace.txt, stagespace.py, stagespace.txt, prune.py, barriers.py, barriers.txt, barriercheck.py, barriercheck.txt, outbox.jsonl line 40. Local imports include exactmat.py, quotient.py, words.py | REPORT.md L776. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-251 | TWO-63 Thirteen efficient times replayed on one final target**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed Gaussian graph, TWO-48 and TWO-65 with m=12, support 1, no intermediate checks required in the target. All 13 branches replayed at times 7454 through 7490 by threes, exponents 120 through 180 by fives relative to raw target. Local replay, no control_outcome returned. Review checked. TWO/compact.txt and compact_codes.txt. Thirteen realizations on support one. Each adds five scale bits at cost three steps, 32/27. Efficiency depends on TWO-65.  
**Artifacts:** REVIEW.tsv row 251, steps L251. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L481 REPORT.md TWO-63–65, compact.py, compact.txt, compact_codes.txt, checkpoints.py, full.py, linearspace.py, prune.py, limitdepth.py, limitdepth.txt, outbox.jsonl line 41. Local imports include alphabet.py, back.py, control.py, dense.py, exactmat.py, examine.py, family.py, front.py, geometry.py, labels.py, line.py, physical.py, quotient.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py, words.py | REPORT.md L786. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-252 | TWO-64 Maximum limiting inverse A counts**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact inverse recurrence from A^h M(2) until first one or two, h=0,2,…,12. Maximum A counts 38,49,51,53,55,57,59 respectively. Separate B counts and bulk-call maxima retained. Local checks, no control_outcome returned. Review checked. TWO/limitdepth.txt. Forced B above three, branch at two through three with stopping at one or two. Even h only as A reverses deviation. Max A counts 38,49,51,53,55,57,59.  
**Artifacts:** REVIEW.tsv row 252, steps L252. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L487 REPORT.md TWO-64, limitdepth.py, limitdepth.txt, prune.py, outbox.jsonl line 41 | REPORT.md L790. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-253 | TWO-65 Shorter initial separators**  
**Status:** Unconditional  
**Summary & key equation(s):** In TWO-61 stages 1≤i≤60 may use C=J+23, R=57i+2C+3 and L=R+59+2C+J+6. The inverse comparison uses row sums of W bounded by 2^(a+C) for a letters A and positive W⁻¹U. Review checked. TWO-64. Positive inverse coordinates ≥2^-a control row sums and adjugate independently of B length. L covers next-step comparison via J. Shear valuation ≤57m+2C₀<R. Thus shortened spacings valid through stage 60.  
**Artifacts:** REVIEW.tsv row 253, steps L253. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L493 REPORT.md TWO-58–65, compact.py, compact.txt, compact_codes.txt, limitdepth.py, limitdepth.txt, linearspace.py, prune.py, outbox.jsonl line 41. Local imports include alphabet.py, back.py, checkpoints.py, control.py, dense.py, exactmat.py, examine.py, family.py, front.py, full.py, geometry.py, labels.py, line.py, physical.py, quotient.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py, words.py | REPORT.md L794. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-254 | TWO-66 Hidden independent arithmetic**  
**Status:** Unconditional  
**Summary & key equation(s):** On the unique nonreset edges with fresh uniform simulated commands, every label fixes the first two letters. The third-letter A count c has successor multisets 223,123,113 respectively for c=1,2,3. After first B among letters from second onward, further letters iid with A probability 2/3 before survival weighting. Review checked. TWO/renew.txt. Average class rows 1 and 3 gives one of each successor, identical to row 2. Conditioning on second letter preserves uniform successor, B resets class distribution. Applies before survival weighting.  
**Artifacts:** REVIEW.tsv row 254, steps L254. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L511 REPORT.md TWO-66, laggraph.py, laggraph.txt, renew.py, renew.txt, outbox.jsonl line 42. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, geometry.py, iidsurv.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py | REPORT.md L808. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-255 | TWO-66D Preliminary support partitions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Local only, no control_outcome returned. Exact signature refinement for the full support graph gave 32 classes retaining action sets and explicit zero entries, 22 for averaged commands after zero removal. Minimality unexamined. Review context. Intermediate 32 and 22 labels use different transition signatures. TWO-66 retains only nonreset class information. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 255, steps L255. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2359 REPORT.md TWO-66D, lump.py, lump.txt, iid.py, iid.txt. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, geometry.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py | REPORT.md L822. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-256 | TWO-67 Four-mode survival law**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-68 survival probability has multipliers (2±√11)/9,−2/9,1/9 from n=2, mean reset time infimum 94/57 and supremum 309/88. Local direct checks on all 15 labels at (1,1),(1,0),(7,5) through 13 steps, no control_outcome returned. Review checked. TWO/renew.txt. Slot recurrence forces V1+V2=2V3 after update. Difference evolves by −A, center by 2A+B plus coupling. Characteristic factors give four multipliers after dividing by 9. Means affine in normalized entering coordinates.  
**Artifacts:** REVIEW.tsv row 256, steps L256. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L517 REPORT.md TWO-67, iidsurv.py, iidsurv.txt, renew.py, renew.txt, laggraph.py, laggraph.txt, outbox.jsonl line 43. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, geometry.py, labels.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py | REPORT.md L824. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-257 | TWO-67D Single quadratic misses modes**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local observation, no control_outcome returned. At segment 2, (1,1) uniform commands the quadratic for 2A+B gives unnormalized recurrence residuals −16,24,−48,… due to class imbalance. Review context. Quadratic misses −A modes. TWO-67 restores them via difference slot starting n≥2. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 257, steps L257. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2083 REPORT.md TWO-67, iidsurv.py, iidsurv.txt second row, renew.py, renew.txt. Local imports include alphabet.py, back.py, control.py, dense.py, family.py, geometry.py, labels.py, laggraph.py, line.py, physical.py, reach.py, routes.py, samcalc_v3_1.py, scan.py, support.py. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-258 | TWO-113 Continued fractions on odd five-level register**  
**Status:** Unconditional  
**Summary & key equation(s):** D=5 under TWO-111. Start ratio two, A sends r to 1+1/r and B to r+1. Every rational above one has a unique word. Review checked. D5 starts 2. B=r+1>2, A=1+1/r<2. Below 2 inverse q/(p−q) decreases numerator plus denominator, above subtract one. No predecessor at 2.  
**Artifacts:** REVIEW.tsv row 258, steps L258. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L721 REPORT.md TWO-113, oddregister.py, oddregister.txt, outbox.jsonl line 79. Local imports include family.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1504. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-259 | TWO-114 Dyadic forecast determinants and complete prediction readout**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-108 or TWO-111 let O have rows LA^j from j=0 through dimension minus one. Absolute determinant 2^(m(m+3)/2) even, 2^(m(m+1)/2) odd. Thus invertible on counts modulo every odd modulus, exact normalized forecasts recover word. Odd cosine modes omit last even mode. Local checks m=2,3,4,5,13 on words through length eight, no control_outcome returned. Review checked. TWO/forecastmatrix.txt. Right multiply O by A^-N and reverse. Zigzag first arrivals have magnitude 2^(1−j) even j≥1, 2^-j odd. Restore 2^(mN) yielding exponents m(m+3)/2 and m(m+1)/2, units mod odd.  
**Artifacts:** REVIEW.tsv row 259, steps L259. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L727 REPORT.md TWO-114, forecastmatrix.py, forecastmatrix.txt, forecast.py, wideregister.py, wideregister.txt, oddregister.py, oddregister.txt, outbox.jsonl lines 76,80–81. Local imports include family.py, samcalc_v3_1.py, scan.py | REPORT.md L1506. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-260 | TWO-115 Two predictions read even top**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-108 even register. First two zero probabilities give moments of j and j². Orthogonal quadratic residual gives last letter or empty status. Local checks through depth ten at D=5,7,9,11,27, no control_outcome returned. Review checked. TWO/forecast.txt. Weights 1,2,… give Df1=D−2Ej and D²f2=D²−2m(m+1)−2Ej². Orthogonal quadratic crosses twice, subtract secant of profile through roots to test curvature against seed.  
**Artifacts:** REVIEW.tsv row 260, steps L260. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L733 REPORT.md TWO-115, forecast.py, forecast.txt, forecastmatrix.py, forecastmatrix.txt, outbox.jsonl line 78. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1523. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-261 | TWO-116 One-prediction tie**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** TWO-108 even D=5. First opposite-ending tie by max length fourteen has D f₁=789/233. Through length seventeen D=7,9 have no ties. For D=5,7,9,11,27 first threshold crossings in B^n A then A or B at n=5,8,11,14,40. Local observations, no control_outcome returned. Review context. TWO/tieprobe.txt. D5 BBBBBBABBBBBAB and BBBBBBBAA tie at 789/233 for Df1, so TWO-115 needs second reading.  
**Artifacts:** REVIEW.tsv row 261, steps L261. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L739 REPORT.md TWO-116, forecast.py, forecast.txt, tieprobe.py, tieprobe.txt, wideregister.py, outbox.jsonl line 79. Local imports include family.py, samcalc_v3_1.py, scan.py | REPORT.md L1532. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-262 | TWO-117 A whole binary word from one forecast**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-111 the single exact (0,1) continuation probability uniquely determines every finite programmed word. Compare with the known-suffix seed, reversing order after an odd number of A letters. At D=9, 5662/8181 decodes to ABBAB. Review checked. Odd likelihood ratio order preserved by B suffix averages and reversed by A reversed prefixes. Strict covariance with decreasing score compares each decoded suffix to seed with parity of As. TWO/popword.txt includes D9.  
**Artifacts:** REVIEW.tsv row 262, steps L262. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L7 REPORT.md TWO-117–118, popword.py, popword.txt, oddregister.py, oddregister.txt, outbox.jsonl line 83, readregister.py, readregister.txt. Local imports include family.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1534. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-263 | TWO-118 Two forecasts decode the even register**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-108 the first two zero forecasts recover the entire word because right cumulative action cannot increase sign changes. Both readers checked for all lengths ≤9 at D=5,7,9,11,27 and length 1600 at D=9. Local checks, no control_outcome returned. Review checked. TWO/popword.txt. Transformed row combination annihilates 1,j forcing ≥2 changes, prefix sums and reversals preserve upper bound two. Positive j² normalization reads convexity. 10230 short tests plus length 1600.  
**Artifacts:** REVIEW.tsv row 263, steps L263. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L745 REPORT.md TWO-117–118, popword.py, popword.txt, wideregister.py, wideregister.txt, oddregister.py, outbox.jsonl line 84, readregister.py, readregister.txt. Local imports include family.py, samcalc_v3_1.py, scan.py | REPORT.md L1542. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-264 | TWO-119 Sharp most-recent-bit accuracy**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-111 nonempty words of length ≤n with n≥2. Nearest below and above 2/3 are B^(n−2)AA and B^(n−2)AB. At fixed m gaps asymptotic to 4(m−1)²/(3Dm(m+1)n) and 2(m−1)²/(3D(m+1)n). Review checked. By TWO-117 concentration maximum B^k, minimum B^(k−1)A, giving B^(n−2)AA,AB. After B^b second/first=(m−1)/(m+b), rest O(b^-2). First A leaves deficit at last, next A removes it from first, B from all. TWO/oddgap.txt.  
**Artifacts:** REVIEW.tsv row 264, steps L264. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L751 REPORT.md TWO-119–120, oddgap.py, oddgap.txt, popword.py, outbox.jsonl line 85. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1559. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-265 | TWO-120 Nearby word census and corrected asymptotic**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local only, no control_outcome returned. In m=2,3,4,5,13 the preliminary scaled A gap doubled the limit by missing a common factor. Corrected in TWO-119. At maximum lengths 4,8,12 the nearest nonempty words in this scan are A^(n−1) and A^n. Review context. TWO/oddgap.txt. D9 m4 A limit 36/540=1/15 rather than doubled 2/15. TWO-119 resolves.  
**Artifacts:** REVIEW.tsv row 265, steps L265. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2125 REPORT.md TWO-120, oddgap_first.py, oddgap_first.txt, oddgap.py, oddgap.txt, popword.py, outbox.jsonl line 85. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1569. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-266 | TWO-121 Sharp full forecast spacing**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-111 at D=5,7,9,11,27, spacing among first probabilities for all words through length n is Θ((1+2cos(π/D))^(−n)). Z distance contracts exactly by ρ=1/(1+2cos(π/D)) on A. At D=9 full precision is about 0.963 n trits. Review checked. For cosine f, Z=(f³·x)/(f·x) has ordered minors comparable to forecast by common signs. Triple angle contracts by ρ. Suffix length l gives cρ^l/(n−l+1)≥c'ρ^n via TWO-122 and seed separation. Pure A attains order.  
**Artifacts:** REVIEW.tsv row 266, steps L266. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L757 REPORT.md TWO-119–122, blockcone.py, blockcone.txt, spectralgap.py, spectralgap.txt, oddgap.py, oddgap.txt, outbox.jsonl lines 86–87. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1571. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-267 | TWO-122 Block removal certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-121 the positive minor and row comparisons terminate at respective maximum prefix depths 4,5,8,11,45 for D=5,7,9,11,27. SAMcalc 100-trit endpoints with integer propagation. Local checks, no control_outcome returned. Review checked. TWO/blockcone.txt. Prefix minor indicator u≤i<v≤j, reversal flips orientation. Minimum minor ratio above ρ^k times maximum row ratio squared pays for k removals. Finite short ends positive at depths 4,5,8,11,45.  
**Artifacts:** REVIEW.tsv row 267, steps L267. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L763 REPORT.md TWO-122, blockcone.py, blockcone.txt, outbox.jsonl line 87. Local imports include samcalc_v3_1.py | REPORT.md L1591. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-268 | TWO-131a Single-step energy monotonicity fails**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local only, no control_outcome returned. On row (72,−82,−26) an A raises H from 4564 to 5644. Review context. Energy can rise from 4564 to 5644 for (72,−82,−26)→(36,10,−72). TWO-132 amortizes.  
**Artifacts:** REVIEW.tsv row 268, steps L268. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2143 REPORT.md TWO-131. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-269 | TWO-132 Sharp linear bound in integer energy**  
**Status:** Unconditional  
**Summary & key equation(s):** In TWO-131 the length is O(H). General allowed rows (1,t−1,−t−1), integer t≥1, take exactly t² letters, H=t²+t+2. Review checked. At t=−x increase <x(2a−x)≤2a(a+x)/3, preceding A ignoring intervening B pays >a(a+x). B adds a to t. Thus O(H). Input (1,t−1,−t−1) stage lengths 2t−1 sum to t².  
**Artifacts:** REVIEW.tsv row 269, steps L269. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L811 REPORT.md TWO-132, outbox.jsonl line 93 | REPORT.md L1707. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-270 | TWO-133 Cutoff and rational scalar question for wider profiles**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Local only, no control_outcome returned. Mean offset j(m−1)/(2q), 1≤j<q, q=20,100,250 leaves 0,0,1 at m=3 and 11,87,235 at m=4 after 2000 tests. At m=3,j=233,q=250 extended check reaches length 3734. No repeat seen for m=4..7,q=2..99 in first 100 iterations. Review context. TWO/rowwalk.txt. D7 j233/250 takes 3734>2000, D9 still 235 unresolved at q250. Ceiling alone cannot decide.  
**Artifacts:** REVIEW.tsv row 270, steps L270. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L817 REPORT.md TWO-133, rowwalk.py, rowwalk.txt, rowlong.txt, outbox.jsonl line 93 | REPORT.md L1711. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-271 | TWO-134 Every eventually A forecast at D=9 is cubic**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd register D=9 with finite outer word and infinite A tail. A³−3A²+I=−hhᵀ for unscaled A and h=(1,0,−1,−1). Rational annihilators of the limiting A vector are multiples of hᵀ, unreachable by pulling back a scalar test. Review checked. TWO/cubicpast.txt. A³−3A²+I=−hhᵀ with h=(1,0,−1,−1), cubic has no ±1. Conjugates force sole rational annihilator h. Inverse B gives forbidden last zero, −A fixes h, no arithmetic seed.  
**Artifacts:** REVIEW.tsv row 271, steps L271. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L823 REPORT.md TWO-134, cubicpast.py, cubicpast.txt, popword.py, oddregister.py, outbox.jsonl line 94. Local imports include family.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1717. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-272 | TWO-135 Mixed periods require a unit root**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd D=9 mixed periodic tail, arbitrary finite prefix. Trace M exceeds absolute inverse trace so no quadratic pair. Rational scalar requires a linear factor X±1 and a dual eigenrow. Review checked. Mixed determinant one. Signed reversal inverse transpose maps B to I+N and A to −(I+N)J. Strict trace via binom(n+2,3)>binom(n,3). a>|c| excludes quadratic split leaving a unit root necessary. TWO/periodboth.txt.  
**Artifacts:** REVIEW.tsv row 272, steps L272. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L829 REPORT.md TWO-135, outbox.jsonl line 95 | REPORT.md L1731. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-273 | TWO-136 AAB backward closure**  
**Status:** Unconditional  
**Summary & key equation(s):** D=9 odd eventual AAB cycles have irrational forecast. Eigenrow (1,1,−1,−4) has only seven predecessors including itself under iterated sign-compatible inverses, none arithmetic. Review checked. TWO/predecessors.txt. AAB left unit row (1,1,−1,−4). Backward differences modulo sign with one change close on seven rows, none arithmetic.  
**Artifacts:** REVIEW.tsv row 273, steps L273. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L835 REPORT.md TWO-136, predecessors.py, predecessors.txt, outbox.jsonl line 95 | REPORT.md L1741. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-274 | TWO-137 Short mixed periods cannot yield rational forecasts**  
**Status:** Unconditional  
**Summary & key equation(s):** D=9 odd all mixed periods length 2..20 and any finite prefix. Only AAB powers up to rotation have ±1 root, excluded by TWO-136. Review checked. TWO/periodcount.txt and periodboth.txt. Burnside at 20 gives 52486 mixed necklaces. Unit tests 2+b=±(a+c) leave only rotations of AAB powers.  
**Artifacts:** REVIEW.tsv row 274, steps L274. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L841 REPORT.md TWO-137, periodboth.py, periodboth.txt, periodcount.py, periodcount.txt, periodfix.py, popword.py, outbox.jsonl line 95. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1747. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-275 | TWO-137a Signed trace diagnostic corrected**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local only, no control_outcome returned. AB signed polynomial at −1 is 1, initially −3 by using absolute inverse trace. TWO-137 directly tests both signs. Review context. AB requires signed −c, yields 1 versus −3 under absolute shortcut. TWO-137 uses signed test.  
**Artifacts:** REVIEW.tsv row 275, steps L275. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2389 REPORT.md TWO-137, periodscan.py, periodscan.txt, periodfix.py, periodfix.txt, periodboth.py, periodboth.txt. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-276 | TWO-138 Unbounded runs certified by binomial coefficients**  
**Status:** Unconditional  
**Summary & key equation(s):** D=9 odd mixed periods with 1..3 As, arbitrary finite prefix, always have irrational scalar forecast. Same for 4..5 As outside cyclic block patterns (1,2,1,2) and (1,2,1,2,2) with 2 denoting ≥2. Degree per run ≤4. Review checked. TWO/periodpoly.txt. Each block minor degree ≤r(4−r)≤4. Newton signs from differences, exceptional (1,2) coefficients 0,−1,−2,−1,0 vanish only at AAB.  
**Artifacts:** REVIEW.tsv row 276, steps L276. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L847 REPORT.md TWO-138, periodpoly.py, periodpoly.txt, periodfix.py, popword.py. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1753. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-277 | TWO-138a Mixed signs in two families**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-138 exceptional patterns have Newton coefficients of both signs. The simple sign certificate leaves their unrestricted run lengths unresolved. See TWO-139 for the four-A exception and TWO-140–141 for the five-block case. No control_outcome returned. Review context. Mixed signs at four and five blocks defeat coefficient test. TWO-139 handles four.  
**Artifacts:** REVIEW.tsv row 277, steps L277. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2149 REPORT.md TWO-138, periodpoly.py, periodpoly.txt. Local imports include family.py, oddregister.py, periodfix.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-278 | TWO-139 Cubic bracket resolves the four-A exception**  
**Status:** Unconditional  
**Summary & key equation(s):** Resolves k=4 in TWO-138a. D=9 odd, period blocks (1,x,1,y), 2≤x≤y, arbitrary prefix. For x≥100 unique unit-test root above x lies strictly between g−1 and g, g=(x³+9x²+2x+3)/3. Smaller x checked by exact bisection. Only AAB repetition at equality, already excluded. Review checked. TWO/bracket4.txt. For 36d on (1,x,1,y) divide y=x+z expansion by z⁴ for strict increase, diagonal x2 doubled AAB. Integral g=(x³+9x²+2x+3)/3 bounds crossing between g−1 and g by shifted signs x≥100, 98 smaller tested.  
**Artifacts:** REVIEW.tsv row 278, steps L278. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L853 REPORT.md TWO-139, periodpower.py, periodpower.txt, bracket4.py, bracket4.txt, periodpoly.py, periodfix.py, popword.py, outbox.jsonl line 96. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1763. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-279 | TWO-140 Five-block sign reversal**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** D=9 odd blocks (1,x,1,y,z), x,y,z≥2. Scaled signed test 432d changes sign between the large diagonal (degree nine term −2x³y³z³) and x large for fixed y,z (positive quartic). Integer zeros unresolved. Review context. Five blocks negative degree nine on diagonal versus positive x⁴ at fixed y,z. Real sign transition leaves integer zeros unresolved.  
**Artifacts:** REVIEW.tsv row 279, steps L279. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2155 REPORT.md TWO-139 final paragraph, periodpower.py, periodpower.txt, periodpoly.py, periodfix.py. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-280 | TWO-141 Necessary size for the five-block exception**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-140, any zero requires x≥60 and y,z≥10 by shifted coefficients and symmetry at fixed yz. The diagonal at x=60 reaches nonpositive values at 67..83 among 2..200. Review checked. TWO/fivebound.txt. Symmetric positive off-diagonal pairs minimized y=z at fixed yz. On t..t+1 bound below by constant plus negative shifted terms. x23..59 t2..200 then positive coefficients. Large box x≥60,y,z≥10.  
**Artifacts:** REVIEW.tsv row 280, steps L280. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2161 REPORT.md TWO-141, fivebound.py, fivebound.txt, periodpower.py, periodpoly.py, periodfix.py. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1781. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-281 | TWO-141a Simple shifted positivity runs out**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local only, no control_outcome returned. TWO-141 shift by two first gives a negative coefficient at x=23 (−60) and y=10 (−264), prompting fixed-product reduction. Review context. Initial coefficients −60 at x23 and −264 y10 obstruct direct positivity. TWO-141 uses subdivision.  
**Artifacts:** REVIEW.tsv row 281, steps L281. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2395 REPORT.md TWO-141, fivebound.py, fivebound.txt, periodpower.py, periodpoly.py, periodfix.py. Local imports include family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-282 | TWO-142 One conditional probability identifies a permutation signature**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, iid continuous samples or uniform permutation with at least one comparison and one more available. Exact conditional chance of changing direction identifies the entire comparison record up to simultaneous inequality reversal, even unknown length. Verified on all permutations of sizes 3..9. Review checked. TWO/turnread.txt. Reflect latest iid continuous sample. Seed 1−x, A prefix to 1−x, B suffix from x. Integral likelihood order as TWO-117 decodes up to inversion.  
**Artifacts:** REVIEW.tsv row 282, steps L282. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L13 REPORT.md TWO-142–143, turnread.py, turnread.txt, widthjet.py, popword.py, outbox.jsonl line 98. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1787. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-283 | TWO-143 Width expansion in Bernstein coefficients**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd register fixed finite word, D→∞. Forecast p_D=p_∞+C/D+O_word(D⁻²), p_∞ the permutation forecast, C computed by integrated correction g updated as Ag or Bg+f. All A gives C=0. Review checked. Midpoints h=2/D. A exact integration boundary, B adds lower strip f/D with upper loss O(D^-2) since f(1)=0. Quotient derivative gives centered g integral. Factorial Bernstein differences invert by cumulative sums. TWO/widthjet.txt.  
**Artifacts:** REVIEW.tsv row 283, steps L283. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L859 REPORT.md TWO-143–144, widthjet.py, widthjet.txt, popword.py, outbox.jsonl line 97. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1801. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-284 | TWO-144 Nonmonotone width response**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local only, no control_outcome returned. Odd BAA at D=9,27,81 first falls then rises, p_∞=35/54 and C=−11/486. Review context. TWO/widthjet.txt. BAA falls then rises over 9,27,81 despite C=−11/486 and limit 35/54.  
**Artifacts:** REVIEW.tsv row 284, steps L284. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L865 REPORT.md TWO-144, widthjet.py, widthjet.txt, popword.py, outbox.jsonl line 97. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1818. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-285 | TWO-144a Sign of first width correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** All chronological words through length 12 containing B had C of sign (−1)^(1+number of trailing As). General law initially unresolved. The universal sign is proved in TWO-145–146. No control_outcome returned. Review context. TWO/widthjet.txt. No exceptions through twelve. General resolution TWO-145–146.  
**Artifacts:** REVIEW.tsv row 285, steps L285. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L871 REPORT.md TWO-144, widthjet.py, widthjet.txt, popword.py, outbox.jsonl lines 97–98. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-286 | TWO-145 Last continuation fixes the side of the permutation limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Resolves TWO-144a. For any fixed chronological odd-register word containing B and ending in exactly j copies of A, sign(C)=(−1)^(j+1) in the D→∞ forecast expansion. Ratio g/f increases strictly after B and A reverses. Review checked. C=−Cov(x,g/f). A reverses by prefix averaging. B adds strictly increasing hazard by log concavity. AB derivative numerator F²(Δ+b−1). TWO-146 compares H^(1/k) convex to equal-mass line, yielding larger mean and endpoint. Single-power bracket convex with double zero at 1, giving (k+2)a+(k+1)b≥k+1 hence Δ≤1−b. Divergence rules out constancy.  
**Artifacts:** REVIEW.tsv row 286, steps L286. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L877 REPORT.md TWO-143–146, widthjet.py, widthjet.txt, popword.py, outbox.jsonl lines 97–102. Local imports include family.py, oddregister.py, samcalc_v3_1.py, scan.py, wideregister.py | REPORT.md L1820. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-287 | TWO-145a Missing endpoint in first sign argument**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local derivation only, no control_outcome returned. Chronological AB derivative needs Δ≤1−b, not just Δ≤1. TWO-146 supplies the missing bound. Review context. Differentiating added F(t) contributes f(t)∫F, hence b=(t−μ)f(t)/F. TWO-146 closes stronger bound.  
**Artifacts:** REVIEW.tsv row 287, steps L287. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2167 REPORT.md TWO-145–146, outbox.jsonl lines 99–102. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-288 | TWO-174 Grouped spacing law changes at five trits**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd register D=3^h for h=2,3,4 has minimum gap through n letters Θ((1+2cos(π/D))^(−n)). For every h≥5 inverse-gap nth roots have lower limit >3. At h=1 the register is degenerate. Resolves D=81 cutoff of TWO-123. Review checked. TWO-121,176,171. h=2..4 use closed graph or block proof. For h≥5, m≥121, T²/H increasing since 9(m−1)>m+18, k10 threshold 61. Rounding to cycles loses bounded factor. TWO/chainbound.txt.  
**Artifacts:** REVIEW.tsv row 288, steps L288. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1021 REPORT.md TWO-121–123, TWO-171, TWO-174–176, blockcone.py, blockcone.txt, block40.txt, chainbound.py, chainbound.txt, edges.txt, replay81.py, replay81.txt, outbox.jsonl lines 123–125. Local imports include samcalc_v3_1.py | REPORT.md L2234. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-289 | TWO-175 Finite-state comparison beyond word suffixes**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd-register ordered positive profiles, G_W=ρ^(−|W|)H|∧²W| and a_W=fW. Componentwise G_W>max(a_W/a_V)² G_V permits a redirect under arbitrary common right extension. Finite closure gives a uniform positive lower factor. Review checked. For ordered profiles wedge has one sign, so G comparison and each denominator bounded by max row ratio prove the redirect even for unequal lengths. Right extension acts first and preserves comparability. Root A exact via TWO-121.  
**Artifacts:** REVIEW.tsv row 289, steps L289. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1027 REPORT.md TWO-175, antichain.cpp, antichain.txt, edgegen.cpp, edges.txt, replay81.py, replay81.txt, outbox.jsonl lines 124–125. Local imports include samcalc_v3_1.py | REPORT.md L2244. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-290 | TWO-176 D=81 certificate replay**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc 100-trit initialization and outward binary64 intervals with gradual underflow, round-to-nearest. Depth 114, 23,190 states, 23,190 strict redirects plus root equality. Screening used 318,960,824 comparisons. Review checked. TWO/replay81.txt. 46379 edges plus exact loop, 23190 strict redirects at depth≤114. Confirmed ternary input endpoints by rational containment and outward nextafter updates. Minimum diagnostic slack 2.007e−6.  
**Artifacts:** REVIEW.tsv row 290, steps L290. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1033 REPORT.md TWO-176, antichain.cpp, antichain, antichain.txt, edgegen.cpp, edgegen, edges.txt, replay81.py, replay81.txt, blockcone.py, samcalc_v3_1.py, outbox.jsonl lines 124–125 | REPORT.md L2258. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-291 | TWO-177 Linear storage by adjacent slopes**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd-register dual state (a,d), d_i=G_(i,i+1)/(a_i a_(i+1)). G_ij=a_i a_j Σd_t on [i,j). Prefix ratios bound denominator on decreasing profiles. Linear work to extend, quadratic worst-case work to compare. Review checked. Divide numerator minor by a_i a_j to telescope monotone ratio differences. New successive averages differ by a_(i+1)Σ S_t d_t/(S_i S_(i+1)). Decreasing profiles decompose into prefix indicators with coefficients x_i−x_(i+1). TWO/slimverify.py.  
**Artifacts:** REVIEW.tsv row 291, steps L291. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1039 REPORT.md TWO-177, slim.cpp, slimverify.py, replay81.py, outbox.jsonl line 126. Local imports include samcalc_v3_1.py | REPORT.md L2278. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-292 | TWO-178 Full table screen and its cutoff**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Local floating screen only, no control_outcome returned. Prefix comparison with full tables reached 16,276 states at m=40 and stopped past 50,000 at m=59 depth 79. Compressed screen at 59 used 1,187,728 full comparisons. TWO-177 and TWO-179 give the compact replacement. Review context. Full-table candidate cutoff at 50000, m59 depth79 leaves edges missing. TWO-179 compressed redirect certificate replaces it.  
**Artifacts:** REVIEW.tsv row 292, steps L292. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2191 REPORT.md TWO-178, preedge.cpp, preedge, pre59, pre40.txt, pre59.txt, slim.cpp, slim59, slim59.log, slim59.txt, outbox.jsonl lines 126–127 | REPORT.md L2294. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-293 | TWO-179 Last small-width certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** D=119 compressed graph, depth 215, 169,985 states. SAMcalc 100-trit bounds, NumPy binary64 with gradual underflow and nearest rounding, outward 2^(−45) prefix allowance for ≤60 terms. Review checked. TWO/widths.log m59. Prefix sums of ≤60 positive bounded binary64 terms have relative error ≤60u/(1−60u), below 2^-45 allowance. All pair tests use lower new vs upper redirect with squared prefix ratio. Depth215, 169985 states.  
**Artifacts:** REVIEW.tsv row 293, steps L293. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1045 REPORT.md TWO-179, slim.cpp, slim59, slim59.log, slim59.txt, slimverify.py, slimcheck59.txt, replay81.py, samcalc_v3_1.py, outbox.jsonl lines 127–128 | REPORT.md L2296. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-294 | TWO-180 Exact all-turn spacing transition**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd-register gap through n letters Θ_D((1+2cos(π/D))^(−n)) for fixed odd 5≤D≤119. For fixed odd D≥121 it is O_D(b_D^(−n)) for some b_D>3. All 58 lower comparison certificates cover 1,311,038 states under TWO-179 arithmetic. Review checked. TWO/widths.log and chainbound.txt. TWO-177 bound on decreasing cone survives via right extension. m60 k9 componentwise lower scalar and upper minor inequalities iterate, L²/U>3⁹. TWO-171 covers m≥61. Small-width separation uses TWO-119.  
**Artifacts:** REVIEW.tsv row 294, steps L294. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L19 REPORT.md TWO-119,121–122,171–172,175,177–180, chainbound.py, chainbound.txt, slim.cpp, slimverify.py, replay81.py, samcalc_v3_1.py, widths.sh, low.txt, mid.txt, high.txt, slim59.txt, slim59.log, slimcheck59.txt, widths/genlow, widths/genmid, widths/genhigh, outbox.jsonl lines 126–129, widths/m2.edges, widths/m2.log, widths/m2.result, widths/m3.edges, widths/m3.log, widths/m3.result, widths/m4.edges, widths/m4.log, widths/m4.result, widths/m5.edges, widths/m5.log, widths/m5.result, widths/m6.edges, widths/m6.log, widths/m6.result, widths/m7.edges, widths/m7.log, widths/m7.result, widths/m8.edges, widths/m8.log, widths/m8.result, widths/m9.edges, widths/m9.log, widths/m9.result, widths/m10.edges, widths/m10.log, widths/m10.result, widths/m11.edges, widths/m11.log, widths/m11.result, widths/m12.edges, widths/m12.log, widths/m12.result, widths/m13.edges, widths/m13.log, widths/m13.result, widths/m14.edges, widths/m14.log, widths/m14.result, widths/m15.edges, widths/m15.log, widths/m15.result, widths/m16.edges, widths/m16.log, widths/m16.result, widths/m17.edges, widths/m17.log, widths/m17.result, widths/m18.edges, widths/m18.log, widths/m18.result, widths/m19.edges, widths/m19.log, widths/m19.result, widths/m20.edges, widths/m20.log, widths/m20.result, widths/m21.edges, widths/m21.log, widths/m21.result, widths/m22.edges, widths/m22.log, widths/m22.result, widths/m23.edges, widths/m23.log, widths/m23.result, widths/m24.edges, widths/m24.log, widths/m24.result, widths/m25.edges, widths/m25.log, widths/m25.result, widths/m26.edges, widths/m26.log, widths/m26.result, widths/m27.edges, widths/m27.log, widths/m27.result, widths/m28.edges, widths/m28.log, widths/m28.result, widths/m29.edges, widths/m29.log, widths/m29.result, widths/m30.edges, widths/m30.log, widths/m30.result, widths/m31.edges, widths/m31.log, widths/m31.result, widths/m32.edges, widths/m32.log, widths/m32.result, widths/m33.edges, widths/m33.log, widths/m33.result, widths/m34.edges, widths/m34.log, widths/m34.result, widths/m35.edges, widths/m35.log, widths/m35.result, widths/m36.edges, widths/m36.log, widths/m36.result, widths/m37.edges, widths/m37.log, widths/m37.result, widths/m38.edges, widths/m38.log, widths/m38.result, widths/m39.edges, widths/m39.log, widths/m39.result, widths/m40.edges, widths/m40.log, widths/m40.result, widths/m41.edges, widths/m41.log, widths/m41.result, widths/m42.edges, widths/m42.log, widths/m42.result, widths/m43.edges, widths/m43.log, widths/m43.result, widths/m44.edges, widths/m44.log, widths/m44.result, widths/m45.edges, widths/m45.log, widths/m45.result, widths/m46.edges, widths/m46.log, widths/m46.result, widths/m47.edges, widths/m47.log, widths/m47.result, widths/m48.edges, widths/m48.log, widths/m48.result, widths/m49.edges, widths/m49.log, widths/m49.result, widths/m50.edges, widths/m50.log, widths/m50.result, widths/m51.edges, widths/m51.log, widths/m51.result, widths/m52.edges, widths/m52.log, widths/m52.result, widths/m53.edges, widths/m53.log, widths/m53.result, widths/m54.edges, widths/m54.log, widths/m54.result, widths/m55.edges, widths/m55.log, widths/m55.result, widths/m56.edges, widths/m56.log, widths/m56.result, widths/m57.edges, widths/m57.log, widths/m57.result, widths/m58.edges, widths/m58.log, widths/m58.result | REPORT.md L2302. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-295 | TWO-181 Every fixed width has one computable precision rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Odd D=2m+1≥5 minimum gap δ_n=Θ_m(β_m^(−n)), β_m→4. Maximal column-sum ratios L_n and U_n bracket β_m^n within fixed factors, yielding n log₃ β_m+O_m(1) trits. Review checked. TWO-182–183. Multiplicative compounds give submultiplicative upper and supermultiplicative lower, bounded quotient implies common root and constant-factor bounds. TWO-168 fixed k then k→∞ gives liminf 4 by central binomial, TWO-165 caps it.  
**Artifacts:** REVIEW.tsv row 295, steps L295. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1051 REPORT.md TWO-165,168,180–183, colrate.py, colrate.txt, samcalc_v3_1.py, outbox.jsonl lines 130–131 | REPORT.md L2322. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-296 | TWO-182 Bounded continuation runs in column maximizers**  
**Status:** Unconditional  
**Summary & key equation(s):** In TWO-181 no maximizing upper word contains K consecutive Bs for first k≥3m with 2^(k+5)>D⁶ binomial(k+m−2,m−1)². Hence U_n/L_n≤m^(16K). Review checked. Replacing B^k by B costs binomial² since minor action dominates B minors. A^(k−1) pays (2/D)^6·2^(k−1) strictly more. Four As in 4K dominate positive fourth powers. Column ratios bounded by m^(4K) and m^(8K), giving m^(16K).  
**Artifacts:** REVIEW.tsv row 296, steps L296. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1057 REPORT.md TWO-121,129,182, colrate.py, colrate.txt, outbox.jsonl line 130. Local imports include samcalc_v3_1.py | REPORT.md L2342. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-297 | TWO-183 Periodic approximation and direct brackets**  
**Status:** Unconditional  
**Summary & key equation(s):** In TWO-181 repeat an L_n maximizer to achieve at least L_n^(1/n) inverse-gap growth per letter, approaching β_m. Exact brackets at lengths 4,8,12,16 and m=2..5 via SAMcalc _matvec. Review checked. TWO/colrate.txt. Ordered normalized wedge controls gap by index range 1..m−1. Applying L maximizer repeatedly multiplies upper distance by ≤1/L per cycle. TWO-119 residual 1/(n−l+1) absorbed by β^(n−l).  
**Artifacts:** REVIEW.tsv row 297, steps L297. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1063 REPORT.md TWO-183, colrate.py, colrate.txt, samcalc_v3_1.py, outbox.jsonl line 131 | REPORT.md L2362. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-298 | TWO-211 Expanded submission and display recovery**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local only, no control_outcome returned. tee collided with the runner's expanded submission filename, and full display truncated at 12000 characters. Rebuilt with payload equality and intact-tail checks against actual files. Review context. TWO/taper_recover.txt. Rebuilt payload equals native TWO_TAPER4096 and file agrees after byte 500. COMPLETED, display truncation and overwritten prefix concern logging only.  
**Artifacts:** REVIEW.tsv row 298, steps L298. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2209 REPORT.md TWO-211, taper_recover.py, taper.overlap.txt, taper.cut.txt, taper.json, taper.submitted.json, gain.submitted.json, key TWO_TAPER4096 return taper.full.json | REPORT.md L2781. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-299 | TWO-212 Joint alphabet and history transition**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, asymptotic rank-register spacing. For n→∞, D=2m+1, θ_n=n^(4/3)/(m(log n)^(1/3))→θ finite, log(4^n δ_n)/(n log²n)^(1/3) tends to min ∫[(u′)²+θu⁴+1/3] over nonnegative H¹₀ functions of unit squared mass on a free finite interval. Includes permutation limit at θ=0. Review checked. TWO-213–215. q/L=T makes root-gradient coefficient one, Lq²/(mT)=θ_n gives quartic coefficient. Both bounds converge under unit L² mass, with permutation term zero.  
**Artifacts:** REVIEW.tsv row 299, steps L299. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L157 REPORT.md TWO-212–216, TWO-161–162, TWO-194–208, outbox.jsonl line 147 | REPORT.md L2783. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-300 | TWO-213 Unique arch by completing the square**  
**Status:** Unconditional  
**Summary & key equation(s):** Variational analysis under TWO-212. On the ascending half u′=√[(1−u²/M²)(1/3−θM²u²)] with M fixed by unit mass. I(0)=(6π²)^(1/3)/2 and I(θ)∼2√(θ/3) at infinity. Review checked. Square completion at max M charges two traversals. Substitution v=M sin φ gives mass strictly increasing 0→∞, derivative sign switches once. Above critical M use perfect square. Equality excludes plateau by mass. At θ0 minimize π²/t²+t/3.  
**Artifacts:** REVIEW.tsv row 300, steps L300. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1231 REPORT.md TWO-212–213, outbox.jsonl line 147 | REPORT.md L2798. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-301 | TWO-214 Finite rank correction and attainable bound**  
**Status:** Unconditional  
**Summary & key equation(s):** For positive chain lengths a+b=o(m), sorted weak pair log gain D_m=D+ab/m+O((a+b)/m+(a+b)³/m²). Under TWO-212 the rounded squared arch attains the upper bound on minimum spacing. Review checked. Rising products subtract a(a−1)/2 and b(b−1)/2 from (a+b)(a+b−3)/2 giving ab−a−b. Cubic remainder sums O(nq²/m²)=o(T). Endpoint lengths q/L²=log n pay o(T).  
**Artifacts:** REVIEW.tsv row 301, steps L301. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1237 REPORT.md TWO-166, TWO-206, TWO-212–214 | REPORT.md L2816. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-302 | TWO-215 Interpolation lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-212 for finite alphabets and log excess O((n log²n)^(1/3)), interpolating truncated root lengths at intervals (log n/n)^(1/3) bounds the functional above by the scaled log excess plus o(1). Review checked. Using TWO-198–200,207 strip bounds, n/m=o(1) absorbs unbalanced finite corrections. Product-to-average loss (y_i²−y_j²)²/2≤2n(Δy)². Selected length O(L), bounded gradient controls interpolation and unit renormalization.  
**Artifacts:** REVIEW.tsv row 302, steps L302. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1243 REPORT.md TWO-162, TWO-198–201, TWO-207–208, TWO-212–215 | REPORT.md L2831. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-303 | TWO-216 Near-minimal spacing forces a single arch**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-212 including permutations, pairs attaining limiting cost to o(1) in scaled units give interpolants converging uniformly and strongly in H¹ after zero extension. One active stretch contains n−o(n) samples. Review checked. After extension take weak H¹ and uniform limit plus limiting duration. Lower semicontinuity forces TWO-213 equality, hence convergence of gradient norms and strong convergence. Strict interior positivity puts every compact interior in one stretch, mass tends to one.  
**Artifacts:** REVIEW.tsv row 303, steps L303. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L163 REPORT.md TWO-212–216, outbox.jsonl line 149 | REPORT.md L2845. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-304 | TWO-217 Enclosing the transition curve**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc interval composition for 0≤z=3θM⁴<1 using three integrated binomial series. At z=1/2, I is in [2.265584626814,2.265584626815]. Local zero-parameter overlap check passed, no control_outcome returned. Review checked. TWO/arch.txt. Integrated sine powers multiply c_j by c_(j+i). All decrease, geometric tail with i=0 dominates. z=1/2 gives 2.265584626814..815 at 88 terms.  
**Artifacts:** REVIEW.tsv row 304, steps L304. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1249 REPORT.md TWO-213, TWO-217, arch.py, arch.txt, outbox.jsonl line 149. Local imports include samcalc_v3_1.py | REPORT.md L2849. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-305 | TWO-218 Sharp end correction for arbitrarily long histories**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, spacing at D=2m+1, m→∞, k₀=√(m log m)/2, R=√(k₀/log m), n/(k₀R)→∞. With the exact optimum β_m, log(β_m^n δ_n)∼4R log m/3. Consequently log(4^n δ_n)∼n√(log m/m). Review checked. TWO-219–221 using TWO-201 exact β. Each end costs 2/3, arbitrary middle cancels exactly. n/(k₀R)→∞ makes U subordinate to n√(log m/m), so leading unadjusted excess follows.  
**Artifacts:** REVIEW.tsv row 305, steps L305. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1255 REPORT.md TWO-218–221, TWO-192–201, outbox.jsonl lines 148,150–151 | REPORT.md L2862. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-306 | TWO-219 Exact subtraction on an open path**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-218 a cluster list k carries V=k log(β_m/b(m,k)), with V/log m=(1−k/k₀)²/4+o(1) uniformly for k/k₀ in compact positive ranges. On comparable joins tending to ratio one with diverging lengths o(m), the leading midpoint gain is (√a−√b)². Review checked. TWO-192,201 yield 1/4−x/2+x²/4 after subtracting best pure cost. Discrete triangular weights sum (a−b)² times half curvature ≈1/[2(a+b)], giving squared root distance. Equal joins incur zero comparison loss.  
**Artifacts:** REVIEW.tsv row 306, steps L306. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1261 REPORT.md TWO-192, TWO-195–201, TWO-215, TWO-218–219, outbox.jsonl line 150 | REPORT.md L2874. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-307 | TWO-220 Unavoidable transitions**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-218, pairs of normalized log cost O(R log m) reach d k₀ for every fixed 0<d<1 eventually. Two root-length passages cost at least 2∫₀¹(1−v²)dv in scaled units in the limit. Review checked. If all lists below d k₀ then V forces n=O(k₀R). O(U)=o(k₀) rules out macroscopic jumps, so two disjoint passages. AM-GM gives |Δv|(1−v²), backtracking only raises cost to cover [0,1] twice.  
**Artifacts:** REVIEW.tsv row 307, steps L307. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1267 REPORT.md TWO-218–220, outbox.jsonl line 151 | REPORT.md L2903. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-308 | TWO-221 A taper to an exact optimal period**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-218, rounded truncations of tanh²(x/2) times an exact maximizing k and an arbitrarily long middle of that k attain the limiting upper bound 4/3 as truncation distance tends to infinity after m→∞. Review checked. TWO-194,200. tanh(x/2) saturates square completion. Residual distribution on half ramp costs k₀/R²=log m at jumps. Regroup copies preserving all middle tests, bounded log loss on O(R) changed tests, hence no accumulation with middle length.  
**Artifacts:** REVIEW.tsv row 308, steps L308. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1273 REPORT.md TWO-194, TWO-200, TWO-214, TWO-218–221, outbox.jsonl lines 150–151 | REPORT.md L2916. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-309 | TWO-222 Logarithmic complement and Landen evaluation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc interval composition, w=−log(1−z)/2≥0. Each descent replaces w by log cosh(w/2)≤w/2. All six local overlap comparisons passed, no control_outcome returned. At z=99/100 and scale 80 the fast route uses 3 reductions and 11 terms versus 6037 direct terms. Review checked. Landen substitution changes K by 1+r and J by integrated derivative with vanishing endpoints. Complement w halves or better. TWO/landen.txt overlaps direct series including z=.99 with 3 reductions and 11 terms.  
**Artifacts:** REVIEW.tsv row 309, steps L309. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1279 REPORT.md TWO-217, TWO-222, arch.py, arch.txt, landen.py, landen.txt, outbox.jsonl line 152. Local imports include samcalc_v3_1.py | REPORT.md L2934. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-310 | TWO-223 Invert the curve at a specified width**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc interval bisection for positive θ_n from integers n,m≥2 with sufficient precision. For n=4096 and m=29524 the limiting model gives tL≈34.08 and M²q≈217.25, with intervals for the model only. Review checked. TWO/landen.txt. Strictly increasing θ via increasing J1. Overlap requires strict quarter exclusions. D59049 uses m29524, tL≈34.08, peak≈217.25.  
**Artifacts:** REVIEW.tsv row 310, steps L310. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1285 REPORT.md TWO-222–223, landen.py, landen.txt, outbox.jsonl line 152. Local imports include arch.py, samcalc_v3_1.py | REPORT.md L2947. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-311 | TWO-224 The end correction is already in the critical curve**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, for θ→∞ and M*=(3θ)^(−1/4), I=2√(θ/3)+8M*/(3√3)+O(M* exp(−cθ^(3/4))) for some c>0. The iterated scaled excess limit relative to β_m is 4/3, matching the simultaneous regime. Review checked. J grows as w near x=0, D→1 with exponentially small error by splitting at √s. Thus w comparable θ^(3/4). TWO/landen.txt ratio tends 8/(3√3), times √3/2 gives 4/3 sequentially.  
**Artifacts:** REVIEW.tsv row 311, steps L311. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1291 REPORT.md TWO-212–213, TWO-218, TWO-222–224, landen.py, landen.txt, outbox.jsonl line 152. Local imports include arch.py, samcalc_v3_1.py | REPORT.md L2957. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-312 | TWO-225 Sample a model arch into integer chains**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc native_sin composition for n≥2j and j≥2 with sufficient input accuracy. Landen substitution preserves fractional passage time. Squared sample midpoints provide integer design weights after normalization and rounding. Review checked. TWO/archdesign.txt. Reflect indices about center, invert half-time integral and scale sin², then enforce integer sum. Numerical choice separated from exact bound and gap.  
**Artifacts:** REVIEW.tsv row 312, steps L312. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1297 REPORT.md TWO-222–225, landen.py, archdesign.py, archdesign.txt. Local imports include arch.py, cuts.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, sparsecuts.py, taper.py, wideregister.py, widthjet.py | REPORT.md L2973. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-313 | TWO-226 Simultaneous optimal ordering for a spacing bound**  
**Status:** Unconditional  
**Summary & key equation(s):** For the sorted-list W,AW upper bound with any fixed multiset of chain lengths ≥2, finite m≥2 or permutation ranks, descending alternating placement minimizes the bound by attaining min(2Q,P+Q−2) directed adjacencies on every nested threshold pair of sizes P≥Q>0. Review checked. Concavity of log H makes mixed savings nonnegative. Top Q contiguous, next two extend both sides attaining nested degree cap min(2Q,P+Q−2). S/H increasing puts two smallest at ends. TWO/ordercheck.txt.  
**Artifacts:** REVIEW.tsv row 313, steps L313. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1303 REPORT.md TWO-214, TWO-226, archdesign.py, ordercheck.py, ordercheck.txt, outbox.jsonl line 153. Local imports include arch.py, cuts.py, family.py, landen.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, sparsecuts.py, taper.py, wideregister.py, widthjet.py | REPORT.md L2977. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-314 | TWO-227 Finite designs reduce actual log gap**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc native_log after exact signed cuts for W,AW at n=4096. At m=29524,9841,3280 arch log excess 142.750,181.338,259.553 versus sine 144.994,195.916,340.581 rounded. All finite pair bounds passed locally, no control_outcome returned. Review checked. TWO/archdesign.txt. Rational subtraction before log(4^4096 gap) avoids cancellation. At m3280 sine 340.581 drops to 259.553 below bound 267.849, 6498 summands.  
**Artifacts:** REVIEW.tsv row 314, steps L314. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1309 REPORT.md TWO-225–227, archdesign.py, archdesign.txt, landen.py, sparsecuts.py, cuts.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py | REPORT.md L2991. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-315 | TWO-228 Sorting the bound need not optimize the gap**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local exact comparison, no control_outcome returned. At j=2…5 and all lengths 2…5 (1360 lists per width), 81 of 121 multisets at m=2 and 6 at m=4 admit a strictly better actual ordering than every bound minimizer. None in this test at m=13,60 or in permutations. Both alternating orientations alone can lose in all five models. Review context. TWO/strictorder.txt. m2 lengths 223 ordered 322 yield 1/9875<2/19355 despite bound 48>36. Continuous ordering exceptions in ordercheck.txt allow bound ties.  
**Artifacts:** REVIEW.tsv row 315, steps L315. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1315 REPORT.md TWO-226–228, archdesign.py, ordercheck.py, ordercheck.txt, strictorder.py, strictorder.txt, sparsecuts.py, cuts.py. Local imports include arch.py, family.py, landen.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, taper.py, wideregister.py, widthjet.py | REPORT.md L3003. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-316 | TWO-229 Search for a strict permutation reversal**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, exact sparse counts with continuous ranks. No reversal against every bound minimizer for entries 2…b at (j,b)=(3,14),(4,9),(5,7),(6,5),(7,4) or the nine specified defect families at j=8,10,14,17. No control_outcome returned. General question open. Review context. TWO/ordersearch.txt and orderdefect.txt compare best exact gap against all bound minimizers. Continuous strict reversal remains open beyond enumerated families.  
**Artifacts:** REVIEW.tsv row 316, steps L316. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2215 REPORT.md TWO-229, ordersearch.py, ordersearch.txt, orderdefect.py, orderdefect.txt, archdesign.py, sparsecuts.py, cuts.py. Local imports include arch.py, family.py, landen.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, taper.py, wideregister.py, widthjet.py | REPORT.md L3007. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-317 | TWO-230 Two lower-order terms in minimum spacing**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, for bounded θ_n of TWO-212, n→∞ including permutations, log(4^n δ_n)=T I(θ_n)+L t[log log n/6+½ log(M²K/2)]+o(L). Duration t, height M and complete integral K are evaluated at θ_n itself. Review checked. TWO-231–235. c shift times t via envelope derivative gives L t loglog n/6. Truncation loses O(log^(-5/2)n) mass. Square defect e controls low-height duration O(b+e) via weighted variation and p bounded below, so log tail error e loglog n=o(1). At θ0 mean log sin=−log2 gives stated constant.  
**Artifacts:** REVIEW.tsv row 317, steps L317. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1321 REPORT.md TWO-207–208, TWO-212–216, TWO-230–235, outbox.jsonl lines 154–155 | REPORT.md L3011. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-318 | TWO-279 First corner of maximum distortion**  
**Status:** Unconditional  
**Summary & key equation(s):** For 0<s≤2.83 the optimizer changes from three to four positive sites exactly once, between 2.7461206778088 and 2.7461206778089. SAMcalc interval bounds on stationary values and derivatives establish the crossing and slope change. Review checked. TWO/firstswitch.txt. At fixed outer allocation unequal middle stationary point bc=1 is a minimum from sign (b−c)(1−bc). Surviving branch slope log(1+t) larger on four-site side by interval subdivision. Bisection gives 2.7461206778088..89.  
**Artifacts:** REVIEW.tsv row 318, steps L318. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L175 REPORT.md TWO-276–279, firstswitch.py, firstswitch.txt, firstswitch.log, landen.py, outbox.jsonl line 173. Local imports include arch.py, samcalc_v3_1.py | REPORT.md L3735. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-319 | TWO-280 Sharp long-history distortion including fixed ranks**  
**Status:** Unconditional  
**Summary & key equation(s):** For n/m→∞, m≥2 possibly fixed, h=m+1/2 and s=n/h, n log 4−max log R_m ∼ (3π²)^(1/3) h s^(1/3)(log s)^(2/3). R_m is the finite-to-continuous gap ratio of the same two words through n. Review checked. TWO-281,284. With h=m+1/2 minimize π²/t²+2t/3, derivative vanishes at t³=3π² giving t. Omitting half loses continuous prefactor at fixed m.  
**Artifacts:** REVIEW.tsv row 319, steps L319. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L181 REPORT.md TWO-164, TWO-207–208, TWO-263, TWO-280–284, outbox.jsonl lines 174–176 | REPORT.md L3745. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-320 | TWO-281 A sine design for maximal distortion**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-280, take J nearest (3π²s/log s)^(1/3) and rounded sine-squared lengths summing to n+1. The finite two-lane construction fixes list endpoints in separate half alphabets, giving cost at most the claimed asymptotic. Review checked. Squared sine shortest length ≍h log s. Fixing extremes in split alphabet costs bounded ratio even at M1. Twice m−1 minus (r−1)+(m−r−1) gives m. Half log q adds remaining half-rank in leading scale.  
**Artifacts:** REVIEW.tsv row 320, steps L320. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1591 REPORT.md TWO-206, TWO-259, TWO-280–281, outbox.jsonl line 176 | REPORT.md L3757. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-321 | TWO-282 Segment attenuation by determinant over permanent**  
**Status:** Unconditional  
**Summary & key equation(s):** For nonnegative matrices the largest absolute two-row minor divided by the corresponding permanent is submultiplicative. For two comparable long weak lists a,b enclosed by single falls the coefficient is O(H(a+b)/(S(a)S(b))) uniformly in outside ranks and m≥2. Review checked. Cauchy–Binet bounds numerator by product of attenuations times sum of pair permanents. Denominator includes these plus repeated-index terms. Endpoint low/high factors cancel via restricted free lists, leaving H(a+b)/S(a)S(b).  
**Artifacts:** REVIEW.tsv row 321, steps L321. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1597 REPORT.md TWO-194, TWO-281–282, outbox.jsonl lines 174–175 | REPORT.md L3784. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-322 | TWO-283 Removing short lists uniformly in rank count**  
**Status:** Unconditional  
**Summary & key equation(s):** In TWO-280 with total deficit O(T), T=h(s/log s)^(1/3) log s, three disjoint segment classes give Σmin(k_i,m)=O_K(T) at fixed sufficiently large cutoff K. Truncated root heights retain n−o(n) squared mass. Review checked. Three join colors avoid overlapping fall edges. Sum attenuation charges plus uncovered boundary costs controls Σmin(k,m). Removed mass on long lists ≤O(T/m)q/log⁴s=o(n) in squared norm, short mass O(T).  
**Artifacts:** REVIEW.tsv row 322, steps L322. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1603 REPORT.md TWO-207, TWO-280–283, outbox.jsonl line 175 | REPORT.md L3796. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-323 | TWO-284 Price per active join**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-283, finite price per active join is at least (2/3−o(1))m log s. The continuous prefactor adds (1/3−o(1))log s besides root energy, yielding the matching lower estimate on the deficit. Review checked. Merge stretches across one missing edge for segment bounds. Coefficient 2(m−1)−(m−2)=m even m2. Add Stirling half log for continuous model. Dirichlet eigenvalue 4sin²(π/(2J+2)) yields π²n/J² asymptotically.  
**Artifacts:** REVIEW.tsv row 323, steps L323. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1609 REPORT.md TWO-208, TWO-280–284, outbox.jsonl line 176 | REPORT.md L3808. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-324 | TWO-285 Finite distortion across regimes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc intervals and exact sparse counts. At n/m=2.8 rounded three-list beats four-list at m=100,400, losing at 1600. Long designs at n=1024,4096 and m=2,4,13,40 give deficits from 0.6836 to 0.9616 times the leading expression. Local comparison, no control_outcome returned. Review checked. TWO/distortdemo.txt. At s2.8 sign changes between 400 and 1600, compatible with shifted crossing. Long sine designs compare deficit using h, including m2.  
**Artifacts:** REVIEW.tsv row 324, steps L324. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1615 REPORT.md TWO-279–281, TWO-285, distortdemo.py, distortdemo.txt, distortdemo.log, firstswitch.py, enddesign.py, action.py, archdesign.py, sparsecuts.py, cuts.py, landen.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py | REPORT.md L3828. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-325 | TWO-286 Additive shift of a finite switch**  
**Status:** Unconditional  
**Summary & key equation(s):** For fixed j≥3 stationary designs at n/m in a compact positive range with positive limiting proportions, rounding with bounded errors to total n+d adds dλ+C to mV_j up to O(1/m). For the ordinary three- versus four-site designs at bounded offset from m s_* the shift D₁ is in [49.703111383,49.703111384]. Review checked. TWO/shift.txt. Euler endpoint yields −½log(1+x), strict separator adds −log(1+x). Stationarity makes bounded rounding linear term dλ. Slope difference ≈.012246 yields D1=49.703111383…  
**Artifacts:** REVIEW.tsv row 325, steps L325. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1621 REPORT.md TWO-264, TWO-279, TWO-285–286, shift.py, shift.txt, firstswitch.py, firstswitch.txt, distortdemo.py, enddesign.py, action.py, archdesign.py, sparsecuts.py, cuts.py, landen.py, taper.py. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py | REPORT.md L3834. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-326 | TWO-287 Use the initial branch as a full list**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-286 the auxiliary construction attains d=2, giving D₂ in [48.703111383,48.703111384]. At m=1600 the rounded four-list example surpasses the three-list example between n=4442 and 4443. Review checked. TWO/augmented.txt. Sum n+2 minus 2j plus 2(j−1)=n. Dropping first block removes k1. Extra unit changes D by exactly −1, D2=48.703111383…  
**Artifacts:** REVIEW.tsv row 326, steps L326. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1627 REPORT.md TWO-286–287, augmented.py, augmented.txt, shift.py, shift.txt, firstswitch.py, distortdemo.py, enddesign.py, action.py, archdesign.py, sparsecuts.py, cuts.py, landen.py, taper.py, outbox.jsonl line 178. Local imports include arch.py, family.py, oddregister.py, popword.py, samcalc_v3_1.py, scan.py, wideregister.py, widthjet.py | REPORT.md L3855. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-327 | TWO-288 Eventual exact search near the first corner**  
**Status:** Unconditional  
**Summary & key equation(s):** For n,m→∞ with n/m tending to a number in (0,2.83], an unrestricted maximum is eventually attained by TWO-287 at j=3 or 4, lengths within O(1) of the stationary profile times m. The D₂ offset selects the winning branch outside O(1/m) ambiguity at bounded offset. Review checked. TWO-289–291. Positive limiting forest joined strictly if disconnected. At winner λ>log(1+x_end). Bounded-tail strict acceptance loses ≤1+x via ρ^p≤x/(2x+y), paying missing separator. Reallocating d≥1 therefore improves. Negative constrained Hessian forces me²≤O(e+1/m), bounded integer radius.  
**Artifacts:** REVIEW.tsv row 327, steps L327. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1633 REPORT.md TWO-273–279, TWO-286–291, outbox.jsonl lines 177–179 | REPORT.md L3868. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-328 | TWO-317 Forbidden nodes in a continuous model**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc 320-trit backward intervals exclude every node 10^(−k), k=30,35,…,80, in any optimal right list of TWO-316. A visit to 10⁻³⁰ forces a ratio >1.0000122 after 104 updates. Review checked. TWO/lossorbitfine.txt. Stationarity quadratic selects positive root. Iterated ratio error ≤6y/.19<40y. k30 reversal after 104 with lower 1.00001220781290, same exclusion criterion at remaining sampled nodes.  
**Artifacts:** REVIEW.tsv row 328, steps L328. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1789 REPORT.md TWO-317, lossorbitfine.py, lossorbitfine.txt, lossrate.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 191. Local imports include arch.py | REPORT.md L4395. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-329 | TWO-317a Wide backward intervals**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** No control_outcome returned. Local backward intervals at 80 trits with exponents 7 through 25 straddled ratio one. TWO-317 resolves exclusion using other nodes. Review context. 80-trit straddling 1 gives no sign. TWO-317 changed precision and nodes.  
**Artifacts:** REVIEW.tsv row 329, steps L329. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2419 REPORT.md TWO-317a, lossorbit.py, lossorbit.txt, lossends.py, shrinkbest.py, landen.py, samcalc_v3_1.py. Local imports include arch.py | REPORT.md L4416. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-330 | TWO-318 A finite number of optimal shapes**  
**Status:** Unconditional  
**Summary & key equation(s):** For the TWO-310 right-end problem the set of optimal decreasing lists is finite modulo integer index shifts. Analytic tail matching, strict ordering and the forbidden point in TWO-317 exclude accumulation. Review checked. TWO-317. Near q Jacobi contraction factor 2c/(U″+2c)<1, near zero unique analytic tail. Accumulating zeros force local identical matching and constant stationary cost. Interior accumulation then clopen, excluded by forbidden node. Compact crossing band gives finite shifts.  
**Artifacts:** REVIEW.tsv row 330, steps L330. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1795 REPORT.md TWO-316–318, lossorbitfine.py, lossorbitfine.txt, lossrate.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 192. Local imports include arch.py | REPORT.md L4418. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-331 | TWO-319 Nonconstant periodic correction in a continuous loss model**  
**Status:** Unconditional  
**Summary & key equation(s):** For TWO-308 as S→∞, V(S)=ρS+C−qU″(q) dist(S,A+qℤ)²/(2S)+o(1/S), with finite nonempty offsets from optimal end masses. The scaled deficit approaches a nonconstant periodic function. Review checked. TWO-318 ensures summable offsets modulo q. Cuts averaged over log² S give squared errors O(1/(S log² S)). Middle S/q+o(S) nodes pay at least U″/2 times squared residual mass divided by count. Equal allocation attains.  
**Artifacts:** REVIEW.tsv row 331, steps L331. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1801 REPORT.md TWO-310–319, lossorbitfine.py, lossorbitfine.txt, lossrate.py, lossends.py, lossends.txt, shrinkbest.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 193. Local imports include arch.py | REPORT.md L4438. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-332 | TWO-320 Analytic entry band**  
**Status:** Unconditional  
**Summary & key equation(s):** Every TWO-316 optimal right orbit has a node in [1.30,2.95]·10⁻³⁸. Its ratio obeys analytic uncertainty ≤40|y| from the limiting value on |y|≤4·10⁻³⁸. SAMcalc certifies derivative bounds on the two stated disks. Review checked. TWO/lossderiv2.txt. 2.95·.443>1.30, so ratio forces band entry. Late 4A³−(Y+R)²A⁴ has only interior maximum on positive range, use endpoint minimum. Early contraction .7 with O(y) product derivative gives analytic start.  
**Artifacts:** REVIEW.tsv row 332, steps L332. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1807 REPORT.md TWO-320, lossderiv2.py, lossderiv2.txt, lossderiv2.log, lossorbitfine.py, lossrate.py, landen.py, samcalc_v3_1.py. Local imports include arch.py | REPORT.md L4468. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-333 | TWO-320a Loose square-root derivative bound**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local independent-factor bound reached 4.46088987 for the late y derivative, failing the limit 4. Corrected by the polynomial minimum in TWO-320. Review context. Independent factors produced 4.46088987>4. Joint polynomial minimum restores required bound in TWO-320.  
**Artifacts:** REVIEW.tsv row 333, steps L333. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2425 REPORT.md TWO-320a, lossderiv.py, lossderiv.txt, lossderiv.log, lossorbitfine.py, lossrate.py, landen.py, samcalc_v3_1.py. Local imports include arch.py | REPORT.md L4494. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-334 | TWO-321 Half-radius Taylor verification**  
**Status:** Unconditional  
**Summary & key equation(s):** For the entering band of TWO-320, 55 closed subintervals at degree 18 and scale 250 certify overshoot, reversal or derivative instability except on [1.87,1.96]·10⁻³⁸. There node 127 exceeds 3 and increases, and its ratio to node 128 decreases. Review checked. TWO/lossfixed.txt. Radius-half derivative error ≤2 times analytic remainder by Cauchy. 55 width .03 cells cover band, only three contiguous unique rows at 127. Checked error restitution after early/late replacement.  
**Artifacts:** REVIEW.tsv row 334, steps L334. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1813 REPORT.md TWO-321, lossfixed.py, lossfixed.txt, lossfixed.log, lossrate.py, lossderiv2.py, lossderiv2.txt, landen.py, samcalc_v3_1.py. Local imports include arch.py, lossorbitfine.py | REPORT.md L4496. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-335 | TWO-321a Direct disk overestimation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** No control_outcome returned. Initial 16 local pilots encountered wide enclosures at steps 115–116. Derivative payments resolved these pilots at varying indices before the fixed-index cover of TWO-321. Review context. Initial disks overestimated steps 115–116. TWO-321 uses analytic derivative charges and fixed index.  
**Artifacts:** REVIEW.tsv row 335, steps L335. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2431 REPORT.md TWO-321a, lossdisk.py, lossdisk.txt, lossdisk.log, lossdiag.py, lossdiag.txt, lossdisk2.py, lossdisk2.txt, lossdisk2.log, lossrate.py, landen.py, samcalc_v3_1.py. Local imports include arch.py | REPORT.md L4502. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-336 | TWO-322 Exactly one right end and a single phase**  
**Status:** Unconditional  
**Summary & key equation(s):** In the TWO-310 limiting optimization a Jacobi variation excludes negative sensitivities, and the maximum log excess excludes two solutions in the surviving interval. Exactly one minimizing right path exists up to shift, so TWO-319 has exactly one offset modulo q. Review checked. At first nonpositive Jacobi component truncate before it. Mixed term gives negative variation or perturb zero component upward. Surviving band y127 increases and ratio decreases so log difference grows at 128 then must attain positive interior maximum, contradicting ρ>2/25+1/16.  
**Artifacts:** REVIEW.tsv row 336, steps L336. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1819 REPORT.md TWO-316–322, lossfixed.py, lossfixed.txt, lossfixed.log, lossderiv2.py, lossderiv2.txt, lossrate.py, landen.py, samcalc_v3_1.py, outbox.jsonl line 194. Local imports include arch.py, lossorbitfine.py | REPORT.md L4504. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-337 | TWO-323 Phase and excess from certified profiles**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc residual and sensitivity estimates on the TWO-319 limiting model give C=0.76956091499660952, phase 1.01125772995073664 mod q and qU″(q)/2=0.02676684247906583 within 10⁻¹⁶ each. The values apply after the fixed-length rank limit. Review checked. TWO/lossseed2.txt, losslope.txt, lossanchor.txt. Log residual divided by .015 controls bulk. Earlier path error per node ≤5e−27/.00002 plus trial discrepancy, geometric tails summable. P−T=.769560914996609515…, offset 1.01125772995073664 after 421q.  
**Artifacts:** REVIEW.tsv row 337, steps L337. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L193 REPORT.md TWO-323, lossseed2.py, lossseed2.txt, lossseed2.log, losslope.py, losslope.txt, losslope.log, lossanchor.py, lossanchor.txt, lossanchor.log, lossrate.py, lossfixed.py, lossfixed.txt, landen.py, samcalc_v3_1.py, outbox.jsonl line 195. Local imports include arch.py | REPORT.md L4518. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-338 | TWO-323a Reciprocal error in left trial**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local initial shooting trial interchanged a boundary ratio and reciprocal, producing only two left entries. TWO-323 fixes the equation and checks the boundary residual explicitly. Review context. Left trial reversed ratio yields two entries. TWO-323 replaces boundary and verifies 203 left entries.  
**Artifacts:** REVIEW.tsv row 338, steps L338. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L2437 REPORT.md TWO-323a, lossseed.py, lossseed.txt, lossseed.log, lossseed2.py, lossseed2.txt, lossrate.py, landen.py, samcalc_v3_1.py. Local imports include arch.py | REPORT.md L4532. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-339 | TWO-324 Positive dimension reduction for two-row kernels**  
**Status:** Unconditional  
**Summary & key equation(s):** For integer k,m≥2 the absolute minor with sides a,b is (k−1)/(m+k−2)² times a sum of two c_(k−1) products weighted by B−A−1. The continuous version integrates weight B−A. The input increments are individual c_N entries. Review checked. Telescope h→h+1 product. Ratio subtraction yields B−A−1 and shifted kernels, arithmetic sum ab. B=m zero numerator ratio, B>m both products zero. Continuous exponent zero requires support indicator.  
**Artifacts:** REVIEW.tsv row 339, steps L339. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1825 REPORT.md TWO-324, outbox.jsonl line 196 | REPORT.md L4547. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-340 | TWO-325 Long runs without a balance restriction**  
**Status:** Unconditional  
**Summary & key equation(s):** In TWO-293 as m and the minimum of N,k_i grow, −log R_m=L+O(Σ(1/k_i+1/m)) including k₀=N. Independent-vertex normalization gives quadratic remainder O(Σ(1/k_i+1/m)²) after first corrections. Review checked. Expand log factor at l to [2+d+l−(1+x)(1+l)]/(m+k), sum gives P_d/m. Under independent vertices disjoint centered factors vanish, consecutive errors controlled by L² products yielding quadratic remainder via adjacent 2uv≤u²+v².  
**Artifacts:** REVIEW.tsv row 340, steps L340. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1831 REPORT.md TWO-325 | REPORT.md L4564. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-341 | TWO-326 Finite bulk correction flips at k=m**  
**Status:** Unconditional  
**Summary & key equation(s):** For TWO-325 the three-neighbor first coefficient D is uniformly bounded. Its equal-length specialization σ(x)=x(x−1)(2x+1)/[2(1+x)(2+x)²] corrects the limiting bulk loss per run by σ(x)/m at fixed positive x=k/m. Review checked. Substitute g=h=1/[x(2+x)] and g0=h0=1/(2x) into D giving σ. x=1 exact zero. For small x use g0−g=xyg0g≤1/4 and xg≤1 to control apparent poles.  
**Artifacts:** REVIEW.tsv row 341, steps L341. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1837 REPORT.md TWO-326, outbox.jsonl line 197 | REPORT.md L4591. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-342 | TWO-327 Simultaneous phase and finite-width correction**  
**Status:** Unconditional  
**Summary & key equation(s):** For TWO-293 pairs totaling n+1 ranks of run length with each length ≥K, S=(n+1)/m→∞, m≥cS² with fixed c>0, K/m^(1/3)→∞ and KS/m→0, maximum negative log ratio is V(S)+σ(q)S/(qm)+o(1/S). V is given by TWO-319. Review checked. TWO-319,326. Dyadic payment m/K³=o(1), log m/m+1/K²=o(1/S). Bulk count S/q+o(S) supplies σ(q). Zero-sum middle rounding leaves quadratic O(S/m²). End cutoff K/m=o(1/S).  
**Artifacts:** REVIEW.tsv row 342, steps L342. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1843 REPORT.md TWO-327, TWO-319, TWO-323, TWO-326 | REPORT.md L4619. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-343 | TWO-328 Coupling removes the small-run singularity**  
**Status:** Unconditional  
**Summary & key equation(s):** For sufficiently large minimum length and m, a shared exponential and geometric representation gives normalized edge difference O(1/m) in L² for arbitrary positive aspect ratios at ordinary vertices, with mixed marked-run expansion. The special input is paid separately. Review checked. Quantile h(a+b−h)=uab has derivative in [0,1] in either side, cell integrals B−A−1. Coupled exponential rounding controls index differences. Log derivative sum minus integral cancels leading k², leaving O(1/m) in L² by scaled moments.  
**Artifacts:** REVIEW.tsv row 343, steps L343. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1849 REPORT.md TWO-328, outbox.jsonl line 198 | REPORT.md L4653. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-344 | TWO-329 A fixed minimum run length suffices**  
**Status:** Unconditional  
**Summary & key equation(s):** The TWO-327 formula extends to m/(S log S)→∞, S→∞, KS/m→0, K≥K₀ an absolute sufficiently large integer, in the same TWO-293 pair family. The cutoff is sufficient, its least admissible value unknown. Review checked. TWO-328 charges short nodes uniformly. Delete mass a below H/m, lost ρa absorbs C a/K for sufficiently large fixed K. Phase displacement O(a/S) by Lipschitz squared periodic distance. log m/m=o(1/S) here.  
**Artifacts:** REVIEW.tsv row 344, steps L344. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1855 REPORT.md TWO-327–329 | REPORT.md L4692. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-345 | TWO-330 Charged difference of remainders**  
**Status:** Unconditional  
**Summary & key equation(s):** In TWO-328 after all ordinary first corrections D_i/m the remainder is O(ε₀+ε₁+Σ_{i=2}^j ε_i/m), ε_i=1/m+1/k_i. The kernel interpolation also controls the difference of second-order errors. Review checked. TWO-328 differentiated interpolation cancels common first-order term. Differencing adjacent centered products costs O((ε_i+ε_neighbor)/m) by replacing one factor, summable over connected strings. Initial ε0+ε1 retained.  
**Artifacts:** REVIEW.tsv row 345, steps L345. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1861 REPORT.md TWO-330, TWO-328 | REPORT.md L4725. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-346 | TWO-331 Telescoping short-run law**  
**Status:** Unconditional  
**Summary & key equation(s):** For any positive center x≤1 and nonnegative neighbors y,z, a=y/(y+x), b=x/(x+z), e=b−a, D=6[F(b)−F(a)]−3e²+2e³+O(x), F(t)=t−5t²/2+5t³/3. The uniform signed remainder controls arbitrary strings of small runs. Review checked. With a=y/(y+x), b=x/(x+z), expanding rational means leaves cubic in b−a. Residual e²(2e−3)≤−e² as |e|≤1. Consecutive b=a_next, so potential telescopes regardless of count.  
**Artifacts:** REVIEW.tsv row 346, steps L346. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1867 REPORT.md TWO-331, outbox.jsonl line 199 | REPORT.md L4747. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-347 | TWO-332 Phase persists for all S=o(m) in the long-run family**  
**Status:** Unconditional  
**Summary & key equation(s):** For TWO-293 pairs with every length including N ≥K≥K₀ sufficiently large absolute, S=(n+1)/m→∞, S=o(m), KS/m→0, maximum negative log ratio is ρS+C+σ(q)S/(qm)−qU″(q)dist(S,A+qℤ)²/(2S)+o(1/S). Extends TWO-327 and 329. Review checked. TWO-330,331. O(1) short strings by excursion cost. Dyadic remainder O(1/(mK)+Δ/K²) absorbed by deletion. Stationary end rounding costs O(log S/m²+1/(mK)), both o(1/S) for S=o(m). Requires KS/m→0 and large K in TWO-293 family.  
**Artifacts:** REVIEW.tsv row 347, steps L347. Local replay directory TWO/. Parent TWO RESULTS_INDEX.md L1873 REPORT.md TWO-319, TWO-323–332, outbox.jsonl line 200 | REPORT.md L4763. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-348 | THREE-70 Closest split across 4096 orders**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM plus Python. Posterior of THREE-68c. Unique best primary channel 3982, imbalance 5 vs 31 runner-up, exact scan 104.03 local process seconds. Small THREE-68b winner axis 0 cut −6. Separate flow checks, no control_outcome returned. Review checked. THREE/scan4096.jsonl, loss.log. Rotate preserving total, compare prefix masses bracketing half by nonnegativity. At 3 trits best imbalance 3 vs 17,149. Axis 3982 at 4096 achieves 5 vs 31 runner-up.  
**Artifacts:** REVIEW.tsv row 348, steps L348. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L379 REPORT.md THREE-70, scan.py, scan.log, scan3.jsonl, scan4096.jsonl, posterior3.json, posterior4096.json, posterior.py, unrank.py, evidence.py, arc.py, bridge.py, diagram.py, loss.py, loss.log, samcalc_v3_1.py, outbox.jsonl line 52 | REPORT.md L941. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-349 | THREE-70a Tiny information gaps**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM ScaledTernaryBall. For normalized output imbalance x with |x|<1, information gap to ideal half lies in [x²/2,x²/(2−2x²)]. At THREE-70 winner with p=0 and 1/10 about 2.74829818 and 1.75891083 times 10^(−3917) nats. No control_outcome returned. Review checked. Entropy derivative atanh x integrates termwise for |x|<1. First term lower, all coefficients ≤1/2 yield geometric upper. p=.1 scales leading loss by .64. THREE/loss.log.  
**Artifacts:** REVIEW.tsv row 349, steps L349. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L385 REPORT.md THREE-70, loss.py, loss.log, scan3.jsonl, scan4096.jsonl, posterior3.json, posterior4096.json, evidence.py, arc.py, bridge.py, diagram.py, samcalc_v3_1.py, outbox.jsonl line 52. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-350 | THREE-71 Two axes at eleven trits**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM plus C++17. All 11 trits with one wrong binary reply require exactly two available channels at optimum depth 22. Pair 0,5 and cyclic translates suffice. Local full transcript verification. No control_outcome returned. Review checked. THREE/verify.log. Added explicit axis assertions to manyverify.cpp including terminal codes. 177147×23=4074381 transcripts with axes 0,5. Single capacity 165518 insufficient. Negation maps inclusive threshold to complement at −t−1.  
**Artifacts:** REVIEW.tsv row 350, steps L350. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L391 REPORT.md THREE-71, pair.sh, pair.log, budget.cpp, manyverify.cpp, manyverify, dual11_5_64.bin, basis11.txt, depth.log, outbox.jsonl line 51 | REPORT.md L951. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-351 | THREE-71a Low budget attempts**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM plus C++17. Eleven trits with 22 steps and one wrong report, 0 paired with each other axis inconclusive at factors 1,4,16. Pair 0,5 resolved at 64. No control_outcome returned. Review context. THREE-71. Factors 1,4,16 run out before proof. Factor64 succeeds offset5. No control_outcome returned.  
**Artifacts:** REVIEW.tsv row 351, steps L351. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1675 REPORT.md THREE-71, pair.sh, pair.log, budget.cpp, basis11.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-352 | THREE-71b Other column distances**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM plus C++17. Pair 0 with offsets 1..4 at width 11 inconclusive with factors 64,256. No control_outcome returned. Review context. Offsets1..4 inconclusive even at 256. Cyclic transport of offset5 cannot settle other distances.  
**Artifacts:** REVIEW.tsv row 352, steps L352. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1681 REPORT.md THREE-71, extrapair.sh, extrapair.log, budget.cpp, basis11.txt. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-353 | THREE-72 External staircase**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Exact one-error ordered frontiers stream 512-byte row chunks. Losing pivot reflection (i,j)↔(j−1,i+1) halves its triangle. Local exact row comparison through 20, no control_outcome returned. Review checked. THREE/stream20.log byte matches parent tiles20.log. Reflection preserves sum and is involutive with fixed seam j=i+1 on losing overlap. Assertions enabled, newly compiled stream.cpp.  
**Artifacts:** REVIEW.tsv row 353, steps L353. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1033 REPORT.md THREE-72, stream.cpp, stream20.log, stream20.trace, tiles.cpp, tiles20.log | REPORT.md L959. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-354 | THREE-73 Polarity trap**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM posterior_query. T≥2, uniform 2^(T−1) items and a single independent fair common polarity. Repeated ordinary medians leave all possibilities, signed balance solves perfectly. Local T=2..10, no control_outcome returned. Review context. Fair common polarity leaves posterior unchanged after first query. Repeating it gives no information. Constant first reveals polarity, then T−1 noiseless bisections suffice. THREE/polarity.log.  
**Artifacts:** REVIEW.tsv row 354, steps L354. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L397 REPORT.md THREE-73, polarity.py, polarity.log, spectrum.py, samcalc_v3_1.py, outbox.jsonl lines 56–57 | REPORT.md L965. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-355 | THREE-74 Universal signed balancing**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Finite ordered X with specified joint law of X and T additive bit errors independent of strategy. Signed charge crossing with constants permitted. Competing density E R≤1−Σπ_i². Against any adaptive binary questions expected positive posterior surprise regret <0.805 nats. No control_outcome returned. Review checked. THREE/analytic.log. Signed prefix crossing gives δ²≤Σg² even with reversals. Fair-path mean of m²−Σm_i² decreases. At true atom w shared by both policies, E R≤1−Σπ² and E1/m*≤1. Cauchy with max log(1+v²)/v<.805 closes.  
**Artifacts:** REVIEW.tsv row 355, steps L355. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L115 REPORT.md THREE-74, analytic.py, analytic.log, spectrum.py, spectrum.log, samcalc_v3_1.py, outbox.jsonl lines 53–55 | REPORT.md L973. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-356 | THREE-75 Posterior spectrum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Under THREE-74 with w=2^T P(X,E), S=max(0,−log w), true surprise Z. Signed E exp(Z−S)≤2−Σπ_i², all policies E exp(S−Z)≤2. Local exponential checks, no control_outcome returned. Review checked. Exp(Z−S)=m/max(1,w)≤1+R, reciprocal ≤1+1/m. Apply THREE-74 and occupied path bound separately. Clipping handles w>1.  
**Artifacts:** REVIEW.tsv row 356, steps L356. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L403 REPORT.md THREE-75, spectrum.py, spectrum.log, outbox.jsonl line 55 | REPORT.md L1003. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-357 | THREE-75a List decoding**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Same joint law as THREE-74. Top-L signed miss probability ≤Pr(w≤a)+(1−Σπ_i²)/(La), all policies' success ≤Pr(w>a)+La, L≥1, a>0. For uniform K atoms posterior sampling succeeds at least w/(w+1−Σπ_i²), w=2^T/K. Review checked. L competitors of mass ≥w imply R≥La on missed w>a. Converse counts at most L2^T small atoms of probability ≤a2^-T by fixed-word error bijection.  
**Artifacts:** REVIEW.tsv row 357, steps L357. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1039 REPORT.md THREE-75, outbox.jsonl line 55. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-358 | THREE-76 Earlier smoothed entropy bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Same joint law as THREE-74. Decreasing curvature f''=1/max(1,x) gives one nat regret, superseding initial 1+1/e for independent flips. Both strengthened by THREE-74. Review checked. Centered second difference grows in step and decreases with base by decreasing curvature. Bound at m by largest-charge component. Smoothing error between zero and half, plus initial f(1)−Σf(π), costs ≤1−Σπ²/2.  
**Artifacts:** REVIEW.tsv row 358, steps L358. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1495 REPORT.md THREE-76, outbox.jsonl lines 53–55 | REPORT.md L1017. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-359 | THREE-77 Exhaustive small posterior tables**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM plus Python. Ordered 3 and 4 items, two-bit noise, exhaustive nonempty binary weight tables. Maximum signed-to-unrestricted gap (log 2)/2, plain median loses up to log 3 and log 4 against signed respectively. Also 480 seeded integer tables. No control_outcome returned. Review checked. THREE/spectrum.log. Minimize product m_y^m_y by independence of subtrees after chosen question. 4095 and 65535 tables. On 0001,0011,0001 masses 1,0,1,2 vs all ones give log2/2.  
**Artifacts:** REVIEW.tsv row 359, steps L359. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1045 REPORT.md THREE-77, spectrum.py, spectrum.log, spectrum_all3.json, spectrum_all4.json, spectrum_seed3_4.json, spectrum_seed4_3.json, spectrum_seed5_3.json, samcalc_v3_1.py | REPORT.md L1025. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-360 | THREE-77a Empty cell representation**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. Local harness indexed past an empty subtree represented by one zero, corrected by padding. No control_outcome returned. Review context. Empty child still has 2^remaining positions. Padding restores transcript indices in spectrum.py.  
**Artifacts:** REVIEW.tsv row 360, steps L360. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1687 REPORT.md THREE-77, spectrum_initial.py, spectrum.py, spectrum.log. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-361 | THREE-78 Hidden-state online search**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM plus Python. Uniform ordered population, two-state binary error transitions with common row normalizer. Signed crossing via AVL aggregates and deferred matrix products takes O(log(t+2)) node operations at step t. Local 120 trials ×100 updates. No control_outcome returned. Review checked. THREE/tree_test.log. Signed endpoints bracket desired mass, join preserves one bracket even for negative steps. Matrix product order follows reports. One split per step gives t+1 leaves, logarithmic AVL updates excluding bit cost.  
**Artifacts:** REVIEW.tsv row 361, steps L361. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L409 REPORT.md THREE-78, polarity_tree.py, tree_test.py, tree_test.log, samcalc_v3_1.py, outbox.jsonl line 58 | REPORT.md L1031. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-362 | THREE-78a Recover 4096 trits with 7591 wrong answers**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM plus Python. Seeded uniform word, fair initial polarity, independent switches with p=1/10. Unique posterior modes recover both words (64,320) and (4096,15000). Latter has 1481 changes, posterior error about 2.31412e−2208. No control_outcome returned. Review checked. THREE/decode.log. Replayed reports alone then compared word, digest, truth and total. 7591 wrong among 15000 still unique mode, alternatives 2.314118602896695616..617 e−2208. Distinct from mean risk.  
**Artifacts:** REVIEW.tsv row 362, steps L362. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L415 REPORT.md THREE-78, polarity_tree.py, polarity64.json, polarity64.log, polarity4096.json, polarity4096.log, decode.py, decode.log, recovered64.txt, recovered4096.txt, samcalc_v3_1.py, outbox.jsonl line 59. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-363 | THREE-79 Certify mean error under the true law**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM recurrence_stream and Python. Uniform N words, T reports, fair initial polarity and independent changes p=1/10. At N=3^4096,T=15000 all-policy error ≥5.462087e−40, signed MAP ≤3.935668e−30. No control_outcome returned. Review checked. THREE/risk.log. Fill 2^T slots by decreasing v_c for converse. Loser square charged to distinct unordered winner pair, so failure fractional knapsack prioritizes inverse v_c. 15000 error bracket 5.462087e−40 to 3.935668e−30.  
**Artifacts:** REVIEW.tsv row 363, steps L363. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L421 REPORT.md THREE-79, risk.py, risk.log, risk.jsonl, samcalc_v3_1.py | REPORT.md L1047. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-364 | THREE-80 Truncated square-root law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Fixed joint source/error atom probabilities P. Balance under auxiliary masses A=√P on retained atoms, decode most probable retained. Error ≤discarded probability plus ((Σ A)²−Σ_i A_i²)/2^(T+1), A_i totals by word. Review checked. For each retained failure P_l≤√(P_l P_win). Apply THREE-74 with normalized root masses then undo scale, unordered pairs halve collision cost. Add discarded probability.  
**Artifacts:** REVIEW.tsv row 364, steps L364. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L427 REPORT.md THREE-80, tilt.py, tilt.log, outbox.jsonl line 60 | REPORT.md L1059. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-365 | THREE-80a Tilting at 9:1 odds**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM plus Python. THREE-79 at T=15000. Truncate at 2005 changes, mean error ≤7.961376e−40, checked converse matches risk.py. No control_outcome returned. Review checked. THREE/tilt.log. 9:1 gives integer root weights 3^(k−c), report XOR isolates switches. k2005 upper 7.9613759696790578e−40 vs common converse 5.4620870004778037e−40.  
**Artifacts:** REVIEW.tsv row 365, steps L365. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L433 REPORT.md THREE-80, risk.py, risk.jsonl, tilt.py, tilt.log, tilt.jsonl, samcalc_v3_1.py. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-366 | THREE-80b Pair indexing**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. Initial local cross-check used flat offset 5 for nested risk pair and raised IndexError. Corrected in tilt.py. No control_outcome returned. Review context. Nested pair r[4][1] in tilt.py validates common converse against risk.jsonl. Flat offset 5 invalid.  
**Artifacts:** REVIEW.tsv row 366, steps L366. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1693 REPORT.md THREE-80, tilt_initial.py, tilt.py, tilt.log, risk.jsonl. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-367 | THREE-81 Pascal subtraction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM plus Python. Truncated weights 3^(k−c), declining future changes via B_c(u−1)=B_c(u)−B_(c+1)(u−1). All active paths on 12 cases checked. Two seeded recoveries after 270 and 13856 reports. No control_outcome returned. Review checked. Pascal identity in descending c uses already shortened c+1. Interval endpoints only come from past cuts. THREE/shell_test.log covers twelve cases. THREE/shell64.log and shell4096.log check tilted decoding.  
**Artifacts:** REVIEW.tsv row 367, steps L367. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L439 REPORT.md THREE-81, shellgame.py, shell_test.py, shell_test.log, shell64.json, shell64.log, shell4096.json, shell4096.log, polarity64.json, polarity4096.json, tilt.py, risk.py, samcalc_v3_1.py | REPORT.md L1075. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-368 | THREE-101b Clamp the decreasing iteration**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** No control_outcome returned. Local unguarded lower endpoint version ran through 31. The exterior update now uses max(l,f(n)) to keep the next argument inside the domain. No incorrect root count observed in the first trial. Review context. Exterior a+n−H must be nonnegative. THREE/compact.cpp uses max(floor_n,z) when decreasing. Parent coupled.cpp exports ask only, so standalone command requires driver.  
**Artifacts:** REVIEW.tsv row 368, steps L368. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1741 REPORT.md THREE-101, coupled_first.cpp, coupled.log, coupled.cpp, coupled, coupled46.log. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-369 | THREE-102 Explicit asymptotic correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, THREE-98 hypotheses. |δ_t−γ|≤2^(−t+(1+o(1))t log log t/log t), via parameters held fixed through a growing final height. No finite onset asserted. Review checked. With L=log m, (CL/m)^α∼1/(L log²L)=o(1/L), enough for b−1. log K and m log b both O(m/L), subordinate to mα. Tail geometric by eventual decreasing loglog/log.  
**Artifacts:** REVIEW.tsv row 369, steps L369. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L529 REPORT.md THREE-102, oscillation.md | REPORT.md L1450. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-370 | THREE-103 Two internal thresholds per allowed error**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM bounded_replies composition. For arbitrary histories of inclusive thresholds in one fixed finite order with b≥0 wrong answers, retaining extreme viable ranks and constant common cost e leaves ≤2(b−e) tests and ≤b+1 active runs, both sharp. 72844 local agreements. No control_outcome returned. Review checked. At opposite viable endpoints each internal report uses one error total, giving 2(b−e). Gaps require paired opposite crossings. Alternating thresholds attain b+1 runs. THREE/capsule.log 72844 prefix checks.  
**Artifacts:** REVIEW.tsv row 370, steps L370. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L535 REPORT.md THREE-103, capsule.py, capsule.log, samcalc_v3_1.py, outbox.jsonl line 74 | REPORT.md L1465. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-371 | THREE-104 Optimal 26-trit strategy**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM signed_readings and bounded_replies plus external capacity iteration. One arbitrary error, one signed order, population 3^26, optimal depth 47. Two internal reports suffice for the history. Seeded trials recovered rank 1712895129788 without error and with the first or 23rd answer wrong. Also 8 trits at depth 18. No control_outcome returned. Review checked. THREE/compact.log F47=2795819157894. 47·3^26>2^46 excludes depth46. THREE/livecut26.log and livecut8.log replay seeded modes. Feasible interior x+y≥n permits lowering y to n−x.  
**Artifacts:** REVIEW.tsv row 371, steps L371. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L541 REPORT.md THREE-104, compact.cpp, compact.log, cut.cpp, capsule.py, samcalc_v3_1.py, livecut.py, livecut8.json, livecut8.log, livecut26.json, livecut26.log | REPORT.md L1475. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-372 | THREE-105 Duplicate pivots have polynomial multiplicity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ordered thresholds and per-item remaining allowances ≤b. At depth d in the losing certificate, each candidate occurs at most 2 V_d(b)^2 times since one of its pivot directions occurred at most b times. Review checked. At duplicated pivot X, >b choices each way would delete all companions, impossible losing. Encode default direction and ≤b exceptions plus ≤b ordinary disagreements. Thus ≤2V_d(b)².  
**Artifacts:** REVIEW.tsv row 372, steps L372. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L547 REPORT.md THREE-105, many_errors.md, outbox.jsonl line 76 | REPORT.md L1490. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-373 | THREE-106 Mixed terminal cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For height h, fixed b, K runs and m items of allowance ≥2, weight only allowance zero by 1 and one by h+1+γ. Winners cost ≤2^h+(K+1)2^o(h), losers ≥2^h−(K+1)(m+1)2^o(h). Review checked. THREE-105,98. Removing high items preserves winners. Expand losers until high items gone, polynomially many high occurrences per item. Pascal costs telescope except polynomial pivot charges. Multiply low-run errors by surviving run count.  
**Artifacts:** REVIEW.tsv row 373, steps L373. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1117 REPORT.md THREE-106, many_errors.md, oscillation.md | REPORT.md L1502. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-374 | THREE-107 Same second term at all fixed budgets**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For each fixed b≥2, t adaptive binary thresholds, at most b lies, 2^t/N(t,b)=V_t(b)+γV_t(b−1)+O(t^(b−2+o(1))). Strengthened by THREE-108. Review checked. Choose h=ceil((b+3)log₂t). Height-h error is t^o(1), multiplied by O(t^(b−2)) residual high multiplicities. Low frontier binomials give V_t(b)+γV_t(b−1) to that order.  
**Artifacts:** REVIEW.tsv row 374, steps L374. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L553 REPORT.md THREE-105–107, many_errors.md, oscillation.md, outbox.jsonl line 77 | REPORT.md L1527. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-375 | THREE-108 All polynomial coefficients**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For each fixed k≥0 under adaptive ordered binary thresholds and up to k arbitrary lies, 2^t/N(t,k)=Σ_(i≤k)c_i V_t(k−i)+Oη(2^(−(1−η)t)) for every η>0. Constants c_0=1, c_1=γ, later coefficients defined by limits. Review checked. THREE-109–112. Main endpoint changes scale O(u), other O(u/t) so C^α<exp(λ/4) pays growth. At empty sides |e_t|N≤O(M_h(CT/t))+2^o(t), λ,α arbitrarily small. Subtract lower Pascal polynomial then sum exponential tails. Polynomial boundary multiplicity extends to arbitrary runs.  
**Artifacts:** REVIEW.tsv row 375, steps L375. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L85 REPORT.md THREE-108–112, all_orders.md, many_errors.md, oscillation.md, outbox.jsonl lines 78–80 | REPORT.md L1559. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-376 | THREE-109 Replace a long block in place**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Under (9) through k−1, in a winning height-t list with allowances ≤k fixed, m≥exp(ρt) consecutive items at the same allowance j≥1 can be replaced by Ω_ρ(mt) items at j−1 for fixed ρ>0. Polynomially many paths span either original boundary. The induction closes in THREE-112. Review checked. Both sides surviving allow ≤2k undesignated steps. At d=floor(log₂ m/2), mixed cells remove poly(t)√m=o(m). Copy factor floor(d/(4k+4)) uses ≤half cell volume by lower prices, leaving room for run errors.  
**Artifacts:** REVIEW.tsv row 376, steps L376. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L559 REPORT.md THREE-109–112, all_orders.md, outbox.jsonl lines 78–80 | REPORT.md L1585. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-377 | THREE-110 Central split is almost saturated**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, fixed k, sorted lower allowances around a central k block at maximum size. Child capacities under the maximizing-cut convention in the proof have slack ≤2^o(t). Volume-scaled capacity sensitivity is Oρ(u) for lower-side distance ≤u with u≥exp(ρt). Review checked. If slack ≥4exp(λt) and opposite center large, replace m by m+1 lowered via THREE-109. Otherwise move into lower side until losing excess paid, each tier step costs positive weight and only negligible positions needed. Maximality forbids either. λ arbitrary.  
**Artifacts:** REVIEW.tsv row 377, steps L377. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L565 REPORT.md THREE-110, all_orders.md | REPORT.md L1597. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-378 | THREE-123a Missing lower odd trials in preliminary argument**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** No control_outcome returned. First solver omitted descent after failed tie trial. All 474 end pairs through 3 and uniform rows through 22 matched the repaired solver. No proof of universal equality claimed. Review context. At odd u both exterior gains must hit ceil(u/2), forcing gains at s−1. Failure there requires descending from G(s−1) to smaller fixed point, whose upper-side bound covers intervening y. THREE-123 stable3.cpp repairs triple.cpp, pricecheck.log agrees through 22.  
**Artifacts:** REVIEW.tsv row 378, steps L378. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1531 REPORT.md THREE-123, finite_price.md, triple.cpp, triple.log, triple_test.py, triple_test.log, stable3.cpp, stable3, stable3.log, stable3_test.py, stable3_test.log, finite.py, pricecheck.py, pricecheck.log. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-379 | THREE-123b Ternary solver budget**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** No control_outcome returned. Both local grouped implementations passed 1.2 billion calls at 23 rounds and stopped there. Review context. Parent triple.log and stable3.log end at limit 23 9 1200000001 calls, different miss counts. Resource stop, 22 remains measured.  
**Artifacts:** REVIEW.tsv row 379, steps L379. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1771 REPORT.md THREE-123, finite_price.md, triple.cpp, triple.log, stable3.cpp, stable3, stable3.log. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-380 | THREE-124 Quantified periodic correction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM plus SLC under THREE-120 with M=3. P has range above 0.046 by integrating the boundary series at x=4/9 and 7/9. Finite residual after subtracting P and all trends at t=22 is 2.6933387402 to ten decimal places. Both endpoint intervals contain zero locally. No control_outcome returned. Review checked. THREE/phase_eval.log. Substitution z=3^(j−s) gives tail ≤(1/x−1)3^(1−J)/2. Correct mean subtracts e/2. Difference between 7/9 and 4/9 exceeds .046. Retained THREE_PHASE_DEN 256-bit CERTIFIED_LOG_EVALUATION.  
**Artifacts:** REVIEW.tsv row 380, steps L380. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1147 REPORT.md THREE-124, finite_price.md, periodic_price.md, phase_eval.py, phase_eval.log, phase_cert.py, phase_tasks.py, samcalc_v3_1.py, triple.log, stable3.log, pricecheck.py, pricecheck.log, THREE_PHASE_DEN phase_den.return.json, outbox.jsonl line 86 | REPORT.md L2003. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-381 | THREE-125 Fibonacci tilings classify all optimal first batches**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, q≥1 simultaneous ordered binary thresholds then seven single binary thresholds, at most one wrong bit total. Maximum 10q+12. All rank-threshold sets shift disjoint adjacent pairs of 10k+1 by (+1,−1), counting Fibonacci(q+1). Review checked. THREE/tiles7.log. F=10+[a≤8]+[c≤8] on 0..12. Each actual mark costs ≥2 and pays at most two gains, padding two more. Equality forces isolated internal eights, i.e. disjoint adjacent shifts.  
**Artifacts:** REVIEW.tsv row 381, steps L381. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L103 REPORT.md THREE-125, layouts.md, tiles7.py, tiles7.log, tiles7demo.log, core.py, finite.py, batches.py, samcalc_v3_1.py, outbox.jsonl line 92 | REPORT.md L2014. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-382 | THREE-125a Read a design number without reducing the search population**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition under THREE-125. recurrence_stream plus subtraction ranks and unranks optimal sets. All 196144 local dialogues through q=9 recovered, including arbitrary single flips and no error. At q=4096 the count has 2844 bits. No control_outcome returned. Review checked. Partition layouts by initial single vs domino, subtract first block count before decoding domino. Inverse adds same count. THREE/tiles7.log 196144 dialogues and 2844-bit width4096 count.  
**Artifacts:** REVIEW.tsv row 382, steps L382. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1153 REPORT.md THREE-125, layouts.md, tiles7.py, tiles7.log, tiles7demo.log, core.py, finite.py, batches.py, samcalc_v3_1.py. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-383 | THREE-125b Locally forbidden thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM balanced_product with two-state integer transfer, THREE-125 with independent allowed-offset sets. Six-site mask repeated 1,2,4 times gives 7,49,2401 layouts. First two checked by enumeration locally. No control_outcome returned. Review checked. Two states free/awaiting −1. Only +1 opens and only −1 closes. Product entry 00 gives 7,49,2401 in THREE/tiles7.log, empty mask product identity.  
**Artifacts:** REVIEW.tsv row 383, steps L383. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1537 REPORT.md THREE-125, layouts.md, tiles7.py choices and check, tiles7.log, samcalc_v3_1.py. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-384 | THREE-126 Grouped exact solver with at most 121 states per layer**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ordered fresh between spent ends, one flip total, any positive batch widths ending with two binary singles. Positive bins alone require (20). One fresh pays three spent, yielding slack ≤2 and width update D→2 ceil(D/3)+2. O(log(2+m)) rounds reduce to width ten given tail oracle of maximum m. Review checked. Positive bin needs overflow max(0,a−iH+x) after reserving x. Zero interior bins fit 2m≤H. Increasing slack site by three costs ≤one at each neighbor by final two singles. Width 2ceil(D/3)+2< D for D>10, hence ≤11² pair states.  
**Artifacts:** REVIEW.tsv row 384, steps L384. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L631 REPORT.md THREE-126, layouts.md, suffix.py, coupled.cpp, coupled, compact.cpp, outbox.jsonl line 89 | REPORT.md L2038. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-385 | THREE-126a Independent delayed bin check**  
**Status:** Unconditional  
**Summary & key equation(s):** No control_outcome returned. Local direct ordered allocation confirmed maxima and rejection at one more on all 1272 admissible pairs for bin schedules (3,2,2), (4,2,2), (2,3,2,2), (3,3,2,2) and on the ten selected decision examples of THREE-127 at zero and six nearby ends. Review checked. THREE/directbins.log. Delayed validation stores next boundary to count incoming spent, no slack pruning. Sum triangular pair counts for H=12,16,24,36 gives 91+153+325+703=1272. Ten example maxima and one-above failures.  
**Artifacts:** REVIEW.tsv row 385, steps L385. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1159 REPORT.md THREE-126–127, layouts.md, directbins.py, directbins.log, suffix.py, coupled.cpp, coupled, compact.cpp, core.py, finite.py, batches.py. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-386 | THREE-127 Ten repeating words for arbitrary suffixes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ordered threshold batches ending in two binary singles, one bit flip total, fixed suffix and growing first width. Six local values at u=max{x:x≤F(x,x)} classify limiting capacity per bin. Among ten words on offsets −1 through 2 there is an optimal one of period ≤5. Suffix bin counts 12,7,2,2 require five since mean is 33+1/5. Review checked. THREE/cycles.py. Bounds from symmetric replacement propagate over offsets ±10. Sum potential differences along closed walks to get qΣj≤pL. Lower-table witness attains bound. For 12,7,2,2 u=33 and sum offsets one in five forces period divisible by five.  
**Artifacts:** REVIEW.tsv row 386, steps L386. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L637 REPORT.md THREE-127, layouts.md, cycles.py, cycles.log, slopeprice.py, suffix.py, suffix2.py, suffix2.log, coupled.cpp, coupled, compact.cpp, directbins.py, directbins.log, outbox.jsonl lines 87–90 | REPORT.md L2063. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-387 | THREE-127a Realizations of the ten decision leaves**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-127. All ten leaves occurred among 3872 suffixes with 2–9 binary rounds after two groups of 2–23 bins. One group of 2–30 bins then 2–20 binary steps exercised eight leaves in 551 trials. Review checked. THREE/suffix.log 19·29=551 one-group trials yield eight leaves. Two-group loops 8·22²=3872. THREE/suffix2.log verifies ten, THREE/directbins.log checks each representative without compression.  
**Artifacts:** REVIEW.tsv row 387, steps L387. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1165 REPORT.md THREE-126–127, layouts.md, suffix.py, suffix.log, suffix2.py, suffix2.log, coupled.cpp, coupled, compact.cpp, directbins.py, directbins.log. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-388 | THREE-127b Obsolete tight edge**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local first attempt retained a deleted destination and raised KeyError on (0,0) when extracting a witness. Compare full surviving adjacency before termination. Review context. Keeping stale destination (0,0) caused KeyError. Equality of surviving adjacency, not just vertex count, stabilizes slopeprice.py.  
**Artifacts:** REVIEW.tsv row 388, steps L388. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1777 REPORT.md THREE-127, layouts.md, slopeprior.py, slopeprice.py, slopecore.log, slopeprice.log. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-389 | THREE-128 Sharp Lucas bound for freedom at maximum density**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-127. Indexed length-L cyclic maximizers of asymptotic density number at most Lucas(L)+2[L even], attained for bin counts 22,18,2,2 at every L. Seven singles give exactly Lucas(L). Strictly positive gains above u allow at most five, attained at suitable periods. Review checked. Positive-gain tight components give at most five indexed rotations. Zero-gain equality requires isolated deficits two, unless unit deficit forces alternation. Independent ring sets trace of Fibonacci matrix gives Lucas, two extra for even L. L2 double incidence matters.  
**Artifacts:** REVIEW.tsv row 389, steps L389. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L643 REPORT.md THREE-128, freedom.md, tight.py, tight.log, cycles.py, cycles.log, slopeprice.py, freedoms.py, freedoms.log, suffix.py, coupled.cpp, coupled, compact.cpp, signage.py, signage.log, directbins.py, directbins.log, outbox.jsonl line 91 | REPORT.md L2100. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-390 | THREE-128a Exact recurrence of the maximizing schedules**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM transfer_recurrence and recurrence_stream on the two tight graphs in THREE-128 give traces 792070839848372253127 and 792070839848372253129 at L=100. The local survey found seven different tight edge sets, with 13 and 15 edges in the two examples. Review checked. THREE/signage.py and freedoms.log. Each diagonal sequence obeys its vector recurrence. Independent Lucas doubling L100=L50²−2=792070839848372253127. Adding alternating pair gives …129. Seven distinct surveyed edge sets.  
**Artifacts:** REVIEW.tsv row 390, steps L390. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1171 REPORT.md THREE-128, freedom.md, signage.py, signage.log, freedoms.py, freedoms.log, suffix.py, coupled.cpp, coupled, compact.cpp, tight.py, cycles.py, slopeprice.py, slopecore.log, samcalc_v3_1.py. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-391 | THREE-128b Reversed recurrence**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local coefficient reversal produced incorrect counts, e.g. 8 in place of 11 for L=5 with seven follow-ups. Both routines use oldest-first weights. Review context. Oldest-first coefficients are already in stream order. Reversal returns 8 rather than Lucas5=11, fixed in signage.py.  
**Artifacts:** REVIEW.tsv row 391, steps L391. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1783 REPORT.md THREE-128, freedom.md, signage_prior.py, signage_prior.log, signage.py, signage.log, samcalc_v3_1.py. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-392 | THREE-129 Binary-only suffix restrictions**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-127 with h≥2 binary singles only. Enumeration of local child arrays rules out 1/5 and 3/4 branches at h≥6. Small tables cover the rest. A period of at most four suffices. Review checked. THREE/binarylocal.py. With s=floor(u/2), |x−y|≤1+ceil(|x−y|/3) gives ≤2. Sum within u±2, vertical spread ≤1. Enumerated row superset excludes 1/5 and 3/4. THREE/slopeprice.log handles heights 2..5.  
**Artifacts:** REVIEW.tsv row 392, steps L392. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1177 REPORT.md THREE-129, freedom.md, binarylocal.py, binarylocal.log, cycles.py, slopeprice.py, slopeprice.log, slopecore.cpp, slopecore, compact.cpp, slopecore.log, slopecore.trace | REPORT.md L2122. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-393 | THREE-129a Seven exceptional densities through 45**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-129. Positive gain over u occurs only at 2,5,8,10,31,34,35 among h=2,…,45. At 31 the gain is one. Review checked. THREE/slopecore.log, slopeprice.log. Exact triangular calls around maximal u with u≤F(u,u) then maximum mean show nonzero only at 2,5,8,10,31,34,35. At 31 u59096548, gain1.  
**Artifacts:** REVIEW.tsv row 393, steps L393. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1543 REPORT.md THREE-129, freedom.md, slopecore.cpp, slopecore, compact.cpp, slopecore.log, slopecore.trace, slopeprice.py, slopeprice.log, outbox.jsonl line 87. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-394 | THREE-129b Is period four necessary?**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** No control_outcome returned. Local child filter for a possible binary 1/4 case still allowed 36 abstract pairs. Initial restriction of response displacements to [−1,1] hit an assertion. Corrected rectangle enumeration uses [−2,1]. Review context. THREE/corners.log 36 abstract pairs after widening lower displacement to −2. Does not realize an actual height requiring four.  
**Artifacts:** REVIEW.tsv row 394, steps L394. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1549 REPORT.md THREE-129, freedom.md, corners_prior.py, corners.py, corners.log, binarylocal.py, binarylocal.log. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-395 | THREE-130 Exact period ≤5 after logarithmically many bins**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-127. With k iterations reducing m to ≤10 under D←2 ceil(D/3)+2, M≥2k+225 bins suffice for N(M+p)=N(M)+p(u+μ). Here μ is gain, p the selected period or two at zero. Interior comparison with averaged endpoint charges bounds the needed window by 223. Review checked. THREE/endpointpump.py. Pair-preserving tight loops insert/delete p. At zero a length≥7 return to (−2,1) can be replaced by one isolated mark at lengths ±2. Averaged endpoints exclude avoiding windows by 662<663 at 223, plus two outside and 2k.  
**Artifacts:** REVIEW.tsv row 395, steps L395. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L649 REPORT.md THREE-130, pumping.md, endpointpump.py, endpointpump.log, pump.py, tight.py, tight.log, cycles.py, cycles.log, slopeprice.py, outbox.jsonl lines 93–94 | REPORT.md L2142. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-396 | THREE-130a Earlier window bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-130. Potential spreads at most 36 and component bounds give 1782 sufficient edges. A direct avoiding path test with lowered endpoints gives 809. THREE-130 improves both. Review checked. THREE/spread.log and trimlaw.log give spread ≤36 and 1782 coarse edge bound. Fixed low endpoints improve to 809 in parent pump.log. THREE-130 retains actual end constraints.  
**Artifacts:** REVIEW.tsv row 396, steps L396. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1555 REPORT.md THREE-130, pumping.md, spread.py, spread.log, trimlaw.py, trimlaw.log, pump.py, pump.log, tight.py, cycles.py, slopeprice.py. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-397 | THREE-131 Exact polynomial bit cost at fixed batch count**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ordered comparisons in a fixed number of positive batches ending in two binary singles, one bit reversal total. With a,c spent ends and H suffix transcripts discard floor(a/H)+floor(c/H) slots, reduce remaining count to at most 229+2k+p−1 by (21) and apply THREE-126. Polynomial bit cost in width descriptions for capacity. Review checked. THREE/wide.py. Remove fully spent slots, retaining boundary overflow on adjacent bins. Four special positions raise threshold to 229+2k. Quotient by p and add exact cycle gains, leaving polynomially many oracle calls per level, fixed number of groups. THREE/wide_test.log confirms 456, wide240.log matches all 2070 digits.  
**Artifacts:** REVIEW.tsv row 397, steps L397. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L655 REPORT.md THREE-131, pumping.md, wide.py, suffix.py, coupled.cpp, coupled, compact.cpp, wide_test.py, wide_test.log, outbox.jsonl line 95 | REPORT.md L2168. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-398 | THREE-161 A logarithmic displacement inside a floor**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-160 with m_j=cj+O(1), c>0. Split 4k/(c+4)+10 log k/(c(c+4))+O(1). For positive integer c and m_j=cj+a≥3 the shift including its constant is (41) with O((log k)²/k) inside the floor. Review checked. Integrate ((λ/(λ+t))²−1)/t to θ giving log λ+λ−1. Weighted inverse squares converge to V. Marginal slope c+4 divides log correction and error, which stays inside floor. boundary.md (40)–(41).  
**Artifacts:** REVIEW.tsv row 398, steps L398. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L781 REPORT.md THREE-161, boundary.md, phase_order.py, phase_order.log, orderfast.py, orderfast.log, million.log, samcalc_v3_1.py, outbox.jsonl lines 111–112 | REPORT.md L2710. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-399 | THREE-162 Predicted center versus a million pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM native_log under THREE-161. At p=3, k=10^6 the unrounded prediction omitting the error lies in (800020.28838,800020.28841) for j+2 and (500004.62709,500004.62710) for 4j−1. Scaled marginal residual magnitudes below .0035,.000075. No control_outcome returned. Review checked. THREE/phase_order.py using orderfast.log and million.log. At 10^6 predicted centers ≈800020.2884 and 500004.62709, separate from certified integer splits. Harmonic tail enclosure by decreasing integral.  
**Artifacts:** REVIEW.tsv row 399, steps L399. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1303 REPORT.md THREE-162, boundary.md, phase_order.py, phase_order.log, orderfast.py, orderfast_initial.py, orderfast.log, million.log, samcalc_v3_1.py, outbox.jsonl line 112 | REPORT.md L2733. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-400 | THREE-162a Small-size shifts missed**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local floors after dropping the remainder in THREE-161 matched all tested powers 10^1 through 10^6 at 4j−1 but missed 10 and 100 for j+2. At 100 the center near 81.868 gives 81 instead of 83. Review context. At 100 and j+2 dropping the remainder gives 81 instead of 83. THREE-161 does not remove floor uncertainty.  
**Artifacts:** REVIEW.tsv row 400, steps L400. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1591 REPORT.md THREE-162, boundary.md, phase_order.py, phase_order.log, orderfast.py, orderfast_initial.py, orderfast.log, million.log, samcalc_v3_1.py. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-401 | THREE-163 Slow growth creates a fourth-root term**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-160 with m_j=c j^a+O(1), c>0 and 0<a<1. Formula (42) locates k−i with correction of order i^(a(1−a)). At a=1/2 subtract 5π i^(1/4)/(8√c). Review checked. Scale j by q in (40). Integrable tails t^(−a) and t^(−a−2) yield q^(1−a)I_a/c. Substituting q∼ci^a/4 in correction and dividing by four gives (42). For a=.5, I=π/2. THREE/slowsizes.log gives the finite comparison.  
**Artifacts:** REVIEW.tsv row 401, steps L401. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1315 REPORT.md THREE-163, slow.md, boundary.md, slowsizes.py, slowsizes.log, slowsizes.err, orderfast.py, samcalc_v3_1.py | REPORT.md L2741. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-402 | THREE-164 Price summed to vanishing error**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-160, Σ1/(jm_j)<∞ and x→∞. G_i=p+4k−2Σ_(j≤i)1/m_j+(1/2)log((x+4i)/x)+o(1). For m_j=2+c floor √j, c=1,4 and p=3, K=10^6 the verified increasing lengths are 204,969. No control_outcome returned. Review checked. Summability of 1/(jm_j) dominates cumulative substitution error. Sum 2/(x+4j) gives half log. Complete √j blocks length 2n+1 give logarithmic coefficient 1/4−1/c+4/c². THREE/slowsizes.log reproduces 204 and 969 at one million.  
**Artifacts:** REVIEW.tsv row 402, steps L402. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1321 REPORT.md THREE-164, slow.md, boundary.md, slowsizes.py, slowsizes.log, slowsizes.err, orderfast.py, samcalc_v3_1.py | REPORT.md L2754. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-403 | THREE-165 Hidden displacement adds exactly 2d fresh**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, simultaneous ordered integer thresholds independently displaced up to d places, b shared bit reversals with accurate-threshold suffix. Remove constant-forceable tests. Subtract d at each population end, form the ordinary count profile then add 2d items at allowance b in its center. Sorted answers witness necessity. Review checked. Sorted report realizes minimum count cost since ambiguous tests occupy one interval between compulsory prefix and suffix. Cost≤h union expands by next y lengths. Removing d from both ends then adding 2d at report conserves total if all bins included.  
**Artifacts:** REVIEW.tsv row 403, steps L403. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L787 REPORT.md THREE-165, drift.md, jitter.py, jitter.log, jittercheck.log, outbox.jsonl line 115 | REPORT.md L2766. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-404 | THREE-166 Capacity and multiplicity under displacement**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM, q≥1 simultaneous thresholds of common radius d, seven sharp follow-ups, one bit reversal. With M=q+1, capacity 10M+2 at zero, 8M+2 floor((M+1)/2)+2 at one, (12−2d)M+2d at 2…5 and 12 thereafter. Optimal layout counts Fibonacci, alternating with zero or one defect, then unique through d=5. Review checked. THREE/jitter.py. At d1 additions over eight bounded by changes between marked and unmarked including marked padding. Even change count forces alternation or one skipped edge. At d≥2 all marked, useful threshold impossible from d6.  
**Artifacts:** REVIEW.tsv row 404, steps L404. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L793 REPORT.md THREE-166, drift.md, jitter.py, jitter.log, jittercheck.log, jitterlast.log, tiles7.py, tiles7.log, samcalc_v3_1.py, outbox.jsonl line 115 | REPORT.md L2777. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-405 | THREE-167 A single common displacement suffices**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-166 even if all thresholds move by the same unknown integer shift. Restrict the apparent rank to the central range and use the nonempty nominal bins, obtaining the same maximum population. Review checked. Apparent z in [d,N−1−d] covers all true ranks and fixes outliers. Positive bins supply fresh y+2d and adjacent spent counts. Empty inequalities automatic through d5. CONNECTIONS.md extends using THREE-126.  
**Artifacts:** REVIEW.tsv row 405, steps L405. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1327 REPORT.md THREE-167, drift.md | REPORT.md L2794. Local control_outcome none returned.  
**Priority:** high

**R-FOUR-406 | THREE-168 Two-file reader**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM under THREE-166. Nominal cuts 9,19,27 recover 18 from count 3 and seven yes answers. Checks cover 169 capacities and all optimal layouts for q=1…5,d=0…5 with 44548 raw cases and 25282 dialogues. No control_outcome returned. Review checked. THREE/jitter.py. Shift −1 makes 18 pass 8 and 18, reversal at 26 gives count3. Recover with explicit rank mapping, preserving gaps. Raw-pattern and dialogue checks separated.  
**Artifacts:** REVIEW.tsv row 406, steps L406. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L799 REPORT.md THREE-168, drift.md, jitter.py, jitter.log, jitterlast.log, jittercheck.log, samcalc_v3_1.py | REPORT.md L2798. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-407 | THREE-168a Contiguity and spent count error**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local first version asserted contiguity after losing every fresh position and omitted newly spent ranks in left count. Both example and sweep raised AssertionError. Explicit rank mapping and corrected counting resolved both. Review context. No fresh can leave two separated spent groups. Original contiguous indexing and skipped newly spent counts both fixed by explicit mapping.  
**Artifacts:** REVIEW.tsv row 407, steps L407. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1603 REPORT.md THREE-168, drift.md, jitter_initial.py, jitter_initial.log, jittercheck_initial.log, jitter.py, jitter.log, jittercheck.log, samcalc_v3_1.py. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-408 | THREE-190 One winning profile and 2b+1 losses certify an inventory law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under THREE-188 extended to integer b≥1 and h=3b+2. If four central b with triplets of decreasing allowances to zero on both sides fit and the k=0..2b centered chains of wings.md lose, the capacity formula (52) holds and every 3k+5 window must and need only contain ≥k+1 tests for those k. Both hypotheses verified for b=1..6. No control_outcome returned. Review checked. THREE/wings.md. Pairwise forced separator bounds imply intersecting integer intervals [i−3e_i−3,i+3e_i], giving four central ranks and triplets. Least violating window forces sorted U_j≤3j+1≤L_j, hence sharp by equal sums. THREE/wings6.py verifies hypotheses through six.  
**Artifacts:** REVIEW.tsv row 408, steps L408. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L37 REPORT.md THREE-190, wings.md, wings.py, wings.log, wings.err, windows.md, change.py, core.py, finite.py, batches.py | REPORT.md L3204. Local control_outcome none returned.  
**Priority:** highest

**R-FOUR-409 | THREE-190a Unlimited error budget family**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM under THREE-190. Whether the two finite profile hypotheses hold for all b remains open. No control_outcome returned. Review context. Both profile tests are needed for general b. Interval argument conditional for all b, no extrapolation from b6.  
**Artifacts:** REVIEW.tsv row 409, steps L409. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1621 REPORT.md THREE-190, wings.md, wings.py, wings.log, wings.err, core.py, finite.py, batches.py. Local control_outcome none returned.  
**Priority:** medium

**R-FOUR-410 | THREE-190b Long capacity sweep**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. Console request for core.capacity(3b+2,b) over b=1..10 did not yield buffered values at the closeout checkpoint. wings.py targets b up to eight with separate profile checks. Only completed cases are used in THREE-190. No control_outcome returned. Review context. Buffered capacity query for b through ten is distinct from profile verification. Only completed wings cases support THREE-190.  
**Artifacts:** REVIEW.tsv row 410, steps L410. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1849 REPORT.md THREE-190b, core.py capacity, finite.py, batches.py, wings.py, wings.log, wings.err, wings.md | REPORT.md L3240. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-411 | THREE-191a Uniform gaps do not always saturate**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, one-error threshold planning, g=2^d−d−t−1≥0 at t=0..11 and d=2..8. Local console check G(d+t,2^t,0)+g=2^(d+t) only at t≤1. No control_outcome returned. Review context. THREE/diagnostics.txt a. Every d2..8 gives saturation only t0,1 among specified admissible gaps. No general uniform-gap law.  
**Artifacts:** REVIEW.tsv row 411, steps L411. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1813 REPORT.md THREE-191a, spacing.py planner, core.py, finite.py, batches.py | REPORT.md L3231. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-412 | THREE-191b Cost at zero leading spent**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, one-error ordered search. Local console sweep of positive feasible n at r=2..12 gave cost(r,n,0)=(r+1)n only for n in {1,2}. No control_outcome returned. Review context. THREE/diagnostics.txt b. Height2 only n1, heights3..12 n1,2. Finite cost sweep.  
**Artifacts:** REVIEW.tsv row 412, steps L412. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1819 REPORT.md THREE-191b, endpoint.py cost, finite.py, batches.py | REPORT.md L3232. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-413 | THREE-191c Retained envelope widths**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, one-error ordered search. For winning rows in the retained merge at heights 17..23 maximum y−x was 336,452,642,879,880,1165,1429. No control_outcome returned. Review checked. THREE/diagnostics.txt c. Filter winning flag then maximize y−x per height. 336,452,642,879,880,1165,1429 are envelope widths only.  
**Artifacts:** REVIEW.tsv row 413, steps L413. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1825 REPORT.md THREE-191c, merge.py, merge23.log, rows.log, envelope.log, depth.log | REPORT.md L3233. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-414 | THREE-191d Small reflected graph**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM internal _graph, three trits and band (−7,−3), console inspection gave 19 vertices per stage. No control_outcome returned. Review context. THREE/diagnostics.txt d. Raw interval at one stage yields 19 each, _intervals split yields 23. Both histogram [5,22], same nearest. UPDATE_INDEX.md.  
**Artifacts:** REVIEW.tsv row 414, steps L414. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1831 REPORT.md THREE-191d, samcalc_v3_1.py lines 5109–5140 | REPORT.md L3234. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-415 | THREE-191e Exploratory offsets of square schedules**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, preliminary floating sums 3+Σ(10/m_j−8/m_j²) at m_j=j²+a, j=1..100000, a=2..11 ranged from about 10.38266 to 7.14232. THREE-159 supplies the rigorous a=2 interval. No control_outcome returned. Review context. THREE/diagnostics.txt e. fsum gives 10.382661684063464 down to 7.142318647137723. Decrease follows derivative negative above 1.6. Infinite tail separate THREE-159.  
**Artifacts:** REVIEW.tsv row 415, steps L415. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1837 REPORT.md THREE-191e and THREE-159, marginal.md, squareorder.py, square_table.log | REPORT.md L3235. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-416 | THREE-191f Additional two-arm and symmetric profiles**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM at seven singles, one error. Local room checks on six spent, six fresh, 6..12 spent, six fresh, six spent lost. Ten fresh with equal 10..17 spent sides gave 7..0 spare, then −1 through 20. No control_outcome returned. Review context. THREE/diagnostics.txt f. Seven intervening lengths all return −1. Symmetric ten-fresh room falls 7..0 then −1 from 18 onward through 20.  
**Artifacts:** REVIEW.tsv row 416, steps L416. Local replay directory THREE/. Parent THREE RESULTS_INDEX.md L1843 REPORT.md THREE-191f, core.py, finite.py, batches.py, fullalphabet.py, fullalphabet.log | REPORT.md L3236. Local control_outcome none returned.  
**Priority:** low

**R-FOUR-417 | Residue from the full correction**  
**Status:** Unconditional  
**Summary & key equation(s):** For s=5, λ=2, r=8, F and H₅+J₈ identify m modulo three for every integer m. Separation margins exceed 7·10^−6 and 2.69·10^−6. J alone determines this residue for r≥8. Requires separate access to these values as specified in CONNECTIONS.md.  
**Artifacts:** ONE-282,291,298,299 in REVIEW.tsv rows 191,201,209–210. CONNECTIONS.md sections on orientation and stronger recovery, orientation.py, orientation.txt. No control_outcome returned.  
**Priority:** highest

**R-FOUR-418 | Common displacement with arbitrary batches ending in two singles**  
**Status:** Unconditional  
**Summary & key equation(s):** Fixed suffix, one error, m fresh capacity, common radius d. Independent and common displacement capacities coincide if m−2d≠1 or F(1,1)≥m−1. For odd m a binary first suffix split ensures F(1,1)≥m−1 by lowering the larger child’s outer and inner excess. For R=m−2d≥2 the slack follows from 2ceil(R/3)≤R.  
**Artifacts:** THREE-126,165,167 in REVIEW.tsv rows 384,403,405. CONNECTIONS.md section on common motion. No control_outcome returned.  
**Priority:** high

**R-FOUR-419 | Common displacement at one unit of residual capacity**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Under R-FOUR-418 with m−2d=1 and a nonsingle initial suffix batch, does the suffix always admit m−1 fresh ranks between one spent rank on each side? Resolved negatively by R-FOUR-425.  
**Artifacts:** REVIEW.tsv rows 384,403,405. CONNECTIONS.md section on common motion. No control_outcome returned.  
**Priority:** medium

**R-FOUR-420 | Same integer band with fewer propagated cuts**  
**Status:** Unconditional  
**Summary & key equation(s):** One trit-stage test at width three on [−7,−3] gives 19 or 23 graph cells per layer, histogram [5,22] in both presentations. Integer membership is unchanged by merging touching pieces of a single test.  
**Artifacts:** THREE-191d, REVIEW.tsv row 414. THREE/diagnostics.py, THREE/diagnostics.txt, UPDATE_INDEX.md. No control_outcome returned.  
**Priority:** medium

**R-FOUR-421 | Restrictions on equality in projected ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** In ONE-13's even minimum projection without 2, a unit parity cube using no order-three step forces common mass ≥2^(t−1) by disjoint outward boxes. Thus such axes require a third level at lifted equality.  
**Artifacts:** REVIEW.tsv rows 2,12–15. CONNECTIONS.md opening paragraph. No control_outcome returned.  
**Priority:** high

**R-FOUR-422 | Fewer support queries per attempt**  
**Status:** Unconditional  
**Summary & key equation(s):** Under ONE-76,85,86 with h≤2t at most two new supports per centroid attempt give 2+2(successes+failures). Larger K may instead use doubling with more stages.  
**Artifacts:** CONNECTIONS.md second paragraph. REVIEW.tsv rows 69,79,80. No control_outcome returned.  
**Priority:** medium

**R-FOUR-423 | Accounting for restrictions on signed probes**  
**Status:** Unconditional  
**Summary & key equation(s):** For fixed joint law, deterministic adaptive Boolean probes and auxiliary √P weights on retained atoms, the error bound uses the exact accumulated fair-path change D in total square less individual squares. No signed crossing is required. A one-step two-rank comparison gives both extreme signs.  
**Artifacts:** CONNECTIONS.md section on restricted probes. THREE-74,79,80 in REVIEW.tsv rows 355,363,364 and ONE-102 at row 86. No control_outcome returned.  
**Priority:** high

**R-FOUR-424 | Exact alternative for one residual unit**  
**Status:** Unconditional  
**Summary & key equation(s):** If m=2d+1 and F(1,1)<m−1 under R-FOUR-418, first batches of q≥1 tests admit 2d+ceil((q+1)/2) common versus 2d+ceil((q+1)/3) independently moving ranks. R-FOUR-425 resolves the existence question.  
**Artifacts:** CONNECTIONS.md final section, REVIEW.tsv rows 384,403,405. No control_outcome returned.  
**Priority:** high

**R-FOUR-425 | Common motion protects one more rank**  
**Status:** Unconditional  
**Summary & key equation(s):** One flip, radius eight, two initial comparisons then sharp batches 4,5,1,1. Common capacity 18 at (9,9), independent capacity 17. F(1,1)=15<16. Resolves R-FOUR-419 by R-FOUR-424.  
**Artifacts:** REVIEW.tsv rows 384,385,403,405. THREE/exception.py, THREE/exception.log, THREE/residual.py, THREE/residual.log. No control_outcome returned.  
**Priority:** highest

**R-FOUR-426 | Unbounded common-motion advantage at fixed radius**  
**Status:** Unconditional  
**Summary & key equation(s):** One shared flip, suffix bins (M,6,2,2), M≥4. Fresh capacity between a,c∈{0,1} spent is 3M+2−a−c. For odd M≥5 and d=(3M+1)/2 the advantage at q initial comparisons is ceil((q+1)/2)−ceil((q+1)/3).  
**Artifacts:** REVIEW.tsv rows 384,385,403,405. THREE/sixbins.py and sixbins.log. CONNECTIONS.md final proof, R-FOUR-424–425. No control_outcome returned.  
**Priority:** highest

**R-FOUR-427 | Sharp universal gain and inventory of winning layouts**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-FOUR-418 the maximum gain is floor(q/2)−floor(q/3), ratio strictly below 3/2 with sharp supremum. In the exceptional case every internal central boundary needs exactly two mandatory copies under common motion and three under independent motion. Excess multiplicities are arbitrary.  
**Artifacts:** REVIEW.tsv rows 384,403,405, CONNECTIONS.md final section, R-FOUR-418,424–426, THREE/exception.log. No control_outcome returned.  
**Priority:** highest

**R-FOUR-428 | Exact capacity with independently moving groups**  
**Status:** Unconditional  
**Summary & key equation(s):** Under the exceptional one-flip suffix conditions and labeled first reports, capacity equals m plus the count of disjoint same-group pairs obtainable plus one per three remaining odd groups. Outside that case capacities coincide by inclusion.  
**Artifacts:** REVIEW.tsv rows 384,403,405. CONNECTIONS.md final proof. THREE/group_test.py and group_test.log, ../TWO/motion.md and motion_check.out. No control_outcome returned.  
**Priority:** highest

**R-FOUR-429 | Total counts attain grouped capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-FOUR-428 with unused tests omitted, pairs before triples attain the labeled optimum by counts alone. At the extreme allowed span, parity requires an additional spent position, which fits by boundary replacement.  
**Artifacts:** REVIEW.tsv rows 384,403,405, THREE/count_groups.py and count_groups.log, CONNECTIONS.md final section. No control_outcome returned.  
**Priority:** highest

**R-FOUR-430 | Superseded exterior-zero reading**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Under R-FOUR-426 for a,c through four, an internal one at equality needs exterior neighbors beyond both adjacent fours. The initial reading allowed exterior zero. This is superseded by R-FOUR-432 because the extra exterior bonus cannot be used.  
**Artifacts:** REVIEW.tsv rows 384,385, ../TWO/family.md, THREE/sixbins.log, CONNECTIONS.md final section. No control_outcome returned.  
**Priority:** high

**R-FOUR-431 | Exact gap between triple blocks for count decoding**  
**Status:** Unconditional  
**Summary & key equation(s):** Radius eight, one reversal, suffix bins (5,6,2,2), one locked pair or independent triple at each central boundary. A count decoder works exactly when every nonempty internal pair run has at least 16 blocks.  
**Artifacts:** REVIEW.tsv rows 384,403,405. THREE/interleave.py, THREE/interleave.log and CONNECTIONS.md final section. No control_outcome returned.  
**Priority:** highest

**R-FOUR-432 | Equality forces exterior ones**  
**Status:** Unconditional  
**Summary & key equation(s):** Supersedes 430. An exterior zero adjacent to the charged triple wastes a required bonus, excluding equality. The M≥4 uniqueness argument in peer TWO/family.md stands.  
**Artifacts:** REVIEW.tsv rows 384–385, ../TWO/family.md, CONNECTIONS.md. No control_outcome returned.  
**Priority:** high

**R-FOUR-433 | Alphabet at fixed positions**  
**Status:** Unconditional  
**Summary & key equation(s):** Under the exceptional grouped criterion the fixed-layout alphabet is J+1 plus the minimum partition count for unions of forced spent intervals of size at most H per part. Example 111 versus 112 messages for the same 320 tests.  
**Artifacts:** REVIEW.tsv rows 384,403,405, ../TWO/motion_labels.md, CONNECTIONS.md final proof. No control_outcome returned.  
**Priority:** highest

**R-FOUR-434 | Nonconsecutive classes save a message**  
**Status:** Unconditional  
**Summary & key equation(s):** Under 433 with m=17,H=120,J=223 witness unions 60,120,60 require two parts versus three consecutive parts. Exact residual-space DP for arbitrary indices, with direct subset controls.  
**Artifacts:** REVIEW.tsv rows 384,403,405. partition.py, partition.log, CONNECTIONS.md final section. No control_outcome returned.  
**Priority:** highest

**R-FOUR-435 | Inclusive endpoint correction to 433**  
**Status:** Unconditional  
**Summary & key equation(s):** Seven consecutive pair boundaries at m=17 cover 24 positions from 0 through 23, correcting the preliminary 23. The disjoint count 126 and the alphabet sizes 111 and 112 stand.  
**Artifacts:** REVIEW.tsv rows 384,403,405. TWO handoff at 2940 s, partition.py and partition.log last two lines. No control_outcome returned.  
**Priority:** high

**R-FOUR-436 | Variable-suffix alphabet complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** The explicit fixed-layout alphabet threshold decision with odd M≥5 and suffix bins (M,6,2,2) is strongly NP-complete by reduction from standard 3-PARTITION. Use w_i=8M+3a_i−B and exact total capacity kH.  
**Artifacts:** REVIEW.tsv rows 384,403,405. R-FOUR-426,433,434. CONNECTIONS.md final proof, load_check.py and load_check.log. No control_outcome returned.  
**Priority:** highest

**R-FOUR-437 | Sharp linear-scan approximation**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-FOUR-433 greedy consecutive classes cost at most 3/2 times optimal conflict count and 1+1/(2(H−m)+4) times optimal whole alphabet. Three disjoint runs attain both bounds.  
**Artifacts:** REVIEW.tsv rows 384,403,405. CONNECTIONS.md final proof, greedy.py and greedy.log. No control_outcome returned.  
**Priority:** highest

**R-FOUR-438 | Approximation scheme and integer obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** On explicit exceptional fixed-layout inputs with suffix parameters supplied, the whole alphabet admits a PTAS. An FPTAS would imply P=NP. After merging age m with the cap, at most m recent bins have uncapped age, improving the exact state count to (H+2)^m (p+1)^(H+1).  
**Artifacts:** REVIEW.tsv rows 384,403,405. CONNECTIONS.md final proof, R-FOUR-434,436,437. No control_outcome returned.  
**Priority:** high

**R-FOUR-439 | Constructive conflict partition**  
**Status:** Unconditional  
**Summary & key equation(s):** With sorted indices and supplied exceptional suffix parameters, classes.py returns conflict classes under the whole-alphabet tolerance. Verified 2304 abstract interval instances and tolerance transition from 1/210 to 1/211 on the extremal instance.  
**Artifacts:** REVIEW.tsv rows 384,403,405. classes.py, classes.log, partition.py, THREE handoff at 3121 s. No control_outcome returned.  
**Priority:** high

**R-FOUR-440 | Stability of the complete pair family**  
**Status:** Unconditional  
**Summary & key equation(s):** For all k-subsets of n same-direction sites the maximum scalar squared cost is at least k(n−k)/n plus the squared deviation from equal distances k/n. The nine-site 36-choice witness attains equality.  
**Artifacts:** CONNECTIONS.md R-FOUR-440, cross-review FOUR-240/243 assigned to ONE. Shared upper calculation ../ONE/ring/shared.out. No control_outcome returned.  
**Priority:** medium

**R-FOUR-441 | Pair layer with ten or more eligible sites**  
**Status:** Unconditional  
**Summary & key equation(s):** Under ranked floors .144,.154,.172 with multiplicities 3,2,remaining and squared budget 1.558, at most 34 two-site edits for n≥10.  
**Artifacts:** CONNECTIONS.md R-FOUR-441, pairbound.py, pairbound.log. Cross-review FOUR-240 assigned to ONE. No control_outcome returned.  
**Priority:** medium

**R-FOUR-442 | Centroid survives missing pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** At least 32 of 36 pairs suffice for uniform marginals on nine vertices and on any remaining seven by path splicing.  
**Artifacts:** CONNECTIONS.md R-FOUR-442, FOUR-240 shared topic with ONE, THREE handoff 3383 s. No control_outcome returned.  
**Priority:** medium

**R-FOUR-443 | Six deletions sharp for a prescribed pair**  
**Status:** Unconditional  
**Summary & key equation(s):** On nine sites six missing pairs permit uniform incidence and prescribed probability ≥1/9 with that edge added. Seven can prevent positive weight even on a present pair.  
**Artifacts:** CONNECTIONS.md R-FOUR-443, FOUR-240, TWO 3436 s and THREE 3442 s handoffs, exact scalar witness there. No control_outcome returned.  
**Priority:** medium

**R-FOUR-444 | Joint energy and centroid bound closes the leaf**  
**Status:** Unconditional  
**Summary & key equation(s):** Under FOUR-240 promised Fourier bounds and the nine-site pair setting, the scalar leaf obstruction cannot occur for a valid scan. The common perturbation gives 8/3 ≤ 9/8+36(.00482)+.070√364 <8/3.  
**Artifacts:** CONNECTIONS.md R-FOUR-444, ../TWO/REPORT.md centroid argument, TWO 3498 s doubling estimate. No control_outcome returned.  
**Priority:** high

**R-FOUR-445 | Nine active sites with 26 feasible pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-FOUR-444 hypotheses and nine active sites with at least 26 feasible pairs, only K4 joined to five independent sites remains possible. Discrete positive contributions give squared centroid norm ≥120/81 after adding the doubling push.  
**Artifacts:** CONNECTIONS.md R-FOUR-445, FOUR-240, TWO 3534 and 3541 s handoffs. No control_outcome returned.  
**Priority:** high

**R-FOUR-446 | Scalar survivor and two-coordinate target**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-FOUR-445 hypotheses only a true clique pair can remain with sum of two errors >1.4105. Scalar witness .25 and .2 gives 26 pairs.  
**Artifacts:** CONNECTIONS.md R-FOUR-446, THREE 3660 s and ONE 3677 s handoffs. Separate shared global calculation ../ONE/CONNECTIONS.md R-ONE-396. No control_outcome returned.  
**Priority:** high

**R-FOUR-447 | Degree twelve resonance obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** For same-sign inverse errors with δ≤.05884 under the odd Möbius bound, absence of relations through 12 forces combined error <1.320.  
**Artifacts:** CONNECTIONS.md R-FOUR-447, FOUR-240, ../TWO/REPORT.md odd-orbit lift. No control_outcome returned.  
**Priority:** high

**R-FOUR-448 | Independent check of repaired joint bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Distinct nonfixed folded lags under FOUR-240 five-free precision have joint same-sign error <1.325. Both projective signs included. This closes R-FOUR-446.  
**Artifacts:** CONNECTIONS.md R-FOUR-448, auditjoint.py and auditjoint.log, ../ONE/ring/crosscert.py and nonfixed.py, TWO sign correction. No control_outcome returned.  
**Priority:** highest

**R-FOUR-449 | Averaged mesh curvature**  
**Status:** Unconditional  
**Summary & key equation(s):** For FOUR-240 under original precision, edited distances exceed .20066 except orders 7,8,16. On meshes larger than twice the highest frequency, shifted cosine mean square 1/2 reduces the curvature allowance.  
**Artifacts:** CONNECTIONS.md R-FOUR-449, mesh.py, mesh.log and shared ../ONE/ring/largetail.py inputs. No control_outcome returned.  
**Priority:** high

**R-FOUR-450 | Two-hub exclusion irrespective of signs**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-240 ranked floors and energy exclude 12 leaves with nine common neighbors or 13 leaves with both hub degrees at least four, counting only leaf neighbors.  
**Artifacts:** CONNECTIONS.md R-FOUR-450, mesh.log, THREE 3998 s and TWO 4039 s handoffs. No control_outcome returned.  
**Priority:** high

**R-FOUR-451 | Repaired covariance at 1.315**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-FOUR-448 hypotheses the inverse sum has magnitude below 1.315 by the 1.28 squared-mean cutoff and six lifted exceptions.  
**Artifacts:** CONNECTIONS.md R-FOUR-451, audit315.py and audit315.log, ../TWO/four/peak.py. No control_outcome returned.  
**Priority:** highest

**R-FOUR-452 | Balanced controls collapse for every placement**  
**Status:** Unconditional  
**Summary & key equation(s):** At q=427 and FOUR-240 precision, the balanced 23-choice controls retain at most one candidate under order-specific joint tests. P=30 gives both signs below 1.299597.  
**Artifacts:** CONNECTIONS.md R-FOUR-452, q427.py, q427.log, ../TWO/balanced.py and ../THREE/balanced23.py. No control_outcome returned.  
**Priority:** highest

**R-FOUR-453 | Singleton energy obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** With FOUR-240's valid scan, fixed sum and ranked floors, 24 one-edit profiles force doubled residual norm above 1.05 and below .84.  
**Artifacts:** CONNECTIONS.md R-FOUR-453, R-FOUR-444, mesh.log, TWO 4218 s and THREE 4229 s. No control_outcome returned.  
**Priority:** high

**R-FOUR-454 | At most 22 singleton candidates**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-FOUR-453 hypotheses, 23 singles force a positive lower-minus-upper norm gap exceeding .03017 by charging outside energy to both bounds.  
**Artifacts:** CONNECTIONS.md R-FOUR-454, mesh.log, R-FOUR-444 and 453. Parallel argument TWO 4311 s. No control_outcome returned.  
**Priority:** highest

**R-FOUR-455 | All three net counts in one balanced family**  
**Status:** Unconditional  
**Summary & key equation(s):** At q=427, h positive hubs gives net h and 23 scalar candidates for h=0,1,2. The new h=1 case gives twelve singles and eleven triples. At most one survives order-specific screening for any placement.  
**Artifacts:** CONNECTIONS.md R-FOUR-455, mixed427.py, mixed427.log, q427.log and R-FOUR-452. No control_outcome returned.  
**Priority:** high

**R-FOUR-456 | Two hubs cannot share three leaves**  
**Status:** Unconditional  
**Summary & key equation(s):** Under full pointwise Fourier screening at U=1.7652 and five-free q, reflected unit differences cannot realize a complete two-by-three rectangle with common leaf sign. Use (9/2) E V ≤ E(U−D)² and condition on frequencies outside multiples of 2 or 3.  
**Artifacts:** CONNECTIONS.md R-FOUR-456, parent FOUR-222 and 240. TWO 4402 s, THREE 4419 s and ONE 4413 s handoffs. No control_outcome returned.  
**Priority:** highest

**R-FOUR-457 | Audit of rectangle pruning**  
**Status:** Unconditional  
**Summary & key equation(s):** Under the screened FOUR-240 hypotheses, equal-net histories differing on two high sites share at most two low choices. The 22 bound uses the weaker five limit. The exceptional two-hub branch fails by the seventeen-leaf floor estimate.  
**Artifacts:** CONNECTIONS.md R-FOUR-457, ../ONE/ring/rect.cpp, ../THREE/audit/NOTES.md, ONE 4493 s handoff. No control_outcome returned.  
**Priority:** high

**R-FOUR-458 | Odd-budget repair to R-FOUR-457**  
**Status:** Unconditional  
**Summary & key equation(s):** The original low-slot cutoff could omit a half-unit. Use 499−r in thousandths and retain r=240. Repaired shared enumeration preserves the 22 bound.  
**Artifacts:** CONNECTIONS.md R-FOUR-458, ../TWO/rectaudit/safe.cpp and safe.out, TWO 4528 and 4552 s handoffs. No control_outcome returned.  
**Priority:** highest

**R-FOUR-459 | Two verified rounding repairs**  
**Status:** Unconditional  
**Summary & key equation(s):** For every admissible split of integer reserve and charged high excess, both corrected low cutoffs are lower bounds. The ceiling-reserve repair preserves the original even-s threshold.  
**Artifacts:** CONNECTIONS.md R-FOUR-459, rounding.py and rounding.log, ../THREE/audit/rectplus.cpp and rectplus.txt, ../ONE/ring/rectsafe.out. No control_outcome returned.  
**Priority:** high

**R-FOUR-460 | Pair bounds from the exchange clique**  
**Status:** Unconditional  
**Summary & key equation(s):** Under the Fourier and pair screens and the exchange lemma, both pure pair layers have ≤15 edges by degree and energy inequalities. Net zero admits one additional nearest profile.  
**Artifacts:** CONNECTIONS.md R-FOUR-460, R-FOUR-456, ../THREE/exchange.py, exsmall.py, exclique.py, ../ONE/ring/exsmall.py. No control_outcome returned.  
**Priority:** highest

**R-FOUR-461 | Exchange overlaps exclude fifteen edges**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-FOUR-460 screening both pair layers have ≤14 edges. Only the folded order-eight pair can be shared by two distinct size-four exchange cliques in an intersection of size two.  
**Artifacts:** CONNECTIONS.md R-FOUR-461, overlap.py and overlap.log, ../THREE/exsmall.txt and exchange.py. No control_outcome returned.  
**Priority:** high

**R-FOUR-462 | Disjoint preimages sharpen the pure bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** Under R-FOUR-461 hypotheses h four-neighbor rows need ≥3h sites. Like signs allow ≤12 pairs, opposite ≤13 plus nearest.  
**Artifacts:** CONNECTIONS.md R-FOUR-462, degree.py, degree.log, overlap.log and TWO 4817/4854 s handoffs. No control_outcome returned.  
**Priority:** highest

**R-FOUR-463 | Mixed cap audit**  
**Status:** Unconditional  
**Summary & key equation(s):** At FOUR-240 precision the valid screened global list has ≤20 candidates, with ≤19 FOUR-243 comparisons.  
**Artifacts:** CONNECTIONS.md R-FOUR-463, ../ONE/ring/cap20.cpp and cap20.out compared with rectsafe.cpp, ../THREE/audit/NOTES.md and ../TWO/rectaudit/safe20.out. No control_outcome returned.  
**Priority:** highest
