# THREE review findings

Source root GEN7/Run_115/duck_run_20261227T235708Z/peers 

Parent status is retained below. Review states are in REVIEW.tsv. No control_outcome returned except the explicit F115-08 control. Source artifact lists in column three are relative to the named peer. Local logs use the same peer directory under THREE.

**R-THREE-001 | ONE-20 · General coefficient law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. At 2b visits conditional on one random b-child row with fixed e₁…e_{b−1}, relative to a row matching those and mean e_b, a specified equality partition of l blocks changes by Var(e_b)(−1)^(l−1)b[(l−1)!−bH], H the factorial-weighted balanced split sum. B1 Distinct labels by signed cycle expansion. At weighted degree 2b only e_b² survives centering, one cycle supplies b and two b-weight cycles supply −b² after common sign. patterns.log (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 1, ONE/RESULTS_INDEX.md line 583, full paths in column three.  
**Priority:** high

**R-THREE-002 | ONE-21 · Neutral pattern families**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For 2b draws from a random b-child row with fixed lower elementary symmetric coefficients vs a row matching these and the mean product, at positive product variance no neutral pattern exists for prime power b. Every b=4k+2≥6 admits one by pairing b−1 with one of k singleton parts. B1 For n=l−1 each Legendre floor in n!/((u−1)!(n−u)!) costs ≤1 since arguments sum to n−1. Thus b=p^a leaves a p factor. For 4k+2 take n=2k+1 so n(n−1)=bk. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 2, ONE/RESULTS_INDEX.md line 589, full paths in column three.  
**Priority:** high

**R-THREE-003 | ONE-22 · Arity census**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For b=2…10 exactly 6 neutral partitions at b=6, 48 at b=10, zero otherwise. Signed coefficients sum to zero. Local check, no control_outcome returned. B1 weights.log replay pinned first block avoids doubling even equal halves. Zero mass also follows by summing all outcomes before centering. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 3, ONE/RESULTS_INDEX.md line 1051, full paths in column three.  
**Priority:** medium

**R-THREE-004 | ONE-23 · Complete neutral-pattern classification**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For 2b draws from a random b-child row with fixed lower elementary symmetric coefficients vs a row matching these and the mean product, with Var(e_b)>0, a neutral sorted pattern exists iff b≥2 has at least two distinct prime divisors. CRT gives 2≤n≤(b+1)/2 with k=n(n−1)/b integral and k balanced splits. Completes ONE-21. Existence comparison through 1000 finds 806 such arities, explicit split checks through 25. B1 CRT nontrivial idempotent paired with 1−n gives small representative. k<n lets n−k parts absorb b+1−k≥2(n−k), forcing exactly k complements of b−1. neutral.log (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 4, ONE/RESULTS_INDEX.md line 139, full paths in column three.  
**Priority:** highest

**R-THREE-005 | ONE-24 · Passive storage forecast**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc, iid equiprobable integer jump triples on 3^a sites from a fixed origin. Exact cyclic difference law of independent outputs vanishes at primitive level roots precisely for coverage, otherwise its valuation is −2S in π units. Hence it determines every continuation scale via THREE-01,05. B1 Conjugation preserves uniformizer order. After common shift, divided exponents mod 3 give first nonzero order 1 or 2 times 3^h, below 2q unless covered. Hidden extra pair (1,2p) in (A,D) raises next S by 2(q−p), making flag equality impossible. forecast.log (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 5, ONE/RESULTS_INDEX.md line 145, full paths in column three.  
**Priority:** highest

**R-THREE-006 | ONE-25 · Collision floor**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. On 3^a sites with independent uniform jump triples, q=3^j, S=2q times the active row count minus the split weight sum, prefix collision gap G≥(2/3)3^(−S/q) at uncovered levels by norm and AM-GM, zero otherwise. At nine sites equal S=12 gives 2/243 vs 20/243. B1 Primitive conjugate product times 3^(2S) is integral since only denominator prime is 3 and norm π=3. AM-GM on 2q roots then divide by 3q. Flat unit orbit yields equality. passive.log (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 6, ONE/RESULTS_INDEX.md line 595, full paths in column three.  
**Priority:** high

**R-THREE-007 | ONE-26 · Modular translation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition on N=3^a sites, exact cyclic difference law of iid uniform-triple walk outputs. Ternary coefficient translation recovers S=(2qs−t)/2 after common denominator extraction. O(N log N) modular work. Seed 115, 480 matches through 729 sites, energy bounds passed. Improved by ONE-29. B1 After cyclotomic reduction degree <2q ensures distinct valuation residues. Remove common 3-power first or zero mod 3 is ambiguous. Three recursive blocks give N log N. passive.log (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 7, ONE/RESULTS_INDEX.md line 601, full paths in column three.  
**Priority:** high

**R-THREE-008 | ONE-27 · All-order coincidence twins**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Nine-site histories U,V in report have identical nested coincidence laws at every order yet need 4 vs 3 trits after V is added. All shorter probes tie. Energy-profile collisions also found at 27 sites. Local checks, no control_outcome returned. B1 Each parent has same child multiset. Direct lag dot products 4+2+1 vs 4+4+2+1+1. Adding V yields S=16 vs 14 and ceiling((S+3)/6)=4 vs 3. collide.log (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 8, ONE/RESULTS_INDEX.md line 607, full paths in column three.  
**Priority:** high

**R-THREE-009 | ONE-28 · Future queries replayed**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc, iid equiprobable integer triple walks on 3^a sites with exact difference observations, seed 11524. Passive extraction plus flag recurrence matched 9,000 future queries for 300 histories on 3…729 sites. B1 forecast.log seed replay including empty extensions checks flag propagation against original walk_scale, 6×50×30. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 9, ONE/RESULTS_INDEX.md line 613, full paths in column three.  
**Priority:** high

**R-THREE-010 | ONE-29 · First nonzero translated term**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, nonzero mod-three coefficient vectors of power-of-three length N. Keeping the first nonzero block before translation gives O(N) modular work excluding common-power and input costs. All nonzero vectors length 3 and 9 checked plus 350 walks through 2187 sites. B1 Frobenius gives block map triangular with unit diagonal. First surviving block determines order because translation preserves degree <q. N+N/3+…≤1.5N. linear.log (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 10, ONE/RESULTS_INDEX.md line 619, full paths in column three.  
**Priority:** high

**R-THREE-011 | ONE-59 · Native information deficit**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform prior on five-bin histograms at radix two. SLC GEN5_RELATIVE_ENTROPY returned exact 0 at total 27, about 5.47030851·10^−9 nats at 31 and 2.1312·10^−795 at 10^100. Equal likelihood ratios grouped. B2 Grouped KL exact by factoring common log ratio. tiny2.log reads rational endpoints and checks Hessian bounds, including zero at equal weights. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 11, ONE/RESULTS_INDEX.md line 763, full paths in column three.  
**Priority:** high

**R-THREE-012 | ONE-60 · Trit savings and counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc 3.0.0 at 25 digits, limit 4096, ONE-59 huge total. Direct logs used 2048 trits, log1p 1024, bounds 64 each. At 31 bounds miss the requested width. Local observations, no control_outcome returned. B2 tiny2.log repeats all three paths. Taylor second derivative 1/(1+t) bounded by reciprocal endpoints, explaining loss at EDGE. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 12, ONE/RESULTS_INDEX.md line 175, full paths in column three.  
**Priority:** highest

**R-THREE-013 | ONE-61 · Import and truncated returns**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Instrument handling. Wrong Fraction import stopped generation. Native display footer and 12000-character clipping interrupted JSON parsing. Full raw ONE_CODE_HUGE used in tiny.py. Local failures, no control_outcome returned. B2 missing.log repeats Q import failure. tiny2.log uses fractions and complete input. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 13, ONE/RESULTS_INDEX.md line 1069, full paths in column three.  
**Priority:** medium

**R-THREE-014 | ONE-61A · Parsing the short return**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Instrument handling. Direct JSON loading of the first displayed entropy result stopped on trailing text. Parsing the first object alone handles the short results. No control_outcome returned. B2 Raw decoding stops before footer as in tiny.py. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 14, ONE/RESULTS_INDEX.md line 1171, full paths in column three.  
**Priority:** low

**R-THREE-015 | ONE-61B · Recovering the complete long return**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Instrument handling. Both views of ONE_CODE_HUGE clipped at character 12000. The saved raw return supplies the full bounds. This is a local parser observation. No control_outcome returned. B2 HUGE.return read successfully in tiny2.log. Truncated displays cannot supply both endpoints. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 15, ONE/RESULTS_INDEX.md line 1123, full paths in column three.  
**Priority:** medium

**R-THREE-016 | ONE-62 · Uniformity converses**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ONE-56 full support. For m prime with R prime power, or m=3 at any integer radix ≥2, equal fibers iff T≡−1,…,−(m−1) mod R. Narrows ONE-58 by divisibility and circle intersection. B2 Prime divisor of repunit either m or order m forces ≥m, so one consecutive factor absorbs prime power. Three distinct unit points mapped affinely to circle force constant or rotation, giving the two residues. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 16, ONE/RESULTS_INDEX.md line 769, full paths in column three.  
**Priority:** high

**R-THREE-017 | ONE-63 · No uniform total at 13 bin counts**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Base 3, m=3s for s∈{2,3,4,5,6,9,12,15,18,27,40,81,243}. Projection mod 13, removal of guaranteed negative roots and exact finite difference certificates exclude uniform fibers for every integer T≥0. B2 certify.log reproduces all certificates. Backward recurrence kills 3s−1 negative indices. Divide before reducing since binomial may vanish mod l. Remaining degree <l makes residue census exhaustive. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 17, ONE/RESULTS_INDEX.md line 775, full paths in column three.  
**Priority:** high

**R-THREE-018 | ONE-64 · Sign test limitation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. Nonnegative forward differences found witnesses on every progression for s=2,3 but missed r=0 at 4 and all progressions at 6. Local checks, no control_outcome returned. ONE-63 resolves these cases, general s open. B2 signs.log and certify.log distinguish failure of fixed signs from common roots. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 18, ONE/RESULTS_INDEX.md line 1075, full paths in column three.  
**Priority:** medium

**R-THREE-019 | ONE-65 · Sharp opposite-reading mass limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Base B≥2, odd m≥3 coprime to B−1. Opposite cyclic residues and known total distinguish all nonnegative histograms through B²+B, with collision at B²+B+1. Differences equal Lz for integral zero-sum z, L=(B²+1)I−B(S+S⁻¹). B2 Two inverse recurrences imply z mod 1 has period two and common fraction killed by m and B−1. Positive cut gives (B−1)^2 A+2B. At B=A=2 equality needs both two-unit runs and singleton gaps hence m=6 excluded. A=1 distance two attains threshold. opposite.log (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 19, ONE/RESULTS_INDEX.md line 781, full paths in column three.  
**Priority:** high

**R-THREE-020 | ONE-66 · Sharp height limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. ONE-65 with m≥7. All bin values through B²−B distinguishable at arbitrary known total. Opposite two-site plateaus give a collision at B²−B+1. B2 Maximum plateau boundary forces (B−1)^2+B. Two opposite length-two plateaus separated by zeros attain it since zero sites see at most B. opposite.log (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 20, ONE/RESULTS_INDEX.md line 787, full paths in column three.  
**Priority:** high

**R-THREE-021 | ONE-104 · Exact half-unit grid optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition with C++ table. For Q=81, 13 sign rows, two arbitrary errors, shared gain ≥1 and offset, good errors ≤1/64, full four-symbol message recovery with adjustments in [0,1] requires and admits minimum integer denominator two. 11,029,041 cells checked. B3 Integer grid lacks directions even before faults. Eliminating T≥P−1/64 between two residuals gives (64P−1)|qv−Pu|≤8Pq, excluded by exhaustive verify.cpp. half.log freshly built both programs. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 21, ONE/RESULTS_INDEX.md line 211, full paths in column three.  
**Priority:** highest

**R-THREE-022 | ONE-105 · Blocked discrete traversals**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, combinatorial enumeration. Q=81, e=1/81, tested strictly subunit half-grid searches blocked at layers 69–78. Third-grid passed. Extended half-grid passed 1/64, blocked at three larger errors. No control_outcome returned locally. B3 Blocked greedy choices leave other traversals undecided. ONE-104 adds d=2. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 22, ONE/RESULTS_INDEX.md line 1111, full paths in column three.  
**Priority:** medium

**R-THREE-023 | ONE-105A · The added whole-unit choice**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, finite greedy table at Q=81 with denominator two. Whole-unit moves resolve tolerance 1/64 but the same traversal stops at layers 75,59,35 for 1/54,1/42,1/32. Optimal tolerance is open. No control_outcome returned. B3 At 1/81 the successful 1/64 budget argument need not persist because the denominator of noise is smaller. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 23, ONE/RESULTS_INDEX.md line 1141, full paths in column three.  
**Priority:** medium

**R-THREE-024 | ONE-106 · Exact unlabeled tree reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, invariant moments. For any finite tree regular by level with N leaves, exact nested equality laws on N independent samples recover arbitrary nonnegative probability weights up to sibling permutations. B3 Generic linear projection separates finitely many child feature vectors. Newton inversion recovers unordered children, and expanding mixed powers into compatible equality patterns costs ≤bn observations. Zero children allowed. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 24, ONE/RESULTS_INDEX.md line 43, full paths in column three.  
**Priority:** highest

**R-THREE-025 | ONE-107 · One final product**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, invariant moments. For ONE-106, agreement below N leaves a single missing feature F, the product of leaf probabilities. Every order-N event changes by a universal coefficient times ΔF. B3 Only k=b with all factors degree n reaches bn. Child products then appear as power sum b whose sole free Newton term is signed b times root product. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 25, ONE/RESULTS_INDEX.md line 355, full paths in column three.  
**Priority:** high

**R-THREE-026 | ONE-108 · Sharp half-click witness**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, harmonic construction. On ONE-106 residue trees x_j=(1+ρ cos(θ+2πj/N))/N, 0<ρ≤1, angles 0 and π/N agree below N and differ in F by 4(ρ/(2N))^N in magnitude. B3 Any translation invariant pattern kills frequencies not divisible by N. At N only all plus or all minus attain that frequency and product changes sign across half-click. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 26, ONE/RESULTS_INDEX.md line 361, full paths in column three.  
**Priority:** high

**R-THREE-027 | ONE-109 · Universal Chebyshev extremum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, complex analysis. For two N-leaf probability vectors with identical power sums through N−1, |ΔF|≤4/(2N)^N. Hence ONE-108 at ρ=1 simultaneously maximizes each absolute event difference for matching lower nested laws. B3 P,Q differ by constant so derivative extrema bracket both levels including multiplicities. Averaged factor logs map upper half-plane into strip. |H|≥c since equality forces real intermediate level. Thus G has nonnegative imaginary part and cut integral ≤0 for x>0, yielding 2c≤1/N. Equality kills density giving Chebyshev recurrence. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 27, ONE/RESULTS_INDEX.md line 37, full paths in column three.  
**Priority:** highest

**R-THREE-028 | ONE-110 · Rigidity of hidden hierarchies**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, invariant moments. For probability trees regular by level on N leaves, if nested equality laws on iid draws first differ at N then all subtrees of a fixed size agree below that size and each whole tree is forced by its own leaf multiset. Extremal pair unique up to symmetries and exchange. B3 L distinct lower projections bound largest multiplicity by b−L+1. Mixed cost (L−1)(n−1)+(b−L+1)n<bn for L>1. Vandermonde then separates groups contradicting first difference. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 28, ONE/RESULTS_INDEX.md line 367, full paths in column three.  
**Priority:** high

**R-THREE-029 | ONE-111 · Local divisibility and sign**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. For prime-power branching by level an N-pattern coefficient is nonzero exactly when all subtree counts are multiples of subtree sizes. For ternary trees sign is parity of nodes with three distinct child quotient residues. B3 Subtree rotations force divisibility. Each further balanced group split adds b while factorial valuation loss ≤a−1 by row 2, so single cycle survives. Ternary distinct residues give 3ω+3ω²=−3. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 29, ONE/RESULTS_INDEX.md line 373, full paths in column three.  
**Priority:** high

**R-THREE-030 | ONE-112 · Nine-leaf census**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. At the ninth order 175 nested count shapes split into 22 positive, 21 negative and 132 neutral. Maximal variation 2753/22674816. Both cosine inputs checked with 96-trit intervals. B3 coincide.log and hierarchy.log. Pad empties before local phase sum then divide empty permutations. 22+21+132=175 and TV uses half absolute mass. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 30, ONE/RESULTS_INDEX.md line 379, full paths in column three.  
**Priority:** high

**R-THREE-031 | ONE-113 · Absolute pattern generating recurrence**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Complete ternary trees, n=3^h, maximal first-order-n variation 2K_n/(2n)^n via residue cubes and a mixed product. Exact through 2187 leaves. B4 Equal residues retain all six permutations, mixed keep magnitude three yielding coefficient 3 after ordering. hierarchy.log agrees at nine. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 31, ONE/RESULTS_INDEX.md line 385, full paths in column three.  
**Priority:** high

**R-THREE-032 | ONE-114 · Certified asymptotic visibility**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Maximal variation for matching laws below n=3^h is asymptotic to 2√(2πn) times β^n, β≈0.27145075431961 enclosed to 70 decimals. Separate batches have at most additive variation. B4 R=(2/e)^n bounds k≥2 by sum (2/k)^(kn)<2. Cube lower bound and λ3>e/2 force n times root error to zero, sufficient before Stirling. longrate.log (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 32, ONE/RESULTS_INDEX.md line 391, full paths in column three.  
**Priority:** high

**R-THREE-033 | ONE-115 · Quadratic half-click sample law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistical inference. For the two cosine hypotheses on n=3^h leaves amplitude 0<ρ≤1, exact nested equality information across m iid draws allows error ≤1/3 at sharp order m=Θ(n²/ρ²). Independent fresh pilot batches prune ambiguities. B4 Lower via tensorized square-root distance O(mρ²/n²). Upper also follows from rows 36–38 by endpoint separation and Markov. Independent pilot batches cost geometric sum with polynomial depth factor. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 33, ONE/RESULTS_INDEX.md line 19, full paths in column three.  
**Priority:** highest

**R-THREE-034 | ONE-116 · Sorting and pilot simulations**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM cosine inputs with Python point simulation. Stratified ρ=1 tests n through 2187. Pilot C=64 gave 48 right, 51 wrong, one missing branch at n=2187. Sorted single batch C=64 gave 198/200 right. Population tests through 6561. No control_outcome returned locally. B4 pilot.log and largepilot.log replicate stratification, which fixes bottom occupancy and omits collection cost. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 34, ONE/RESULTS_INDEX.md line 955, full paths in column three.  
**Priority:** high

**R-THREE-035 | ONE-116A · Finite pilot failures and sorted decisions**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM cosine inputs with independent conditional binomial draws, ρ=1, n=2187. At C=64 the exploratory pilot classified 48/100 with one missing branch. The sorted rule at its own budget gave 198/200. No control_outcome returned. B4 largepilot.log. 48+51 leaves one absent, must keep distinct from wrong sign. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 35, ONE/RESULTS_INDEX.md line 1147, full paths in column three.  
**Priority:** medium

**R-THREE-036 | ONE-117 · Signed probability flux**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, estimation. For s bottom draws, U=ρ√s≥8, regularized folded angle laws have 1+O(1/U) Lipschitz bound against unit Lipschitz tests. Unregularized also at ρ=1. B4 Differentiating multinomial replaces one draw. Sign of p′ agrees with tangent projection so absolute leading flux equals 3 Im μ′/μ=1. Bad segment costs O(U) times O(U^-2) by radial cutoff. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 36, ONE/RESULTS_INDEX.md line 397, full paths in column three.  
**Priority:** high

**R-THREE-037 | ONE-118 · Endpoint bias bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, estimation. For ONE-117 independent bottom rows, sorted a−b+c rule r layers up has bias O(3^(r/2)/U) uniformly and variance O(3^r/U²). B4 Separate coordinate Lipschitz and three slopes 1/3 propagate same bound. Efron-Stein sums bottom risks, equal pair endpoint adds ≤sqrt(2V), geometric sum controls bias. (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 37, ONE/RESULTS_INDEX.md line 403, full paths in column three.  
**Priority:** high

**R-THREE-038 | ONE-119 · Sharp folded phase risk**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, estimation. For cosine family, n=3^h leaves, 0<ρ≤1, m iid observations with all nested coincidences retained, minimax squared folded phase risk Θ(min(1,n²/(mρ²))). B4 With M=n/3 and s proportional to m/M, M/(sρ²) gives rate. Empty bins exponentially unlikely in useful regime. Separation t/n costs bounded product Hellinger distance for t small multiple of n/(ρ√m). (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 38, ONE/RESULTS_INDEX.md line 409, full paths in column three.  
**Priority:** high

**R-THREE-039 | ONE-120 · Integer sign classifier**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. At amplitude one integer quadratic ring ray products implement unregularized sorted half-click classifier. All 125 small input permutation tests and fourteen stratified simulations through 6561 leaves passed. No control_outcome returned for these local checks. B4 Cube absorbs rotations, absolute imaginary absorbs reflection. Sorted product conjugates middle ray so angle stays between extremes. Zero needs explicit unit. rays.log (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 39, ONE/RESULTS_INDEX.md line 55, full paths in column three.  
**Priority:** highest

**R-THREE-040 | ONE-121 · Two scalar decisions and a live product**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM and SLC. Two supplied count triples of triples give real products 203700418041960 and −3304366950 before final reduction, verified by exact interval entries. B4 raylive2.log. Multiply first components minus three times second products, yielding 203700418041960 and −3304366950. raypuck.log (local logs under ONE/)  
**Artifacts:** REVIEW.tsv row 40, ONE/RESULTS_INDEX.md line 415, full paths in column three.  
**Priority:** high

**R-THREE-041 | TWO-21 · Sharp probability-valued decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-07 rotations, three normalized nonnegative histograms on possible bins, common law within known ε per bin. Output in the simplex with sup error ≤2ε, optimal by TWO-14. Exact rational dual checks on 360 programs plus analytic small cases. Resolves TWO-20 for normalized inputs. B5 Coordinate diameter ≤4ε gives nonempty safe intervals. Sum dual budgets using Σ residual/9=0 by normalization. certificate.log checks rational subset inequalities incl six-site groups. ε=0 separate exact inverse. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 41, TWO/RESULTS_INDEX.md line 235, full paths in column three.  
**Priority:** high

**R-THREE-042 | TWO-22 · Normalized reconstruction samples**  
**Status:** Unconditional  
**Summary & key equation(s):** Two seeded examples at 10,000 draws per view, assumed ε=1/50 covering empirical deviations. Sup errors 149/6225 and 1/25 with minimum zero and sum one. B5 probability.log exact shifted feasible interval filling. Conditional on empirical error, not a coverage estimate. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 42, TWO/RESULTS_INDEX.md line 241, full paths in column three.  
**Priority:** high

**R-THREE-043 | TWO-23 · Failed independent group budget**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned (local auxiliary calculations). On the six-site upper-left cross, independent signed changes with bin increases in [0,2] attain summed coordinate increase 13 exceeding 12. The residual term in TWO-21 corrects the budget across normalized groups. B5 Independent mass per group excludes cross compensation. TWO-21 cancels residual globally. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 43, TWO/RESULTS_INDEX.md line 973, full paths in column three.  
**Priority:** medium

**R-THREE-044 | TWO-24 · Exact irreducible memory**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-07 rotations, all reachable starts given a common length-k word. Rank at least h=a²+b² with exactly max(0,3^k−L)² minimum words, L=a²−b²+2ab−1. Zero achieves h as soon as possible. B5 Modulo q permutation preserves h classes. Scalar wrap occurs once per M consecutive endpoints since h unit. Both axes avoid L residues independently as det=h². reset.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 44, TWO/RESULTS_INDEX.md line 247, full paths in column three.  
**Priority:** high

**R-THREE-045 | TWO-25 · Rank law from histogram squares**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-24, k≥1, rank counts cuts plus double cuts on TWO-09 squares above h. Uniform mean h+2L/3^k+(h−1)/9^k, four exact frequencies once 3^k>L. Seven rotations through k=4. B5 Connected cut group occupies three quadrants unless full square. Linear expectation of singles 1/M and squares 1/M² needs no independence within axis. reset.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 45, TWO/RESULTS_INDEX.md line 253, full paths in column three.  
**Priority:** high

**R-THREE-046 | TWO-26 · Eventual number of actions**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-24 at fixed sufficiently large k, ignoring output. Distinct carry transformations number h(h²+2H−2)+2L(h²+H−2)+L² with H=L+1. Observed 581 and 8757 at (2,1),(3,2). B5 Open cells count by lattice expansion P+S, h translations each. Edge fixes translation, two orientations L labels each, double cuts uniquely fixed modulo M. synthesize.log and images.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 46, TWO/RESULTS_INDEX.md line 259, full paths in column three.  
**Priority:** high

**R-THREE-047 | TWO-27 · Two early stopping exceptions**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned (local). At (3,2) one zero pair leaves 25 states versus minimum 24. Saturating minimum-rank actions misses 8 and 80 actions in the two TWO-26 examples. B5 First empty increment need not imply closure at fixed length. Compare cumulative closure.log. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 47, TWO/RESULTS_INDEX.md line 979, full paths in column three.  
**Priority:** medium

**R-THREE-048 | TWO-28 · Exact saturation by a two-generator sum**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-07 rotations, M=3^k, k≥1, u=min(A,B),v=max(A,B) with A=a²−b²,B=2ab,h=a²+b². TWO-26 action count attained iff M−vh² is a nonnegative integer combination of u and v. B5 Endpoint progression spacing h². Worst r=B−1 first occurrence since h²>A(B−1), only d=1 binds. Swap axes to maximize threshold. Least r residue gives semigroup membership and multiplying by three preserves feasibility. threshold.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 48, TWO/RESULTS_INDEX.md line 265, full paths in column three.  
**Priority:** high

**R-THREE-049 | TWO-29 · Boundary and gap census**  
**Status:** Unconditional  
**Summary & key equation(s):** At 15 primitive rotations and 1758 selected sizes (powers and auxiliary odd M coprime to h), direct endpoint feasibility agrees with TWO-28. Includes 1223 gaps at or above offset. No control_outcome returned for these local checks. B5 threshold.log independent endpoint intersection including auxiliary M, valid only for invertible slope. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 49, TWO/RESULTS_INDEX.md line 271, full paths in column three.  
**Priority:** high

**R-THREE-050 | TWO-30 · Constructive action synthesis**  
**Status:** Unconditional  
**Summary & key equation(s):** At U345 length five, cell, edge and double-cut constructions generate 185+360+36 distinct transformations verified on all 21 starting states. Offset progression spacing h² for fixed first coordinate. B5 synthesize.log. Full action deduplication gives increments 185,360,36 with 36=6² from two cuts. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 50, TWO/RESULTS_INDEX.md line 277, full paths in column three.  
**Priority:** high

**R-THREE-051 | TWO-31 · Recurrent square**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-07 rotation and repeated k≥1 word X. Cyclic carries have h c in the closed h-square centered at (A−iB)X/(3^k−1). Cycle type is the affine permutation on h permanent classes plus up to three fixed points. B6 Outside closed interval excess contracts by M. Inside, only endpoint pairs share residue, endpoint output extreme forces tied lift preserved. periodic.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 51, TWO/RESULTS_INDEX.md line 283, full paths in column three.  
**Priority:** high

**R-THREE-052 | TWO-32 · Repeated word census**  
**Status:** Unconditional  
**Summary & key equation(s):** For TWO-31, m=3^k−1, g(d)=gcd(m,d), J=m+g(A)+g(B)−1, V=g(h²)−1, Q=g(h)−1. Frequencies at h through h+3 are 9^k−2J+V,2(J−V),V−Q,Q. Four rotations through k=4 and a k=20 seven-state U345 witness. B6 Closed grid duplicates axes adding gcd terms then remove extremes. Joint kernel Smith factors 1,h² since entries coprime. Inclusion exclusion gives h count. periodic.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 52, TWO/RESULTS_INDEX.md line 289, full paths in column three.  
**Priority:** high

**R-THREE-053 | TWO-33 · Idempotent actions**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-07 all nonempty word actions satisfying F²=F correspond to open grid faces meeting the rotated square interior. Count 4h²+4H−7, giving 121 and 737 at (2,1),(3,2). B6 Idempotence forces residue identity and image recurrent. Open cell, segment and vertex count (h²+2H−2)+2(h²+H−2)+(h²−1). retract.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 53, TWO/RESULTS_INDEX.md line 295, full paths in column three.  
**Priority:** high

**R-THREE-054 | TWO-34 · Finite transformation closure**  
**Status:** Unconditional  
**Summary & key equation(s):** Enumerating distinct nonempty actions by appending one digit to every new transformation gives 2781 for (2,1) and 34853 for (3,2). B6 closure.log BFS appending every digit reaches every nonempty word by induction. Exclude empty identity. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 54, TWO/RESULTS_INDEX.md line 301, full paths in column three.  
**Priority:** high

**R-THREE-055 | TWO-35 · Periodic script setup**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Initial indentation fault in word loop stopped execution before results. Corrected local script reached lengths 1–3 then 1–4. No control_outcome returned. B6 Corrected periodic.log completes census. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 55, TWO/RESULTS_INDEX.md line 1147, full paths in column three.  
**Priority:** low

**R-THREE-056 | TWO-36 · All positive-length carry actions**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-07 primitive rotations. Count across all lengths via e(h) times cell and edge count, Σ_C e(lcm(h,h²/gcd(h²,Ax−By))) for odd label pairs x,y from 2−H to H−2, plus the finite exceptional terms in TWO-36. Multiple cuts and exterior vertices occur at unique lengths. B6 After clearing 2, conjugate divisibility reduces to one coordinate since A invertible mod h². Combine with slope period by lcm. Exterior normal positive multiple forces r=0 since h unit. all_actions.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 56, TWO/RESULTS_INDEX.md line 79, full paths in column three.  
**Priority:** highest

**R-THREE-057 | TWO-37 · Maximum shortest program length**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-07 rotations, all attainable nonempty transformations. Cell and edge maximum s−1+e(h), s first saturated length. Double labels use first valid visits modulo d(C). Global length ≥e(h²). Nine examples. B6 Last missing slope before saturation needs one full period. Double labels mark prior interior residues only, finite exceptions bounded by K≤s. diameter.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 57, TWO/RESULTS_INDEX.md line 307, full paths in column three.  
**Priority:** high

**R-THREE-058 | TWO-38 · Closure and finite exceptions**  
**Status:** Unconditional  
**Summary & key equation(s):** Explicit graph closure at (2,1),(3,2),(4,1) yields 2781,34853,433398 actions with maximum shortest lengths 21,41,276. Last case has 8 and 4 exterior exceptions at lengths 3 and 4. B6 closure.log shortest lengths by first BFS discovery, including exterior hits at 27 and 81 for (4,1). (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 58, TWO/RESULTS_INDEX.md line 313, full paths in column three.  
**Priority:** high

**R-THREE-059 | TWO-39 · Minimal fixed identification panel**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-07 rotations, repeatable unknown word, chosen reachable starting carries, exact final carries only. A fixed panel identifies the action iff every coordinate level is covered. Cost Θ(h), exactly 12 for U345, 32 for (3,2). B6 Adjacent cut placements isolate any omitted scalar start. Sufficiency by scalar separability hence edge cover componentwise. panel.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 59, TWO/RESULTS_INDEX.md line 319, full paths in column three.  
**Priority:** high

**R-THREE-060 | TWO-40 · Seven adaptive probes**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-39 access with adaptive choices. U345 optimal worst-case query count 7 by exact recursion over 2781 actions. Budgets 3–6 rejected locally. No control_outcome returned. B6 adaptive.log depth recurrence exists probe with every nonempty fiber solvable one sooner. Budget six false seven true, leaf histogram sums 2781. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 60, TWO/RESULTS_INDEX.md line 325, full paths in column three.  
**Priority:** high

**R-THREE-061 | TWO-61 · Three bins alone can miss the signal**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** At h=5 the middle mass for rounded R modulo 3 crosses 1/3 between symmetric weights (1,1,1)/3 and (1,4,1)/6, giving uniform residues by continuity. No control_outcome returned. Local exact solving with decimal display. B7 A continuous sign crossing can erase a three-bin contrast. Nine-bin certificate uses a finer observable. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 61, TWO/RESULTS_INDEX.md line 1003, full paths in column three.  
**Priority:** medium

**R-THREE-062 | TWO-62 · Seventeen whole-triangle results**  
**Status:** Unconditional  
**Summary & key equation(s):** Every primitive pair 1≤b<a≤8 of opposite parity plus (9,2),(9,4) has exact first detection at 1+v₃(AB) under TWO-53 for all full-support nonuniform imaginary weights. Extends TWO-60 and resolves TWO-56 over this range. B7 For each contrast vertex minima commute with a lower bound by affine dependence and positive transition. Integrate strict bound against stationary law. triangle.log rechecks original 17 via directed floors. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 62, TWO/RESULTS_INDEX.md line 409, full paths in column three.  
**Priority:** high

**R-THREE-063 | TWO-63 · Directed fixed-point weight covers**  
**Status:** Unconditional  
**Summary & key equation(s):** For TWO-53 all primitive a≤10 now have sharp length v₃(AB)+1 for every real full-support nonuniform imaginary law. Directed rounding on a 2^−40 grid completes the five remaining rotations. Initial Python batch ended at row 17. B7 triangle.cpp corrects truncation for negative values. Max dot 3·2^60 fits signed 64. triangle.log includes all extra h. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 63, TWO/RESULTS_INDEX.md line 415, full paths in column three.  
**Priority:** high

**R-THREE-064 | TWO-64 · Exact information near uniformity**  
**Status:** Unconditional  
**Summary & key equation(s):** Stationary independent uniform real trits and imaginary weights (1+θ f_j)/3 with nonzero real centered f. At θ=0, I_n=(σ²/h²)Σρ_k, σ²=Σf_j²/3. Each ρ_k from cyclic distances between two sums of independent uniform lists of lengths A,B,2. Positive precisely for k>v₃(AB). B7 Score projections are martingale differences over lower trits. Translating a centered three-step function gives autocorrelation 1−9d/2 until a third-turn, then −1/2. Averaging offsets gives ρ. fisher.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 64, TWO/RESULTS_INDEX.md line 421, full paths in column three.  
**Priority:** high

**R-THREE-065 | TWO-65 · Noncommuting bias and length limits**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-64, D_n(θ)/(nD(θ)) for output and imaginary input divergences from uniform has iterated limits 1 taking length first and 1/h² taking bias to zero first. B7 Input loss bounded by entropy of start, negligible at fixed nonzero bias. Reverse limits use quadratic score and Cesaro ρ→1. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 65, TWO/RESULTS_INDEX.md line 427, full paths in column three.  
**Priority:** high

**R-THREE-066 | TWO-66 · Exact convolution and direct score check**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-64 the length-two I₂/σ² equals 67/7200 at U345 and 1/979200 at (4,1). Formula computed through n=8 in five rotations. Direct score comparison for four rotations through n=5 on three centered vectors. B7 fisher.log direct score versus list autocorrelation. I₂ starts with zero term because 3 divides AB. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 66, TWO/RESULTS_INDEX.md line 433, full paths in column three.  
**Priority:** high

**R-THREE-067 | TWO-67 · Whole-triangle proof through h=350**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-53 exact first detection for all weights in scope and every primitive rotation of h≤350. 55 pairs, 46 distinct h, each marked covered. First batch ended at header 313, continuation starts there. Read the text field since incomplete also permits normal process exit. B7 Triangle counts use h once per duplicate norm. TWO/h extracts completed rows only. triangle.log directed lower bound with positivity after rounding. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 67, TWO/RESULTS_INDEX.md line 439, full paths in column three.  
**Priority:** high

**R-THREE-068 | TWO-68 · Gaussian mixture at local bias**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-64 at fixed h, θ=t/√n, u=tσ. Likelihood under null converges to h⁻¹Σ exp(uZ_r−u²/2), covariance the orbit average of g(x)=1−(9/2)min(dist(x,ℤ),1/3). Limiting chi-square h⁻¹Σexp(u²Γ_d)−1. B7 A carry threshold conditional covariance can be truncated to last l trits except a set O(3^-l), giving summable dependence. Bounded martingale CLT and Taylor yield orbit covariance. Fixed moments bounded by iid factor (1+O(1/n))^n for UI. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 68, TWO/RESULTS_INDEX.md line 169, full paths in column three.  
**Priority:** highest

**R-THREE-069 | TWO-69 · Monotone information crossover**  
**Status:** Unconditional  
**Summary & key equation(s):** In the TWO-68 limiting experiment output divergence is u²/2 minus label information for h Gaussian means. Retained fraction increases weakly from 1/h² to 1 as strength u² grows. B7 Chain rule subtracts label information. Adding independent Gaussian channels combines squared strengths and decreases marginal label gain by conditioning, so loss per strength decreases. Distinct means give high limit. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 69, TWO/RESULTS_INDEX.md line 445, full paths in column three.  
**Priority:** high

**R-THREE-070 | TWO-70 · Exact high-signal information loss**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-64 fixed h, θ→0 and nθ²→∞. Input minus output divergence tends to log h by recovery of the permanent class and vanishing within-class information. B7 Different residues cannot have arbitrarily long zero digit shifts since bounded nonzero difference repeatedly divides by three. Hellinger contraction every bounded block separates classes. Same-class carry lifetime geometric gives O(θ²) KL. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 70, TWO/RESULTS_INDEX.md line 451, full paths in column three.  
**Priority:** high

**R-THREE-071 | TWO-91 · First character normalization failed**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local numerator 81D predicted 27 instead of 3 at (6,1) along the TWO-90 progression. Restoring the quotient factor gives 9D and the correct limit. B8 Missing factor nine changes 3 to 27. Keep corrected normalization in TWO-94. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 71, TWO/RESULTS_INDEX.md line 1159, full paths in column three.  
**Priority:** low

**R-THREE-072 | TWO-92 · Two samples determine the exact tail**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-88 on step 6|M|(j,i) with N>24M², hR=e(N⁴+3M²N²)/(2M²d³)+Ch+wN+z with e=1 iff 3∤MN and C from TWO-90. Two samples determine w,z. Twelve progressions checked through index 10^60. B8 Stronger TWO-94 eliminates cutoff. Subtract quartic and known Ch leaving affine function on progression since M and divisibility fixed. extrapolate.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 72, TWO/RESULTS_INDEX.md line 541, full paths in column three.  
**Priority:** high

**R-THREE-073 | TWO-93 · Below-cutoff control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local attempt to expose failure of TWO-92 below cutoff gave zero disagreements on 364 primitive cases with a≤19 across five directions. TWO-94 removes the cutoff. B8 below.log absence of disagreements motivates removing cutoff via exact decomposition. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 73, TWO/RESULTS_INDEX.md line 1027, full paths in column three.  
**Priority:** medium

**R-THREE-074 | TWO-94 · Full response without samples**  
**Status:** Unconditional  
**Summary & key equation(s):** Primitive TWO-72 pair and any coprime 0≤i≤j with j>0 and ai−bj≠0. TWO-92 holds for every N with w=4J(B)+4MJ(A)/d and z=−2M²G(A)/d. Proof via axis corrections to partial fractions. B8 Multiply partial fractions by x²y²X³Y³ and substitute dx=NX+MY,dy=NY−MX with dh=N²+M². Poles cancel. Quarter turns double odd mixed term with sign reversal. Axis multiples survive only if 3∤MN. exact_grid.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 74, TWO/RESULTS_INDEX.md line 73, full paths in column three.  
**Priority:** highest

**R-THREE-075 | TWO-95 · Finite odd character sums**  
**Status:** Unconditional  
**Summary & key equation(s):** For TWO-94 matrices the symmetric J sum uses B₁B₃ with zero sawtooth at the jump. All 327 nonparallel comparisons for primitive a≤16 over six directions matched TWO-75. B8 Odd first Fourier series at jump averages to zero so omit r=0 before multiplying cubic. exact_grid.log independent floor comparisons. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 75, TWO/RESULTS_INDEX.md line 547, full paths in column three.  
**Priority:** high

**R-THREE-076 | TWO-96 · Eighteen floor sums recover the whole polynomial**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-94, primitive second rows reduce both character grids to eighteen degree-four floor sums with O(log(2d)+log(2|M|)) Euclidean steps. 327 coefficient comparisons and six large exact evaluations through index 10^100 agree. B8 Primitive second row permits Bezout reduction. Three residues each for R and λ per grid give 18. Wrap linear in floor, degree four unchanged. compact_grid.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 76, TWO/RESULTS_INDEX.md line 553, full paths in column three.  
**Priority:** high

**R-THREE-077 | TWO-97 · Nonprimitive large example rejected**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. TWO-75 local input assertion rejected (10^80,5^60) because gcd=5^60. Replaced the second operand by 7^60 in TWO-96. B8 Shared factor 5 invalidates pair. 7 coprime to 10 restores domain. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 77, TWO/RESULTS_INDEX.md line 1165, full paths in column three.  
**Priority:** low

**R-THREE-078 | TWO-98 · One grid and two samples**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-94 with step 6|M|(j,i), the interior grid supplies z and any two distinct forward samples determine C,w since N>|M|. B8 Two-point determinant h1 N2−h2 N1=(N1−N2)(N1N2−M²)/d nonzero. routes.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 78, TWO/RESULTS_INDEX.md line 559, full paths in column three.  
**Priority:** high

**R-THREE-079 | TWO-99 · Measured setup crossover**  
**Status:** Unconditional  
**Summary & key equation(s):** For the three specified TWO-98 workloads on Python 3.12.3, median cumulative time over five batches of 16 exact queries first favored compact grids over direct TWO-75 at 3,3,2 queries including setup. All four methods agreed. B8 routes.log first smaller grid time at 3,3,2 by direct column comparison including setup. Machine timing only. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 79, TWO/RESULTS_INDEX.md line 1033, full paths in column three.  
**Priority:** medium

**R-THREE-080 | TWO-100 · Integer block totals**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-94 on step 6|M|(j,i), five integer differences give the scaled hR prefix by Σ Dᵣ binom(n,r+1) for every nonnegative n. At (10,3,3,1) the sixteen-term total is 2370832. B8 Newton falling basis terminates at degree four. Pascal telescoping from zero through n−1 gives shifted binomials including n=0. block_response.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 80, TWO/RESULTS_INDEX.md line 565, full paths in column three.  
**Priority:** high

**R-THREE-081 | TWO-131 · Limiting minimax error for hidden names**  
**Status:** Unconditional  
**Summary & key equation(s):** In TWO-130 testing τ=0 against fixed τ>0 with one unknown common permutation, optimal worst-case limiting error Φ(−τ²λ/2). Permutation-mixture likelihood second moment tends to exp(τ⁴λ²). B9 Permutation averaging lower bounds minimax and invariant tests equalize risk. Second moment limit matches Gaussian likelihood norm so truncating limiting likelihood then taking L² residual leaves zero. TWO-128 exponential bound required. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 81, TWO/RESULTS_INDEX.md line 679, full paths in column three.  
**Priority:** high

**R-THREE-082 | TWO-132 · Small-machine error asymmetry**  
**Status:** Unconditional  
**Summary & key equation(s):** Four finite cases at λ_B near one, 2000 simulated batches per hypothesis with seed 115. U345 at k=1 and B=136 yielded errors 0.292 and 0.362 versus common limiting reference 0.309. B9 optimal.log seed replay. Separate conditional errors need not coincide prelimit. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 82, TWO/RESULTS_INDEX.md line 1057, full paths in column three.  
**Priority:** medium

**R-THREE-083 | TWO-133 · Cost of using input equality alone**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-130 for fixed τ>0, standardized unweighted input equality has limiting shift 1/√2 of optimal and requires √2 times the sample count for equal limiting threshold error. Diagonal-only statistic attains full limiting shift. B9 Centered mode cosine (α+β)/sqrt(2(α²+β²)) tends to 1/sqrt2 as α/β vanishes. Squared efficiency half. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 83, TWO/RESULTS_INDEX.md line 685, full paths in column three.  
**Priority:** high

**R-THREE-084 | TWO-134 · The sharp price of unrestricted histogram totals**  
**Status:** Unconditional  
**Summary & key equation(s):** For primitive rotation carries with three possibly unnormalized x,y,x+y views within known ε per bin of a common probability law, probability-valued estimation has sharp uniform sup error factor 9/4. Local linear certificates bound excess by k/4. Resolves the remaining case in TWO-20. B9 raw_bounds.log only upper-left excess one starts at selected size four. Divide by four, fill intervals, sharp via next row with growing m. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 84, TWO/RESULTS_INDEX.md line 691, full paths in column three.  
**Priority:** high

**R-THREE-085 | TWO-135 · Many crosses sharing one reserve**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-134 even nonnegative reports force c≥9/4−1/m for m full upper-left corner crosses with four reserve classes. Arbitrarily many occur at (144k,60k+1), positive k, with 4482 counted at k=5. B9 raw_witness.log four maxima per cross forced separately, one outside reserve paid once. Dividing by 4m makes correction vanish. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 85, TWO/RESULTS_INDEX.md line 697, full paths in column three.  
**Priority:** high

**R-THREE-086 | TWO-136 · One normalized view gives sharp recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-134, a nonnegative view of total ≤1 plus a view of total ≥1 suffice for sharp factor two. One normalized nonnegative histogram can serve both roles. Split local residual accounting by selected set size. B9 partial.log hit.log. Small-total residual nonpositive for lower endpoints, large-total nonnegative for upper. Same normalized view does both. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 86, TWO/RESULTS_INDEX.md line 703, full paths in column three.  
**Priority:** high

**R-THREE-087 | TWO-137 · Complementary residual bound failures**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. With coefficient 1/3 restricted to the sum view the original program has size-two excess 2/3. With coefficient on x the nonnegative relaxation has upper-left-cross excess 1/3 at sizes four and five. Split coefficients tested as well. B9 Keep complementary program failures separate from paired certificates. hit.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 87, TWO/RESULTS_INDEX.md line 1063, full paths in column three.  
**Priority:** medium

**R-THREE-088 | TWO-138 · A four-unit correction when totals are low**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-134 with nonnegative observations of total ≤1 in each view, N states and m full upper-left crosses including reversals, factor ≤2+max(0,m−4)/N, sharp for m>0. Shared total deficit T bounds excess per cross by min(1,T/4). B9 deficit.log deficit_dual.log. Optimize m min(1,T/4)−T at zero or four. Divide by N. Cross perturbations attain additional budget when m>4. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 88, TWO/RESULTS_INDEX.md line 709, full paths in column three.  
**Priority:** high

**R-THREE-089 | TWO-139 · Triangle count of full crosses**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-138, m is twice the integer center count for |x|,|y|<d and ux−vy>d with d=(u+v−1)/2. For a→∞ and b/a→t in (0,1), m/N→t³(1−t)³/[2(1+t²)(1+t)²]. Primitive census through a=200. B9 Substitute Gaussian lattice coordinates to obtain D−bk<aJ<D+bk and ak+bJ<D. Boundary area error O(h^-1/2) after normalization. cross_count.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 89, TWO/RESULTS_INDEX.md line 715, full paths in column three.  
**Priority:** high

**R-THREE-090 | TWO-140 · Adjacent squares classify the exceptional families**  
**Status:** Unconditional  
**Summary & key equation(s):** Primitive a>b>0 of opposite parity. A 3 by 2 carry rectangle in either orientation exists iff b>1 and a−b>1, via two strict integer form bounds and parity. 50017 constructed witnesses through a=500. B9 Odd second form excludes d=1. b=1 forces first form zero contradicting second. Nearest parity choices within one give strict inequalities in three complementary regimes. adjacent.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 90, TWO/RESULTS_INDEX.md line 721, full paths in column three.  
**Priority:** high

**R-THREE-091 | TWO-151 · Packing versus fractional packing**  
**Status:** Unconditional  
**Summary & key equation(s):** Primitive carry support, h norm and m as in TWO-139. Unit x,y,x+y bin capacities admit mass 2h+3m/2 versus 2h+m whole sites. Empty-report minimum budget is reciprocal fractional capacity. 186 pairs through a=30 checked. B10 empty.log. Each reflected pair of exceptional crosses contributes capacities 3 and 5/2 instead of 4 combined, integral 3+2. Scaling maximum packing to unit mass gives reciprocal. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 91, TWO/RESULTS_INDEX.md line 769, full paths in column three.  
**Priority:** high

**R-THREE-092 | TWO-152 · Strict slack in local feasibility solve**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Initial H at zero-input violation could leave the shifted variable zero, so strict positivity for the proof was unavailable. Increasing H by one preserved both complete output files exactly. B10 Retain strict slack failure in feasibility initialization, independent of packing enumeration. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 92, TWO/RESULTS_INDEX.md line 1183, full paths in column three.  
**Priority:** low

**R-THREE-093 | TWO-153 · Round down per group for arbitrary bin quotas**  
**Status:** Unconditional  
**Summary & key equation(s):** Primitive carry support with arbitrary nonnegative integer x,y,x+y capacities, repeated sites and optional individual integer caps. Exact integer optimum equals sum of floors of relaxed group optima via 2379 support-preserving residue tests. Common bin quota b alone gives b(2h+m)+m floor(b/2). B10 minors.log rounding.log. Tight basis yields common denominator ≤3. Binary residue correction costs at most ceiling remaining integer quotas, achieves floor per independent group. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 93, TWO/RESULTS_INDEX.md line 775, full paths in column three.  
**Priority:** high

**R-THREE-094 | TWO-154 · Half-integrality fails for unequal quotas**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Rectangle quotas (1,1,1 | 1,2 | 0,1,1,1) give fractional optimum 8/3 and integer 2. Three template residual catalogs and large quota checks retained. B10 Unequal quotas break half integrality, explaining denominator three cases in rounding.log. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 94, TWO/RESULTS_INDEX.md line 781, full paths in column three.  
**Priority:** high

**R-THREE-095 | TWO-155 · Maximum whole-run loss**  
**Status:** Unconditional  
**Summary & key equation(s):** Primitive support with arbitrary nonnegative integer bin quotas only, N states and C groups spanning two units on both axes. Largest relaxed minus integer optimum h/2+(N−4h−C)/12. All 20 oriented shapes classified and 331 primitive pairs through a=40 checked. B10 quota_shapes.log unitgap.log. Groupwise floor exactness reduces maximum gap to largest feasible fractional residue. Sum independent witnesses by disjoint bins. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 95, TWO/RESULTS_INDEX.md line 787, full paths in column three.  
**Priority:** high

**R-THREE-096 | TWO-156 · Integer schedules from two-sided bin intervals**  
**Status:** Unconditional  
**Summary & key equation(s):** Primitive supports with nonnegative counts, integer site bounds and finite integer bin bounds of width ≥1. Each nonempty fractional group range contains an integer and all integers in that range are feasible. Grand totals form [Σ ceil L_g,Σ floor U_g] on integers. B10 total_minors.log unitgap.log flexible.log. Fixed total adds ones row. Fractional bin sum allows floor or ceiling, integer bin sum has one spare direction by width. Integer group intervals add without holes. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 96, TWO/RESULTS_INDEX.md line 793, full paths in column three.  
**Priority:** high

**R-THREE-097 | TWO-157 · One exact bin destroys the guarantee**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. On a carry square with total two and unit row and column caps, one exact off-diagonal sum of one forces all four entries to 1/2. Additional equality-mask enumeration retained. B10 Two permutation matrices on square give middle sums zero or two. Half mixture gives one. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 97, TWO/RESULTS_INDEX.md line 799, full paths in column three.  
**Priority:** high

**R-THREE-098 | TWO-158 · Failed floor preservation**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Support-preserving binary corrections with floor total and all ceiling caps can fail when requiring floor lower bounds on even a single view. Rectangle half-square example in mask 4. B10 Floor-only failure compatible with allowing next integer. flexible.log (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 98, TWO/RESULTS_INDEX.md line 1081, full paths in column three.  
**Priority:** medium

**R-THREE-099 | TWO-159 · Sharp simultaneous rounding discrepancy**  
**Status:** Unconditional  
**Summary & key equation(s):** Every primitive norm h, nonnegative real carry counts with integer sum. Rounding each site and fractional group to floor or ceiling while preserving the total gives worst-bin error at most 4/3−2/(3h) on all three views. Triangle construction forces equality even without the group restriction. B10 h triangles each with three pair-sharing sites and h+1 tokens force two in a bin. Upper subtract η times dual norm from fractional part. (14−h)/9≤1 at h≥5 gives strict <1/h per group hence integer total included. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 99, TWO/RESULTS_INDEX.md line 109, full paths in column three.  
**Priority:** highest

**R-THREE-100 | TWO-160 · Supporting multiplier arithmetic**  
**Status:** Unconditional  
**Summary & key equation(s):** For nonsingular square submatrices S of the three TWO-18 templates the denominators of column sums of S⁻¹ are jointly 1,2,3 with minimum corresponding absolute sums 1,3/2,7/3 where present. B10 dual_norm.log enumerates surviving columns after tight site elimination. Row sign flips preserve absolute multiplier sum and common denominator. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 100, TWO/RESULTS_INDEX.md line 805, full paths in column three.  
**Priority:** high

**R-THREE-101 | TWO-181 · Sharp two-count ceiling under mean-square optimality**  
**Status:** Unconditional  
**Summary & key equation(s):** At (8,3) with TWO-180 multiplicities L³+(1,L,L²,−1−L−L²), even L≥64, all simultaneous mean-square optimal shortest cycles at optimal common one-draw tolerance admit site error >2−20/L on some systematic grid. At L=4096 the exhibited lower bound exceeds 1.99585. B11 Opposite occupied choice among forced mean-square orders. Base-L digits ±8 modulo L force both occupied arcs over offset 4/L, since endpoint errors ≤3/L. batch_opt.log. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 101, TWO/RESULTS_INDEX.md line 871, full paths in column three.  
**Priority:** high

**R-THREE-102 | TWO-182 · Equidistant label extension**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, finite Euclidean label sets with common pairwise distance ρ and fixed positive integer multiplicities. Zero-sum count errors give squared loss (ρ²/2)Σ e_i², so contiguous blocks attain minimum uniform-phase systematic squared loss simultaneously for all sizes. Extra union counts may be included when consecutive in that circular order. B11 Expand squared norm by polarization. Zero-sum kills both single-index terms leaving −ρ²/2 times off-diagonal error products. Simultaneous arc rounding minimizes each variance separately. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 102, TWO/RESULTS_INDEX.md line 877, full paths in column three.  
**Priority:** high

**R-THREE-103 | TWO-183 · Worst-case scheduling without a mean-square requirement**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For shortest cycles with optimal common one-draw bin tolerance under TWO-164, the sharp universal absolute site discrepancy across systematic grids after optimizing ordering solely for worst case is now between 7/5 and two by TWO-194 and TWO-172. TWO-181 imposes a second objective. B11 Retain 7/5 to 2 unrestricted range separately from bounded run conclusions. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 103, TWO/RESULTS_INDEX.md line 1117, full paths in column three.  
**Priority:** medium

**R-THREE-104 | TWO-184 · Sharpness without variance optimality under run bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-181's targets as even L→∞, shortest optimal common-tolerance cycles with ≤2 runs per site and ≤1 per group have minimum worst systematic site error tending to two. Five-block splitting is excluded by incompatible endpoint relations. Unrestricted TWO-183 remains open. B11 On fixed transition subsequence eventual integer relations define limiting phase space by positive Fourier kernel. Independent lengths 1,L,L² leave ≤1 zero-sum relation at five endpoints. Both bits would require it on their shared jumps, incompatible with split. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 104, TWO/RESULTS_INDEX.md line 883, full paths in column three.  
**Priority:** high

**R-THREE-105 | TWO-185 · Two runs at three sites already force the sharp ceiling**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-181's target family, shortest optimal common-tolerance cycles with at most two runs at a,d and the completion site have minimum worst systematic site error tending to two as even L grows. No group run bound is required. Extends TWO-184 by the six-transition graph. B11 Two bit changes per transition bound t≤6. At six at most two independent relations for three cuts. Proportional requires doubled reverse edge with coincident phases. Otherwise cancellation forces triangle with opposite jumps, impossible in doubled star or simple tetrahedron by incident signs. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 105, TWO/RESULTS_INDEX.md line 889, full paths in column three.  
**Priority:** high

**R-THREE-106 | TWO-186 · Prime-period obstruction bounds the search**  
**Status:** Unconditional  
**Summary & key equation(s):** Under the prime Q version of TWO-181 with L=floor((Q/4)^(1/3)), counts floor(Q/4)+(1,L,L²) and remainder, any fixed improvement δ∈(0,1) below two on all systematic site errors for shortest optimal cycles requires 6–36 blocks for sufficiently large Q. Each pair bit has at most 12 runs, six blocks require pattern 3,2,1. B11 Mean-zero support interval gives variance ≤(1+r)(2−r). Prime grid savings for r<δ cut limiting run bound below 13. Sum three bounds since each transition flips two. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 106, TWO/RESULTS_INDEX.md line 895, full paths in column three.  
**Priority:** high

**R-THREE-107 | TWO-187 · Opposite edge triples exclude six blocks**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-186 the remaining 3,2,1 pattern is impossible, leaving 7–36 blocks. A three-run bit in a fixed-improvement prime subsequence must have projected transition points of affine dimension at most two, since the tetrahedral case admits phases giving discrepancy approaching at least two. B11 Halfspace restriction forces two opposite collinear triples on disjoint tetrahedron edges. Independent affine choices near integers on both edges permit excursions exceeding fixed improvement, eliminating 3,2,1. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 107, TWO/RESULTS_INDEX.md line 901, full paths in column three.  
**Priority:** high

**R-THREE-108 | TWO-188 · Seven-block incidence obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-186 any seven-block fixed-improvement subsequence has pair runs 3,2,2. In the projected phase space the six large-bit endpoints split into two collinear triples on distinct intersecting lines with the intersection in the alternating triple. Counts 3,3,1 are impossible. B11 Two smaller cuts share 4+4−7=1 transition. Segment dependence forces two lines in plane. Both alternating would give odd multiplicity tree violating Euler parity. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 108, TWO/RESULTS_INDEX.md line 907, full paths in column three.  
**Priority:** high

**R-THREE-109 | TWO-189 · The intersection still permits a two-count excursion**  
**Status:** Unconditional  
**Summary & key equation(s):** Under TWO-186 the remaining seven-block case in TWO-188 is impossible. Either sign of the intersection phase permits a limiting contribution 1/2 from the alternating triple on top of 3/2 from the separated triple. Necessary range now 8–36. B11 Prescribe common value x tending to zero at intersection. For x<0 slope of order sqrt(|x|) separates outer phases when intersection central. Outer intersection uses zero crossing before middle, yielding remaining excursion by affine extension. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 109, TWO/RESULTS_INDEX.md line 913, full paths in column three.  
**Priority:** high

**R-THREE-110 | TWO-190 · Small phase search found no improving configuration**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local grid with denominator 60, −4≤p<q<r≤5, p≠0,q>0 and 0<s<t≤5, signs −−+ and +−+ at (p,q,r) and (0,s,t), found no first triple with best second-triple maximum below 1.9. B11 Small grid absence of improvement only. Keep separate from continuous phase obstruction. (local logs under TWO/)  
**Artifacts:** REVIEW.tsv row 110, TWO/RESULTS_INDEX.md line 1195, full paths in column three.  
**Priority:** low

**R-THREE-111 | F115-01 · Full correlation inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, signal reconstruction. Finite real Laurent signals, known unit pulse. Before/after aperiodic correlations recover signal up to reflection relative to pulse via O²=E²−A. B12 E=(B−A−1)/2. Odd square E²−A unique up to sign in Laurent domain, zero collapses reflection. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 111, FOUR/RESULTS_INDEX.md line 637, full paths in column three.  
**Priority:** high

**R-THREE-112 | F115-02 · Redundant quadratic**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, signal reconstruction. For endpoint model 03 roots X,Y/3^(n−1) coincide whenever second is integral. Keeping baseline is unnecessary. B12 If Q divides Y then centered remainder zero so all digits except a0 vanish. Both roots a0. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 112, FOUR/RESULTS_INDEX.md line 1069, full paths in column three.  
**Priority:** medium

**R-THREE-113 | F115-03 · Endpoint inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, signal reconstruction. Known n≥1, balanced trits, unit endpoint pulse. D=3^(n−1)X+Y determines every digit via centered remainder. B12 Reverse centered remainder padded to n−1 digits then divide remaining 2a0 by two. Empty tail works n=1. fold.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 113, FOUR/RESULTS_INDEX.md line 133, full paths in column three.  
**Priority:** highest

**R-THREE-114 | F115-04 · Interior pulse inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, signal reconstruction. For a known n-trit word length and unit pulse at j the product difference recovers exactly mirror sums and unpaired trits. Outer sum is determined by residue mod 3 and size. B12 After removing unpaired tail, outer sums congruent mod 3 differ by ≥3. Interior magnitude ≤3^k−3 cannot bridge 3(3^k+1). Strip recursively. fold.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 114, FOUR/RESULTS_INDEX.md line 145, full paths in column three.  
**Priority:** highest

**R-THREE-115 | F115-05 · Exact ambiguity and information**  
**Status:** Unconditional  
**Summary & key equation(s):** SLC-assisted arithmetic. Same n,j model as 04. Each sum b contributes 3−|b| choices. Under iid uniform trits mean loss is m(4 ln 2+3 ln 3)/9. GEN5_ENTROPY FOUR_FOLD returned CERTIFIED_ENTROPY. B12 Independent pair counts 1,2,3,2,1 sum nine and weighted log multiplicity gives entropy loss. FOUR_FOLD.json. fold.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 115, FOUR/RESULTS_INDEX.md line 643, full paths in column three.  
**Priority:** high

**R-THREE-116 | F115-06 · Sharp separation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, signal reconstruction. For the same balanced trit model m=min(j,n−1−j), h=n−2m−1. Minimum nonzero gap is 3^m times 2 if h≤1 and 4 otherwise. B12 Parity excludes odd gaps. At h≥2 gap two requires Z difference zero or one. Zero forces tail unchanged, one forces positive tail while reversed gap 2−q forces negative. Alternating short witnesses and long tail 1 yield stated gaps. fold.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 116, FOUR/RESULTS_INDEX.md line 151, full paths in column three.  
**Priority:** highest

**R-THREE-117 | F115-07 · Finite enumeration**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, signal reconstruction. Every balanced word at every pulse for n=1 through 8 decoded to the predicted signature with predicted fiber counts. At n=8,j=3 gap 54. No control_outcome returned for local checks. B12 fold.log full decode compares signature and multiplicity at every pulse including center. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 117, FOUR/RESULTS_INDEX.md line 1075, full paths in column three.  
**Priority:** medium

**R-THREE-118 | F115-08 · Normalization control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SLC-assisted arithmetic. Pair probabilities totaling 8/9 returned control_outcome FAILED_AS_DECLARED for FOUR_BAD. B12 FOUR_BAD.show.txt confirms FAILED_AS_DECLARED for missing 1/9. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 118, FOUR/RESULTS_INDEX.md line 1081, full paths in column three.  
**Priority:** medium

**R-THREE-119 | F115-09 · Endpoint optimality**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, signal reconstruction. For n≥2, equal absolute error and unit pulses, the endpoint pair attains the same maximum-norm distances as all sites. B12 Same-sign terms convex, opposite signs signed monotone. Absolute maximum at endpoint even when one coordinate zero. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 119, FOUR/RESULTS_INDEX.md line 157, full paths in column three.  
**Priority:** highest

**R-THREE-120 | F115-10 · Sharp endpoint pair distance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, signal reconstruction. Unit pulses at both endpoints of a balanced word of length n≥4 give exact maximum-norm minimum distance 4(3^(n−1)+1). Lengths two and three give 4 and 30. B12 M≥5 gives (Q−1)M>4(Q+1) for n≥4. Otherwise high unit leaves excess budget three spent by low unit, forcing −2 interior. Single zero end fails reversal and double zero requires simultaneous ±1 expansions. dual.log short cases. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 120, FOUR/RESULTS_INDEX.md line 163, full paths in column three.  
**Priority:** highest

**R-THREE-121 | F115-100 · Twelve misses at length ten to the hundred**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 97, j≤12 checked through n=40. At n=10^100,j=12 count has 7907 bits, residue 797760695 mod 1000000007. No local control_outcome. B13 centered.log SAMcalc exact numerator recurrence through 12, binomial extraction checked against low orders through 40. Last bit length and residue at symbolic length agree. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 121, FOUR/RESULTS_INDEX.md line 865, full paths in column three.  
**Priority:** high

**R-THREE-122 | F115-101 · Alternating recurrence certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For the repeated pair in 79 the compiled dimension 400 certifies an order-seven recurrence from pair offset two using 822-trit slots and 400 residuals. B13 F115-89 coefficient bound 670·3^816<3^822. Period step counts two trits so pair index 9..408 gives exactly 400 residuals. certificate.py and cert2.log. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 122, FOUR/RESULTS_INDEX.md line 409, full paths in column three.  
**Priority:** highest

**R-THREE-123 | F115-102 · One-miss staircase**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Signed cyclic readings, n≥2 trits H=3^(n−1), floor(H/2)≤R≤floor(5H/6). Exactly 2n words per allowed run length. Length one always works, l≥2 enters at 2H/3+(3^(l−2)−1)/2. B13 Every run end misses below 5H/6. One run forces penultimate site worst among remaining occupied positions by lost cancellation. Two orientations and n marked ends, including wrap. phase.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 123, FOUR/RESULTS_INDEX.md line 415, full paths in column three.  
**Priority:** highest

**R-THREE-124 | F115-103 · Fibonacci miss counts**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For n≥2, 1≤g<n at R=H−ceil(H/(2·3^g)) one miss gives 2n times the number of compositions of spans 0..n−1 with parts ≤g. B13 At exact cutoff first subsequent nonzero decides pass by geometric tail. Mark miss and compose remaining span with parts ≤g. g=1 gives n spans and g=2 Fibonacci. phase.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 124, FOUR/RESULTS_INDEX.md line 421, full paths in column three.  
**Priority:** highest

**R-THREE-125 | F115-104 · Complementary Newton sums**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 103 all miss counts follow 1+P_n(2+z,z−1)−P_n(2−z,z−1) with root exponent g+1 as in 92. B13 Short gaps have stay weight 1 and switch z. Long gaps both z. Odd projection subtracts signed product, and cyclic rooting gives Newton sums. phase.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 125, FOUR/RESULTS_INDEX.md line 427, full paths in column three.  
**Priority:** highest

**R-THREE-126 | F115-105 · Critical penultimate rule**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For n≥2, R=2H/3 misses equal run ends plus penultimate sites seeing an opposite next run within their remaining tail. B13 Run interiors before penultimate have enough cancellation. At penultimate leading cancellation equals H/3 so remaining sign decides, absent remainder gives equality. phase.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 126, FOUR/RESULTS_INDEX.md line 871, full paths in column three.  
**Priority:** high

**R-THREE-127 | F115-106 · Run census**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Every ternary word n=2..10 matched 102 through 105 at all stated radii and g. Local checks, no control_outcome returned. B13 phase.log exhaustive direct signed products for n=2..10. Integer cutoffs keep endpoint equality. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 127, FOUR/RESULTS_INDEX.md line 877, full paths in column three.  
**Priority:** high

**R-THREE-128 | F115-107 · Sparse run formula**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For n≥2 at R=2H/3 or plus floor(±H/(2·3^(g+1))) with 1≤g≤n−2, formula via log ratio of two sparse polynomials gives j misses using arithmetic count bounded in j alone. B13 Length ≥2 extra miss replaces z by z², yielding z(z−1) correction. Antiperiodic filter subtracts logs. Lone length-n run has no remaining tail at center, restoring 2n(z−z²). critical.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 128, FOUR/RESULTS_INDEX.md line 433, full paths in column three.  
**Priority:** highest

**R-THREE-129 | F115-108 · Two distinct scaling powers**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 107 with g/n tending to α in (0,1), fixed j≥1, powers n^(2j) above and n^(2j−1) below have explicit simplex constants. Exact center has lower power. B13 k<j runs cost O(n^(2j−2)). Plus side odd switches shift simplex by mg. Minus side one short forced run reduces dimension, inclusion exclusion removes excess gaps. j=1 separate at equality. critical.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 129, FOUR/RESULTS_INDEX.md line 439, full paths in column three.  
**Priority:** highest

**R-THREE-130 | F115-109 · Missing sign factor**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Local initial plus prediction 7500 vs 15000 for n=100,g=25,j=1. Corrected prefactor 4/(2j)! in 108. No control_outcome returned. B13 Two orientations multiply cyclic count. j=1 gives 2n(n−g)=15000 at 100,25 in leading expression. Supersedes 7500. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 130, FOUR/RESULTS_INDEX.md line 1111, full paths in column three.  
**Priority:** medium

**R-THREE-131 | F115-119 · Exact growth enclosures**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Rational trial rates strictly between 1 and 2 and rational fractions, 48 bisections. Five designs, ten fractions and ten onset cases. Golden bracket width 2^(−48). B14 Periodic rational trial digits imply nonintegral rational algebraic integer by clearing geometric tail. Thus comparison to rational ternary expansion terminates. staircase.log 48 halvings. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 131, FOUR/RESULTS_INDEX.md line 901, full paths in column three.  
**Priority:** high

**R-THREE-132 | F115-12 · Two-probe checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, signal reconstruction. All differences and all word/error corners one integer inside half-distance for n=2..7, witness checks at 8,81,1000. Local checks returned no control_outcome. B14 dual.log checks all difference symbols incl ±2 and corner errors. Both endpoints compared in max norm. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 132, FOUR/RESULTS_INDEX.md line 1087, full paths in column three.  
**Priority:** medium

**R-THREE-133 | F115-120 · Exact renewal at design point**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 115, at B the one-miss count is 2n times the count of compositions of totals ≤n−1 with parts in the one positions of b. Finite greedy test by strict suffix order. B14 At first strict excess over complemented greedy word the prefix is W_d. Suffix order lets decoding restart without additional context. Initial zeros consume unused span. plateau.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 133, FOUR/RESULTS_INDEX.md line 469, full paths in column three.  
**Priority:** highest

**R-THREE-134 | F115-121 · Finite count anywhere on a plateau**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 116 with final one at m use 120 and replace the final m-block contribution by prefix rank at cap 1/2+3^m(β−B). B14 Only terminating last block at m leaves a boundary comparison. Undo m trits to rescale cap by 3^m. Subtract all U_N then add allowed rank. N<0 contributes neither. plateau.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 134, FOUR/RESULTS_INDEX.md line 475, full paths in column three.  
**Priority:** highest

**R-THREE-135 | F115-122 · Second staircase in the leading factor**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 121, ρ=1/λ, M=Σ d b_d ρ^d. Count divided by 2nλ^n tends to (1−ρ^m+ρ^m F(cap))/((λ−1)M) for explicit independent renewal-block distribution F. Nonterminating designs have numerator one. B14 Simple pole derivative M/ρ gives 1/M. No other dominant pole since part 1 present. Fixed prefix ratios give geometric initial zeros and iid block weights, no atoms since ≥2 choices. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 135, FOUR/RESULTS_INDEX.md line 481, full paths in column three.  
**Priority:** highest

**R-THREE-136 | F115-123 · Golden factors**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 122 for b=11 at β=7/8,9/10,11/12,17/18 the CDF values are 0,ρ²,ρ,1. B14 For b=11 caps −1/8,1/10,1/4,1/2 select none, ≥2 initial zeros, ≥1, all respectively. Geometric tails give ρ² and ρ. plateau.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 136, FOUR/RESULTS_INDEX.md line 907, full paths in column three.  
**Priority:** high

**R-THREE-137 | F115-124 · Plateau checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. 2646 finite greedy and twelve infinite design cases matched the suffix counter. Four golden counts have 6957 bits at n=10000. Local checks, no control_outcome. B14 plateau.log nine times 294 and infinite-design checks via independent suffix counts. Bit length at n=10000 checked. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 137, FOUR/RESULTS_INDEX.md line 913, full paths in column three.  
**Priority:** high

**R-THREE-138 | F115-125 · Renewal fraction identity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For 5/6<β<1 and rate λ from 114, random renewal fraction X from 122 including infinite allowed sets has Pr(X<1−β)=2−λ. B14 Complementary event at design has c_d/U_(d−1)→λ−1. Plateau gap has no renewal mass by suffix restriction. No endpoint atoms. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 138, FOUR/RESULTS_INDEX.md line 919, full paths in column three.  
**Priority:** high

**R-THREE-139 | F115-126 · Every fixed miss and switch count**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For 125, j≥1 fixed, count asymptotic to λ^n n^j L^j ((S+A)^j−(S−A)^j)/j! with switch and stay weights from the renewal distribution. Odd powers of A distinguish switches. B14 Mark one miss and multiply compositions by n/j. Fixed short parts negligible. Initial and final block probabilities factor by simple pole ratios. Two orientations times odd-switch projection gives difference of powers. fixedmiss.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 139, FOUR/RESULTS_INDEX.md line 61, full paths in column three.  
**Priority:** highest

**R-THREE-140 | F115-127 · Rare misses with positional limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For 126, λ^(−n)G_n(z/n) tends locally uniformly to exp(L(S+A)z)−exp(L(S−A)z). Positive real z gives independent Poisson stays and odd-conditioned switches. Uniform positions at fixed j. B14 Uniform piece bound Cλ^d gives exponential majorant (2C)^j/j! after n^-j. Odd projection normalizes to conditioned Poisson. Uniform compositions give ordered uniform spacings after cyclic rooting. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 140, FOUR/RESULTS_INDEX.md line 487, full paths in column three.  
**Priority:** highest

**R-THREE-141 | F115-146 · Near-rational compression**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition, exact interval counting. For 145 round nearby cuts to a fixed even q grid under integer tolerance T≥0. With u unmoved interior cuts, O(q+u) cells per layer. Repair changed words and aligned exclusions exactly. B15 Even q grid invariant under centered tripling and reflection. Invert trit shift modulo N+1 to list crossed and excluded points. Deduplicate before correcting scores or coincident cuts overcount. cutcheck.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 141, FOUR/RESULTS_INDEX.md line 127, full paths in column three.  
**Priority:** highest

**R-THREE-142 | F115-147 · Orbit repairs**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition, exact interval counting. For 146 with a schedule of period p dividing n and bounded tests per site, shifted scores update at only p sites, O(n) site updates per candidate orbit. B15 Advance p sites retains common terms. Only p wrapped signs reverse per step and at most 2n/p steps by anti-periodicity. compactcheck.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 142, FOUR/RESULTS_INDEX.md line 535, full paths in column three.  
**Priority:** highest

**R-THREE-143 | F115-148 · Matched compressed polynomials**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition, exact interval counting. Each method matched 1488 small comparisons and four retained full spectra through 96. At n=96 peak nine cells and 97 candidates in three orbits for compact, 0.027 seconds locally. No control_outcome returned. B15 cutcheck.log and compactcheck.log agree through required n=96, compare work rows not timing. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 143, FOUR/RESULTS_INDEX.md line 967, full paths in column three.  
**Priority:** high

**R-THREE-144 | F115-149 · Posterior experiment selection**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Uniform trits, one binary test per site from four rational bands, independent 3/4 accurate reports all yes. Two weighted passes give every prospective band mass and trit marginal. Nearest half maximizes one-step binary information. B15 Forward×edge×backward counts each compatible path once. Symmetric error maps yes mass affinely toward half preserving closeness, so entropy maximized there. postcheck.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 144, FOUR/RESULTS_INDEX.md line 79, full paths in column three.  
**Priority:** highest

**R-THREE-145 | F115-15 · Quadratic decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, error correction. For 13 with integer errors of magnitude at most (L−1)/2, eliminating both diagonals of the first ambiguous pair one corner each fixes at least one block per pass. O(d²) integer operations. B15 First two ambiguous coordinates have opposite diagonal exclusions since later weights sum below competing place. Remaining corners share coordinate. At most d passes of O(d). last.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 145, FOUR/RESULTS_INDEX.md line 181, full paths in column three.  
**Priority:** highest

**R-THREE-146 | F115-150 · Exact weighted unranking**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 149, rank in [0,Z) selects a word and entire weight interval using continuation dot products in O(n) operations for fixed compiler. Uniform rank samples the posterior. B15 Continuation mass partitions parent interval among ordered trit extensions. Half-open convention prevents duplicate boundary ranks. postcheck.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 146, FOUR/RESULTS_INDEX.md line 541, full paths in column three.  
**Priority:** highest

**R-THREE-147 | F115-151 · Posterior checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Schedule of 149 using (bit_count(i+1)+floor(i/7)) mod 4, all words through n=8 compared, n=512 best among 2048 true binary probes at index 347 item 3, yes probability 0.5001644992. No local control_outcome. B15 postcheck.log exhaustive small cases and 512 summary. 512×4 possible probes, optimum 347 item 3. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 147, FOUR/RESULTS_INDEX.md line 973, full paths in column three.  
**Priority:** high

**R-THREE-148 | F115-152 · Full posterior entropy from two logs**  
**Status:** Unconditional  
**Summary & key equation(s):** SLC-assisted arithmetic. Under 151 n=512 H=log Z−E[h]log 3 with h fit count. FOUR_POST GEN5_LOG_EVALUATE returned CERTIFIED_LOG_EVALUATION near 494.507275 nats. Interval intersects SAMcalc. B15 Posterior weight 3^h/Z gives entropy by linearity, no independence needed after conditioning. questions.log rational overlap with FOUR_POST.json. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 148, FOUR/RESULTS_INDEX.md line 547, full paths in column three.  
**Priority:** highest

**R-THREE-149 | F115-153 · A near-fair threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 151, ordering the first signed reading gives the best adjustable threshold on that reading by one weighted rank. At n=512 probability differs from half by ≤2^(−697). B15 First trit increasing and later decreasing order makes rank cut monotone. Nearest boundary misses half by ≤half atom. questions.log exact doubled discrepancy check. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 149, FOUR/RESULTS_INDEX.md line 553, full paths in column three.  
**Priority:** highest

**R-THREE-150 | F115-154 · Implicit adaptive decision tree**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 149 with adaptive noiseless threshold access to the first reading the ordered midpoint code needs <H_bits+2 queries on average. Exact comparisons every path through six with schedule 151. No local control_outcome. B15 Midpoint dyadic cell of depth ceil(−log₂ p)+1 fits inside atom up to boundary. Ordered prefix-free tree skips empty cuts. questions.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 150, FOUR/RESULTS_INDEX.md line 559, full paths in column three.  
**Priority:** highest

**R-THREE-151 | F115-155 · 512-trit decision transcript**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 154 for the ordinary weighted median from 151, one exact recovery used 699 threshold questions at depth 700, 167.33 seconds after setup. B16 dialogue2.log replays 699 actual comparisons at depth 700. Elapsed differs, retained original timing only as historical measurement. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 151, FOUR/RESULTS_INDEX.md line 979, full paths in column three.  
**Priority:** high

**R-THREE-152 | F115-156 · Retain unresolved prefixes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Any positive n-trit posterior in signed reading order with child masses. For integer K≥2 and noiseless threshold replies mean queries ≤(H_bits+2)/(1−1/K²), mean expansions ≤nK. B16 Deficiency series positive coefficients sum one so cost ≤imbalance squared. Singleton charged at most twice because next median encounter isolates edge atom. Expansion node mass ≤K times its prefix mass. frontier.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 152, FOUR/RESULTS_INDEX.md line 49, full paths in column three.  
**Priority:** highest

**R-THREE-153 | F115-157 · Compressed decision transcripts**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 151 and 156 full trees through seven trits at K=2,4,8,32. At K=32 the 512-trit target of 155 used 699 questions, 2256 expansions in 1.64 seconds after setup. No local control_outcome. B16 frontier.log K=32 reproduces 699 and 2256. Reused prefixes keep conditional proportions exactly. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 153, FOUR/RESULTS_INDEX.md line 985, full paths in column three.  
**Priority:** high

**R-THREE-154 | F115-158 · Short offline route**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc demonstration. The staged Python tour combines exact signed recovery, polynomial counts, rate design, posterior masses and sparse extreme counting. At n=4 hand inversion fixes a,c,d by range and b by 29−9b, with one fault and unit error. Total posterior weight 575, first-reading threshold −1 yes mass 248. B16 tour.log recovery and posterior mass checks. 248/575 differs from half by 79/1150. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 154, FOUR/RESULTS_INDEX.md line 991, full paths in column three.  
**Priority:** high

**R-THREE-155 | F115-159 · Noisy adaptive thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Any strictly positive prior on ordered trit words. Independent flip η in (0,1/2), target posterior error δ in (0,1/2), integer K≥2. Retain all prefix masses. Mean query bound (H/C+D/c)/(1−K^(−2)) and mean expansions ≤nK with constants in 159. B16 No splitting unexpanded prefix allows common likelihood factor. Posterior threshold controls error by conditioning. Truncate stopping time before telescoping H/C and Φ/c then use monotone convergence. noisycheck.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 155, FOUR/RESULTS_INDEX.md line 25, full paths in column three.  
**Priority:** highest

**R-THREE-156 | F115-16 · Signed block checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, error correction. All differences and word/error corners for listed d,k through d=8 at k=1, plus 400 seeded trials through d=100. No control_outcome returned for local checks. B16 check_channels.log through seven, last.log at eight and seeded larger dimensions. 6^8 corner multiplicity counts signed errors separately even when e=0. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 156, FOUR/RESULTS_INDEX.md line 649, full paths in column three.  
**Priority:** high

**R-THREE-157 | F115-160 · Information potential**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 159, expected gain in Φ=−Σ p_i log₂(1−p_i) at singleton splits is at least c p², c=(1−2η)²/(2 ln 2). Bayesian martingale crossing bounds expected work. B16 Integrate Bernoulli KL derivative using b(1−b)≤1/4. Opposite mass ≥half complement gives c p². Doob bound K times initial prefix mass sums by level. noisycheck.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 157, FOUR/RESULTS_INDEX.md line 565, full paths in column three.  
**Priority:** highest

**R-THREE-158 | F115-161 · Two-sided expected query bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 159, mean at least (H−h₂(δ)−δ log₂(3^n−1))/C. For schedule 151 n=512 η=1/4 δ=.01 K=32 optimum between 3736.86 and 3829.61. B16 Fano residual plus per-reply capacity by chain rule including stopped branches. H=713.4231932636148 bits and C=.18872187554. questions.log noisycheck.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 158, FOUR/RESULTS_INDEX.md line 571, full paths in column three.  
**Priority:** highest

**R-THREE-159 | F115-162 · Noisy 512-trit transcript**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 161 seed 115, 4106 replies with 1073 errors, 6276 prefix expansions, 8.99 seconds after setup, correct decision at posterior ≈.99159647. B16 noisy.log counts flips separately from expansions and verifies returned target under same seed. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 159, FOUR/RESULTS_INDEX.md line 997, full paths in column three.  
**Priority:** high

**R-THREE-160 | F115-163 · Incorrect high-confidence decisions**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 161 at n=1..6, 1570 tests, all checked masses agree but eight wrong guesses. Seed 836 n=1 returned −1 at 729/733 instead of zero. Local control_outcome absent. B16 noisycheck.log seed 836 returns wrong word with 729/733. Posterior error guarantee averages over trials. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 160, FOUR/RESULTS_INDEX.md line 1003, full paths in column three.  
**Priority:** high

**R-THREE-161 | F115-173 · Pivot checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 168 six list sizes through 12 all branches b=0..3. At m=26 b=512 one selected path used 1037 versus 1564 guaranteed. No local control_outcome. B17 pivot.log full trees include infeasible branches. 3·512+28=1564 upper vs selected path 1037. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 161, FOUR/RESULTS_INDEX.md line 1033, full paths in column three.  
**Priority:** high

**R-THREE-162 | F115-174 · Exact ordered game for all lie budgets**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ordered search under lies. Adaptive binary thresholds, fresh integer allowance b≥1. Optimal worst depths 3b+2 for m=3..4, 3b+3 for m=5..7, 3b+4 for m=8..12, 3b+5 for m=13..15 by 185 and 187. No lies costs ceil(log₂ m). B17 lower.log plus monotonicity in m needs upper certificates only at 4,7,12,15. Checked transition arithmetic and retained all-successor final sweeps in game12.txt game15.txt via F115-182,187. GAME.md (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 162, FOUR/RESULTS_INDEX.md line 7, full paths in column three.  
**Priority:** highest

**R-THREE-163 | F115-175 · Adding one costs at least three**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ordered search under lies. For ordered m≥3 and nonnegative integer allowance vector a, minimax T(a+1)≥T(a)+3 by restriction after first comparison. B17 Restrict successor to old survivors with incremented lives. At two include one revived zero, triple sum+2 beats old pair sum+1 by three. At one new triple contains positive allowance. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 163, FOUR/RESULTS_INDEX.md line 601, full paths in column three.  
**Priority:** highest

**R-THREE-164 | F115-176 · Exact limiting offsets**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ordered search under lies. For any fixed integer vector x on m≥3 ordered items, T(x+b)=3b+F(x) eventually. Keep negatives, start at top three sum plus two, iterate the two-sided threshold recurrence. B17 Finite-horizon bounds stabilize pointwise by integer monotonicity and F115-168. Finite cuts permit limit. Negative coordinates preserve recurrence until last two then old triple covers pair finish. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 164, FOUR/RESULTS_INDEX.md line 13, full paths in column three.  
**Priority:** highest

**R-THREE-165 | F115-177 · Finite clipping theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 176, F minus top-three bound is antitone in distances from third largest on every marked order region. Finite minimal elements guarantee a common clipping depth. B17 Individual increment 0 or 1 preserved by min and max. Moving top up or bottom down cannot increase bonus. Dickson finite minima for finitely many bounded bonus levels gives common D. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 165, FOUR/RESULTS_INDEX.md line 19, full paths in column three.  
**Priority:** highest

**R-THREE-166 | F115-178 · Finite upper certificate always exists**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 176–177 iterate worst transitions for all profiles clipped about the third largest. Saturated representatives suffice by monotonicity. Parallel lower iteration and increasing clipping depths compute F exactly. B17 Third value stays or drops one. Only inward saturated coordinates branch. Exact boundary gives maximal successor bonus since S change fixed. GAME.md (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 166, FOUR/RESULTS_INDEX.md line 607, full paths in column three.  
**Priority:** highest

**R-THREE-167 | F115-179 · One-lie lower table**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ordered search under lies. Exhaustive threshold recursion at m=3..15, b=1 gives depths 5,5,6,6,6,7,7,7,7,7,8,8,8. No local control_outcome. B17 lower.log one-lie minimax on both replies. Counting prune at 2^t cannot remove feasible tree. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 167, FOUR/RESULTS_INDEX.md line 1039, full paths in column three.  
**Priority:** high

**R-THREE-168 | F115-18 · Count sign choices**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, error correction. For orders in 17, pair signs must be skew. Consistent parity system of rank r after pair reduction gives 2^(d(d−1)/2−r) normalized signings. B17 Two-cycle requires skew since directed bits sum to one. Removing off-cycle vertices preserves first choices. Rank-nullity leaves one free bit per nonpivot pair. cycles.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 168, FOUR/RESULTS_INDEX.md line 655, full paths in column three.  
**Priority:** high

**R-THREE-169 | F115-180 · Span shortcut failed**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, ordered search under lies. Single bonus step at span four fails at m=8 on triples (0,1,2),(2,3,6). Candidate 3b+ceil(log₂ m) too small at m=8,b=1. No local control_outcome. B17 lower.log m=8 needs seven vs 3+3. Retain disjoint span obstruction. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 169, FOUR/RESULTS_INDEX.md line 1045, full paths in column three.  
**Priority:** high

**R-THREE-170 | F115-181 · Depth-one diagnostic**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, ordered search under lies. Clipping at one gives uniform bonus one through m=7, three at eight, and failed to settle after forty iterations at nine and ten. Longer depth-one behavior open. Depth two resolves the upper task in 182. No local control_outcome. B17 profiles2.log partitions distinguish only relative position. Depth one yields bonus three at eight. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 170, FOUR/RESULTS_INDEX.md line 1051, full paths in column three.  
**Priority:** high

**R-THREE-171 | F115-39 · Failed repetition shortcuts**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM, error correction. Strong signed readings need not be consecutive at n=4. Empty block extension matches cases n≤6,d≤2n+1 but misses n=3,d=12 at difference (1,−1,1). Local control_outcome absent. B18 Alternating strong sites at (−2,0,−1,1) defeat consecutive repetition. Empty extension fails (3,12). flexible.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 171, FOUR/RESULTS_INDEX.md line 703, full paths in column three.  
**Priority:** high

**R-THREE-172 | F115-40 · Run length and finite lookup checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, error correction. All differences through n=6 tested for auxiliary run lengths and selected profiles. All words and survivor sets at alternating extreme errors for (n,d)=(5,3),(3,5). No control_outcome returned locally. B18 redundant.log sweeps all nonzero difference vectors. flexible_demo.log nonempty survivor subsets include singleton. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 172, FOUR/RESULTS_INDEX.md line 709, full paths in column three.  
**Priority:** high

**R-THREE-173 | F115-41 · Polynomial decoder for all channel counts**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, error correction. Under 36, known n, s>2b and integer errors below half adjusted gap, affine jumps and bounded omissions suffice. Baseline small-K search superseded by 43. B18 At most b spoiled columns leave one clean of b+1. Floor positioning guarantees span n−K. Small K median damage costs q per site hence bounded omissions even if all sites missing. GAME.md (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 173, FOUR/RESULTS_INDEX.md line 247, full paths in column three.  
**Priority:** highest

**R-THREE-174 | F115-42 · Seeded recovery sweep**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, error correction. Known n, sampled erasures and replacements through n=100,d=120 at promised limits. Both versions recovered all sampled words. Local checks returned no control_outcome. B18 anytest.log and oldtest.log seeded extremes and replacements across layout branches with e=floor(3^(n−K)/2). (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 174, FOUR/RESULTS_INDEX.md line 715, full paths in column three.  
**Priority:** high

**R-THREE-175 | F115-43 · Linear prefix list**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, error correction. Under 36 with d>n, c=r+2b<d and 2≤K=ceil(n(c+1)/d)≤5, only O(n) trit prefixes survive each depth under signed-copy interval filtering. Replaces one search regime of 41. B18 Two free clusters would cost >1.8q(K−1) conflicting copies, exceeding .75Kq for K≥2. At q=1 integer cost 2(K−1)≥K. Marked neighborhoods have bounded size. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 175, FOUR/RESULTS_INDEX.md line 253, full paths in column three.  
**Priority:** highest

**R-THREE-176 | F115-44 · Prefix implementation and comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, error correction. Seeded n=3 through 150 overcomplete trials under 43. Peak nine active prefixes at n=150,d=151 in 32 trials. Direct baseline comparison through n=17. No control_outcome returned locally. B18 prefixcheck.log compares old decoder at small sizes. Peak retained list is a measured count. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 176, FOUR/RESULTS_INDEX.md line 721, full paths in column three.  
**Priority:** high

**R-THREE-177 | F115-45 · Exhaustive baseline mixed faults**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, error correction. All words and admissible combinations of signed extremes, erasures and zero replacements for ten n,d cases including 8594910 trials at 6,7. Local checks returned no control_outcome. B18 game_check.log verifies independent multinomial workload. GAME.md gives all-mask argument, distinguishes partial direct replay from original execution. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 177, FOUR/RESULTS_INDEX.md line 727, full paths in column three.  
**Priority:** high

**R-THREE-178 | F115-46 · Balanced ranks alone fail**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, error correction. Full simultaneous optimality forces Latin orders. Latin plus optimal complete-data spacing first fails at four blocks. Third threshold 3 falls to 2. Local checks returned no control_outcome. B18 latin.log unit tests force k occurrences by kd slots. Actual (0,0,1,−1) gives third 2 instead of 3. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 178, FOUR/RESULTS_INDEX.md line 733, full paths in column three.  
**Priority:** high

**R-THREE-179 | F115-47 · All unit tests by induced cycles**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, error correction. For signed Latin block readings M≥3, group symbols by identical row sets through rank k−1. The normalized kth-row cycles of each class decide every unit-difference threshold. B18 Different earlier row sets already cover k rows, first nonzero dominates unit tail. Equal sets need reinforcement on one induced leading row precisely by cycle sign rule. cycles.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 179, FOUR/RESULTS_INDEX.md line 739, full paths in column three.  
**Priority:** high

**R-THREE-180 | F115-48 · Five-symbol reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, error correction. For signed equal block readings in odd radix M≥3 all-threshold failure has a witness over 0,±1,±(M−1) and transfers between radices. B18 Prefix zero requires all zeros. Unit prefix saturates geometric lower tail with opposite maximum digits. Only tail sign matters, preserved on collapsing intermediate magnitudes. latin.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 180, FOUR/RESULTS_INDEX.md line 259, full paths in column three.  
**Priority:** highest

**R-THREE-181 | F115-89 · One-point polynomial recurrence certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Given period transfer dimension D, check D consecutive residuals at one integer radix above an explicit coefficient bound. Exact centered recurrence order seven from offset two, 100 checks with 112-trit slots. B19 Residual inherits characteristic recurrence by linearity. First nonzero coefficient cannot be divisible by slot radix since 64<81. Thus 100 consecutive zero evaluations from length nine suffice. cert2.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 181, FOUR/RESULTS_INDEX.md line 373, full paths in column three.  
**Priority:** highest

**R-THREE-182 | F115-90 · Odd switches**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For nonzero trit words with anti-periodic wrap each support and odd subset of switches admits two orientations. Only switches can exceed radius H. B19 Across occupied sites sign product −1 forces odd switches. Initial sign gives exactly two lifts. First nonzero tail dominates remainder so only switches can exceed H. contact.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 182, FOUR/RESULTS_INDEX.md line 841, full paths in column three.  
**Priority:** high

**R-THREE-183 | F115-91 · Ternary staircase near first contact**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. n trits H=3^(n−1), δ integer from 0 to floor(3^(n−1−floor(n/3))/2). Exactly 1+2nC(δ) words fit signed cyclic radius H+δ, where C counts 0/1 ternary integers through δ. B19 Three switches force some gap ≤floor(n/3), exceeding cutoff even at equality by integer half step. Unique switch anchors n choices, binary tail ternary rank counts C incl zero. contact.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 183, FOUR/RESULTS_INDEX.md line 379, full paths in column three.  
**Priority:** highest

**R-THREE-184 | F115-92 · Full cyclic mismatch law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For 1≤p≤n at radius H+floor(3^(n−p)/2), gap ≥p separates accepted switches. Polynomial 1+P_n(2+z,1−z)−P_n(2−z,z−1), P_n Newton sums of x^p−a x^(p−1)−b. B19 Switch gap g<p incurs z. Multiply gap weights 1±w and subtract. Rooting cyclic compositions contributes n/k giving negative logarithms equivalent to Newton sums. contact.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 184, FOUR/RESULTS_INDEX.md line 385, full paths in column three.  
**Priority:** highest

**R-THREE-185 | F115-93 · Exact zero-miss counts**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 92 odd-index binomial sum in report gives exact count. For fixed p growth factor is unique positive root >2 of x^p−2x^(p−1)−1. B19 Subtract log expansions retaining odd powers. x^(p−1)(x−2) strictly increases above two, triangle equality excludes rival dominant phase. p=1 gives root three. contact.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 185, FOUR/RESULTS_INDEX.md line 847, full paths in column three.  
**Priority:** high

**R-THREE-186 | F115-94 · Critical gap limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 92 with n/2^p→λ finite, acceptance count divided by 2^n tends to 2 sinh λ. B19 Normalized ith term bounded by (n/2^p)^i/i!. At positive λ, p logarithmic so fixed-i correction tends to one. Zero limit follows directly by bound. contact.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 186, FOUR/RESULTS_INDEX.md line 853, full paths in column three.  
**Priority:** high

**R-THREE-187 | F115-95 · Contact checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. All words through n=9 at every 92 threshold and every 91 δ. Critical ratios through n=8192. Local control_outcome absent. B19 contact.log compares all thresholds including p=1 and p=n using SAMcalc products, then normalized critical sequence. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 187, FOUR/RESULTS_INDEX.md line 859, full paths in column three.  
**Priority:** high

**R-THREE-188 | F115-96 · Arbitrary threshold crossover**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For 0≤δ≤floor(H/2), μ=n C(δ)/2^n→λ finite, count divided by 2^n tends to 2 sinh λ with explicit error. Uniform accepted word switch count at positive λ tends to odd-conditioned Poisson. B19 Disjoint L windows leave ≤one boundary prefix each. Bad tuple fraction ≤j(j−1)L/n, forced p-blocks bound scaled mass by (2μ)^j. Summing gives stated l1 bound. CONNECTIONS.md (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 188, FOUR/RESULTS_INDEX.md line 391, full paths in column three.  
**Priority:** highest

**R-THREE-189 | F115-97 · Rare misses at symbolic length**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Centered [floor(−3^n/4),floor(3^n/4)] at every signed channel. For fixed j≥1 exactly j misses have polynomial count of degree 2j at n≥j+5, leading 2^(j+1)/(2j)!. B19 center.json in FOUR and centered.log. Q0 gives cubic denominator. Q1 removes one factor per iteration so pole increases by two. N1(1)=4 doubles each step. Omitted binomials vanish above n≥j+5. (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 189, FOUR/RESULTS_INDEX.md line 121, full paths in column three.  
**Priority:** highest

**R-THREE-190 | F115-98 · Entire crossover for rare misses**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. In 97 F_n(z/n²) converges locally uniformly to 2 cosh(√(2z))−1. B19 After scaling, coefficient absolute sum ≤C^(j+1)9^j/(2j)! by finite recurrence and j≤n. Normal convergence allows termwise limit with constant one. centered.log (local logs under FOUR/)  
**Artifacts:** REVIEW.tsv row 190, FOUR/RESULTS_INDEX.md line 397, full paths in column three.  
**Priority:** highest

**R-THREE-191 | Matching switch counts**  
**Status:** Unconditional  
**Summary & key equation(s):** F115-96,126,127. For μ→t>0 and z=t/(L₀A), TV between switch laws tends to zero. Three-to-one ratio tends to t²/6.  
**Artifacts:** CONNECTIONS.md, rows 139–140 and 188  
**Priority:** high

**R-THREE-192 | Scheduled estimates**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-21,136,159. Normalized nonnegative view with feasible errors and positive integer T gives site frequency error ≤2ε+1/T.  
**Artifacts:** CONNECTIONS.md, rows 41,86,99  
**Priority:** high

**R-THREE-193 | Information lost under relabeling**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-24,27 and F115-01,03,04. Which lag subsets suffice for continuation flags?  
**Artifacts:** CONNECTIONS.md, rows 5,8,111–114  
**Priority:** high

**R-THREE-194 | Implementation and run boundaries**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Replay limits, historical imports, clipping failures, corrected input ordering and retained large sweeps.  
**Artifacts:** REPORT.md, UPDATE_INDEX.md, GAME.md, replay, scan  
**Priority:** high

