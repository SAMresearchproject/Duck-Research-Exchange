**R-ONE-001 | Binary suffix, all variance sizes, TWO-005/008 plus upper.log**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-009 (checked). Local derivation in this row. Distinct D profiles suffice by TWO-002. 2^n outputs exhaust domain. n+3 suffix gives one cell above lower bound at 15–17, superseded by 010.  
**Artifacts:** REVIEW.tsv row 1, TWO/REPORT.md:L141, leads.txt line 27, drafts.tsv row 1. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-002 | TWO-007/008 normalized minimum q=38 at 18, 2n+3 at 15–17**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-010 (checked). Local derivation in this row. audit.py/audit.log recompute directed mismatch as weight minus cyclic intersection for all rejects. 53+108+247 exclusions, 486 at 18. certify.py accumulates ordered differences including midpoint once per ordered pair, certify.log cardinality 262144 suffices.  
**Artifacts:** REVIEW.tsv row 2, TWO/REPORT.md:L145, leads.txt line 28, drafts.tsv row 2. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-003 | TWO-010 insertion only, q=40 at 19**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-011 (checked). Local derivation in this row. audit.log regenerates both complete child sets, verifies all failed pairs. extend.log leaves two successes of 388, extend20.log zero of 46. No implication outside these children.  
**Artifacts:** REVIEW.tsv row 3, TWO/REPORT.md:L161, leads.txt line 29, drafts.tsv row 3. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-004 | TWO-007/011, q=42 at 20**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-012 (checked). Local derivation in this row. full20.log row 440 suffix 0001010010000011001101 SUCCESS at lower bound, audit.log verifies preceding failures. Exact profile string equality makes hash bucket coincidence harmless.  
**Artifacts:** REVIEW.tsv row 4, TWO/REPORT.md:L165, leads.txt line 30, drafts.tsv row 4. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-005 | TWO-001 q=4(n−1), filled minus cleared variance**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-013 (checked). Local derivation in this row. Adding interval variance to twice covariance cancels f(e−s) against f(t−s) in each case by e=2a+t and evenness. Remaining −f(s) gives claimed difference. Odd m ≤3/16, even m parabola maximized at nearest multiple of four to n−1.  
**Artifacts:** REVIEW.tsv row 5, TWO/REPORT.md:L169, leads.txt line 31, drafts.tsv row 5. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-006 | TWO-013 strict radius, n=3–10**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-014 (checked). Local derivation in this row. audit.log sums shifted count squares over q phases. At 9, 248/1024 < 1/4. Midpoint belongs to both closed half-distance boxes, triangle inequality excludes smaller overlap.  
**Artifacts:** REVIEW.tsv row 6, TWO/REPORT.md:L179, leads.txt line 32, drafts.tsv row 6. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-007 | TWO-014 through 17, distances.cpp:9–36**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-015 (checked). Local derivation in this row. Order swap occurs only after rejection so cannot skip improving pairs. audit.log independently reproduces scaled minima witnesses 400,464,576,672,784,864,1024. At 12 and 16 parabola predicts 480 and 896.  
**Artifacts:** REVIEW.tsv row 7, TWO/REPORT.md:L183, leads.txt line 33, drafts.tsv row 7. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-008 | Symmetric binary fixed support span d**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-016 (checked). Local derivation in this row. Shorter flank a≤(q−n−d−1)/2 implies 2a+d≤n−3 below threshold. Reflection about a+1.5 exchanges fixed and copied sets and swaps free neighbors, preserving all D.  
**Artifacts:** REVIEW.tsv row 8, TWO/REPORT.md:L46, leads.txt line 34, drafts.tsv row 8. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-009 | TWO-002/027/028 exact real decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-029 (checked). Local derivation in this row. Opposite parity cross spectra are imaginary. Zero-sum filter kills unknown offset, q≥2L−1 separates signed lags. Reversal gives ±Y², triangular division by 2 leading coefficient. Both signs imply periodic sum contradicting fixed arc. O(n²) after inversion.  
**Artifacts:** REVIEW.tsv row 9, TWO/REPORT.md:L322, leads.txt line 35, drafts.tsv row 9. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-010 | sparseframes.log three-marker search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-030 (context). Local derivation in this row. Finite n=5–14 cannot settle sparse law. TWO-060 removes support restriction for real payloads.  
**Artifacts:** REVIEW.tsv row 10, TWO/REPORT.md:L334, leads.txt line 36, drafts.tsv row 10. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-011 | TWO-020/024–026 rational pilot q≥3n**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-031 (checked). Local derivation in this row. Any midpoint solution remains in each W. Two coprime degree d homogeneous factors times degree l≥d−1 forms span by kernel dimension max(0,l−d+1). Symmetrize for low image. Fixed ratio recurrence after trimming zero ends propagates from m zeros, see 039.  
**Artifacts:** REVIEW.tsv row 11, TWO/REPORT.md:L338, leads.txt line 37, drafts.tsv row 11. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-012 | TWO-028/029 odd q=3n+1**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-032 (checked). Local derivation in this row. Period 3 subtraction leaves adjacent sums of antisymmetric h. Alternation plus central zero kills it. gcd(q,3)=1 rules out periodic ambiguity. q−2(n+3)+1=n−4 excludes n=3 from square algorithm. improved.log replaces obsolete index.  
**Artifacts:** REVIEW.tsv row 12, TWO/REPORT.md:L352, leads.txt line 38, drafts.tsv row 12. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-013 | TWO-031 even n=2r≥12**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-037 (checked). Local derivation in this row. All inverse corrections start at ≥r/2 so squares vanish mod z^r. Sum 2j−1=2r−1 kills mass, then λ=0 and triangular pivots clear s. Small r=6,7,9 via family.log peel to zero including 7→0 at 14.  
**Artifacts:** REVIEW.tsv row 13, TWO/REPORT.md:L382, leads.txt line 39, drafts.tsv row 13. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** highest

