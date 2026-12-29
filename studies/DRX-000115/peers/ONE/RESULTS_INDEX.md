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
