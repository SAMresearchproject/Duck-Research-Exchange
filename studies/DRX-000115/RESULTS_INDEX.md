# DRX-000115 · What else can arithmetic do? Exploring SAMcalc

## ONE

**ONE-171 | Optimal schedule and cost including logarithms**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For the iid cosine half-click decision at known 0<ρ≤1, n=3^h, worst error ≤1/3, fixed nested residue partitions including sites, for any fixed L≥1 the best L-level cost is Θ_L(n^(2+1/D)/(ρ² log^(1+1/D)n)), D=2^L−1. Writing σ_i=d_i√(B_i/(λρ²)) for arity d_i, leaves B_i beneath each child and mean sample density λ, optimal placement requires σ₁ of order log n and all later σ_i of constant order. Closes ONE-167.  
**Artifacts:** REPORT.md ONE-171–173, HANDOFFS.md and outbox.jsonl lines 65  
**Priority:** highest

**ONE-182 | Self calibration at the optimal fixed-L rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For n=3^h iid cosine half-click waves with unknown amplitude in [ρ₀,1], ρ₀>0, fixed L≥2 nested residue levels including sites, choose ONE-171 placement. L+1 independent panels with within-panel matches alone suffice at sharp total worst-case error-1/3 order n^(2+1/D)/(ρ₀² log^(1+1/D)n), D=2^L−1.  
**Artifacts:** REPORT.md ONE-179–182, selfcal.py, selfcal.txt, endpoints.py, cascade.py, HANDOFFS.md and outbox.jsonl lines 67, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**ONE-163 | Minimum number of saved depths**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, n=3^h and fixed nested residue equality schedules including sites, log₂ h+O(1) levels are necessary and sufficient for O(n²/ρ²) draws.  
**Artifacts:** REPORT.md ONE-163–165, sparse_levels.py, sparse_levels.txt, HANDOFFS.md and outbox.jsonl lines 62, halflevels.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**ONE-115 | Quadratic half-click sample law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistical inference. For the two cosine hypotheses on n=3^h leaves amplitude 0<ρ≤1, exact nested equality information across m iid draws allows error ≤1/3 at sharp order m=Θ(n²/ρ²). Independent fresh pilot batches prune ambiguities.  
**Artifacts:** REPORT.md ONE-115–119, pilot.py, pilot.txt, largepilot.py, largepilot.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 47–49, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**ONE-148 | Flat anonymous half-click cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. Known 0<ρ≤1 and cosine waves shifted by π/n on n sites, only site equality across iid observations, error ≤1/3. Sharp cost Θ(n³/(ρ² log² n)) as n grows.  
**Artifacts:** REPORT.md ONE-148–150, HANDOFFS.md and outbox.jsonl lines 56–58  
**Priority:** highest

**ONE-176 | Two-point calibration by total degree**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. Independent Poisson counts with means λ(1+ρ cos((2πj+φ)/B)), 0<ρ≤1, λ>0. Any cyclic and reversal invariant polynomial of degree <2B has mean a+b cos φ, constant below B. A degree-2B statistic adds cos(2φ).  
**Artifacts:** REPORT.md ONE-176, aliasmean.py, aliasmean.txt, HANDOFFS.md and outbox.jsonl lines 66, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**ONE-109 | Universal Chebyshev extremum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, complex analysis. For two N-leaf probability vectors with identical power sums through N−1, |ΔF|≤4/(2N)^N. Hence ONE-108 at ρ=1 simultaneously maximizes each absolute event difference for matching lower nested laws.  
**Artifacts:** REPORT.md ONE-107–110, HANDOFFS.md and outbox.jsonl lines 44–46  
**Priority:** highest

**ONE-106 | Exact unlabeled tree reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, invariant moments. For any finite tree regular by level with N leaves, exact nested equality laws on N independent samples recover arbitrary nonnegative probability weights up to sibling permutations.  
**Artifacts:** REPORT.md ONE-106, HANDOFFS.md and outbox.jsonl lines 44–46  
**Priority:** highest

**ONE-145 | Unequal panel law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, invariant statistics. For a fixed regular-by-level N-leaf tree near x with maximum x-preserving leaf orbit D, independent iid panels of arbitrary sizes r_i≥N, nested matches retained only within each panel, sharp sup matching accuracy at failure probability 1/3 is Θ_x((Σ r_i^D)^(−1/(2D))). Globally panels shorter than N may be discarded in the rate, with constant error scale if all are shorter.  
**Artifacts:** REPORT.md ONE-141–145, HANDOFFS.md and outbox.jsonl lines 53–55  
**Priority:** highest

**ONE-120 | Integer sign classifier**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. At amplitude one integer quadratic ring ray products implement unregularized sorted half-click classifier. All 125 small input permutation tests and fourteen stratified simulations through 6561 leaves passed. No control_outcome returned for these local checks.  
**Artifacts:** REPORT.md ONE-120, rays.py, rays.txt, nine0.json, nine1.json, pilot.py, folded.py, tree.py, HANDOFFS.md and outbox.jsonl lines 47–49, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**ONE-155 | Thirteen bits on 243 sites**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. At n=243, ρ=1, 3.6 million anonymous draws with Poisson subsampling and thirteen strict count cuts give error below 4.36% for either wave.  
**Artifacts:** REPORT.md ONE-151 and ONE-155, finiteparity.py, finiteparity.txt, parity.py, parity.txt, hierarchy.py, tree.py, HANDOFFS.md and outbox.jsonl lines 56–58, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**ONE-179 | Two endpoints through a hierarchy**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. At fixed L≥2 and ONE-171 placement with sufficiently small later σ_i and known 0<ρ≤1, a clipped polynomial rule with ∏ D_i<2B₁ and the stated binomial windows attains uniform mean error O_L(a_i/log² n) with high training probability using O_L(log⁵ n) endpoint simulations per layer.  
**Artifacts:** REPORT.md ONE-179, endpoints.py, endpoints.txt, cascade.py, aliasmean.py, aliasmean.txt, HANDOFFS.md and outbox.jsonl lines 66, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**ONE-177 | An exact reversal of sensor response**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ONE-176 model at ρ=1, B=d≥3, average 2(1−x²)T_d(x), x=X/λ−1. Cosine slope 1−2A/λ−2E/λ² reverses at A+√(A²+2E), A=binom(d+2,2), E=binom(d+2,3)+3binom(d+2,4). At d=9 and λ=81 it is −1553/2187.  
**Artifacts:** REPORT.md ONE-177, aliasmean.py, aliasmean.txt, HANDOFFS.md and outbox.jsonl lines 66, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**ONE-158 | Consecutive anonymous levels**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, n=3^h and the first J nested residue equalities plus site equality give the ONE-156 rate with g=3^J. Quadratic cost holds iff h−2J is bounded above.  
**Artifacts:** REPORT.md ONE-158–161, HANDOFFS.md and outbox.jsonl lines 60  
**Priority:** highest

**ONE-172 | Hierarchical analytic obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For the iid cosine half-click decision at known 0<ρ≤1, n=3^h, worst error ≤1/3, fixed nested residue partitions including sites, at the ONE-171 budget order, σ_i=d_i√(B_i/t), t=λρ², a successful fixed L schedule requires σ₁ ∏_{i≥2}max(1,σ_i)=O_L(log n) by relative L² on interior subtrees and absolute norms at endpoints.  
**Artifacts:** REPORT.md ONE-172, HANDOFFS.md and outbox.jsonl lines 65  
**Priority:** highest

**ONE-173 | Recursive cosine estimation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For the iid cosine half-click decision at known 0<ρ≤1, n=3^h, worst error ≤1/3, fixed nested residue partitions including sites, for fixed L≥2 using exact population calibrations, average windowed T_d after inverse calibration at every lower split with sufficiently small constant σ_i. Upper parity comparisons at σ₁=η log n for sufficiently small η attain ONE-171.  
**Artifacts:** REPORT.md ONE-173, HANDOFFS.md and outbox.jsonl lines 65  
**Priority:** highest

**ONE-180 | Soft votes without target pools**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, algorithms. For known 0<ρ≤1, iid half-click waves on n=3^h sites with L fixed nested match levels, the clipped binomial windows and endpoint training of ONE-179, later σ_i small constants and σ₁=η log n for small η, smoothed bounded signs at root half-grid cuts achieve the optimal half-click order for fixed L≥2, O_L(n log² n) post-histogram operations with batched multipoint evaluation under unit real arithmetic and variate cost.  
**Artifacts:** REPORT.md ONE-179–180, endpoints.py, endpoints.txt, cascade.py, HANDOFFS.md and outbox.jsonl lines 66, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**ONE-183 | Unknown amplitude at flat and sparse limits**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For iid cosine half-click waves on n=3^h sites of unknown amplitude in [ρ₀,1], ρ₀>0, worst error ≤1/3, a separate amplitude panel preserves the optimum flat match cost Θ(n³/(ρ₀² log² n)) and sparse cost Θ(n²/ρ₀²) at the sharp log₂ h+O(1) retained nested levels.  
**Artifacts:** REPORT.md ONE-182–183, HANDOFFS.md and outbox.jsonl lines 67  
**Priority:** highest

**ONE-128 | A trit buys the last reading**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM matrix check and outside enumeration. At four draws on ONE-125 grid deterministic ternary output works. For one binary probability, one fair trit suffices using sorted shapes. All 531441 coin rules fail. With positions a fair coin works after initial random miss. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-128, onebit.py, smallorder.py, tree.py, bitorder.py, bitorder.txt, mask4.txt, positions.py, fourways.py, fourways.txt, fourways.json, dice.cpp, dice.txt, coin.cpp, coin.txt, ternary_test.py, ternary_test.txt, ternary_test.json, HANDOFFS.md and outbox.jsonl lines 50, coincide.py, pick5.py, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**ONE-132 | One periodic bit per sensor**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM and SAM composition. Amplitude-one angular family, k power of three, r=3k, projection and binomial sign table gives mean λ cos(rψ). Optimal table sign(W) retains constant response at s≥C r².  
**Artifacts:** REPORT.md ONE-132–135, harmonic.py, harmonic.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**ONE-138 | Streaming sensor compiler**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For integer 1≤r≤s, variable four-term history gives O(s) arithmetic and O(s) streaming bits. All weights agreed through s=24. At s=59049, r=243 found 243 sign changes.  
**Artifacts:** REPORT.md ONE-138, fastsensor.py, fastsensor.txt, harmonic.py, harmonic.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**ONE-15 | Probability-point minimax law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. M known equiprobable parents, fixed b≥2, iid reads, fixed 0<ρ<1/2. Testing common sorted child probabilities against at least ρ fraction of ordered pairs at sorted sup distance ≥ε costs Θ_{b,ρ}(M^(1−1/(2b))/ε²) for error 1/3 uniformly for small ε>0 as M grows.  
**Artifacts:** REPORT.md ONE-15 and ONE-15L, ONE-09, HANDOFFS.md and outbox.jsonl lines 7  
**Priority:** highest

**ONE-09 | Twice the branching number**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. For any b≥2 and depth ≥2, 2b is the minimum worst-case order of iid nested equality laws deciding independence up to local relabeling. Perturbing only the constant coefficient by ±2^(−b−1) gives a matching obstruction. Shifted root brackets checked for b=2–12.  
**Artifacts:** REPORT.md ONE-09, radix.py, radix.txt, HANDOFFS.md and outbox.jsonl lines 4–5, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**ONE-23 | Complete neutral-pattern classification**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For 2b draws from a random b-child row with fixed lower elementary symmetric coefficients vs a row matching these and the mean product, with Var(e_b)>0, a neutral sorted pattern exists iff b≥2 has at least two distinct prime divisors. CRT gives 2≤n≤(b+1)/2 with k=n(n−1)/b integral and k balanced splits. Completes ONE-21. Existence comparison through 1000 finds 806 such arities, explicit split checks through 25.  
**Artifacts:** REPORT.md ONE-20–23, neutral.py, neutral.txt, patterns.py, HANDOFFS.md and outbox.jsonl lines 9–10, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**ONE-24 | Passive storage forecast**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc, iid equiprobable integer jump triples on 3^a sites from a fixed origin. Exact cyclic difference law of independent outputs vanishes at primitive level roots precisely for coverage, otherwise its valuation is −2S in π units. Hence it determines every continuation scale via THREE-01,05.  
**Artifacts:** REPORT.md ONE-24, passive.py, forecast.py, forecast.txt, HANDOFFS.md and outbox.jsonl lines 1–2, 11–12, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**ONE-31 | Passive sampling barrier**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. With known n bounding equiprobable independent triple count and known arbitrary cyclic power-of-three size, worst-case error-1/3 current or continuation scale recovery uses 9^(n+o(n)) iid outputs or 81^(n+o(n)) iid isolated differences.  
**Artifacts:** REPORT.md ONE-24, ONE-30–31, rare.py, rare.txt, HANDOFFS.md and outbox.jsonl lines 14–15, passive.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**ONE-35 | Quadratic anonymous replay law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. On 3^a sites with known n independent uniform jump triples, iid trials each independently resampling a single uniformly selected anonymous slot across three copies with other jumps shared, 126n² trials suffice for all forecasts at error ≤1/3. Ω(n²) needed even for current scale with unlimited copies per trial.  
**Artifacts:** REPORT.md ONE-34–35, counters.py, counters.txt, HANDOFFS.md and outbox.jsonl lines 16, 17, passive.py, replay.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**ONE-52 | One-scalar uniformity test**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. m=3^a, n≥a independent uniform triples, c=3^(n−a), B>c integer. The jump polynomial at B equals c times the repunit mod B^m−1 iff the walk is uniform. Known mass detects any overflow. Three size groups of 21, 1035, 16215 cases matched direct counts.  
**Artifacts:** REPORT.md ONE-52, scalar.py, scalar.txt, tree.py, GUIDE.md, HANDOFFS.md and outbox.jsonl lines 22, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**ONE-56 | Prime and composite discrepancy**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Fixed m≥2 full support, radix B≥2, least prime divisor p of m. Vector of residue counts minus mean is quasipolynomial in T of degree m/p−1 and period dividing R. For prime m it repeats every R and vanishes on classes −1,…,−m+1, exactly these when R prime.  
**Artifacts:** REPORT.md ONE-56, periods.py, periods.txt, HANDOFFS.md and outbox.jsonl lines 24  
**Priority:** highest

**ONE-60 | Trit savings and counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc 3.0.0 at 25 digits, limit 4096, ONE-59 huge total. Direct logs used 2048 trits, log1p 1024, bounds 64 each. At 31 bounds miss the requested width. Local observations, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-60, tiny.py, tiny.txt, puckcheck.py, puckcheck.txt, ONE_CODE_LEVEL LEVEL.json LEVEL.return, ONE_CODE_EDGE EDGE.json EDGE.return, ONE_CODE_HUGE HUGE.json HUGE.return, HANDOFFS.md and outbox.jsonl lines 24, LEVEL.submitted.json, EDGE.submitted.json, HUGE.submitted.json, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**ONE-69 | All opposite-reading height thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Known total and opposite cyclic residues, all m≥3 and B≥2. Complete threshold table in REPORT.md ONE-69, including noncoprime odd lengths and even binary exceptions at 4,8.  
**Artifacts:** REPORT.md ONE-65–69, limits.py, limits.txt, guess.py, guess.txt, HANDOFFS.md and outbox.jsonl lines 26–27  
**Priority:** highest

**ONE-76 | Eventual optimality for every pair of bases**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Fixed 2≤A≤B, independent fixed signs, opposite integer positional readings. For sufficiently large m optimal contiguous alphabet size AB−1, even with total supplied. At AB some fiber grows exponentially via disjoint collisions. Resolves existence in ONE-75 by Fourier energy.  
**Artifacts:** REPORT.md ONE-76, fourier.py, fourier.txt, HANDOFFS.md and outbox.jsonl lines 31–32, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** highest

**ONE-83 | Sharp erasure and wrong-channel threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. N≥d aligned sign channels, length m≥d, alphabet B^d, B≥2 for d=2…4, B≥3 for d=5. Optimum maximum agreements max(d−1,ceil(N/2)+[d≥3 and N≡2 mod4]), plus one for d=5,N=7…9. Correct s erasures and e errors iff s+2e below N minus this optimum.  
**Artifacts:** REPORT.md ONE-79, ONE-83, robust.py, robust.txt, frames.py, HANDOFFS.md and outbox.jsonl lines 36–37  
**Priority:** highest

**ONE-92 | Exact minimax stability rule**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, estimation. For N fixed sign rows with arbitrary shared offset, four real lanes, at most f≤N/2 arbitrary faults and otherwise errors ≤e with e>0, optimal worst lane sup error is eK where K is maximum lane size under unit residual on N−2f rows (possibly infinite).  
**Artifacts:** REPORT.md ONE-92, HANDOFFS.md and outbox.jsonl lines 39  
**Priority:** highest

**ONE-103 | Sharp grid order**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorial selection. For four integer lanes 0…Q−1, shared gain ≥1 and offset, 13 distinct sign rows, two arbitrary faults and other readings with absolute error at most c Q^(−1/3) for sufficiently small fixed c>0 and grid adjustments in [0,1], D of order Q^(2/9) is necessary and sufficient as Q grows.  
**Artifacts:** REPORT.md ONE-103, HANDOFFS.md and outbox.jsonl lines 42–43  
**Priority:** highest

**ONE-104 | Exact half-unit grid optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition with C++ table. For Q=81, 13 sign rows, two arbitrary errors, shared gain ≥1 and offset, good errors ≤1/64, full four-symbol message recovery with adjustments in [0,1] requires and admits minimum integer denominator two. 11,029,041 cells checked.  
**Artifacts:** REPORT.md ONE-104, half.py, half.txt, halfcount.txt, emit.cpp, verify.cpp, extra.cpp, extra.txt, nested.py, tree.py, frames.py, calibrate.py, instrument.py, HANDOFFS.md and outbox.jsonl lines 42–43, samcalc_v3_0.py, engine.sha256  
**Priority:** highest

**ONE-168 | Sharp two-level design**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For the iid cosine half-click decision at known 0<ρ≤1, n=3^h, worst error ≤1/3, fixed nested residue partitions including sites, with two levels the optimum costs Θ(n^(7/3)/(ρ² log^(4/3)n)) with Θ(n^(1/3) log^(2/3)n) groups. Sharpens ONE-167.  
**Artifacts:** REPORT.md ONE-168–170, HANDOFFS.md and outbox.jsonl lines 64  
**Priority:** high

**ONE-164 | Cost of each missing interval**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, at any recorded residue split n=P d B, P parents, d anonymous children each with B leaves, large d requires Ω(n B d²/(ρ² log² d)) draws.  
**Artifacts:** REPORT.md ONE-164, HANDOFFS.md and outbox.jsonl lines 61, 62  
**Priority:** high

**ONE-165 | Sparse sorting construction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, on n=3^h, use gaps max(1,p+1−floor(log₃((p+1)²))) after depth p capped at h−p. Trimmed inverse ranks attain O(n²/ρ²).  
**Artifacts:** REPORT.md ONE-165, sparse_levels.py, sparse_levels.txt, HANDOFFS.md and outbox.jsonl lines 62, halflevels.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-169 | Pair cancellation widens the strip**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Poisson cosine group of b sites, 0<ρ≤1, σ=b/(ρ√λ) sufficiently large and O(log b). Unordered counts have bounded complex absolute sum on |Im φ|≤σ²/√b by pairing reflected neighbors. Gives the ONE-168 lower bound.  
**Artifacts:** REPORT.md ONE-169, HANDOFFS.md and outbox.jsonl lines 64  
**Priority:** high

**ONE-170 | Parity of comparisons of parity averages**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For the iid cosine half-click decision at known 0<ρ≤1, n=3^h, worst error ≤1/3, fixed nested residue partitions including sites, for two levels, normalized interior parity averages with synthetic clipped comparisons attain ONE-168. Model probabilities available.  
**Artifacts:** REPORT.md ONE-170, HANDOFFS.md and outbox.jsonl lines 64  
**Priority:** high

**ONE-174 | Finite calibration with shared target pools**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, algorithms. For fixed L≥2 under ONE-171, iid cosine half-click waves at known 0<ρ≤1 with chosen nested ternary matches, finite simulation attains that sample rate using O_L(n log³ n) operations after histogram input. Real arithmetic, elementary functions and random variates have unit cost.  
**Artifacts:** REPORT.md ONE-171–174, cascade.py, cascade.txt, HANDOFFS.md and outbox.jsonl lines 65, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-175 | Two and three level trials**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc native_sin_cos at 72 trits, NumPy point Poisson draws, ρ=1, λ=C·81². Arity 27×81 gives 200/200 and 27×9×81 gives 197/200 at C=4096. C=1 gives 98 and 100. Local direct comparison at three levels gives 197 and 98. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-175, cascade.py, cascade.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 65, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-178 | Exact Poisson response by two SAMcalc operations**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed convolve and balanced_dot_product for ONE-176 at unit amplitude, integer λ=C d², C=1,16,256,4096. At d=81,m=13,C=1 the raw slope is about −8.23141. Degree-2d local control has second coefficient one for d=9,27,81. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-178, aliasmean.py, aliasmean.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 66, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-181 | Endpoint experiment**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc inputs and NumPy Poisson point trials, ρ=1, λ=C·81². At C=16 trained 27×81 gets 199/200 and 27×9×81 gets 101/200, vs uncorrected 200 and 106. Both designs at C=256 and 4096 get all 200 with either rule. No control_outcome returned for local comparisons.  
**Artifacts:** REPORT.md ONE-181, endpoints.py, endpoints.txt, cascade.py, tree.py, aliasmean.txt, HANDOFFS.md and outbox.jsonl lines 66, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-184 | Self calibration trials**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc source and NumPy point trials, ρ₀=1/2, λ=C·81² per panel. For n=19683,C=256, four panels, 160 and 196 correct per 200 at amplitudes 1/2 and 1, matching true-width scores. At C=16, 108 and 114 vs 108 and 112. No control_outcome returned for local comparison.  
**Artifacts:** REPORT.md ONE-184, selfcal.py, selfcal.txt, endpoints.py, cascade.py, tree.py, HANDOFFS.md and outbox.jsonl lines 67, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-156 | Named interleaved groups**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, n=gb sites with known residues mod g and only within-group equality cost Θ(n²[1+R/(1+log⁺R)²]/ρ²), R=b/g. Local symmetric scores give necessity.  
**Artifacts:** REPORT.md ONE-156, HANDOFFS.md and outbox.jsonl lines 59  
**Priority:** high

**ONE-157 | Synthetic comparison signs**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, in the ONE-156 group model, comparisons with independent Poisson targets and fair ties give zero mean at the target and attain the stated rate via parity.  
**Artifacts:** REPORT.md ONE-157, HANDOFFS.md and outbox.jsonl lines 59  
**Priority:** high

**ONE-149 | Parity of threshold crossings**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For ONE-148, majority over separated half-grid cuts in one Poisson histogram suffices. Opposite singleton endpoints reverse the expectation while interior factors are squares.  
**Artifacts:** REPORT.md ONE-149, HANDOFFS.md and outbox.jsonl lines 56–58  
**Priority:** high

**ONE-150 | Local barycentric lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For ONE-148, sorted root velocity splits into consecutive q-node barycentric velocities with no cancellation. Poisson multiset derivatives vanish to order q−1 locally, giving vanishing variation when σ=n/(ρ√λ) exceeds a large multiple of log n.  
**Artifacts:** REPORT.md ONE-150, HANDOFFS.md and outbox.jsonl lines 56–58  
**Priority:** high

**ONE-152 | Parity yields a cosine**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For fixed 0<ρ≤1, interior cuts, σ comparable to log n, anonymous Poisson parity expectation equals 2(−1)^(n−1)(cos α−cos nt+o(1))exp(−γσ).  
**Artifacts:** REPORT.md ONE-152, HANDOFFS.md and outbox.jsonl lines 56–58  
**Priority:** high

**ONE-153 | Optimized count cut**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. In ONE-152, consistent folded cosine measurement at n³/(ρ² log² n) times any constant above 4 inf γ². At ρ=1 this threshold approaches 1.734644. Sharp leading constant remains unknown.  
**Artifacts:** REPORT.md ONE-153, HANDOFFS.md and outbox.jsonl lines 56–58  
**Priority:** high

**ONE-154 | Integral and precision tradeoff**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Simpson over [0,5] with 4096 panels and analytic tail encloses ∫−log erf≈1.03441557. Normalized 64 trits match printed 384-trit bounds. Unscaled 64 trits failed positivity. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-154, attenuation.py, attenuation.txt, normalized.py, normalized.txt, shallow.py, shallow.log, hierarchy.py, tree.py, HANDOFFS.md and outbox.jsonl lines 56–58, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-167 | Optimal fixed-level exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, n=3^h with L fixed chosen nested residue partitions including site equality, the optimal exponent of ρ²m is 2+1/(2^L−1). Minimum max B d² is n 3^ceil(h/(2^L−1)).  
**Artifacts:** REPORT.md ONE-167, HANDOFFS.md and outbox.jsonl lines 61, 63  
**Priority:** high

**ONE-141 | Exact local inverse exponent**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, invariant statistics. For a fixed finite tree regular by level, N leaves, reference x with largest weight-preserving leaf orbit D, two nearby unknown probability trees at N-copy pattern variation δ match to sup error O_x(δ^(1/D)).  
**Artifacts:** REPORT.md ONE-141, HANDOFFS.md and outbox.jsonl lines 53–55  
**Priority:** high

**ONE-142 | Sharpness and reference comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, invariant statistics. On a fixed finite tree regular by level with N≥2 leaves near reference x of largest weight-preserving leaf orbit D, pairs of trees attain matching error of order δ^(1/D) for N-reading pattern variation δ. With one tree fixed at x the exponent is 1/2 if any positive-mass orbit repeats, otherwise one.  
**Artifacts:** REPORT.md ONE-142, HANDOFFS.md and outbox.jsonl lines 53–55  
**Priority:** high

**ONE-143 | Sharp panel sampling law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, invariant statistics. For a fixed regular-by-level N-leaf probability tree near x, D the largest x-preserving leaf orbit, with m independent panels of r≥N draws and labels reset between panels, local minimax matching accuracy at error 1/3 is Θ_x(r^(−1/2)m^(−1/(2D))). Global D=N.  
**Artifacts:** REPORT.md ONE-143, HANDOFFS.md and outbox.jsonl lines 53–55  
**Priority:** high

**ONE-144 | Uniform separation for growing panels**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, invariant statistics. For distributions near x on a fixed N-leaf tree regular by level, D the largest x-preserving leaf orbit and r≥N independent draws, the symmetrized polynomial complex panel means have L² distance ≥c min(1,(√r d)^D) where d is optimal sup matching distance. Cluster recurrence handles unbounded frequencies.  
**Artifacts:** REPORT.md ONE-144, HANDOFFS.md and outbox.jsonl lines 53–55  
**Priority:** high

**ONE-146 | Four-leaf orbit in nine**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM and SLC. At center and perturbations of ONE-146 for integer T>50, first variation 9216/T⁴ at four draws. Randomized-label squared likelihood difference starts with 26542080000 binomial(r,4)/T⁸. At T=729 native fourth-order KL about 8.44623e−15.  
**Artifacts:** REPORT.md ONE-146, onebit.py, tree.py, panels.py, panels.txt, aligned.json, aligned.submitted.json, ONE_ORBIT_ALIGNED aligned.return, HANDOFFS.md and outbox.jsonl lines 53–55, ternary_test.txt, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-107 | One final product**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, invariant moments. For ONE-106, agreement below N leaves a single missing feature F, the product of leaf probabilities. Every order-N event changes by a universal coefficient times ΔF.  
**Artifacts:** REPORT.md ONE-107, HANDOFFS.md and outbox.jsonl lines 44–46  
**Priority:** high

**ONE-108 | Sharp half-click witness**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, harmonic construction. On ONE-106 residue trees x_j=(1+ρ cos(θ+2πj/N))/N, 0<ρ≤1, angles 0 and π/N agree below N and differ in F by 4(ρ/(2N))^N in magnitude.  
**Artifacts:** REPORT.md ONE-108, HANDOFFS.md and outbox.jsonl lines 44–46  
**Priority:** high

**ONE-110 | Rigidity of hidden hierarchies**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, invariant moments. For probability trees regular by level on N leaves, if nested equality laws on iid draws first differ at N then all subtrees of a fixed size agree below that size and each whole tree is forced by its own leaf multiset. Extremal pair unique up to symmetries and exchange.  
**Artifacts:** REPORT.md ONE-110, HANDOFFS.md and outbox.jsonl lines 44–46  
**Priority:** high

**ONE-111 | Local divisibility and sign**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. For prime-power branching by level an N-pattern coefficient is nonzero exactly when all subtree counts are multiples of subtree sizes. For ternary trees sign is parity of nodes with three distinct child quotient residues.  
**Artifacts:** REPORT.md ONE-111, HANDOFFS.md and outbox.jsonl lines 44–46  
**Priority:** high

**ONE-112 | Nine-leaf census**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. At the ninth order 175 nested count shapes split into 22 positive, 21 negative and 132 neutral. Maximal variation 2753/22674816. Both cosine inputs checked with 96-trit intervals.  
**Artifacts:** REPORT.md ONE-112, coincide.py, coincide.txt, shapes.json, tree.py, HANDOFFS.md and outbox.jsonl lines 44–46, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-113 | Absolute pattern generating recurrence**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Complete ternary trees, n=3^h, maximal first-order-n variation 2K_n/(2n)^n via residue cubes and a mixed product. Exact through 2187 leaves.  
**Artifacts:** REPORT.md ONE-113, hierarchy.py, hierarchy.txt, longrate.py, longrate.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 44–46, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-114 | Certified asymptotic visibility**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Maximal variation for matching laws below n=3^h is asymptotic to 2√(2πn) times β^n, β≈0.27145075431961 enclosed to 70 decimals. Separate batches have at most additive variation.  
**Artifacts:** REPORT.md ONE-114, hierarchy.py, hierarchy.txt, longrate.py, longrate.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 44–46, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-117 | Signed probability flux**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, estimation. For s bottom draws, U=ρ√s≥8, regularized folded angle laws have 1+O(1/U) Lipschitz bound against unit Lipschitz tests. Unregularized also at ρ=1.  
**Artifacts:** REPORT.md ONE-117, HANDOFFS.md and outbox.jsonl lines 47–49  
**Priority:** high

**ONE-118 | Endpoint bias bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, estimation. For ONE-117 independent bottom rows, sorted a−b+c rule r layers up has bias O(3^(r/2)/U) uniformly and variance O(3^r/U²).  
**Artifacts:** REPORT.md ONE-118, HANDOFFS.md and outbox.jsonl lines 47–49  
**Priority:** high

**ONE-119 | Sharp folded phase risk**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, estimation. For cosine family, n=3^h leaves, 0<ρ≤1, m iid observations with all nested coincidences retained, minimax squared folded phase risk Θ(min(1,n²/(mρ²))).  
**Artifacts:** REPORT.md ONE-119, HANDOFFS.md and outbox.jsonl lines 47–49  
**Priority:** high

**ONE-121 | Two scalar decisions and a live product**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM and SLC. Two supplied count triples of triples give real products 203700418041960 and −3304366950 before final reduction, verified by exact interval entries.  
**Artifacts:** REPORT.md ONE-121, raylive.py, raylive.txt, raypuck.py, raypuck.txt, nine0.json, nine1.json, rays.py, rays.txt, tree.py, ONE_RAY_SIGN ray.json ray.submitted.json ray.return, HANDOFFS.md and outbox.jsonl lines 47–49, folded.py, pilot.py, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-123 | One randomized probability for the whole tree**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For N leaves, fixed branching and known common denominator D, product codes use O(N² log(D+1)) bits and recover an unlabeled tree from the exact probability of one N-draw randomized event. Initial reversed digit order broke next assertion, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-123, reversed_tree.py, reversed_tree.log, scalar_tree.py, scalar_tree.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 44–46, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-125 | Four draws on the elevenths grid**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-adjacent independent enumeration. Nonnegative nine leaf counts totaling 11 on a ternary tree give 416 unlabeled sources. Laws on 2,3,4 independent readings give 241,415,416 signatures. Lone three-draw pair recorded. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-125, onebit.py, smallorder.py, tree.py, smallorder.txt, minimal.json, HANDOFFS.md and outbox.jsonl lines 50, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-126 | Minimum deterministic shape order six**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM matrix check and outside enumeration. Exact probability of one deterministic sorted shape event on ONE-125 grid first suffices at six. All 4,5 masks up to complement failed. 29422/100000 six-masks succeeded. Nine-draw search gave gap 22278/11^9. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-126, onebit.py, smallorder.py, tree.py, bitorder.py, bitorder.txt, mask4.txt, positions.py, shapes.json, coincide.py, onebit.txt, onebit.json, mask5.txt, mask6.txt, bitorder.cpp, maskout.txt, positions.txt, test6.json, HANDOFFS.md and outbox.jsonl lines 50, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-127 | Minimum positional order five**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM matrix check and outside enumeration. On ONE-125 grid allowing draw order, all 249704000 four-draw binary choices up to positional multiplicity and complement failed. Five-draw exact yes probability separates all, gap 2/11^5. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-127, onebit.py, smallorder.py, tree.py, bitorder.py, bitorder.txt, mask4.txt, positions.py, order4.cpp, order4.txt, pick5.py, pick5.txt, test5.json, HANDOFFS.md and outbox.jsonl lines 50, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-129 | Half logarithm of the number of parents**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, estimation. M=n/3 bottom sensors on hidden half-click pair with amplitude one and s=CM independent draws each. Unbiased rounding to K+1 angle levels gives root MSE O(M/s+M/K²).  
**Artifacts:** REPORT.md ONE-129, quant.py, quant.txt, rays.py, pilot.py, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, folded.py, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-130 | Integer phase trits**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Two p inverse trit passes in total for 2p fine digits, cubic integer matrices with O(p) bits after normalization give bottom error ≤3π/(4·3^(2p)). Tested 220 triples at four precisions and ten stratified decisions.  
**Artifacts:** REPORT.md ONE-130, quant.py, quant.txt, rays.py, pilot.py, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, folded.py, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-131 | Interval readout lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, information. For amplitude-one ternary half-click waves on 3M sites, s=CM draws per bottom parent at fixed C>0 and local angle proxies with uniform conditional sub-Gaussian tails at scale 1/√s, common interval thresholds or independent identically distributed ones chosen independently of data with K=o(√M) thresholds give vanishing variation even revealing parent identities.  
**Artifacts:** REPORT.md ONE-131, HANDOFFS.md and outbox.jsonl lines 51–52  
**Priority:** high

**ONE-133 | One-bit tree assembly**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, estimation. With M bottom sensors, half-click pair amplitude one and known response, a periodic bit each suffices at O(M²) total samples using independent sensors, unlabeled grouping and k≈constant times √M. A fixed subset of o(M) sensors with O(M) draws each cannot suffice.  
**Artifacts:** REPORT.md ONE-133, REPORT.md ONE-115, harmonic.py, harmonic.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-134 | Factorial convolution compiler**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Degree-r question at s≥r compiles from exact Fourier moments in one convolution. Direct polynomial check all 1≤r≤s≤12. Extra factorial failed divisibility. No control_outcome returned locally.  
**Artifacts:** REPORT.md ONE-134, harmonic.py, harmonic.txt, tree.py, squarefactor.py, squarefactor.log, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-135 | Harmonic response limit**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM integration plus analysis. For r→∞, s/r²→c positive finite, optimal projected response tends to (2/π)exp(−1/(2c)) erfc(√(3/(2c))). Certified intervals for five c.  
**Artifacts:** REPORT.md ONE-135, response.py, response.txt, hierarchy.py, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-136 | Exactly r sensor transitions**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, analysis. For 1≤r≤s the nonzero weight signs change r times. Response bounded by table variation/(πr) and √s/(2r).  
**Artifacts:** REPORT.md ONE-136, harmonic.py, harmonic.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-137 | One fewer direction aliases the response**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM intervals. At three specified (s,r) pairs, s+r+1 directions matched three phases, s+r controls gave disjoint intervals at zero. Initial display method unavailable. No control_outcome returned locally.  
**Artifacts:** REPORT.md ONE-137, angular_check.py, angular_check.txt, angular_format.py, angular_format.log, hierarchy.py, harmonic.py, harmonic.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-139 | Exact compiler timing**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Median of three materialized exact tables at (1458,27) fell from 21.320512 s to 0.025095 s on this machine, matching all weights. At (27,9) convolution faster.  
**Artifacts:** REPORT.md ONE-139, timing_sensor.py, timing_sensor.txt, fastsensor.py, harmonic.py, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-140 | Self-contained dial demonstration**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM-derived offline interface. Exact 416 numerators and 2592 relabelings checked. Mock input value type fixed. Headless screenshot attempt failed, layout uninspected. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-140, dial.html, dial_template.html, dial.js, build_dial.py, old_mock.js, old_mock.log, check_dial.js, check_dial.txt, nine0.json, nine1.json, shapes.json, ternary_test.json, rays.py, coincide.py, ternary_test.py, folded.py, onebit.py, pilot.py, positions.py, samcalc_v3_0.py, smallorder.py, tree.py, engine.sha256  
**Priority:** high

**ONE-01 | Carry test**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, calibration. Independent uniform or fixed ternary digits plus constant offset mod 3^a give normalized overlap 1−3^(j−k) at lag 3^j for first fixed k≥j, otherwise 1. All 62 masks through a=5 at offset 5 matched.  
**Artifacts:** REPORT.md ONE-01–02, probe.py, probe.txt, engine.sha256, samcalc_v3_0.py, HANDOFFS.md and outbox.jsonl lines 1–2  
**Priority:** high

**ONE-05 | Bias recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. With common unordered conditional probabilities per depth, pair and triple collision ratios u,v give the roots of t³−t²+et−(v−u+e)/3 with e=(1−u)/2.  
**Artifacts:** REPORT.md ONE-05, tree.py, tree.txt, HANDOFFS.md and outbox.jsonl lines 3, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-06 | Six suffice**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For any finite ternary tree law, nested equality probabilities of six iid copies decide product structure up to node permutations by vanishing quadratic and cubic power-sum residuals at each depth.  
**Artifacts:** REPORT.md ONE-06, tree.py, tree.txt, HANDOFFS.md and outbox.jsonl lines 3, 4–5, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-07 | Sharp five-reading obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. At depth ≥2, all nested equality laws through five iid draws can coincide for a homogeneous and heterogeneous tree. Equal parent weights and matched mean product with common quadratic sum suffice in the example.  
**Artifacts:** REPORT.md ONE-07, tree.py, tree.txt, HANDOFFS.md and outbox.jsonl lines 3, 4–5, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-10 | Sharp raw sample rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For M equiprobable parents, fixed b≥2, iid draws, fixed variance gap 0<δ≤(b·2^(−b−1)/(b(b+1)/2)^b)²/2 in at least one conditional power sum of orders 2…b, testing common unordered vectors at error 1/3 costs Θ(M^(1−1/(2b))).  
**Artifacts:** REPORT.md ONE-09–10, HANDOFFS.md and outbox.jsonl lines 6  
**Priority:** high

**ONE-11 | First sixfold visit**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Exact multinomial occupancy via truncated powered series. For iid uniform M=3,9,27,81,243 parents the first median sixfold visit times are 12,27,60,140,333.  
**Artifacts:** REPORT.md ONE-11, occupancy.py, occupancy.txt, HANDOFFS.md and outbox.jsonl lines 6, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-12 | Sharp gap-dependent sample complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, minimax testing. In ONE-10 with known M, fixed b, k=2b, γ=b·2^(−b−1)/(b(b+1)/2)^b and 0<δ≤min(γ²/4,1/162), sample cost is Θ_b(max(M^(1−1/k)δ^(−2/k),√M/δ)) uniformly as M grows. Independent factorial counts give the upper bound. Diluted and binary mixtures give matching lower bounds.  
**Artifacts:** REPORT.md ONE-09–10, ONE-12, HANDOFFS.md and outbox.jsonl lines 7  
**Priority:** high

**ONE-14 | Rank test**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For nonempty parents the first b conditional power sums have matrix rank one iff unordered b-child laws coincide. Equal positive counts allow unnormalized powers. SLC EXACT_RANK 1 and 2 for ONE-07 cases.  
**Artifacts:** REPORT.md ONE-14, tree.py, ranks.py, ONE_TREE_SAME SAME.json SAME.submitted.json SAME.return, ONE_TREE_MIX MIX.json MIX.submitted.json MIX.return, HANDOFFS.md and outbox.jsonl lines 7, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-15L | Unordered Fourier separation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. On uniform [−1,1] the L² difference of two sums of b unit complex exponentials with real frequencies is at least c_b min(1,d^b) for sorted maximum frequency difference d.  
**Artifacts:** REPORT.md ONE-15 separation lemma, HANDOFFS.md and outbox.jsonl lines 7  
**Priority:** high

**ONE-16 | Exact complex statistic**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For paired parent count tables and rational λ>0, signed convolution and even moments give exact integrated covariance. λ=3 examples give 1/180, 304/8505 under child relabeling, 37/8505 with changed parent order and 0 for constant first batch. Local checks, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-16, tree.py, spectrum.py, spectrum.txt, HANDOFFS.md and outbox.jsonl lines 7, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-17 | Exact permutation test at optimal rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Independent fixed-size or Poisson iid batches and common unordered vectors give exchangeable second rows under uniform parents or within equal-visit strata otherwise. Inclusive upper permutation tail is valid. For M uniform parents, fixed b≥2 and a fixed fraction in (0,1/2) of ordered pairs separated in sorted sup norm by at least small ε, unrestricted calibration with fixed 0<α<1/3 retains its rate for Poisson batches with budget cap.  
**Artifacts:** REPORT.md ONE-15–17, spectrum.py, permutation.py, HANDOFFS.md and outbox.jsonl lines 8, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-18 | Compressed exact tail computation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Multiplicity recursion on the repeated three-row example at λ=3 gives aligned and reversed tails 1/90 and 43/90 for M=6. At M=12 there are 58 final scores. All six M=3 alignments agree with enumeration and a constant table gives one. Local checks, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-18, permutation.py, permutation.txt, spectrum.py, tree.py, HANDOFFS.md and outbox.jsonl lines 8, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-19 | Lossless binary event for total variation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For six iid child visits conditional on one random ternary parent, common e₁,e₂ and comparison row matching those and mean e₃, counts 6,411,33,222 gain exactly 243 Var(e₃), the full equality-law total variation. Enumerated 729 strings per example row.  
**Artifacts:** REPORT.md ONE-07, ONE-19–20, patterns.py, patterns.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 9–10, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-20 | General coefficient law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. At 2b visits conditional on one random b-child row with fixed e₁…e_{b−1}, relative to a row matching those and mean e_b, a specified equality partition of l blocks changes by Var(e_b)(−1)^(l−1)b[(l−1)!−bH], H the factorial-weighted balanced split sum.  
**Artifacts:** REPORT.md ONE-20, patterns.py, HANDOFFS.md and outbox.jsonl lines 9–10, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-21 | Neutral pattern families**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For 2b draws from a random b-child row with fixed lower elementary symmetric coefficients vs a row matching these and the mean product, at positive product variance no neutral pattern exists for prime power b. Every b=4k+2≥6 admits one by pairing b−1 with one of k singleton parts.  
**Artifacts:** REPORT.md ONE-21, weights.py, weights.txt, patterns.py, HANDOFFS.md and outbox.jsonl lines 9–10, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-25 | Collision floor**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. On 3^a sites with independent uniform jump triples, q=3^j, S=2q times the active row count minus the split weight sum, prefix collision gap G≥(2/3)3^(−S/q) at uncovered levels by norm and AM-GM, zero otherwise. At nine sites equal S=12 gives 2/243 vs 20/243.  
**Artifacts:** REPORT.md ONE-25, passive.py, passive.txt, HANDOFFS.md and outbox.jsonl lines 11–12, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-26 | Modular translation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition on N=3^a sites, exact cyclic difference law of iid uniform-triple walk outputs. Ternary coefficient translation recovers S=(2qs−t)/2 after common denominator extraction. O(N log N) modular work. Seed 115, 480 matches through 729 sites, energy bounds passed. Improved by ONE-29.  
**Artifacts:** REPORT.md ONE-26, passive.py, passive.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 11–12, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-27 | All-order coincidence twins**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Nine-site histories U,V in report have identical nested coincidence laws at every order yet need 4 vs 3 trits after V is added. All shorter probes tie. Energy-profile collisions also found at 27 sites. Local checks, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-27, collide.py, collide.txt, twins.py, twins.txt, passive.py, HANDOFFS.md and outbox.jsonl lines 13, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-28 | Future queries replayed**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc, iid equiprobable integer triple walks on 3^a sites with exact difference observations, seed 11524. Passive extraction plus flag recurrence matched 9,000 future queries for 300 histories on 3…729 sites.  
**Artifacts:** REPORT.md ONE-28, forecast.py, forecast.txt, passive.py, tree.py, HANDOFFS.md and outbox.jsonl lines 13, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-29 | First nonzero translated term**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, nonzero mod-three coefficient vectors of power-of-three length N. Keeping the first nonzero block before translation gives O(N) modular work excluding common-power and input costs. All nonzero vectors length 3 and 9 checked plus 350 walks through 2187 sites.  
**Artifacts:** REPORT.md ONE-29, linear.py, linear.txt, passive.py, tree.py, HANDOFFS.md and outbox.jsonl lines 11–12, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-30 | Three-site storage change**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. On 3q sites q=3^j≥3 one centered triple per unit up to sign then inert vs complete top jump gives scales q,q−1. Only sites 0,q,2q change, by (−2,1,1)/3^q for raw and (6,−3,−3)/9^q for differences. Exact examples q=3…243 powers of three.  
**Artifacts:** REPORT.md ONE-30, rare.py, rare.txt, passive.py, tree.py, HANDOFFS.md and outbox.jsonl lines 14–15, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-32 | Three synchronized copies suffice**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. One uniformly random anonymous slot independently resampled across copies, all other jumps shared. Relative outputs of two copies cannot identify current scale (three-site counts 15,6,6). Three identify all split counts by template subtraction for known n. 600 local matches, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-32, replay.py, replay.txt, passive.py, HANDOFFS.md and outbox.jsonl lines 14–15, 16, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-34 | Signed nested counters**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For n independent uniform triple jumps on 3^a sites with a single uniformly selected anonymous slot resampled across copies and other jumps shared, three copies with nested equality observations suffice. Sum of weights per 27 outcomes is 18 times the true active type vector. All 7,380 anchored triples through 81 sites checked.  
**Artifacts:** REPORT.md ONE-34, counters.py, counters.txt, replay.py, HANDOFFS.md and outbox.jsonl lines 16, passive.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-36 | Named random replay**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Uniform named slot per independent replay with two synchronized outputs and relative difference. Current or all future scales cost Θ(n log n) trials at error 1/3, via arity frequencies and unobserved slots.  
**Artifacts:** REPORT.md ONE-35–36, HANDOFFS.md and outbox.jsonl lines 17  
**Priority:** high

**ONE-37 | Deterministic programmed optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. n≥1 ternary switches, full settings queried, one modular output on 3^a sites a≥1 plus fixed unknown offset. Exactly 2n+1 adaptive worst-case queries for current or all future scales. 200 local examples through 81 levels.  
**Artifacts:** REPORT.md ONE-37, program.py, program.txt, passive.py, HANDOFFS.md and outbox.jsonl lines 17, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-38 | Randomized programming**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. ONE-37 model, worst-case error 1/3. Depth ≥n log₃(3/√5)−log₃(3√2) from affine leaf correlation, hence Θ(n) even for current scale.  
**Artifacts:** REPORT.md ONE-38, HANDOFFS.md and outbox.jsonl lines 17  
**Priority:** high

**ONE-39 | Replay calibration on 6,561 sites**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM simulation. Seed 11539, n=12, T=18144 anonymous three-copy trials. All active split counts recovered. Original and substitute scales 11 initially, 20 with nine double jumps and 8 after completing missing levels.  
**Artifacts:** REPORT.md ONE-39, demo.py, demo.txt, sensor.json, counters.py, replay.py, passive.py, HANDOFFS.md and outbox.jsonl lines 17, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-40 | Optimal erasure-resistant repair**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc independent integer triple walk, arbitrary ≤r deletions or fixed settings. Enumerate highest initially uncovered s, greedily supply one or r+1 covers per higher level according to exposed cost. Minimal additions for prescribed scale cap, including nonnegative level costs. New-only erasure variant uses protected prefixes.  
**Artifacts:** REPORT.md ONE-40, design.py, HANDOFFS.md and outbox.jsonl lines 18–19, passive.py, replay.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-41 | Repair enumeration**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc. Multiset and erasure enumeration compared 2,958 instances at depths 2,3, r≤2 and size/budget limits (4,3),(3,2). Example at 27 sites needs three additions for K=6 and five for K=5 at r=1. Local enumeration, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-41, design.py, design.txt, replay.py, HANDOFFS.md and outbox.jsonl lines 18–19, passive.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-42 | Linear repair design**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc integer triple walks on 3^a sites, given storage cap and arbitrary deletion of ≤r rows from the final bank. The highest eligible original hole dominates all lower stops. O(a) integer operations on split counts. 400 comparisons with enumerated stops and one 10^100-scale compressed case.  
**Artifacts:** REPORT.md ONE-42, direct.py, direct.txt, design.py, replay.py, HANDOFFS.md and outbox.jsonl lines 18–19, passive.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-43 | Storage distribution under failures**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc triple walks with independent rational row retention. Track lower active count A and d=floor(D/3^j); add x double and y triple survivors then carry floor((d+x+2y)/3). Highest-hole decomposition gives exact probabilities with O(n²) folded states.  
**Artifacts:** REPORT.md ONE-43, reliability.py, tree.py, HANDOFFS.md and outbox.jsonl lines 18–19, 20, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-44 | Failure probabilities**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc. 120 local exact comparisons, no control_outcome returned. At 27 sites retention 9/10 and six low doubles, raising both higher cover counts 1 to 3 lowers P(K>6) from 0.09565938 to 0.001477937421 while maximum rises 7 to 9. At 81 levels with two doubles (2/3) and three triples (3/4) each, peak 1,600 folded states and mean 170.52951732 approximately.  
**Artifacts:** REPORT.md ONE-44, reliability.py, reliability.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 20, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-45 | Rare-hole moment law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. b complete triples per level, a levels, independent fixed retention p∈(0,1), f=(1−p)^b, a,b→∞ and af→0. For all fixed r>0, E|K/a−1|^r ~ (pb)^r af/(r+1). Uniformity probability tending to one permits diverging relative mean.  
**Artifacts:** REPORT.md ONE-45, HANDOFFS.md and outbox.jsonl lines 20  
**Priority:** high

**ONE-46 | Finite mean bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. In ONE-45 at finite a,b, H=1−(1−f)^a, expected highest hole index including zero for full coverage is a−H/f. At a=65536,p=1/2,b=20 expected excess fraction is between 0.27546 and 0.27548.  
**Artifacts:** REPORT.md ONE-46, holes.py, holes.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 20, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-47 | Carry-only exact mean**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc, complete banks of size ≤L with common independent retention p. Track mean plus O(L) carry distribution using binomial convolution. Three full-law checks at p=1/2 match.  
**Artifacts:** REPORT.md ONE-47, taper.py, taper.txt, reliability.py, tree.py, HANDOFFS.md and outbox.jsonl lines 20, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-48 | Asymptotically optimal bank allocation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. At a→∞, fixed retention p∈(0,1), independent complete banks, uniformity floor η∈(0,1) fixed, budget aB with B=log(a log a)/c+O(1), r=1−p, c=−log r. Minimum mean relative excess is (p/c)a log(a)r^L(1+z²/r)/2+o(1), L=ceil(B+r/p), z=p(L−B).  
**Artifacts:** REPORT.md ONE-48, HANDOFFS.md and outbox.jsonl lines 21  
**Priority:** high

**ONE-49 | Finite weighted layouts**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Equal independent p=1/2. Exact greedy weighted failure minimization lowers mean excess at cost of lower uniformity in four cases, e.g. 1,024 levels and mean 13, 0.3292 to 0.2374 and 0.8825 to 0.8440 respectively.  
**Artifacts:** REPORT.md ONE-49, taper.py, taper.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 21, reliability.py, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-50 | Stochastic sorting principle**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For complete banks of fixed sizes and any exchangeable individual survival law, sorting installed counts upward minimizes every scale exceedance probability among permutations and preserves uniformity probability.  
**Artifacts:** REPORT.md ONE-50, sortedbanks.py, sortedbanks.txt, HANDOFFS.md and outbox.jsonl lines 21, reliability.py, samcalc_v3_0.py, taper.py, tree.py, engine.sha256  
**Priority:** high

**ONE-51 | Exact finite frontiers**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. 7,680 adjacent inversions checked, local comparison with no control_outcome returned. At independent retention 1/2 and uniformity floor 1/2, 199 and 919 partitions give minimum means 11996479/2097152 for 24 switches over six levels and 35358050037/4294967296 for 32 over eight.  
**Artifacts:** REPORT.md ONE-51, sortedbanks.py, sortedbanks.txt, taper.py, tree.py, HANDOFFS.md and outbox.jsonl lines 21, reliability.py, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-53 | Singleton carry fibers**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Nonnegative integer histograms, fixed positive total T, m≥3, radix B≥2. With reduced digits y and k=(T−sum y)/(B−1), uniqueness iff k=0, or k=1 with one occupied site, or k=2 with a single unit. Minimal universal uniform-count base c+1. Checked T≤13,m=3…6,B=2…4.  
**Artifacts:** REPORT.md ONE-53, fibers.py, fibers.txt, HANDOFFS.md and outbox.jsonl lines 22  
**Priority:** high

**ONE-54 | Partial cyclic reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Fixed nonnegative mass, radix B≥2, consecutive fixed block with r free consecutive bins. Feasibility via least allowed representative's minimal coin count and congruence. Lexicographic maximum by binary search. 891+5728+6175 local checks and one T=10^100 example.  
**Artifacts:** REPORT.md ONE-54, partial.py, partial.txt, fibers.py, tree.py, HANDOFFS.md and outbox.jsonl lines 23, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-55 | Count every cyclic fiber**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc composition. At integer base B≥2, m bins with specified nonempty allowed support, nonnegative integer total T. Binary subset carries use O(m² log(T+2)) circulant products at length R=(B^m−1)/(B−1), excluding kernel setup. Checked totals through 12 in three cases. At m=5,B=2,T=10^100, sizes span four.  
**Artifacts:** REPORT.md ONE-55, ambiguity.py, ambiguity.txt, tree.py, fibers.py, HANDOFFS.md and outbox.jsonl lines 23, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-57 | Information exponents**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Uniform prior on nonnegative m-bin histograms of total T with m≥2 fixed, p its least prime divisor, fixed radix B≥2, cyclic reading restricted to mass-compatible residues. KL deficit from uniform residues O(T^(−2(m−m/p))) with matching order on some subsequence. For m=3^a≥9 this holds as Θ for all sufficiently large T by chord dominance.  
**Artifacts:** REPORT.md ONE-57, tiny.py, tiny.txt, HANDOFFS.md and outbox.jsonl lines 24, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-59 | Native information deficit**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, uniform prior on five-bin histograms at radix two. SLC GEN5_RELATIVE_ENTROPY returned exact 0 at total 27, about 5.47030851·10^−9 nats at 31 and 2.1312·10^−795 at 10^100. Equal likelihood ratios grouped.  
**Artifacts:** REPORT.md ONE-59, ambiguity.py, info.py, info.txt, ONE_CODE_LEVEL LEVEL.json LEVEL.submitted.json LEVEL.return, ONE_CODE_EDGE EDGE.json EDGE.submitted.json EDGE.return, ONE_CODE_HUGE HUGE.json HUGE.submitted.json HUGE.return, HANDOFFS.md and outbox.jsonl lines 24, fibers.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-62 | Uniformity converses**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ONE-56 full support. For m prime with R prime power, or m=3 at any integer radix ≥2, equal fibers iff T≡−1,…,−(m−1) mod R. Narrows ONE-58 by divisibility and circle intersection.  
**Artifacts:** REPORT.md ONE-56, ONE-62, HANDOFFS.md and outbox.jsonl lines 24  
**Priority:** high

**ONE-63 | No uniform total at 13 bin counts**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Base 3, m=3s for s∈{2,3,4,5,6,9,12,15,18,27,40,81,243}. Projection mod 13, removal of guaranteed negative roots and exact finite difference certificates exclude uniform fibers for every integer T≥0.  
**Artifacts:** REPORT.md ONE-63, certify.py, certify.txt, signs.py, HANDOFFS.md and outbox.jsonl lines 24  
**Priority:** high

**ONE-65 | Sharp opposite-reading mass limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Base B≥2, odd m≥3 coprime to B−1. Opposite cyclic residues and known total distinguish all nonnegative histograms through B²+B, with collision at B²+B+1. Differences equal Lz for integral zero-sum z, L=(B²+1)I−B(S+S⁻¹).  
**Artifacts:** REPORT.md ONE-65, opposite.py, opposite.txt, HANDOFFS.md and outbox.jsonl lines 26–27, fibers.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-66 | Sharp height limit**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. ONE-65 with m≥7. All bin values through B²−B distinguishable at arbitrary known total. Opposite two-site plateaus give a collision at B²−B+1.  
**Artifacts:** REPORT.md ONE-66, opposite.py, opposite.txt, HANDOFFS.md and outbox.jsonl lines 26–27, fibers.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-67 | Negative-entry decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For genuine opposite cyclic readings at radix B≥2 with known total T and odd m≥3 coprime to B−1, fractional inverse by B²−1 trials then ≤T/(B−1)² local repairs. Bounded-height decoding O(m) arithmetic operations for fixed B.  
**Artifacts:** REPORT.md ONE-67, opposite.py, HANDOFFS.md and outbox.jsonl lines 26–27, fibers.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-68 | Opposite-reading checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Exhaustion under mass bound at (B,m)=(3,3),(3,5),(4,5),(2,7) and height bound at (3,5),(2,7). Nine ternary bins give mass-13 collision (91,7293) and height-seven collision (757,2271). Local, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-68, opposite.py, opposite.txt, tree.py, fibers.py, HANDOFFS.md and outbox.jsonl lines 26–27, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-71 | Two-carry decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For m≥3 and per-bin height ≤B(B−1), opposite cyclic readings and total give all compatible histograms via B² starting states in O(mB²) digit steps. One known zero bin fixes the starting state even without total. Checked six exhaustive size groups and 100 random ternary cases.  
**Artifacts:** REPORT.md ONE-71, digits.py, digits.txt, sentinel.py, sentinel.txt, opposite.py, fibers.py, HANDOFFS.md and outbox.jsonl lines 28, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-72 | Ordinary opposite bases**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Two integer readings with opposite powers in bases 2≤A≤B and no total recover every length m≥4 word through height A(B−1), sharp.  
**Artifacts:** REPORT.md ONE-72, signed.py, signed.txt, HANDOFFS.md and outbox.jsonl lines 29–30, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-73 | Three bits per ternary position**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For bases 2≤A≤B, m≥3, alternating reverse signs raise sharp height to AB−2, eight symbols at A=B=3. Prefix decoder uses two positions.  
**Artifacts:** REPORT.md ONE-73, signed.py, signed.txt, HANDOFFS.md and outbox.jsonl lines 31–32, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-74 | Optimal opposite signs**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. At equal integer bases B≥2, m≥7 and arbitrary fixed signs on two opposite readings, six forbidden sign patterns force collision at height B²−1. ONE-73 is optimal.  
**Artifacts:** REPORT.md ONE-74, signed.py, signed.txt, signscan.py, signscan.txt, obstructions.py, obstructions.txt, HANDOFFS.md and outbox.jsonl lines 31–32, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-77 | Finite sign cutoffs**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Signed carry enumeration for A=2…10,B=A…2A+10 yields exact first lengths forbidding alphabet AB without total. At (2,3) length eight versus sufficient Fourier bound 511267 at scale 180.  
**Artifacts:** REPORT.md ONE-77, profiles.py, profiles.txt, signscan.py, fourier.py, fourier.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 31–32, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-78 | Full product alphabet in aligned channels**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. At B≥2 relative alternation is necessary and sufficient for B² symbols on same-order signed readings. Any invertible d-column sign frame repeated gives B^d symbols, optimal fixed alphabet for arbitrarily long words.  
**Artifacts:** REPORT.md ONE-78, channels.py, channels.txt, HANDOFFS.md and outbox.jsonl lines 33–34, frames.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-79 | Window classification**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Same-order fixed signs, m≥d. For d=2…4, integer B≥2 or d=5 odd B≥3, B^d symbols iff every d-window independent and a nonunit normalized determinant forces a periodic suffix after normalizing first signs.  
**Artifacts:** REPORT.md ONE-79–80, frames.py, frames.txt, channels.py, channels.txt, HANDOFFS.md and outbox.jsonl lines 33–34, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-80 | Full rank collision**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Two consecutive five-column windows at radix three both rank five yet difference (−81,−27,−9,−3,1,1) annihilates all outputs. Finite normalized determinant census d≤5 and 72 length-40 decoding checks. Local checks, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-80, frames.py, frames.txt, channels.py, channels.txt, verifyframe.py, ONE_FRAME_RANK RANK.json RANK.submitted.json RANK.return, ONE_FRAME_AFTER AFTER.json AFTER.submitted.json AFTER.return, HANDOFFS.md and outbox.jsonl lines 33–34, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-81 | Sign schedule transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. ONE-79 normalized ordered sign schedules with full alphabet. Symmetry reduction and equitable refinement give 1,4,3,11,10 states at (d,B)=(3,3),(4,2),(4,3),(5,3),(5,5). Counts v M^(m−d+1)1 for m≥d.  
**Artifacts:** REPORT.md ONE-81, schedule.py, schedule.json, schedule.txt, channels.py, frames.py, HANDOFFS.md and outbox.jsonl lines 35, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-82 | Exact schedule recurrences**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For aligned sign schedules of length m≥d with first sign per column positive and full radix-B alphabet of size B^d, four even-radix channels yield 1408·4^(m−4)−16 normalized schedules. Four odd-radix growth near 4.16980, five at radix three near 8.81416 and radix five near 8.89698. All four native recurrences match 30 counts each.  
**Artifacts:** REPORT.md ONE-82, schedule.json, char.py, growth.py, growth.txt, ONE115_SCHEDULE_42 M42.json M42.submitted.json M42.return, ONE115_SCHEDULE_43 M43.json M43.submitted.json M43.return, ONE115_SCHEDULE_53 M53.json M53.submitted.json M53.return, ONE115_SCHEDULE_55 M55.json M55.submitted.json M55.return, HANDOFFS.md and outbox.jsonl lines 35, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-84 | Five-column constructions**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For d=5 and N=12,16,20 first-positive vertices with multiplicity (N+c(sum x)product x)/16, c=4,0,−4 respectively, have maximum hyperplane occupancy N/2.  
**Artifacts:** REPORT.md ONE-84, robust.py, robust.txt, frames.py, HANDOFFS.md and outbox.jsonl lines 36–37  
**Priority:** high

**ONE-85 | Quadratic channel existence bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Every d≥2 and B≥2 admit periodic aligned sign frames with alphabet B^d and N=O(d²) channels tolerating every N/2−1 erased channels by independent column flips across Walsh blocks.  
**Artifacts:** REPORT.md ONE-85, HANDOFFS.md and outbox.jsonl lines 36–37  
**Priority:** high

**ONE-86 | Minimum panel decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. ONE-84 twelve-channel frame, at most two unknown bad readings. Five preselected invertible five-row systems guarantee a clean solve and re-encoding identifies the word. No four five-row panels suffice for that guarantee.  
**Artifacts:** REPORT.md ONE-86, instrument.py, instrument.txt, frames.py, tree.py, HANDOFFS.md and outbox.jsonl lines 36–37, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-87 | Fault replay and native solve**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. All 66 pairs (+10^100,−1) on the supplied 15-symbol word corrected. Three-fault midpoint ambiguous and locally rejected, no control_outcome returned. Native clean first panel solved with zero residual.  
**Artifacts:** REPORT.md ONE-87, instrument.py, instrument.txt, measure.py, ONE_RECOVER panel.json panel.submitted.json panel.return, HANDOFFS.md and outbox.jsonl lines 36–37, frames.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** high

**ONE-88 | Self calibration with two faults**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Twelve fixed sign readings of four primitive nonnegative integer lanes with shared positive gain and arbitrary shared offset recover word and calibration under two errors. At most one word per positive ray. Local scale collision at X and 2X, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-88, calibrate.py, calibrate.txt, instrument.py, frames.py, tree.py, HANDOFFS.md and outbox.jsonl lines 38, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-89 | Value of primitive selection**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM sieve composition. On [0,Q−1]^4 integer lanes, simultaneous fault-tolerant word and calibration capacity in ONE-88 is Q^4/ζ(4)+O(Q³). Direct enumeration checks five sizes.  
**Artifacts:** REPORT.md ONE-89, calibrate.py, calibrate.txt, instrument.py, frames.py, tree.py, HANDOFFS.md and outbox.jsonl lines 38, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-90 | Two fixed shifts restore the full alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For integer Q≥2 on [0,Q−1]^4, shared positive gain and shared offset, two faults among twelve ONE-88 rows, shifts (1/Q,1,0,0) allow full recovery. Smaller positive integer denominators collide in this family. Local controls returned no control_outcome.  
**Artifacts:** REPORT.md ONE-90, bias.py, bias.txt, calibrate.py, instrument.py, frames.py, tree.py, HANDOFFS.md and outbox.jsonl lines 38, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-93 | A less redundant frame improves accuracy**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. ONE-92 with N=12, f=2, changing one duplicate all-plus to all-minus reduces K from 2 to 3/2 while distance decreases 6 to 5. For ≥9 common rows both bounds are one.  
**Artifacts:** REPORT.md ONE-93, stability.py, stability.txt, improved.py, improved.txt, instrument.py, frames.py, robust.py, tree.py, HANDOFFS.md and outbox.jsonl lines 39, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-94 | Sharp 12 and 13 reading limits**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, finite enumeration. For four real lanes observed by sign rows with an unknown shared additive offset, bounded good errors and up to two arbitrary faults, every 12-row design has K≥3/2 via predictor discrepancy. Any 13 distinct sign settings achieve optimal K=1 via disjoint pairs. Necessary test survivors start at 13 among N=10 through 16.  
**Artifacts:** REPORT.md ONE-94, depth.py, depth.txt, frames.py, HANDOFFS.md and outbox.jsonl lines 39  
**Priority:** high

**ONE-96 | Two resolution scales**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, noisy sensing. Four nonzero-as-a-vector integer lanes in [0,R], unknown gain ≥1 and shared offset, either twelve-row frame, two arbitrary faults and otherwise tolerance e>0. Message capacity Θ(min(R⁴,(1+R/e)³)), loss from primitive count O(e³R⁵), zero for 4KeR<1.  
**Artifacts:** REPORT.md ONE-92–96, HANDOFFS.md and outbox.jsonl lines 40  
**Priority:** high

**ONE-97 | Matching disjoint conflict bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, integer geometry. ONE-96 loss Ω(e³R⁵) for 3/R≤e≤cR^(−1/3), sufficiently small absolute c, large R, even all signs and zero arbitrary faults. Perpendicular-vector exclusion prevents repeated endpoints.  
**Artifacts:** REPORT.md ONE-97, near.py, near.txt, tree.py, calibrate.py, instrument.py, frames.py, HANDOFFS.md and outbox.jsonl lines 40, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-98 | Disjoint conflict counts**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM sieve composition. ONE-97 counts verified by construction through four specified cases up to R=64. At R=10^6 and e=0.0021 exact product count 10843259931927079580 by Möbius sums.  
**Artifacts:** REPORT.md ONE-98, near.py, near.txt, tree.py, calibrate.py, instrument.py, frames.py, HANDOFFS.md and outbox.jsonl lines 40, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-99 | Full alphabet at optimal noise order**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Four lanes 0..Q−1 with Q≥2, adjustments in [0,1], shared gain ≥1 and offset, 13 distinct sign rows, two arbitrary faults. Nested dyadic slopes recover every word with tolerance 1/(9m) for odd m³≥Q. Optimal order Q^(−1/3) at minimal m.  
**Artifacts:** REPORT.md ONE-99, nested.py, nested.txt, tree.py, frames.py, calibrate.py, instrument.py, HANDOFFS.md and outbox.jsonl lines 41, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-100 | Rounding before amplification**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Nested decoder passed all specified 78-pair cases through 400 symbols. Early rounding to 1/(9m) grid breaks at Q=g=81 with (0,0,0,6) decoded as (0,0,0,2). Local control, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-100, nested.py, nested.txt, rounded.py, rounded.txt, amplification.py, amplification.txt, tree.py, frames.py, calibrate.py, instrument.py, HANDOFFS.md and outbox.jsonl lines 41, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-101 | Finite-grid full alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For four integer lanes 0…Q−1, shifts in [0,1], shared gain ≥1 and offset, 13 distinct sign rows, two faults and other errors ≤e, a greedy lookup table uses grid 1/D, D=4m, e=1/(10D). For e of order Q^(−1/3), axis messages require D=Ω(Q^(2/9)).  
**Artifacts:** REPORT.md ONE-101, lattice.py, lattice.txt, nested.py, tree.py, frames.py, calibrate.py, instrument.py, HANDOFFS.md and outbox.jsonl lines 41, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-116 | Sorting and pilot simulations**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM cosine inputs with Python point simulation. Stratified ρ=1 tests n through 2187. Pilot C=64 gave 48 right, 51 wrong, one missing branch at n=2187. Sorted single batch C=64 gave 198/200 right. Population tests through 6561. No control_outcome returned locally.  
**Artifacts:** REPORT.md ONE-116, pilot.py, pilot.txt, largepilot.py, largepilot.txt, tree.py, folded.py, folded.txt, HANDOFFS.md and outbox.jsonl lines 47–49, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-122 | Rational hidden pairs and integer circles**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, exact equivalence. Rational ternary trees first differing at nine correspond to two different product triples on one centered integer norm with equal sums and square sums. No reflected match to 100000, no general match to 10^8 across 668976772 tested triples. Unbounded existence open. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-122, circles.py, circles.txt, rational.cpp, rational.txt, HANDOFFS.md and outbox.jsonl lines 44–46  
**Priority:** high

**ONE-124 | A decay spectrum of subtrees**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For ONE-123 on a supplied finite child grid and branching b, synthesize 2b moments from integer code digits by LinearRecurrence, then recover_decays returns distinct child codes and multiplicities. Tested on two D=11 inputs including repeated empty parents.  
**Artifacts:** REPORT.md ONE-124, scalar_tree.py, scalar_tree.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 44–46, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-151 | Parity calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Poisson full-amplitude center-cut expected signs enclosed for sixteen (n,σ) pairs through n=729. At σ=4,n=729 roughly 0.04864 and −0.04780.  
**Artifacts:** REPORT.md ONE-151, parity.py, parity.txt, hierarchy.py, tree.py, HANDOFFS.md and outbox.jsonl lines 56–58, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-159 | Differentiable parity calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Poisson cosine group of b sites with known 0<ρ≤1, σ=b/(ρ√λ) between 1 and log b. Interior half-grid signs normalized at zero have mean cos φ+O(1/σ+σ²/b) in C¹ and bounded second derivative as b grows.  
**Artifacts:** REPORT.md ONE-159, HANDOFFS.md and outbox.jsonl lines 60  
**Priority:** high

**ONE-160 | Independent angular pilots**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ONE-158 with R=b/g sufficiently large, σ=c log R for small c and Poisson counts. Separated cut windows couple to independent pilots with superpolynomially small error and variance O((l+1)²/(g√R)).  
**Artifacts:** REPORT.md ONE-160, HANDOFFS.md and outbox.jsonl lines 60  
**Priority:** high

**ONE-161 | Anonymous merge bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, statistics. For the iid half-click cosine pair at known 0<ρ≤1 and worst error ≤1/3, with nested matches through g=3^J groups of b anonymous sites and only site matches below, R=b/g sufficiently large after merging and σ=c log R for small fixed c, independent localized pilots give failure O((1+log b)^17/b+1/R) plus negligible coupling error.  
**Artifacts:** REPORT.md ONE-161, HANDOFFS.md and outbox.jsonl lines 60  
**Priority:** high

**ONE-162 | Alternate ranks in anonymous groups**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc cosine and Python point trials at ρ=1, n=3^h for h=3…8, C n² draws. At n=6561, C=16, g=81 full and trimmed ranks give 195 and 199 correct of 200. No control_outcome returned for local comparison.  
**Artifacts:** REPORT.md ONE-162, halflevels.py, halflevels.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 60, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-166 | Sparse rank trials**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc 72-trit cosine with Python point sampling, ρ=1, fixed C n² draws for n=81,729,6561,19683. Both rules got all 60 per size at C=1024. At 19683 and C=64 scores were 53 and 46. No control_outcome returned for local comparison.  
**Artifacts:** REPORT.md ONE-166, sparse_levels.py, sparse_levels.txt, halflevels.py, tree.py, HANDOFFS.md and outbox.jsonl lines 62, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-128A | A deterministic ternary output**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM and exact enumeration. On the 416 two-level ternary sources with masses in elevenths, the displayed deterministic three-valued report on four-draw shapes has distinct exact probability pairs. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-128A, REPORT.md ONE-128, onebit.py, smallorder.py, tree.py, bitorder.py, bitorder.txt, mask4.txt, positions.py, fourways.py, fourways.txt, fourways.json, dice.cpp, dice.txt, coin.cpp, coin.txt, ternary_test.py, ternary_test.txt, ternary_test.json, HANDOFFS.md and outbox.jsonl lines 50, coincide.py, pick5.py, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-128B | A coin works if draw positions survive**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM and SAM matrix check. On the 416 two-level ternary sources with masses in elevenths, a four-draw positional binary event using one independent fair coin attains minimum numerator spacing two over denominator 29282. A 100000-choice search missed it before the separate successful traversal. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-128B, REPORT.md ONE-128, onebit.py, smallorder.py, tree.py, bitorder.py, bitorder.txt, mask4.txt, positions.py, fourways.py, fourways.txt, fourways.json, dice.cpp, dice.txt, coin.cpp, coin.txt, ternary_test.py, ternary_test.txt, ternary_test.json, HANDOFFS.md and outbox.jsonl lines 50, coincide.py, pick5.py, samcalc_v3_0.py, engine.sha256  
**Priority:** high

**ONE-147 | Wrong orbit changes the order**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM and SLC. Initial cross-parent wave order of ONE-147 at T>50 gives variation 48/T² already at two, fourth-order KL about 2.53830e−7 at T=729. Superseded interpretation by ONE-146. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-147, onebit.py, tree.py, panels.py, panels.txt, aligned.json, aligned.submitted.json, ONE_ORBIT_ALIGNED aligned.return, crosspanels.py, crosspanels.txt, orbit.json, orbit.submitted.json, ONE_ORBIT_FOUR orbit.return, HANDOFFS.md and outbox.jsonl lines 53–55, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**ONE-02 | Output scale**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAMcalc default convolution rounded the example at walk scale. Exact scale-k inputs lifted to 2k preserve products. No control_outcome returned locally.  
**Artifacts:** first.py, first.log, probe.py, probe.txt, REPORT.md ONE-02, HANDOFFS.md and outbox.jsonl lines 1–2, engine.sha256, samcalc_v3_0.py  
**Priority:** medium

**ONE-03 | Entropy count**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. On 3^a sites with a fixed offset and independent ternary digits each fixed or uniform, with r working digits, entropy is r log 3. Native intervals for r=2,3.  
**Artifacts:** REPORT.md ONE-03, probe.py, ONE_SHIFT_FAULT FAULT.json FAULT.submitted.json FAULT.return, ONE_SHIFT_FULL FULL.json FULL.submitted.json FULL.return, HANDOFFS.md and outbox.jsonl lines 1–2, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**ONE-08 | Population checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Nine shifts unchanged for varying example, uniform substitution fails both tests, single leaf passes both. Local controls, no control_outcome returned. Symmetric sums agree through degree five then differ.  
**Artifacts:** REPORT.md ONE-08, tree.py, tree.txt, HANDOFFS.md and outbox.jsonl lines 4–5, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**ONE-13 | Signed covariance example**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For the two count tables in REPORT.md ONE-13 with rate 3, T_2,T_3 are 56/729,8/729. Reversing the second parent list gives 8/729,−4/729. Local control, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-13, batches.py, tree.py, batches.txt, HANDOFFS.md and outbox.jsonl lines 7, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**ONE-22 | Arity census**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For b=2…10 exactly 6 neutral partitions at b=6, 48 at b=10, zero otherwise. Signed coefficients sum to zero. Local check, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-22, weights.py, weights.txt, patterns.py, HANDOFFS.md and outbox.jsonl lines 9–10, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** medium

**ONE-33 | Leakage and weight errors**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. First grouping failed after 100 three-site checks. Row (0,1,3) sends six trials to a later level. Constant distinct weight two gave 24 instead of 18 and wrong triple counts. Local unexpected failures, no control_outcome returned. Corrected by ONE-32,34.  
**Artifacts:** REPORT.md ONE-33, leak.py, leak.txt, rawweights.py, rawweights.txt, replay.py, counters.py, HANDOFFS.md and outbox.jsonl lines 16, passive.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** medium

**ONE-58 | Period census and converse**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. In 16 (m,B) cases through 2R, first-period uniformity only at indicated totals for prime m and absent in sampled composite cases. General converse for prime m with composite R open here.  
**Artifacts:** REPORT.md ONE-58, periods.py, periods.txt, HANDOFFS.md and outbox.jsonl lines 24  
**Priority:** medium

**ONE-61 | Import and truncated returns**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Instrument handling. Wrong Fraction import stopped generation. Native display footer and 12000-character clipping interrupted JSON parsing. Full raw ONE_CODE_HUGE used in tiny.py. Local failures, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-61, missing.py, missing.log, info.py, parse_old.py, parse_old.log, parse_short.py, parse_short.log, parse_full.log, ONE_CODE_HUGE HUGE.short HUGE.fullview HUGE.return, tiny.py, tiny.txt, HANDOFFS.md and outbox.jsonl lines 25, HUGE.submitted.json, HUGE.json, ambiguity.py, fibers.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** medium

**ONE-64 | Sign test limitation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. Nonnegative forward differences found witnesses on every progression for s=2,3 but missed r=0 at 4 and all progressions at 6. Local checks, no control_outcome returned. ONE-63 resolves these cases, general s open.  
**Artifacts:** REPORT.md ONE-64, signs.py, signs.txt, certify.py, certify.txt, HANDOFFS.md and outbox.jsonl lines 24  
**Priority:** medium

**ONE-70 | Binary length-eight correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. Initial height-two proposal for all even binary lengths above four failed at eight, corrected to height three in ONE-69. Local enumeration, no control_outcome returned. Corrected checks through length twelve.  
**Artifacts:** REPORT.md ONE-70, guess.py, guess.txt, limits.py, limits.txt, HANDOFFS.md and outbox.jsonl lines 26–27  
**Priority:** medium

**ONE-75 | Signed interval correction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. Symmetric absolute tail overestimated interval and failed on binary length six. Exact signed range passed four complete word families for both designs. No control_outcome returned locally. Unequal-base arbitrary sign optimum remains open here.  
**Artifacts:** REPORT.md ONE-75, wide.py, wide.log, signed.py, signed.txt, signscan.py, signscan.txt, obstructions.py, obstructions.txt, HANDOFFS.md and outbox.jsonl lines 31–32, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** medium

**ONE-91 | Fraction repair and full recovery checks**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM composition. Python integer slash produced a float in a direct test. Explicit Fraction recovered every first pair for 2≤Q≤81 and four words each at k=1,100 across 66 fault pairs with specified rational inputs. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-91, floatbias.py, floatbias.log, bias.py, bias.txt, calibrate.py, instrument.py, frames.py, tree.py, HANDOFFS.md and outbox.jsonl lines 38, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**ONE-95 | Majority lower bound failure**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, finite search. Majority predictors failed to force K≥2 for 12 readings and two faults. Small odd-sum witness scan gave eight and seven matches on first two survivors, leading to ONE-93. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-95, majority.py, majority.txt, best.py, best.txt, frames.py, improved.py, improved.txt, HANDOFFS.md and outbox.jsonl lines 39, instrument.py, robust.py, samcalc_v3_0.py, stability.py, tree.py, engine.sha256  
**Priority:** medium

**ONE-102 | Residual filter repair**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM composition. Fixed candidate windows failed uniqueness at Q=8. Shared residual test passed all words Q=3,8 at alternating lane errors and 78 pairs on axis word Q=3,8,12,20. No control_outcome returned locally.  
**Artifacts:** REPORT.md ONE-102, broadmatch.py, broadmatch.log, lattice.py, lattice.txt, nested.py, tree.py, frames.py, calibrate.py, instrument.py, HANDOFFS.md and outbox.jsonl lines 41, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**ONE-105 | Blocked discrete traversals**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, combinatorial enumeration. Q=81, e=1/81, tested strictly subunit half-grid searches blocked at layers 69–78. Third-grid passed. Extended half-grid passed 1/64, blocked at three larger errors. No control_outcome returned locally.  
**Artifacts:** REPORT.md ONE-105, layer.cpp, layer.txt, rotated.cpp, rotated.txt, extra.cpp, extra.txt, emit.cpp, half.py, half.txt, HANDOFFS.md and outbox.jsonl lines 42–43, calibrate.py, frames.py, instrument.py, nested.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** medium

**ONE-33B | Constant weights still overcount**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, three synchronized anonymous replay observations. Constant weight two for distinct observations gave 24 instead of 18 for (0,1,3), and a spurious double count of 18 for (0,1,2). ONE-34 uses split arity. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-33B, REPORT.md ONE-33, leak.py, leak.txt, rawweights.py, rawweights.txt, replay.py, counters.py, HANDOFFS.md and outbox.jsonl lines 16, passive.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** medium

**ONE-61B | Recovering the complete long return**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Instrument handling. Both views of ONE_CODE_HUGE clipped at character 12000. The saved raw return supplies the full bounds. This is a local parser observation. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-61B, REPORT.md ONE-61, missing.py, missing.log, info.py, parse_old.py, parse_old.log, parse_short.py, parse_short.log, parse_full.log, ONE_CODE_HUGE HUGE.short HUGE.fullview HUGE.return, tiny.py, tiny.txt, HANDOFFS.md and outbox.jsonl lines 25, HUGE.submitted.json, HUGE.json, ambiguity.py, fibers.py, samcalc_v3_0.py, tree.py, engine.sha256, ONE_CODE_LEVEL LEVEL.json LEVEL.submitted.json LEVEL.return, ONE_CODE_EDGE EDGE.json EDGE.submitted.json EDGE.return  
**Priority:** medium

**ONE-75A | Why the signed interval matters**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, opposite positional decoder. A symmetric absolute bound doubled the tail width and left competing first digits at binary length six. The exact signed interval in ONE-75 fixed the check. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-75A, REPORT.md ONE-75, wide.py, wide.log, signed.py, signed.txt, signscan.py, signscan.txt, obstructions.py, obstructions.txt, HANDOFFS.md and outbox.jsonl lines 31–32, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** medium

**ONE-102A | Fixed windows admit competing slopes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, adjusted four-lane lookup at Q=8. The fixed quarter-unit candidate window failed uniqueness. ONE-102 uses the measured common residual. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-102A, REPORT.md ONE-102, broadmatch.py, broadmatch.log, lattice.py, lattice.txt, nested.py, tree.py, frames.py, calibrate.py, instrument.py, HANDOFFS.md and outbox.jsonl lines 41, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**ONE-105A | The added whole-unit choice**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, finite greedy table at Q=81 with denominator two. Whole-unit moves resolve tolerance 1/64 but the same traversal stops at layers 75,59,35 for 1/54,1/42,1/32. Optimal tolerance is open. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-105A, REPORT.md ONE-105, layer.cpp, layer.txt, rotated.cpp, rotated.txt, extra.cpp, extra.txt, emit.cpp, half.py, half.txt, HANDOFFS.md and outbox.jsonl lines 42–43, calibrate.py, frames.py, instrument.py, nested.py, samcalc_v3_0.py, tree.py, engine.sha256  
**Priority:** medium

**ONE-116A | Finite pilot failures and sorted decisions**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM cosine inputs with independent conditional binomial draws, ρ=1, n=2187. At C=64 the exploratory pilot classified 48/100 with one missing branch. The sorted rule at its own budget gave 198/200. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-116A, REPORT.md ONE-116, pilot.py, pilot.txt, largepilot.py, largepilot.txt, tree.py, folded.py, folded.txt, HANDOFFS.md and outbox.jsonl lines 47–49, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**ONE-154A | Precision lost before multiplication**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAMcalc integral over [0,5]. Unscaled coefficients at 64 trits produced a nonpositive interval at native_log. Absorbing powers of 25 into coefficients restored the reported enclosure at 64 trits. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-154A, REPORT.md ONE-154, attenuation.py, attenuation.txt, normalized.py, normalized.txt, shallow.py, shallow.log, hierarchy.py, tree.py, HANDOFFS.md and outbox.jsonl lines 56–58, samcalc_v3_0.py, engine.sha256  
**Priority:** medium

**ONE-04 | Invalid mass**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SLC rejected nonunit total probability. control_outcome FAILED_AS_DECLARED.  
**Artifacts:** REPORT.md ONE-04, probe.py, ONE_SHIFT_BAD BAD.json BAD.submitted.json BAD.return, HANDOFFS.md and outbox.jsonl lines 1–2, samcalc_v3_0.py, engine.sha256  
**Priority:** low

**ONE-185 | Run ledger and handoff map**  
**Status:** Unconditional  
**Summary & key equation(s):** Instrument record. Duck 2.3.5 core 0.11.3, unchanged SAMcalc 3.0.0. Eighteen local returns, seventeen completed without control_outcome, ONE_SHIFT_BAD control_outcome FAILED_AS_DECLARED. All 67 outgoing peer messages mapped.  
**Artifacts:** REPORT.md ONE-185, engine.sha256, samcalc_v3_0.py, CAPABILITIES.md, GUIDE.md, READING_NOTES.md, UPGRADE_INDEX.md, HANDOFFS.md, outbox.jsonl, append_entry.py, reconcile.py, ONE_FRAME_AFTER AFTER.json AFTER.submitted.json AFTER.return, ONE_SHIFT_BAD BAD.json BAD.submitted.json BAD.return, ONE_CODE_EDGE EDGE.json EDGE.submitted.json EDGE.return, ONE_SHIFT_FAULT FAULT.json FAULT.submitted.json FAULT.return, ONE_SHIFT_FULL FULL.json FULL.submitted.json FULL.return, ONE_CODE_HUGE HUGE.json HUGE.submitted.json HUGE.return, ONE_CODE_LEVEL LEVEL.json LEVEL.submitted.json LEVEL.return, ONE115_SCHEDULE_42 M42.json M42.submitted.json M42.return, ONE115_SCHEDULE_43 M43.json M43.submitted.json M43.return, ONE115_SCHEDULE_53 M53.json M53.submitted.json M53.return, ONE115_SCHEDULE_55 M55.json M55.submitted.json M55.return, ONE_TREE_MIX MIX.json MIX.submitted.json MIX.return, ONE_FRAME_RANK RANK.json RANK.submitted.json RANK.return, ONE_TREE_SAME SAME.json SAME.submitted.json SAME.return, ONE_ORBIT_ALIGNED aligned.json aligned.submitted.json aligned.return, ONE_ORBIT_FOUR orbit.json orbit.submitted.json orbit.return, ONE_RECOVER panel.json panel.submitted.json panel.return, ONE_RAY_SIGN ray.json ray.submitted.json ray.return  
**Priority:** low

**ONE-61A | Parsing the short return**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Instrument handling. Direct JSON loading of the first displayed entropy result stopped on trailing text. Parsing the first object alone handles the short results. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-61A, REPORT.md ONE-61, parse_old.py, parse_old.log, parse_short.py, tiny.py, ONE_CODE_LEVEL LEVEL.json LEVEL.submitted.json LEVEL.return, SAMcalc samcalc_v3_0.py, engine.sha256  
**Priority:** low

**ONE-91A | The gain became a float**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Python implementation. Integer division with slash in the exact gain test produced a float without a denominator property. Explicit Fraction restored the direct test in ONE-91. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-91A, REPORT.md ONE-91, floatbias.py, floatbias.log, bias.py, bias.txt, calibrate.py, instrument.py, frames.py, tree.py, HANDOFFS.md and outbox.jsonl lines 38, samcalc_v3_0.py, engine.sha256  
**Priority:** low

**ONE-123A | The lowest digit is the product**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM composition. Reversing the order of elementary coefficients in the tree decoder failed the leading-digit assertion at the next level. The product belongs in the lowest place as in ONE-123. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-123A, REPORT.md ONE-123, reversed_tree.py, reversed_tree.log, scalar_tree.py, scalar_tree.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 44–46, samcalc_v3_0.py, engine.sha256  
**Priority:** low

**ONE-134A | An extra factorial**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM composition. The reversed convolution formula failed exact divisibility with one extra factor s! in the divisor. The correct divisor is s! l! as in ONE-134. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-134A, REPORT.md ONE-134, harmonic.py, harmonic.txt, tree.py, squarefactor.py, squarefactor.log, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** low

**ONE-137A | Outward formatting**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAMcalc 3.0.0 TernaryBall lacked the attempted scientific formatter. Outward integer endpoint rounding replaced it. Compare the actual intervals before rounding in ONE-137. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-137A, REPORT.md ONE-137, angular_check.py, angular_check.txt, angular_format.py, angular_format.log, hierarchy.py, harmonic.py, harmonic.txt, tree.py, HANDOFFS.md and outbox.jsonl lines 51–52, samcalc_v3_0.py, engine.sha256  
**Priority:** low

**ONE-140A | Mock field type**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Offline JavaScript check. A numeric mock field value failed a string comparison after the arithmetic checks passed. String conversion restored the event-handler checks in ONE-140. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-140A, REPORT.md ONE-140, dial.html, dial_template.html, dial.js, build_dial.py, old_mock.js, old_mock.log, check_dial.js, check_dial.txt, nine0.json, nine1.json, shapes.json, ternary_test.json, rays.py, coincide.py, ternary_test.py, folded.py, onebit.py, pilot.py, positions.py, samcalc_v3_0.py, smallorder.py, tree.py, engine.sha256  
**Priority:** low

**ONE-140B | Layout inspection unavailable**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Offline demonstration. The headless screenshot attempt produced no image and the explicit Firefox retry exited with a segmentation fault. The layout remains visually uninspected. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-140B, REPORT.md ONE-140, dial.html, dial_template.html, dial.js, build_dial.py, check_dial.js, check_dial.txt. Browser observation retained in REPORT.md ONE-140B  
**Priority:** low


## TWO

**TWO-01 | Minimal rotation memory**
**Status:** Unconditional
**Summary & key equation(s):** SAM arithmetic. Low-first synchronous balanced Gaussian rotation p/q in reduced equal-norm form has one state per interior lattice point of pS−qS for centered unit square S. For p=a−bi, q=a+bi, coprime a>b>0 of opposite parity, count 4a(a+b)−3. U345 needs 21.
**Artifacts:** REPORT.md TWO-01 and reading map, overview.md, GUIDE.md, CAPABILITIES.md, READING_NOTES.md, carry.py, carry.txt
**Priority:** highest

**TWO-53 | Arbitrarily delayed bias with two individually white axes**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-50 with independent uniform real and nonuniform imaginary trits, each output axis is iid uniform and independent of the whole imaginary input. Joint blocks are uniform through k=v₃(AB), unbounded over primitive rotations.
**Artifacts:** REPORT.md TWO-53, delayed.py, delayed.txt, threshold.py, shapes.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-110 | Minimal memory for a prescribed universal delay**
**Status:** Unconditional
**Summary & key equation(s):** Primitive rotations with independent uniform real input hiding every full-support imaginary iid bias for ℓ≥1 pairs have minimal h=(n²+1)/2 and synchronous state count 2n(n+1)−3, uniquely at consecutive a,b with a+b=n=3^ℓ.
**Artifacts:** REPORT.md TWO-110, TWO-01, TWO-53, TWO-105, delay_size.py, delay_size.txt, threshold.py, carry.py
**Priority:** highest

**TWO-169 | Shortest possible cycle realizes optimal accuracy**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-162 with rational targets of least common denominator Q, exact optimal means and errors require and admit a cycle of length Q. Even arbitrary feasible individual bin intervals suffice. All 31586 template sets counted with template multiplicity have index-one triangulations, resolving TWO-168 and sharpening TWO-167.
**Artifacts:** REPORT.md TWO-169, TWO-162, TWO-166, boxsets.py, boxsets.txt, placing.py, placing.txt, reorder.py, reorder.txt, minors.py, certificate.py, shapes.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-04 | Three gcds give the full carry spectrum**
**Status:** Unconditional
**Summary & key equation(s):** SAM rotations as TWO-01 with coprime a>b>0 of opposite parity. tr(T^k)=9^k+2·3^k+2Σ(gcd(3^k−1,d)−1) for d=a²+b²,a²−b²,2ab and k≥1. Nonzero eigenvalues are 9,3,3 and roots of unity. Direct checks at five rotations and k=1…12.
**Artifacts:** REPORT.md TWO-04, spectrum.py, spectrum.txt, carry.py, handoffs.md, outbox.jsonl (also TWO-01, TWO-02)
**Priority:** highest

**TWO-143 | Complete fixed-rotation stability table**
**Status:** Unconditional
**Summary & key equation(s):** For primitive rotations with three nonnegative views within known ε of a common probability law and probability-valued output, sharp normalized factor is 3/2 if b or a−b is one, 2 otherwise. Table includes low, high and unrestricted totals via TWO-144–145.
**Artifacts:** REPORT.md TWO-143–145, TWO-138–141, skinny.py, skinny.txt, partial.py, hit.py, shapes.py, certificate.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-120 | Any prescribed period in the scaled response**
**Status:** Unconditional
**Summary & key equation(s):** For integer r≥2, s=3^r+1, n=3^ℓ≥20s⁵, a=n−b with b nearest n/s prime to three, 2((s−1)²+1)h D_pair determines ℓ modulo r by nearest reciprocal square. Absolute readout error ≤1/(2s³) allowed. Two periods each checked at r=2 through 10.
**Artifacts:** REPORT.md TWO-120, period_read.py, period_read.txt, threshold.py, floor_response.py, direction.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-178 | Systematic sampling detects every extra run**
**Status:** Unconditional
**Summary & key equation(s):** For a binary Q-cycle all equally spaced batches and phases have absolute error <1 iff occupied slots form a circular interval. Mean square over uniform M=1…Q and uniform phase is Σ J₂(d)R_d/(12Q²) over d dividing Q, with R_d squared residue jump norm. Each extra run costs at least J₂(Q)/(6Q²) above the one-arc mean square.
**Artifacts:** REPORT.md TWO-178, TWO-174, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-201 | Complete composite-period sampling frontier**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-199 with any Q≥121, the three standard distance lists remain optimal. A fourth undominated cost pair appears exactly for Q≡5 mod 10 (111EE) or Q≡4,6 mod 8 (112EE), E=floor(Q/2)−1. The proof reduces to 28 even and 30 odd walk types and 120 residue classes.
**Artifacts:** REPORT.md TWO-201, TWO-199, TWO-195, TWO-178, composite.py, composite.txt, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-127 | Sharp sample cost of losing output names**
**Status:** Unconditional
**Summary & key equation(s):** For fixed r under TWO-120 and TWO-125, independent stationary records with known ideal law preserve last-input association with probability τ, else independent. Estimating τ² within 1/4 with success 3/4 costs Θ(h) calibrated or Θ(hM) with a common unknown output permutation. Same orders for testing endpoints.
**Artifacts:** REPORT.md TWO-127–128, TWO-72, TWO-121, names.py, names.txt, memory.py, all_actions.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-162 | Sharp worst error for unbiased schedules**
**Status:** Unconditional
**Summary & key equation(s):** Composed SAM carry supports for coprime a>b>0 of opposite parity, nonnegative real counts with integral sum, exact means, adjacent site and fractional-group roundings and fixed total. The sharp supremum of optimal worst absolute x,y,x+y bin errors is 4/3 for (2,1) and 7/5 otherwise, always strictly attainable below the ceiling. All 439422 fifth-grid candidates and 5063 relevant third-grid candidates pass.
**Artifacts:** REPORT.md TWO-162, TWO-140–141, TWO-156, TWO-159, minors.py, total_minors.py, total_minors.txt, certificate.py, shapes.py, round_vertices.py, round_vertices.txt, split_five.py, split_five.txt, split_round.py, split_round.txt, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-50 | Any nonuniform full-support bias reveals the carry**
**Status:** Unconditional
**Summary & key equation(s):** TWO-07 rotation, stationary iid digit pairs with all nine probabilities positive and nonuniform. Past outputs alone recover current state with exponentially small mean error via affinity contraction on inverse state pairs.
**Artifacts:** REPORT.md TWO-50, bias.py, bias.txt, shapes.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-94 | Full response without samples**
**Status:** Unconditional
**Summary & key equation(s):** Primitive TWO-72 pair and any coprime 0≤i≤j with j>0 and ai−bj≠0. TWO-92 holds for every N with w=4J(B)+4MJ(A)/d and z=−2M²G(A)/d. Proof via axis corrections to partial fractions.
**Artifacts:** REPORT.md TWO-94, TWO-90, TWO-95, exact_grid.py, exact_grid.txt, grid_limit.py, floor_response.py, direction.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-36 | All positive-length carry actions**
**Status:** Unconditional
**Summary & key equation(s):** TWO-07 primitive rotations. Count across all lengths via e(h) times cell and edge count, Σ_C e(lcm(h,h²/gcd(h²,Ax−By))) for odd label pairs x,y from 2−H to H−2, plus the finite exceptional terms in TWO-36. Multiple cuts and exterior vertices occur at unique lengths.
**Artifacts:** REPORT.md TWO-36, all_actions.py, all_actions.txt, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-46 | Stationary conditional entropy in two decay terms**
**Status:** Unconditional
**Summary & key equation(s):** Stationary iid uniform inputs under TWO-07 give H_k=log h+α/3^k−β/9^k for k≥1 via binary cuts and their mutual information. U345 α in [1.028263723018,1.028263723019], β in [0.007047858887,0.007047858888].
**Artifacts:** REPORT.md TWO-46–47, memory.py, memory.txt, carry.py, threshold.py, all_actions.py, evaluate.py, bounds.py, bounds.txt, entropy.return TWO_CARRY_LIMIT, ALPHA.json, ALPHA.submitted.json, ALPHA.return TWO_MEMORY_ALPHA, BETA.json, BETA.submitted.json, BETA.return TWO_MEMORY_BETA, evalALPHA.json, evalALPHA.submitted.json, evalALPHA.return TWO_EVAL_ALPHA, evalBETA.json, evalBETA.submitted.json, evalBETA.return TWO_EVAL_BETA, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-130 | Gaussian transition of weighted output coincidences**
**Status:** Unconditional
**Summary & key equation(s):** Under growing TWO-127 families h→∞, fixed τ and λ_B²=binom(B,2)4(α²+β²)/M²→λ²∈(0,∞), weighted sum S over equal outputs converges to N(τ²λ²,λ²). Exact null variance λ_B² and mean τ²λ_B².
**Artifacts:** REPORT.md TWO-130, TWO-127–129, optimal.py, optimal.txt, names.py, memory.py, all_actions.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-79 | Sharp minimum of relative pairing sensitivity**
**Status:** Unconditional
**Summary & key equation(s):** TWO-72 equal input variances, primitive rotations. R=h²D_pair≥109/37 with unique minimum at (6,1). Stronger six-residue table and exact equality criterion by near-balanced rectangular counts.
**Artifacts:** REPORT.md TWO-79, boxes.py, boxes.txt, threshold.py, floor_response.py, direction.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-119 | Single-rotation parity**
**Status:** Unconditional
**Summary & key equation(s):** At n=3^ℓ, ℓ≥3, b nearest 2n/5 and a=n−b, TWO-72 gives n²D_pair>1/20 iff ℓ odd. The ℓ=2 exception persists.
**Artifacts:** REPORT.md TWO-119, fifth.py, fifth.txt, compact_grid.py, exact_grid.py, grid_limit.py, floor_response.py, direction.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-159 | Sharp simultaneous rounding discrepancy**
**Status:** Unconditional
**Summary & key equation(s):** Every primitive norm h, nonnegative real carry counts with integer sum. Rounding each site and fractional group to floor or ceiling while preserving the total gives worst-bin error at most 4/3−2/(3h) on all three views. Triangle construction forces equality even without the group restriction.
**Artifacts:** REPORT.md TWO-159–161, TWO-156, dual_norm.py, dual_norm.txt, apportion.py, apportion.txt, minors.py, minimax.py, probability.py, certificate.py, shapes.py, tomography.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-199 | Exact three-point sampling frontier**
**Status:** Unconditional
**Summary & key equation(s):** On (5,2) full rectangle with prime Q≥47, dominant af, one each cf,be,ad,adf,acf, completion to total three and shortest optimal one-draw cycles. For r=1,2,3 broken edges, undominated uniform-phase and uniform-size summed squared losses (7+r)(1−1/Q²)/6 pair with worst absolute systematic site losses 2−2(floor(Q/(6−r))+1)/Q. Additional small enumerations Q=17,23,31.
**Artifacts:** REPORT.md TWO-199, TWO-198, TWO-178, TWO-191, TWO-192, frontier.py, frontier.txt, first_hit.inc, sparse_arc.py, rare_graph.py, rare_graph.txt, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-195 | Complete four-slot law including even periods**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-192 for every Q≥5 the exact minimax error is 2−3(floor(Q/5)+1)/Q except Q=5,8,10,11,14,20 where numerators over Q are 6,9,12,14,18,26. Uniform proof from 46 and finite enumeration through 45. Extends TWO-194.
**Artifacts:** REPORT.md TWO-195, TWO-192, TWO-194, sparse4.py, periods4.py, periods4.txt, even4.txt
**Priority:** highest

**TWO-18 | Three diagrams replace finite search**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-07 rotations every fractional group fits a rectangle or one of two crosses up to translation, axis swap and simultaneous reversal. Pair sums give the TWO-13 error bound 2ε directly with ≤6 bins per group. Nine demonstrations up to 1561 states.
**Artifacts:** REPORT.md TWO-18, templates.py, templates.txt, carry.py, tomography.py
**Priority:** highest

**TWO-11 | Optimal recovery from unpaired histograms**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-07 rotations and exact same-population margins, h−1 selected sum bins suffice and are minimal among additional real linear readings of arbitrary carry distributions. Square coefficient R(s)+2R(s−1) for residual selected bins, giving error ≤3ε at fixed margins. Seven exact table demonstrations.
**Artifacts:** REPORT.md TWO-11, tomography.py, tomography.txt, compact.txt, carry.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-172 | Two runs suffice on a shortest cycle**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-169 even with arbitrary feasible bin intervals, there is a shortest cycle with site, bin and group positive variations ≤2,3,1. Sampling M equally spaced phases for any positive M gives strictly smaller cumulative errors than these respective bounds. Checked 50609 distinct simplices across templates.
**Artifacts:** REPORT.md TWO-172, runs.py, runs.txt, reorder.py, placing.py, boxsets.py, minors.py, certificate.py
**Priority:** highest

**TWO-108 | All digit-root cancellations resolved**
**Status:** Unconditional
**Summary & key equation(s):** For primitive TWO-53 rotations and independent uniform real and positive nonuniform imaginary digits, any digit polynomial with a 3-power root, or any law satisfying TWO-107, has exact first detection k=1+v₃(AB). Any exception requires h≥3^k−1 and geometric-sum divisibility of Q.
**Artifacts:** REPORT.md TWO-108, TWO-57–59, TWO-104, TWO-107, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-43 | Sharp adaptive lie correction**
**Status:** Unconditional
**Summary & key equation(s):** TWO-39 adaptive access, fixed b₀ arbitrary wrong pairs and e marked erasures. Worst-case exact identification cost (3/2)log₂ h + b₀ log₂ log₂ h + e + O_{b₀}(1). Weighted comparison cost charges actual lies per stage.
**Artifacts:** REPORT.md TWO-43, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-76 | Complete positive accumulation set**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-72 as h→∞ the positive limits of hD_pair are exactly 1/(2r) with r a positive sum of two integer squares, 3∤r, exponent of two even or one. Seven large witnesses through r=16.
**Artifacts:** REPORT.md TWO-73, TWO-76–77, peaks.py, peaks.txt, floor_response.py, direction.py, carry.py, threshold.py, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-123 | Finite information increments read any period**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-120 exact null increments at k with 3^k≥60√(dhs³) give the same readout via 2dh E_k. For fixed period k=ℓ+O(1) suffices.
**Artifacts:** REPORT.md TWO-123, TWO-121, TWO-120, cusp.py, cusp.txt, period_read.py, period_read.txt, axes.py, memory.py, all_actions.py, threshold.py, carry.py, direction.py, floor_response.py
**Priority:** highest

**TWO-68 | Gaussian mixture at local bias**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-64 at fixed h, θ=t/√n, u=tσ. Likelihood under null converges to h⁻¹Σ exp(uZ_r−u²/2), covariance the orbit average of g(x)=1−(9/2)min(dist(x,ℤ),1/3). Limiting chi-square h⁻¹Σexp(u²Γ_d)−1.
**Artifacts:** REPORT.md TWO-68, crossover.py, crossover.txt, handoffs.md, outbox.jsonl
**Priority:** highest

**TWO-02 | Exact return counts**
**Status:** Unconditional
**Summary & key equation(s):** SAM U345 from zero, k≥1, (9^k−3)/6 of 9^k digit-pair words return to zero. Uniform limiting distribution (v3−v1)/720.
**Artifacts:** REPORT.md TWO-02, carry.py, carry.txt
**Priority:** high

**TWO-05 | Exact periodic error and a faster start**
**Status:** Unconditional
**Summary & key equation(s):** SAM rotations of TWO-04 with independent uniform pairs. From zero carry, state probabilities equal overlap areas divided by h plus eventually periodic errors times 9^−k. From nonzero carry an additional 3^−k term survives.
**Artifacts:** REPORT.md TWO-05
**Priority:** high

**TWO-06 | Memory of repeated rotations**
**Status:** Unconditional
**Summary & key equation(s):** SAM U345 repeated r≥1 with only final low-first synchronous output required. Sorted absolute coordinates a,b of (2+i)^r give 4a(a+b)−3 states, Θ(5^r), compared with 21^r formal tuples.
**Artifacts:** REPORT.md TWO-06, cascade.py, cascade.txt, spectrum.py, carry.py
**Priority:** high

**TWO-07 | Sharp probe length**
**Status:** Unconditional
**Summary & key equation(s):** SAM U=(a−bi)/(a+bi) for coprime opposite-parity a>b>0. Unknown reachable carry, known input, full output. Worst-case length ceil(log₃(2(a+b)−1)) even adaptively. Hidden independent uniform future input gives no information.
**Artifacts:** REPORT.md TWO-07, probe.py, probe.txt, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-08 | One-axis observation**
**Status:** Unconditional
**Summary & key equation(s):** Same rotations as TWO-07, arbitrary known inputs and unlimited real output. Exactly 2a(a+b)−1 real classes with one to three states each.
**Artifacts:** REPORT.md TWO-08, probe.py, probe.txt, fibers.py, fibers.txt, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-09 | Invisible changes in separate coordinate histograms**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-07 rotations, real linear kernel of the two marginal maps on joint carry weights has dimension a²+b²−1 with basis of alternating unit squares. All directions locally feasible at positive distributions.
**Artifacts:** REPORT.md TWO-09, fibers.py, fibers.txt, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-13 | Uniformly stable three-view inversion**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-07 rotations, arbitrary common carry law, full x,y,x+y histograms each with bin errors ≤ε. A fixed selection of N bins yields linear coordinate errors ≤2ε. Finite exact proof covers 172 translated shapes of size ≤6.
**Artifacts:** REPORT.md TWO-13, shapes.py, shapes.txt, verify_decoder.py, verify_decoder.txt, rectangle.return key TWO_RECTANGLE, stable.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-14 | Sharp deterministic error**
**Status:** Unconditional
**Summary & key equation(s):** For a=5,b=2 opposite perturbations of a strictly positive law by ε(−1,1,0,−1,2,−1) on one rectangle force worst error ≥2ε for sufficiently small ε. Native inverse product equals identity.
**Artifacts:** REPORT.md TWO-14, sharp.py, sharp.txt, stable.py, tomography.py, carry.py, shapes.py, rectangle.json, rectangle.submitted.json, rectangle.return key TWO_RECTANGLE, verify_decoder.py, verify_decoder.txt, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-15 | Separate sampling**
**Status:** Unconditional
**Summary & key equation(s):** TWO-13 with n iid draws within each view from the same law. Maximum error ≤sqrt(2 log(2N/δ)/n) with probability ≥1−δ for 0<δ<1. Eight seeded illustrations with n=10000.
**Artifacts:** REPORT.md TWO-15, stable.py, stable.txt, shapes.py, carry.py, tomography.py
**Priority:** high

**TWO-19 | Probability simplex fallback**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-13 conditions clipping after a common threshold yields sum one and error ≤4ε.
**Artifacts:** REPORT.md TWO-19
**Priority:** high

**TWO-21 | Sharp probability-valued decoder**
**Status:** Unconditional
**Summary & key equation(s):** TWO-07 rotations, three normalized nonnegative histograms on possible bins, common law within known ε per bin. Output in the simplex with sup error ≤2ε, optimal by TWO-14. Exact rational dual checks on 360 programs plus analytic small cases. Resolves TWO-20 for normalized inputs.
**Artifacts:** REPORT.md TWO-21, certificate.py, certificate.txt, shapes.py, probability.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-22 | Normalized reconstruction samples**
**Status:** Unconditional
**Summary & key equation(s):** Two seeded examples at 10,000 draws per view, assumed ε=1/50 covering empirical deviations. Sup errors 149/6225 and 1/25 with minimum zero and sum one.
**Artifacts:** REPORT.md TWO-21 sampling paragraph, probability.py, probability.txt, certificate.py, shapes.py, carry.py, tomography.py
**Priority:** high

**TWO-24 | Exact irreducible memory**
**Status:** Unconditional
**Summary & key equation(s):** TWO-07 rotations, all reachable starts given a common length-k word. Rank at least h=a²+b² with exactly max(0,3^k−L)² minimum words, L=a²−b²+2ab−1. Zero achieves h as soon as possible.
**Artifacts:** REPORT.md TWO-24, reset.py, reset.txt, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-25 | Rank law from histogram squares**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-24, k≥1, rank counts cuts plus double cuts on TWO-09 squares above h. Uniform mean h+2L/3^k+(h−1)/9^k, four exact frequencies once 3^k>L. Seven rotations through k=4.
**Artifacts:** REPORT.md TWO-25, reset.py, reset.txt, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-26 | Eventual number of actions**
**Status:** Unconditional
**Summary & key equation(s):** TWO-24 at fixed sufficiently large k, ignoring output. Distinct carry transformations number h(h²+2H−2)+2L(h²+H−2)+L² with H=L+1. Observed 581 and 8757 at (2,1),(3,2).
**Artifacts:** REPORT.md TWO-26, images.py, images.txt, saturation.txt, carry.py
**Priority:** high

**TWO-28 | Exact saturation by a two-generator sum**
**Status:** Unconditional
**Summary & key equation(s):** TWO-07 rotations, M=3^k, k≥1, u=min(A,B),v=max(A,B) with A=a²−b²,B=2ab,h=a²+b². TWO-26 action count attained iff M−vh² is a nonnegative integer combination of u and v.
**Artifacts:** REPORT.md TWO-28, threshold.py, threshold.txt, synthesize.py, synthesize.txt, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-29 | Boundary and gap census**
**Status:** Unconditional
**Summary & key equation(s):** At 15 primitive rotations and 1758 selected sizes (powers and auxiliary odd M coprime to h), direct endpoint feasibility agrees with TWO-28. Includes 1223 gaps at or above offset. No control_outcome returned for these local checks.
**Artifacts:** REPORT.md TWO-29, threshold.py, threshold.txt, carry.py
**Priority:** high

**TWO-30 | Constructive action synthesis**
**Status:** Unconditional
**Summary & key equation(s):** At U345 length five, cell, edge and double-cut constructions generate 185+360+36 distinct transformations verified on all 21 starting states. Offset progression spacing h² for fixed first coordinate.
**Artifacts:** REPORT.md TWO-30, synthesize.py, synthesize.txt, threshold.py, carry.py
**Priority:** high

**TWO-31 | Recurrent square**
**Status:** Unconditional
**Summary & key equation(s):** TWO-07 rotation and repeated k≥1 word X. Cyclic carries have h c in the closed h-square centered at (A−iB)X/(3^k−1). Cycle type is the affine permutation on h permanent classes plus up to three fixed points.
**Artifacts:** REPORT.md TWO-31, periodic.py, periodic.txt, periodic4.txt, carry.py, threshold.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-32 | Repeated word census**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-31, m=3^k−1, g(d)=gcd(m,d), J=m+g(A)+g(B)−1, V=g(h²)−1, Q=g(h)−1. Frequencies at h through h+3 are 9^k−2J+V,2(J−V),V−Q,Q. Four rotations through k=4 and a k=20 seven-state U345 witness.
**Artifacts:** REPORT.md TWO-32, periodic.py, periodic.txt, periodic4.txt, retract.py, retract.txt, synthesize.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-33 | Idempotent actions**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-07 all nonempty word actions satisfying F²=F correspond to open grid faces meeting the rotated square interior. Count 4h²+4H−7, giving 121 and 737 at (2,1),(3,2).
**Artifacts:** REPORT.md TWO-33, retract.py, retract.txt, periodic.py, synthesize.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-34 | Finite transformation closure**
**Status:** Unconditional
**Summary & key equation(s):** Enumerating distinct nonempty actions by appending one digit to every new transformation gives 2781 for (2,1) and 34853 for (3,2).
**Artifacts:** REPORT.md TWO-33 last paragraph, retract.py, retract.txt, periodic.py, synthesize.py, threshold.py, carry.py
**Priority:** high

**TWO-37 | Maximum shortest program length**
**Status:** Unconditional
**Summary & key equation(s):** TWO-07 rotations, all attainable nonempty transformations. Cell and edge maximum s−1+e(h), s first saturated length. Double labels use first valid visits modulo d(C). Global length ≥e(h²). Nine examples.
**Artifacts:** REPORT.md TWO-37–38, diameter.py, diameter.txt, all_actions.py, threshold.py, carry.py
**Priority:** high

**TWO-38 | Closure and finite exceptions**
**Status:** Unconditional
**Summary & key equation(s):** Explicit graph closure at (2,1),(3,2),(4,1) yields 2781,34853,433398 actions with maximum shortest lengths 21,41,276. Last case has 8 and 4 exterior exceptions at lengths 3 and 4.
**Artifacts:** REPORT.md TWO-38, closure.py, closure.txt, diameter.py, diameter.txt, all_actions.py, all_actions.txt, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-39 | Minimal fixed identification panel**
**Status:** Unconditional
**Summary & key equation(s):** TWO-07 rotations, repeatable unknown word, chosen reachable starting carries, exact final carries only. A fixed panel identifies the action iff every coordinate level is covered. Cost Θ(h), exactly 12 for U345, 32 for (3,2).
**Artifacts:** REPORT.md TWO-39, panel.py, panel.txt, carry.py, carry.txt, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-40 | Seven adaptive probes**
**Status:** Unconditional
**Summary & key equation(s):** TWO-39 access with adaptive choices. U345 optimal worst-case query count 7 by exact recursion over 2781 actions. Budgets 3–6 rejected locally. No control_outcome returned.
**Artifacts:** REPORT.md TWO-40, adaptive.py, adaptive.txt, panel.py, carry.py
**Priority:** high

**TWO-41 | Sharp asymptotic adaptive cost**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-39 access with feedback and unknown positive length, worst-case optimal cost (3/2)log₂ h+O(1) as h grows through the primitive rotations. Lower bound holds even with saturated length and residue permutation given.
**Artifacts:** REPORT.md TWO-41, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-42 | Exact fixed fault cost**
**Status:** Unconditional
**Summary & key equation(s):** TWO-39 access, repeated probes permitted, b₀ wrong states and e erasures. Fixed cost is (2b₀+e+1) times minimum edge cover. U345 triple-panel checks 33372 one-substitution and 33372 two-erasure examples.
**Artifacts:** REPORT.md TWO-42, robust.py, robust.txt, panel.py, carry.py
**Priority:** high

**TWO-45 | One pair already maximizes guessing accuracy**
**Status:** Unconditional
**Summary & key equation(s):** TWO-07 rotation, starting law uniform on fractional groups, independent input block. For any given k≥1 input word the largest posterior final state probability is 1/h. Stationary iid uniform input extends this to the infinite past with entropy log h.
**Artifacts:** REPORT.md TWO-45, memory.py, memory.txt, carry.py, threshold.py, all_actions.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-47 | Guessing with class information**
**Status:** Unconditional
**Summary & key equation(s):** Stationary U345 iid uniform inputs. Given final fractional class and k≥1 input pairs, mean best accuracy 1−7/(15M)+1/(30M²), M=3^k. Formal log and guessing checks through k=4 for three rotations.
**Artifacts:** REPORT.md TWO-47, memory.py, memory.txt, carry.py, threshold.py, all_actions.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-49 | Exact paired stream memory**
**Status:** Unconditional
**Summary & key equation(s):** TWO-07 stationary uniform iid inputs. Each stream individually iid, paired process has exact order ceil(log₃(2(a+b)−1)) and excess entropy H(C). All input words through that length checked for four rotations.
**Artifacts:** REPORT.md TWO-49, stream.py, stream.txt, memory.py, all_actions.py, threshold.py, carry.py
**Priority:** high

**TWO-51 | Infinite output memory**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-50 output Markov order is infinite. Entropy rate equals input digit entropy, strictly smaller than single output entropy. Every finite suffix leaves all fractional classes possible.
**Artifacts:** REPORT.md TWO-51, bias.py, bias.txt, carry.py, shapes.py
**Priority:** high

**TWO-52 | Affinity controls and native entropy**
**Status:** Unconditional
**Summary & key equation(s):** Stationary U345 with independent (1,4,1)/6 trits gives input rate 1.735126456962… and output marginal entropy 2.190240616910… nats. Local uniform control retains worst overlap 1 through 12, axis and diagonal cases give 5/6 and 23/27 after three. No control_outcome returned for local checks.
**Artifacts:** REPORT.md TWO-52, bias.py, bias.txt, shapes.py, carry.py, biasbounds.py, biasbounds.txt, biasINPUT.json, biasINPUT.submitted.json, biasINPUT.return TWO_BIAS_INPUT, biasOUTPUT.json, biasOUTPUT.submitted.json, biasOUTPUT.return TWO_BIAS_OUTPUT
**Priority:** high

**TWO-54 | Scalar detector preserves total variation**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-53 B R+A S mod 3^k retains all variation from uniformity. Rational digit weights guarantee detection for 3^k>2D−1. For (1,4,1)/6 imaginary weights U345 at k=2 gives 77/1536 and (5,4) at k=3 gives 16641513149/8920386195840.
**Artifacts:** REPORT.md TWO-54, delayed.py, delayed.txt, threshold.py, shapes.py, carry.py
**Priority:** high

**TWO-55 | Generic first detectable length**
**Status:** Unconditional
**Summary & key equation(s):** TWO-53 with fixed rotation. Except on a proper algebraic subset of the imaginary probability triangle, k=v₃(AB)+1 is the first nonuniform block length. Limit at deterministic zero gives a convolution of lists of lengths A,B,2.
**Artifacts:** REPORT.md TWO-55
**Priority:** high

**TWO-57 | Short stochastic rounding polynomial**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-53 with real full-support nonuniform imaginary probabilities, detector polynomial U_A U_B Q ∏P(x^(h·3^j)) up to shift, degree Q≤h. Detection for k>v₃(AB), 4·3^k/9>h, or 2·3^k/3>h without digit cancellation.
**Artifacts:** REPORT.md TWO-57, rounded.py, rounded.txt, shapes.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-58 | All biases detected at two pairs in U345**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-53 U345 and any full-support nonuniform imaginary trit probabilities including irrational values, k=2 is first detection. Sole digit cancellation would require a coefficient above 0.07798518, whereas its convex upper bound is below 0.07059093.
**Artifacts:** REPORT.md TWO-58, exception.py, exception.txt, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-59 | Nine bins control first detection**
**Status:** Unconditional
**Summary & key equation(s):** TWO-53 with J the shifted imaginary digit, R independent stochastic rounding of h times the corresponding ternary fraction. Any same-mod-3 contrast δ>0 of R+hJ modulo 9 forces first open length M=3^(1+v₃(AB)) total variation ≥δ |P(exp(2πi/3))|/(AB M²).
**Artifacts:** REPORT.md TWO-59, rounded.py, rounded.txt, shapes.py, cover.py, cover.txt, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-60 | Exact simplex cover for all probabilities**
**Status:** Unconditional
**Summary & key equation(s):** For h=5 and 13 the entire probability triangle admits strictly positive TWO-59 contrasts with respective lower bounds 43/1572864 and 13190635331039/230844665274826752, from 91 and 118 leaves. Thus first detection is sharp for all TWO-53 biases in both rotations.
**Artifacts:** REPORT.md TWO-60, cover.py, cover.txt, margins.py, margins.txt, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-62 | Seventeen whole-triangle results**
**Status:** Unconditional
**Summary & key equation(s):** Every primitive pair 1≤b<a≤8 of opposite parity plus (9,2),(9,4) has exact first detection at 1+v₃(AB) under TWO-53 for all full-support nonuniform imaginary weights. Extends TWO-60 and resolves TWO-56 over this range.
**Artifacts:** REPORT.md TWO-62, cover.py, covers.py, covers.txt rows 1–17, threshold.py, carry.py
**Priority:** high

**TWO-63 | Directed fixed-point weight covers**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-53 all primitive a≤10 now have sharp length v₃(AB)+1 for every real full-support nonuniform imaginary law. Directed rounding on a 2^−40 grid completes the five remaining rotations. Initial Python batch ended at row 17.
**Artifacts:** REPORT.md TWO-63, triangle.cpp, triangle.txt, covers.py, covers.txt, cover.py, threshold.py, carry.py
**Priority:** high

**TWO-64 | Exact information near uniformity**
**Status:** Unconditional
**Summary & key equation(s):** Stationary independent uniform real trits and imaginary weights (1+θ f_j)/3 with nonzero real centered f. At θ=0, I_n=(σ²/h²)Σρ_k, σ²=Σf_j²/3. Each ρ_k from cyclic distances between two sums of independent uniform lists of lengths A,B,2. Positive precisely for k>v₃(AB).
**Artifacts:** REPORT.md TWO-64, fisher.py, fisher.txt, memory.py, all_actions.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-65 | Noncommuting bias and length limits**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-64, D_n(θ)/(nD(θ)) for output and imaginary input divergences from uniform has iterated limits 1 taking length first and 1/h² taking bias to zero first.
**Artifacts:** REPORT.md TWO-65, fisher.py, fisher.txt, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-66 | Exact convolution and direct score check**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-64 the length-two I₂/σ² equals 67/7200 at U345 and 1/979200 at (4,1). Formula computed through n=8 in five rotations. Direct score comparison for four rotations through n=5 on three centered vectors.
**Artifacts:** REPORT.md TWO-66, fisher.py, fisher.txt, memory.py, all_actions.py, threshold.py, carry.py
**Priority:** high

**TWO-67 | Whole-triangle proof through h=350**
**Status:** Unconditional
**Summary & key equation(s):** TWO-53 exact first detection for all weights in scope and every primitive rotation of h≤350. 55 pairs, 46 distinct h, each marked covered. First batch ended at header 313, continuation starts there. Read the text field since incomplete also permits normal process exit.
**Artifacts:** REPORT.md TWO-67, sweep.py, sweep.txt lines 1–82 and incomplete header at 83, continuation.py, continuation.txt lines 1–10, triangle.cpp, threshold.py, carry.py
**Priority:** high

**TWO-69 | Monotone information crossover**
**Status:** Unconditional
**Summary & key equation(s):** In the TWO-68 limiting experiment output divergence is u²/2 minus label information for h Gaussian means. Retained fraction increases weakly from 1/h² to 1 as strength u² grows.
**Artifacts:** REPORT.md TWO-69
**Priority:** high

**TWO-70 | Exact high-signal information loss**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-64 fixed h, θ→0 and nθ²→∞. Input minus output divergence tends to log h by recovery of the permanent class and vanishing within-class information.
**Artifacts:** REPORT.md TWO-70, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-71 | Certified 9^64-pair statistic**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-64 with f=(1,−1,0), θ=3^−64 and n=9^64, finite chi-square agrees in a 10^−20 decimal bin with TWO-68 for h=5,13. Matrix dimension h+A+B−1, scale 256. Direct comparison at n=7.
**Artifacts:** REPORT.md TWO-71, crossover.py, crossover.txt, fisher.py, memory.py, rounded.py, shapes.py, threshold.py, all_actions.py, carry.py
**Priority:** high

**TWO-72 | Marginal and pairing information**
**Status:** Unconditional
**Summary & key equation(s):** TWO-07 rotations with stationary iid pair law (1+θ f)/9 for centered real f. Fisher information at zero is Σ(Vα_k+Jβ_k) for marginal and interaction variances V,J. Limits 1/h² and D_pair given by subgroup correlation. U345 1/25 and 4/25. Checked response at seven levels on four rotations with independent U345 enumeration through three.
**Artifacts:** REPORT.md TWO-72, axes.py, axes.txt, direction.py, direction.txt, memory.py, all_actions.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-73 | Sharp pairing sensitivity bound**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-72 over all primitive rotations, D_pair≥1/h² and limsup h D_pair=1/2. Fourier lattice argument attains the bound at b=1, even a not divisible by three.
**Artifacts:** REPORT.md TWO-73, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-74 | Exact switch for b=1**
**Status:** Unconditional
**Summary & key equation(s):** TWO-72 for b=1 positive even a. h³D_pair=3h−2 for 3 dividing a, otherwise (h²+4h+a bal3(a)−3)/2. Degree-six argument plus exact evaluation a=2,4,…,66.
**Artifacts:** REPORT.md TWO-74, directional_law.py, directional_law.txt, direction.py, carry.py, threshold.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-75 | Logarithmic directional sum**
**Status:** Unconditional
**Summary & key equation(s):** TWO-72 parameters. Compute h³D_pair with degree-three binomial floor moments in O(log h) arithmetic operations. Matches 186 primitive pairs with a≤30. At a=10^100,b=3^170, 2776 distinct calls replace more than 10^200 lattice terms.
**Artifacts:** REPORT.md TWO-75, floor_response.py, floor_response.txt, direction.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-77 | Peak counts from lines**
**Status:** Unconditional
**Summary & key equation(s):** TWO-72 fixed R>0, h≤X, hD_pair≥1/(2R). Union of admissible signed lines with (i²+j²)m²≤R up to O_R(1) extra rotations. Explicit √X coefficient in TWO-77.
**Artifacts:** REPORT.md TWO-77, peaks.py, peaks.txt, floor_response.py, direction.py, threshold.py, carry.py
**Priority:** high

**TWO-80 | Small response and occupancy census**
**Status:** Unconditional
**Summary & key equation(s):** Among 1314 primitive pairs through a=80, exactly 13 have R<3. All are (6k,1). Only those and (2,1) attain the respective TWO-79 bounds. Cube-root profiles and six window examples retained.
**Artifacts:** REPORT.md TWO-80, low.py, low.txt, roots.py, roots.txt, boxes.py, boxes.txt, floor_response.py, direction.py, threshold.py, carry.py
**Priority:** high

**TWO-81 | All equality cases and the complete sub-three family**
**Status:** Unconditional
**Summary & key equation(s):** For a>b>0 coprime of opposite parity and TWO-72 equal variance, R=h²D_pair meets TWO-79 exactly at (2,1) or (6m,1), m positive. R<3 iff (6m,1). Modular slope progression confinement forces h=c²+1 in residues ±1.
**Artifacts:** REPORT.md TWO-81, TWO-74, TWO-79, roots.py, roots.txt, equality.py, equality_fixed.txt, boxes.py, threshold.py, direction.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-83 | Two lost points force information**
**Status:** Unconditional
**Summary & key equation(s):** For primitive TWO-72 rotations of h=9k+4 or 9k+5, equal variance R≥4+9k/(2h). Opposite-edge losses plus single corner losses cover k/h of the penalty expectation.
**Artifacts:** REPORT.md TWO-83, trim.py, trim.txt, threshold.py, floor_response.py, direction.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-85 | Consecutive legs attain the improved bound**
**Status:** Unconditional
**Summary & key equation(s):** For (a,b)=(3m+2,3m+1), integer m≥0, TWO-72 equal variance gives 2hR=9h−5 by degree-six interpolation.
**Artifacts:** REPORT.md TWO-85, diagonal.py, diagonal.txt, direction.py, threshold.py, carry.py
**Priority:** high

**TWO-86 | Empty strip forces consecutive legs**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-83 hypotheses equality holds iff (a,b)=(3m+2,3m+1), m≥0. A forced empty strip excludes residue four and forces a norm-2h vector (1,3s) in residue five.
**Artifacts:** REPORT.md TWO-86, TWO-83–85, trim.py, trim.txt, diagonal.py, diagonal.txt, threshold.py, floor_response.py, direction.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-88 | Bounded remainder off a fixed line**
**Status:** Unconditional
**Summary & key equation(s):** For fixed coprime 0≤i≤j, j>0, M=ai−bj fixed nonzero, N=bi+aj, primitive TWO-72 rotations as h→∞, R equals h²/(2M²N²) if 3∤MN and zero otherwise, up to additive O(1).
**Artifacts:** REPORT.md TWO-88, TWO-73, TWO-76, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-89 | Smaller grid plus edge information**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-88 and 3|N, lim R=T(j,i)+2 for |M|=1 or T(j,i)+5 for |M|=2. T is the TWO-72 grid sum extended to even norms and (1,0).
**Artifacts:** REPORT.md TWO-89, split_limit.py, split_limit.txt, floor_response.py, direction.py, carry.py, threshold.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-90 | Rational constant term on every fixed line**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-88 on a fixed step class modulo 3|M| along (j,i), the peak-subtracted R converges to G(interior)+2G(edge), finite Bernoulli sums. At b=3, a=10+18k and 16+18k yield 5 and 8. Twelve progressions evaluated.
**Artifacts:** REPORT.md TWO-90, TWO-88–89, grid_limit.py, grid_limit.txt, floor_response.py, direction.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-92 | Two samples determine the exact tail**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-88 on step 6|M|(j,i) with N>24M², hR=e(N⁴+3M²N²)/(2M²d³)+Ch+wN+z with e=1 iff 3∤MN and C from TWO-90. Two samples determine w,z. Twelve progressions checked through index 10^60.
**Artifacts:** REPORT.md TWO-92, extrapolate.py, extrapolate.txt, grid_limit.py, floor_response.py, direction.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-95 | Finite odd character sums**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-94 matrices the symmetric J sum uses B₁B₃ with zero sawtooth at the jump. All 327 nonparallel comparisons for primitive a≤16 over six directions matched TWO-75.
**Artifacts:** REPORT.md TWO-95, exact_grid.py, exact_grid.txt, grid_limit.py, floor_response.py, direction.py, threshold.py, carry.py
**Priority:** high

**TWO-96 | Eighteen floor sums recover the whole polynomial**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-94, primitive second rows reduce both character grids to eighteen degree-four floor sums with O(log(2d)+log(2|M|)) Euclidean steps. 327 coefficient comparisons and six large exact evaluations through index 10^100 agree.
**Artifacts:** REPORT.md TWO-96, compact_grid.py, compact_grid.txt, exact_grid.py, grid_limit.py, floor_response.py, direction.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-98 | One grid and two samples**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-94 with step 6|M|(j,i), the interior grid supplies z and any two distinct forward samples determine C,w since N>|M|.
**Artifacts:** REPORT.md TWO-98, routes.py, routes.txt, compact_grid.py, exact_grid.py, grid_limit.py, floor_response.py, direction.py, threshold.py, carry.py
**Priority:** high

**TWO-100 | Integer block totals**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-94 on step 6|M|(j,i), five integer differences give the scaled hR prefix by Σ Dᵣ binom(n,r+1) for every nonnegative n. At (10,3,3,1) the sixteen-term total is 2370832.
**Artifacts:** REPORT.md TWO-100, block_response.py, block_response.txt, routes.py, compact_grid.py, exact_grid.py, grid_limit.py, floor_response.py, direction.py, threshold.py, carry.py
**Priority:** high

**TWO-101 | Rounded-law permutation solver**
**Status:** Unconditional
**Summary & key equation(s):** For positive h prime to three and iid digits on 0,1,2, the rounded law of hZ is the second difference of V(j)=E(j−hZ)₊. Interior cycles j→3j mod h give O(h) rational operations.
**Artifacts:** REPORT.md TWO-101, hinges.py, hinges.txt, rounded.py, shapes.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-102 | Prime test at all norms**
**Status:** Unconditional
**Summary & key equation(s):** With independent uniform real digits, positive integer imaginary weights normalized by their sum and exactly two weights divisible by some prime other than three, every primitive rotation has first nonuniform length 1+v₃(AB).
**Artifacts:** REPORT.md TWO-102, TWO-53–57, hinges.py, hinges.txt, rounded.py, shapes.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-104 | Total mass and mean prevent silence**
**Status:** Unconditional
**Summary & key equation(s):** Primitive TWO-53 rotation with independent uniform real and positive rational nonuniform imaginary digits. Silence at k=1+v₃(AB) forces Q divisible by the length-3^k geometric sum and denominator loss L≥k as defined in REPORT.md.
**Artifacts:** REPORT.md TWO-104, TWO-54, TWO-57, TWO-59, ternary_den.py, ternary_den.txt, hinges.py, rounded.py, shapes.py, carry.py
**Priority:** high

**TWO-105 | Reversed cycles give universal detection classes**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-104 with positive integer weights normalized by S, r=max v₃(wᵢ)≤c=1+v₃(S) and each cycle seeing a valuation below c imply L≤r. Thus r<k suffices. In particular at most one weight divisible by 3 and none by 9 gives exact first detection for all norms.
**Artifacts:** REPORT.md TWO-105, TWO-101–102, ternary_den.py, ternary_den.txt, hinges.py, rounded.py, shapes.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-106 | Two exceptional digits defeat the unrestricted bound**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. At h=13 with weights (3,1,3) the loss 2 exceeds r=1. This corrects the broader handoff before TWO-105. Nine weight triples by nine pairs retained.
**Artifacts:** REPORT.md TWO-106, ternary_den.py, ternary_den.txt, hinges.py, rounded.py, shapes.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-107 | Formal mean excludes every ternary root**
**Status:** Unconditional
**Summary & key equation(s):** For h prime to three and positive real digit weights admitting simultaneous nonzero reduction to a field of characteristic three, Q has no zero of 3-power order. The formal boundary divided-difference matrix reduces to identity even when the mean has no reduction.
**Artifacts:** REPORT.md TWO-107, TWO-101, TWO-105, formal_hinge.py, formal_hinge.txt, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-111 | Cost census through n²**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-110 with h≤n² exactly n/3 designs have a+b=n and odd t=a−b in [1,n) prime to three. h=(n²+t²)/2. Complete enumeration checked through ℓ=5.
**Artifacts:** REPORT.md TWO-111, delay_size.py, delay_size.txt, threshold.py, carry.py
**Priority:** high

**TWO-113 | Memory cost versus pairing information**
**Status:** Unconditional
**Summary & key equation(s):** In primitive a+b=n=3^ℓ families with TWO-72 pairing perturbation, b=1 versus a−b=1 gives D_pair ratio asymptotic to n²/36 and carry-count ratio tending to two. Exact census through ℓ=8.
**Artifacts:** REPORT.md TWO-113, TWO-74, TWO-85, family_peak.py, family_peak.txt, floor_response.py, threshold.py, direction.py, carry.py
**Priority:** high

**TWO-114 | Almost periodic total pairing response**
**Status:** Unconditional
**Summary & key equation(s):** Over all primitive a+b=n=3^ℓ designs, Σ n²D_pair=P(ℓ)+2 log(n)/(3n)+O(1/n). P is the absolutely convergent series of TWO-114 over coprime s,u prime to three. Boundary s=1 explains why a plain O(1/n) approximation fails.
**Artifacts:** REPORT.md TWO-114, TWO-76, family_peak.py, family_peak.txt, comb_profile.py, comb_profile.txt, floor_response.py, threshold.py, direction.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-115 | Two separated accumulation points**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-114, P(1)>1.036 and P(2)<0.996 via B=400 intervals with 7/B tail. Subsequence indices r+L! attain each limiting value for r=1,2.
**Artifacts:** REPORT.md TWO-115, comb_profile.py, comb_profile.txt, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-116 | Persistent odd-even separation**
**Status:** Unconditional
**Summary & key equation(s):** For TWO-114, P(even)<0.99882, P(odd)>1.00397. Neither parity subsequence converges. Clock table extrema use gcd classes modulo 2520 and the proved 3/B tail.
**Artifacts:** REPORT.md TWO-116, TWO-114–115, parity.py, parity.txt, parity720.txt, parity1200.txt, comb_profile.py, comb_profile.txt, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-117 | A parity detector from length three onward**
**Status:** Unconditional
**Summary & key equation(s):** For the TWO-114 complete family and ℓ≥3, Σ n²D_pair exceeds one exactly for odd ℓ. At ℓ=2 the sum exceeds one. Small lengths by direct sums and intervals, ℓ≥14 by explicit discrepancy.
**Artifacts:** REPORT.md TWO-117, TWO-113–116, early_parity.py, early_parity.txt, family_peak.py, family_peak.txt, floor_response.py, direction.py, threshold.py, carry.py, parity.py, parity1200.txt, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-121 | Marginal correction cancels the pairing cusp**
**Status:** Unconditional
**Summary & key equation(s):** Primitive TWO-72 null increments, M=3^k, k≥1. E_k=β_k−2α_k+2/h² differs from D_pair by ≤900/M². For M>3(1+√2)h the scaled error repeats at equal M modulo h up to sign.
**Artifacts:** REPORT.md TWO-121, TWO-64, TWO-72, cusp.py, cusp.txt, axes.py, memory.py, all_actions.py, threshold.py, carry.py, direction.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-122 | Two-length extrapolation**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-121 above threshold with 3^e≡±1 mod h and e positive, D_pair=(9^e E_{k+e}−E_k)/(9^e−1). Exact lists on four rotations include three distinct correction values at h=13.
**Artifacts:** REPORT.md TWO-122, cusp.py, cusp.txt, axes.py, memory.py, all_actions.py, threshold.py, carry.py, direction.py
**Priority:** high

**TWO-124 | Two input histograms estimate corrected pairing response**
**Status:** Unconditional
**Summary & key equation(s):** For independent stationary uniform-input k-pair records retaining the last input and output word, the all-pair kernel estimates β_k−2α_k without carry weights. Variance ≤(8β_k+32α_k)/B+5·9^k/[B(B−1)] for B≥2.
**Artifacts:** REPORT.md TWO-124, collisions.py, collisions.txt, memory.py, all_actions.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-125 | Empirical period-response guarantee**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-120 and TWO-124 with known h,d, M=3^k≥90√(dhs³) and B≥25600d²s⁶h+100ds³hM, empirical nearest-level readout succeeds with probability ≥3/4. Fixed r and minimal qualifying M give O(h^(3/2)) trials.
**Artifacts:** REPORT.md TWO-125, TWO-120–124, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-128 | Uniform row bound and permutation lower bound**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-127 the conditional score norm is ≤216/√h for M≥√h. Uniform fixed-permutation mixture second moment ≤exp(2·216⁴B²/(h²M²)) against independence, proving necessity.
**Artifacts:** REPORT.md TWO-128, TWO-127, TWO-72, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-129 | Two-record trace law**
**Status:** Unconditional
**Summary & key equation(s):** Uniform fixed output permutation, two independent fully matched records before relabeling, primitive TWO-72 rotation. Chi-square against independence equals 4(α_k²+β_k²)/(9^k−1). All 362880 U345 permutations at k=1 give 18 overlaps and divergence 1/8192.
**Artifacts:** REPORT.md TWO-129, names.py, names.txt, memory.py, all_actions.py, threshold.py, carry.py
**Priority:** high

**TWO-131 | Limiting minimax error for hidden names**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-130 testing τ=0 against fixed τ>0 with one unknown common permutation, optimal worst-case limiting error Φ(−τ²λ/2). Permutation-mixture likelihood second moment tends to exp(τ⁴λ²).
**Artifacts:** REPORT.md TWO-131, TWO-128–130, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-133 | Cost of using input equality alone**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-130 for fixed τ>0, standardized unweighted input equality has limiting shift 1/√2 of optimal and requires √2 times the sample count for equal limiting threshold error. Diagonal-only statistic attains full limiting shift.
**Artifacts:** REPORT.md TWO-133, TWO-130–131
**Priority:** high

**TWO-134 | The sharp price of unrestricted histogram totals**
**Status:** Unconditional
**Summary & key equation(s):** For primitive rotation carries with three possibly unnormalized x,y,x+y views within known ε per bin of a common probability law, probability-valued estimation has sharp uniform sup error factor 9/4. Local linear certificates bound excess by k/4. Resolves the remaining case in TWO-20.
**Artifacts:** REPORT.md TWO-134–135, TWO-18, TWO-21, raw_bounds.py, raw_bounds.txt, shapes.py, certificate.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-135 | Many crosses sharing one reserve**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-134 even nonnegative reports force c≥9/4−1/m for m full upper-left corner crosses with four reserve classes. Arbitrarily many occur at (144k,60k+1), positive k, with 4482 counted at k=5.
**Artifacts:** REPORT.md TWO-135, raw_witness.py, raw_witness.txt, raw_bounds.py, shapes.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-136 | One normalized view gives sharp recovery**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-134, a nonnegative view of total ≤1 plus a view of total ≥1 suffice for sharp factor two. One normalized nonnegative histogram can serve both roles. Split local residual accounting by selected set size.
**Artifacts:** REPORT.md TWO-136, TWO-21, partial.py, partial.txt, hit.py, hit.txt, certificate.py, shapes.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-138 | A four-unit correction when totals are low**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-134 with nonnegative observations of total ≤1 in each view, N states and m full upper-left crosses including reversals, factor ≤2+max(0,m−4)/N, sharp for m>0. Shared total deficit T bounds excess per cross by min(1,T/4).
**Artifacts:** REPORT.md TWO-138, TWO-134–136, deficit.py, deficit.txt, deficit_dual.py, deficit_dual.txt, shapes.py, raw_bounds.py, raw_bounds.txt, raw_witness.py, raw_witness.txt
**Priority:** high

**TWO-139 | Triangle count of full crosses**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-138, m is twice the integer center count for |x|,|y|<d and ux−vy>d with d=(u+v−1)/2. For a→∞ and b/a→t in (0,1), m/N→t³(1−t)³/[2(1+t²)(1+t)²]. Primitive census through a=200.
**Artifacts:** REPORT.md TWO-139, cross_count.py, cross_count.txt
**Priority:** high

**TWO-140 | Adjacent squares classify the exceptional families**
**Status:** Unconditional
**Summary & key equation(s):** Primitive a>b>0 of opposite parity. A 3 by 2 carry rectangle in either orientation exists iff b>1 and a−b>1, via two strict integer form bounds and parity. 50017 constructed witnesses through a=500.
**Artifacts:** REPORT.md TWO-140, TWO-09, adjacent.py, adjacent.txt, fixed_factor.py, shapes.py, certificate.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-141 | Exact linear stability for each rotation**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-13 for unconstrained estimates the sharp factor is 3/2 if b=1 or a−b=1, two otherwise. Normalized views suffice for the lower bound. Probability recovery with low totals and m=0 has sharp factor two when a−b,b>1.
**Artifacts:** REPORT.md TWO-141, TWO-14, TWO-138–140, adjacent.py, adjacent.txt, fixed_factor.py, shapes.py, certificate.py, threshold.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-144 | Sharp exceptional-family cost without normalization**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-143 with b=1 or a−b=1 and N states, unrestricted, all high or all low reported totals have sharp factor 2−2/N. Shared mass budget bounds nonempty selected-group excess by min(0,T−2).
**Artifacts:** REPORT.md TWO-144, skinny_budget.py, skinny_budget.txt, skinny.py, partial.py, hit.py, shapes.py, certificate.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-145 | Sharp unrestricted cost at every other rotation**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-143 with b,a−b>1 and m upper-left crosses including reversals, unrestricted or all high totals have factor 2+max(0,m−4)/(4m), interpreted as 2 at zero. All low totals give 2+max(0,m−4)/N.
**Artifacts:** REPORT.md TWO-145, TWO-134–135, TWO-138, cross_budget.py, cross_budget.txt, skinny_budget.py, skinny.py, partial.py, hit.py, shapes.py, certificate.py, raw_bounds.py, raw_bounds.txt, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-146 | Exact minimax radius for one set of readings**
**Status:** Unconditional
**Summary & key equation(s):** Primitive rotations, three compatible views with known absolute bin error, probability output. Groupwise mass projection and coordinate extrema give the exact radius as maximum of half width, average upper capacity deficit and sorted lower endpoint excess. O(N log N) rational operations on enumerated support.
**Artifacts:** REPORT.md TWO-146, minimax.py, minimax.txt, probability.py, certificate.py, shapes.py, tomography.py, carry.py
**Priority:** high

**TWO-147 | All three radius terms can dominate**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-146 three U345 cases each have a different unique maximizing term. Normalized perturbation checks give factors 3/2 at (2,1) and 2 at (5,2).
**Artifacts:** REPORT.md TWO-147, minimax.py, minimax.txt, probability.py, certificate.py, shapes.py, tomography.py, carry.py
**Priority:** high

**TWO-149 | Exact smallest compatible bin budget**
**Status:** Unconditional
**Summary & key equation(s):** For three rational x,y,x+y views on a primitive carry support, monotone local dual cuts give the smallest uniform absolute error allowing a common probability law and construct it. Finite termination with rational operations.
**Artifacts:** REPORT.md TWO-149 and TWO-152, fit.py, fit.txt, fit_revised.txt, minimax.py, probability.py, certificate.py, shapes.py, tomography.py, carry.py
**Priority:** high

**TWO-150 | Optimal compatible estimate can cost more**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-146 imposing original bin constraints on the estimate gives radius between R and 2R. Two of ten U345 examples at budget 1/25 show strict increase. In case zero 431/8400 rises to 31/600.
**Artifacts:** REPORT.md TWO-150, fit.py, fit.txt, fit_revised.txt, minimax.py, probability.py, certificate.py, shapes.py, tomography.py, carry.py
**Priority:** high

**TWO-151 | Packing versus fractional packing**
**Status:** Unconditional
**Summary & key equation(s):** Primitive carry support, h norm and m as in TWO-139. Unit x,y,x+y bin capacities admit mass 2h+3m/2 versus 2h+m whole sites. Empty-report minimum budget is reciprocal fractional capacity. 186 pairs through a=30 checked.
**Artifacts:** REPORT.md TWO-151, empty.py, empty.txt, empty_revised.txt, fit.py, fixed_factor.py, cross_count.py, minimax.py, probability.py, certificate.py, shapes.py, tomography.py, carry.py
**Priority:** high

**TWO-153 | Round down per group for arbitrary bin quotas**
**Status:** Unconditional
**Summary & key equation(s):** Primitive carry support with arbitrary nonnegative integer x,y,x+y capacities, repeated sites and optional individual integer caps. Exact integer optimum equals sum of floors of relaxed group optima via 2379 support-preserving residue tests. Common bin quota b alone gives b(2h+m)+m floor(b/2).
**Artifacts:** REPORT.md TWO-153, minors.py, minors.txt, rounding.py, rounding.txt, quota.py, quota.txt, fixed_factor.py, certificate.py, shapes.py, carry.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-154 | Half-integrality fails for unequal quotas**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Rectangle quotas (1,1,1 | 1,2 | 0,1,1,1) give fractional optimum 8/3 and integer 2. Three template residual catalogs and large quota checks retained.
**Artifacts:** REPORT.md TWO-154, pack_values.py, pack_values.txt, quota.py, quota.txt, minors.py, rounding.py, certificate.py, shapes.py, fixed_factor.py, carry.py
**Priority:** high

**TWO-155 | Maximum whole-run loss**
**Status:** Unconditional
**Summary & key equation(s):** Primitive support with arbitrary nonnegative integer bin quotas only, N states and C groups spanning two units on both axes. Largest relaxed minus integer optimum h/2+(N−4h−C)/12. All 20 oriented shapes classified and 331 primitive pairs through a=40 checked.
**Artifacts:** REPORT.md TWO-155, quota_shapes.py, quota_shapes.txt, quota.py, quota.txt, minors.py, rounding.py, fixed_factor.py, shapes.py, certificate.py, carry.py, cross_count.py
**Priority:** high

**TWO-156 | Integer schedules from two-sided bin intervals**
**Status:** Unconditional
**Summary & key equation(s):** Primitive supports with nonnegative counts, integer site bounds and finite integer bin bounds of width ≥1. Each nonempty fractional group range contains an integer and all integers in that range are feasible. Grand totals form [Σ ceil L_g,Σ floor U_g] on integers.
**Artifacts:** REPORT.md TWO-156, total_minors.py, total_minors.txt, unitgap.py, unitgap.txt, flexible.py, flexible.txt, rounding.py, minors.py, certificate.py, shapes.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-157 | One exact bin destroys the guarantee**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. On a carry square with total two and unit row and column caps, one exact off-diagonal sum of one forces all four entries to 1/2. Additional equality-mask enumeration retained.
**Artifacts:** REPORT.md TWO-157, equal_bins.py, equal_bins.txt, rounding.py, minors.py, certificate.py, shapes.py, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-160 | Supporting multiplier arithmetic**
**Status:** Unconditional
**Summary & key equation(s):** For nonsingular square submatrices S of the three TWO-18 templates the denominators of column sums of S⁻¹ are jointly 1,2,3 with minimum corresponding absolute sums 1,3/2,7/3 where present.
**Artifacts:** REPORT.md TWO-160, dual_norm.py, dual_norm.txt, minors.py, certificate.py, shapes.py
**Priority:** high

**TWO-161 | Instance-optimal rounding with adjacent group totals**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-159 with adjacent group totals required, at most 64 trials per group and O(h log h) operations give minimum maximum bin error. Six exact adversarial examples attain equality and six seeded random cases stay below one.
**Artifacts:** REPORT.md TWO-161, apportion.py, apportion.txt, minimax.py, probability.py, certificate.py, shapes.py, tomography.py, carry.py
**Priority:** high

**TWO-164 | Optimal joint sampling by circular intervals**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-162 for rational inputs, maximum of separate group optima equals global optimum by a common uniform draw. At ε=1/1000 witness costs are 1999/1500 at (2,1), 1399/1000 at (3,2) and (5,2).
**Artifacts:** REPORT.md TWO-162 and TWO-164, unbiased.py, unbiased.txt, apportion.py, minimax.py, probability.py, certificate.py, shapes.py, tomography.py, carry.py
**Priority:** high

**TWO-166 | Sharp joint schedule support**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-164, N joint schedules suffice, or N−h+1 for integral group totals. Generic targets in the open unit cube at fixed interior integral grand sum or fixed interior integral group sums respectively require that many, even without bin constraints.
**Artifacts:** REPORT.md TWO-166, unbiased.py, unbiased.txt, certificate.py
**Priority:** high

**TWO-167 | Universal rational cycle and short batches**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-164 with Q clearing all counts, 840Q equally weighted draws realize the optimum exactly by determinant bound D≤8. In any M equally spaced draws on the common circle, cumulative site and group errors are strictly below three and one respectively.
**Artifacts:** REPORT.md TWO-167, TWO-166, unbiased.py, certificate.py
**Priority:** high

**TWO-171 | Compressed shortest cycle**
**Status:** Unconditional
**Summary & key equation(s):** For rational inputs of TWO-164 the simplex sampler achieves the same nine optima as unbiased.py while enforcing multiples of 1/Q. At (5,2) with seed 115 the 75576 draws use 137 intervals.
**Artifacts:** REPORT.md TWO-171, cycle.py, cycle.txt, unbiased.py, unbiased.txt, apportion.py, minimax.py, probability.py, certificate.py, shapes.py, tomography.py, carry.py, placing.py, boxsets.py, minors.py
**Priority:** high

**TWO-173 | Three forced neighbors on a four-draw cycle**
**Status:** Unconditional
**Summary & key equation(s):** Under arbitrary feasible intervals of TWO-169, (8,3) upper-left cross at (13/73,−14/73) with equal mixture of ef,bf,bef,acd and one complementary site forces two runs and possible unit error in two evenly spaced draws on every shortest cycle. Local control_outcome was not returned.
**Artifacts:** REPORT.md TWO-173, run_witness.py, run_witness.txt, runs.py, reorder.py, placing.py, boxsets.py, minors.py, certificate.py, apportion.py, minimax.py, carry.py
**Priority:** high

**TWO-174 | Aggregate systematic batches by two ceilings**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-172 with optimal common tolerance, interval [l,r) contributes ceil(M(r−s))−ceil(M(l−s)) at phase s for integer M≥1. All 297 batches over nine targets including M=10^20+1 meet the three bounds.
**Artifacts:** REPORT.md TWO-174, batch.py, batch.txt, cycle.py, runs.py, reorder.py, placing.py, boxsets.py, minors.py, unbiased.py, apportion.py, certificate.py, shapes.py, minimax.py, probability.py, carry.py
**Priority:** high

**TWO-175 | Optimal common tolerance still forces two runs**
**Status:** Unconditional
**Summary & key equation(s):** On the TWO-173 (8,3) cross use equal mixture cd,bef,ac,acd and complementary site of target 1/2. Optimum 3/4 forces two runs for some site in every shortest cycle. Three simplex examples found, one per template.
**Artifacts:** REPORT.md TWO-175, forced.py, forced.txt, run_witness.txt, runs.py, reorder.py, placing.py, boxsets.py, minors.py, certificate.py
**Priority:** high

**TWO-176 | Sharp bin variation and batch ceiling**
**Status:** Unconditional
**Summary & key equation(s):** Under arbitrary feasible intervals of TWO-169 on a full rectangle constrain five consecutive pair sums to one. Alternating choices of probabilities 1/Q and 1−1/Q for Q≥2 force bin variation at least three and possible one-draw error 3−3/Q.
**Artifacts:** REPORT.md TWO-176, TWO-140, runs.txt, certificate.py
**Priority:** high

**TWO-180 | One block order optimizes every batch size**
**Status:** Unconditional
**Summary & key equation(s):** For the four labels A,B,C,D of TWO-175 with positive multiplicities summing to Q, uniform phase and equally spaced size M, minimum summed site variance is Σ v_M(n_i)+v_M(n_A+n_D)+3v_M(n_B), v_M(t)={Mt/Q}(1−{Mt/Q}). Simultaneous optimizers use contiguous blocks with A touching D.
**Artifacts:** REPORT.md TWO-180, TWO-175, TWO-178, batch_opt.py, batch_opt.txt
**Priority:** high

**TWO-181 | Sharp two-count ceiling under mean-square optimality**
**Status:** Unconditional
**Summary & key equation(s):** At (8,3) with TWO-180 multiplicities L³+(1,L,L²,−1−L−L²), even L≥64, all simultaneous mean-square optimal shortest cycles at optimal common one-draw tolerance admit site error >2−20/L on some systematic grid. At L=4096 the exhibited lower bound exceeds 1.99585.
**Artifacts:** REPORT.md TWO-181, batch_opt.py, batch_opt.txt, handoffs.md, outbox.jsonl
**Priority:** high

**TWO-182 | Equidistant label extension**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite Euclidean label sets with common pairwise distance ρ and fixed positive integer multiplicities. Zero-sum count errors give squared loss (ρ²/2)Σ e_i², so contiguous blocks attain minimum uniform-phase systematic squared loss simultaneously for all sizes. Extra union counts may be included when consecutive in that circular order.
**Artifacts:** REPORT.md TWO-180 final paragraph
**Priority:** high

**TWO-184 | Sharpness without variance optimality under run bounds**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-181's targets as even L→∞, shortest optimal common-tolerance cycles with ≤2 runs per site and ≤1 per group have minimum worst systematic site error tending to two. Five-block splitting is excluded by incompatible endpoint relations. Unrestricted TWO-183 remains open.
**Artifacts:** REPORT.md TWO-184, TWO-181, TWO-178, TWO-175, batch_opt.py, batch_opt.txt
**Priority:** high

**TWO-185 | Two runs at three sites already force the sharp ceiling**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-181's target family, shortest optimal common-tolerance cycles with at most two runs at a,d and the completion site have minimum worst systematic site error tending to two as even L grows. No group run bound is required. Extends TWO-184 by the six-transition graph.
**Artifacts:** REPORT.md TWO-185, TWO-184, TWO-181, TWO-175
**Priority:** high

**TWO-186 | Prime-period obstruction bounds the search**
**Status:** Unconditional
**Summary & key equation(s):** Under the prime Q version of TWO-181 with L=floor((Q/4)^(1/3)), counts floor(Q/4)+(1,L,L²) and remainder, any fixed improvement δ∈(0,1) below two on all systematic site errors for shortest optimal cycles requires 6–36 blocks for sufficiently large Q. Each pair bit has at most 12 runs, six blocks require pattern 3,2,1.
**Artifacts:** REPORT.md TWO-186, TWO-185, TWO-184, TWO-178
**Priority:** high

**TWO-187 | Opposite edge triples exclude six blocks**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-186 the remaining 3,2,1 pattern is impossible, leaving 7–36 blocks. A three-run bit in a fixed-improvement prime subsequence must have projected transition points of affine dimension at most two, since the tetrahedral case admits phases giving discrepancy approaching at least two.
**Artifacts:** REPORT.md TWO-187, TWO-186, TWO-184, TWO-178
**Priority:** high

**TWO-188 | Seven-block incidence obstruction**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-186 any seven-block fixed-improvement subsequence has pair runs 3,2,2. In the projected phase space the six large-bit endpoints split into two collinear triples on distinct intersecting lines with the intersection in the alternating triple. Counts 3,3,1 are impossible.
**Artifacts:** REPORT.md TWO-188, TWO-187, TWO-186, TWO-184
**Priority:** high

**TWO-189 | The intersection still permits a two-count excursion**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-186 the remaining seven-block case in TWO-188 is impossible. Either sign of the intersection phase permits a limiting contribution 1/2 from the alternating triple on top of 3/2 from the separated triple. Necessary range now 8–36.
**Artifacts:** REPORT.md TWO-189, TWO-188, TWO-187, TWO-186, TWO-184
**Priority:** high

**TWO-191 | Unrestricted sparse minimax law raises universal lower bound**
**Status:** Unconditional
**Summary & key equation(s):** At (8,3) with TWO-180 labels of counts 1,1,1,Q−3 for integer Q≥12, among shortest optimal common-tolerance cycles the minimum worst absolute systematic site error equals 2−2(floor(Q/3)+1)/Q, approaching 4/3. No run restrictions. All distances checked for Q=12…500.
**Artifacts:** REPORT.md TWO-191, TWO-180, TWO-175, sparse_arc.py, sparse_arc.txt
**Priority:** high

**TWO-192 | Four rare slots raise the unrestricted lower bound to 7/5**
**Status:** Unconditional
**Summary & key equation(s):** At (8,3) under TWO-180 labels with counts 1,2,1,Q−4, odd Q≥101 with K=floor(Q/5)+1 odd, minimum worst site error over systematic samples on shortest one-draw optimal cycles is 2−3K/Q. The limiting lower bound 7/5 improves TWO-191.
**Artifacts:** REPORT.md TWO-192, TWO-191, TWO-180, sparse4.py, sparse4.txt
**Priority:** high

**TWO-194 | Exact minimax for every odd Q≥101**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-192 remove the K odd restriction. For even K the only possible escaping cross distance (Q−3)/2 cannot occur simultaneously on all four cross pairs. Resolves TWO-193.
**Artifacts:** REPORT.md TWO-194, TWO-192, sparse4.py, sparse4.txt
**Priority:** high

**TWO-196 | Five rare slots retain the four-slot optimum**
**Status:** Unconditional
**Summary & key equation(s):** Under TWO-180 with counts 1,2,2,Q−5 and Q≥101, shortest optimal cycles have minimum worst systematic site error 2−3(floor(Q/5)+1)/Q. Each three-slot set with strictly smaller error must be consecutive. Ten finite searches at 13…127 match the four-slot costs.
**Artifacts:** REPORT.md TWO-196, TWO-195, TWO-192, sparse5.py, sparse5.txt, sparse4.txt
**Priority:** high

**TWO-197 | Standalone engine demonstration**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc 3.0.0 U345 with all nine balanced input pairs from zero closes at 21 carries. In the stated loop order the eighth state is 1/5−3i/5.
**Artifacts:** REPORT.md Try it with the engine alone, overview.md, first_steps.py, first_steps.txt, carry.py, carry.txt, GUIDE.md, CAPABILITIES.md, UPGRADE_INDEX.md, record_check.py, record_check.txt
**Priority:** high

**TWO-03 | Carry entropy**
**Status:** Unconditional
**Summary & key equation(s):** SAM U345 independent uniform pairs, H=−Σp log p for TWO-02 limiting weights, 192-bit native enclosure.
**Artifacts:** REPORT.md TWO-02, entropy.json, entropy.submitted.json, entropy.return key TWO_CARRY_LIMIT
**Priority:** medium

**TWO-10 | Repeated fractional pairs**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned (local enumeration). At a=5,b=2 the 28 unit squares of TWO-09 have only 24 distinct lower-left fractional pairs, contradicting one square per occupied pair.
**Artifacts:** REPORT.md TWO-09 last paragraph, fibers.py, fibers.txt, carry.py
**Priority:** medium

**TWO-16 | Overinclusive shape search**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Preliminary local bound 5/2 came from four seven-point shapes satisfying the diameter restriction. TWO-13 excludes all four by rotated projections. No control_outcome returned.
**Artifacts:** REPORT.md TWO-13, shapes.py, shapes.txt, stable.py, stable.txt
**Priority:** medium

**TWO-20 | Constrained sharp constant**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Under TWO-13 with output constrained to probability simplex, preliminary interval [2,4], resolved for normalized histograms by TWO-21 and unrestricted totals by TWO-134–135. For rectangle perturbations with every bin change in [0,2], summed coordinate maxima are 12 without normalization. Local enumeration only, no control_outcome returned.
**Artifacts:** REPORT.md TWO-19, envelope.py, envelope.txt, shapes.py
**Priority:** medium

**TWO-23 | Failed independent group budget**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned (local auxiliary calculations). On the six-site upper-left cross, independent signed changes with bin increases in [0,2] attain summed coordinate increase 13 exceeding 12. The residual term in TWO-21 corrects the budget across normalized groups.
**Artifacts:** REPORT.md TWO-21 weight paragraph, limits.py, limits.txt, dualtest.py, shapes.py, certificate.py, certificate.txt
**Priority:** medium

**TWO-27 | Two early stopping exceptions**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned (local). At (3,2) one zero pair leaves 25 states versus minimum 24. Saturating minimum-rank actions misses 8 and 80 actions in the two TWO-26 examples.
**Artifacts:** REPORT.md TWO-25–26, reset.py, reset.txt, images.py, images.txt, saturation.txt, carry.py
**Priority:** medium

**TWO-44 | Weighted comparison checks**
**Status:** Unconditional
**Summary & key equation(s):** Local search component on 21,37,257 ordered candidates and the 11 real-response profiles of length-five U345 actions fixing zero. All scheduled faults within tested position sets recovered. No control_outcome returned for local substitutions or erasures.
**Artifacts:** REPORT.md TWO-44, weights.py, weights.txt, chain.py, chain.txt, panel.py, carry.py
**Priority:** medium

**TWO-48 | Mismatched guess statistic and local field correction**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local discrepancy 164 at U345 k=1 from comparing a global maximum to summed improvements. TWO-45 and 47 separate both tasks. Local input builder corrected to returned.result_ref before evaluation. No control_outcome returned.
**Artifacts:** REPORT.md TWO-47 reproduction, memory.py, memory.txt, evaluate.py, ALPHA.return TWO_MEMORY_ALPHA, BETA.return TWO_MEMORY_BETA
**Priority:** medium

**TWO-56 | Fourier cancellation caveat**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Equal side weights 1/(2−2cos(8π/9)) give a vanishing digit factor. Local analytic counterexample, no control_outcome returned. TWO-108 excludes this cancellation mechanism at every norm. Other possible exceptions remain open.
**Artifacts:** REPORT.md TWO-54–56, TWO-58, TWO-108
**Priority:** medium

**TWO-61 | Three bins alone can miss the signal**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** At h=5 the middle mass for rounded R modulo 3 crosses 1/3 between symmetric weights (1,1,1)/3 and (1,4,1)/6, giving uniform residues by continuity. No control_outcome returned. Local exact solving with decimal display.
**Artifacts:** REPORT.md TWO-59, rounded.py, rounded.txt, shapes.py
**Priority:** medium

**TWO-78 | Finite peaks off the lines**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned (local). At X=10000 in TWO-77 the zero-exception extrapolation misses (5,4) for R=5 and nine pairs for R=10. Exact census also at X=100,1000.
**Artifacts:** REPORT.md TWO-77 finite exceptions, peaks.py, peaks.txt, floor_response.py, direction.py, threshold.py, carry.py
**Priority:** medium

**TWO-84 | A square can hold too few short vectors**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local TWO-83 sweep a≤100 gives N−k as low as −9 and −10 in residues 4 and 5, contradicting N≥k. Among 678 cases the 33 equalities have a=b+1≡2 modulo three.
**Artifacts:** REPORT.md TWO-84, trim.py, trim.txt, threshold.py, floor_response.py, direction.py, carry.py
**Priority:** medium

**TWO-87 | Low response progressions**
**Status:** Unconditional
**Summary & key equation(s):** Primitive a≤120 excluding TWO-81 and TWO-85 families. First eight by R in h residues 1,2,4 modulo nine lie on a−3b=1, a−2b=−1, b=2 respectively.
**Artifacts:** REPORT.md TWO-87, next_low.py, next_low.txt, floor_response.py, direction.py, carry.py, threshold.py
**Priority:** medium

**TWO-93 | Below-cutoff control**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local attempt to expose failure of TWO-92 below cutoff gave zero disagreements on 364 primitive cases with a≤19 across five directions. TWO-94 removes the cutoff.
**Artifacts:** REPORT.md TWO-93, below.py, below.txt, grid_limit.py, floor_response.py, direction.py, threshold.py, carry.py
**Priority:** medium

**TWO-99 | Measured setup crossover**
**Status:** Unconditional
**Summary & key equation(s):** For the three specified TWO-98 workloads on Python 3.12.3, median cumulative time over five batches of 16 exact queries first favored compact grids over direct TWO-75 at 3,3,2 queries including setup. All four methods agreed.
**Artifacts:** REPORT.md TWO-99, routes.py, routes.txt, compact_grid.py, exact_grid.py, grid_limit.py, floor_response.py, direction.py, threshold.py, carry.py
**Priority:** medium

**TWO-103 | Modular coefficient check**
**Status:** Unconditional
**Summary & key equation(s):** Seven weight triples across eight specified norms through 1513 give one or two adjacent reduced terms. All 35 examples through norm 41 agree with dense rational stationarity.
**Artifacts:** REPORT.md TWO-103, hinges.py, hinges.txt, rounded.py, shapes.py, carry.py
**Priority:** medium

**TWO-109 | Reduced mass and moment columns**
**Status:** Unconditional
**Summary & key equation(s):** All eight nonzero-coordinate triples in the field of three elements at each of six specified norms through 10009 give identity columns for formal mass and mean.
**Artifacts:** REPORT.md TWO-109, formal_hinge.py, formal_hinge.txt, carry.py
**Priority:** medium

**TWO-126 | Paired-record simulations**
**Status:** Unconditional
**Summary & key equation(s):** Four specified independent stationary sampling experiments of 100 batches of 5000 records, seed 115. U345 at k=2 yielded mean 0.08099987 versus 73/900 and empirical MSE 0.00006235.
**Artifacts:** REPORT.md TWO-126, collisions.py, collisions.txt, memory.py, all_actions.py, threshold.py, carry.py
**Priority:** medium

**TWO-132 | Small-machine error asymmetry**
**Status:** Unconditional
**Summary & key equation(s):** Four finite cases at λ_B near one, 2000 simulated batches per hypothesis with seed 115. U345 at k=1 and B=136 yielded errors 0.292 and 0.362 versus common limiting reference 0.309.
**Artifacts:** REPORT.md TWO-132, optimal.py, optimal.txt, names.py, memory.py, all_actions.py, threshold.py, carry.py
**Priority:** medium

**TWO-137 | Complementary residual bound failures**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. With coefficient 1/3 restricted to the sum view the original program has size-two excess 2/3. With coefficient on x the nonnegative relaxation has upper-left-cross excess 1/3 at sizes four and five. Split coefficients tested as well.
**Artifacts:** REPORT.md TWO-137, partial.py, partial.txt, hit.py, hit.txt, shapes.py, certificate.py
**Priority:** medium

**TWO-142 | Local shape census**
**Status:** Unconditional
**Summary & key equation(s):** Primitive a≤40. Local dual optima give 58 rotations with maximum 3/2 and 273 with maximum two. Group multiplicities retained through a=5.
**Artifacts:** REPORT.md TWO-142, fixed_factor.py, fixed_factor.txt, shapes.py, certificate.py, carry.py
**Priority:** medium

**TWO-148 | Local feasibility without global normalization**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. U345 exact views from measures of masses zero and two pass all local constraints but both trigger inconsistent global total.
**Artifacts:** REPORT.md TWO-148, minimax.py, minimax.txt, probability.py, certificate.py, shapes.py, tomography.py, carry.py
**Priority:** medium

**TWO-158 | Failed floor preservation**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Support-preserving binary corrections with floor total and all ceiling caps can fail when requiring floor lower bounds on even a single view. Rectangle half-square example in mask 4.
**Artifacts:** REPORT.md TWO-158, lower.py, lower.txt, rounding.py, minors.py, certificate.py, shapes.py
**Priority:** medium

**TWO-163 | Third-grid splitting fails on two templates**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local exact search for 3d equally weighted adjacent schedules at strict 4/3 under TWO-162 fails on 22 of 23214 candidates across three templates, all on rectangle or upper-left cross.
**Artifacts:** REPORT.md TWO-163, split_round.py, split_round.txt, round_vertices.py, round_vertices.txt, minors.py, certificate.py, shapes.py
**Priority:** medium

**TWO-165 | Corrected parity in rectangle exclusion**
**Status:** Unconditional
**Summary & key equation(s):** In TWO-140 at b=1, a even, midpoint X odd and Y even, aX−Y is even so |aX−Y|<2 forces zero. Supersedes earlier odd-parity step with the same exclusion.
**Artifacts:** REPORT.md TWO-140 and TWO-165
**Priority:** medium

**TWO-168 | Is the multiplier needed?**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Initial diagnostic under TWO-167 asked whether Q equal draws suffice at the instance-optimal bin error. Resolved affirmatively in TWO-169.
**Artifacts:** REPORT.md TWO-167 and TWO-169, unbiased.py
**Priority:** medium

**TWO-170 | Lexicographic ordering obstruction**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local placing on upper-left cross under TWO-169 in original bit order gives 20 index-two occurrences in 20 sets, four distinct simplices. Swapping bits three and five removes them.
**Artifacts:** REPORT.md TWO-170, placing.py, placing.txt, reorder.py, reorder.txt, boxsets.py, boxsets.txt, minors.py, certificate.py
**Priority:** medium

**TWO-179 | Exhaustive small-cycle survey**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, binary circular sampling. All subsets of size a=1…floor(Q/2), Q=2…17, yield exactly Q successes per size for strict subunit systematic discrepancy, all intervals.
**Artifacts:** REPORT.md TWO-179, arc.py, arc.txt
**Priority:** medium

**TWO-183 | Worst-case scheduling without a mean-square requirement**
**Status:** Open / Diagnostic
**Summary & key equation(s):** For shortest cycles with optimal common one-draw bin tolerance under TWO-164, the sharp universal absolute site discrepancy across systematic grids after optimizing ordering solely for worst case is now between 7/5 and two by TWO-194 and TWO-172. TWO-181 imposes a second objective.
**Artifacts:** REPORT.md TWO-181 final paragraph, TWO-172, TWO-175, batch_opt.py, batch_opt.txt, forced.py, forced.txt, REPORT.md TWO-194–195, periods4.py, periods4.txt, sparse4.py, sparse4.txt
**Priority:** medium

**TWO-193 | Finite four-slot search and parity exception in argument**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Ten odd Q between 13 and 127 in sparse4.txt all admit the optimal slots A=0,C=2,B={3,4}. For even K the naive Farey gap estimate near 1/2 misses by up to one denominator step. TWO-192's exact formula in that remaining class was initially unresolved and is settled by TWO-194.
**Artifacts:** REPORT.md TWO-192 and TWO-194, sparse4.py, sparse4.txt
**Priority:** medium

**TWO-198 | Rare-pair graph bandwidth survey**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local survey of 205,140,307 affinely independent template sets with 5–7 choices and bin ranges ≤1, one dominant choice, others once, found no rare-pair graph of linear bandwidth three. Maximum bandwidths 2,1,2 respectively.
**Artifacts:** REPORT.md TWO-198, rare_graph.py, rare_graph.txt, runs.py, reorder.py, placing.py, boxsets.py, minors.py, certificate.py
**Priority:** medium

**TWO-12 | Inconsistent sum histogram**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned (local Python). One extra observation at sum zero in full mode raises inconsistent histograms for all seven examples in TWO-11.
**Artifacts:** REPORT.md TWO-11, tomography.py, tomography.txt, compact.txt, carry.py
**Priority:** low

**TWO-17 | Native view parser correction**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local json.load failed at trailer line 463. raw_decode reads the leading object and the exact identity check succeeds. No control_outcome returned.
**Artifacts:** REPORT.md TWO-14, rectangle.return key TWO_RECTANGLE, verify_decoder.py, verify_decoder.txt
**Priority:** low

**TWO-35 | Periodic script setup**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Initial indentation fault in word loop stopped execution before results. Corrected local script reached lengths 1–3 then 1–4. No control_outcome returned.
**Artifacts:** REPORT.md TWO-32, periodic.py, periodic.txt, periodic4.txt
**Priority:** low

**TWO-82 | Misaligned arc and trim**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local diagnostic with origin zero lost one point for (3,2), corrected to two with b−q. For (4,1) the corrected endpoint c(t−1) gives six outside positions instead of eight.
**Artifacts:** REPORT.md TWO-82, equality.txt, equality.py, equality_fixed.txt, boxes.py, threshold.py, direction.py, carry.py
**Priority:** low

**TWO-91 | First character normalization failed**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local numerator 81D predicted 27 instead of 3 at (6,1) along the TWO-90 progression. Restoring the quotient factor gives 9D and the correct limit.
**Artifacts:** REPORT.md TWO-91, grid_normalization.txt, grid_limit.py, grid_limit.txt, floor_response.py, direction.py, threshold.py, carry.py
**Priority:** low

**TWO-97 | Nonprimitive large example rejected**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. TWO-75 local input assertion rejected (10^80,5^60) because gcd=5^60. Replaced the second operand by 7^60 in TWO-96.
**Artifacts:** REPORT.md TWO-97, compact_initial.txt, compact_grid.py, compact_grid.txt, exact_grid.py, grid_limit.py, floor_response.py, direction.py, threshold.py, carry.py
**Priority:** low

**TWO-112 | Flat-middle test cannot extend the range**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. With primitive n=3^v₃(AB), the unique-representative regime h<6n leaves only h=5,13,17,41,53. All already covered by TWO-67.
**Artifacts:** REPORT.md TWO-112, delay_size.py, delay_size.txt, threshold.py, carry.py
**Priority:** low

**TWO-118 | Independent parity envelopes overlap**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. For TWO-116 with T=2 the independent row extrema overlap at B=240,720,1200. Conditioning on more clock residues and tightening the tail resolves the overlap.
**Artifacts:** REPORT.md TWO-116, parity.py, parity.txt, parity720.txt, parity1200.txt
**Priority:** low

**TWO-152 | Strict slack in local feasibility solve**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Initial H at zero-input violation could leave the shifted variable zero, so strict positivity for the proof was unavailable. Increasing H by one preserved both complete output files exactly.
**Artifacts:** REPORT.md TWO-149 and TWO-152, fit.py, fit.txt, fit_revised.txt, empty.py, empty.txt, empty_revised.txt, minimax.py, probability.py, certificate.py, shapes.py, tomography.py, carry.py, fixed_factor.py, cross_count.py
**Priority:** low

**TWO-177 | Batch import ordering fault**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local initial batch import failed with NameError for F in the default argument before execution. Corrected in TWO-174 by importing Fraction first.
**Artifacts:** REPORT.md TWO-174, batch_head, batch.py, batch.txt
**Priority:** low

**TWO-190 | Small phase search found no improving configuration**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local grid with denominator 60, −4≤p<q<r≤5, p≠0,q>0 and 0<s<t≤5, signs −−+ and +−+ at (p,q,r) and (0,s,t), found no first triple with best second-triple maximum below 1.9.
**Artifacts:** REPORT.md TWO-189, phase_grid.py, phase_grid.txt
**Priority:** low

**TWO-200 | Missing double-hit helper**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Missing input filename to sed omitted first in local frontier.py, causing NameError before results. Corrected via first_hit.inc from sparse_arc.py.
**Artifacts:** REPORT.md TWO-199, frontier.py, frontier.txt, first_hit.inc, sparse_arc.py
**Priority:** low


## THREE

**THREE-73 | Sharp systematic pulse capacity on all rings**
**Status:** Unconditional
**Summary & key equation(s):** For m=3q=3^a≥9, common SAM continuation scale signature, all + normalized last trits and pulse (0,0,1), maximum 2q−1 trits are readable directly at sites 0 through 2q−2. At most 4q−2 preparatory triples suffice. All 243 words at nine and eight seeded each at 27,81,243 passed. No control_outcome returned.
**Artifacts:** REPORT.md THREE-73, broad.py, broad.log, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 30.
**Priority:** highest

**THREE-71 | Four steps are minimal**
**Status:** Unconditional
**Summary & key equation(s):** Nine-site SAM walks with common continuation scale response, all + last trits, fixed (0,0,1) pulse. Maximum 243 outputs attained at four steps. Top-uncovered maxima at lengths 1–3 are 0,0,27. Local search, no control_outcome returned.
**Artifacts:** REPORT.md THREE-71, pulse.py, pulse.log, pulse.json, observe.py, samcalc_v3_0.py, outbox.jsonl line 29.
**Priority:** highest

**THREE-72 | Systematic five-trit readout**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-71 for the 243-word family, sites 0–4 can spell any ternary word. Fiber sums and leading sign fix the other four. Full replay recovered all 243. No control_outcome returned.
**Artifacts:** REPORT.md opening and THREE-72, reveal.py, reveal.log, pulse.json, pulse.py, pulse.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 29, GUIDE.md, CAPABILITIES.md.
**Priority:** highest

**THREE-88 | Single-site correction at maximal pulse payload**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-73 one-pulse output has distance three. A single faulty trit changes its fiber sum d and moment by block number times d, recovering location and value with linear work.
**Artifacts:** REPORT.md opening and THREE-88, repair.py, repair.log, pulse.json, reveal.py, samcalc_v3_0.py, outbox.jsonl line 36.
**Priority:** highest

**THREE-106 | Two digits retain all messages indefinitely**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-71 or THREE-73, unit pulses forever distinguish all messages by two normalized digits per site. At t=1+l+2qn, 0≤l<2q, n≥0, one digit shows 3^(2q−1−l) patterns. At t=0 just one.
**Artifacts:** REPORT.md THREE-106, broad.py, broad.log, pulse.json, walkview.py, walkview.log, walk.html, walkview.html.in, repair.py, reveal.py, samcalc_v3_0.py, outbox.jsonl line 43.
**Priority:** highest

**THREE-151 | Self-contained 243-message replay**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc 3.0 with standard Python. Uniform three-site fold, scale four, all-plus starting digit, four triples on nine sites. All 243 prefixes after one pulse, all 4617 clean or single-error readings unambiguous, all two-trit tables return after 108 unit pulses. Local assertions, no control_outcome returned.
**Artifacts:** REPORT.md THREE-151 after THREE-72, pocket.py, pocket.log, samcalc_v3_0.py, CAPABILITIES.md, GUIDE.md.
**Priority:** highest

**THREE-152 | Three prices at a blind direction**
**Status:** Unconditional
**Summary & key equation(s):** THREE-146 shared draw before iid trials, known t→∞ with phase distance δ→0 to jπ/18 mod π and δ≥ρ^(t/2). For fixed 0<τ<1 success per word and p=43/54 at even j or 76/81 at odd j, N_τ ρ^(2t) is O(1) below p, Θ(log(1/δ)) at p, Θ(δ^(−2)) above p. Such approaches exist on every positive-step progression.
**Artifacts:** REPORT.md THREE-152–154, threshold.py, threshold.log, surplus-zero.json, surplus-half.json, direct-zero.json, direct-half.json, small-zero.json, small-half.json, outbox.jsonl line 59.
**Priority:** highest

**THREE-140 | Eighteen unavoidable blind angles**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-118 allowing phase-dependent deterministic encoder and one deterministic repeated binary mask, a leading tie is unavoidable exactly at jπ/18 mod π. Forced laws give 504 directions and 1296 phase-mask witnesses. Actual ties at t=0 prevent all-message identification. Maximum distinct leading values on the two unavoidable orbits are 209 and 236 by matching.
**Artifacts:** REPORT.md THREE-140, angles.py, choose.py, choose.log, unavoidable.py, unavoidable.log, unavoidable.json, match.py, match.log, match.json, static_mask.py, alternatives.py, alternatives.json, bright.json, forced.json, samcalc_v3_0.py, outbox.jsonl lines 54–55.
**Priority:** highest

**THREE-144 | Fifty orders of magnitude from a second question**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-140 at t=217877684300272972349207900270460 pulses and 90% success per message, any deterministic one-mask design requires Nρ^(2t)>10^58, while bright with singleton masks 0 and 1 used on separate groups attains <10^8. SAMcalc 360-trit continued fractions and GaussianBall power certify angular residual below 10^(−30) on the initial two-trit display.
**Artifacts:** REPORT.md THREE-144, recurrence.py, recurrence.log, bright.log, bright.json, unavoidable.json, samcalc_v3_0.py, outbox.jsonl line 56.
**Priority:** highest

**THREE-142 | Infinite average normalized sampling cost**
**Status:** Unconditional
**Summary & key equation(s):** For any nonempty finite menu of THREE-118 deterministic designs each with one non-silent repeated mask, choose the best for known t. With randomized decoding and ≥90% success per word the upper and lower progression frequencies of Nρ^(2t)>x are asymptotic to (2/π)∑ B(θ)/√x as x→∞ over common blind angles. Mean diverges. One-design constants bounded by twice the THREE-137 slope times normal quantiles at 0.9 and 0.95, lower exact for announced worst pair.
**Artifacts:** REPORT.md THREE-142–143 and THREE-114.
**Priority:** highest

**THREE-146 | Exact shared-coin success at the blind angles**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-118 with a shared random design drawn once independently of the word and a single exact scalar, optimal worst-word success for actual t=0 yes probability is 1/18. For the leading coefficient at θ=jπ/18 it is 43/54 for even j and 76/81 for odd j. Sufficient draw counts 36,54,81. Forced-prior maxima are 6/108,86/108,76/81.
**Artifacts:** REPORT.md THREE-146–147, direct.py, direct.log, direct-actual.json, direct-zero.json, direct-half.json, compact.py, compact.log, lottery.py, lottery.log, match.py, static_mask.py, alternatives.json, angles.py, choose.py, samcalc_v3_0.py, outbox.jsonl line 57.
**Priority:** highest

**THREE-133 | One feedback decision beats all preplanned schedules**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-122 allowing one adaptive batch change, bright.json uses 1.5 quadrillion rotating pilot bits then 0.75 quadrillion rotating or pair-oriented bits. Error bounds ≤0.098925900655 and ≤0.099449032512 on the two classes, saving >7.4% of capacity. No control_outcome returned.
**Artifacts:** REPORT.md THREE-133, feedback.py, feedback.log, feedback_probe.py, feedback_probe.log, geometry_probe.py, pulse.json, sampling.py, bright.json, adaptive_price.py, adaptive_price.log, samcalc_v3_0.py, outbox.jsonl line 51.
**Priority:** highest

**THREE-134 | Capacity floor with unrestricted feedback**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-120 allowing arbitrary outcome-adaptive endpoint partitions, randomization and stopping with hard pathwise cost ∑log₂ b, >1325339409564242 bits necessary. Exact binary maximizer for the forced comparison is sites 3–6. No control_outcome returned.
**Artifacts:** REPORT.md THREE-134, adaptive_price.py, adaptive_price.log, bright.json, forced.json, sensors.py, sensors.log, sampling.py, samcalc_v3_0.py, outbox.jsonl line 52.
**Priority:** highest

**THREE-120 | Near-optimal four-step sample cost across all encoders**
**Status:** Unconditional
**Summary & key equation(s):** Over deterministic encoders in THREE-118, at 216 pulses and iid endpoints with worst-message error ≤10%, optimum (1093700000000000,1094300000000000]. Lower by 108 forced messages, upper by bright.json, >58.9% saving over THREE-113. Local numerical checks, no control_outcome returned.
**Artifacts:** REPORT.md opening and THREE-120, bright_plane.py, bright_plane.log, bright_weights.json, bright_probe.py, bright_probe.log, plane_refine.py, geometry_probe.py, pulse.json, bright.json, forced.json, alternatives.json, bright.py, bright.log, samcalc_v3_0.py, outbox.jsonl line 47.
**Priority:** highest

**THREE-113 | Within 0.044% of minimax sample size**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-110 at t=216 the least fixed iid endpoint count permitting error ≤10% for each of 243 labels lies in (2666350000000000,2667500000000000]. Randomized or deterministic ordered-sample decisions, all messages as prescribed by pulse.json.
**Artifacts:** REPORT.md opening and THREE-113–115, plane.py, plane.log, pulse.json, weights.json, weights.py, weights.log, samcalc_v3_0.py, outbox.jsonl line 45.
**Priority:** highest

**THREE-127 | Optimal fixed alphabet is ternary**
**Status:** Unconditional
**Summary & key equation(s):** At 216 pulses over four-step encoders of THREE-118, preplanned b-cell sensors 2≤b≤9, iid endpoints and error ≤10% per message, b=3 uniquely minimizes fixed recording cost N log₂ b. Three adjacent blocks of three suffice within the certified bracket. No control_outcome returned.
**Artifacts:** REPORT.md THREE-127, sensors.py, sensors.log, sensor_plane.py, sensor_plane.log, sampling.py, bright.json, bright.log, bright_weights.json, forced.json, samcalc_v3_0.py, outbox.jsonl line 49.
**Priority:** highest

**THREE-129 | Cost of one unchanging binary question**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-122 with a single fixed deterministic yes/no mask across all observations, jointly optimizing it and the four-step encoder gives N* in [3168732655632297774,3169601039478730303]. Over 1199 times the rotating binary sufficient count.
**Artifacts:** REPORT.md THREE-129–131, static_mask.py, static_mask.log, mask_opt.py, mask_opt.log, mask_opt.json, mask_order.py, mask_order.log, mask_order.json, mask_bound.py, mask_bound.log, sensors.py, sensors.log, alternatives.py, alternatives.json, pulse.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 50.
**Priority:** highest

**THREE-149 | Drawing one question at 216 pulses**
**Status:** Unconditional
**Summary & key equation(s):** For THREE-118 at t=216, shared randomness chooses the encoder and one fixed binary mask for all iid trials. For ≥90% success per message averaged over the draw, 195·10^15<N*≤340·10^15. Upper via 60 designs times nine rotations, lower via a forced-orbit prior and adjacent overlaps. Saves >9-fold over deterministic choice, changing questions between groups saves >73-fold again.
**Artifacts:** REPORT.md THREE-149, hull-340-60.json, hull.py, hull.log, coin_search.py, certify_coin.py, certify_coin.log, weighted.py, weighted.log, weighted_bound.py, weighted_bound.log, width-check.log, fixed_coin.py, lottery.py, static_mask.py, alternatives.json, forced.json, bright.json, samcalc_v3_0.py, outbox.jsonl line 58.
**Priority:** highest

**THREE-128 | One balanced endpoint trit works, the other is silent**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-118 the low site trit has identical uniform law for every message and pulse time. The high site trit is a rotation of the optimal three-block partition for THREE-122–127 at t=216.
**Artifacts:** REPORT.md THREE-128, bright.py, bright.log, sensors.py, sensors.log, sensor_plane.py, sensor_plane.log, bright.json, bright_weights.json, samcalc_v3_0.py.
**Priority:** highest

**THREE-01 | Complete invariant of storage queries**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc 3.0, any finite list of uniform integer jump triples on 3^a sites, a≥0, fresh arbitrary appended lists. All walk_scale answers are equivalent to coverage and uncovered-level (S,b) with S=2·3^j A−D and b=[D<3^j] as defined in REPORT.md.
**Artifacts:** REPORT.md THREE-01, samcalc_v3_0.py L3601–3621, outbox.jsonl line 1, outbox.jsonl line 2.
**Priority:** highest

**THREE-08 | Exact adaptive optimum**
**Status:** Unconditional
**Summary & key equation(s):** THREE-01 unrestricted finite hidden histories, deterministic exact fresh adaptive queries, worst case. N=2a−1+ceil(log₂(3^(a−1))) for a≥2, two at one and zero at zero. Sharpens THREE-03 using a backward realization lemma and transcript counts.
**Artifacts:** REPORT.md THREE-08, optimal.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 6.
**Priority:** highest

**THREE-06 | Exact fixed complexity**
**Status:** Unconditional
**Summary & key equation(s):** THREE-01, arbitrary finite hidden list and exact preselected continuation queries. Optimum 2·3^(a−1)+2a−3 for a≥2, two for a=1, zero for a=0. Sharpens THREE-04 by sharing projected staircases.
**Artifacts:** REPORT.md THREE-06, fixed.py, fixed.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 5.
**Priority:** highest

**THREE-12 | Exact asymptotic hidden entropy**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, independent uniform integer triples as in THREE-01, Shannon entropy in trits. The supremum over continuation-equivalent pairs is a−½log₃(4πe a/9)+o(1). Resolves the additive constant left in THREE-11 by random row design and THREE-13.
**Artifacts:** REPORT.md THREE-12–14, near.py, near.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 8.
**Priority:** highest

**THREE-64 | Constant two-guard normalized products**
**Status:** Unconditional
**Summary & key equation(s):** Any finite list of uniform integer triples on a cyclic ternary ring, k≥1. After complete top removal, reduce each normalized product modulo 3^(k+2) to get the last k trits exactly, for every multiplication tree. Cyclic product count O(∑log(1+n_i)) for multiplicities n_i.
**Artifacts:** REPORT.md THREE-64, guard.py, guard.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 27.
**Priority:** highest

**THREE-67 | Complete future last-digit invariant**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-01 for k≥1 include projected normalized coefficients v_i in y=z−1 modulo 3^(k+[i<r]) at each uncovered level with r=2qK−S. This is necessary and sufficient for all continuation scales and last k site digits. One additional probe per uncovered level beyond the projected readings suffices.
**Artifacts:** REPORT.md THREE-67, tails.py, tails.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 27.
**Priority:** highest

**THREE-61 | Several final trits per site**
**Status:** Unconditional
**Summary & key equation(s):** m=3q=3^a, a≥2, k≥1, q≤r<m. A common sufficiently long class of level-zero doubles writes every residue vector mod 3^k of mod-three order r with q-spaced fiber sums zero. Exactly 2·3^(m−r−1+2q(k−1)) messages.
**Artifacts:** REPORT.md THREE-61–63, layers.py, layers.log, observe.py, realize.py, samcalc_v3_0.py, outbox.jsonl lines 25–26.
**Priority:** highest

**THREE-74 | Exact eventual digit period**
**Status:** Unconditional
**Summary & key equation(s):** SAM exact_walk from any history on a ternary ring under (0,0,1) pulses. After stripping top covers, last k≥1 trits of normalized numerators have least eventual period 1 on a singleton, 12 on three sites, 4q·3^k on m=3q≥9. Scale omitted from periodic readout.
**Artifacts:** REPORT.md THREE-74, periods.py, periods.log, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 31.
**Priority:** highest

**THREE-96 | Exact 27-site universe and failed power extrapolation**
**Status:** Unconditional
**Summary & key equation(s):** Unlimited histories on 27 sites give exactly 10622058956 normalized last-trit words, exceeding 11^9. Signed unit labels for low orders, saturation by THREE-53. All 4000 sampled label comparisons matched. Local check, no control_outcome returned.
**Artifacts:** REPORT.md THREE-96, allrows.py, allrows.log, allrows.txt, allsets.cpp, allsets, allsets.log, totals.py, totals.log, diameter.py, diameter.log, frontier.py, frontier.log, layered.py, realize.py, guard.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 38.
**Priority:** highest

**THREE-25 | Full probability histogram from boundary coefficients**
**Status:** Unconditional
**Summary & key equation(s):** THREE-16 with t≥0, m=3^(j+1), d=j+t−2<m, positive bins. H_(j+1)=3H_j+C_(d−1)−2C_d+C_(d+1) for paired end merges C. At h=1024,t=64 there are 65145 distinct masses. All 72 direct comparisons matched, no control_outcome returned.
**Artifacts:** REPORT.md THREE-25, spectrum.py, spectrum.log, endpoint.py, peaks.py, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 13.
**Priority:** highest

**THREE-19 | Entropy oscillation for all positive finite orders**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-16 the fixed Rényi order α>0 entropy deficit in nats is αE/2+o(1/t), including Shannon. Under THREE-17 its product by t approaches αF(log₉ t)/2 up to o(1). Four shifts cover all sites and transfer moment bounds.
**Artifacts:** REPORT.md THREE-19, explicit.py, shannon.py, shannon.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 11.
**Priority:** highest

**THREE-69 | Exact delayed capacity**
**Status:** Unconditional
**Summary & key equation(s):** SAM composed walks on m=3q=3^a, a≥2, k≥1, q≤r<m. With D=r+2qw level-zero doubles as in THREE-61 at k+1, w≥k+1, equal current k digits permit exactly r−q hidden trits under unit pulses. At t pulses exactly max(0,r−q−((r−q+t) mod 2q)) prefix trits can appear.
**Artifacts:** REPORT.md THREE-69, delayed.py, delayed.log, delayed.json, compressed.py, layers.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 28.
**Priority:** high

**THREE-44 | Program arbitrary final trits at fixed order**
**Status:** Unconditional
**Summary & key equation(s):** On m=3q a power of three, q≤r<m, every residue vector of exact order r is realized by level-zero doubles of the same length D≡r mod 4q, D≥max(r,1+(m−1)(m−r−1)). Every such program has the same continuation summary.
**Artifacts:** REPORT.md THREE-44–46, realize.py, realize.log, observe.py, samcalc_v3_0.py, outbox.jsonl lines 19–20.
**Priority:** high

**THREE-48 | Linear-length final-digit programs**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-44, m=3^a, N=m−r, a common multilevel inventory suffices with at most 1+2(N−1−ceil(log₃ N))+2a rows. Derivative elimination and successive cube roots replace repeated factors by one scaled double. General fixed-length lower bound log₃(2·3^(N−1))/(3a).
**Artifacts:** REPORT.md THREE-48, layered.py, layered.log, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 21.
**Priority:** high

**THREE-39 | Exact storage content and leading coefficient**
**Status:** Unconditional
**Summary & key equation(s):** Uniform independent p-entry rows, prime p, cyclic p-power sites. After stripping complete top levels and deterministic rows on m=pq>1, e=(p−1)q, D the sum of first binomial orders times split powers. Content w=max(0,floor((D−q)/e)), normalized leading term (−1)^w∏c·y^(D−ew) mod p. For SAMcalc p=3, r=2qK−S.
**Artifacts:** REPORT.md THREE-39, samcalc_v3_0.py L3601–3636, witness.py, witness.log, outbox.jsonl lines 17–18.
**Priority:** high

**THREE-45 | Principal-unit spanning lemma**
**Status:** Unconditional
**Summary & key equation(s):** Over F₃[y]/y^N, 1≤N≤2m/3, m a ternary power, z=1+y. Translation z and (z^a+z^b−2)/y for a≡1,b≡0 mod 3 with exponents in [0,m) generate all principal units. Formal derivative and two coupled series spans.
**Artifacts:** REPORT.md THREE-45, units.py, units.log, thin.py, thin.log, realize.py, realize.log.
**Priority:** high

**THREE-58 | Two choices for the third jump**
**Status:** Unconditional
**Summary & key equation(s):** m≥3 a ternary power. Steering rows (0,1+3i,b), b∈{0,3} modulo m, plus translation generate principal units to precision m−1. For m≥27 one fixed b in this format fails already at 2m/3 by dimension. Resolves THREE-46 alphabet question by coupled finite differences.
**Artifacts:** REPORT.md THREE-58, thinbase.py, thinbase.log, thinrank5.py, thinrank5.log, layered.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 24.
**Priority:** high

**THREE-62 | Local unit generation by row ratios**
**Status:** Unconditional
**Summary & key equation(s):** THREE-61, ζ primitive m-th root over the 3-adics. Translation, (2+ζ^(4b))/(2+ζ^b) and (1+ζ^c+ζ^(dc))/(2+ζ^c), b=4^i, c=±b, d=3 or q generate all finite principal unit quotients. Norm descent to the cube-root field and cyclic lifting.
**Artifacts:** REPORT.md THREE-62, layers.py, layers.log, observe.py, realize.py, samcalc_v3_0.py, outbox.jsonl lines 25–26.
**Priority:** high

**THREE-66 | Hundred-trit compressed program**
**Status:** Unconditional
**Summary & key equation(s):** THREE-61 on nine sites, r=3, k=2,10,40,100, each target realized by 11 row types. At k=100 exact length 13915193059764305937984450503671774362956903094021. First depth-based bound underestimated a final multiply in some trees. Corrected with one extra level and checked by independent constant-guard replay. No control_outcome returned.
**Artifacts:** REPORT.md THREE-66, depth-first.py, compressed.py, compressed.log, program-2.json, program-10.json, program-40.json, program-100.json, guard.py, guard.log, layers.py, realize.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-92 | Count all displays without limiting history**
**Status:** Unconditional
**Summary & key equation(s):** Any SAM triple walk on m=3q=3^a≥9, last k≥1 normalized trits only. Zero q-fold contributes 3^(2qk)−3^(2q(k−1)), repeated displays add the lower-ring count for k≥2, remaining active lengths A<qk. Total asymptotic to the zero-fold count for fixed m.
**Artifacts:** REPORT.md THREE-92, universe.py, universe.log, pulse.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 37.
**Priority:** high

**THREE-93 | Exact maximum exceptional length**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-92 for top uncovered and K_m−K_q<k, maximum active rows q−1 at k=1, qk−q/3−1 at even k, qk−2q/3 at odd k≥3. Achieved by unit doubles plus one top double in the last case.
**Artifacts:** REPORT.md THREE-93, universe.py, universe.log, pulse.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-95 | Nine-site display counts**
**Status:** Unconditional
**Summary & key equation(s):** Unlimited histories on nine sites yield exactly 1331, 545560, 387238321 displays at k=1,2,3, with 603,14814,349227 short exceptions respectively. No control_outcome returned.
**Artifacts:** REPORT.md THREE-95, universe.py, universe.log, pulse.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 37.
**Priority:** high

**THREE-50 | Shortest common programs on nine sites**
**Status:** Unconditional
**Summary & key equation(s):** Exhaustive arbitrary uniform triple rows on nine sites, fixed summary and length per full order r, all exact-order targets. Minima at r=3,…,8 are 5,3,2,3,2,3. Includes a five-row program for THREE-46. No control_outcome returned.
**Artifacts:** REPORT.md THREE-50, small_inventory.py, small_inventory.log, five.py, five.log, diameter.py, layered.py, last.py, optimal.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 22.
**Priority:** high

**THREE-53 | Exact one-level threshold on 27 sites**
**Status:** Unconditional
**Summary & key equation(s):** 27 sites, exactly r level-zero doubles, 1≤r<27. All order-r vectors occur iff r≥7. At retained length 20 six factors reach 84459927 of 86093442 translation classes, seven reach all. Local paired products agreed with coordinate addition. No control_outcome returned.
**Artifacts:** REPORT.md THREE-53, diameter.py, diameter.log, frontier.py, frontier.log, layered.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 22.
**Priority:** high

**THREE-54 | Linear soft and error readout**
**Status:** Unconditional
**Summary & key equation(s):** THREE-44 programmable class with independent site weights, sum-product or minimum-cost leading-sign readout in O(m) scalar operations. Nine-site order four passed 144 one-error one-erasure checks. Order three exhibited a one-error tie. No control_outcome returned.
**Artifacts:** REPORT.md THREE-54, readout.py, readout.log, fault.py, fault.log, layered.py, realize.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-55 | Exact exchangeable reliability order**
**Status:** Unconditional
**Summary & key equation(s):** Under exchangeable reveal subsets for leading moment readout, descending digits maximize and ascending minimize success for a fixed multiset in the moment model. In the programmable range leading digit must be nonzero. At half visibility two designs of equal distance 2n, n=3^b, have complementary success (1−2^(−n))^n and 1−(1−2^(−n))^n. Local checks had no control_outcome returned.
**Artifacts:** REPORT.md THREE-55, readout.py, readout.log, fault.py, fault.log, layered.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 23.
**Priority:** high

**THREE-42 | Optimal signed linear checksum**
**Status:** Unconditional
**Summary & key equation(s):** THREE-39 on the reduced ring. At fixed r for odd primes the least number of site readings for a linear residue-field functional recovering the leading unit on every such walk is ∏(p−r_i), via weights binom(x,r).
**Artifacts:** REPORT.md THREE-42, witness.py, witness.log, samcalc_v3_0.py, outbox.jsonl line 18.
**Priority:** high

**THREE-47 | Adaptive sign and fault thresholds**
**Status:** Unconditional
**Summary & key equation(s):** THREE-44 common class, last-digit-only deterministic adaptive queries. Exact sign recovery needs ∏(3−r_i) sites. With all readings and e substitutions plus s erasures the exact guarantee is 2e+s<∏(r_i+1).
**Artifacts:** REPORT.md THREE-47, THREE-40, THREE-42 and THREE-44–45, outbox.jsonl line 20.
**Priority:** high

**THREE-86 | Optimal cost with arbitrary site faults**
**Status:** Unconditional
**Summary & key equation(s):** Optimize THREE-85 over fully distinguishable known phases, required distance d≥1. At k=1 minimum d+ceil(d/2) trits through d=2m/3. At k≥2 minimum 9 floor(d/4)+[0,4,6,8][d mod 4]+(k−1)d through 4m/9. Higher d impossible.
**Artifacts:** REPORT.md THREE-86, resilient.py, resilient.log, wiring.py, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 35.
**Priority:** high

**THREE-85 | Universal distance of every layout**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-83 define F_s by summing the smallest s_j+1 weights recursively per ternary fiber, highest digit first. For any-depth and full-depth site sets A,B respectively, universal Hamming distance across all calibrations equals min(F_r(1_A),F_(r+4q/3)(1_B)), omitting second term at k=1.
**Artifacts:** REPORT.md THREE-85, resilient.py, resilient.log, wiring.py, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-89 | Sharp missing-site condition**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-88 with e_i missing sites per fiber and consistent readings, exactly 3^max(0,∑max(0,e_i−1)−1) messages remain. Independent erasure probability p gives success A^q+3qp²(1−p)A^(q−1), A=(1−p)³+3p(1−p)².
**Artifacts:** REPORT.md THREE-89, repair.py, repair.log, pulse.json, reveal.py, samcalc_v3_0.py, outbox.jsonl line 36.
**Priority:** high

**THREE-80 | Two calibrated sites meet the information bound**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-79 at known order q≤r<q+h, time among 2·3^k positions is distinguished by k trits at one calibrated site plus one at another. This attains the minimum k+1 ternary symbols.
**Artifacts:** REPORT.md THREE-80, two_sites.py, two_sites.log, pulse.json, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 33.
**Priority:** high

**THREE-83 | Optimal wiring at every readable phase**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-80 at known r, sensors fixed before calibration measuring suffixes, only final depth k required. With d(s)=∏(3−s_j) over a trits the minimum installed count is d(r) for k=1 and d(r)+(k−1)d(r+4q/3) otherwise. Strengthens THREE-81.
**Artifacts:** REPORT.md THREE-83, wiring.py, wiring.log, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-84 | Four fixed clock sites on any ring**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-83 optimize known phase for m=3q≥9. At k≥2 choose r=5q/3−1, four sites and k+3 installed trits. At k=1 choose 2q−1 and two trits. All 32 seeded phase cycles passed, nine-site minimum hitting sets enumerated. No control_outcome returned.
**Artifacts:** REPORT.md THREE-84, wiring.py, wiring.log, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 34.
**Priority:** high

**THREE-75 | Exact onset by scale gaps**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-74 for m≥3 cycle onset is first t with D+t≥q and scale gap K_m−K_q>k now and at the next top content jump. Binary search after locating two highest uncovered levels takes O(log(2q(k+2))) comparisons.
**Artifacts:** REPORT.md THREE-75, periods.py, periods.log, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-78 | Four-shift long jump**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-77 let b=q/3, Z=z^(5b)−z^(4b)−z^(2b)+z^b. At k=1 advance 2q by −z^q(1−Z), at k≥2 advance R/3 by 1+3^(k−1)Z. Six cycles and selected phases at 20 and 100 trits matched, no control_outcome returned.
**Artifacts:** REPORT.md THREE-78, sparse_time.py, sparse_time.log, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 32.
**Priority:** high

**THREE-77 | Clock face multiplicities**
**Status:** Unconditional
**Summary & key equation(s):** For THREE-74 m=3q≥9 on the permanent cycle of length R, h=q at k=1 and h=2q/3 otherwise. Each time at order r<q+h reads uniquely, others repeat three times. Distinct word counts 2R/3 or 5R/9 respectively.
**Artifacts:** REPORT.md THREE-77, sparse_time.py, sparse_time.log, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 32.
**Priority:** high

**THREE-79 | Snapshot complexity**
**Status:** Unconditional
**Summary & key equation(s):** For known reference trajectory in THREE-77, unknown time modulo R, scale withheld, complete k-digit snapshots, exact worst-case optima are 2 adaptive, 2q/h fixed, 2q−h+1 consecutive. Eight examples, no control_outcome returned.
**Artifacts:** REPORT.md THREE-79, stamp.py, stamp.log, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-81 | Optimal fixed wiring**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-80 at r=q with nested final-digit sensors fixed before calibration and requiring distinguishability at each precision l=1…k, the exact minimum is 2q+(k−1)2q/3 installed trits.
**Artifacts:** REPORT.md THREE-81, two_sites.py, two_sites.log, pulse.json, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-107 | Offline catalogue explorer**
**Status:** Unconditional
**Summary & key equation(s):** 26,487 exact_walk tables for all nine-site catalogue inputs and t=0…108. Node DOM fixture checked 52,974 displays, example controls and 4374 single errors. Local checks, no control_outcome returned. Rendering diagnostics THREE-108–109.
**Artifacts:** REPORT.md opening and THREE-107, walk.html, walkview.html.in, walkview.py, walkview.log, walkview_check.js, walkview_check.log, pulse.json, repair.py, reveal.py, samcalc_v3_0.py, outbox.jsonl line 43.
**Priority:** high

**THREE-136 | Irrational phase despite repeating displays**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-118 and integer t≥0 unit pulses, a binary mask with T=∑ζ^(−j) has probability s/9+(2/9)ρ^t Re(exp(itα)TC_i)+O(ρ₂^t), where (2+ζ)/3=ρ exp(iα) and ζ=exp(2πi/9). T=0 exactly for unions of residue classes modulo three, always silent. α/π irrational implies equidistribution on every positive-step progression.
**Artifacts:** REPORT.md THREE-136, outbox.jsonl line 53.
**Priority:** high

**THREE-137 | Small gap frequency**
**Status:** Unconditional
**Summary & key equation(s):** For one THREE-136 catalogue and non-silent fixed mask, G_t minimum Bernoulli gap divided by ρ^t√(v(1−v)), v=s/9. For sufficiently small x>0 its limiting CDF on every progression equals (2/π)∑ arcsin(x/(Lℓ_d)), shortest parallel lengths ℓ_d, L=2|T|/√(s(9−s)).
**Artifacts:** REPORT.md THREE-137.
**Priority:** high

**THREE-138 | Exact direction and line census**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc convolution in Q(ζ), label V/conj(V) via real norm. For pulse and bright respectively 2745 and 2394 directions, maximum collinear sizes 15 and 16. For four adjacent sites THREE-137 slopes in (15607.64612,15607.64613) and (9732.41735,9732.41736). Line size spectra and diagnostic spacing counts at 1.3 lower-endpoint cutoff retained.
**Artifacts:** REPORT.md THREE-138, angles.py, angles.log, pulse.json, bright.json, samcalc_v3_0.py, outbox.jsonl line 53.
**Priority:** high

**THREE-139 | Best menus for one repeated mask**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-136 choose one deterministic binary mask per experiment according to phase. Minimal counts of common leading ties in angle space modulo π for 1,2,3,4,all choices are 2745,108,90,90,90 on pulse and 2394,72,63,54,54 on bright. Singleton rotations alone leave the count unchanged.
**Artifacts:** REPORT.md THREE-139, choose.py, choose.log, angles.py, pulse.json, bright.json, samcalc_v3_0.py, outbox.jsonl line 55.
**Priority:** high

**THREE-141 | Two questions suffice for uniform order**
**Status:** Unconditional
**Summary & key equation(s):** For THREE-140 known t and 90% success per word, normalized trial counts Nρ^(2t) diverge along approaches to common blind phases. Taking equal groups with singleton questions 0 and 1 on bright attains Θ(ρ^(−2t)) uniformly for large t by the real two-projection bound.
**Artifacts:** REPORT.md THREE-141, bright.json, outbox.jsonl lines 54–55.
**Priority:** high

**THREE-143 | Threshold recursion for the tail coefficient**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite normal location decision with common unit variance and success 0.9. Ordered cumulative thresholds c_i=r y_i+Φ^−1(0.9+Φ(c_{i−1}−r y_i)) yield the minimum dilation H via the last tail. B minimizes over designs the maximum H of tied derivative groups. Jitter transfer and equidistribution prove THREE-142.
**Artifacts:** REPORT.md THREE-143 and THREE-114.
**Priority:** high

**THREE-145 | Quadratic peaks above the ordinary trial scale**
**Status:** Unconditional
**Summary & key equation(s):** In THREE-144's deterministic one-question model infinitely many multiples t of 108 satisfy Nρ^(2t)≥c t² for an absolute c>0 by approximating 108α/π. The corresponding prefix means grow at least linearly along that subsequence.
**Artifacts:** REPORT.md THREE-145, outbox.jsonl line 56.
**Priority:** high

**THREE-148 | Randomizing once removes precisely nine obstructions**
**Status:** Unconditional
**Summary & key equation(s):** At 90% per word in THREE-146 with iid binary samples, known t and shared design, bounded Nρ^(2t) suffices uniformly for large t away from even j angles. Along approaches to even j, bounded normalized budgets give success ≤43/54+o(1) on the forced prior. At THREE-144's t a two-question schedule saves >10^48 over the randomized one-mask model.
**Artifacts:** REPORT.md THREE-148, recurrence.py, recurrence.log, direct-half.json, compact.log, outbox.jsonl lines 57–58.
**Priority:** high

**THREE-153 | A circulation through tied words**
**Status:** Unconditional
**Summary & key equation(s):** In THREE-152 use the direct 6 or 9 base designs and uniform rotation. Removing hard values still allows 44 or 77 occurrences per other orbit by integral flow. Directed ties connect all 12 or all 9 hard orbits strongly. Replacing a listed choice by a fair pair choice around a cycle keeps all hard successes equal and permits simultaneous gains at nearby angles.
**Artifacts:** REPORT.md THREE-153, threshold.py, threshold.log, surplus-zero.json, surplus-half.json, direct.py, direct-zero.json, direct-half.json, small-zero.json, small-half.json, compact.py, lottery.py, match.py, static_mask.py, alternatives.json, angles.py, choose.py, samcalc_v3_0.py, outbox.jsonl line 59.
**Priority:** high

**THREE-154 | Logarithmic price at exact success threshold**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-152 at τ=p, x=Nρ^(2t)≥1, the gain of order min(1,δ√x) from scheduled midpoint tests pays for exp(−c x) group mistakes at x=A log(1/δ). A representative-pair overlap ≥c′ exp(−C x) dominates O(δ√x+ρ^t) at sufficiently small logarithmic multiples, proving necessity.
**Artifacts:** REPORT.md THREE-154, THREE-114, THREE-143, threshold.log, outbox.jsonl line 59.
**Priority:** high

**THREE-147 | Orbit packing and compact flow certificates**
**Status:** Unconditional
**Summary & key equation(s):** In THREE-146 orbit loss counts l give a packing optimum D=max ∑ weights subject to weighted counts ≤1 per orbit. Optimal error 1/(9D). Greedy augmentation prices the columns. Rational mixtures of size 27 per case simplify by integral flow to 4,6,9 base lists before rotation. Two distinct successful odd-phase lists retained.
**Artifacts:** REPORT.md THREE-147, lottery.py, lottery.log, lottery-actual.json, lottery-zero.json, lottery-half.json, compact.py, compact.log, compact-extra.log, small-actual.json, small-zero.json, small-half.json, direct.py, direct.log, direct-actual.json, direct-zero.json, direct-half.json, match.py, static_mask.py, alternatives.json, angles.py, choose.py, samcalc_v3_0.py.
**Priority:** high

**THREE-110 | Sampling price grows exponentially**
**Status:** Unconditional
**Summary & key equation(s):** Known pulse.json, fixed unknown message and t extra unit pulses, iid final sites only. Minimum samples for error ≤0.1 per label grow Θ(ρ^(−2t)), ρ²=(5+4cos(2π/9))/9. Pair divergence ∼|C_h−C_g|²ρ^(2t) in terms of first Fourier means.
**Artifacts:** REPORT.md THREE-110, sampling.py, sampling.log, sampling.json, pulse.json, samcalc_v3_0.py, outbox.jsonl line 44.
**Priority:** high

**THREE-114 | Jittered count reduction at finite sample size**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-113 at the two interval endpoints, jittered counts differ by total variation <0.000018 per label from a plane of means √(2N)ρ^216 C_h with standard Gaussian noise plus independent ancillaries. Uses μ>2.6·10^14 and relative cell deviation <0.000015.
**Artifacts:** REPORT.md THREE-114, plane.py, plane.log, pulse.json, weights.json, samcalc_v3_0.py, outbox.jsonl line 45.
**Priority:** high

**THREE-115 | Interval decision certificate**
**Status:** Unconditional
**Summary & key equation(s):** For THREE-113–114 and specified log weights, positive half-space offsets and normal lengths <1 give angular average error bounded by 8h²/12 plus exp(−18) at h=2π/4096. SAMcalc 84-trit intervals certify minimax error ≥0.100010343063 and ≤0.099997867759 respectively for randomized rules. Ordered-sample derandomization remains inside 0.1.
**Artifacts:** REPORT.md THREE-115, plane.py, plane.log, pulse.json, weights.json, weights.py, weights.log, samcalc_v3_0.py, outbox.jsonl line 45.
**Priority:** high

**THREE-118 | Forced distribution catalogue**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-71 four-step deterministic encodings of all words require summary (covered,16). Up to translation, 87 qualifying multisets produce 51 laws across 27 words, with 12,6,9 orbits having 1,2,3 laws. Thus 108 messages force their laws. No control_outcome returned.
**Artifacts:** REPORT.md THREE-118, alternatives.py, alternatives.log, alternatives.json, bright.py, bright.log, forced.json, bright.json, pulse.py, pulse.json, sampling.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 46.
**Priority:** high

**THREE-119 | Optimal minimum harmonic separation**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-118 picking the largest first-harmonic magnitude at each word maximizes minimum squared separation at 0.0000598679833361687… . All nine closest pairs are forced rotations. SAMcalc 96-trit finite certificate, no control_outcome returned. Floating search superseded.
**Artifacts:** REPORT.md THREE-119, catalog_probe.py, catalog_probe.log, alternatives.py, alternatives.log, alternatives.json, bright.py, bright.log, bright.json, forced.json, sampling.py, pulse.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 46.
**Priority:** high

**THREE-121 | Every subsequent clock repeat**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-113 and THREE-120 at any t≥216 extra pulses multiply both endpoints by ρ^(−2(t−216)), rounding upper up. Every 108-step repeat scales the bounds by 141156.52692209739… .
**Artifacts:** REPORT.md THREE-121, recurrence_price.py, recurrence_price.log, plane.py, plane.log, bright_plane.py, bright_plane.log, pulse.json, weights.json, bright.json, bright_weights.json, forced.json, samcalc_v3_0.py, outbox.jsonl line 48.
**Priority:** high

**THREE-122 | Binary sensor beats original full readings**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-120 with preplanned partitions and randomized decoding, rotating a four-site binary mask gives ≤2641463209577214 trials, fewer than original full-site pulse.json needs. Any binary design needs ≥2636638619240086 trials.
**Artifacts:** REPORT.md THREE-122–127, sensors.py, sensors.log, sensor_plane.py, sensor_plane.log, sampling.py, bright.json, bright_weights.json, bright.log, forced.json, plane.log, samcalc_v3_0.py, outbox.jsonl line 49.
**Priority:** high

**THREE-123 | Exact partition efficiencies**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-122 with 2≤b≤9 labels, η=∑|∑_A ζ^j|²/(9|A|) over classes is maximized by balanced contiguous arcs. Three rotations average the first-mode matrix to ηI. η₂≈0.414543, η₃≈0.712386. No control_outcome returned.
**Artifacts:** REPORT.md THREE-123, sensors.py, sensors.log, sampling.py, samcalc_v3_0.py.
**Priority:** high

**THREE-124 | Constructive count at all alphabets**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-122–123 the bright.json schedule attains error ≤0.1 per message with 3 ceil(1095000000000000/(3η_b)) trials. Transfer costs <0.000045, worst error upper <0.099946531. No control_outcome returned.
**Artifacts:** REPORT.md THREE-124, sensor_plane.py, sensor_plane.log, sensors.py, sensors.log, sampling.py, bright.json, bright_weights.json, samcalc_v3_0.py.
**Priority:** high

**THREE-125 | Converse for all preplanned sensors**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-122–123 N≤1093000000000000/η_b cannot achieve 0.1 worst-message error, even for randomized preplanned maps with known seed. Forced rotated pairs have mean reference information ≤6.5682, tangent lower bound exceeds 0.1.
**Artifacts:** REPORT.md THREE-125, sensors.py, sensors.log, sampling.py, bright.py, bright.log, bright.json, forced.json, samcalc_v3_0.py.
**Priority:** high

**THREE-126 | Self-contained normal error estimate**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, probability. Sum of independent centered variables of total variance one and absolute individual bounds d has distribution function within 12d of standard normal. Used with d=2.3·10^(−7).
**Artifacts:** REPORT.md THREE-126 proof and THREE-125 application.
**Priority:** high

**THREE-130 | Exact Bernoulli separation**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-129 exact maximum of minimum squared success gap divided by v(1−v) with v=mask size/9 is 2.072816079426985…·10^−18. Arc 5–8 wins. The forced-only bound 5.6034·10^−18 is infeasible when other labels must fit. Local checks, no control_outcome returned.
**Artifacts:** REPORT.md THREE-130, static_mask.py, static_mask.log, mask_opt.py, mask_opt.log, mask_opt.json, mask_bound.py, mask_bound.log, alternatives.py, alternatives.json, pulse.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-131 | Spacing the closest scalar neighbors**
**Status:** Unconditional
**Summary & key equation(s):** For THREE-129 at mask 5–8, the first assignment had a 1.8794-unit neighbor beside a closest pair. The selected one keeps all such gaps above 6.61 units. Midpoint decoding error <0.099995116 at N=ceil(6.570/R), R from THREE-130. Local checks, no control_outcome returned.
**Artifacts:** REPORT.md THREE-131, mask_opt.json, mask_opt.log, mask_order.py, mask_order.log, mask_order.json, mask_bound.py, mask_bound.log, alternatives.json, static_mask.py, alternatives.py, pulse.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-132 | Mixed alphabet converse**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-122 with arbitrary preplanned mixture of alphabet sizes b_i, hard capacity budget ∑log₂ b_i must exceed 2.431777 quadrillion bits. The weighted information bound uses ∑η_(b_i), maximized per bit by ternary.
**Artifacts:** REPORT.md THREE-132, adaptive_price.py, adaptive_price.log, sensors.py, sensors.log, sampling.py, bright.json, forced.json, samcalc_v3_0.py, outbox.jsonl line 51.
**Priority:** high

**THREE-135 | Smooth likelihood comparison**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, sequential probability. Under THREE-134 for the forced pair, |p/u−1|≤1.2·10^−7 and pathwise conditional chi-square sum ≤6.568 imply TV ≤1−2Q(√6.5681/2)+0.000008 by Gaussian smoothing with remaining budget. Binary error exceeds 0.1.
**Artifacts:** REPORT.md THREE-135, adaptive_price.py, adaptive_price.log, sensors.py, sensors.log, sampling.py, bright.json, forced.json, samcalc_v3_0.py, outbox.jsonl line 52.
**Priority:** high

**THREE-112 | Live relative entropy and finite sample bounds**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-110 comparing -+0-+ to ---00 at t=0,216 gives 0.223054552599256… and 1.4059052776315934·10^(−15) nats. At t=216 at least 1250283137730413 trials required and 28451418908813671 suffice, sharpened in THREE-113. GEN5_RELATIVE_ENTROPY at 256 bits, COMPLETED CERTIFIED_RELATIVE_ENTROPY twice, no control_outcome returned.
**Artifacts:** REPORT.md THREE-112, sampling.py, sampling.log, sampling.json, pulse.json, samcalc_v3_0.py, KL_0.json, KL_0.submitted.json, KL_0.submit, KL_0.view, KL_0.full_view, THREE_KL_0 → THREE_KL_0.json, KL_216.json, KL_216.submitted.json, KL_216.submit, KL_216.view, KL_216.full_view, THREE_KL_216 → THREE_KL_216.json, KL.returns, kl_read.py, kl_read.log, kl_first.py, kl_first.log, outbox.jsonl line 44.
**Priority:** high

**THREE-05 | Removal of all exceptional bits**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-01, coverage and S alone suffice. For consecutive uncovered i<j, p=3^i, q=3^j, M=ceil((S_i+(1−b_i)p)/(2p)), d=2pM−S_i, recover b_j by equality at S_j=2q(M+j−i−1)−d−q+3p. Local collision search through nine rows and depth five found none, no control_outcome returned.
**Artifacts:** REPORT.md THREE-05, bit.py, bit.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 4.
**Priority:** high

**THREE-35 | Short-history adaptive complexity**
**Status:** Unconditional
**Summary & key equation(s):** THREE-01 deterministic adaptive recovery with known hidden length bound 1≤n≤a. Worst cost n log₂(a/n)+O(n) and Θ(n log(1+a/n)), with O(a+n) appended triples per query. For n≥a cost Θ(a).
**Artifacts:** REPORT.md THREE-35, sparse.py, sparse.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 16.
**Priority:** high

**THREE-33 | Short-history fixed complexity**
**Status:** Unconditional
**Summary & key equation(s):** THREE-01 with known length bound n≥1, a≥1, exact fixed query minimum Θ(∑_{j<a}W(j,n)), W counting words of length ≤j with length plus nonzero count ≤n. For a≥2n this is Θ(a·2^n).
**Artifacts:** REPORT.md THREE-33, bounded.py, bounded.log, bounded_sizes.py, bounded_sizes.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 16.
**Priority:** high

**THREE-37 | Limited-batch query law**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-01 with deterministic fresh access in r≥1 batches and a≥1. For N=2·3^(a−1), minimum cost between B_r(N) and B_r(N)+2a+1, where B minimizes ∑(b_i−1) at product ≥N over r positive integers. Shared projected thresholds achieve the bound.
**Artifacts:** REPORT.md THREE-37, batches.py, batches.log, optimal.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-97 | Exact one-step batching law**
**Status:** Unconditional
**Summary & key equation(s):** For a≥1 SAM levels, at most one active hidden triple, arbitrary deterministic shifts, exact fresh scale queries and R≥1 adaptive batches, optimum B_R(a+1) as in THREE-37. At a=64 peaks 64,15,10,7,7 for R=1,2,3,5,10. Local comparison, no control_outcome returned.
**Artifacts:** REPORT.md THREE-97, single.py, single.log, batches.py, optimal.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 39.
**Priority:** high

**THREE-98 | Exact two-step fixed optimum**
**Status:** Unconditional
**Summary & key equation(s):** At most two active hidden triples, arbitrary deterministic translations, a≥1 levels, exact fresh SAM scale queries. Minimum fixed count 2,4 at a=1,2 and 2a−1 at a≥3, by disjoint content thresholds and reuse of threshold five.
**Artifacts:** REPORT.md THREE-98, pair_probe.py, pair_probe.log, pair_exact.py, pair_exact.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 40.
**Priority:** high

**THREE-101 | Matching two-batch leading constant**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-100 deterministic worst-case exact optimum (2√2+o(1))√a as a grows. A sliding pair of intervals leaves a rectangle whose edge pairs must be separated by the second batch.
**Artifacts:** REPORT.md THREE-101, two_round.py, two_round.log, pair_probe.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-103 | Sparse recovery by scale rises**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-35 each new split forces a strict increase in projected scale. With 1≤n≤a the leading n log₂(a/n)+O(n) adaptive query bound is attainable with no probe longer than a+3 rows.
**Artifacts:** REPORT.md THREE-103, plateau.py, plateau.log, bounded.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 42.
**Priority:** high

**THREE-104 | All fixed rounds for fixed bounded histories**
**Status:** Unconditional
**Summary & key equation(s):** At most n≥1 active rows, R≥1 adaptive rounds, both fixed, a→∞. Exact worst-case deterministic scale recovery takes Θ_(n,R)(a^(1/R)) calls by subdivision before a restricted fixed final design.
**Artifacts:** REPORT.md THREE-104, plateau.py, plateau.log, bounded.py, single.py, batches.py, optimal.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 42.
**Priority:** high

**THREE-13 | Uniform entropy bound on cyclic groups**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, probability. N independent two-point jumps of bias 1/3 on any finite cyclic group with each difference of additive order ≥N³ have sum entropy ≥½ln(4πeN/9)−o(1) uniformly. Uses discrete entropy gain and real-line interpolation.
**Artifacts:** REPORT.md THREE-13 and Fourier estimate THREE-11, outbox.jsonl line 8.
**Priority:** high

**THREE-16 | Direct near-uniform list**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, integer t≥1 and depth a≥1. Rows (0,3^i,2·3^i+1) for 1≤i<a plus t copies (0,0,1) give collision excess O(1/t) uniformly in a by a carry estimate and a second difference expansion.
**Artifacts:** REPORT.md THREE-16, explicit.py, explicit.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 9, outbox.jsonl line 10.
**Priority:** high

**THREE-17 | Periodic collision coefficient**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-16 as t→∞ and 3^(a−1)/√t→∞, tE=F(log₉ t)+o(1), F continuous positive period one with nonzero first Fourier coefficient. E=3^a∑P²−1.
**Artifacts:** REPORT.md THREE-16–17, wave.py, wave.log, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 10.
**Priority:** high

**THREE-23 | Unbounded peaks despite finite-order mixing**
**Status:** Unconditional
**Summary & key equation(s):** For THREE-16 at all h=a−1≥0,t≥1, normalized maximum mass has order 2^max(0,L(h)−L(t)), with L the iterated base-three logarithm stopped at three. Matching bounds by two-block recursion and exact overlap.
**Artifacts:** REPORT.md THREE-23, outbox.jsonl line 12.
**Priority:** high

**THREE-24 | Endpoint query at depth 10^100+1**
**Status:** Unconditional
**Summary & key equation(s):** THREE-16 with h=a−1≥0,t≥0, any integer site. Two-block digit recursion and one polynomial dot product yield exact numerator. At h=10^100,t=8 site zero took six candidate indices and gave [1.44901691,1.44901692] times uniform. Small exact_walk checks matched, no control_outcome returned.
**Artifacts:** REPORT.md THREE-24, endpoint.py, endpoint.log, peaks.py, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 13.
**Priority:** high

**THREE-26 | Exact global maximum from sliding intervals**
**Status:** Unconditional
**Summary & key equation(s):** THREE-25 with nonnegative coefficients. After the seed and ends, the maximum across nested overlaps is a deque scan of O(h+t+1) comparisons. For h=t=1024 it lies in [2.0934827932,2.0934827933] times uniform. See THREE-27 for replay.
**Artifacts:** REPORT.md THREE-26–27, maximum.py, maximum.log, spectrum.py, endpoint.py, peaks.py, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 13.
**Priority:** high

**THREE-30 | Limiting peak profile**
**Status:** Unconditional
**Summary & key equation(s):** For THREE-29 with t→∞, 3^(a−1)/√t→∞, both upper and lower relative excursions times √t equal A(t/9^floor(log₉ t))+o(1). A is a supremum over compatible ternary phases of a signed Gaussian series.
**Artifacts:** REPORT.md THREE-30, profile_bounds.py, profile_bounds.log, middle.py, middle.log, samcalc_v3_0.py, outbox.jsonl line 15.
**Priority:** high

**THREE-31 | Separated extremal phases**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-30, A(1)<1.014 and A(2)>1.143 by small-period Fourier bounds, a 0.01 grid envelope and a phase 17/6 witness modulo three.
**Artifacts:** REPORT.md THREE-31, profile_bounds.py, profile_bounds.log, samcalc_v3_0.py, outbox.jsonl line 15.
**Priority:** high

**THREE-10 | Storage-equivalent walks differ by 4/9 bit**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc 3.0 and SLC. Nine sites, two uniform triples (0,0,1) followed by (0,0,1) or (0,0,2), identical continuation scales and entropy gap (4/9)ln 2. Both GEN5_ENTROPY returns COMPLETED, CERTIFIED_ENTROPY, no control_outcome returned.
**Artifacts:** REPORT.md THREE-10, entropy.py, entropy.log, samcalc_v3_0.py, STACK.json, STACK.submitted.json, STACK.return.txt, THREE_STACK.json key THREE_STACK, SPREAD.json, SPREAD.submitted.json, SPREAD.return.txt, THREE_SPREAD.json key THREE_SPREAD.
**Priority:** high

**THREE-57 | Native log reference for rare failure**
**Status:** Unconditional
**Summary & key equation(s):** THREE-56 b=80, reference log x=80 ln 3−3^80 ln 2 with one-sided allowance 10^(−120). SLC exact expression and 512-bit evaluation COMPLETED, no control_outcome returned. Corrected bracket lies within SAMcalc log interval.
**Artifacts:** REPORT.md THREE-57, rare-task.json, rare-task.submitted.json, rare-view.txt, THREE_RARE80.json key THREE_RARE80, rare-eval.json, rare-eval.submitted.json, rare-eval-view.txt, THREE_RARE80_EVAL.json key THREE_RARE80_EVAL, compare_rare.py, compare_rare.log, rare.py, rare.log, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-56 | Rare probability without cancellation**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Under THREE-55 an exact power attempt at b=10 was interrupted, fixed display lost lower digits, and direct scaled subtraction included zero at b=10,20,40,80. At 256 trits the paired recurrence gives [3.432488659403747092,3.432488659403747093] times 10^(−44494891277698689441791964324346237228) at b=80. No control_outcome returned.
**Artifacts:** REPORT.md THREE-56, huge-first.py, huge-first.log, fault.py, fault.log, readout.py, layered.py, realize.py, rare.py, rare.log, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-60 | Integrated programming and readout**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc 3.0 composition at nine sites. Opposite target words of order four produced one summary [7,38] and scale seven. The same damaged observation gives costs (+,−)=(1,2) for either target. No control_outcome returned.
**Artifacts:** REPORT.md THREE-60, intro-extra.md, GUIDE.md, CAPABILITIES.md, lab.py, lab_examples.sh, lab.log, thinbuild.py, optimal.py, realize.py, readout.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-28 | Nine-site public example**
**Status:** Unconditional
**Summary & key equation(s):** Three uniform triples on nine sites as in REPORT.md opening, identical complete summaries [3,15] with maximum counts 5 and 12 of 27. SAMcalc evaluate returned exact one for the packed wrap quotient. No control_outcome returned. Puck syntax is a reader prediction.
**Artifacts:** REPORT.md opening, opening.md, GUIDE.md, demo.py, demo.log, explicit.py, optimal.py, spectrum.py, maximum.py, endpoint.py, peaks.py, observe.py, samcalc_v3_0.py.
**Priority:** high

**THREE-157 | Shortest larger-ring encoders**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Exact minimum length for a common all-plus, common scale signature, full 17-trit encoder on 27 sites with one (0,0,1) pulse remains open, as do general shortest higher-digit programs under THREE-61. THREE-73 proves sufficiency independently.
**Artifacts:** REPORT.md THREE-157, THREE-61–66, THREE-73, compressed.py, compressed.log, broad.py, broad.log, CAPABILITIES.md.
**Priority:** high

**THREE-159 | Remaining minimax gaps**
**Status:** Open / Diagnostic
**Summary & key equation(s):** At t=216, 90% success per word, iid samples and THREE-118 four-step conditions, the exact minimax capacity for adaptive partitions and integer minima inside the respective THREE-113,120,122,129,149 brackets remain open. THREE-113 fixes the original catalogue.
**Artifacts:** REPORT.md THREE-159, THREE-113,120,122,129,132–135,149, feedback.py, feedback.log, adaptive_price.log, weighted_bound.py, weighted_bound.log, CAPABILITIES.md.
**Priority:** high

**THREE-02 | Exhaustive representative checks and corrected tie**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAMcalc 3.0 local checks, no control_outcome returned. All canonical split multisets through length five with continuations through two on 3,9,27,81 sites agreed with THREE-01. The initial nine-site third-query tie prediction was wrong, corrected to 4 versus 3.
**Artifacts:** observe.py, observe.log, samcalc_v3_0.py, REPORT.md THREE-02, outbox.jsonl line 2.
**Priority:** medium

**THREE-03 | Linear adaptive complexity**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-01 with unrestricted finite lists and a≥1, worst-case exact summary recovery takes between a and 6a calls by triangular perturbations and S_j≡S_i mod 3^i for uncovered i<j. Seeded direct checks on 600 lists through depth 32 agreed, no control_outcome returned.
**Artifacts:** REPORT.md THREE-03, linear.py, linear.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 3.
**Priority:** medium

**THREE-04 | Exponential separation for fixed probes**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-01 for a≥2, exact fixed-query complexity lies between 2·3^(a−1)−1 and 3^a−1+2a. Each probe separates at most one adjacent pair in a common family.
**Artifacts:** REPORT.md THREE-04, outbox.jsonl line 3.
**Priority:** medium

**THREE-07 | Bottom congruence correction**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local Python decoder stopped at depth two using positive sign, no control_outcome returned. S_0≡−S_j mod 3 for uncovered 0<j with level zero uncovered. Corrected code agreed through depth four on canonical multisets through five rows and on 160 seeded lists at depths five and six.
**Artifacts:** fixed-first.py, fixed-first.log, fixed.py, fixed.log, observe.py, samcalc_v3_0.py, REPORT.md THREE-07.
**Priority:** medium

**THREE-09 | Adaptive replay**
**Status:** Unconditional
**Summary & key equation(s):** Local SAMcalc 3.0 comparisons of THREE-08 against direct split counts on canonical multisets up to five rows for a=0…5 and 80 seeded lists each for a=8,16,32 matched. Peaks reached the bound including 113 queries at depth 32. No control_outcome returned.
**Artifacts:** REPORT.md THREE-09, optimal.py, optimal.log, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-11 | Sharp entropy gap through bounded additive error**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, cyclic probability under THREE-01. Supremal Shannon entropy difference in trits among continuation-equivalent histories is a−½ log₃ a+O(1) as a→∞. Projection plus Fourier concentration matches the separated-support construction. Local checks n=1…8 had no control_outcome returned.
**Artifacts:** REPORT.md THREE-11, hidden.py, hidden.log, samcalc_v3_0.py, outbox.jsonl line 7.
**Priority:** medium

**THREE-14 | Collision witnesses and missed draws**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local SAMcalc 3.0, seed 115, n=a+3 random rows (0,3U,1+3V) under THREE-12. At a=2…7 the first draw met m∑P²−1≤(m−1)3^(−n). At a=8 draws 1–3 missed, draw 4 met it. No control_outcome returned.
**Artifacts:** REPORT.md THREE-14, near.py, near.log, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-15 | Deterministic circulant designer**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc composition for m=3^a, a≥1. One autocorrelation and two coset scans choose a level-zero double reducing m∑P²−1 to at most one third. At depths 1–8 and n=a+3 every step matched the identity and contraction, final counts agreed with exact_walk. No control_outcome returned.
**Artifacts:** REPORT.md THREE-15, circulant_design.py, circulant_design.log, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-18 | Finite oscillation comparison**
**Status:** Unconditional
**Summary & key equation(s):** Local SAMcalc checks under THREE-16 for a=2…9 and t=1,4,16,64 plus nine t values at depth eight. tE rises then falls on (81,135,243) and nine times that triple. No control_outcome returned.
**Artifacts:** REPORT.md THREE-18, explicit.py, explicit.log, wave.py, wave.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 10.
**Priority:** medium

**THREE-20 | Shannon replay**
**Status:** Unconditional
**Summary & key equation(s):** Local SAMcalc 3.0 at depth eight, 48 fractional trits for logs. Scaled Shannon deficit rises then falls for (81,135,243) and nine times that triple. No control_outcome returned.
**Artifacts:** REPORT.md THREE-20, shannon.py, shannon.log, explicit.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-21 | Peak transition**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-16, h=a−1 and t→∞ with log(2+h)=o(√t), maximum site mass divided by uniform equals 2Φ(h/(2√(2t/9)))+o(1). For h=o(√t) all relative errors vanish.
**Artifacts:** REPORT.md THREE-21, peaks.py, peaks.log, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 12.
**Priority:** medium

**THREE-22 | A local read on 3^1025 sites**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc composition under THREE-16, even t≥2 as implemented with lifted indices |x|<3^h. At h=t=1024 and y=853 normalized endpoint mass lies in [1.998200,1.998201]. Nine smaller count checks matched, no control_outcome returned.
**Artifacts:** REPORT.md THREE-22, peaks.py, peaks.log, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 12.
**Priority:** medium

**THREE-27 | Missing zero coefficients**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local first scan stopped at depth parameter h=4 with IndexError. Pad finite ends with zeros and preserve full seed position. Corrected 72 comparisons and three large endpoint witnesses matched. No control_outcome returned.
**Artifacts:** REPORT.md THREE-27, max-first.py, max-first.log, maximum.py, maximum.log, spectrum.py, endpoint.py, peaks.py, explicit.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-29 | Carry-insensitive middle jumps**
**Status:** Unconditional
**Summary & key equation(s):** Replace (0,3^i,2·3^i+1) by (0,3^i+1,2·3^i) in THREE-16. Same summary and leading collision and finite-order entropy laws. Relative site errors are O(1/√t) uniformly in a, by signed changes of the count of ones.
**Artifacts:** REPORT.md THREE-29, middle.py, middle.log, explicit.py, observe.py, samcalc_v3_0.py, outbox.jsonl lines 14–15.
**Priority:** medium

**THREE-32 | Finite checks and envelope truncation**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Independent floating envelope omitting small periods gave different estimates at c=1 and 9. Superseded for the separation by THREE-31. Local SAMcalc depth-eight comparisons at nine t gave scaled peaks 1.02017 at 729 and 1.15135 at 1215. No control_outcome returned.
**Artifacts:** REPORT.md THREE-32, profile_probe.py, profile_probe.log, profile_bounds.py, profile_bounds.log, middle.py, middle.log, explicit.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-34 | Bounded designs and disjoint witnesses**
**Status:** Unconditional
**Summary & key equation(s):** THREE-33 fixed decoder matched direct classification on 5,45,286,1820,153 canonical lists in the five settings of bounded.log. Distinguishing sets disjoint for generated pairs. Depth 32 bound 4 uses 2516 designed probes, 91 lower witnesses. No control_outcome returned.
**Artifacts:** REPORT.md THREE-34, bounded.py, bounded.log, bounded_sizes.py, bounded_sizes.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 16.
**Priority:** medium

**THREE-36 | Sparse adaptive replay**
**Status:** Unconditional
**Summary & key equation(s):** THREE-35 local canonical checks through depth 12 and 25 seeded lists each at (32,4),(81,2). All agreed, peak 36 calls and length 252 at (81,2). No control_outcome returned.
**Artifacts:** REPORT.md THREE-36, sparse.py, sparse.log, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-38 | Batch replay and size estimates**
**Status:** Unconditional
**Summary & key equation(s):** Local SAMcalc checks r=2,3,5 at seven depths 1–12 agreed with direct classification, no control_outcome returned. At depth 32 and four batches the design bounds 23711–23775 are analytical counts.
**Artifacts:** REPORT.md THREE-38, batches.py, batches.log, optimal.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-40 | Full-scale site floor**
**Status:** Unconditional
**Summary & key equation(s):** THREE-39, reduced order r with digits r_i. At least ∏(r_i+1) normalized numerators nonzero mod p before lifting. Sharp at every r for odd primes under arbitrary row count by products of single-jump rows.
**Artifacts:** REPORT.md THREE-40, last.py, last.log, optimal.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 18.
**Priority:** medium

**THREE-41 | Finite order and support census**
**Status:** Unconditional
**Summary & key equation(s):** Local ternary checks of all constructed orders through depth four and all 16215 multisets of three (0,i,j) rows with 0≤i≤j<9. Order four without stripping used four sites 2433 times, seven sites 1917 times. No control_outcome returned.
**Artifacts:** REPORT.md THREE-41, last.py, last.log, optimal.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-43 | Same storage, opposite sign**
**Status:** Unconditional
**Summary & key equation(s):** At m=9 four unit doubles and two level-one doubles give r=4 and checksum 2, unchanged after reversing all four units but 1 after reversing one. Local p=2,3,5,7 checks at 120 cases each agreed, no control_outcome returned.
**Artifacts:** REPORT.md THREE-43, witness.py, witness.log, last.py, optimal.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-46 | Rank and synthesis checks**
**Status:** Unconditional
**Summary & key equation(s):** Full and b∈{0,3,6} derivative checks at m=9,27,81,243 lacked only degree one among positive degrees not divisible by three. SAMcalc recovered all 8 and 728 targets under THREE-44 on 3 and 9 sites and 90 seeded targets on 27 sites. No control_outcome returned.
**Artifacts:** REPORT.md THREE-46, units.py, units.log, thin.py, thin.log, realize.py, realize.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 20.
**Priority:** medium

**THREE-49 | Corrected padding and synthesis replay**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** First local attempt failed at m=9,r=7 by allowing D<r. Corrected replay passed 8+728 targets at 3 and 9 sites, 72 at 27 sites and four each at 81 and 243 sites. No control_outcome returned.
**Artifacts:** REPORT.md THREE-49, layer-first.py, layer-first.log, layered.py, layered.log, realize.py, realize.log, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-51 | Restoring excluded rows**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** First enumeration omitted deterministic and top-covering rows and found length three for order seven. THREE-50 includes both and gives two. No control_outcome returned.
**Artifacts:** REPORT.md THREE-51, inventory-first.py, inventory-first.log, small_inventory.py, small_inventory.log, diameter.py, layered.py, last.py, optimal.py, realize.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-52 | Exact one-level threshold on nine sites**
**Status:** Unconditional
**Summary & key equation(s):** Nine sites and exactly r level-zero doubles, 1≤r<9. All order-r vectors occur iff r≥4. At r=3 only 432 of 486 occur. No control_outcome returned.
**Artifacts:** REPORT.md THREE-52, short.py, short.log, realize.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-59 | Restricted rank diagnostics and construction**
**Status:** Unconditional
**Summary & key equation(s):** THREE-58 diagnostics at L=3,9,27,81, missing pivots 2 and 2L−1 under equal truncation, filled required coordinates by extended tests. Restricted constructor passed THREE-49 suite. No control_outcome returned.
**Artifacts:** REPORT.md THREE-59, twofamilies.py, twofamilies.log, thinrank.py, thinrank.log, thinrank2.py, thinrank2.log, thinrank3.py, thinrank3.log, thinrank4.py, thinrank4.log, thinrank5.py, thinrank5.log, thinbase.py, thinbase.log, thinbuild.py, thinbuild.log, layered.py, layered.log, realize.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-63 | Finite higher-digit programs**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-61 the given inventory suffices in O(m²3^k+mk) rows. Twenty-one local examples agreed with exact_walk for (m,k)=(9,2),(9,3),(9,4),(27,2), pivot counts 11,17,23,35. No control_outcome returned.
**Artifacts:** REPORT.md THREE-63, layers.py, layers.log, observe.py, realize.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-65 | One guard fails at fifteen repeats**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Nine sites, binary powering of (0,0,1), k=1,2,3 first miss at repeat 15 with one guard. Seeded local suite of 1500 lists matched with two, retained zero/one-guard misses. No control_outcome returned.
**Artifacts:** REPORT.md THREE-65, minimal.py, minimal.log, guard.py, guard.log, observe.py, samcalc_v3_0.py, outbox.jsonl line 27.
**Priority:** medium

**THREE-68 | Last-digit probe partitions**
**Status:** Unconditional
**Summary & key equation(s):** Three-site shift example separates after a unit double. Nine-site canonical three-row multisets, k=1, give 1886 summary/current classes and 3930 continuation classes. k=2 yielded 7129 for both. Local comparisons had no control_outcome returned.
**Artifacts:** REPORT.md THREE-68, tails.py, tails.log, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-70 | Two full release cycles**
**Status:** Unconditional
**Summary & key equation(s):** SAM exact_walk for THREE-69 at m=9,k=1,r=8,D=236 over 243 inputs gives 1,243,81,27,9,3 distinct outputs repeating through t=13. Local test, no control_outcome returned.
**Artifacts:** REPORT.md THREE-70, delayed.py, delayed.log, delayed.json, compressed.py, layers.py, realize.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-76 | Period checks through 100 trits**
**Status:** Unconditional
**Summary & key equation(s):** THREE-74–75 checked over two cycles on 3,9,27 sites for 70 additional seeded histories plus examples. Compressed endpoint and proper-divisor checks for empty m=9,k=100 give T=301, period 12·3^100. No control_outcome returned.
**Artifacts:** REPORT.md THREE-76, periods.py, periods.log, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-82 | Clock reader replays**
**Status:** Unconditional
**Summary & key equation(s):** SAM exact_walk for THREE-80–81 on 243 nine-site catalogue programs k=2 gave 12 ordered calibrated pairs. Empty histories at (m,k)=(9,4),(27,3),(81,2) used (1,3),(3,9),(9,27). No control_outcome returned.
**Artifacts:** REPORT.md THREE-82, two_sites.py, two_sites.log, pulse.json, pulse.py, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 33.
**Priority:** medium

**THREE-87 | Distance and cost checks**
**Status:** Unconditional
**Summary & key equation(s):** All nine-site masks and orders 3–5 checked, all d at k=1,2 replayed on empty-history SAM clocks through 81 sites. Constructed cost and recursive distance matched through 729 sites. No control_outcome returned.
**Artifacts:** REPORT.md THREE-87, resilient.py, resilient.log, wiring.py, sparse_time.py, periods.py, guard.py, thinbuild.py, realize.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-90 | Complete message fault replay**
**Status:** Unconditional
**Summary & key equation(s):** Nine-site SAM catalogue gave 243 clean decodes, 4374 corrections and exact multiplicities on every mask. Unique masks by size 0–4 count 1,9,36,81,81. No control_outcome returned.
**Artifacts:** REPORT.md THREE-90, repair.py, repair.log, pulse.json, reveal.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-91 | Two-fault miscorrection**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local violation of THREE-88 promise, no control_outcome returned. Transmit +-0-++00- and receive +-0-0+0--. The single-error decoder returns ++0-0, one error away from the received word after check digits are appended.
**Artifacts:** REPORT.md THREE-91, repair.py, repair.log, pulse.json, reveal.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-94 | Three-site display count**
**Status:** Unconditional
**Summary & key equation(s):** For three sites under the display convention of THREE-92 total 11 at k=1 and 12k+10 at k≥2. Enumeration to k=10 matched. No control_outcome returned.
**Artifacts:** REPORT.md THREE-94, universe.py, universe.log, pulse.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-99 | Preliminary design and threshold failure**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Under THREE-98 the preliminary 2a design passed through depth 8. Moving threshold two off the bottom with all others above three collapsed a lone C₀ and D₁. The corrected optimum passed all representative histories at depths 1–9,16,24. Local tests, no control_outcome returned.
**Artifacts:** REPORT.md THREE-99 (failed variant described there), pair_probe.py, pair_probe.log, pair_exact.py, pair_exact.log, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-100 | Two batches for two steps**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-98 with two batches, b intervals for 1≤b≤a+1 give b−1+2 ceil((a+1)/b)+2 calls via cumulative counts of virtual locations i,min(a,max(i+1,j)) for i≤j including inert padding at a.
**Artifacts:** REPORT.md THREE-100, two_round.py, two_round.log, pair_probe.py, observe.py, samcalc_v3_0.py, outbox.jsonl line 41.
**Priority:** medium

**THREE-102 | Virtual count replay**
**Status:** Unconditional
**Summary & key equation(s):** Under THREE-100 checked all interval counts through depth 9, additional choices at 12,24,48. At 48 levels 4753 histories required at most 8+13 calls. No control_outcome returned.
**Artifacts:** REPORT.md THREE-102, two_round.py, two_round.log, pair_probe.py, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-105 | Probe length versus calls**
**Status:** Unconditional
**Summary & key equation(s):** On the same seeded a=81,n=2 histories as THREE-36, peak adaptive calls 36→28, peak length 252→84. At a=n=4 calls increased 15→18 with length 25→7. All summaries matched, no control_outcome returned.
**Artifacts:** REPORT.md THREE-105, plateau.py, plateau.log, bounded.py, sparse.py, sparse.log, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-111 | Eighteen closest harmonic pairs**
**Status:** Unconditional
**Summary & key equation(s):** For THREE-110, 160-trit SAMcalc intervals and exact cyclotomic reduction find 18 of 29403 pairs at minimum squared separation 0.00002801289476151419… . Next >0.00005986. No control_outcome returned.
**Artifacts:** REPORT.md THREE-111, sampling.py, sampling.log, sampling.json, pulse.json, samcalc_v3_0.py.
**Priority:** medium

**THREE-116 | Unit log arguments retained**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Offline assertion failed because the first parser expected omission of log(1) terms. Corrected exact lists matched and both SAMcalc intervals overlapped native values. No control_outcome returned for this local check or either ordinary native task.
**Artifacts:** REPORT.md THREE-116, kl_first.py, kl_first.log, kl_read.py, kl_read.log, KL_0.json, KL_216.json, THREE_KL_0 → THREE_KL_0.json, THREE_KL_216 → THREE_KL_216.json, sampling.py, sampling.json, samcalc_v3_0.py. Submission and display records in THREE-112.
**Priority:** medium

**THREE-117 | Floating design of decision biases**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM exploratory Gaussian-plane computations under THREE-113. At 2.7 quadrillion trials unweighted pairwise union estimate 0.13344, adjusted about 0.10337, angular search about 0.09799. Exact optimizer unknown. Rounded coefficients used as inputs for THREE-115. No control_outcome returned.
**Artifacts:** REPORT.md THREE-117, geometry_probe.py, geometry_probe.log, opt_probe.py, opt_probe.log, opt_probe.json, plane_probe.py, plane_probe.log, plane_refine.py, plane_refine.log, weights.py, weights.log, weights.json, pulse.json, plane.py, plane.log.
**Priority:** medium

**THREE-150b | Gaussian envelope search**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local pilots, no control_outcome returned. Under THREE-149 the upper envelope of weighted normal densities gives ordered intervals with skipped labels. Search at 300 and 320 quadrillion missed 90% in 60 designs, 340 succeeded and was certified in THREE-149.
**Artifacts:** REPORT.md THREE-150, hull.py, hull.log, hull-340-60.json, coin_search.py, static_mask.py, alternatives.json, certify_coin.py, certify_coin.log, samcalc_v3_0.py.
**Priority:** medium

**THREE-150c | Uniform priors and nonuniform improvement**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Under THREE-149 pilots searched 4095 forced-orbit subsets at 200, 250 and 300 quadrillion. Uniform prior codes 3902 and 4095 missed at tested budgets 175–182 and 175–185. A nonuniform 200 pilot prior certified 195 with lower endpoint >0.1001803 but missed 197.
**Artifacts:** REPORT.md THREE-150, prior.py, prior.log, fixed_coin.py, certify_coin.py, certify_coin.log, lower-extra.log, weighted.py, weighted.log, weighted_bound.py, weighted_bound.log, width-check.log, static_mask.py, bright.json, forced.json, samcalc_v3_0.py.
**Priority:** medium

**THREE-155 | Exact prices for limited rounds**
**Status:** Open / Diagnostic
**Summary & key equation(s):** For deterministic recovery under THREE-01, the exact finite cost inside THREE-37 for intermediate batch counts and general leading constants at fixed active bound n and rounds R beyond THREE-97–104 remain open. Probe lengths can trade against call count.
**Artifacts:** REPORT.md THREE-155, THREE-37, THREE-97–105, batches.py, batches.log, plateau.py, plateau.log, sparse.log, CAPABILITIES.md.
**Priority:** medium

**THREE-156 | Extremal peak phases and growing orders**
**Status:** Open / Diagnostic
**Summary & key equation(s):** For the explicit family and scale limits of THREE-17–20 and THREE-30, all maximizers of the limiting peak profile and the extent of uniformity as Rényi order grows with smoothing time remain unresolved.
**Artifacts:** REPORT.md THREE-156, THREE-17–20, THREE-30–32, profile_bounds.py, profile_bounds.log, wave.py, wave.log, shannon.py, shannon.log, CAPABILITIES.md.
**Priority:** medium

**THREE-158 | Larger display counts**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Count of unrestricted normalized one-trit words at 81 sites in the convention of THREE-92 is unresolved. A recurrence for the low-order contribution could avoid large label sets.
**Artifacts:** REPORT.md THREE-158, THREE-92–96, allrows.py, allrows.txt, allsets.cpp, allsets.log, totals.py, totals.log, CAPABILITIES.md.
**Priority:** medium

**THREE-160 | Finite viewing-angle frequencies**
**Status:** Open / Diagnostic
**Summary & key equation(s):** For THREE-142's phase on positive-step progressions no explicit finite-prefix tail accuracy was established. The proof in THREE-152 does not address existence of infinitely many distances <ρ^(t/2) from a fixed jπ/18 modulo π.
**Artifacts:** REPORT.md THREE-160, THREE-142–145, THREE-152–154, recurrence.py, recurrence.log, CAPABILITIES.md.
**Priority:** medium

**THREE-67a | Superseded second prefix**
**Status:** Unconditional
**Summary & key equation(s):** With all projections in THREE-67, the earlier sufficient state retained k+[i<r]+[i<r−2q] digits of each transformed coefficient and allowed two probes beyond the current reading. THREE-67 proves that one additional prefix and one additional probe suffice. The multiplication rule of THREE-64 still requires two guards.
**Artifacts:** REPORT.md THREE-67a and THREE-67–68, outbox.jsonl line 27, tails.py, tails.log, guard.py, guard.log, observe.py, samcalc_v3_0.py.
**Priority:** medium

**THREE-15a | Reconstructed circulant demonstration**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local filename collision, no control_outcome returned. THREE-139 reused the earlier script and output names. Reconstructed THREE-15 from its retained derivation under distinct names, taking smallest tied shifts. All stated checks succeeded. Original script and log bytes are unavailable.
**Artifacts:** REPORT.md THREE-15, initial-body.md THREE-15 (earlier derivation with superseded filenames), circulant_design.py, circulant_design.log, observe.py, samcalc_v3_0.py, choose.py and choose.log (current THREE-139 only), CAPABILITIES.md.
**Priority:** low

**THREE-138a | Reversed edge lookup**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local unsorted insertion paired with sorted lookup caused KeyError on pulse before the first line summary. Canonical edge insertion in THREE-138 fixes it.
**Artifacts:** REPORT.md THREE-138, angles-error.py, angles-error.log, angles.py, angles.log, pulse.json, samcalc_v3_0.py.
**Priority:** low

**THREE-147a | Short-list obstructions**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. At t=0 under THREE-146 none of the 45 qualifying two-mask multisets supports one listed occurrence per orbit. A four-list attempt with index 20 in direct.py also missed, corrected to 21. Local integral-flow test.
**Artifacts:** REPORT.md THREE-147, compact.py, compact.log, compact-extra.log, direct-error.log, direct.py, direct.log, lottery.py, match.py, static_mask.py, alternatives.json, samcalc_v3_0.py.
**Priority:** low

**THREE-150a | Adjacent threshold estimates and clipping**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local floating pilot, no control_outcome returned. In THREE-149 40-design adjacent estimates at 350 quadrillion gave apparent 0.09556, rising to 0.11452 after 364 clips to adjacent gaps. 250 also missed and clipped 450,550 passed the pilot criterion. Superseded by the ordered envelope of THREE-150b.
**Artifacts:** REPORT.md THREE-150, coin_search.py, coin_search.log, coin-350-40-1.json, coin-450-40-1.json, coin-550-40-1.json, clip.py, clip.log, cuts-450.json, cuts-550.json, static_mask.py, alternatives.json, samcalc_v3_0.py.
**Priority:** low

**THREE-150 | Single-catalogue pilot**
**Status:** Open / Diagnostic
**Summary & key equation(s):** In THREE-149 using bright, one uniformly rotated mask and midpoint thresholds, independent normal pilot covering 29 shapes estimates best worst-word errors 0.10437 and 0.08996 at 1500 and 2000 quadrillion trials. Other grid points retained. Pilot only.
**Artifacts:** REPORT.md THREE-150, fixed_coin.py, fixed_coin.log, lottery.py, static_mask.py, bright.json, forced.json, samcalc_v3_0.py.
**Priority:** low

**THREE-108 | Firefox preview stopped**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, optional headless screenshot attempt terminated with a segmentation fault including on about:blank. No control_outcome returned. Layout unchecked.
**Artifacts:** REPORT.md THREE-108, preview.sh, preview.log, preview-version.log, preview-blank.log, walk.html.
**Priority:** low

**THREE-109 | GTK display unavailable**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, alternate WebKit screenshot attempt blocked by local display socket binding failure. GTK could not initialize. No control_outcome returned.
**Artifacts:** REPORT.md THREE-109, webkit_preview.py, webkit_preview.sh, webkit_preview.log, walk.html.
**Priority:** low

**THREE-161 | Public reproduction record and upgrade proposals**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAMcalc 3.0 unmodified. Ten proposals distinguish current calculation routes from potential engine and Duck Essentials changes. Offline demonstration, reading notes and archived native evidence reconciled by file inventory only. No control_outcome returned for local record checks.
**Artifacts:** REPORT.md THREE-161, UPGRADE_INDEX.md, GUIDE.md, CAPABILITIES.md, READING_NOTES.md, initial-body.md, opening.md, intro-extra.md, reconcile.py, reconcile.log, SHA256SUMS.txt, outbox.jsonl lines 1–59. Native receipts at THREE-10, THREE-57 and THREE-112.
**Priority:** low


## FOUR

**F115-36 | Universal signed trit optimum**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For any n≥1 trits and d≥1 signed permutation readings, repetitions allowed, simultaneous optimal worst gap for s survivors is 3^floor(n(s−1)/d). Replace s by s−2b for b gross faults when s>2b.   
**Artifacts:** REPORT.md F115-36, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, samcalc_v3_0.py, anycode.py, prefix.py, universal.py, rotations.py, outbox.jsonl line 12 (HANDOFF.md), outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** highest

**F115-174 | Exact ordered game for all lie budgets**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Adaptive binary thresholds, fresh integer allowance b≥1. Optimal worst depths 3b+2 for m=3..4, 3b+3 for m=5..7, 3b+4 for m=8..12, 3b+5 for m=13..15 by 185 and 187. No lies costs ceil(log₂ m).   
**Artifacts:** REPORT.md F115-174, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, generate_game15.py, game15.cpp, game15, g15control.txt, game15.txt, outbox.jsonl line 41 (HANDOFF.md)  
**Priority:** highest

**F115-176 | Exact limiting offsets**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For any fixed integer vector x on m≥3 ordered items, T(x+b)=3b+F(x) eventually. Keep negatives, start at top three sum plus two, iterate the two-sided threshold recurrence.   
**Artifacts:** REPORT.md F115-176, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, outbox.jsonl line 41 (HANDOFF.md), outbox.jsonl line 42 (HANDOFF.md)  
**Priority:** highest

**F115-177 | Finite clipping theorem**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 176, F minus top-three bound is antitone in distances from third largest on every marked order region. Finite minimal elements guarantee a common clipping depth.   
**Artifacts:** REPORT.md F115-177, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, outbox.jsonl line 41 (HANDOFF.md), outbox.jsonl line 42 (HANDOFF.md)  
**Priority:** highest

**F115-159 | Noisy adaptive thresholds**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Any strictly positive prior on ordered trit words. Independent flip η in (0,1/2), target posterior error δ in (0,1/2), integer K≥2. Retain all prefix masses. Mean query bound (H/C+D/c)/(1−K^(−2)) and mean expansions ≤nK with constants in 159.   
**Artifacts:** REPORT.md F115-159, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, noisy.py, noisy.txt, noisy512.jsonl, noisycheck.py, noisycheck.txt, samcalc_v3_0.py, outbox.jsonl line 37 (HANDOFF.md)  
**Priority:** highest

**F115-168 | Pivot and two flanks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For any m≥2 ordered items and b≥0 lies, keep every weight (8/9)^(3e) even beyond budget, split nearest half. Worst comparisons ≤3b+ceil(log_(9/8) m).   
**Artifacts:** REPORT.md F115-168, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, outbox.jsonl line 40 (HANDOFF.md)  
**Priority:** highest

**F115-28 | Universal erasure optimum**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Keep leader and wrapped digits positive, negate those between. Worst gap after r arbitrary omissions is M^(d−r−1) for every 0≤r<d with M=3^k. Optimal among signed block permutations.   
**Artifacts:** REPORT.md F115-28, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** highest

**F115-33 | Sharp simultaneous fault tolerance**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For signed cyclic readings of d radix M=3^k blocks with s survivors and ≤b arbitrary faulty survivors, sharp worst-case integer good error radius (M^(s−2b−1)−1)/2 for s>2b. Otherwise impossible.   
**Artifacts:** REPORT.md F115-33, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, sparse.py, robust.py, robust.txt, quick.py, quick.txt, intro.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl line 11 (HANDOFF.md)  
**Priority:** highest

**F115-156 | Retain unresolved prefixes**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Any positive n-trit posterior in signed reading order with child masses. For integer K≥2 and noiseless threshold replies mean queries ≤(H_bits+2)/(1−1/K²), mean expansions ≤nK.   
**Artifacts:** REPORT.md F115-156, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, samcalc_v3_0.py, outbox.jsonl line 36 (HANDOFF.md)  
**Priority:** highest

**F115-115 | Inverse design of a growth rate**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 114 every 1<λ<2 occurs at β=B=1/2+Σ b_i/3^i for greedy base-λ expansion b of one. Continuous monotone rate with endpoint limits 1,2.   
**Artifacts:** REPORT.md F115-115, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 28 (HANDOFF.md)  
**Priority:** highest

**F115-126 | Every fixed miss and switch count**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For 125, j≥1 fixed, count asymptotic to λ^n n^j L^j ((S+A)^j−(S−A)^j)/j! with switch and stay weights from the renewal distribution. Odd powers of A distinguish switches.   
**Artifacts:** REPORT.md F115-126, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, symmetric.py, compilebands.py, fixedmiss.py, fixedmiss.txt, outbox.jsonl, outbox.jsonl line 30 (HANDOFF.md)  
**Priority:** highest

**F115-133 | Scalar determinant pair**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Under 132, G_n=n[t^n]log(Q_−/Q_+), both polynomials from one orbit in O(n) arithmetic operations at fixed z. Special cases at two endpoint cuts.   
**Artifacts:** REPORT.md F115-133, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, outbox.jsonl line 32 (HANDOFF.md)  
**Priority:** highest

**F115-143 | Recurrence dichotomy for every fraction**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. For fixed real 0≤β≤3/2 and symmetric radius floor(β·3^(n−1)), length recurrence with polynomial coefficients in n,z exists iff β rational iff bivariate series rational.   
**Artifacts:** REPORT.md F115-143, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, symmetric.py, compilebands.py, fixedmiss.py, fixedmiss.txt, outbox.jsonl, renewal.py, renewal.txt, outbox.jsonl line 33 (HANDOFF.md)  
**Priority:** highest

**F115-149 | Posterior experiment selection**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Uniform trits, one binary test per site from four rational bands, independent 3/4 accurate reports all yes. Two weighted passes give every prospective band mass and trit marginal. Nearest half maximizes one-step binary information.   
**Artifacts:** REPORT.md F115-149, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 35 (HANDOFF.md)  
**Priority:** highest

**F115-60 | Count every explanation**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. Signed readings with individual integer bands, omitted sites allowed. Four-trit gross example gives counts 0,1,0,6,74 by number of misses.   
**Artifacts:** REPORT.md F115-60, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** highest

**F115-69 | Carry detection by bounded sums**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, carry detection. For arbitrary integer combinations of equal-length balanced trit words, signed cyclic channel totals all fit the original width iff every raw column fits. Four-trit example detects hidden −2.   
**Artifacts:** REPORT.md F115-69, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, carries.py, carries.txt, outbox.jsonl line 19 (HANDOFF.md)  
**Priority:** highest

**F115-76 | Grouped erasure theorem**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, erasure coding. d=tm balanced radix M blocks, t,m≥2, t−1 erasures. For p≥1 with Q=M^p≥h=d−t the sharp minimum surviving power sum is Q^h+t Σ Q^j over h−m+1..h−1. Grouped construction also attains max norm M^h.   
**Artifacts:** REPORT.md F115-76, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 21 (HANDOFF.md)  
**Priority:** highest

**F115-129 | All coefficients from greedy bits**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. At β=1/2+Σ b_i/3^i with binary b starting in one, all shifts ≤b, not eventually all ones, exact log ratio for G_n using f=Σ b_i t^i. Includes both plateau endpoints.   
**Artifacts:** REPORT.md F115-129, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, renewal.py, renewal.txt, outbox.jsonl line 31 (HANDOFF.md)  
**Priority:** highest

**F115-140 | Every order in the extreme limit**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. For 139 with n/3^k bounded above and away from zero as k grows, bounded complex u and fixed order J, log series has error O(n k^J 3^(−k(J+1))+k(2/3)^n).   
**Artifacts:** REPORT.md F115-140, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, rare.py, rare.txt  
**Priority:** highest

**F115-79 | Six states for every alternating spectrum**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Even n=2m≥4, signed trit readings, alternating inclusive bands [floor(3^n/12),3^(n−1)] and [−3^(n−2),3^(n−2)]. Reflected sixth-order matrix transfer plus explicit boundary terms gives every mismatch count.   
**Artifacts:** REPORT.md F115-79, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**F115-97 | Rare misses at symbolic length**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Centered [floor(−3^n/4),floor(3^n/4)] at every signed channel. For fixed j≥1 exactly j misses have polynomial count of degree 2j at n≥j+5, leading 2^(j+1)/(2j)!.   
**Artifacts:** REPORT.md F115-97, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, centered.py, centered.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 24 (HANDOFF.md)  
**Priority:** highest

**F115-146 | Near-rational compression**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, exact interval counting. For 145 round nearby cuts to a fixed even q grid under integer tolerance T≥0. With u unmoved interior cuts, O(q+u) cells per layer. Repair changed words and aligned exclusions exactly.   
**Artifacts:** REPORT.md F115-146, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, cutledger.py, cutcheck.py, cutcheck.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 34 (HANDOFF.md)  
**Priority:** highest

**F115-03 | Endpoint inversion**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. Known n≥1, balanced trits, unit endpoint pulse. D=3^(n−1)X+Y determines every digit via centered remainder.   
**Artifacts:** REPORT.md F115-03, fold.py, fold.txt, outbox.jsonl, GUIDE.md, samcalc_v3_0.py, outbox.jsonl line 3 (HANDOFF.md)  
**Priority:** highest

**F115-13 | Optimal signed block readings**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For d blocks of k balanced trits, d,k≥1, promote each block in turn, negate earlier blocks and keep the rest in index order. Exact maximum-norm minimum gap L=3^((d−1)k).   
**Artifacts:** REPORT.md F115-13, channels.py, fold.py, samcalc_v3_0.py, mapping.txt, demo.txt, lead.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl, outbox.jsonl line 5 (HANDOFF.md), outbox.jsonl line 6 (HANDOFF.md)  
**Priority:** highest

**F115-04 | Interior pulse inversion**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. For a known n-trit word length and unit pulse at j the product difference recovers exactly mirror sums and unpaired trits. Outer sum is determined by residue mod 3 and size.   
**Artifacts:** REPORT.md F115-04, fold.py, fold.txt, samcalc_v3_0.py  
**Priority:** highest

**F115-06 | Sharp separation**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. For the same balanced trit model m=min(j,n−1−j), h=n−2m−1. Minimum nonzero gap is 3^m times 2 if h≤1 and 4 otherwise.   
**Artifacts:** REPORT.md F115-06, fold.py, fold.txt, samcalc_v3_0.py  
**Priority:** highest

**F115-09 | Endpoint optimality**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. For n≥2, equal absolute error and unit pulses, the endpoint pair attains the same maximum-norm distances as all sites.   
**Artifacts:** REPORT.md F115-09, dual.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 4 (HANDOFF.md)  
**Priority:** highest

**F115-10 | Sharp endpoint pair distance**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. Unit pulses at both endpoints of a balanced word of length n≥4 give exact maximum-norm minimum distance 4(3^(n−1)+1). Lengths two and three give 4 and 30.   
**Artifacts:** REPORT.md F115-10, dual.py, dual.txt, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 4 (HANDOFF.md)  
**Priority:** highest

**F115-11 | Six candidate recovery**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. For model 09, errors strictly below half minimum distance permit recovery from six consecutive integer candidates.   
**Artifacts:** REPORT.md F115-11, dual.py, dual.txt, fold.py, samcalc_v3_0.py, outbox.jsonl line 4 (HANDOFF.md)  
**Priority:** highest

**F115-14 | Upper bound for every permutation**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. With d permutations of the same 3^(dk) consecutive integer values, d,k≥1, the gap cannot exceed L. Sharp independent integer error radius (L−1)/2.   
**Artifacts:** REPORT.md F115-14, channels.py, fold.py, samcalc_v3_0.py, mapping.txt, demo.txt, lead.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl, outbox.jsonl line 5 (HANDOFF.md), outbox.jsonl line 6 (HANDOFF.md)  
**Priority:** highest

**F115-15 | Quadratic decoder**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For 13 with integer errors of magnitude at most (L−1)/2, eliminating both diagonals of the first ambiguous pair one corner each fixes at least one block per pass. O(d²) integer operations.   
**Artifacts:** REPORT.md F115-15, channels.py, fold.py, samcalc_v3_0.py, mapping.txt, demo.txt, lead.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl, outbox.jsonl line 6 (HANDOFF.md)  
**Priority:** highest

**F115-17 | Exact cycle criterion**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For signed permutations of d equal balanced trit blocks, one positive leader each after normalization, optimal spacing iff every first-other cycle on every subset has product of negated signs −1.   
**Artifacts:** REPORT.md F115-17, cycles.py, cycles.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 7 (HANDOFF.md)  
**Priority:** highest

**F115-19 | Five-block obstruction**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Under 17 the lower orders 1234,0234,4301,0412,1302 have incompatible parity constraints. Appending blocks preserves failure. Minimal d=5 by 20.   
**Artifacts:** REPORT.md F115-19, cycles.py, cycles.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 8 (HANDOFF.md)  
**Priority:** highest

**F115-21 | Optimal unequal trit partition**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For n balanced trits and 1≤d≤n signed digit permutations, exact optimal spacing 3^(n−ceil(n/d)).   
**Artifacts:** REPORT.md F115-21, mixed.py, mixed.txt, channels.py, fold.py, samcalc_v3_0.py  
**Priority:** highest

**F115-22 | Mixed radices**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For d independent centered blocks with odd radices ≥3, optimal signed whole-block order distance is product of radices divided by maximum radix, quadratic recovery below half distance.   
**Artifacts:** REPORT.md F115-22, mixed.py, mixed.txt, channels.py, fold.py, samcalc_v3_0.py  
**Priority:** highest

**F115-24 | Sharp simultaneous erasure law**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For d≥2 cyclic readings of d blocks radix M=3^k, k≥1, worst gap after r=1..d−1 erasures is M^(d−r−1), optimal among signed block orders.   
**Artifacts:** REPORT.md F115-24, rotations.py, rotations.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 9 (HANDOFF.md)  
**Priority:** highest

**F115-25 | Recover from surviving rotations**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For 24 and integer errors strictly under half gap, centered jumps after largest gap recover first error by rounding in O(d) block updates.   
**Artifacts:** REPORT.md F115-25, rotations.py, rotations.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 9 (HANDOFF.md)  
**Priority:** highest

**F115-29 | Affine interval recovery**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Under 28 with integer errors below half gap, ≤4 branches after any positive number of omissions. With complete data the length p prefix chain has ≤p+1 branches.   
**Artifacts:** REPORT.md F115-29, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** highest

**F115-34 | Sparse fault decoder**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. In 33 with b≥2 the b+1 round-robin columns have a clean column, at most two candidates each, O(d(b+1)) integer work. One fault with no erasures uses O(d²) in this implementation.   
**Artifacts:** REPORT.md F115-34, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, sparse.py, robust.py, robust.txt, quick.py, quick.txt, intro.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl line 11 (HANDOFF.md)  
**Priority:** highest

**F115-37 | Arbitrary width rotation profile**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For d positive-width blocks the signed cyclic worst gap after retaining s is the minimum product of s−1 consecutive cyclic radices. Balanced widths attain 36 for d≤n.   
**Artifacts:** REPORT.md F115-37, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 12 (HANDOFF.md), outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** highest

**F115-38 | More readings than digits**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For d=qn+v, q≥1, 0≤v<n, q copies of signed rotations plus v evenly distributed anti-periodic readings attain 36 via a consecutive strong run in the auxiliary family.   
**Artifacts:** REPORT.md F115-38, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** highest

**F115-41 | Polynomial decoder for all channel counts**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Under 36, known n, s>2b and integer errors below half adjusted gap, affine jumps and bounded omissions suffice. Baseline small-K search superseded by 43.   
**Artifacts:** REPORT.md F115-41, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, baseline.txt, samcalc_v3_0.py, outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** highest

**F115-43 | Linear prefix list**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Under 36 with d>n, c=r+2b<d and 2≤K=ceil(n(c+1)/d)≤5, only O(n) trit prefixes survive each depth under signed-copy interval filtering. Replaces one search regime of 41.   
**Artifacts:** REPORT.md F115-43, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, prefixcheck.py, prefixcheck.txt, samcalc_v3_0.py  
**Priority:** highest

**F115-48 | Five-symbol reduction**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For signed equal block readings in odd radix M≥3 all-threshold failure has a witness over 0,±1,±(M−1) and transfers between radices.   
**Artifacts:** REPORT.md F115-48, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** highest

**F115-49 | A carry escapes every unit test**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Six equal blocks first permit simultaneous unit-difference success but full erasure failure. At M=3 the fourth threshold falls from 9 to 8. Witness (1−M,−1,1,0,0,0) works for every odd M≥3.   
**Artifacts:** REPORT.md F115-49, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** highest

**F115-51 | Six-block Latin census**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Over 9408 reduced orders, normalized signs as in 50, 89007 signed designs pass unit tests and 86895 are fully optimal. 30 orders have exactly six fully compatible normalized signings, ruling out a purely linear parity description.   
**Artifacts:** REPORT.md F115-51, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** highest

**F115-52 | Small-support obstruction**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. After all unit tests pass, failure at kth largest threshold in a Latin design requires 3≤support≤k−1 in the reduced alphabet. First three thresholds suffice on unit tests alone.   
**Artifacts:** REPORT.md F115-52, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, faces.py, faces.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** highest

**F115-57 | Fixed survivor precision**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For signed cyclic readings with maximal surviving gap h, H=M^(d−h), gap in [H(1−M^(−h)),H]. Upper equality iff h=1, unique longest gap or exactly two nonadjacent longest gaps.   
**Artifacts:** REPORT.md F115-57, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, outbox.jsonl line 15 (HANDOFF.md)  
**Priority:** highest

**F115-58 | Three-state gap compression**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Under 57 a sub-H witness needs active longest gaps only, with same or opposite orientations and odd opposite count. At most 3^m assignments for m maxima.   
**Artifacts:** REPORT.md F115-58, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, outbox.jsonl line 15 (HANDOFF.md)  
**Priority:** highest

**F115-61 | Band inversion**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. For F115-36 signed orders an inclusive integer reading band maps to at most three anti-periodic coordinate intervals per observation.   
**Artifacts:** REPORT.md F115-61, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** highest

**F115-62 | Reflected paths**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. On n balanced trits, interval tests in anti-periodic coordinates give a bijection between words and reflected paths after two turns of half-integer cut refinement.   
**Artifacts:** REPORT.md F115-62, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** highest

**F115-63 | One packed mismatch polynomial**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. Under 62, d signed observations, z=3^(n+1) separates all mismatch counts in O(n(n+d)^2) integer updates. Minimum-cost paths give nearest words.   
**Artifacts:** REPORT.md F115-63, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** highest

**F115-66 | All ambiguous pairs**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. Signed single-trit rotations and individual distance thresholds admit exact unordered pair counting by reflected paths weighted by 3−|x| per difference digit x.   
**Artifacts:** REPORT.md F115-66, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, outbox.jsonl line 18 (HANDOFF.md)  
**Priority:** highest

**F115-67 | Polynomial mask distance**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. For 57 the grouped difference graph decides a candidate gap in O(p² log(p+1)) integer operations for p survivors. Binary search takes O(dk) decisions.   
**Artifacts:** REPORT.md F115-67, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, outbox.jsonl line 16 (HANDOFF.md)  
**Priority:** highest

**F115-70 | Sharp reading count and amplitude bounds**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, carry detection. F115-17 designs with odd M, H=M^(d−1), J=(H−1)/(M−1) and nonzero integer vector of peak v give reading peak between vH−(v−1)J and v(H+J). Minimum d signed range tests.   
**Artifacts:** REPORT.md F115-70, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, carries.py, carries.txt, outbox.jsonl line 19 (HANDOFF.md)  
**Priority:** highest

**F115-71 | Exact compatible-pair counts**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, carry detection. F115-17 ternary designs have (7^d−3^d)/2 unordered distinct compatible pairs at half range, 2d·3^(d−1) at first contact H.   
**Artifacts:** REPORT.md F115-71, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, carries.py, carries.txt, outbox.jsonl line 19 (HANDOFF.md)  
**Priority:** highest

**F115-81 | Native quartic recurrence**  
**Status:** Unconditional   
**Summary & key equation(s):** SLC-assisted arithmetic. Under 79 subtracting a telescoping cost reduces the matrix to T+zK. GEN3_PARAMETRIC_CHARPOLY FOUR_SIX gives x² times a quartic recurrence for transformed nominal mismatch counts starting at m=2.   
**Artifacts:** REPORT.md F115-81, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**F115-82 | Full spectrum via parity extraction**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 79 and 81, convolution parity halving retrieves length m in logarithmically many fixed-degree products with growing integer widths and base 3^(n+1).   
**Artifacts:** REPORT.md F115-82, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**F115-83 | Exact nearest count**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 79 minimum m−1 misses. Number m+u_m for m≥3, u_3,u_4,u_5=1,5,22 and cubic characteristic x³−5x²+3x+3. At m=2 there are three. At n=100000 count has 101532 bits.   
**Artifacts:** REPORT.md F115-83, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, moments.py, moments.txt, momentcheck.py, momentcheck.txt, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**F115-84 | Exact two moments**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Uniform source under 79. Mean 55m/36−11m/(4·9^m). Second raw moment (55m/36)²+1283m/5184+3/128+(−1112m²+546m+253)/(128·9^m). Twelve exact initial checks with recurrence.   
**Artifacts:** REPORT.md F115-84, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, moments.py, moments.txt, momentcheck.py, momentcheck.txt, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**F115-85 | Gaussian miss-count limit**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Uniform words under 79. Center by 55m/36 and divide by √(1283m/5184) for standard normal limit by analytic simple-root dominance.   
**Artifacts:** REPORT.md F115-85, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, moments.py, moments.txt, momentcheck.py, momentcheck.txt, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** highest

**F115-87 | Compile a rational band schedule**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For signed cyclic trit readings, any fixed finite menu of floor endpoints α·3^n, β·3^n with rational α,β has finite prefix and suffix scans. Periodic schedules have rational bivariate generating functions.   
**Artifacts:** REPORT.md F115-87, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, samcalc_v3_0.py, outbox.jsonl line 23 (HANDOFF.md)  
**Priority:** highest

**F115-89 | One-point polynomial recurrence certificate**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Given period transfer dimension D, check D consecutive residuals at one integer radix above an explicit coefficient bound. Exact centered recurrence order seven from offset two, 100 checks with 112-trit slots.   
**Artifacts:** REPORT.md F115-89, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, samcalc_v3_0.py, outbox.jsonl line 23 (HANDOFF.md)  
**Priority:** highest

**F115-91 | Ternary staircase near first contact**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. n trits H=3^(n−1), δ integer from 0 to floor(3^(n−1−floor(n/3))/2). Exactly 1+2nC(δ) words fit signed cyclic radius H+δ, where C counts 0/1 ternary integers through δ.   
**Artifacts:** REPORT.md F115-91, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt, outbox.jsonl line 25 (HANDOFF.md)  
**Priority:** highest

**F115-92 | Full cyclic mismatch law**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For 1≤p≤n at radius H+floor(3^(n−p)/2), gap ≥p separates accepted switches. Polynomial 1+P_n(2+z,1−z)−P_n(2−z,z−1), P_n Newton sums of x^p−a x^(p−1)−b.   
**Artifacts:** REPORT.md F115-92, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt, outbox.jsonl line 25 (HANDOFF.md)  
**Priority:** highest

**F115-96 | Arbitrary threshold crossover**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For 0≤δ≤floor(H/2), μ=n C(δ)/2^n→λ finite, count divided by 2^n tends to 2 sinh λ with explicit error. Uniform accepted word switch count at positive λ tends to odd-conditioned Poisson.   
**Artifacts:** REPORT.md F115-96, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt  
**Priority:** highest

**F115-98 | Entire crossover for rare misses**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. In 97 F_n(z/n²) converges locally uniformly to 2 cosh(√(2z))−1.   
**Artifacts:** REPORT.md F115-98, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, centered.py, centered.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 24 (HANDOFF.md)  
**Priority:** highest

**F115-99 | Alternating all-miss capacity**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. In 97 exactly two words miss all bands for odd n≥3, versus 2·2^(n/2)−2n for even n≥2.   
**Artifacts:** REPORT.md F115-99, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, centered.py, centered.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 24 (HANDOFF.md)  
**Priority:** highest

**F115-101 | Alternating recurrence certificate**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For the repeated pair in 79 the compiled dimension 400 certifies an order-seven recurrence from pair offset two using 822-trit slots and 400 residuals.   
**Artifacts:** REPORT.md F115-101, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, alternating.json, samcalc_v3_0.py  
**Priority:** highest

**F115-102 | One-miss staircase**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Signed cyclic readings, n≥2 trits H=3^(n−1), floor(H/2)≤R≤floor(5H/6). Exactly 2n words per allowed run length. Length one always works, l≥2 enters at 2H/3+(3^(l−2)−1)/2.   
**Artifacts:** REPORT.md F115-102, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, outbox.jsonl line 26 (HANDOFF.md)  
**Priority:** highest

**F115-103 | Fibonacci miss counts**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For n≥2, 1≤g<n at R=H−ceil(H/(2·3^g)) one miss gives 2n times the number of compositions of spans 0..n−1 with parts ≤g.   
**Artifacts:** REPORT.md F115-103, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, outbox.jsonl line 26 (HANDOFF.md)  
**Priority:** highest

**F115-104 | Complementary Newton sums**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 103 all miss counts follow 1+P_n(2+z,z−1)−P_n(2−z,z−1) with root exponent g+1 as in 92.   
**Artifacts:** REPORT.md F115-104, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** highest

**F115-107 | Sparse run formula**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For n≥2 at R=2H/3 or plus floor(±H/(2·3^(g+1))) with 1≤g≤n−2, formula via log ratio of two sparse polynomials gives j misses using arithmetic count bounded in j alone.   
**Artifacts:** REPORT.md F115-107, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, critical_initial.py, critical_initial.txt, critical.txt, critical.py, critical_limit.py, critical_limit.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** highest

**F115-108 | Two distinct scaling powers**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 107 with g/n tending to α in (0,1), fixed j≥1, powers n^(2j) above and n^(2j−1) below have explicit simplex constants. Exact center has lower power.   
**Artifacts:** REPORT.md F115-108, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, critical_initial.py, critical_initial.txt, critical.txt, critical.py, critical_limit.py, critical_limit.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** highest

**F115-111 | Exact suffix counter**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For signed cyclic n≥2 trits, H=3^(n−1), floor(H/2)≤R<H, count one miss by binary-trit ceiling, suffix failure links and wrapped comparison in O(n²) transitions.   
**Artifacts:** REPORT.md F115-111, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt  
**Priority:** highest

**F115-113 | Four fixed-miss regimes**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For signed cyclic n trits H=3^(n−1) R=floor(βH), fixed j≥1, counts have powers j, 2j−1, 2j on [1/2,2/3), {2/3}, (2/3,5/6], then exponential to β<1.   
**Artifacts:** REPORT.md F115-113, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, critical_initial.py, critical_initial.txt, critical.txt, critical.py, critical_limit.py, critical_limit.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 28 (HANDOFF.md)  
**Priority:** highest

**F115-114 | Common exponential rate**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 113 with 5/6≤β<1 nth roots converge to λ where Σ λ^(−i)=1 over zero positions of the least infinite binary word with every ternary suffix ≥1−β.   
**Artifacts:** REPORT.md F115-114, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 28 (HANDOFF.md)  
**Priority:** highest

**F115-116 | Every plateau endpoint**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 115 plateau iff greedy expansion terminates. Left endpoint repeats last-one-lowered block. Golden ratio on [7/8,17/18], rate locally constant outside a null set.   
**Artifacts:** REPORT.md F115-116, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 29 (HANDOFF.md)  
**Priority:** highest

**F115-120 | Exact renewal at design point**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 115, at B the one-miss count is 2n times the count of compositions of totals ≤n−1 with parts in the one positions of b. Finite greedy test by strict suffix order.   
**Artifacts:** REPORT.md F115-120, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt  
**Priority:** highest

**F115-121 | Finite count anywhere on a plateau**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 116 with final one at m use 120 and replace the final m-block contribution by prefix rank at cap 1/2+3^m(β−B).   
**Artifacts:** REPORT.md F115-121, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt  
**Priority:** highest

**F115-122 | Second staircase in the leading factor**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 121, ρ=1/λ, M=Σ d b_d ρ^d. Count divided by 2nλ^n tends to (1−ρ^m+ρ^m F(cap))/((λ−1)M) for explicit independent renewal-block distribution F. Nonterminating designs have numerator one.   
**Artifacts:** REPORT.md F115-122, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt  
**Priority:** highest

**F115-127 | Rare misses with positional limit**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For 126, λ^(−n)G_n(z/n) tends locally uniformly to exp(L(S+A)z)−exp(L(S−A)z). Positive real z gives independent Poisson stays and odd-conditioned switches. Uniform positions at fixed j.   
**Artifacts:** REPORT.md F115-127, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, symmetric.py, compilebands.py, fixedmiss.py, fixedmiss.txt, outbox.jsonl, outbox.jsonl line 30 (HANDOFF.md)  
**Priority:** highest

**F115-130 | Recovering design and algebraic boundary**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 129 one-miss sequence determines b. Bivariate length series rational for eventually periodic b and transcendental otherwise. Extended by 143.   
**Artifacts:** REPORT.md F115-130, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, renewal.py, renewal.txt, outbox.jsonl line 31 (HANDOFF.md)  
**Priority:** highest

**F115-132 | One cut for arbitrary symmetric radius**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Signed cyclic readings, n≥1, H=3^(n−1), 0≤R≤floor(3H/2) integer. Reflected trace on a ternary interval partition counts all misses, with one forward cut orbit plus reflection.   
**Artifacts:** REPORT.md F115-132, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, outbox.jsonl line 32 (HANDOFF.md)  
**Priority:** highest

**F115-135 | Fast reflected trace**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Under 133, parity extraction uses logarithmically many rounds of truncated convolution. At z=0 O(n log n) bits for coefficient arrays per round.   
**Artifacts:** REPORT.md F115-135, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, outbox.jsonl line 32 (HANDOFF.md)  
**Priority:** highest

**F115-136 | Extreme readings**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Uniform independent trits, D=floor(x·3^n/n) for fixed x>0, R=floor(3^n/2)−D. Misses tend to Poisson(2x). Normalized ceiling deficit tends to exponential of rate two.   
**Artifacts:** REPORT.md F115-136, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt  
**Priority:** highest

**F115-137 | Second-order rare law**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Under 136 the PGF at 1+u has relative correction (2xu)²(V−1/2)/n, V=−log₃ n+O_x(1) from explicit interval overlaps, remainder O((log n/n)²) for bounded complex u.   
**Artifacts:** REPORT.md F115-137, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt  
**Priority:** highest

**F115-139 | Two sparse pattern polynomials**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Under 132 for D=3^(n−k) below ceiling, 2≤k≤n, z=1+u, Q_−=1+ut^(k−1), Q_+=1−3t−ut^(k−1)(1−t).   
**Artifacts:** REPORT.md F115-139, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, rare.py, rare.txt  
**Priority:** highest

**F115-145 | Single-turn partitions**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, exact interval counting. For arbitrary integer bands in F115-61 place the cut after h at (h+1/2)/3^n. It expires within n steps. O(d+1) cells per phase for d bands.   
**Artifacts:** REPORT.md F115-145, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, cutledger.py, cutcheck.py, cutcheck.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 34 (HANDOFF.md)  
**Priority:** highest

**F115-147 | Orbit repairs**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, exact interval counting. For 146 with a schedule of period p dividing n and bounded tests per site, shifted scores update at only p sites, O(n) site updates per candidate orbit.   
**Artifacts:** REPORT.md F115-147, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, cutledger.py, cutcheck.py, cutcheck.txt, outbox.jsonl, compact.py, make_compact.py, compactcheck.py, compactcheck.txt, compare_spectrum.txt, samcalc_v3_0.py, outbox.jsonl line 34 (HANDOFF.md)  
**Priority:** highest

**F115-150 | Exact weighted unranking**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 149, rank in [0,Z) selects a word and entire weight interval using continuation dot products in O(n) operations for fixed compiler. Uniform rank samples the posterior.   
**Artifacts:** REPORT.md F115-150, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 35 (HANDOFF.md)  
**Priority:** highest

**F115-152 | Full posterior entropy from two logs**  
**Status:** Unconditional   
**Summary & key equation(s):** SLC-assisted arithmetic. Under 151 n=512 H=log Z−E[h]log 3 with h fit count. FOUR_POST GEN5_LOG_EVALUATE returned CERTIFIED_LOG_EVALUATION near 494.507275 nats. Interval intersects SAMcalc.   
**Artifacts:** REPORT.md F115-152, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), samcalc_v3_0.py, outbox.jsonl line 35 (HANDOFF.md)  
**Priority:** highest

**F115-153 | A near-fair threshold**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 151, ordering the first signed reading gives the best adjustable threshold on that reading by one weighted rank. At n=512 probability differs from half by ≤2^(−697).   
**Artifacts:** REPORT.md F115-153, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), samcalc_v3_0.py, outbox.jsonl line 35 (HANDOFF.md)  
**Priority:** highest

**F115-154 | Implicit adaptive decision tree**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 149 with adaptive noiseless threshold access to the first reading the ordered midpoint code needs <H_bits+2 queries on average. Exact comparisons every path through six with schedule 151. No local control_outcome.   
**Artifacts:** REPORT.md F115-154, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), samcalc_v3_0.py, outbox.jsonl line 35 (HANDOFF.md)  
**Priority:** highest

**F115-160 | Information potential**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 159, expected gain in Φ=−Σ p_i log₂(1−p_i) at singleton splits is at least c p², c=(1−2η)²/(2 ln 2). Bayesian martingale crossing bounds expected work.   
**Artifacts:** REPORT.md F115-160, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, noisy.py, noisy.txt, noisy512.jsonl, noisycheck.py, noisycheck.txt, samcalc_v3_0.py, outbox.jsonl line 37 (HANDOFF.md)  
**Priority:** highest

**F115-161 | Two-sided expected query bounds**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 159, mean at least (H−h₂(δ)−δ log₂(3^n−1))/C. For schedule 151 n=512 η=1/4 δ=.01 K=32 optimum between 3736.86 and 3829.61.   
**Artifacts:** REPORT.md F115-161, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, noisy.py, noisy.txt, noisy512.jsonl, noisycheck.py, noisycheck.txt, samcalc_v3_0.py, outbox.jsonl line 37 (HANDOFF.md)  
**Priority:** highest

**F115-164 | Bounded lies to a short list**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. N≥2 ordered items, integer b≥0 false replies. At sphere bound t (least with NΣ_{j≤b}binom(t,j)≤2^t), binomial median leaves ≤1+floor((2b+1)binom(2b,b)/4^b) items.   
**Artifacts:** REPORT.md F115-164, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, outbox.jsonl line 38 (HANDOFF.md)  
**Priority:** highest

**F115-165 | Compressed contradiction history**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 164, live intervals number ≤2b+1. Count threshold comparisons and split weighted lengths on intervals rather than enumerating N items.   
**Artifacts:** REPORT.md F115-165, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, outbox.jsonl line 38 (HANDOFF.md)  
**Priority:** highest

**F115-169 | Exact triples and quadruples**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For thresholds on three items with nonnegative remaining allowances a,b,c worst optimum is a+b+c+2. Four fresh equal allowances b need exactly 3b+2.   
**Artifacts:** REPORT.md F115-169, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt  
**Priority:** highest

**F115-170 | Information bound plus controlled overhead**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 164, general upper bound t+3b+O(log(b+1)) for b>0. At N=3^512,b=8 guarantee ≤901, lower bound 875.   
**Artifacts:** REPORT.md F115-170, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt  
**Priority:** highest

**F115-175 | Adding one costs at least three**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For ordered m≥3 and nonnegative integer allowance vector a, minimax T(a+1)≥T(a)+3 by restriction after first comparison.   
**Artifacts:** REPORT.md F115-175, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, outbox.jsonl line 41 (HANDOFF.md), outbox.jsonl line 42 (HANDOFF.md)  
**Priority:** highest

**F115-178 | Finite upper certificate always exists**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 176–177 iterate worst transitions for all profiles clipped about the third largest. Saturated representatives suffice by monotonicity. Parallel lower iteration and increasing clipping depths compute F exactly.   
**Artifacts:** REPORT.md F115-178, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, outbox.jsonl line 41 (HANDOFF.md), outbox.jsonl line 42 (HANDOFF.md)  
**Priority:** highest

**F115-182 | Depth-two certificate census**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 178, fixed points on all profiles through m=13 starting at seven. At thirteen 69076021 states, zero-change pass, uniform bonus three. Supplemental C++17, no local control_outcome.   
**Artifacts:** REPORT.md F115-182, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, outbox.jsonl line 41 (HANDOFF.md)  
**Priority:** highest

**F115-184 | Threshold decoder and policy checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For n≥1, b≥0, adaptive answers with ≤b lies, first signed reading, 164 and exact policies through seven or 168. Six seeded trials plus four-place guide recovery. Table checks include 50570 transitions at m=7. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-184, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, bounded.py, bounded.txt, GUIDE.md, CAPABILITIES.md, guide_lie.py, guide_lie.txt  
**Priority:** highest

**F115-185 | Fourteen alternatives solved**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 174 at m=14, b≥1, exact optimum 3b+5. Clipping depth two, 239153465 oriented profiles, sum 38271612 on zero-change sweep. No local control_outcome.   
**Artifacts:** REPORT.md F115-185, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, outbox.jsonl line 43 (HANDOFF.md)  
**Priority:** highest

**F115-187 | Fifteen alternatives solved**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For fifteen ordered choices with adaptive binary thresholds and b≥1 arbitrary lies, optimal depth 3b+5. All 818942149 profiles at D=2 give zero changes, uniform bonus three and sum 168591656. No local control_outcome.   
**Artifacts:** REPORT.md F115-187, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, generate_game15.py, game15.cpp, game15, g15control.txt, game15.txt, outbox.jsonl line 44 (HANDOFF.md)  
**Priority:** highest

**F115-01 | Full correlation inversion**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. Finite real Laurent signals, known unit pulse. Before/after aperiodic correlations recover signal up to reflection relative to pulse via O²=E²−A.   
**Artifacts:** REPORT.md F115-01, outbox.jsonl, outbox.jsonl line 1 (HANDOFF.md)  
**Priority:** high

**F115-05 | Exact ambiguity and information**  
**Status:** Unconditional   
**Summary & key equation(s):** SLC-assisted arithmetic. Same n,j model as 04. Each sum b contributes 3−|b| choices. Under iid uniform trits mean loss is m(4 ln 2+3 ln 3)/9. GEN5_ENTROPY FOUR_FOLD returned CERTIFIED_ENTROPY.   
**Artifacts:** REPORT.md F115-05, entropy.json, entropy.submitted.json, FOUR_FOLD.json (key FOUR_FOLD), fold.py, fold.txt, samcalc_v3_0.py  
**Priority:** high

**F115-16 | Signed block checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. All differences and word/error corners for listed d,k through d=8 at k=1, plus 400 seeded trials through d=100. No control_outcome returned for local checks.   
**Artifacts:** REPORT.md F115-16, channels.py, fold.py, samcalc_v3_0.py, mapping.txt, demo.txt, lead.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl, check_channels.py, channels.txt  
**Priority:** high

**F115-18 | Count sign choices**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For orders in 17, pair signs must be skew. Consistent parity system of rank r after pair reduction gives 2^(d(d−1)/2−r) normalized signings.   
**Artifacts:** REPORT.md F115-18, cycles.py, cycles.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 7 (HANDOFF.md)  
**Priority:** high

**F115-20 | Complete census through five**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Under 17 all order profiles work through d=4. At five 24480 of 24^5 fail. Direct trit enumeration at d=2,3 gives 2,56 signed designs. Local checks returned no control_outcome.   
**Artifacts:** REPORT.md F115-20, cycles.py, cycles.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 8 (HANDOFF.md)  
**Priority:** high

**F115-23 | Unequal partition checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Seven cases listed in mixed.txt. At n=7,d=4 gap 243 and 34992 corner recoveries. No control_outcome returned for local checks.   
**Artifacts:** REPORT.md F115-23, mixed.py, mixed.txt, channels.py, fold.py, samcalc_v3_0.py  
**Priority:** high

**F115-26 | Cyclic erasure checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For each case listed in rotations.txt all differences and all nonempty proper survivor sets at all error corners. At d=6,k=1 484056 recoveries. No control_outcome returned for local checks.   
**Artifacts:** REPORT.md F115-26, rotations.py, rotations.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 9 (HANDOFF.md)  
**Priority:** high

**F115-27 | Ordinary rotation cost**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. In 24 without erasures the sharp gap is (M^d−1)/(M+1) for even d and M^(d−1)−(M^(d−2)+1)/(M+1) for odd d.   
**Artifacts:** REPORT.md F115-27, rotations.py, rotations.txt, channels.py, fold.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 9 (HANDOFF.md)  
**Priority:** high

**F115-31 | Four branch cap counterexample**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Complete observations (125,126,44,138,74,143), k=1 reach five active branches. Supersedes 30 with 29. Seeded tests through 250 blocks. No control_outcome for local checks.   
**Artifacts:** REPORT.md F115-31, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, stress.py, stress.txt, prebound.py, prebound.txt, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** high

**F115-32 | Signed recovery enumeration**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. All nonzero differences and all survivor sets at extreme integer errors for seven d,k cases. 530712 d=6,k=1 recovery trials. No control_outcome returned locally.   
**Artifacts:** REPORT.md F115-32, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** high

**F115-35 | Four-trit repair and seeded tests**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. In 33 both missing and gross fault demonstrations recover (1,0,−1,1). All admissible b≥1,r tested at listed sizes through d=100. No control_outcome for local tests.   
**Artifacts:** REPORT.md F115-35, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, sparse.py, robust.py, robust.txt, quick.py, quick.txt, intro.md, GUIDE.md, CAPABILITIES.md, outbox.jsonl line 11 (HANDOFF.md)  
**Priority:** high

**F115-39 | Failed repetition shortcuts**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, error correction. Strong signed readings need not be consecutive at n=4. Empty block extension matches cases n≤6,d≤2n+1 but misses n=3,d=12 at difference (1,−1,1). Local control_outcome absent.   
**Artifacts:** REPORT.md F115-39, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** high

**F115-40 | Run length and finite lookup checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. All differences through n=6 tested for auxiliary run lengths and selected profiles. All words and survivor sets at alternating extreme errors for (n,d)=(5,3),(3,5). No control_outcome returned locally.   
**Artifacts:** REPORT.md F115-40, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 13 (HANDOFF.md)  
**Priority:** high

**F115-42 | Seeded recovery sweep**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Known n, sampled erasures and replacements through n=100,d=120 at promised limits. Both versions recovered all sampled words. Local checks returned no control_outcome.   
**Artifacts:** REPORT.md F115-42, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, anytest.py, anytest.txt, baseline.txt, samcalc_v3_0.py  
**Priority:** high

**F115-44 | Prefix implementation and comparison**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Seeded n=3 through 150 overcomplete trials under 43. Peak nine active prefixes at n=150,d=151 in 32 trials. Direct baseline comparison through n=17. No control_outcome returned locally.   
**Artifacts:** REPORT.md F115-44, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, prefixcheck.py, prefixcheck.txt, anytest.py, anytest.txt, baseline.txt, samcalc_v3_0.py  
**Priority:** high

**F115-45 | Exhaustive baseline mixed faults**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. All words and admissible combinations of signed extremes, erasures and zero replacements for ten n,d cases including 8594910 trials at 6,7. Local checks returned no control_outcome.   
**Artifacts:** REPORT.md F115-45, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, anycorners.py, anycorners.txt, samcalc_v3_0.py  
**Priority:** high

**F115-46 | Balanced ranks alone fail**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Full simultaneous optimality forces Latin orders. Latin plus optimal complete-data spacing first fails at four blocks. Third threshold 3 falls to 2. Local checks returned no control_outcome.   
**Artifacts:** REPORT.md F115-46, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, samcalc_v3_0.py  
**Priority:** high

**F115-47 | All unit tests by induced cycles**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. For signed Latin block readings M≥3, group symbols by identical row sets through rank k−1. The normalized kth-row cycles of each class decide every unit-difference threshold.   
**Artifacts:** REPORT.md F115-47, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**F115-50 | Reduced Latin census and two searches**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Normalized unit-success designs at d=4 and 5 (13 and 158) all pass all differences. Two separate d=6 searches yield counterexamples. No local control_outcome.   
**Artifacts:** REPORT.md F115-50, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**F115-53 | Parity witness criterion**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. With support and maxima fixed, prescribed weak rows reduce to pair sign constraints. For fixed k the 52 bound gives polynomial work to detect carry failure.   
**Artifacts:** REPORT.md F115-53, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, faces.py, faces.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**F115-54 | Suffix swap test**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. At k=d−1, unit-compatible signed Latin designs fail exactly for two rows with identical active suffix sets, swapped ends and matching oriented signs up to overall sign.   
**Artifacts:** REPORT.md F115-54, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, faces.py, faces.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**F115-55 | Independent six-block counts**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Second method matches counts per unit-admitting square, with 1752 terminal failures, 360 rank-four failures and no overlap. No control_outcome returned for local checks.   
**Artifacts:** REPORT.md F115-55, latin.py, latin.txt, latintest.py, latintest.txt, cycles.py, channels.py, fold.py, latinsix.py, latinsix.txt, targeted.py, targeted.txt, witness.py, witness.txt, census.py, census.txt, census4.jsonl, census5.jsonl, census6.jsonl, outbox.jsonl, faces.py, faces.txt, samcalc_v3_0.py, outbox.jsonl line 14 (HANDOFF.md)  
**Priority:** high

**F115-59 | Mask checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, error correction. Every cyclic survivor mask up to rotation for d=2..8,k=1 and 2..4,k=2 matched direct signed dot products. Seven of 35 classes below H at eight trits. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-59, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, outbox.jsonl line 15 (HANDOFF.md)  
**Priority:** high

**F115-65 | Exact 96-trit histogram**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. Alternating experiment in 79. Graph count at 96 trits with 959 cells at peak accounts for every word. All 372 short cases matched direct lookup. Local checks returned no control_outcome.   
**Artifacts:** REPORT.md F115-65, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** high

**F115-68 | Graph comparisons**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. Every ordered gap composition of totals 2..11 at k=1,2 matched 58. Random threshold pair counts through n=5 matched explicit pairs. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-68, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, outbox.jsonl line 16 (HANDOFF.md)  
**Priority:** high

**F115-72 | Carry checks**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, carry detection. Raw columns through d=6,M=3 and d=4,M=9 with v≤floor(M/2)+2. Pair counts through ten at half range and even lengths 4..12 at H. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-72, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, mask.py, mask.txt, separation.py, testsep.py, testsep.txt, ledger.py, carries.py, carries.txt, outbox.jsonl line 19 (HANDOFF.md)  
**Priority:** high

**F115-73 | Erased Latin power sums**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, erasure coding. For simultaneous equal-block design and p≥1, sharp surviving pth power sum Σ M^(pj) for j=0..d−r−1. Full-data bound by averaging. Four trits after one loss improve from 91 to 99 squared via 76.   
**Artifacts:** REPORT.md F115-73, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 20 (HANDOFF.md)  
**Priority:** high

**F115-74 | Four-trit sign search**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, erasure coding. For stated four rows of unsigned weights, 336 of 512 normalized signings achieved 99 surviving squared distance. Direct SAMcalc check on winner. No control_outcome returned locally.   
**Artifacts:** REPORT.md F115-74, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 20 (HANDOFF.md)  
**Priority:** high

**F115-75 | Lower rank imbalance**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, erasure coding. At six trits nonrotated lower ranks gave 6885 against intended 8181, corrected by cyclic balance. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-75, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 20 (HANDOFF.md)  
**Priority:** high

**F115-77 | Grouped distance checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, erasure coding. All nonzero differences up to sign for eight t,m,k cases. At t=3,m=3,k=1 observed squared gap 728271. No local control_outcome.   
**Artifacts:** REPORT.md F115-77, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 21 (HANDOFF.md)  
**Priority:** high

**F115-78 | First-power controls**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, erasure coding. Outside 76 for M=3,m=2,p=1, t=4 yields 174 vs 189, t=5 yields 506 vs 648. Optimality there open. No control_outcome for local comparisons.   
**Artifacts:** REPORT.md F115-78, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 21 (HANDOFF.md)  
**Priority:** high

**F115-80 | Even endpoint correction**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Initial formula omitted T_i=−floor(H/4). At n=4 first implementation gave two nearest words instead of three. Corrected by 79. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-80, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** high

**F115-86 | Matched full spectra and timing**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 79 six-state and quartic exact vectors agree through measured n=1024, ternary and binary slots through n=4096, mode 3129 there. Single host measurements, no control_outcome locally.   
**Artifacts:** REPORT.md F115-86, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, sixstate.py, sixstate.txt, sixstate_initial.py, sixstate_initial.txt, nearest_count.py, nearest_count.txt, outbox.jsonl, make_native.py, six.json, six.submitted.json, FOUR_SIX.json (key FOUR_SIX), quartic.py, quartic.txt, spectrum1024.json, compare_spectrum.py, compare_spectrum.txt, spectrum4096.json, samcalc_v3_0.py, outbox.jsonl line 22 (HANDOFF.md)  
**Priority:** high

**F115-88 | Three compiled comparisons**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. All polynomials for three schedules through length ten agree with interval paths. Alternating 400 pair states and centered 100. No local control_outcome.   
**Artifacts:** REPORT.md F115-88, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, samcalc_v3_0.py, outbox.jsonl line 23 (HANDOFF.md)  
**Priority:** high

**F115-90 | Odd switches**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. For nonzero trit words with anti-periodic wrap each support and odd subset of switches admits two orientations. Only switches can exceed radius H.   
**Artifacts:** REPORT.md F115-90, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt, outbox.jsonl line 25 (HANDOFF.md)  
**Priority:** high

**F115-93 | Exact zero-miss counts**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 92 odd-index binomial sum in report gives exact count. For fixed p growth factor is unique positive root >2 of x^p−2x^(p−1)−1.   
**Artifacts:** REPORT.md F115-93, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt, outbox.jsonl line 25 (HANDOFF.md)  
**Priority:** high

**F115-94 | Critical gap limit**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 92 with n/2^p→λ finite, acceptance count divided by 2^n tends to 2 sinh λ.   
**Artifacts:** REPORT.md F115-94, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt, outbox.jsonl line 25 (HANDOFF.md)  
**Priority:** high

**F115-95 | Contact checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. All words through n=9 at every 92 threshold and every 91 δ. Critical ratios through n=8192. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-95, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, contact.py, contact.txt, outbox.jsonl line 25 (HANDOFF.md)  
**Priority:** high

**F115-100 | Twelve misses at length ten to the hundred**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, transfer matrices and counting. Under 97, j≤12 checked through n=40. At n=10^100,j=12 count has 7907 bits, residue 797760695 mod 1000000007. No local control_outcome.   
**Artifacts:** REPORT.md F115-100, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, centered.py, centered.txt, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 24 (HANDOFF.md)  
**Priority:** high

**F115-105 | Critical penultimate rule**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For n≥2, R=2H/3 misses equal run ends plus penultimate sites seeing an opposite next run within their remaining tail.   
**Artifacts:** REPORT.md F115-105, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** high

**F115-106 | Run census**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Every ternary word n=2..10 matched 102 through 105 at all stated radii and g. Local checks, no control_outcome returned.   
**Artifacts:** REPORT.md F115-106, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** high

**F115-110 | Sparse run comparisons**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. 81 length-radius cases n=2..10 checked exhaustively. At n=10^100,g=n/4,j=8 plus side count has 5270 bits. Local comparison, no control_outcome returned.   
**Artifacts:** REPORT.md F115-110, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, critical_initial.py, critical_initial.txt, critical.txt, critical.py, critical_limit.py, critical_limit.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** high

**F115-112 | Tie census**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 111, all words and radii through n=9 matched. Ties needed for 2021 of 3281 radii at n=9. Local check, no control_outcome returned.   
**Artifacts:** REPORT.md F115-112, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt  
**Priority:** high

**F115-117 | Logarithmic onset**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 114 at β=5/6+3^(−k), integer k≥3, λ^(k−1)(λ−1)=1. As β approaches 5/6 from above λ−1 is asymptotic to log(k)/k for k=floor(log₃(1/(β−5/6))).   
**Artifacts:** REPORT.md F115-117, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 29 (HANDOFF.md)  
**Priority:** high

**F115-119 | Exact growth enclosures**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Rational trial rates strictly between 1 and 2 and rational fractions, 48 bisections. Five designs, ten fractions and ten onset cases. Golden bracket width 2^(−48).   
**Artifacts:** REPORT.md F115-119, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 29 (HANDOFF.md)  
**Priority:** high

**F115-123 | Golden factors**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 122 for b=11 at β=7/8,9/10,11/12,17/18 the CDF values are 0,ρ²,ρ,1.   
**Artifacts:** REPORT.md F115-123, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt  
**Priority:** high

**F115-124 | Plateau checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. 2646 finite greedy and twelve infinite design cases matched the suffix counter. Four golden counts have 6957 bits at n=10000. Local checks, no control_outcome.   
**Artifacts:** REPORT.md F115-124, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt  
**Priority:** high

**F115-125 | Renewal fraction identity**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. For 5/6<β<1 and rate λ from 114, random renewal fraction X from 122 including infinite allowed sets has Pr(X<1−β)=2−λ.   
**Artifacts:** REPORT.md F115-125, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, symmetric.py, compilebands.py, fixedmiss.py, fixedmiss.txt, outbox.jsonl  
**Priority:** high

**F115-128 | Independent truncation checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Under 126 six golden plateau fractions, exact degrees 0..5 through n=2048 at specified lengths. Direct words at 5,8. Local comparison without control_outcome.   
**Artifacts:** REPORT.md F115-128, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, symmetric.py, compilebands.py, fixedmiss.py, fixedmiss.txt, outbox.jsonl, outbox.jsonl line 30 (HANDOFF.md)  
**Priority:** high

**F115-131 | Finite greedy spectra**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. All shift-compatible prefix radii checked on all words for n=2..9. Weighted totals for three finite patterns up to length 4096. No local control_outcome.   
**Artifacts:** REPORT.md F115-131, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, plateau.py, plateau.txt, renewal.py, renewal.txt, outbox.jsonl line 31 (HANDOFF.md)  
**Priority:** high

**F115-134 | Complete radius check**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. Under 132 every word and radius n=1..10 agrees with the scalar determinants, 29525 radii at ten. No local control_outcome.   
**Artifacts:** REPORT.md F115-134, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, outbox.jsonl line 32 (HANDOFF.md)  
**Priority:** high

**F115-138 | Exact large survival counts**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. 105 trace comparisons and 24 survival cases through n=65536. For x=1/2 there, probability 0.36782719 approximately. Local check, no control_outcome.   
**Artifacts:** REPORT.md F115-138, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt  
**Priority:** high

**F115-141 | Half-million length exact count**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, enumerative combinatorics. 1488 trace checks for 139 through n=32, scale-220 SAMcalc log comparisons at n=3^k for k=3..12. n=531441 residue 224187262 modulo 1000000007. No local control_outcome.   
**Artifacts:** REPORT.md F115-141, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, rare.py, rare.txt  
**Priority:** high

**F115-142 | Native signed log residual**  
**Status:** Unconditional   
**Summary & key equation(s):** SLC-assisted arithmetic. Under 141 k=6, z=0, order ten. FOUR_RARE returned EXACT_LOG_EXPRESSION, FOUR_RARE_EVAL returned CERTIFIED_LOG_EVALUATION. SAMcalc interval inside 320-bit SLC interval near −2.625·10^(−17).   
**Artifacts:** REPORT.md F115-142, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, orbit.py, orbit.txt, allorbit.py, allorbit.txt, outbox.jsonl, orbitfast.py, orbitfast.txt, extreme.py, extreme.txt, rare.py, rare.txt, rare.json, rare.submitted.json, FOUR_RARE.json (key FOUR_RARE), rare_eval.json, rare_eval.submitted.json, FOUR_RARE_EVAL.json (key FOUR_RARE_EVAL), intersect.py, intersect.txt  
**Priority:** high

**F115-144 | Offline interactive tables**  
**Status:** Open / Diagnostic   
**Summary & key equation(s):** SAMcalc demonstration. SAMcalc readings for every trit word n=3..8, all column permutations checked. Mock document recovery and threshold cases passed. Visual browser preview open after two local Firefox segmentation faults. No control_outcome returned.   
**Artifacts:** REPORT.md F115-144, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, explorer.py, explorer.template, explorer.html, explorer.txt, explorer_check.js, explorer_check.txt, preview/browser.txt, preview/software.txt  
**Priority:** high

**F115-148 | Matched compressed polynomials**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc composition, exact interval counting. Each method matched 1488 small comparisons and four retained full spectra through 96. At n=96 peak nine cells and 97 candidates in three orbits for compact, 0.027 seconds locally. No control_outcome returned.   
**Artifacts:** REPORT.md F115-148, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, cutledger.py, cutcheck.py, cutcheck.txt, outbox.jsonl, compact.py, make_compact.py, compactcheck.py, compactcheck.txt, compare_spectrum.txt, samcalc_v3_0.py, outbox.jsonl line 34 (HANDOFF.md)  
**Priority:** high

**F115-151 | Posterior checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Schedule of 149 using (bit_count(i+1)+floor(i/7)) mod 4, all words through n=8 compared, n=512 best among 2048 true binary probes at index 347 item 3, yes probability 0.5001644992. No local control_outcome.   
**Artifacts:** REPORT.md F115-151, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, samcalc_v3_0.py, outbox.jsonl line 35 (HANDOFF.md)  
**Priority:** high

**F115-155 | 512-trit decision transcript**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 154 for the ordinary weighted median from 151, one exact recovery used 699 threshold questions at depth 700, 167.33 seconds after setup.   
**Artifacts:** REPORT.md F115-155, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, samcalc_v3_0.py, outbox.jsonl line 36 (HANDOFF.md)  
**Priority:** high

**F115-157 | Compressed decision transcripts**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 151 and 156 full trees through seven trits at K=2,4,8,32. At K=32 the 512-trit target of 155 used 699 questions, 2256 expansions in 1.64 seconds after setup. No local control_outcome.   
**Artifacts:** REPORT.md F115-157, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, samcalc_v3_0.py, outbox.jsonl line 36 (HANDOFF.md)  
**Priority:** high

**F115-158 | Short offline route**  
**Status:** Unconditional   
**Summary & key equation(s):** SAMcalc demonstration. The staged Python tour combines exact signed recovery, polynomial counts, rate design, posterior masses and sparse extreme counting. At n=4 hand inversion fixes a,c,d by range and b by 29−9b, with one fault and unit error. Total posterior weight 575, first-reading threshold −1 yes mass 248.   
**Artifacts:** REPORT.md F115-158, UPGRADE_INDEX.md, handoffs.py, HANDOFF.md, index.py, reconcile.py, reconcile.txt, READING_NOTES.md, publiclead.md, tour.py, tour.txt, GUIDE.md, CAPABILITIES.md, compact.py, ledger.py, rare.py, orbitfast.py, allorbit.py, onemiss.py, staircase.py, critical.py, grouped.py, quartic.py, FOUR_SIX.json (key FOUR_SIX), sixstate.py, questions.py, posterior.py, compilebands.py, robust.py, sparse.py, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl  
**Priority:** high

**F115-162 | Noisy 512-trit transcript**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 161 seed 115, 4106 replies with 1073 errors, 6276 prefix expansions, 8.99 seconds after setup, correct decision at posterior ≈.99159647.   
**Artifacts:** REPORT.md F115-162, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, noisy.py, noisy.txt, noisy512.jsonl, noisycheck.py, noisycheck.txt, samcalc_v3_0.py, outbox.jsonl line 37 (HANDOFF.md)  
**Priority:** high

**F115-163 | Incorrect high-confidence decisions**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, Bayesian experiment design. Under 161 at n=1..6, 1570 tests, all checked masses agree but eight wrong guesses. Seed 836 n=1 returned −1 at 729/733 instead of zero. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-163, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, posterior.py, postcheck.py, postcheck.txt, post512.json, universal.py, rotations.py, outbox.jsonl, questions.py, questions.txt, post_entropy.json, post_entropy.submitted.json, FOUR_POST.json (key FOUR_POST), dialogue.py, dialogue.txt, dialogue.jsonl, frontier.py, frontier.txt, frontier.jsonl, noisy.py, noisy.txt, noisy512.jsonl, noisycheck.py, noisycheck.txt, samcalc_v3_0.py, outbox.jsonl line 37 (HANDOFF.md)  
**Priority:** high

**F115-166 | Pair potential closing**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 164 on m survivors, nearest half with 2^(−contradictions) contracts the distinct pair mass by 3/4 or better. At m=4,b=8 this yields 45 extra comparisons.   
**Artifacts:** REPORT.md F115-166, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, outbox.jsonl line 38 (HANDOFF.md)  
**Priority:** high

**F115-167 | Intermediate cubic bound**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 164, nearest-half geometric weights r^e for 0<r<1 contract piecewise cubic-root potential by factor ≤(2+r)/3. Gives 3b+O(√(b log b)) extra questions at m=O(√b).   
**Artifacts:** REPORT.md F115-167, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, outbox.jsonl line 39 (HANDOFF.md)  
**Priority:** high

**F115-171 | Worst-branch and local path checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Binomial stage plus 166, all reply paths through five trits b=0..3. At n=512 b=8 local maximal-weight path ended at 875 with one admissible integer. No local control_outcome.   
**Artifacts:** REPORT.md F115-171, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt  
**Priority:** high

**F115-172 | Short game and contraction checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. All length-six exponent vectors in 0..5, both choices and four ratios checked for 167. Optimal five-item depth 3b+3 for b=0..10 by finite search. No local control_outcome.   
**Artifacts:** REPORT.md F115-172, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt  
**Priority:** high

**F115-173 | Pivot checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 168 six list sizes through 12 all branches b=0..3. At m=26 b=512 one selected path used 1037 versus 1564 guaranteed. No local control_outcome.   
**Artifacts:** REPORT.md F115-173, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt  
**Priority:** high

**F115-179 | One-lie lower table**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Exhaustive threshold recursion at m=3..15, b=1 gives depths 5,5,6,6,6,7,7,7,7,7,8,8,8. No local control_outcome.   
**Artifacts:** REPORT.md F115-179, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, outbox.jsonl line 41 (HANDOFF.md)  
**Priority:** high

**F115-180 | Span shortcut failed**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Single bonus step at span four fails at m=8 on triples (0,1,2),(2,3,6). Candidate 3b+ceil(log₂ m) too small at m=8,b=1. No local control_outcome.   
**Artifacts:** REPORT.md F115-180, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, outbox.jsonl line 41 (HANDOFF.md)  
**Priority:** high

**F115-181 | Depth-one diagnostic**  
**Status:** Open / Diagnostic   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Clipping at one gives uniform bonus one through m=7, three at eight, and failed to settle after forty iterations at nine and ten. Longer depth-one behavior open. Depth two resolves the upper task in 182. No local control_outcome.   
**Artifacts:** REPORT.md F115-181, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, outbox.jsonl line 41 (HANDOFF.md)  
**Priority:** high

**F115-183 | Growth of limiting offset**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. As ordered m grows, log base golden ratio of m minus O(log log m) ≤ F(0) ≤ ceil(log_(9/8)m). Leading constant unknown.   
**Artifacts:** REPORT.md F115-183, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt  
**Priority:** high

**F115-186 | Sparse profile storage**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, ordered search under lies. Under 174 with D=2, keeping at most two positive relative entries takes 827453637 score bytes at m=15. Local m=9 all-successor comparison matched sum 16161. No control_outcome returned.   
**Artifacts:** REPORT.md F115-186, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, generate_game15.py, game15.cpp, game15, g15control.txt, game15.txt, outbox.jsonl line 44 (HANDOFF.md)  
**Priority:** high

**F115-02 | Redundant quadratic**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. For endpoint model 03 roots X,Y/3^(n−1) coincide whenever second is integral. Keeping baseline is unnecessary.   
**Artifacts:** REPORT.md F115-02, outbox.jsonl, outbox.jsonl line 2 (HANDOFF.md)  
**Priority:** medium

**F115-07 | Finite enumeration**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. Every balanced word at every pulse for n=1 through 8 decoded to the predicted signature with predicted fiber counts. At n=8,j=3 gap 54. No control_outcome returned for local checks.   
**Artifacts:** REPORT.md F115-07, fold.py, fold.txt, mapping.txt, samcalc_v3_0.py  
**Priority:** medium

**F115-08 | Normalization control**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** SLC-assisted arithmetic. Pair probabilities totaling 8/9 returned control_outcome FAILED_AS_DECLARED for FOUR_BAD.   
**Artifacts:** REPORT.md F115-08, bad.json, bad.submitted.json, FOUR_BAD.json (key FOUR_BAD)  
**Priority:** medium

**F115-12 | Two-probe checks**  
**Status:** Unconditional   
**Summary & key equation(s):** Outside SAM, signal reconstruction. All differences and all word/error corners one integer inside half-distance for n=2..7, witness checks at 8,81,1000. Local checks returned no control_outcome.   
**Artifacts:** REPORT.md F115-12, dual.py, dual.txt, fold.py, samcalc_v3_0.py  
**Priority:** medium

**F115-30 | Wrap correction and provisional bound**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, error correction. Initial version missed sign after wrap at d=3. Repaired version passed listed corner trials but complete-data cap superseded by 31. No control_outcome returned for local failures.   
**Artifacts:** REPORT.md F115-30, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, initial.py, initial.txt, prebound.py, prebound.txt, outbox.jsonl line 10 (HANDOFF.md)  
**Priority:** medium

**F115-56 | Native display truncation**  
**Status:** Unconditional   
**Summary & key equation(s):** SLC return handling. FOUR_FOLD display clipped after 12000 characters, FOUR_BAD footer outside JSON. Complete stored returns parsed. FOUR_BAD control_outcome FAILED_AS_DECLARED.   
**Artifacts:** REPORT.md F115-56, FOUR_FOLD.show.txt, FOUR_BAD.show.txt, FOUR_FOLD.json (key FOUR_FOLD), FOUR_BAD.json (key FOUR_BAD), entropy.json, entropy.submitted.json, bad.json, bad.submitted.json  
**Priority:** medium

**F115-64 | Insufficient cut refinement**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, discrete inverse problems. One turn retained only five paths for n=2 with no tests. Corrected by 62. Local assertion returned no control_outcome.   
**Artifacts:** REPORT.md F115-64, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, ledger_initial.py, samcalc_v3_0.py, outbox.jsonl line 17 (HANDOFF.md)  
**Priority:** medium

**F115-109 | Missing sign factor**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. Local initial plus prediction 7500 vs 15000 for n=100,g=25,j=1. Corrected prefactor 4/(2j)! in 108. No control_outcome returned.   
**Artifacts:** REPORT.md F115-109, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, phase.py, phase.txt, critical_initial.py, critical_initial.txt, critical.txt, critical.py, critical_limit.py, critical_limit.txt, outbox.jsonl line 27 (HANDOFF.md)  
**Priority:** medium

**F115-118 | Slow endpoint test**  
**Status:** Control / Failed-as-declared   
**Summary & key equation(s):** Outside SAM, symbolic dynamics. At β=5/6 strict bracket comparison waited for second greedy one and was interrupted. Replaced with inclusive comparisons in 119. Local control_outcome absent.   
**Artifacts:** REPORT.md F115-118, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, onemiss.py, onemiss.txt, staircase_initial.py, staircase_initial.txt, staircase.txt, staircase.py, staircase_corrected.txt, outbox.jsonl line 29 (HANDOFF.md)  
**Priority:** medium

**F115-188 | Best first-power design below the size condition**  
**Status:** Open / Diagnostic   
**Summary & key equation(s):** Outside SAM, erasure coding. With d=tm signed permutations of d radix-three trits, m=2, t=4 or 5 and t−1 arbitrary erasures, the best minimum surviving sum of absolute differences is open. The grouped minima are 174 and 506 in 78. No local control_outcome.   
**Artifacts:** REPORT.md F115-188, energy.py, energy.txt, channels.py, fold.py, paired_initial.py, paired_initial.txt, paired.py, paired.txt, grouped.py, grouped.txt, grouped_control.txt, outbox.jsonl, samcalc_v3_0.py  
**Priority:** medium

**F115-189 | Minimal counting machine**  
**Status:** Open / Diagnostic   
**Summary & key equation(s):** Outside SAM, finite automata. For periodic inclusive rational bands with floor endpoints scaled by 3^n on signed cyclic trit readings, 87 gives a finite machine. Minimal state counts for general menus are open.   
**Artifacts:** REPORT.md F115-189, flexible.py, flexible.txt, redundant.py, redundant.txt, flexible_demo.py, flexible_demo.txt, channels.py, fold.py, mapping.txt, outbox.jsonl, anycode.py, prefix.py, baseline.py, CAPABILITIES.md, GUIDE.md, ledger.py, ledger.txt, testledger.py, testledger.txt, compilebands.py, compilebands.txt, compress.py, compress.txt, certificate.py, certificate.txt, center.json, alternating.json, samcalc_v3_0.py  
**Priority:** medium

**F115-190 | Sharp growth of the question overhead**  
**Status:** Open / Diagnostic   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For fixed m≥3 ordered items, adaptive binary thresholds and b lies, c_m is the eventual optimal depth minus 3b. The sharp logarithmic constant as m grows is open under the bounds in 183.   
**Artifacts:** REPORT.md F115-190, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt, lower.py, lower.txt, forcing.py, forcing.txt, bonus.py, bonus.txt, finitebonus.py, bonus71.txt, bonus72.txt, profiles.py, profiles.txt, policy5.json, policy6.json, policy7.json, policy8.json, game.cpp, game, game2.txt, game11.txt, game12.txt, generate_game13.py, game13.cpp, game13, game13.txt, g13control.txt, game14.cpp, generate_game14.py, game14, g14control.txt, game14.txt, generate_game15.py, game15.cpp, game15, g15control.txt, game15.txt  
**Priority:** medium

**F115-191 | Large-list question gap**  
**Status:** Open / Diagnostic   
**Summary & key equation(s):** Outside SAM, ordered search under lies. For 3^512 ordered readings, adaptive binary thresholds and at most eight lies, the optimum lies in [875,901] by 170. The guaranteed improvement from retaining the exact residual budgets is unresolved.   
**Artifacts:** REPORT.md F115-191, universal.py, universal.txt, rotations.py, channels.py, fold.py, mapping.txt, samcalc_v3_0.py, outbox.jsonl, lies.py, lies.txt, lies512.jsonl, lieaudit.py, lieaudit.txt, endgame.py, endgame.txt, pivot.py, pivot.txt  
**Priority:** medium