**R-ONE-014 | TWO-037 odd n≥17 corrected center**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-038 (checked). Local derivation in this row. deg V=b+2≤r−2 makes (1−z)V miss center and vanish at ±1. zV/(1−z) also misses center and vanishes at 1. Hence c=0, alternating residual coefficient of (1−z)/(1+z) is ±2 forcing s0=0. family.log covers 17,21. family_first.log invalidates older b at 17,21,25.  
**Artifacts:** REVIEW.tsv row 14, TWO/REPORT.md:L404, leads.txt line 40, drafts.tsv row 14. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-015 | TWO-031 all injective real designs q≥3n**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-039 (checked). Local derivation in this row. Two degree m−1 filters shifted R times span 2R−max(0,R−m+1)=R+m−1 dimensions for R≥m−1. Thus fixed segment constant, gcd cancellation supplies collision at nonzero stabilization by TWO-026. Quotient kills unknown quadratic terms, each strict reduction at most doubles degree.  
**Artifacts:** REVIEW.tsv row 15, TWO/REPORT.md:L424, leads.txt line 41, drafts.tsv row 15. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** highest

**R-ONE-016 | TWO-029/032 branch-free within support bound**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-040 (checked). Local derivation in this row. At primitive root data stencil vanishes. Real period 2 or 3 zero first harmonic would be constant. Ramp starts at derivative 2q. Taylor recursion divides only by fixed twice-leading value. Translation costs sum of linear row lengths, n=3 odd comb exception as 032.  
**Artifacts:** REVIEW.tsv row 16, TWO/REPORT.md:L432, leads.txt line 42, drafts.tsv row 16. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-017 | TWO-041/052 unbounded real uniform gain all sizes**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-053 (checked). Local derivation in this row. Two feasible fits share floor(q/2)−e−2f good rows. At 2n low rank ≤n suffices simultaneously by finite determinant avoidance. Below retain n independent nuisance rows if possible and split deleted disagreements e,f,f. Positive noise needed for density obstruction.  
**Artifacts:** REVIEW.tsv row 17, TWO/REPORT.md:L570, leads.txt line 43, drafts.tsv row 17. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** highest

