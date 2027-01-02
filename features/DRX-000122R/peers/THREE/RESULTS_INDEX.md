**R-THREE-001 | ONE-013 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Even length gain DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Exact worst-row gain 16−(c/q) product p/(p+1) over odd prime divisors. Corrected draft variable reuse. Review — ONE-005 parity maximizer survives zero masking. Conditioning on q|K replaces each odd Euler factor by (1−1/p)/(1−1/p²), and halves bracket only for 4|q. At q=2 gives 8. 2(22/7)^2(.794+1/400)<15.75, similarly .778+1/80. even.log covers small q.  
**Artifacts:** REVIEW.tsv row 1, ONE/RESULTS_INDEX.md L73, REPORT.md L106–118. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-002 | ONE-014 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Fast inversion DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Dyadic filtering and convolution in powers-of-five order give O(q log q) real arithmetic and O(q) space, block condition ≤3/2. Corrects speculative condition in outbox. Review — ONE-004 dyadic orders modulo sign. Squaring increases v2 by one since 5^a+1=2 mod 4. Correlation therefore diagonalizes with conjugated kernel, odd squarefree inverse sum times 2π² is 30/(1+1/4)=24. Sum layer sizes geometric. Order two handled separately.  
**Artifacts:** REVIEW.tsv row 2, ONE/RESULTS_INDEX.md L79, REPORT.md L25–37. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-003 | ONE-015 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Noisy four-million-bit reconstruction DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Recovered all 4194304 bits in 1.67 seconds in binary64 on synthetic ±1/257 clipped data. Fixed double phase-zero addition, then reflected sine argument. Review — ONE-014 synthetic symmetric arrays, ONE-011 rounding. Clipping contracts error toward nonnegative truth and 1/257<1/200. Tick zero already in initial count. endtoend.log last row confirms decode timing excluding synthesis. Independent all-size support in ONE-016.  
**Artifacts:** REVIEW.tsv row 3, ONE/RESULTS_INDEX.md L85, REPORT.md L39–43. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-004 | ONE-016 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Full-profile native verification DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. All 2097152 sizes at 2^22 passed exact comparisons with SAMcalc packed convolution, as did smaller trials. Review — ONE-015 inputs, jump scale 8 squared and covariance half. md=2^(a+b)u gives product factor 4^(a+b), folding reversed j computes sum-index kernel. Antipode equals its negative so counted once. certify.log last row 2097152 checks. 2^-25+1/257<1/256.  
**Artifacts:** REVIEW.tsv row 4, ONE/RESULTS_INDEX.md L91, REPORT.md L45–55. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-005 | ONE-029 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Block marker DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Unit block at 4n gives consecutive differences and O(log n) noise gain for real payloads. Review — ONE-004 single difference at 4n. Reverse arc cannot hit payload before 3n, empty sum at 2n. Differencing cancels DC and one Laplacian factor leaving paired harmonic sum.  
**Artifacts:** REVIEW.tsv row 5, ONE/RESULTS_INDEX.md L169, REPORT.md L329–336. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-006 | ONE-030 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Uniform real recovery DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. At q=4n markers in [0,1] give bounded absolute gain for unbounded real inputs, all n. Uses dyadic signs and window cancellation. Review — ONE-029 geometry and ONE-004 jump bound. Both cross shifts sum to twice sine times cosine. Nyquist has no partner hence double coefficient. Subtract constant from test exponential to kill seam. For r,s≥k cotangent tail costs O(k sum_{r≥k}r^-2), near either pole harmonic. Synthesis costs 2·64·360·2/16=5760 times summable log/k^1.25. Prefix bound <31.  
**Artifacts:** REVIEW.tsv row 6, ONE/RESULTS_INDEX.md L175, REPORT.md L337–369. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-007 | ONE-031 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Real marker trials DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. At n=4096 gain 54.01 for stretched sine, 48.06 for adjusted design trained at 128. Finite candidate search. Review — ONE-030 rescaling, finite row norms. Independent check 2·.0571173976·472.78343 rounds to 54.01 since rescaling inverse divides by stretch. analog.log and valdesign.log final entries. Alternate 48.0604 finite only.  
**Artifacts:** REVIEW.tsv row 7, ONE/RESULTS_INDEX.md L181, REPORT.md L370–384. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-008 | ONE-032 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Blind fill trials DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. 516 Bernoulli trials, all within rounding tolerance for M=floor(q^.75/32). Review — ONE-028 Bernoulli trials. blind.log gives 3(64+64+32+12)=516, final M=floor(2^11.5)=2896. Worst .22279 below half-step. No conditioning experiment inferred.  
**Artifacts:** REVIEW.tsv row 8, ONE/RESULTS_INDEX.md L187, REPORT.md L319–321. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-009 | TWO-005 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Arbitrary suffix enumeration TWO-002 profiles give minima 8 for n=3 and 2n+3 at n=4…10 by exhaustive binary suffix search. Advances TWO-004. Review — TWO-002 binary profile equality. Popcount XOR is twice C0−Cd. Complement and reversal commute as suffix actions so normalize first bit then compare normalized reverse. Palindrome permits reversal of 100…0. frames.log includes 23 at n=10. independent.py checks all eight upper witnesses.  
**Artifacts:** REVIEW.tsv row 9, TWO/RESULTS_INDEX.md L29, REPORT.md L117–122. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-010 | TWO-006 context**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent scope — Reflection correction Preliminary two-overlap board argument failed because overlaps share the axis. Correct single-end criterion n−k+a≥2 for palindrome length a gives q≥2n+1. Superseded by TWO-007. Review — TWO-006 shared axis invalidates independent overlaps. One prefix leaves q−(2k−a)=n−k+a free, two endpoints needed. At k=n take first return or opposite run. TWO-007 strengthens.  
**Artifacts:** REVIEW.tsv row 10, TWO/RESULTS_INDEX.md L35, REPORT.md L123–128. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-011 | TWO-007 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Shift with optional complement TWO-006 plus matching constant pairs excludes k=n+1 for n≥3. Hence q≥2n+2. Review — TWO-006 at k=n+1. Without long palindrome both end pairs constant. Shift n−1 consumes n−1 payload bits. Complement cancels in XOR between two completions, singleton cannot be shift invariant. n=3 still shifts nontrivially.  
**Artifacts:** REVIEW.tsv row 11, TWO/RESULTS_INDEX.md L41, REPORT.md L129–132. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-012 | TWO-008 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Remaining length elimination TWO-007 and two-periodic obstruction leave 1,0,11,20 suffixes at n=11…14, all collide. Review — TWO-007 at k=n+2. Twice shifting forces period dividing 2, hence length-five palindrome. Reverse complement overlap even implies even free length, equal endpoints distinguish. check.log final pairs. n=3 outside filter. independent.py verifies all 32 pairs.  
**Artifacts:** REVIEW.tsv row 12, TWO/RESULTS_INDEX.md L47, REPORT.md L133–140. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-013 | TWO-021 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — One-parameter collision family TWO-016 and TWO-020 exclude q≤3n+2 at n≥12. Central pair variation has only ±1 nonzero candidate persistent roots. Review — TWO-020 central perturbation. At B=1,a=1 rows are h[n−1] and 2h[n]. Worst near tail starts at n−3 above central pair for n≥12. Reciprocal elimination gives sum polynomial nonzero at 1. Exponent gap 1 or 2 leaves only simple ±1, minus compatible since N=q mod 2.  
**Artifacts:** REVIEW.tsv row 13, TWO/RESULTS_INDEX.md L125, REPORT.md L203–220. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-014 | TWO-022 context**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent scope — Exact solves and corrections Initial tail screen incomplete and decoder sign bug corrected by TWO-021 and D(1)=J(0)/2. 153 geometries n=12…20, 148 full solves and 5 minor solves. 20 signed round trips. Review — TWO-021 corrections. J0=2(C0−C1) fixes sign. 148+5=17·9 geometries. wrongsign.log superseded by signeddecode.log. Singular attempts internal.  
**Artifacts:** REVIEW.tsv row 14, TWO/RESULTS_INDEX.md L131, REPORT.md L221–226. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-015 | TWO-023 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Signed minimum at all lengths n≥3 TWO-019–022 plus rational collisions and recurrence propagation. q_min=3n+1 at n=3,4, 3n+2 at 5,6, 3n+3 thereafter. Unresolved initial trials replaced by explicit pairs or periodicity argument at required lengths. Review — TWO-019–022 short exceptions. Subtract listed equations at n=6 gives h3=h4, h2=h5, h1=h6. Other rows similarly pair ends. q−n−p≥n−1 and gcd(p,q)=1 force contradiction. fill.log includes rational repairs. independent.py checks 27 tiny and 16 fill pairs by D, missing list empty. replay.log matches small.log including 98 full and 3 minor solves.  
**Artifacts:** REVIEW.tsv row 15, TWO/RESULTS_INDEX.md L137, REPORT.md L227–254. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-016 | TWO-024 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Universal lower bound with arbitrary real pilots TWO-002,020 and TWO-025–026. For n≥3 arbitrary real payloads in consecutive cells, no fixed arc on q<3n achieves injectivity. High kernel dimension ≥2n−floor(q/2). Review — TWO-020,025,026 arbitrary pilot. High equations cost floor(R/2) after DC. Kernel V=(P/G)U has dimension c by opposite reversal sign. Even q saves alternating evaluation when −1 first enters gcd. Residual dimension ≥ceil((n−g)/2) forces full odd-length palindrome family in fixed-ratio case. Outer pair radius j shifts inward by 2j from new endpoint into previous interval for R≥1. Residual support length 2n−m times S spans 2n−1 with no wrap. Central monomial and endpoint pair share no factor so G divides common residual. R=0 use endpoint monomial.  
**Artifacts:** REVIEW.tsv row 16, TWO/RESULTS_INDEX.md L143, REPORT.md L255–293. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-017 | TWO-041 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Stable minimax threshold TWO-020 density of low midpoint solves. Arbitrary positive noise on unbounded real data gives infinite worst-case error below 4n. Exact minimax Γη via extension of linear inverse. Review — TWO-002,020 unbounded midpoint. At e0 low map diagonal 2,1,… so singular set has empty interior. Low columns independent modulo constants by high zero. Scale to 2η minus slack before approximation, common report halves distance. Coordinate extensions preserve max norm. Below 2n free reflected endpoints can differ arbitrarily.  
**Artifacts:** REVIEW.tsv row 17, TWO/RESULTS_INDEX.md L245, REPORT.md L442–459. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-018 | TWO-042 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Contrast lower bound and stable point/ramp markers TWO-041 q=4n. C(n)−C(2n)=q(8V1−6V2+V4)/8. Γ≥15/4 for n≥2 pilot range≤1. Point row ≤15(k−k²/q), ramp inverse via jumps. Review — TWO-041 square inverse. 8−24+16 cancels mean square and 8−12+4 cancels C0. Contrast norm 15n/2 divided by ≤2n gives 15/4. Triangle Fourier sum has DC k² and total qk. Ramp second difference isolates one coefficient with doubled antipode.  
**Artifacts:** REVIEW.tsv row 18, TWO/RESULTS_INDEX.md L251, REPORT.md L460–471. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-019 | TWO-043 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Finite minimax gains TWO-042 point gain peak shifts to second cell at n=9, peak 43945/651. Exact n≤24 and paired midpoint perturbations. Review — TWO-042 finite transition. gain.log n=9 second row k=8 exceeds first by (87890−87885)/1302. n=1 lacks m=4. stability.log perturbations approximate row signs, no all-width peak extrapolation.  
**Artifacts:** REVIEW.tsv row 19, TWO/RESULTS_INDEX.md L257, REPORT.md L472–475. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-020 | TWO-044 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Binary pilots with constant gain DRX-000122 ONE-030 sine window plus TWO-045 rounding. At optimal stable length q=4n binary markers achieve uniform Θ(1) worst-case amplification. Review — ONE-030 plus TWO-045. Pilot coefficients halve sign amplitudes but opposite shifts double, Nyquist singleton cancels synthesis normalization. Hoeffding exponent n/K^1.5 grows as n^.1 while high cost n^.5/K decays as n^−.1 before logs. Point covers finite exceptions.  
**Artifacts:** REVIEW.tsv row 20, TWO/RESULTS_INDEX.md L263, REPORT.md L476–493. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-021 | TWO-045 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Sine small-interval estimate Independent biased signs, probabilities in [1/4,3/4]. Pr(|S_k−u|≤ρ)≤C(ρ+1/m)/√n for m=2n/gcd(k,2n). Expected truncated tail o(1). Review — TWO-044 independent signs. Characteristic modulus squared loses 4p(1−p)sin², doubled grid pairs by reflection. Integral 1−sin(2t)/(2t)≥1/2, grid loss ≤1/(4π). Triangle smoothing costs 1/(T√n), valid even m=2 via small frequencies. Sum order exceptions ≤τ(2n)/√n, each dyadic reciprocal shell costs O(1/√n).  
**Artifacts:** REVIEW.tsv row 21, TWO/RESULTS_INDEX.md L269, REPORT.md L494–507. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-022 | TWO-046 context**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Parent scope — Binary selection and tuning Exact small gains and numerical larger designs. At n=2048 measured Γ 293.18 versus 40.10. Tuned n=262144 round trip max error 2.74e−10. n=8 tuning worsens. Review — TWO-044 tuning changes bias law. 26497/970>1138/85 at 8. Clipping to .01 invalidates literal .25 assumption. Large synthetic error in tuned.log is single-input reconstruction.  
**Artifacts:** REVIEW.tsv row 22, TWO/RESULTS_INDEX.md L275, REPORT.md L508–515. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-023 | TWO-047 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Signed binary length at 13 TWO-033 extended. All 28009 survivors of 25163776 normalized patterns collide. q=40 minimum. Review — TWO-031–033 width 13. screen.cpp fixes first zero and strict reversal, giving 2^24+(2^24−2^12)/2=25163776. Palindromes collide by reversal. This resolves initial orbit-count concern since end-different complements duplicate. Full rank mod 1009 pivots lift rationally, nonsingular low map persists. checkwide.py and check13.log close 28009 survivors.  
**Artifacts:** REVIEW.tsv row 23, TWO/RESULTS_INDEX.md L281, REPORT.md L516–519. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-024 | TWO-048 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Bounded input threshold At centered radius R, q=2n with single pilot magnitude >(3n−2)R suffices by contraction. Fewer cells fail. Magnitude ≥nR necessary at this location. Review — TWO-002 centered box R>0. Each fixed column sees all n−1 neighbors once, giving 1+2(n−1)+n−1. Clip nonexpansive. Constant midpoint A/n makes column sums A hence left null vector of derivative. Opposite steps cancel even terms exactly. Equality at nR outside interior argument.  
**Artifacts:** REVIEW.tsv row 24, TWO/RESULTS_INDEX.md L287, REPORT.md L520–536. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-025 | FOUR-001 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Optimal cyclic signed distances DRX-000122, coding theory. For positive n,m kth minimum 3^floor((k−1)n/m) under SAMcalc signs. Optimal among fixed cyclic starts with arbitrary fixed signs. All minima match through n=m=8 and n≤6,m≤2n. Review — Fixed cyclic starts, ordered distances. Prefix leading weight W has tail capacity W−1 so unit forces opposing twos. Latest unit groups give disjoint h−1 stretches. For h≥3 redundant floor((h−1)m/n)≥ceil(m/n). At h=2 two bare successors force auxiliaries on both preceding sites, ruling out 12 by opposite tails and 01 by wrap parity. Sparse b=1 likewise one inconsistent wrap. Averaging t+1 slots gives >k−1 for sharpness.  
**Artifacts:** REVIEW.tsv row 25, FOUR/RESULTS_INDEX.md L1, REPORT.md L70–89. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-026 | FOUR-002 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Exact recovery threshold DRX-000122 FOUR-001 gives m>e+2f and 2T below distance at m−e−2f iff uniform unique recovery. Five adjacent tolerance tests. Review — FOUR-001 shared good reports. Two explanations share m−e−2f channels, integer midpoint works exactly through difference 2T. Erase largest then split disagreements. Zero shared channels gives no constraint.  
**Artifacts:** REVIEW.tsv row 26, FOUR/RESULTS_INDEX.md L7, REPORT.md L90–97. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-027 | FOUR-003 context**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent scope — Overlap correction DRX-000122 early disjointness sketch fails at n=5,h=3, starts 2,3. Superseded by FOUR-001 grouping by shared unit. No engine control declared. Review — FOUR-003 failed disjointness. Starts 2 and 3 cover common 3,4 at h=3. Witness (−2,−2,0,0,−1) shares unit at 4 with readings 1,3. FOUR-001 groups before counting.  
**Artifacts:** REVIEW.tsv row 27, FOUR/RESULTS_INDEX.md L13, REPORT.md L98–105. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-028 | FOUR-004 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Sign classification DRX-000122 FOUR-001, 1≤m≤n. Balanced starts, eligible column constancy, pair product −1 and ordered triple product +1 iff all worst-case ranks optimal. Review — FOUR-001 critical full blocks. Spill can cancel iff next signed 2 opposes unit. Last position always eligible. Independent choices in two-cycle force columns constant and antisymmetric. Triple with anchor fixes gauge, one wrap gives negative product. Single full block vacuous.  
**Artifacts:** REVIEW.tsv row 28, FOUR/RESULTS_INDEX.md L19, REPORT.md L106–122. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-029 | FOUR-005 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Optimal sign frequency DRX-000122 FOUR-004, fixed balanced starts, F full blocks of length H, S short-to-full transitions. Fair signs succeed with probability 2^((F−1)(1−FH)) ((1+2^(F−1))/2)^S. Review — FOUR-004 independent fair signs. Fix own-row digit signs. Each exclusion frees F−1 bits independently so binomial generating factor follows. At 5,3 F=2 H=2 S=1 gives 3/16.  
**Artifacts:** REVIEW.tsv row 29, FOUR/RESULTS_INDEX.md L25, REPORT.md L123–130. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-030 | FOUR-006 context**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Parent scope — Spill correction Initial blanket exclusion fails at n=5,m=3. Replaced by FOUR-004 eligibility equality. No engine control declared. Review — FOUR-004 spill repair. Prior blanket exclusion would double 1/8 instead of multiplying by 3/2. signs.log 768/4096 matches eligibility.  
**Artifacts:** REVIEW.tsv row 30, FOUR/RESULTS_INDEX.md L31, REPORT.md L131–134. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-031 | FOUR-007 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Redundant sign classification DRX-000122 FOUR-001 grouping and FOUR-004 balance. m>n requires shortest signed cycle ≥q=floor(m/n) (007a) plus two adjacent-pair screen (007b) when 2(m mod n)≥n. Together sufficient with balance. Review — FOUR-001 and 004 balance, redundant. At h=1 next unit dominates all later units, hence reinforcement counts are edge costs. Ordered signed paths close once. Only deficit at h=2 needs two bare successors, remaining support must start another exceptional window or lie in those pairs. Pair screen exhaustive.  
**Artifacts:** REVIEW.tsv row 31, FOUR/RESULTS_INDEX.md L37, REPORT.md L135–143. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-032 | FOUR-008 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Largest rank insufficient DRX-000122 FOUR-007. n=4,m=6 cycle test passes but (0,1,0,1) has only two distances ≥9. Independent enumeration and sampled signs match the full classification. Review — FOUR-007 counterexample. Rows evaluate ±9±1 or ±27±3 giving 8,8,30,8,8,24. independent.py exhaustive signed subsets gives minimum cycle cost 1.  
**Artifacts:** REVIEW.tsv row 32, FOUR/RESULTS_INDEX.md L43, REPORT.md L144–149. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-033 | FOUR-009 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Direct monotone decoder DRX-000122 FOUR-002 no faults or erasures. 2T<3^(n−ceil(n/m)), X_next+B R=(N−1)v. Merge monotone inverse maps in O(d log d + n + m) arithmetic operations, d=min(n,m). Review — FOUR-002 no faults. 2BT≤B(P−1)=N−B ensures rounding. Floor nesting carries inner radix multiplier. Monotone pullback crosses each cut once per level. Closure requires 0≤(N+1)x+c<N so candidate unique, final forward pass rejects clamped artifacts.  
**Artifacts:** REVIEW.tsv row 33, FOUR/RESULTS_INDEX.md L49, REPORT.md L150–165. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-034 | FOUR-010 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Direct checks DRX-000122 FOUR-009, 9846 generated recoveries and 300 native comparisons per variant. Single n=1024 decode timings 0.157 and 0.00489 s. Review — FOUR-009 verification variants. 6 sum n3^n for n=1…5 equals 9846. B X−(N+1)v=B t−v validates linear pass. direct.log final .00489 excludes input creation, comparison with direct_native.log concerns verification.  
**Artifacts:** REVIEW.tsv row 34, FOUR/RESULTS_INDEX.md L55, REPORT.md L166–169. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-035 | FOUR-011 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — At most two compatible words DRX-000122 FOUR-009, surviving starts with one band per start of span <3^(n−g) for g trits to next start. Two ordered pieces preserve cyclic order, closure reverses it. Review — Surviving grouped starts, one narrow band each. Ordinary candidate numerator span B(P−1)+N−1+B−1=2N−2. Center separation ≥N−B+1 excludes shared x. Image separation follows from N+1>2M. Two disjoint increasing pieces can only rotate triple order, impossible under negation.  
**Artifacts:** REVIEW.tsv row 35, FOUR/RESULTS_INDEX.md L61, REPORT.md L21–33. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-036 | FOUR-012 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Exact ambiguity parity DRX-000122 FOUR-011. Every retained band has full span P−1. Some ambiguous data iff at least two active groups can choose odd negative parity per sign table. Review — FOUR-011 full local widths. Nonzero v gives ordinary w unit only with maximal z, hence u=(2L−1)w. Auxiliary needs unit u and opposite tail, excluding joint case L=1. Multiplying transition signs forces odd parity by wrap. One active group has zero tail.  
**Artifacts:** REVIEW.tsv row 36, FOUR/RESULTS_INDEX.md L67, REPORT.md L34–49. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-037 | FOUR-013 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Erased list decoder DRX-000122 FOUR-011. Affine inverse composition lists all solutions for nonempty observations. Narrow cost O(n+m+d log²(d+1)) arithmetic operations, wide lists may be exponential. Review — FOUR-011 nonempty reports. Pullback scales endpoints by R and subtracts c. Closure denominator N+1 divides offset by concatenation. Disjoint interval sweep gives additive pieces per merge and sorting gives second logarithm. Wide intervals lose disjointness.  
**Artifacts:** REVIEW.tsv row 37, FOUR/RESULTS_INDEX.md L73, REPORT.md L50–55. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-038 | FOUR-014 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Sparse checks and corrections DRX-000122 FOUR-011–013. 4800 list checks including 240 count checks, 677 mask checks. Failed inverse rotation then overlap handling superseded by sparse.py. THREE supplied width-four difference. Review — FOUR-011–013 regression. Balanced residue required because shifted X=B t−u. Prefix maxima keep nested wide intervals. sparse_scale.log example −40=---- and 6=0+−0 in balanced trits, difference (−1,−2,0,−1). Mask totals 1+7+31+127+511=677.  
**Artifacts:** REVIEW.tsv row 38, FOUR/RESULTS_INDEX.md L79, REPORT.md L56–61. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-039 | FOUR-015 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Parity pair count DRX-000122 FOUR-012, maximal widths. Z=∏(B+p+r)−∏(B+p−r)−2NΣr/B. Difference multiplicity omission corrected. 677 masks. Review — FOUR-012 ordered pairs. Unit difference has B−1 realizations, maximal only one. Positive ordinary C−1, negative C(L−1). Product subtraction doubles odd parity terms for initial sign, singleton term 2Nr/B removed. weighted.log corrects unweighted difference count.  
**Artifacts:** REVIEW.tsv row 39, FOUR/RESULTS_INDEX.md L85, REPORT.md L170–185. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-040 | FOUR-016 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Extremal gap placement DRX-000122 FOUR-015. Ordinary d sensors, maximal local spans. Balanced minimizes Z at 2,3 and maximizes at ≥5. Four-sensor maximum switches at n=8. Review — FOUR-015 ordinary maximal spans. At fixed AB reciprocal sum linear in A+B. At d=4 remaining factors (5/3)(17/9)>3 but (5/3)^2<3. Concentrate to two then balance for minimum. For maximum (17/9)^3>6 guarantees normalized balanced increase after n=8. Direct n=8 difference 17^4−5^3·485−6·6561·(1+1/243−4/9)=864.  
**Artifacts:** REVIEW.tsv row 40, FOUR/RESULTS_INDEX.md L91, REPORT.md L186–205. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-041 | FOUR-025 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Four-start layout from one probability DRX-000122 FOUR-017,019. Known n, exact risk, d=4. Rank interleavings plus ternary valuation trees separate all 25 and 7925 classes. Real coefficient route partial. Finite no-collision counts also for d=5,6. Review — FOUR-017,019 fixed n,d=4 oriented rotation classes. Rank increments encode strict lengths by one mandatory 3. four_tree.py splits nonnegative exponents by equality to zero or by weak versus strict order. Monomial division safe on positive grid. independent.py counts 25 common comparisons including alternating stabilizer. universal4.log covers unequal. Real mixed signs alone inconclusive.  
**Artifacts:** REVIEW.tsv row 41, FOUR/RESULTS_INDEX.md L145, REPORT.md L327–342. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-042 | FOUR-026 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Five-start order from given lengths DRX-000122 FOUR-025. Known gap multiset, d=5. All 605 cyclic-order comparisons terminate, maximum depth 18. Review — FOUR-025 with known five lengths. Prime five makes every nonconstant orbit size five. Summing choose(orders,2) across positive multiplicities gives 605 independently. five.log applies same unique valuation test, cyclic reversal retained.  
**Artifacts:** REVIEW.tsv row 42, FOUR/RESULTS_INDEX.md L151, REPORT.md L343–346. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-043 | FOUR-027 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Five sensors from one probability DRX-000122 FOUR-026 extended to unknown gap lengths. 1113227 incomparable interleavings, 171714 to second stage, two exact retries. All separate under FOUR-017. Review — FOUR-026 arbitrary gaps at known n,d=5. independent.py computes 7168 crossing multiplicity pairs and 1113227 order comparisons. Mod 3^8 success requires constant valuation below 8. exact5.cpp lines 20–69 keeps censored supports in minima, returns false on censored-only constant. filter5.log to exact5.log leaves two, final5.log closes both. Depends on FOUR-019 polynomial.  
**Artifacts:** REVIEW.tsv row 43, FOUR/RESULTS_INDEX.md L157, REPORT.md L347–358. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-044 | FOUR-028 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Gap multiset from pair count DRX-000122 FOUR-016 and 025. At fixed n the maximal local pair count distinguishes all gap multisets d=2…6. Review — FOUR-016 symmetric Z fixed n,d. Expanding +6N/B adds only to subsets missing one. count_tree.py coefficient uses 3^sum(k) because actual B starts at 3. independent.log confirms crossing counts 40,568,7168,86048. d=2 sum and product fix unordered roots. No orientation.  
**Artifacts:** REVIEW.tsv row 44, FOUR/RESULTS_INDEX.md L163, REPORT.md L359–366. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-045 | FOUR-037 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Unknown mask and count from one integer DRX-000122 FOUR-036. Binary weighted match statistic T=a_m M+a_(m+1)(2^n−1−M), a_j=3·5^(j−1)(9^(n−j)−3^(n−j)). Sharp spacing 18·5^(n−2). 87376 cells verified. Review — FOUR-036 labeled matches, n≥2. Inactive derivative removes one free factor leaving 3·5^m(9^(h−1)−3^(h−1)). Proper mask mean strictly inside interval. At n=2 values 54,18,36,0 yield spacing 18 including endpoints. match.log cell sum Σ4^n=87376.  
**Artifacts:** REVIEW.tsv row 45, FOUR/RESULTS_INDEX.md L217, REPORT.md L456–485. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-046 | FOUR-038 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Conditional sampling DRX-000122 FOUR-036. Uniform distinct pairs report success and the match word on success. Θ(log n) accepted trials for proper masks, Θ((9/5)^n log n) raw trials. Exact minimax with one missing site. Review — FOUR-036 uniform distinct proposals, flag plus accepted match bits. Margin 2/15 gives exponent 8/225. Single missing posterior uniform since all never-matching candidates have equal likelihood. Integral of (1−p+pt)^(n−1) yields exact success, crossover np constant. Arrival times depend only on count. Full mask requires raw cutoff.  
**Artifacts:** REVIEW.tsv row 46, FOUR/RESULTS_INDEX.md L223, REPORT.md L486–497. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-047 | FOUR-039 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Noise-optimal pooled tests DRX-000122 FOUR-001 and 036. Arbitrary fixed signs. E*=A−1−max(T_i−q_i). Mechanical rotations optimize fixed pool cardinality. Exact empty-test cost ceil(n/b) for reliable pools of maximum size b. Review — FOUR-001,036 arbitrary signs and integer difference errors. Selected margin A−T, unselected A−1−T. For fixed weight ternary prefix advantage ≥2 dominates final bit. Rotate after minimum discrepancy to dominate ceilings. Consecutive shifts cover max gap. Full pool E=1 versus n−1 zero, so use largest feasible cardinality.  
**Artifacts:** REVIEW.tsv row 47, FOUR/RESULTS_INDEX.md L229, REPORT.md L498–518. control_outcome none returned for this review.  
**Priority:** high

**R-THREE-048 | FOUR-040 checked**  
**Status:** Unconditional  
**Summary & key equation(s):** Parent scope — Optimal independent proposal distribution DRX-000122 FOUR-038,039. Any fixed i.i.d. word-pair distribution with success and accepted match word costs at least (1−o(1))n ln n proposals for uniform 2/3 recovery. Uniform singletons attain leading constant 1. Deterministic exact cost n. Review — FOUR-038,039 arbitrary fixed iid proposals, no adaptive law. Grant inputs. Successful nonsingleton mass weighted by size² ≤4δ² in expectation. Discarding high exposure costs ≤nδ^1.5/η. Normalized variance terms O(n^(−ε/2)log²n+n^(−1+2η)log²n). Unexposed inactive flip preserves failures and successes and increases prior. Uniform singleton mismatches label successes, coupon bound attains constant. Deterministic lower bound binary tree.  
**Artifacts:** REVIEW.tsv row 48, FOUR/RESULTS_INDEX.md L235, REPORT.md L519–540. control_outcome none returned for this review.  
**Priority:** high