**R-ONE-018 | TWO-052 withdrawn full nuisance rank**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** TWO-054 (context). Local derivation in this row. q=18 m≤6 gives 3m≤q so both positive low columns equal −2m². nuisance.log kernel changes no payload. At q=4n+4 corrected degree ≤n. Single marker two deletion failure separate.  
**Artifacts:** REVIEW.tsv row 18, TWO/REPORT.md:L580, leads.txt line 44, drafts.tsv row 18. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-019 | TWO-052/053 s=n+2+e+2f n≥3**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-055 (checked). Local derivation in this row. Two nuisance columns independent by distinct m. At minimum any n+2 common rows require rank two. Hinge divided by m vanishes on two small points or has three large points forcing impossible affine identity after multiplying back. Thus every m≤q/n, q≥ns with equality by first s.  
**Artifacts:** REVIEW.tsv row 19, TWO/REPORT.md:L588, leads.txt line 45, drafts.tsv row 19. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** highest

**R-ONE-020 | TWO-052 one schedule**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-056 (checked). Local derivation in this row. Earliest pivot and largest remaining index uniquely maximize R−t+i. Its coefficient times nonsingular minor is determinant slope so at most one binary choice fails. Induct n times. sparsebuild.log corrects shifted.log fixed offsets.  
**Artifacts:** REVIEW.tsv row 20, TWO/REPORT.md:L600, leads.txt line 46, drafts.tsv row 20. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-021 | TWO-055/056 q=n(n+2)**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-057 (checked). Local derivation in this row. Open interval length (n+1)/q<1/n≤1/[L(L−1)]. Each marker supplies ≤1 divisor vector after division by m. Rank L needs ≥L−2 in addition to two nuisance columns. Exact minimum open.  
**Artifacts:** REVIEW.tsv row 21, TWO/REPORT.md:L606, leads.txt line 47, drafts.tsv row 21. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-022 | TWO-024–027 supplied exact total q=3n−2**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-058 (checked). Local derivation in this row. Mass zero imposes λ=0 but also T(1)=0, refunding one codimension throughout gcd reduction. ±1 evaluations independent on center and neighbor pair. Adjacent constant sums imply alternating deviation, killed by even symmetry or odd zero sum after constant vanishes. 2n−4≥n−1 seeds propagation.  
**Artifacts:** REVIEW.tsv row 22, TWO/REPORT.md:L618, leads.txt line 48, drafts.tsv row 22. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-023 | TWO-041 exact versus bounded-error total**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-059 (checked). Local derivation in this row. Zero-sum h=1−z has only common root 1 with padded reverse. Dense low rank n−1 leaves n−1 contrasts at 4n−4. Noisy approximants recover rank n requiring 2n−1 sizes. At shorter optimum midpoint lag doubles last entry, longer optimum midpoint blank calibrates C0.  
**Artifacts:** REVIEW.tsv row 23, TWO/REPORT.md:L626, leads.txt line 49, drafts.tsv row 23. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** highest

**R-ONE-024 | TWO-033/037–039/047 real data binary pilot**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-060 (checked). Local derivation in this row. Reversal removes palindromes and complement fixes start. 2^28+(2^28−2^14)/2=402644992. exact15.log 115028+14760+8511=138299 survivors all obstructed by dimension or stabilization. Together q=3n at 12,14 and ≥16 else 3n+1. Finite exclusions rely on parent screening.  
**Artifacts:** REVIEW.tsv row 24, TWO/REPORT.md:L636, leads.txt line 50, drafts.tsv row 24. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-025 | FOUR-001 ordinary kth smallest absolute difference through 7**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-005 (checked). Local derivation in this row. scan.py minimizes descending then reverses indexing. Every vector in five-symbol cube realizable independently. sensors.py re-evaluates scan.txt witnesses with wrapped positive signs. Single leading change gives sorted powers simultaneously.  
**Artifacts:** REVIEW.tsv row 25, THREE/REPORT.md:L64, leads.txt line 13, drafts.tsv row 25. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-026 | scan.py diff input repair**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-006 (context). Local derivation in this row. Clipping a to legal range leaves a−d legal even at ±2. Linearity permits subtraction. No native control.  
**Artifacts:** REVIEW.tsv row 26, THREE/REPORT.md:L9, leads.txt line 14, drafts.tsv row 26. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-027 | Ordinary anchor order nonwrapping threshold A**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-007 (checked). Local derivation in this row. Before pivot leading zero bounds tail by A−1. At pivot negative unit and later +2 reinforce. Later leading +2 dominates. Sum 2·3^t through j gives 3^(j+1)−1, strictly superincreasing, absolute positions except anchor.  
**Artifacts:** REVIEW.tsv row 27, THREE/REPORT.md:L91, leads.txt line 15, drafts.tsv row 27. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-028 | THREE-007 supersedes anchor_initial/second/third**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-008 (context). Local derivation in this row. At final pivot magnitude A itself must count. Larger cutoffs lose pivot contribution. Physical suffix increases because signed digits reset.  
**Artifacts:** REVIEW.tsv row 28, THREE/REPORT.md:L99, leads.txt line 16, drafts.tsv row 28. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-029 | THREE-020 supersedes half-grid orbit**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-021 (context). Local derivation in this row. 3^n=M−1 reflects fractional half cuts modulo M with half-M shift. Squaring restores orbit. Periodic replacement makes (N−1)r divisible by M.  
**Artifacts:** REVIEW.tsv row 29, THREE/REPORT.md:L190, leads.txt line 17, drafts.tsv row 29. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-030 | THREE-020 seventh tolerance two gap values divisible by three**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-022 (checked). Local derivation in this row. B≡±1 mod 7 closes endpoint set. Cayley Hamilton reduces binary traces at adjacent equal letters, alternating residue reversible cyclically. With ≥3 of each letter odd-gap count zero or ≥3, so neither correction fires. With fewer, reversal is rotation.  
**Artifacts:** REVIEW.tsv row 30, THREE/REPORT.md:L201, leads.txt line 18, drafts.tsv row 30. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-031 | THREE-022 and REPORT.md:301 through n=30 only**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-023 (checked). Local derivation in this row. sensors.log Burnside counts 4971067 and 35792567. Unequal residues exclude equality, exacttrace and collision.txt resolve ties. Width 27 second coefficient difference 556992505240704 by subtraction, degree 0 alone fails.  
**Artifacts:** REVIEW.tsv row 31, THREE/REPORT.md:L203, leads.txt line 19, drafts.tsv row 31. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** highest

**R-ONE-032 | THREE-022 eighth tolerance ≥2 ordinary sensors**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-024 (checked). Local derivation in this row. B=3 yields E=[[3,3],[0,2]], O identical. Even n exceptional displacement ≤1/18 enforces odd offsets to every other sensor. Multiplying two signs by (U−3)/4 and (V+1)/2 yields stated correction, zero at U=3. Binary reversal as 022.  
**Artifacts:** REVIEW.tsv row 32, THREE/REPORT.md:L248, leads.txt line 20, drafts.tsv row 32. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-033 | THREE-035 hidden all-fire bit iid symmetric differences n≥6 δ≤1/4**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-037 (checked). Local derivation in this row. Symmetric nonneighbor cube removes pair information. k≥3 summed neighbor KL ≤4k(p/2)^k z^(l−1)/(lp), l=n−k. Maximizing p² exp(−p(l−1)) gives n^-2 for l≥n/2, rest exponentially small. Directed averaging costs n² log(n/δ), giving n^5 log with matching p=1/n triples.  
**Artifacts:** REVIEW.tsv row 33, THREE/REPORT.md:L422, leads.txt line 21, drafts.tsv row 33. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** highest

**R-ONE-034 | THREE-037 fixed k Hellinger objective**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-038 (checked). Local derivation in this row. With z=1−p rationalization makes failure term O(n^−2k). Log derivative k/c−1−1/s with s²=1−exp(−2c) gives unique crossing by concavity of ks/(1+s). Roots .96042 and 1.48005 agree with affinity.txt. Finite deficits separate.  
**Artifacts:** REVIEW.tsv row 34, THREE/REPORT.md:L450, leads.txt line 22, drafts.tsv row 34. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-035 | THREE-035 hidden joint magnitudes fair independent signs n≥5 δ≤1/4**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-039 (checked). Local derivation in this row. Long edges disjoint per cyclic query. Negative-to-positive failure ratio ≤1/(1−2^(1−k))≤2 even mixed with uninformative draws. Directed averaging over half cube costs Θ(n² log(n/δ)). Forced unit triples fire ≥1/4 on positive cycles.  
**Artifacts:** REVIEW.tsv row 35, THREE/REPORT.md:L475, leads.txt line 23, drafts.tsv row 35. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** highest

**R-ONE-036 | THREE-038/039 likelihood decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-040 (checked). Local derivation in this row. Product affinity ρ^r bounds either error by 1/[100(n−1)²], union over normalized bits. hidden.txt True only 8 sparse and target, 16 target. Seed 122 simulations separate from plans.  
**Artifacts:** REVIEW.tsv row 36, THREE/REPORT.md:L487, leads.txt line 24, drafts.tsv row 36. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-037 | THREE-048 fixed eighth full histogram**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-049 (context). Local derivation in this row. Finite through 34. Binary constant trace symmetry alone gives no higher coefficient equality. Unbounded oriented recovery open.  
**Artifacts:** REVIEW.tsv row 37, THREE/REPORT.md:L597, leads.txt line 25, drafts.tsv row 37. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-038 | replay_checked.log diagnostic rebuild**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-050 (checked). Local derivation in this row. Totals and comparisons passed including 25350 referrals. sensors.log parses gain.full.json THREE_PAIR_GAIN COMPLETED, EXACT_LOG_EXPRESSION at line 317. Display truncation separate from numerical status.  
**Artifacts:** REVIEW.tsv row 38, THREE/REPORT.md:L616, leads.txt line 26, drafts.tsv row 38. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-039 | FOUR-011/015 uniform words maximal independent integer noise**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-017 (checked). Local derivation in this row. At most one competitor makes overlap probabilities additive. Expanding two signed orientations gives 4(4AB/3−3(A+B)+6)/N² decreasing in A+B at fixed AB while Z increases. A=B=3 gives zero.  
**Artifacts:** REVIEW.tsv row 39, FOUR/REPORT.md:L206, leads.txt line 1, drafts.tsv row 39. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-040 | FOUR-017 risk diagonal transform**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-018 (checked). Local derivation in this row. Affine slopes multiply to −1/N by odd parity. Coefficient of y^k in W(b−y/N)^k understood as W(y) times power gives binomial convolution. Inverse translations cancel by (1−1)^j. d seeds times d stages times quadratic composition yields O(d⁴).  
**Artifacts:** REVIEW.tsv row 40, FOUR/REPORT.md:L218, leads.txt line 2, drafts.tsv row 40. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-041 | FOUR-017 d=3…7 all widths**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-019 (checked). Local derivation in this row. Local factor omits own radix and variable multiplicity saves preceding active factor. grid.py smooth multiplies monomial by (3^b−3^a)(3x+u)^a x^b. Expanded axis length 2d−1, corrected following stride. grid.log/grid_more.log positive constants no negatives. Smoothing drops sum of squares.  
**Artifacts:** REVIEW.tsv row 41, FOUR/REPORT.md:L247, leads.txt line 3, drafts.tsv row 41. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-042 | FOUR-019 balanced placements d≤9**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-020 (checked). Local derivation in this row. Total degree ≤d(d−1) after x or 3x substitution. Shifted nonnegative winner differences extend tail. order.log indices 1 and 3 mean h=2,4 yielding n=10,22,23. order_more.log has no unbalanced d=8,9 comparison.  
**Artifacts:** REVIEW.tsv row 42, FOUR/REPORT.md:L259, leads.txt line 4, drafts.tsv row 42. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-043 | FOUR-011 normalized integer paths Narrow.lean**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-029 (checked). Local derivation in this row. Band upper bound Bhi+m−L=B(hi−lo+1)−1<N. Three ordered starts end reversed, contradict cyclic order preservation. Narrow.log confirms both declarations only for normalized hypotheses.  
**Artifacts:** REVIEW.tsv row 43, FOUR/REPORT.md:L367, leads.txt line 5, drafts.tsv row 43. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-044 | FOUR-028 known n,d=6 Z plus exact risk**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-030 (checked). Local derivation in this row. sensors.py/log Burnside independently gives 19792 comparisons across 32 patterns. Rank substitution covers every increasing power tuple. Unique minimum valuation forbids zero. exact6.log overflow/tree referrals require retry6.log done 23 0 82407 37. Risk alone across multisets open.  
**Artifacts:** REVIEW.tsv row 44, FOUR/REPORT.md:L375, leads.txt line 6, drafts.tsv row 44. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** highest

**R-ONE-045 | FOUR-025/027 labeled sensors n≥7 reserve 0…4**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-031 (checked). Local derivation in this row. Two translations of 013 within five occupied sites must intersect once by distinct differences. Orient shift positive 1,2,3 forcing forbidden 2,2,4 respectively. Thus absolute unordered selected locations. FOUR-030 alternative four references needs Z too.  
**Artifacts:** REVIEW.tsv row 45, FOUR/REPORT.md:L381, leads.txt line 7, drafts.tsv row 45. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-046 | FOUR-031 spare site, r=2f+e+1**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-032 (checked). Local derivation in this row. Move to spare or swap realizes column distance. Each site decodes separately. r=1 k≤q+q/2 by singleton weights. r≥2 cycle repetitions supply weights and distance, odd cover adds nonneighbors except triangle where reinforced edges have degrees r+1,r and multiplicity (r+1)/2. k=1 r, k=2 ceil(3r/2).  
**Artifacts:** REVIEW.tsv row 46, FOUR/REPORT.md:L389, leads.txt line 8, drafts.tsv row 46. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-047 | FOUR-036–038 arbitrary signs, extreme-set success data**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-041 (checked). Local derivation in this row. Marked inactive extreme seeds backward recursion giving 2·5^(n−h)·9^(h−1). Ratio 9/5 separates count bands. h exp(−tK_h/(N²−N)) uniformly small at order (9/5)^n, native full versus one hole differ only on rare success of probability 3K₁/(N²−N).  
**Artifacts:** REVIEW.tsv row 47, FOUR/REPORT.md:L541, leads.txt line 9, drafts.tsv row 47. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-048 | FOUR-041 visible uniform distinct pairs all-pass bit proper mask**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-042 (checked). Local derivation in this row. Two units on reverse neighbor support have 16·3^(n−2) realizations, half expose sign. Other edges get extra disjoint supports. Unseen factorial moments tend exp(−jc) for fixed j, fair guessing gives exp(−exp(−c)/2). Full mask removes inactive seed.  
**Artifacts:** REVIEW.tsv row 48, FOUR/REPORT.md:L559, leads.txt line 10, drafts.tsv row 48. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** highest

**R-ONE-049 | FOUR-042 chosen visible adaptive probes**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-043 (checked). Local derivation in this row. Inactive targets give signs first. Return arc containing inactive permits a third digit forcing other row pass. Remaining reverse sign known by complementary arc. Exactly m(n−1) independent bits, singleton mask discovery ≤n more.  
**Artifacts:** REVIEW.tsv row 49, FOUR/REPORT.md:L594, leads.txt line 11, drafts.tsv row 49. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

**R-ONE-050 | FOUR-043 known one hole, fixed or iid visible**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-044 (checked). Local derivation in this row. Opposite reverse subfamily entropy m+H. Missing direct setting requires ≥4 paths covering assignments. Four partition paths yield entropy 2, five lose ≥5(1−.55)>2. Thus m+3H. Two-active cap needs 2H direct plus sum of 2j−1=m+2H. Disjoint crossing coupons give iid Θ(n² log n).  
**Artifacts:** REVIEW.tsv row 50, FOUR/REPORT.md:L604, leads.txt line 12, drafts.tsv row 50. See REPORT.md for shared checks. control_outcome none returned.  
**Priority:** high

