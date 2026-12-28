**ONE-125 | Optimal 74-trit trillion-label codec**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. All binary half-turn words from constant real rate and phase, length known. Using 7324 nonnegative-multiplicity expansion terms, 74 trits or 118 bits at N=10^12 and 628 trits or 995 bits at N=10^100 are optimal fixed widths. Reconstructed all 107 probes and length-18 clocks through modulus 12.  
**Artifacts:** REPORT.md ONE-125, tritclock.py, tritclock.txt, blind.py, blind.jsonl, addresses.py, scalecheck.py, scalecheck.txt, period.py, jump.py, ladder.py, outbox.jsonl line 90  
**Priority:** highest

**ONE-85 | Blind reading in logarithmically many queries**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Unknown real clock, random access to N≥2 consecutive labels in K≥2 uniform bins. Centroid support queries reconstruct all labels in O(log N) queries uniformly in K. Binary trillion case uses 107. Cross-checks on the normalized family of ONE-87.  
**Artifacts:** REPORT.md ONE-85, blind.py, blind.jsonl, blind_check.py, blind_check.txt, jump.py, ladder.py, outbox.jsonl line 71  
**Priority:** highest

**ONE-339 | Two readings per trial recover the full histogram**  
**Status:** Unconditional  
**Summary & key equation(s):** Under ONE-338 with N≥2 equal full-turn bins and constant height per bin, k<N/2 aligned and k≤N/2 offset for positive k suffice. N−1 probability settings are minimal for fixed linear measurements. SAM verified N=2..16,21,28.  
**Artifacts:** REPORT.md ONE-339, quarter_reader.py, quarter_reader.txt, quarter_reader.err, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 196  
**Priority:** highest

**ONE-346 | One million rate bins from exact probability data**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM packed integer inversion ONE-325–327. At p=1000003, weights (53i²+37i+113) mod 1009 with T=488002207, all entries recovered exactly. Setup and generation 34.26341 s, inversion including verification 748.43807 s, peak 446680 KiB.  
**Artifacts:** REPORT.md ONE-346, million.py, million.txt, million.err, prime_reader.py, triple_rates.py, exact_run.py, samcalc_v3_1.py, outbox.jsonl line 199  
**Priority:** highest

**ONE-313 | Optimal number of triple measurements**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-311 for every d≥2, uniform folded bins on half-period with arbitrary density heights. k=1..d−1 suffices and is minimal among fixed scalar linear measurements. Worst density error gain from rescaled y is Θ(d).  
**Artifacts:** REPORT.md ONE-313, triple_rates.py, triple_rates.txt, triple_rates.err, triple64.txt, triple64.err, samcalc_v3_1.py, outbox.jsonl line 181  
**Priority:** highest

**ONE-293 | From dimension zero to full-dimensional smooth density**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, harmonic analysis of ONE-291 under uniform durations 2 through N as N grows. For d distinct orders ≥3 the leading vector has Hausdorff dimension zero and the first residual vector has smooth compactly supported density even conditional on almost every exponent profile. Their joint law has dimension d.  
**Artifacts:** REPORT.md ONE-293, REPORT.md ONE-280, ONE-286, ONE-291, outbox.jsonl lines 172–173  
**Priority:** highest

**ONE-154 | Worst agreement always includes simultaneous zero**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted normalized affine clocks M≥2, K≥M equal bins. Maximum common length L before separation equals maximum over centered signed multiples of nx−my=1 with coprime m,n≤M, baseline one. Resolves ONE-151. Proof includes finite computations.  
**Artifacts:** REPORT.md ONE-154, REPORT.md ONE-151–152, ONE-155–158, central.py, central.txt, central_scan.py, central_scan.txt, fine_table.py, fine.py, fine.txt, center_bound.cpp, center_bound, center_bound.txt, center_count.txt, center_exceptions.py, center_exceptions.txt, integral_z.py, integral_z.txt, outbox.jsonl line 104  
**Priority:** highest

**ONE-234 | Exact adaptive binary cost**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Arbitrary time probes on known M=2^L sites with L≥2. Recover full binary sequence optimally in 2L−1 probes, or 2L−2 if step promised odd. At L=1 costs two and one.  
**Artifacts:** REPORT.md ONE-234, ring_probe.py, ring_probe.txt, ring_probe.err, outbox.jsonl lines 135–136  
**Priority:** highest

**ONE-235 | One displaced fixed reading**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition and finite certificate. Known binary ring 2^L, all integer steps and phases. Fixed minimum N=2^(L−1) for L≥5, N+1 for 1≤L≤4. Odd promise N in every case.  
**Artifacts:** REPORT.md ONE-235, ring_probe.py, ring_probe.txt, ring_probe.err, half_ring.py, half_ring.txt, outbox.jsonl line 137  
**Priority:** highest

**ONE-229 | Twelve floor moment calls**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM 3.1 composition. Primitive ordered integer triple on M=Km uniform ring or common time factor f with gcd(M,f)|m. At most twelve degree-two floor_moments calls give one exact word count. 1706 point errors and 2228 counts checked.  
**Artifacts:** REPORT.md ONE-229, fast_carry.py, fast_carry.txt, triple_error.py, triple_law.py, exact_law.py, outbox.jsonl line 133  
**Priority:** highest

**ONE-02 | Sharp sparse scan distance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, discrete tomography. On fixed binary cycles q≥2 with ≤k faults (1≤k≤q), labeled scans of sizes 1..q, D is the minimum number of sizes coprime to a product of r distinct prime divisors of q, r=min(ω(q),k.bit_length()). Arbitrary b scan errors and e erasures are correctable iff 2b+e<D.  
**Artifacts:** REPORT.md ONE-02, inspect_cycle.py plan, demo.txt, outbox.jsonl lines 2–3  
**Priority:** highest

**ONE-35 | Sparse strided inspection moments**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_moments composition. Known k binary sites on a q-cycle, size 1..q, integer stride and offset, N≥0. Two floor_moments evaluations per phase block suffice for time-weighted histograms. At period 1000000000000037 first 10^20+1 ticks included 40000000000398521 hits. Local blind schedule at period 30, no control_outcome returned.  
**Artifacts:** REPORT.md ONE-35, sparse.py, sparse_test.py, sparse_test.txt, sparse_demo.py, sparse_demo.txt, samcalc_v3_1.py, outbox.jsonl line 26  
**Priority:** highest

**ONE-340 | Sharp one-bit sample complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For N equal full-turn histogram heights in [1/2,3/2], M independent fresh trials each with one adaptive binary channel, minimax integrated squared error is Θ(min(1,N²/M)), attained by ONE-339. Likewise ONE-337 with d folded bins.  
**Artifacts:** REPORT.md ONE-340, REPORT.md ONE-337, ONE-339, outbox.jsonl lines 195–196  
**Priority:** highest

**ONE-345 | Sharp single-tick trial cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. As odd N grows with heights in [1/2,3/2], minimax integrated squared error from M fresh binary pairs at span one and arbitrary adaptive offsets is Θ(min(1,N⁶/M)). All N quarter-bin settings suffice.  
**Artifacts:** REPORT.md ONE-345, REPORT.md ONE-340, ONE-344, outbox.jsonl line 198  
**Priority:** highest

**ONE-342 | Optimal pair span**  
**Status:** Unconditional  
**Summary & key equation(s):** For ONE-339 with arbitrary offsets and N=2^a b, b odd, minimal span is 2^a for b>1 and N/2 for b=1. N−1 probability settings suffice by separating odd Fourier modes at each level.  
**Artifacts:** REPORT.md ONE-342, quarter_reader.py, quarter_reader.txt, quarter_reader.err, coincidence.py, samcalc_v3_1.py, short_pairs.py, short_pairs.txt, short_pairs.err, outbox.jsonl line 197  
**Priority:** highest

**ONE-320 | One randomized binary probability suffices at each scale**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315, all k, continuous folded density. L=2,3 together suffice. A single uniform mixture on L=2,3,4 instead gives inverse norm ≤3/2 after the Möbius filter. For d≥2 equal folded bins just d−1 probabilities give O(d) gain.  
**Artifacts:** REPORT.md ONE-320, REPORT.md ONE-315, ONE-316, outbox.jsonl lines 182,186  
**Priority:** highest

**ONE-335 | Exact supremum condition number**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-332 over all d≥2. Normalized singular endpoints Z(5)/Z(5/2), Z(5/2) with Z(t)=(1−2^−t)ζ(t), both sharp simultaneously by valuation-layer vectors. Supremum condition number 1.2140825062449796788093248…  
**Artifacts:** REPORT.md ONE-335, sharp_rates.py, sharp_rates.txt, sharp_rates.err, band_extra.py, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 194  
**Priority:** highest

**ONE-333 | Packed transform at every histogram size**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition under ONE-311 for all d≥2. Group rows by q=2d/gcd(k,2d) and columns by r=q/gcd(i,q) to use one packed convolution per q,r on units mod r. Total fold positions per product ≤2^(ω(2d)+1) Σ_{q|2d} q.  
**Artifacts:** REPORT.md ONE-333, any_reader.py, any_reader.txt, any_reader.err, prime_reader.py, exact_run.py, samcalc_v3_1.py, outbox.jsonl line 193  
**Priority:** highest

**ONE-329 | Twenty-trit rate measurements**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-311 with d≥2 integer weights of known total T. Normalized y errors ≤1/(36T) allow exact rounding, while 1/(2T) can cause ambiguity. At p=65537, 20 trits with ±1 unit perturbations recover every weight in 9.7881 s.  
**Artifacts:** REPORT.md ONE-329, prime_reader.py, prime_small.py, prime_reader.txt, prime_reader.err, triple_rates.py, exact_run.py, samcalc_v3_1.py, noisy_prime.py, noisy_prime.txt, noisy_prime.err, outbox.jsonl line 190  
**Priority:** highest

**ONE-287 | Certified component counts**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM ternary enclosure at 160 trits under ONE-286 gives 5,701,5856 connected components respectively with adjacent gaps above 0.001822, 1.2602·10^−9 and 7.6733·10^−13.  
**Artifacts:** REPORT.md ONE-287, band_extra.py, band_extra.txt, band_extra.err, band_edges.py, band_edges.txt, band_edges.err, coincidence.py, samcalc_v3_1.py, band_count.py, band_count.txt, band_count.err, band_weights.py, band_weights.txt, band_weights.err, outbox.jsonl lines 169–170  
**Priority:** highest

**ONE-290 | Finite run probabilities identify the calendar**  
**Status:** Unconditional  
**Summary & key equation(s):** Analysis under ONE-286. At n≥10^9 normalized exact duration probability W differs from F(n+1) by less than 17000/n, 100/n and 70/n respectively. Nearest-band classification detects the rare class for n≥3·10^13.  
**Artifacts:** REPORT.md ONE-290, band_extra.py, band_extra.txt, band_extra.err, band_edges.py, band_edges.txt, band_edges.err, coincidence.py, samcalc_v3_1.py, multi_run.py, exact_run.py, pulse_rare.py, pulse_rare.txt, outbox.jsonl line 171  
**Priority:** highest

**ONE-291 | First oriented finite correction**  
**Status:** Unconditional  
**Summary & key equation(s):** For independent continuous uniform clocks s≥3 with K≥2 equal bins, r=2s−2 and m=n+1, W=F+(s+2)(H_s+J_r)/n+O_s(log(2n)/n²). J is odd under m→−m while H and F are even. The correction is positive and K-independent.  
**Artifacts:** REPORT.md ONE-291, duration_bias.py, bias_corrected.txt, bias_corrected.err, multi_run.py, exact_run.py, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 172  
**Priority:** highest

**ONE-281 | Exact coincidence at every order**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition and analysis. For s≥3 independent continuous uniform clocks K≥2 bins and r=2s−2, scaled n-tick bracketed-run probability equals s(s−1)/2 times the φ(q)/q^r divisor sum of n+1 plus s(s+3)/2 times its coprime reciprocal power sum, explicit binary shift and O_s(1/n).  
**Artifacts:** REPORT.md ONE-281, multi_run.py, multi_run.txt, multi_run.err, exact_run.py, coincidence.py, wordinfo.py, outbox.jsonl line 167  
**Priority:** highest

**ONE-271 | Concentration transition at 3/2**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition and analysis. Uniform independent continuous rate and phase, K equal bins, n consecutive ticks. For s≥0, κ^(s−1)Σ p_w^s scales as n^(3−3s) below 3/2, n^(−3/2) log n at equality and n^(−s) above. κ=2 binary, K² otherwise.  
**Artifacts:** REPORT.md ONE-271, coincidence.py, coincidence.txt, coincidence.err, wordinfo.py, periodlaw.py, exact_law.py, samcalc_v3_1.py, coincidence_scale.cpp, coincidence_scale, coincidence_scale.txt, outbox.jsonl line 162  
**Priority:** highest

**ONE-278 | Arithmetic of exact durations**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition and analysis. Independent uniform clocks. κn⁴ times probability of agreement exactly n bracketed by disagreements equals G(n+1) minus three in binary, plus o(1), with G=A+5ζ(2)B from prime powers. Direct formula checked n=2..62, K=2,3,5.  
**Artifacts:** REPORT.md ONE-278, exact_run.py, exact_run.txt, exact_run.err, coincidence.py, coincidence.txt, coincidence.err, wordinfo.py, periodlaw.py, exact_law.py, samcalc_v3_1.py, outbox.jsonl lines 165–166  
**Priority:** highest

**ONE-298 | Only missing leading frequency**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM analysis and SAM symbol scan. For ONE-291 any reduced h/k, Fourier coefficient of F proportional to φ(k)+λμ(k), vanishing exactly at s=5,k=3. H also vanishes there.  
**Artifacts:** REPORT.md ONE-298, three_line.py, line_more.txt, line_more.err, band_extra.py, coincidence.py, exact_run.py, multi_run.py, samcalc_v3_1.py, outbox.jsonl line 175  
**Priority:** highest

**ONE-304 | Invert duration averages on prime grids**  
**Status:** Unconditional  
**Summary & key equation(s):** For ONE-302 exact duration probabilities, center the limiting conditional averages by inverse class mod P. Invert permutations by Σ_{P∤d} d^(−r−1)P_d and averaging by Σ μ(j)j^−r T_j, yielding B up to calibration.  
**Artifacts:** REPORT.md ONE-304, REPORT.md ONE-302, ONE-303, outbox.jsonl line 178, weighted_data.py, weighted_data.txt, weighted_data.err, recover_rates.py, recover_rates.txt, recover_rates.err, recover_fast.py, recover_fast.txt, recover_fast.err, band_extra.py, weighted_duration.py, weighted_duration.txt, weighted_duration.err, wordinfo.py, periodlaw.py, multi_run.py, coincidence.py, samcalc_v3_1.py  
**Priority:** highest

**ONE-306 | Complete sensor symmetry and calibrated recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-302 with one unknown and uniform references. Equal B is necessary and sufficient for identical exact duration probabilities. With calibrated reference densities 2K settings suffice and are minimal among methods using only leading B profiles for arbitrary continuous unknowns.  
**Artifacts:** REPORT.md ONE-306, REPORT.md ONE-302, ONE-303, ONE-304, outbox.jsonl line 177  
**Priority:** highest

**ONE-258 | Optimal leading error penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Binary 2^L ring, odd step and arbitrary phase, fixed e≥1 false replies in adaptive readings with repeats. Optimal worst case 2L−2+e log₂ L+O_e(log log L).  
**Artifacts:** REPORT.md ONE-258, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py, outbox.jsonl lines 156–159  
**Priority:** highest

**ONE-206 | One true tick resolves the mixed example**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted, 19560 exhaustive residual inputs and all received words K=M=2,3 at N=9,e=h=1. Five ONE-199 ambiguities all unique one tick later. M=K=944,e=940,h=472 answer periods 942 and 943 at 889248, only 942 at 889249.  
**Artifacts:** REPORT.md ONE-206, mixed_tests.py, mixed_tests.txt, mixed_tests.err, mixed_repair.py, mixed_clock.py, hamming.py, phase_gap.py, repair.py, centered_solver.py, outbox.jsonl line 124  
**Priority:** highest

**ONE-185 | Exact Hamming recovery deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted K≥M≥2. p* largest positive coprime to K through M/B₁(K), assume p*≥3 and ≥4M/(3√K). Distance floor(N/p*) if N−M+1≥floor(N/p*). For K=M,M+1 exact first e-error deadline max(M+2e,(2e+1)p*). Assumptions eventual for M≤K≤M^(2−ε), fixed ε>0.  
**Artifacts:** REPORT.md ONE-185, REPORT.md ONE-180–184, hamming.py, hamming.txt, phase_gap.py, distance_direct.py, distance_direct.txt, outbox.jsonl lines 114,116–117  
**Priority:** highest

**ONE-207 | Optimal independent clock sampling**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. Uniform independent continuous rate and phase, K≥2 equal bins, n≥2 distinct integer times require span ≥K^(n−2) for independent labels even with deterministic adaptive timing in worst case. Powers plus zero attain it.  
**Artifacts:** REPORT.md ONE-207, outbox.jsonl line 125, four_moment.py, quartet_examples.txt  
**Priority:** highest

**ONE-114 | A random clock remembers half**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, geometric probability with SAM checks. Independent uniform rate and start, N≥2 consecutive uniform K≥2 labels. Shortest increment period Q_N has exact mean N/2. Increase from q to s>q has probability 1/(qs(s−q)) iff s≤N<q+s and gcd(q,s)=1. Matched all transitions through N=21.  
**Artifacts:** REPORT.md ONE-114, periodlaw.py, periodlaw.txt, period.py, jump.py, ladder.py, outbox.jsonl line 85  
**Priority:** highest

**ONE-178 | Unbounded one-bin penalty on both sides**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted equal bins, normalized clocks M=2z with sufficiently large z≡4 mod6. L(3z±1)=(4z−1)/3 both sides, exceeding L(3z) by 2J+1≡3 mod4, J distance back from (5z−2)/3 to first coprime 3z. Ω(log z) on subsequence.  
**Artifacts:** REPORT.md ONE-178, notch.py, notch.txt, rational_plateau.py, plateau.py, centered_solver.py, REPORT.md ONE-164, outbox.jsonl line 112  
**Priority:** highest

**ONE-106 | Unbounded waiting advantage with four clocks**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted construction. For h≥33 divisible by three, four clocks of modulus 2h², start 0, increment h+k for k=0..3 and two uniform bins, optimal two-probe adaptive deadline is 2h−1 and fixed deadline h²/3+h−2. Fixed checks through h=300 by threes.  
**Artifacts:** REPORT.md ONE-106, family.py, family.txt, outbox.jsonl line 80  
**Priority:** highest

**ONE-103 | Four fixed probes finally catch up**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For the ONE-100 binary population starting at tick 10^12 four fixed readings first distinguish the 11 infinite futures at tick 720096377071838102901398. Exact fixed-budget frontier through ten probes checked independently by pair cover.  
**Artifacts:** REPORT.md ONE-103, circular.py, circular.txt, circular_check.py, circular_check.txt, probe.py, probe.txt, outbox.jsonl line 79  
**Priority:** highest

**ONE-73 | Logarithmic selection without turns**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed with SAM floor_sum. For consecutive N≥2 real clock readings in K≥2 equal bins, ≤2+c ceil(log₂(N−1)) labels force the whole record, c=6 binary or 4 otherwise. Constant record requires ≥log_(2K) N. Finite tests at K=2,3,4,7 for lengths 3,6,10,17,33 through modulus 15.  
**Artifacts:** REPORT.md ONE-73, ladder.py, ladder.txt, outbox.jsonl lines 59–61  
**Priority:** highest

**ONE-63 | Least accumulator modulus**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-59. The full trace is reproduced by increment 627013566048 and initial state 89043803232 modulo 1513744654945. No smaller denominator enters even the open rate projection of four necessary constraints in either orientation.  
**Artifacts:** REPORT.md ONE-63, modulus.py, modulus.txt, clock_certificate.py, certificate.txt, global_grid.py, global_grid.txt, outbox.jsonl line 52  
**Priority:** highest

**ONE-68 | Sharp five-contact upper bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, lattice geometry. A finite feasible lifted strip list with minimum integer modulus M and rate and initial phase in [0,1) needs ≤5 ticks to certify M. Parity yields six, superseding the preliminary seven, then the empty polytope width theorem excludes six.  
**Artifacts:** REPORT.md ONE-68, outbox.jsonl lines 54–56, REPORT.md ONE-69  
**Priority:** highest

**ONE-37 | Five gaps for two faults**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-36 with k=2. Reflection of two equal arcs caps distinct gaps at five, attained at q=1009 size 11 stride 756 sites 492 and 990.  
**Artifacts:** REPORT.md ONE-37, gap_search.py, gap_search.txt, sharp.py, sharp.txt, sparse.py, outbox.jsonl lines 27,29  
**Priority:** highest

**ONE-38 | Sharp three gaps per fault**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Under ONE-36 for all positive k except two, threshold one can attain 3k lengths. Five samples per phase suffice at k≥8 by explicit perturbed lattice. Corrects invertibility oversight in initial sketch.  
**Artifacts:** REPORT.md ONE-38, sharp.py, sharp.txt, sparse.py, gap_search.py, gap_search.txt, outbox.jsonl lines 28–29  
**Priority:** highest

**ONE-12 | Joint damage threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For ONE-02 divisor scans, one count per block, B bad and E erased scans plus b bad and e erased blocks, uniform correction iff 2^j(L(j)−2B−E)>2b+e at every order 0..r, skipping zero for supplied total. L(j) is minimum retaining count.  
**Artifacts:** REPORT.md ONE-12, robust.py, robust.txt, outbox.jsonl line 6  
**Priority:** highest

**ONE-24 | Universal one-third measurement**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-23. In every ambiguous case q=3L, one MSE at L−1 unless L≡1 mod 3 then L+1 separates both options by at least 2/q. Exact arc checks include 156861 directed triples.  
**Artifacts:** REPORT.md ONE-24/26, third.py, third.txt, adaptive.py, clockless.py, sync.py, inspect_cycle.py, hybrid.py, outbox.jsonl lines 16–17  
**Priority:** highest

**ONE-47 | Cost of detecting any deviation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Deterministic repeatable Boolean probes, known null, fixed nonempty alternative family with finite (j+1)-cover lengths N_j. With b flips and e flagged erasures the adaptive optimum is N_b+b+e and fixed optimum N_(2b+e).  
**Artifacts:** REPORT.md ONE-47, feedback.py, feedback.txt, resilient.py, erase.py, outbox.jsonl line 36  
**Priority:** highest

**ONE-51 | Mixed universal batch threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-47. For R=t+1 batches let p≥2 be least with p max(0,t−floor(log₂(p−1)))≤e. Evenly split min(e,pt) into p parts e_i. Universal optimality iff b+e≤Σ[2(2^(t−e_i)−1)+e_i].  
**Artifacts:** REPORT.md ONE-51/52, mixed.py, mixed.txt, feedback.py, outbox.jsonl lines 42–45  
**Priority:** highest

**ONE-347 | Standalone pair and packed demonstrations**  
**Status:** Unconditional  
**Summary & key equation(s):** Offline SAMcalc 3.1.0. Four-bin interval example encloses 1/4,3/4,5/4,7/4. Integer packed trial at 257 bins returns total 125349 exactly after three iterations on both channels.  
**Artifacts:** REPORT.md ONE-347, read_rate.py, read_rate.txt, read_packed.py, read_packed.txt, quarter_reader.py, prime_reader.py, exact_run.py, samcalc_v3_1.py  
**Priority:** highest

**ONE-03 | Sparse decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, under ONE-02 and 2b+e<D, majority and successive smaller positive splits isolate each fault with at most floor(log₂ k) conditioning coordinates.  
**Artifacts:** REPORT.md ONE-03, inspect_cycle.py decode, demo.txt, checks.py, checks.txt, outbox.jsonl line 3  
**Priority:** high

**ONE-11 | Disjoint box voting**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-12 conditions. Inclusion-exclusion supplies 2^j votes per retaining scan from smaller marginals. At q=30 k=3 and three copies each of 2,3,5 all 600 seeded cases decoded. No control_outcome returned for local error injections.  
**Artifacts:** REPORT.md ONE-11, robust.py, robust.txt, inspect_cycle.py, outbox.jsonl line 6  
**Priority:** high

**ONE-10 | Balanced prime allocation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-02, only noncoprime sizes, one count per block, uniform site cost with free storage and resets. N=floor(budget/q) scans balanced over w prime divisors maximize scan and block distances with L(j)=N−j floor(N/w)−min(j,N mod w).  
**Artifacts:** REPORT.md ONE-10, outbox.jsonl line 5  
**Priority:** high

**ONE-13 | Exact gain from auxiliary MSE**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-02, add exact systematic mean squares at sizes 1..floor(q/2). With minimum prime hitting number t, first collision weight is 3·2^(t−2) for even t with no minimum set containing 2, otherwise 2^(t−1). No collision if a coprime size is present.  
**Artifacts:** REPORT.md ONE-13, ../FOUR/REPORT.md FOUR-01, hybrid.py, inspect_cycle.py, hybrid.txt, outbox.jsonl lines 7–9  
**Priority:** high

**ONE-15 | Adaptive histogram completion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM in lifted ONE-13 case with mass <3·2^(t−2). Small slices and alternating corner completion leave at most two candidates per missing t-marginal. One adaptive exact MSE per minimum hitting set suffices using circular interval overlap predictions.  
**Artifacts:** REPORT.md ONE-15, adaptive.py, adaptive.txt, inspect_cycle.py, outbox.jsonl line 10  
**Priority:** high

**ONE-16 | Single fixed separation meter**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, two sites, odd part d≥3 of q, all odd prime-power marginals and their joint marginals with the power of two known. MSE at q(d−1)/(2d) resolves every pair with absolute error <1/d via nearest integer. For odd q only half size or complement distinguishes all nonzero distances alone.  
**Artifacts:** REPORT.md ONE-16, one_meter.py, meter.txt, inspect_cycle.py, outbox.jsonl line 11  
**Priority:** high

**ONE-19 | Logarithmic noisy profile sampling**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For fixed k≥2 and binary cycles of length q with ≤k faults, Θ_k(log q) fixed sizes suffice and are necessary to distinguish all distinct full MSE profiles at absolute errors <1/100. Jump autocorrelation difference has Euclidean norm at most 44 times RMS profile difference.  
**Artifacts:** REPORT.md ONE-19, ../FOUR/REPORT.md FOUR-01/05, verify_opt.py, verified.txt, outbox.jsonl line 12  
**Priority:** high

**ONE-23 | Three-fault clock ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. At least two distinct prime divisors, all full prime-power pairs covered by clean independently shifted scans. Up to rotation one or two faults are determined, three leave ≤2 options. With exactly primes 3,p,r and those sizes there are (p−1)(r−1) doublets.  
**Artifacts:** REPORT.md ONE-23, sync.py, sync.txt, clockless.py, clockless.txt, outbox.jsonl lines 14–16  
**Priority:** high

**ONE-27 | Clock-free reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-23. At most six permutations per column suffice, then ONE-24. All 7352 rotation classes at weights 1–3 on q=210 decoded on each of two schedules. Pair-only schedule needed 260 extra meter calls versus zero with triple coverage.  
**Artifacts:** REPORT.md ONE-27, free_start.py, free.txt, third.py, clockless.py, adaptive.py, sync.py, hybrid.py, inspect_cycle.py  
**Priority:** high

**ONE-28 | Four-site criterion with independent starts**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Four binary faults, clean independently rotated known-direction scans covering all full axis pairs. With exact MSE, uniqueness up to rotation iff all odd triples are covered and, if 4 divides q, all triples containing the even axis too. At most two adaptive MSE readings suffice.  
**Artifacts:** REPORT.md ONE-28, parity4.py, parity4.txt, sync.py, hybrid.py, inspect_cycle.py, outbox.jsonl lines 18–19  
**Priority:** high

**ONE-31 | Relative orientation threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Binary q=2n with n odd, size-2 scan, odd singleton origins rigid, independent rotations. If first missing outside order jointly with binary axis is finite s≥2, first ambiguity has weight 2^floor(s/2)+2^ceil(s/2).  
**Artifacts:** REPORT.md ONE-31, colors.py, colors.txt, outbox.jsonl lines 21–22  
**Priority:** high

**ONE-32 | Rigidity below one and a half cubes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Finite 0,±1 table of first nonzero marginal order a≥1 and support <3·2^(a−1) is an alternating cube with extra coordinates constant or relabeled copies. Residual support argument corrects an insufficient slice estimate.  
**Artifacts:** REPORT.md ONE-32, outbox.jsonl lines 23–24  
**Priority:** high

**ONE-33 | Mean-square lift for relative orientation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-31 plus exact half-range MSE. First ambiguity unchanged for odd s, six at s=2, and 5·2^(s/2−1) for even s≥4.  
**Artifacts:** REPORT.md ONE-33, colors.py, colors.txt, outbox.jsonl line 25  
**Priority:** high

**ONE-36 | Return gaps via backward cuts**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_sum composition under ONE-35 with positive integer count threshold and full reachable orbit. At most 3k distinct inter-hit gaps. O(k² log d) floor_sum calls for reachable period d≥2. Largest gap 8648 in ONE-35 example.  
**Artifacts:** REPORT.md ONE-36, sparse.py, sparse_test.py, sparse_test.txt, sparse_demo.py, sparse_demo.txt, outbox.jsonl line 27  
**Priority:** high

**ONE-40 | Every-window optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Binary periodic faults, 1≤m≤q samples per pass. Stride m simultaneously minimizes maximal and maximizes minimal visit totals on every k-subset for all windows N. First guaranteed detection within ceil((q−k+1)/m) ticks for k≥1.  
**Artifacts:** REPORT.md ONE-40, fair.py, fair.txt, sparse.py, outbox.jsonl line 30  
**Priority:** high

**ONE-41 | Shortest balance certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Infinite schedule, d=q/g, h=min(m,q−m)/g, g=gcd(m,q). At h≥2 only windows n=floor(d/h) and n+1 need testing, forcing stride ±h after compression. No shorter maximum horizon works. At h=1 test d, at h=0 automatic.  
**Artifacts:** REPORT.md ONE-41/42, fair.py, fair.txt, horizon_search.py, horizon_search.txt, outbox.jsonl lines 30–31  
**Priority:** high

**ONE-44 | Optimal inspection with arbitrary whole-pass erasures**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Period q, m samples, L fixed passes, 0≤E<L losses, g=gcd(q,m), d=q/g, H=m/g. Starts g floor(id/L) maximize worst distinct coverage simultaneously for every E. Intermediate regime H=ceil(d/L), LH>d, uses balanced path count c and guarantee g[(L−E)(H−1)+c].  
**Artifacts:** REPORT.md ONE-44, resilient.py, resilient.txt, erase.py, swaps.py, outbox.jsonl lines 32–35  
**Priority:** high

**ONE-48 | Optimal detection in limited batches**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-47, e=0. R≥1 batches always attain adaptive cost through b=2^(2R−1)−2. Supersedes credit-only and constant-six bounds via untouched-column doubling.  
**Artifacts:** REPORT.md ONE-48, feedback.py, feedback.txt, outbox.jsonl lines 37–38,40  
**Priority:** high

**ONE-49 | Matching universal batch lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For singleton Boolean probes of N≥4b+4 sites, null versus exactly b+1 faults, no erasures, b>2^(2R−1)−2, R batches cannot attain optimal N+b tests. Includes two-batch obstruction at seven flips.  
**Artifacts:** REPORT.md ONE-49, outbox.jsonl lines 39,41  
**Priority:** high

**ONE-52 | Last unseen sites lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-51. Singleton probes on sufficiently many sites against exactly b+1 faults force the threshold via the last p unseen sites. Pure erasures require exactly 1+ceil(e/2) batches in the universal problem.  
**Artifacts:** REPORT.md ONE-52, outbox.jsonl lines 44–45  
**Priority:** high

**ONE-54 | Independent false alarms and misses**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-47 with separate budgets f false alarms, b misses, e erasures. Fixed cost N_(b+f+e), adaptive N_b+f+e and universal depth 1+ceil((f+e)/2).  
**Artifacts:** REPORT.md ONE-54/55, charge.py, charge_test.py, charge.txt, outbox.jsonl line 46  
**Priority:** high

**ONE-55 | General superadditive error charge**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, repeatable deterministic binary probes with finite covers, null allowance f and alternative misses + ψ(false alarms)≤b, nondecreasing nonnegative integer superadditive ψ with ψ(0)=0, e erasures. Growth A_(j+1)=A_j+1+ψ(A_j) gives exact universal batch threshold via balanced erasure allocation.  
**Artifacts:** REPORT.md ONE-55, charge.py, charge_test.py, charge.txt, outbox.jsonl line 47  
**Priority:** high

**ONE-59 | Count stability and a trillion-tick record**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Continuous phase β+tα, genuine step edges. Equal aggregate edge floors at two rates certify the whole intervening interval. q=13 m=3 X={1,2,8}, β=1/17 α=√2−1 N=10^12 gives 692307692311 single hits. Endpoint counts alone can alias. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-59, drift.py, drift.txt, sparse.py, samcalc_v3_1.py, outbox.jsonl lines 49–50  
**Priority:** high

**ONE-60 | Stable clock polygon**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-59. Splitting at a displacement sign change gives a floor-sum separator. The trillion-tick connected region has four supporting ticks.  
**Artifacts:** REPORT.md ONE-60, polygon.py, polygon.txt, drift.py, registers.py, registers.txt, clock_certificate.py, certificate.txt, outbox.jsonl lines 50–51  
**Priority:** high

**ONE-61 | Exhausting remote aliases**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-59 on unit rate and phase square. Exactly two count regions, closures exchanged by (a,b)↦(1−a,12/13−b), with actual lower-closed and upper-open inequalities. Finite clipping through 32 and block extension through N.  
**Artifacts:** REPORT.md ONE-61, global_clock.py, global_pre.txt, global_grid.py, global_grid.txt, polygon.py, drift.py  
**Priority:** high

**ONE-62 | Minimum fractional register sizes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM in ONE-59 example. Minimum independent summed parameter widths 115 binary, 74 ternary, 36 decimal by vertical strip grid counting on both orientations.  
**Artifacts:** REPORT.md ONE-62, registers.py, registers.txt, global_grid.py, global_grid.txt, register_test.py, register_test.txt, outbox.jsonl lines 51–52  
**Priority:** high

**ONE-65 | Minimal autonomous state count**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-59. Deterministic single-successor single-output states, no external counter. Minimum 746528853616 states attained by 119515287568 startup states and 627013566048 cycling states. Two boundary margins exclude a longer repeated suffix.  
**Artifacts:** REPORT.md ONE-65, lasso.py, lasso.txt, replay.py, clock_certificate.py, certificate.txt, outbox.jsonl line 53  
**Priority:** high

**ONE-72 | Four lifted readings preserve the cell**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, affine digitization with SAM example. Every realizable consecutive floor(B+iA) record of finite positive length needs ≤4 ticks to preserve every real solution by the mirror argument. Four needed even for minimum modulus at K=7, (4,1,11).  
**Artifacts:** REPORT.md ONE-72, consecutive.py, consecutive.txt, consecutive_fast.py, consecutive_fast.txt, ladder.py, ladder.txt, outbox.jsonl line 58  
**Priority:** high

**ONE-74 | Compile a trillion readings from 138**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For positive modulus m rational reference and consecutive N≥2 readings in K≥2 equal bins, Euclidean crossing recursion costs O((1+log m)log N) levels plus O(log² N) floor_sum guard calls. The indicated binary example uses 138 labels for N=10^12. 1200 seeded comparisons matched.  
**Artifacts:** REPORT.md ONE-74, jump.py, jump.txt, jump12.json, ladder.py, outbox.jsonl line 62  
**Priority:** high

**ONE-75 | Exact horizon for one added label**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, affine digitization. Given normalized consecutive lifted prefix through t≥1 the largest universal horizon for one residue to determine its lift is t ceil(K/2) for K≥3, floor(3t/2) for oriented K=2 and t≥2, or 2 at binary t=1. Sharp constructions and binary search over prefixes through t=37.  
**Artifacts:** REPORT.md ONE-75, ambiguity.py, ambiguity.txt, halfjump_check.py, halfjump_check.txt, outbox.jsonl line 63  
**Priority:** high

**ONE-76 | 73 binary samples force a trillion**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Consecutive constant-rate clocks with K≥2 equal bins, N≥1, need Θ(1+log N/log K) selected labels in the worst case to force all readings. At most two support ticks exceed midpoint. Reference (1414213562373,31,3201000000001) at N=10^12 needs at most 73 binary labels. Compared through modulus 12 on six alphabets and four lengths.  
**Artifacts:** REPORT.md ONE-76, halfjump.py, halfjump.jsonl, halfjump_check.py, halfjump_check.txt, halfjump_initial.py, halfjump_initial.jsonl, jump.py, ladder.py, outbox.jsonl lines 64–65  
**Priority:** high

**ONE-78 | Fewer samples for a longer recording**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted exact enumeration. Binary zero records through 17 and 20 need respectively seven and six samples. Exact minima through h=44,49,40 at K=2,3,4. At 17 all 1820 six-site choices including endpoints covered by 75 alternatives.  
**Artifacts:** REPORT.md ONE-78, constant.py, constant.txt, array_check.py, array_check.txt, outbox.jsonl line 66  
**Priority:** high

**ONE-80 | Packing charges pair distances**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, geometry. Every d+2 distinct sites through h≥1 forcing constant output on K≥2 equal bins obey (d+1)h≤sum of pair distances≤(2K)^d by packing the projected cube. Three sites attain h=K.  
**Artifacts:** REPORT.md ONE-80, outbox.jsonl line 66, array_check.py, array_check.txt  
**Priority:** high

**ONE-82 | Sharp asymptotic constant reach**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, sampling. Fixed d≥1, K equal bins tending to infinity. Maximum horizon forced by d+2 samples for zero record is asymptotic to (2K)^d/(d+1). Construction for d≥2 uses M=(d+1)floor((2K−3d−4)/(d+1))≥2(d+1) with h=M^d/(d+1).  
**Artifacts:** REPORT.md ONE-82, outbox.jsonl line 68, array_check.py, array_check.txt  
**Priority:** high

**ONE-83 | Centered verification schedule**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Any realizable consecutive K≥3 equal-bin word through h≥1 is forced by ≤floor(log_{ceil(K/2)} h)+6 samples via centered powers and four supports. Also a constant array for floor(K/2) plus supports suffices for K≥4.  
**Artifacts:** REPORT.md ONE-83, centered.py, centered.jsonl, centered_check.py, centered_check.txt, jump.py, ladder.py, outbox.jsonl lines 69–70  
**Priority:** high

**ONE-84 | Fifty-five binary readings**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. On oriented binary consecutive words the first change after p steps allows backward selection through t=ceil((s+p+1)/2) for last support s>p+1. Same trillion-tick case as ONE-76 uses 55 labels. Finite checks through modulus 12 on six bin counts at four lengths.  
**Artifacts:** REPORT.md ONE-84, centered.py, centered.jsonl, centered_check.py, centered_check.txt, jump.py, ladder.py  
**Priority:** high

**ONE-87 | Lower bounds and exact word count**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, decision trees. Any adaptive exact label reader for N ticks in K≥2 equal bins needs ≥2 log₂ N−O(1) in worst case. Binary words number twice 1+sum_{q<N}(N−q)φ(q), giving ≥3 log₂ N−O(1). All normalized increment words checked through N=17.  
**Artifacts:** REPORT.md ONE-87, blind_check.py, blind_check.txt, blind.py, jump.py, ladder.py  
**Priority:** high

**ONE-88 | Period from a single bend**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted exact geometry. Consecutive real floor words of length N≥2 have exactly one joint interior envelope bend p/q in reduced form. Its q is the minimum common denominator in bin units and shortest period of the N−1 increments. Tested on ONE-87 family.  
**Artifacts:** REPORT.md ONE-88, period.py, period.txt, blind_check.py, jump.py, ladder.py, outbox.jsonl lines 72–73  
**Priority:** high

**ONE-89 | Exact width triangle and compression**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For ONE-88 and D,E as specified, rate endpoints (pD−1)/(qD),(pE+1)/(qE) and area (1/D+1/E)/(2q²). A K-bin replay uses modulus Kq≤K(N−1). Trillion binary example replays with modulus 1379223221360.  
**Artifacts:** REPORT.md ONE-89, period.py, period.txt, blind.py, blind.jsonl, blind_check.py, jump.py, ladder.py, outbox.jsonl line 72  
**Priority:** high

**ONE-90 | Minimum physical replay via two bases**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition with rational geometry. For N≥2 consecutive realizable uniform labels in K≥2 bins, unimodular triple decomposition minimizes normalized integer clock modulus in O(K) arithmetic operations after support extraction. Binary handles y and −y.  
**Artifacts:** REPORT.md ONE-90, physical.py, physical.jsonl, period.py, jump.py, ladder.py, blind.jsonl, physical_check.py, physical_check.txt, outbox.jsonl line 74  
**Priority:** high

**ONE-91 | All compatible clocks by exact modulus**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM floor_moments. Same domain as ONE-90, normalized integer triples including scaled copies. Each disjoint base contributes z^d/((1−z^Q)^2(1−z^H)), doubled only for nonaffine binary lifts. ≤2K degree-two calls through any bound.  
**Artifacts:** REPORT.md ONE-91, fibers.py, fibers.jsonl, fibers_check.py, fibers_check.txt, physical.py, period.py, jump.py, ladder.py, blind.jsonl, outbox.jsonl line 75  
**Priority:** high

**ONE-92 | Unique source at seven bins**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Trillion-tick example through original modulus gives 28,71,7,1,1 clocks at K=2,3,4,7,61. At K=7 blind reading identifies the unique original. Minimum and count matched exhaustive checks on 26822 words at six K and five lengths through modulus 21.  
**Artifacts:** REPORT.md ONE-92, blind.py, blind.jsonl, physical.py, physical.jsonl, fibers.py, fibers.jsonl, physical_check.py, physical_check.txt, fibers_check.py, fibers_check.txt, period.py, jump.py, ladder.py  
**Priority:** high

**ONE-93 | First time forcing the future**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. With true normalized integer clock inside bound M≥2, 2M readings suffice for infinite agreement by periodicity. Binary search counts for first stabilization. K=7 and 8 require respectively 812078021371 and 3137099543459 readings on the specified source and bound.  
**Artifacts:** REPORT.md ONE-93, identify.py, identify.txt, identify_check.py, identify_check.txt, fibers.py, physical.py, period.py, jump.py, ladder.py  
**Priority:** high

**ONE-94 | Four clocks and a deciding tick**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. At K=7 bound 3201000000001 the specified four triples agree for 812078021370 readings, next label 4 selects the original. 24 selected labels suffice. Exhaustive stabilization comparisons at K=2,3,4,7 and M=2..8.  
**Artifacts:** REPORT.md ONE-94, identify_check.py, identify_check.txt, identify.py, identify.txt, centered.py, fibers.py, physical.py, period.py, jump.py, ladder.py  
**Priority:** high

**ONE-95 | First departure from shortest-period continuation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, affine prediction. On a fixed lifted word N≥2 the first possible real departure is min(i+q,j+q). Left first departure i+q(1+floor(β/γ)), right j+q ceil(α/γ), γ>0 in ONE-90. Central points never depart.  
**Artifacts:** REPORT.md ONE-95, outbox.jsonl line 76, forecast.py, forecast.txt, forecast_check.py, forecast_check.txt  
**Priority:** high

**ONE-97 | Bounded forecast and phase-zero crossing**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For fixed uniform K≥2, N≥2 and modulus bound M, extremize ONE-95 over 2K classes by one coefficient increase per extremum. Seven-bin trillion case at original bound departs exactly at 1142919862147. Exhaustive comparisons for four K, four N through modulus 12.  
**Artifacts:** REPORT.md ONE-97, forecast.py, forecast.txt, forecast_check.py, forecast_check.txt, blind.jsonl, fibers.py, physical.py, period.py, jump.py, ladder.py  
**Priority:** high

**ONE-98 | Infinite mean prediction lifetime**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. Uniform area on a fixed lifted cell of area A, N≥2. Survival through H equals (1/(D+lq)+1/(E+rq))/(2q² A) ∼1/(q² A H). Almost sure departure but infinite mean. Example 00011.  
**Artifacts:** REPORT.md ONE-98, outbox.jsonl line 77, forecast.py, forecast.txt  
**Priority:** high

**ONE-100 | All available time-indexed probes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_sum composition. Given finite lifted population with phase spread below one at both interval ends, sorted neighbors and crossing times enumerate all observable partitions. For the 28 binary clocks through modulus 3201000000001 after the trillion prefix, 10 nonconstant partitions through tick 10^15−1 distinguish 11 infinite futures.  
**Artifacts:** REPORT.md ONE-100, probe.py, probe.txt, forecast.py, fibers.py, physical.py, period.py, jump.py, ladder.py, blind.jsonl, outbox.jsonl line 78  
**Priority:** high

**ONE-101 | Four adaptive versus ten fixed**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Same population and horizon as ONE-100. Ten private pairs force ten fixed readings. Chronological four suffice and are optimal by earliest deadline 3654308251468. Restricting probes to first occurrences needs five. Replayed all 28 physical clocks.  
**Artifacts:** REPORT.md ONE-101, probe.py, probe.txt, probe_policy.py, probe_policy.txt, chronology.py, chronology.txt, timeline_check.py, timeline_check.txt, outbox.jsonl line 78, entropy inputs and returns in ONE-102  
**Priority:** high

**ONE-102 | Entropy-optimal probe loses earliest finish**  
**Status:** Unconditional  
**Summary & key equation(s):** SLC-assisted. Uniform physical prior in ONE-100, GEN5_ENTROPY at 192 bits. Earliest, best individual and future entropies 0.519579839131, 0.682908104700, 2.304619384821 nats. Waiting for best loses four pairs by the earliest deadline. No controls declared.  
**Artifacts:** REPORT.md ONE-102, probe.py, probe.txt, probe_policy.py, probe_policy.txt, timeline_check.py, timeline_check.txt, outbox.jsonl line 78, ONE_EARLY EARLY.json EARLY.submitted.json EARLY.return.json, ONE_LATE LATE.json LATE.submitted.json LATE.return.json, ONE_FUTURE FUTURE.json FUTURE.submitted.json FUTURE.return.json  
**Priority:** high

**ONE-104 | Relative crossings suffice**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For finite rational affine bin lines and finite integer times, sweep pairwise integer difference crossings. Each cyclic gap counts one translated probe pattern by floor_sum. 109 intervals, 89 nonconstant binary masks through 10^24−1 in ONE-103. Direct check on 200 seeded populations.  
**Artifacts:** REPORT.md ONE-104, circular.py, circular.txt, circular_check.py, circular_check.txt, probe.py, probe.txt, outbox.jsonl line 79  
**Priority:** high

**ONE-107 | Linear versus quadratic deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted construction. m=2^b,b≥2, h≥2m² integer, same family. Optimal b-probe adaptive finish T(b,m−1) for b≥3, 2h−1 for b=2. Fixed needs spread above one and finishes by h² when m divides h. Tested b≤11 at h=3m².  
**Artifacts:** REPORT.md ONE-107, family.py, family.txt, outbox.jsonl line 80  
**Priority:** high

**ONE-108 | Partial block chronological capacity**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted finite decision trees. Offset 1/(2h) bin, m≥2, integer h≥2m², ceil(log₂ m)≤d≤m−1. First feasible block B minimal with sum_{i≤B} binom(d,i)≥m. Rank of first remaining weight-B leaf determines exact deadline. Checked all m≤16 and computed 10^100 candidates at d=400.  
**Artifacts:** REPORT.md ONE-108, blocks.py, blocks.txt, outbox.jsonl line 81  
**Priority:** high

**ONE-109 | Exact fixed-probe deadline constants**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted exhaustive finite geometry. For zero-start family ONE-107 m=2^b and fixed budget b=2..6, optimal deadline/h² tends to 1/3,1/3,1/3,5/18,5/19 respectively with O(1/h) normalized error. Pattern realization checks at h=5m²,10^10.  
**Artifacts:** REPORT.md ONE-109, alphabet.py, alphabet.txt, balanced.cpp, balanced, balanced64.txt, balanced.txt, alphabet_check.py, alphabet_check.txt, outbox.jsonl line 82  
**Priority:** high

**ONE-111 | Four separated bits from two quadrant pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For every b≥5 the 2^b ordered inputs are distinguished by b binary floor tests of slope at most 1/4+2^(−b), via complementary quadrant sums. Exhaustive through b=16 and 12 seeded tests each at 32,128,512.  
**Artifacts:** REPORT.md ONE-111, quarters.py, quarters.txt, dyadic.py, dyadic.txt, outbox.jsonl line 83  
**Priority:** high

**ONE-115 | Second moment and change frequency**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Under ONE-114, E Q_N²=sum_{k<N}(N−k)φ(k)/k over positive k. Expected number of increases through X is log²(X)/(2ζ(2))+O(log X). Finite second moments checked through N=21.  
**Artifacts:** REPORT.md ONE-115, periodlaw.py, periodlaw.txt, period.py, REPORT.md ONE-114  
**Priority:** high

**ONE-116 | Exact period distribution**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted geometry. Under ONE-114, sum f_N(q,D)/(q²D) over 1≤D<N coprime to q gives P(Q_N=q) with the contact count of REPORT. Exact cell checks through N=21 and normalized moments at powers of two 32..512.  
**Artifacts:** REPORT.md ONE-116, periodlaw.py, periodlaw.txt, period.py, jump.py, ladder.py, outbox.jsonl line 84  
**Priority:** high

**ONE-117 | Limiting period density**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. Under ONE-114, Q_N/N converges in law on (0,1) with density [(1−2x)log|1−2x|−2(1−x)log(1−x)]/(ζ(2)x²), continuous convention at x=1/2 and second moment 1/(2ζ(2)).  
**Artifacts:** REPORT.md ONE-117, REPORT.md ONE-116, periodlaw.py, periodlaw.txt, outbox.jsonl line 84  
**Priority:** high

**ONE-118 | Cubic word entropy from quadratic sums**  
**Status:** Unconditional  
**Summary & key equation(s):** SLC-assisted. Under ONE-114 normalized increment entropy H_N=3 log N+O(1), using ≤2N integer log arguments. Label entropy H_N+log 2 binary, H_N+2log K−log(2)/(N−1) otherwise. Direct and collected enclosures overlap for N=8. At N=64 H_N≈9.728991315251893.  
**Artifacts:** REPORT.md ONE-118, wordinfo.py, wordinfo.txt, periodlaw.py, infoeval.py, compare_info.py, compare_info.txt, outbox.jsonl line 84, ONE_INFO8 ONE_INFO8.json ONE_INFO8.submitted.json ONE_INFO8.return.json, ONE_INFO64 ONE_INFO64.json ONE_INFO64.submitted.json ONE_INFO64.return.json, ONE_EVAL8 ONE_EVAL8.json ONE_EVAL8.submitted.json ONE_EVAL8.return.json, ONE_EVAL64 ONE_EVAL64.json ONE_EVAL64.submitted.json ONE_EVAL64.return.json, ONE_DIRECT8 ONE_DIRECT8.json ONE_DIRECT8.submitted.json ONE_DIRECT8.return.json  
**Priority:** high

**ONE-120 | Only the times of period changes matter**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted geometry. N≥2 normalized lifted records (slope in [0,1], initial floor zero) correspond two-to-one to shortest-period change time lists. First increment resolves complement. Under ONE-114 timing entropy H_N−log 2. Exhaustive comparisons through N=18.  
**Artifacts:** REPORT.md ONE-120, events.py, events.txt, forecast.py, physical.py, periodlaw.py, period.py, jump.py, ladder.py, outbox.jsonl line 86  
**Priority:** high

**ONE-121 | Logarithmic runs of period changes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For ONE-120, maximal same-side change runs have O(log N) total binary description and can be computed from rational source with O(log N) exact steps. 500 seeded comparisons, 17 runs at a trillion, two runs for N−3 changes at N=10^100.  
**Artifacts:** REPORT.md ONE-121, events.py, events.txt, forecast.py, fibers.py, physical.py, periodlaw.py, period.py, jump.py, ladder.py, outbox.jsonl line 87  
**Priority:** high

**ONE-122 | Geometric word addresses**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, enumeration. For normalized N≥2 consecutive words except all-one increments, valid coordinates (q,j,i) are the two contact intervals minus overlap with gcd(q,i−j)=1. Unsieved size F(N)=(N³−N)/6 before extra word.  
**Artifacts:** REPORT.md ONE-122, addresses.py, addresses.txt, periodlaw.py, outbox.jsonl line 88  
**Priority:** high

**ONE-123 | Polylogarithmic near-tight ranking**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. ONE-122 words, primes through L. For N=dt+r the count with common divisor d is (d−r)F(t)+rF(t+1). Extra slots ≤N³/(6L). Choosing L of order log log N yields o(1) excess log bits before rounding. Address checks through N=20, count comparisons through 300.  
**Artifacts:** REPORT.md ONE-123, addresses.py, addresses.txt, scalecheck.py, scalecheck.txt, periodlaw.py, period.py, jump.py, ladder.py, outbox.jsonl lines 88–89  
**Priority:** high

**ONE-126 | Self-contained random access**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM. With the ONE-125 codebook fixed at N=10^12, standalone decoder recovers (609345887281,13,1379223221360) and labels 0,0,1,1 at ticks 0,1,2,N−1.  
**Artifacts:** REPORT.md ONE-126, read74.py, read74.txt, tritclock.txt  
**Priority:** high

**ONE-127 | Worst-case future deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM with SAM checks. K≥2 equal bins, normalized integer clocks through M≥2K. For Q largest ≤M−K coprime to K, maximum common length L before distinct futures equals 2Q for 2Q>M, M+1 at equality, and lies in [2Q,M] otherwise.  
**Artifacts:** REPORT.md ONE-127, REPORT.md ONE-128–130, deadline.py, deadline.txt, deadline_sharp.py, deadline_sharp.txt, outbox.jsonl lines 91–93  
**Priority:** high

**ONE-131 | Complete physical deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted geometry. K≥2 equal bins, normalized clocks bounded by M≥2K. Q largest coprime ≤M−K. Maximum shared length L=M for M=2K, otherwise 2Q if 2Q>M, else K even and L=max(2Q+1,2P) with P largest ≤M/2 having P+K/2 coprime to K. All 243 exhaustive comparisons match, 7378 attaining pairs checked. Resolves ONE-127, clarifies ONE-130 counts.  
**Artifacts:** REPORT.md ONE-131, complete.py, complete.txt, deadline.py, deadline.txt, deadline_sharp.py, deadline_sharp.txt, deadline_check.py, deadline_check.txt, REPORT.md ONE-127–130, outbox.jsonl line 94  
**Priority:** high

**ONE-132 | Intermediate sensor deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted normalized affine clocks, K<M<2K equal bins K≥2. R largest coprime to K through M. Maximum shared prefix L=R for odd K and max(R,2P) for even K with P largest positive ≤M/2 having P+K/2 coprime to K or zero if absent. 4950 attaining pairs, 45 exhaustive comparisons.  
**Artifacts:** REPORT.md ONE-132, middle.py, middle.txt, deadline.py, deadline.txt, outbox.jsonl line 95  
**Priority:** high

**ONE-135 | Last collisions**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted equal bins K≥M≥2 affine clocks. Two readings sufficient iff reduced phases separated. For 2K≥M(M−1), L=1,2,3 by existence and positivity of mn−K=am+bn for distinct coprime grids m,n≤M with nonnegative coefficients not both zero. Last K with L≥2 is (M−1)² for M≥3, with L≥3 is M²−3M+1 for M≥5.  
**Artifacts:** REPORT.md ONE-135, fine.py, fine.txt, outbox.jsonl line 96  
**Priority:** high

**ONE-136 | Last bin count for arbitrary fixed reading budget**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted normalized affine clocks, K equal bins. For t=2d+e, e∈{0,1}, d≥2, M≥4d², last K with L≥t equals An−m, A=floor((M−e)/d), u=dA+e, n=M−[u=M], m least ≥u coprime n. Signed phase progression forces an edge Farey gap.  
**Artifacts:** REPORT.md ONE-136, delays.py, delays.txt, fine.py, fine.txt, outbox.jsonl line 97  
**Priority:** high

**ONE-138 | Exact sensor design for every budget**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted normalized clocks, modulus ≤M, equal bins, 4≤t=2d+e<M, e=0 or 1. Last K permitting t matches then separation is max floor((m−e)/d)n−m over coprime t≤m,n≤M. Resolves exceptions in ONE-137, including m=14,n=17 for M=18,t=14.  
**Artifacts:** REPORT.md ONE-138, REPORT.md ONE-139–142, fine.py, fine.txt, delays.py, delays.txt, exceptions_fine.txt, fine_table.py, fine_table.txt, outbox.jsonl lines 98–99  
**Priority:** high

**ONE-143 | Subpolynomial sensor search**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted normalized clocks, equal bins, 4≤t=2d+e<M, e=0 or 1. For A=floor((M−e)/d), u=Ad+e<M minimize Ai+j for coprime u+j,M−i with i,j≥0. At u=M use M,M−1. O(16^ω(M)) gcd tests, no factorization.  
**Artifacts:** REPORT.md ONE-143, last_sensor.py, last_sensor.txt, fine_table.py, fine_table.txt, sensor_snippet.py, sensor_snippet.txt, outbox.jsonl line 100  
**Priority:** high

**ONE-144 | Two boundary checks and a trillion-scale block**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM floor_sum, ONE-143 assumptions. Maximizing m,n at K=An−m, nx−my=1. Exact match at multiples −floor(m/A) through ceil(m/A)−1 certified by eight calls. M=10^12,t=731234567890 gives K=1268765432109 in two search gcd tests.  
**Artifacts:** REPORT.md ONE-144, sensor_snippet.py, sensor_snippet.txt, last_sensor.py, last_sensor.txt, fine_table.txt, outbox.jsonl line 100  
**Priority:** high

**ONE-146 | Every two-reading failure by one division**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted normalized affine clocks, modulus ≤M, equal bins K≥M≥2. With s=M−floor(K/M) and q=K mod M, two readings can fail iff s≥2 and 4q≤s². Consecutive moduli with increments both +1 or both −1 always witness failure. For 2≤K<M failure always occurs.  
**Artifacts:** REPORT.md ONE-146, unsafe.py, unsafe.txt, fine.py, fine.txt, first_safe_small.txt, outbox.jsonl line 101  
**Priority:** high

**ONE-149 | Exact three-reading obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted affine clocks K≥M≥2. Three matches can precede separation iff two distinct reduced phases through M in one bin are both interior or closer than half a bin. Equivalent to mn−K=am+bn for distinct coprime m,n≤M and nonnegative a,b not both zero with ab>0 or 2K<mn.  
**Artifacts:** REPORT.md ONE-149, three_bins.py, three_bins.txt, three_small.txt, fine.py, fine.txt, unsafe.py, outbox.jsonl line 102  
**Priority:** high

**ONE-159 | No tick loop for fine grids**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc floor_div accelerated Farey search plus floor_sum replay. For K≥M≥2, P,Q minimal denominators in half-open scaled intervals, maximum P+Q−1 with baseline one costs O(M² log M) arithmetic operations. Matches 4623 graph cases.  
**Artifacts:** REPORT.md ONE-159, centered_solver.py, centered_solver.txt, fine.py, fine.txt, REPORT.md ONE-154  
**Priority:** high

**ONE-161 | Universal resolution plateaus**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted K≥M≥2 affine clocks, λ=K/M, b=floor λ+1. Uniform maximum L=M max(2(1−λ/b),2/(b+1))+Oε(M^ε) for every ε>0. Drops stop at λ=b−1+1/(b+1).  
**Artifacts:** REPORT.md ONE-161, plateau.py, plateau.txt, centered_solver.py, REPORT.md ONE-154, outbox.jsonl line 105  
**Priority:** high

**ONE-162 | Exact two-search compiler**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM replay plus gcd searches. For K≥M≥2 choose B=b,b+1 as ONE-161 and largest coprime n to K below or at min(M,(K+M)/B), m=Bn−K. For m≥B use floor(m/B)+ceil(m/B). Exact if maximum reaches explicit U, with diagonal handled separately. Eventually sufficient uniformly for M≤K≤M^(3/2−ε), fixed ε>0.  
**Artifacts:** REPORT.md ONE-162, plateau.py, plateau.txt, centered_solver.py, REPORT.md ONE-161, outbox.jsonl line 106  
**Priority:** high

**ONE-164 | Rational correction dichotomy**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, K=uz,M=vz reduced u/v≥1. MF−L eventually periodic on the descending branch including junction. In an open plateau with (u+v)/(floor(u/v)+2)=a/r reduced, eventually periodic iff r=1 or r=2 and u odd. Else bounded subsequence and Ω(log z) on another.  
**Artifacts:** REPORT.md ONE-164, REPORT.md ONE-161–162, rational_plateau.py, rational_plateau.txt, plateau.py, centered_solver.py, outbox.jsonl line 107  
**Priority:** high

**ONE-166 | Discrete limiting law with all moments**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, reduced rational u/v≥1, K=uz,M=vz, z uniform through N (omit M<2). MF−L converges in law with every positive absolute moment. Each atom has rational limiting mass from eventual periodicity of bounded offsets, tails smaller than all inverse powers.  
**Artifacts:** REPORT.md ONE-166, REPORT.md ONE-164, scale_law.py, scale_law.txt, scale_law.json  
**Priority:** high

**ONE-168 | Mean and certified information**  
**Status:** Unconditional  
**Summary & key equation(s):** SLC-assisted limiting K=3z,M=2z uniform scale. Correction mean 2.8932487571111898 ticks, entropy 2.1457338467715062 nats. ONE_SCALE360 GEN5_ENTROPY returned COMPLETED, CERTIFIED_ENTROPY on first 360 plus tail. Full entropy correction ≤1024Q+10^(−200), Q<1.7·10^(−51).  
**Artifacts:** REPORT.md ONE-168, scale_law.py, scale_law.json, scale_law.txt, tail_bound.py, tail_bound.txt, scale360.json, scale360.submitted.txt, scale360.submitted.json, ONE_SCALE360 scale360.return.json returned.result.output, outbox.jsonl line 108  
**Priority:** high

**ONE-169 | Universal irrational search law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, fixed irrational λ>1, M uniform 2..X, K=floor(λM). Winning coprime search offset converges in distribution and all positive moments to first site avoiding one independent uniform forbidden residue per prime p, active with probability 1/p. Immediate success mass 6/π².  
**Artifacts:** REPORT.md ONE-169, REPORT.md ONE-170–175, universal.py, universal.txt, irrational.py, irrational.txt, outbox.jsonl lines 109–110  
**Priority:** high

**ONE-170 | Removing all large primes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ONE-169 hypotheses, M in [Y,2Y), D≤half minimum endpoint N. Aside from one smallest-denominator direction, any gcd>P across first D candidates hits proportion Oλ(D/P) by reduced fraction spacing. One exception loses one candidate. Uniform faster than polynomial search tails.  
**Artifacts:** REPORT.md ONE-170, REPORT.md ONE-169, ONE-166, outbox.jsonl line 109  
**Priority:** high

**ONE-173 | Fifteen decimal places of search cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM intervals, ONE-169 limiting law. E[J]=1.5 E[Jₒ]+0.25 by prime-two split. E[J] in [0.574772909277031898381,0.574772909277032303987].  
**Artifacts:** REPORT.md ONE-173, universal.py, odd_tail.py, odd_tail.txt, guard_mean.py, guard_mean.txt, sieve_tail.py, REPORT.md ONE-174, outbox.jsonl line 110  
**Priority:** high

**ONE-176 | Sublinear tuning restores the universal law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Reduced u/v>1 rational, fixed 0<α<1, K=floor(uM/v)±floor(M^α) with fixed sign, uniform M≤X excluding M<2 or K<M. Winning J has ONE-169 limit and all positive moments converge, approach from corresponding branch. Realized correction means differ by 2/3 at 4/3 and 2.  
**Artifacts:** REPORT.md ONE-176, detune.py, detune.txt, plateau.py, centered_solver.py, REPORT.md ONE-169–171, outbox.jsonl line 111  
**Priority:** high

**ONE-181 | Exact same-rate substitution distance**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-related clocks K≥M, reduced denominator p≤M. g=gcd(K,p), P=p/g,A=K/g,B=floor(M/p), c=min(P,d(A,B)) with d least positive rank gap. Minimum disagreements over equal rates of this period and distinct futures is floor(N/P)c+max(0,N mod P−P+c).  
**Artifacts:** REPORT.md ONE-181, hamming.py, hamming.txt, phase_gap.py, distance_direct.py, distance_direct.txt, outbox.jsonl line 113  
**Priority:** high

**ONE-182 | Closest phase ranks in constant arithmetic**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_div and ceil_div. A≥1,B≥2, H=B(B−1). For A<H least positive Farey label gap d=1. Else r=floor(A/H)+1, S=rB−floor(A/B), d=r−1 iff S>r and A mod B≤max over integer j of j(S−rj), otherwise d=r. Consecutive grids suffice.  
**Artifacts:** REPORT.md ONE-182, phase_gap.py, phase_gap.txt, outbox.jsonl line 115  
**Priority:** high

**ONE-187 | Physical phase repair**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM ceil_div, floor_div plus Farey search and event depth. K≥M≥2, 4e<N−1, candidate periods including true p. Adjacent votes and integer rank overlap recover a clock under uniqueness and ≤e substitutions.  
**Artifacts:** REPORT.md ONE-187, repair.py, repair_short.py, centered_solver.py, repair_test.py, repair_test.txt, repair_short.txt, outbox.jsonl lines 116–117  
**Priority:** high

**ONE-188 | Twenty-period list**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted clock repair, K≥M≥2, N≥M+2e, 6e<N and ≤e substitutions. Two previous appearances yield C(p)≥(N−p)/6 for true period, at most 6e new edges outside p,2p, hence at most 20 periods survive.  
**Artifacts:** REPORT.md ONE-188, repair_short.py, repair.py, repair_short.txt, repair_test.py, outbox.jsonl line 117  
**Priority:** high

**ONE-192 | Period contraction after deletions**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted K>2M,N≥M, ONE-185 conditions and (1/2−M/K)p*≥8. First ambiguity after floor(N/p*) untimed deletions. Period by iterating sum of nearest rounded sorted gap counts with error at least halved each step.  
**Artifacts:** REPORT.md ONE-192, lost.py, lost.txt, repair.py, hamming.py, phase_gap.py, centered_solver.py, outbox.jsonl line 119  
**Priority:** high

**ONE-195 | Deletion distance phase transition**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted K≥max(40000,M), p* as ONE-185 at least 34 and ≥4M/(3√K), N=lM positive integer multiple. Ambiguity cost up to rotation min(l max(1,K−M),floor(N/p*)). Crossover near √(M/2) extra bins.  
**Artifacts:** REPORT.md ONE-195, transition.py, transition.txt, hamming.py, phase_gap.py, repair.py, lost_general.py, lost_general.txt, REPORT.md ONE-196, outbox.jsonl line 120  
**Priority:** high

**ONE-199 | Exact mixed error deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted cycles K=M,M+1, p*≥34 and ≥4M/(3√K), e deletions and h substitutions. H=2h. Last ambiguous length max((e+H+1)p*−1,e+H+p(e+1+Rₚ)), Rₚ=min(H,floor((H+(p+1)e)/p²)), p=M−1 and also M−2 at K=M.  
**Artifacts:** REPORT.md ONE-199, REPORT.md ONE-200–203, mixed_clock.py, mixed_clock.txt, hamming.py, phase_gap.py, repair.py, outbox.jsonl lines 121–123  
**Priority:** high

**ONE-201 | Shortest repeated span**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, periods p and p+1 with unique labels, e deletions each side and ≤H remaining differences. If most frequent agreement occurs c=e+1+r times and r>0 then H≥max(r,p²r−(p+1)e). Choose shortest span among most frequent agreements.  
**Artifacts:** REPORT.md ONE-201, REPORT.md ONE-199, mixed_clock.py, mixed_clock.txt, outbox.jsonl lines 122–123  
**Priority:** high

**ONE-204 | Mixed decoder with exact ambiguity detection**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM floors, K≥M≥2,N≥M, n=N−e received, n−1>2(e+2h), ≤h substitutions. Rank event cells plus majority recover up to two distinct feasible cycles, hence determine uniqueness.  
**Artifacts:** REPORT.md ONE-204, mixed_repair.py, mixed_tests.py, mixed_tests.txt, centered_solver.py, outbox.jsonl line 124  
**Priority:** high

**ONE-205 | Alignment by modular distance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, known cyclic word with distinct sites and free origin, n reports, up to h wrong. After charging outside labels, minimize forward variation of position minus index modulo p after discards. Minimum equals required deletions. Constant runs indivisible, >e+2h+1 runs impossible. Fenwick optimization.  
**Artifacts:** REPORT.md ONE-205, mixed_repair.py, mixed_tests.py, mixed_tests.txt, outbox.jsonl line 124  
**Priority:** high

**ONE-213 | Extending a progression**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition and integration. Independent uniform phase and rate, binary bins, distinct times −d,0,d,t with positive coprime d,t. Moment zero for odd t, (−1)^floor((d+t)/2)/(d(d²−t²)) otherwise.  
**Artifacts:** REPORT.md ONE-213, symmetric_ticks.py, symmetric_ticks.txt, four_moment.py, outbox.jsonl lines 126–127  
**Priority:** high

**ONE-214 | Four labels with fixed dependence**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM with exact SAM composition checks. Uniform independent phase and rate, binary bins and distinct 0,a,b,a+b at integer times give moment 1/3. E min(||pu||,||qu||)=1/6 for uniform u and distinct positive integers p,q.  
**Artifacts:** REPORT.md ONE-214, symmetric_ticks.py, symmetric_ticks.txt, four_moment.py, outbox.jsonl line 127  
**Priority:** high

**ONE-215 | Universal carry**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Affine lifts with pairwise independent uniform residuals at distinct integer ticks 0,a,b,a+b give mixed floor difference probabilities 1/6,2/3,1/6. Coincident middle ticks give 1/4,1/2,1/4. Visible modulo K≥2.  
**Artifacts:** REPORT.md ONE-215, carry_grid.py, carry_grid.txt, carry.return.json (ONE_CARRY), outbox.jsonl line 128  
**Priority:** high

**ONE-218 | Finite emulation criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM with SAM checks. Independent uniform M-grid rate and phase match the continuous uniform law on 0..T for K≥2 bins and T≥1 iff K lcm(1..T) divides M. Any discrepancy visible at ≤4 ticks.  
**Artifacts:** REPORT.md ONE-218, exact_law.py, exact_law.txt, carry_grid.py, carry_grid.txt, carry.return.json (ONE_CARRY), outbox.jsonl line 129  
**Priority:** high

**ONE-219 | Sharp uniform record budget**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM with SAM checks. For continuous independent uniform rate and phase, K≥2 bins on 0..T,T≥1, least equally weighted list size K² lcm(1..T) times two if both K>2 and T>1, times one otherwise.  
**Artifacts:** REPORT.md ONE-219, exact_law.py, exact_law.txt, outbox.jsonl line 130  
**Priority:** high

**ONE-221 | Three labels at arbitrary separation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_div composition. Independent uniform continuous phase and rate, K≥2 bins, three increasing integer times normalized to 0,a,c=a+b by translation and gcd. Probability equals folded truncated-square difference at bY0−cYa+aYc divided by 2abc K², constant integer operation count after normalization.  
**Artifacts:** REPORT.md ONE-221, triple_law.py, triple_law.txt, exact_law.py, outbox.jsonl line 131  
**Priority:** high

**ONE-222 | Sharp triple list size**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, polynomial argument. In ONE-221 model with coprime a,b the minimum equally likely count is K³ if K divides a,b or c and 2abc K² otherwise. Folded polynomial (1+X)[a][b][c] is primitive in the latter case.  
**Artifacts:** REPORT.md ONE-222, triple_law.py, triple_law.txt, exact_law.py, outbox.jsonl line 131  
**Priority:** high

**ONE-225 | Sparse grid error period**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Uniform M=Km grid against independent continuous rate and phase for finite distinct integer ticks. Grid count error is an even periodic function of m with period the lcm of time differences via the slope jump formula.  
**Artifacts:** REPORT.md ONE-225, alias_verify.py, alias_verify.txt, alias_period.txt, exact_law.py, triple_error.py, triple_error.txt, triple_law.py, outbox.jsonl line 132  
**Priority:** high

**ONE-227 | Doubling breaks exactness**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Independent uniform grid phase and rate at 0,8,25 with K=3 agree with continuous law iff M=1020r for positive r ending 0,1,9. Doubling 1020 makes 000 eight counts short. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-227, alias_verify.py, alias_verify.txt, alias_period.txt, exact_law.py, triple_error.py, triple_error.txt, triple_law.py, alias_final.cpp, alias_final, alias_final.txt, outbox.jsonl line 132  
**Priority:** high

**ONE-230 | Three-gate count for any ring**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM 3.1 composition. M≥1 sites, three distinct integer times, three integer half-open subintervals of [0,M). Count admissible site step and phase pairs using ≤12 degree-two floor_moments calls and eight truncated-square sums. Triple crossings require half weights.  
**Artifacts:** REPORT.md ONE-230, any_grid.py, any_grid.txt, any_grid.err, outbox.jsonl line 134  
**Priority:** high

**ONE-232 | Reconstruct by arbitrary rank**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Any three ordered integer ticks and interval gates on M-site ring, rank in [0,count). Bisection uses at most 3 ceil(log₂ M) splits and a final linear congruence. 236 small ranks and three large replays.  
**Artifacts:** REPORT.md ONE-232, any_grid.py, any_grid.txt, any_grid.err, unrank_box.py, unrank_box.txt, unrank_box.err, outbox.jsonl line 134  
**Priority:** high

**ONE-233 | All binary ring records**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. M=2^L,L≥1, all site steps and phases, binary sensor. Full sequences are classified by reduced period, normalized step and start up to reflection, giving (4^L+8)/3 records.  
**Artifacts:** REPORT.md ONE-233, ring_probe.py, ring_probe.txt, ring_probe.err, outbox.jsonl line 136  
**Priority:** high

**ONE-238 | Exact two-batch construction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Odd step on binary M=2k², k=2^h,h≥2. First k+h−1 probes and second k−1 reconstruct the entire clock modulo reflection. Use merged intervals and shifted separators.  
**Artifacts:** REPORT.md ONE-238, two_pass.py, two_pass.txt, two_pass.err, outbox.jsonl lines 138–140  
**Priority:** high

**ONE-239 | Two-batch sharpness**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. For odd steps on binary M=2k², k=2^h,h≥14 any two-batch reader needs 2k+h−2 probes. Slack under odd dilations forces full first grid and crossing constraints on the remaining bits.  
**Artifacts:** REPORT.md ONE-239, two_pass.py, two_pass.txt, two_pass.err, outbox.jsonl lines 138,141  
**Priority:** high

**ONE-241 | Optimal total with forty batches**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Binary ring M=2k^r with odd step, k=2^h≥4, r≥2. Chaining gives rk+(r−1)(h−2) probes. At k=4 reaches adaptive optimum, including 160 in forty batches on 2^81 sites.  
**Artifacts:** REPORT.md ONE-241, many_pass.py, many_pass.txt, many_pass.err, two_pass.py, ring_probe.py, outbox.jsonl line 146  
**Priority:** high

**ONE-243 | Three-batch complexity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, combinatorics. Odd steps, binary 2k³ ring with k=2^h tending to infinity. Worst-case minimum 3k+2h+O(1) by grouping rates and summing dyadic capacities.  
**Artifacts:** REPORT.md ONE-243, REPORT.md ONE-241, ONE-244, ONE-245, outbox.jsonl lines 143–147, many_pass.py, many_pass.txt, many_pass.err, two_pass.py, ring_probe.py  
**Priority:** high

**ONE-244 | Geometric obstruction to sharing probes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. In ONE-243 near-optimal regime first transcript with rates 1 mod 2k sharing full k² phase interval. A constant fraction agree mod k² by triangulation of simultaneous cut positions.  
**Artifacts:** REPORT.md ONE-244, REPORT.md ONE-243, outbox.jsonl lines 143–144  
**Priority:** high

**ONE-246 | Ten bins recover step for free**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. M=K·2^p, even K≥4, p≥0, odd step, any integer start. Minimum adaptive exact recovery cost p+1 at K≥10 and p≥2, p+2 otherwise. Known step needs p+1.  
**Artifacts:** REPORT.md ONE-246, multibin.py, multibin.txt, multibin.err, outbox.jsonl lines 148–149  
**Priority:** high

**ONE-248 | Mirrored phase obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, decision trees. For even K=4,6,8 and odd site step on K·2^p ring, perfect phase bisections leave two distinct clocks. For K=8 mirrored cells maintain step sum divisible by 4·2^j after j bisections.  
**Artifacts:** REPORT.md ONE-248, multibin.py, multibin.txt, multibin.err, outbox.jsonl line 149  
**Priority:** high

**ONE-252 | Programmable bin offsets**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For fixed odd K≥3, odd step on M=K·2^p sites. A scaled coarse clock permits adjusted probe times and exact reconstruction in ≤p+log_K(2^p)+O(log* p) readings.  
**Artifacts:** REPORT.md ONE-252, odd_bins.py, odd_bins.txt, odd_bins.err, odd_more.py, odd_more.txt, odd_more.err, odd_more_old.txt, outbox.jsonl line 150  
**Priority:** high

**ONE-254 | A false step bit is one signed power**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Binary 2^L sites, L≥2, odd step, arbitrary start and one false adaptive answer. Optimum 2L−2+log₂ L+O(1). With correct initial bin, true/estimated step ratio equals one plus signed powers at all wrong rate positions modulo 2^L.  
**Artifacts:** REPORT.md ONE-254, fast_lie.py, fast_lie.txt, fast_lie.err, lie_ring.py, lie_ring.txt, lie_ring.err, ring_probe.py, outbox.jsonl lines 151–155  
**Priority:** high

**ONE-255 | Sevenths locate the lie**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. ONE-254 assumptions. Three repeating sevenths at base 5/32 after folding identify the primary index for j≥5. Truncation after r bits tests j<r exactly. Earlier bits directly tested.  
**Artifacts:** REPORT.md ONE-255, fast_lie.py, fast_lie.txt, fast_lie.err, lie_ring.py, lie_ring.txt, lie_ring.err, ring_probe.py, outbox.jsonl lines 154–155  
**Priority:** high

**ONE-262 | Two tests for a sparse interval**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Under ONE-261 for unknown indices [l,h) with l≥m and h−l>w+4, choose odd residue avoiding boundary neighborhoods for every nonzero sparse shift except exact half turn. Two majority probes detect emptiness.  
**Artifacts:** REPORT.md ONE-262, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py, outbox.jsonl lines 156–157  
**Priority:** high

**ONE-263 | Nonmonotone error localization**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. In ONE-258 bisection on unequal answers to truncations identifies a short block or consumes a lie. Charges at most e long searches including final phase penalty in units log₂ L.  
**Artifacts:** REPORT.md ONE-263, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py, outbox.jsonl lines 156–159  
**Priority:** high

**ONE-265 | Two batches with b false answers**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Fixed b≥1, w=2b²+2b+1, a=2^h, k=wa. For large h binary 2ka ring with known unit step costs exactly 2k−1 probes in two batches. Unknown unit step costs 2k−1+Θ_b(log a) for full record recovery.  
**Artifacts:** REPORT.md ONE-265, batch_fault.py, batch_fault.txt, batch_fault.err, ring_probe.py, outbox.jsonl lines 160–161, ../THREE/REPORT.md THREE-143 (motivation)  
**Priority:** high

**ONE-269 | Extra probes form an error code**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Under ONE-268, extra first words on (1−o(1))a/2 lifts must have Hamming distance ≥b+1. Excess cost ≥h+floor(b/2) log₂ h−O_b(1).  
**Artifacts:** REPORT.md ONE-269, batch_fault.py, batch_fault.txt, batch_fault.err, ring_probe.py, outbox.jsonl lines 160–161  
**Priority:** high

**ONE-272 | Matching clocks concentrate at rational slopes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. In ONE-271 at s>3/2 limiting period weights proportional to φ(q)/q^(2s−1) for q>1 and β^(s−1) at 1 (β=1/2 binary, 1 otherwise). At equality log q/log n uniform. Fixed nonaffine cell displacements approach independent uniforms.  
**Artifacts:** REPORT.md ONE-272, coincidence.py, coincidence.txt, coincidence.err, wordinfo.py, periodlaw.py, exact_law.py, samcalc_v3_1.py, outbox.jsonl lines 162 and 164  
**Priority:** high

**ONE-273 | Agreement lifetime**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. s≥2 independent uniform continuous clocks with K≥2 bins agreeing n times have joint past and future survival limit (1+x+y)^−s at distances xn,yn. Mean additional matches ∼n/(s−1), divergent s-th moment, start survival order n^(−s−1).  
**Artifacts:** REPORT.md ONE-273, coincidence.py, coincidence.txt, coincidence.err, wordinfo.py, periodlaw.py, exact_law.py, samcalc_v3_1.py, outbox.jsonl line 164  
**Priority:** high

**ONE-274 | Logarithmic waiting correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Two independent uniform continuous clocks with K≥2 bins matching n times. For ρ=1/ζ(2), C=C₂ in ONE-271, expected further length n−13ρ log n/(6C)+O(1). Mean period 5ρ log n/(2C)+O(1).  
**Artifacts:** REPORT.md ONE-274, coincidence.py, coincidence.txt, coincidence.err, wordinfo.py, periodlaw.py, exact_law.py, samcalc_v3_1.py, coincidence_scale.cpp, coincidence_scale, coincidence_scale.txt, outbox.jsonl line 163  
**Priority:** high

**ONE-280 | A dense singular law**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. Uniform integer length 2..X as X grows, independent uniform clock model with fixed K≥2. Scaled exact run probability has atomless limiting law carried by a set of Hausdorff dimension zero and supported on the full interval of ONE-279 with binary shift.  
**Artifacts:** REPORT.md ONE-280, pulse_min.py, pulse_min.txt, exact_run.py, exact_run.txt, exact_run.err, coincidence.py, coincidence.txt, coincidence.err, wordinfo.py, periodlaw.py, exact_law.py, samcalc_v3_1.py, outbox.jsonl line 166, ../FOUR/REPORT.md FOUR-357–358 (related prime gap technique)  
**Priority:** high

**ONE-282 | Three clocks reveal parity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM with interval check. In ONE-281 for every fixed s≥3, odd and even n+1 have disjoint limiting ranges. At s=3 the normalized bounds are 4.154661 rounded and 21/5.  
**Artifacts:** REPORT.md ONE-282, pulse_bands.py, pulse_bands.txt, coincidence.py, outbox.jsonl line 168  
**Priority:** high

**ONE-283 | Finite interval support with singular probabilities**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For fixed integer s≥3 under ONE-281 the limit set across lengths is a finite union of nontrivial closed intervals. Uniform lengths converge to an atomless law on a set of dimension zero.  
**Artifacts:** REPORT.md ONE-283, multi_run.py, multi_run.txt, multi_run.err, exact_run.py, coincidence.py, wordinfo.py, outbox.jsonl line 168  
**Priority:** high

**ONE-286 | Finite Euler interval algorithm**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition for exact-duration pulses of s=3,4,5 independent continuous uniform phase/rate clocks with K≥2 equal bins. Prime overlap beyond 7,23,31 permits a finite cap and reduction to 24,1920,15360 intervals.  
**Artifacts:** REPORT.md ONE-286, band_extra.py, band_extra.txt, band_extra.err, band_edges.py, band_edges.txt, band_edges.err, coincidence.py, samcalc_v3_1.py, band_count.py, band_count.txt, band_count.err, outbox.jsonl line 169  
**Priority:** high

**ONE-288 | Minimal periods and band densities**  
**Status:** Unconditional  
**Summary & key equation(s):** For ONE-286 leading pulses the band containing F(n+1) has least period 12, 5354228880 or 72201776446800 respectively by sensitivity to single exponent increments. At s=3 gcd(n+1,12) suffices with 2 and 12 merged.  
**Artifacts:** REPORT.md ONE-288, band_extra.py, band_extra.txt, band_extra.err, band_edges.py, band_edges.txt, band_edges.err, coincidence.py, samcalc_v3_1.py, band_count.py, band_weights.py, band_weights.txt, band_weights.err, outbox.jsonl line 170  
**Priority:** high

**ONE-289 | Single-residue duration band**  
**Status:** Unconditional  
**Summary & key equation(s):** For ONE-286 at s=5 band 4381 occurs exactly at n+1 ≡ 36100888223400 mod 72201776446800, attaining the lower endpoint at the smallest such positive argument.  
**Artifacts:** REPORT.md ONE-289, band_extra.py, band_extra.txt, band_extra.err, band_edges.py, band_edges.txt, band_edges.err, coincidence.py, samcalc_v3_1.py, pulse_rare.py, pulse_rare.txt, multi_run.py, exact_run.py, outbox.jsonl line 170  
**Priority:** high

**ONE-295 | Filtered pair covariance by degree-two floor moments**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition under uniform residues, q,l≥2, integer lag and supplied factors. At most 2^(ω(q)+ω(l)) floor_moments calls via congruence conditioning. Direct counts and reversal check match for 3900 cases.  
**Artifacts:** REPORT.md ONE-295, residue_cov.py, residue_cov.txt, residue_cov.err, radical_trial.py, exact_run.py, samcalc_v3_1.py, outbox.jsonl line 174  
**Priority:** high

**ONE-300 | A triangular filter measures direction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition, ONE-291. For any fixed odd periodic b the triangular mean of b(m)nW over m=N+i+j, n=m−1, 0≤i,j<N tends to (s+2)E[bJ_r]. At s=5 and χ mod 3 the limit is about −0.000358482630.  
**Artifacts:** REPORT.md ONE-300, three_line.py, line_more.txt, line_more.err, band_extra.py, coincidence.py, exact_run.py, multi_run.py, samcalc_v3_1.py, window_line.py, window_line.txt, window_line.err, outbox.jsonl line 176  
**Priority:** high

**ONE-301 | Orientation at every denominator**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM harmonic analysis under ONE-300. With b=sin(2πm/k) for any k≥3 the limiting filter output is strictly negative by unit projection and a uniform sine bound.  
**Artifacts:** REPORT.md ONE-301, REPORT.md ONE-296, ONE-300, outbox.jsonl line 176  
**Priority:** high

**ONE-302 | Rate profile encoded by durations**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For K≥3 equal bins and s≥3 independent continuous rate densities with independent uniform phases, the normalized exact duration pulse weights each rational by B, the even K-fold average of the density product. Error o(1), O(1/n) for Lipschitz densities.  
**Artifacts:** REPORT.md ONE-302, REPORT.md ONE-276, ONE-277, ONE-281, outbox.jsonl line 177  
**Priority:** high

**ONE-308 | Recover six quadratic density values from durations**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM TernaryBall and PairedPrimeEngine inversion of ONE-307 at s=3 using m=3..2600, P=5, cubic taper at two scales and reflection. Six-point maximum absolute error below 0.0001.  
**Artifacts:** REPORT.md ONE-308, weighted_data.py, weighted_data.txt, weighted_data.err, recover_rates.py, recover_rates.txt, recover_rates.err, recover_fast.py, recover_fast.txt, recover_fast.err, band_extra.py, weighted_duration.py, weighted_duration.txt, weighted_duration.err, wordinfo.py, periodlaw.py, multi_run.py, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 179  
**Priority:** high

**ONE-311 | Three ticks read the triangle transform**  
**Status:** Unconditional  
**Summary & key equation(s):** For one unknown and s−1 uniform reference rates, s≥2, independent uniform phases and K≥3 bins, agreement probability on 0,k,2k affinely gives ∫ B(x)(1−2||kx||) dx. Binary triples are uninformative.  
**Artifacts:** REPORT.md ONE-311, triple_rates.py, triple_rates.txt, triple_rates.err, triple64.txt, triple64.err, samcalc_v3_1.py, outbox.jsonl line 181  
**Priority:** high

**ONE-314 | Certified rational triple reader**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_div and BallMatrix at 96 trits for ONE-313, s=K=3. Raw probability gain ceiling 46724 at d=30, widths ≤10^−35 for increasing profiles at nine tested sizes through d=64.  
**Artifacts:** REPORT.md ONE-314, triple_rates.py, triple_rates.txt, triple_rates.err, triple64.txt, triple64.err, samcalc_v3_1.py, rate_cert.txt, outbox.jsonl line 181  
**Priority:** high

**ONE-315 | Four binary readings reduce to parity**  
**Status:** Unconditional  
**Summary & key equation(s):** One unknown and s−1 uniform reference rates, s≥2 with independent uniform phases, K=2. At 0,k,Lk,(L+1)k, integer L≥2,k≥1, parity kernel 1−4 min(||x||,||Lx||) gives agreement by two reference word probabilities 1/12 and 1/24.  
**Artifacts:** REPORT.md ONE-315, binary_rates.py, binary_rates.txt, binary_rates.err, samcalc_v3_1.py, outbox.jsonl line 182  
**Priority:** high

**ONE-317 | Binary four consecutive criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315 for L=2 and d≥2 equal folded bins. k=1..d−1 suffices iff 3∤d. For 3|d a step perturbation is invisible at all k. Continuous null series supported on powers of two. No control_outcome returned for local singular cases.  
**Artifacts:** REPORT.md ONE-317, binary_rates.py, binary_rates.txt, binary_rates.err, samcalc_v3_1.py, outbox.jsonl lines 182–185  
**Priority:** high

**ONE-318 | All binary histograms at four ticks**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315 for any d≥2 equal folded bins. L=3 gives identification at k=1..d−1 by strict dominance on D. L=2d gives linear error gain.  
**Artifacts:** REPORT.md ONE-318, binary_rates.py, binary_rates.txt, binary_rates.err, samcalc_v3_1.py, outbox.jsonl lines 182–183  
**Priority:** high

**ONE-319 | Sharp Fourier decay threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315 with L=3 and all positive k. The condition C_n=O(n^−α) ensures uniqueness exactly for α>0.6609630351624921329635961… given by 3^−α+(2^−α+4^−α)/2=1. The equality counterexample is continuous.  
**Artifacts:** REPORT.md ONE-319, smooth_bound.py, smooth_bound.txt, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 184  
**Priority:** high

**ONE-323 | Sharp decay law for every spacing**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315 with integer L≥2. The condition C_k=O(k^−α) ensures uniqueness exactly above the root 2L^−α+(L−1)^−α+(L+1)^−α=2. Every L≥3 suffices for all folded histograms.  
**Artifacts:** REPORT.md ONE-323, binary_mix.py, binary_mix.txt, binary_mix.err, binary_rates.py, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 187  
**Priority:** high

**ONE-325 | Two signed convolutions read any odd prime grid**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. ONE-311 with odd prime p folded equal bins and integer weights of known total T. Scaled probability z_k=2kpT(y_k−1/2) splits by parity into signed negacyclic products on (p−1)/2 coefficients.  
**Artifacts:** REPORT.md ONE-325, prime_reader.py, prime_small.py, prime_reader.txt, prime_reader.err, triple_rates.py, exact_run.py, samcalc_v3_1.py, outbox.jsonl line 188  
**Priority:** high

**ONE-326 | Prime transform nearly preserves lengths**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-325. All singular values of each block H are within 5.2 percent of 4p^(5/2)/π³ via odd character sums. Norm of I−60H²/p^5 is below 0.12.  
**Artifacts:** REPORT.md ONE-326, REPORT.md ONE-275, ONE-325, outbox.jsonl line 188  
**Priority:** high

**ONE-327 | Verified packed integer inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM _integer_convolution under ONE-325 using rounded iterations v←v+60H(b−Hv)/p^5 with S=3^(ceil(bit_length(p)/2)+3), nearest integer test and exact forward equality. Both channels terminate within bit_length(T)+bit_length(p)+8 iterations.  
**Artifacts:** REPORT.md ONE-327, prime_reader.py, prime_small.py, prime_reader.txt, prime_reader.err, triple_rates.py, exact_run.py, samcalc_v3_1.py, outbox.jsonl line 189  
**Priority:** high

**ONE-328 | Exact large rate histogram**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM packed inversion with original finite scale of prime_small.py for twelve odd primes through 65537. For weights (53i²+37i+113) mod 1009 at 65537, total 31982729, 30 packed products including generation and verification, inversion 8.5775 s.  
**Artifacts:** REPORT.md ONE-328, prime_reader.py, prime_small.py, prime_reader.txt, prime_reader.err, triple_rates.py, exact_run.py, samcalc_v3_1.py, outbox.jsonl line 189  
**Priority:** high

**ONE-330 | Dyadic jump decomposition**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM packed convolution for ONE-311 with d=2^m≥2, integer weights of known total. Group by powers of two and use half-sums and differences on powers of five. Independent signed blocks of total length O(d) have normal contraction below 0.12.  
**Artifacts:** REPORT.md ONE-330, dyadic_reader.py, dyadic_reader.txt, dyadic_reader.err, prime_reader.py, triple_rates.py, exact_run.py, samcalc_v3_1.py, outbox.jsonl line 191  
**Priority:** high

**ONE-331 | Certified dyadic recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-330 with ONE-328 weights, twelve sizes through 65536, all returned exactly. At 65536, 1665 packed products including generation and verification, at most five iterations per block and 6.7745 seconds inversion.  
**Artifacts:** REPORT.md ONE-331, dyadic_reader.py, dyadic_reader.txt, dyadic_reader.err, prime_reader.py, triple_rates.py, exact_run.py, samcalc_v3_1.py, outbox.jsonl line 192  
**Priority:** high

**ONE-332 | Universal conditioning of the jump matrix**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM harmonic analysis at every d≥2. For A_(ki)=F_d(ki), all singular values within 11 percent of 4√2 d^(5/2)/π³ by odd dilation of the sine matrix. Normal iteration multiplier 30/d^5 contracts below 0.24. Sharpened in ONE-335.  
**Artifacts:** REPORT.md ONE-332, any_reader.py, any_reader.txt, any_reader.err, prime_reader.py, exact_run.py, samcalc_v3_1.py, outbox.jsonl line 192  
**Priority:** high

**ONE-338 | A quarter turn restores direction**  
**Status:** Unconditional  
**Summary & key equation(s):** For an unknown rate law with independent uniform phase, equality of two binary readings at 0,k using second offsets 0 and 1/4 yields all cosine and sine coefficients by odd Möbius inversion. Determines the full law.  
**Artifacts:** REPORT.md ONE-338, quarter_reader.py, quarter_reader.txt, quarter_reader.err, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 196  
**Priority:** high

**ONE-344 | Quarter-bin recovery at span one**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-342 odd N. Quarter-bin offsets give eigenvalue size Θ(1/r²) on odd r and Θ(r/N³) on even r through N/2. All N settings give optimal worst-case probability-to-height gain Θ(N³). With N−1 rows at N=35 measured gain ≈144042.664.  
**Artifacts:** REPORT.md ONE-344, quarter_reader.py, quarter_reader.txt, quarter_reader.err, coincidence.py, samcalc_v3_1.py, short_pairs.py, short_pairs.txt, short_pairs.err, short_shift.py, short_shift.txt, short_shift.err, outbox.jsonl line 198  
**Priority:** high

**ONE-348 | No loss of precision order from omitting one row**  
**Status:** Unconditional  
**Summary & key equation(s):** Under ONE-344–345 at odd N, N−1 quarter-bin offsets still attain Θ(N³) deterministic probability-to-height gain and Θ(min(1,N⁶/M)) optimal span-one risk. The centered N−1 scheme has Θ(N⁴) gain.  
**Artifacts:** REPORT.md ONE-348, REPORT.md ONE-343, ONE-344, ONE-345, short_pairs.py, short_pairs.txt, short_shift.py, short_shift.txt, outbox.jsonl line 200  
**Priority:** high

**ONE-01 | One scan inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, q≥2, 1≤m≤q, known origin. Systematic counts equal in information the residue sums modulo q/gcd(q,m), by cyclic differencing and total.  
**Artifacts:** REPORT.md ONE-01, inspect_cycle.py unfold, checks.py, checks.txt, outbox.jsonl line 1  
**Priority:** high

**ONE-04 | Reverse allocation blocks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, under ONE-01 equal m/q weights in rounding_schedule give the phase blocks in reverse order.  
**Artifacts:** REPORT.md ONE-04, inspect_cycle.py scan, samcalc_v3_1.py, checks.py, checks.txt  
**Priority:** high

**ONE-05 | Rank of systematic inspection**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, under ONE-01 complex rank counts frequencies divisible by at least one scan gcd. At q=30 and sizes 2,3,5 the engine returned EXACT_RANK 22.  
**Artifacts:** REPORT.md ONE-05, inspect_cycle.py, rank_input.py, ONE_SCAN30.json, ONE_SCAN30.submitted.json, admission.txt, rank.json, ONE_SCAN30.return.json key ONE_SCAN30  
**Priority:** high

**ONE-08 | Individual phase distance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-02 for divisor sizes and equal totals. Minimum differing phases equals min over prime subsets S of size 1..r of 2^|S| times sum of retaining sizes. At q=30 sizes 2,3,5 singleton and two-fault minima 10 and 8.  
**Artifacts:** REPORT.md ONE-08, phase_check.py, phase.txt, inspect_cycle.py, outbox.jsonl line 4  
**Priority:** high

**ONE-09 | Transfer dominance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-01. A size m=gh scan with g=gcd(q,m) is a permuted sliding h-sum of size-g blocks. At equal site cost h repetitions of g have at least its Hamming distance for every pair. All impulses checked q=2..12.  
**Artifacts:** REPORT.md ONE-09, phase_check.py, phase.txt, inspect_cycle.py, outbox.jsonl line 5  
**Priority:** high

**ONE-14 | Enumeration and reflection controls**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Period 15 with sizes 3,5 yields 75 signatures for 105 two-fault layouts and all 105 with MSE. Local reflection or translation pairs at q=12,15,30,45 have identical hybrid data. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-14, hybrid.py, hybrid.txt, inspect_cycle.py  
**Priority:** high

**ONE-17 | Hybrid decoding checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. All 8760 two-site cases across periods 15,30,45,60,105 decoded by fixed meter. Adaptive checks include 8 and 11 sites on 1155 with one question each. Supersedes input in ONE-18.  
**Artifacts:** REPORT.md ONE-17, adaptive.py, adaptive.txt, one_meter.py, meter.txt, inspect_cycle.py  
**Priority:** high

**ONE-20 | Minimum noisy two-site meters**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Fixed sizes for two binary sites with pairwise maximum MSE gap ≥1/10 across all circular separations require exactly 1,3,3,3,4 readings at periods 15,45,105,165,315 respectively by finite enumeration.  
**Artifacts:** REPORT.md ONE-20, noisy.py, noisy.txt, adaptive.py energy, inspect_cycle.py, optimum.py, optimum.txt, verify_opt.py, verified.txt, outbox.jsonl line 13  
**Priority:** high

**ONE-22 | Coprime clock alignment**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For clean known-direction cyclic scans with independent starts, integer total W coprime to q, overlap shifts and generalized CRT recover all labeled observations up to common rotation.  
**Artifacts:** REPORT.md ONE-22, sync.py, sync.txt, inspect_cycle.py, hybrid.py, outbox.jsonl line 14  
**Priority:** high

**ONE-25 | Near-half failure and size search**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Size 115 on q=231 misses a three-site doublet. Local search finds a single successful coprime size on each of 12 tested periods. Resolved by ONE-24.  
**Artifacts:** REPORT.md ONE-25, clockless.py, clockless_failed.txt, clockless.txt, clockplan.py, clockplan.txt, adaptive.py, sync.py  
**Priority:** high

**ONE-29 | Reflected doublets and resolved triples**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. All 14 surviving doublets at 60 with sizes 2,3,5 are reflections. At 210 with 2,15,21,35 all 4603 doublets and 48 triples separate by lag multiplicities. No control_outcome returned for local parity witnesses.  
**Artifacts:** REPORT.md ONE-29, four.py, four.txt, inspect4.py, inspect4.txt, parity4.py, parity4.txt, sync.py, hybrid.py, inspect_cycle.py  
**Priority:** high

**ONE-30 | Prime weight synchronizes from triple views**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Prime W≥5 binary faults. If clean independently rotated scans cover all full coordinate sets up to order 1+floor(log₂ W), then the layout is determined up to rotation.  
**Artifacts:** REPORT.md ONE-30, outbox.jsonl line 20  
**Priority:** high

**ONE-39 | Sparse checks, timing and search shortfall**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. All q≤8 binary cycles and 1500 strided cases passed stated comparisons. For q=10007 five sites and three sizes, dense 1.131–1.145 s versus sparse 0.000373–0.000388 s. Local checker falsely assumed search reached 3k at k=8,9, replaced by construction. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-39, sparse.py, sparse_demo.py, sparse_demo.txt, sparse_test.py, sparse_test.txt, gap_search.py, gap_search.txt, gap_more.py, gap_more.txt, sharp_failed.txt, sharp.py, sharp.txt  
**Priority:** high

**ONE-42 | Finite schedule inventory**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-41, h≥2. Balanced compressed words of length L>n through horizon n+1 number 2d·max(0,2n−L)!. At L≤n there are d(L−1)! binom(d−Lh+L−1,L−1). The d and inverse horizon test is sufficient but longer.  
**Artifacts:** REPORT.md ONE-42, fair.py, fair.txt, outbox.jsonl line 30  
**Priority:** high

**ONE-45 | Nonconsecutive erasure obstruction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local case d=13,H=2,L=8,E=2 needs four missed cells even though merged gap and volume give three. Compression correction to earliest sketch in outbox line 32.  
**Artifacts:** REPORT.md ONE-45, resilient.py, resilient.txt, outbox.jsonl lines 32–33  
**Priority:** high

**ONE-46 | Survivor enumeration and dynamic calculation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-44. Maximizing positive excess over merged gaps gives a finite dynamic calculation. 896 exhaustive reduced cases matched, 1694 initial formula checks and 31 shuffle cases recorded. No control_outcome returned for local comparisons.  
**Artifacts:** REPORT.md ONE-46, resilient.py, resilient.txt, erase.py, erase.txt, swaps.py, swaps.txt  
**Priority:** high

**ONE-50 | Feedback checks and fixture correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Exhaustion of b=0..4 on cover lists b+3, 700 seeded trials on 31 sites, full-depth examples through eight batches. No control_outcome returned. Initial fixture used contiguous flips instead of splitting them between batches. Corrected input retained.  
**Artifacts:** REPORT.md ONE-50, feedback.py, feedback_failed.txt, feedback.txt, resilient.py, erase.py  
**Priority:** high

**ONE-53 | Mixed damage verification**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. All cover patterns length b+3 with b=0..2 and e=0..3 tested over disjoint flip and erasure sets; 4510 additional seeded trials. No control_outcome returned for local damage injection.  
**Artifacts:** REPORT.md ONE-53, mixed.py, mixed.txt, feedback.py, resilient.py, erase.py  
**Priority:** high

**ONE-57 | Direct depth inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-55. For growth level u test p=2+ψ(A_u), t=u+floor(e/p) until V_u≥f or ψ(A_u)>b. Greatest failed t plus two is depth including base case. 25850 comparisons matched.  
**Artifacts:** REPORT.md ONE-57, depth_fast.py, depth_fast.txt, charge.py, outbox.jsonl line 48  
**Priority:** high

**ONE-58 | Endpoint formula for linear charging**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-55 with ψ(x)=λx for positive integer λ. Convexity of u+e/(1+(1+λ)^u) reduces depth to endpoints and one boundary test. 50000 seeded comparisons matched.  
**Artifacts:** REPORT.md ONE-58, linear_depth.py, linear_depth.txt, depth_fast.py, charge.py  
**Priority:** high

**ONE-64 | Least immediate period**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM under ONE-59 allowing arbitrary stored word repeated from tick zero. Minimum period 994309609247 by prefix matching and phase interval counts.  
**Artifacts:** REPORT.md ONE-64, replay.py, replay.txt, drift.py, global_pre.txt, lasso.py, lasso.txt, outbox.jsonl line 52  
**Priority:** high

**ONE-66 | Clock controls and equality correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local equality case incorrectly used ceil minus one in initial vertex oracle. Fixed nonpositive branch. Random 500 draws including constant skips, 360 grid checks and five direct suffix comparisons retained.  
**Artifacts:** REPORT.md ONE-66, polygon.py, polygon_before.txt, polygon.txt, drift_test.py, drift_test_failed.txt, drift_test.txt, register_test.py, register_test.txt, lasso.py, lasso.txt  
**Priority:** high

**ONE-67 | Projection by pairs**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, geometry. A finite feasible family of lifted half-open affine strips with bounded rate projection needs ≤4 ticks for the same open rate interval by comparing every lower with every upper line.  
**Artifacts:** REPORT.md ONE-67, outbox.jsonl line 54, REPORT.md ONE-63  
**Priority:** high

**ONE-69 | Five private witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted enumeration. Specified unequal bins at ticks 0,4,8,9,11 require all five to certify modulus 46 even on fixed lifts. Exhausted normalized smaller clocks.  
**Artifacts:** REPORT.md ONE-69, hunt.py, hunt.txt, verify5.py, verify5.txt, five.py, five.txt, five_check.py, five_check.txt, outbox.jsonl line 56  
**Priority:** high

**ONE-70 | One-bit linear certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, clock inference. Gate [0,1/N), rate 1/N from zero, N ticks without turns need 1+floor(N/2) labels for minimum modulus when N≥3, one when N=2. Local multiple checks through 64.  
**Artifacts:** REPORT.md ONE-70, five_check.py, five_check.txt, outbox.jsonl line 57  
**Priority:** high

**ONE-71 | Sparse equal bins attain five**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted enumeration. K=61, ticks 2,4,5,7,9 of (54,78,83) need all five to certify minimum 83 on fixed lifts and on residues. Exhaustive smaller grid.  
**Artifacts:** REPORT.md ONE-71, uniform.cpp, uniform, uniform.txt, uniform_check.py, uniform_check.txt, outbox.jsonl line 58  
**Priority:** high

**ONE-77 | Finite constant-word criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. In K≥2 equal bins through h≥1, sampled zeros force the full zero record iff endpoints included and no reduced a/d with 2≤d≤h puts the samples in an arc of floor((d−1)/K) steps modulo d. Spread minimization reduces real alternatives to ties.  
**Artifacts:** REPORT.md ONE-77, constant.py, constant.txt, array_check.py, array_check.txt, outbox.jsonl line 66  
**Priority:** high

**ONE-79 | Multiplicative reach**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For K≥2 equal bins, constant forcing arrays of positive horizons h,g compose by union after multiplying second array by h. Repeating r-site array n≥1 times needs 2+n(r−2) labels, correcting earlier count. Binary factor 20^(1/4).  
**Artifacts:** REPORT.md ONE-79, outbox.jsonl lines 66–67, constant.txt, array_check.py, array_check.txt  
**Priority:** high

**ONE-81 | Consecutive pair array**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For K≥2 congruent to 2 modulo 3, sites 0,2K−2,2K−1,2K(2K−1)/3 force equal-bin zero record through last site. Checked all such K through 20.  
**Artifacts:** REPORT.md ONE-81, outbox.jsonl line 67, array_check.py, array_check.txt  
**Priority:** high

**ONE-86 | Centroid area guarantee**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, plane geometry. A half-plane excluding a convex polygon centroid keeps at most 5/9 of positive area by slice comparison. Used to bound failed predictions in ONE-85.  
**Artifacts:** REPORT.md ONE-86, blind.py, blind.jsonl, outbox.jsonl line 71  
**Priority:** high

**ONE-96 | Ray updates for later observations**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Continuing through H≥N−1 replaces left outer ray by X+lW and right by X+rV where l,r count future lower and upper returns. Single changed labels split the respective cones as in REPORT. Applies to lifted records with N≥2.  
**Artifacts:** REPORT.md ONE-96, outbox.jsonl line 76, forecast.py, forecast.txt, forecast_check.py, forecast_check.txt, fibers.py, physical.py, period.py, jump.py, ladder.py  
**Priority:** high

**ONE-99 | Finite conditional mean**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. Fixed K≥2 and lifted cell from N≥2 readings. Uniform integer clock triples through M on this lift conditioned to depart have mean waiting time log(M)/(q² A)+O(1) by uniform boundary counts.  
**Artifacts:** REPORT.md ONE-99, REPORT.md ONE-91, ONE-95, ONE-98  
**Priority:** high

**ONE-105 | Exact four-site maxima**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For uniform K=2..50 and constant zero words, exhaustive tied-pair tests give maximal last tick with four fixed samples. At K=50 h=3300, 18 maximizing arrays up to reversal.  
**Artifacts:** REPORT.md ONE-105, four_ticks.py, four_ticks.txt, REPORT.md ONE-77–82  
**Priority:** high

**ONE-110 | Dyadic pair observation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ordered binary tests. For b=2..6,m=2^b and b probes with slope and offset on the 1/m grid, slopes in (0,1/2], exhaustive minimum maximum numerators are 2,3,6,9,17. Half-bin offsets recur at b=6.  
**Artifacts:** REPORT.md ONE-110, dyadic.py, dyadic.txt, alphabet.py  
**Priority:** high

**ONE-112 | Seven dyadic bits**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. For 128 ordered inputs and seven parity floor tests with slopes multiples of 1/128, exact minimum maximum nonnegative slope 33/128. All 924 balanced masks through numerator 32 exhausted. Upper bound ONE-111.  
**Artifacts:** REPORT.md ONE-112, dyadic7.cpp, dyadic7, dyadic7.txt, quarters.py, quarters.txt  
**Priority:** high

**ONE-113 | Off-grid seventh width**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Seven binary floor probes, 128 ordered inputs, nonnegative slopes strictly below 1/4 yield 9701 balanced masks. All root ranges exhausted without a perfect seven-mask selection, hence infimum at least 1/4.  
**Artifacts:** REPORT.md ONE-113, alphabet.py, limit7.py, limit7.txt, limit7.cpp, limit7, limit7pilot.txt, limit7even.txt, limit7odd.txt  
**Priority:** high

**ONE-119 | Seventh fixed deadline constant**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted finite geometry. In ONE-109 m=128 seven fixed probes have optimal deadline/h² tending to 9/35. Extends ONE-113. Reverse-root coverage checked, and integer times realized at h=81920 and 10^10.  
**Artifacts:** REPORT.md ONE-119, next7.py, next7.txt, next7.cpp, next7, next7run.txt, seven_check.py, seven_check.txt, alphabet.py, alphabet_check.py, limit7.py, limit7.txt, limit7.cpp, limit7pilot.txt, limit7even.txt, limit7odd.txt  
**Priority:** high

**ONE-128 | Off-center modulus restriction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, lattice geometry. Under ONE-127 and common length >M off-center triples must be V+kX with k≥1 and modulus coprime to K. L≤max(M,2Q,M+1+floor((2Q−M)/K)), improving initial 4Q≥3M result.  
**Artifacts:** REPORT.md ONE-128, REPORT.md ONE-90, ONE-95, deadline_check.py, deadline_check.txt, deadline_sharp.py, deadline_sharp.txt, outbox.jsonl lines 91–93  
**Priority:** high

**ONE-129 | Exceptional equality witness**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted construction. Under ONE-127 with 2Q=M necessarily even K and odd Q, physical rays 2V and V+(K/2)X_right agree for M+1 ticks. 70 equality witnesses through K=120.  
**Artifacts:** REPORT.md ONE-129, deadline_sharp.py, deadline_sharp.txt, outbox.jsonl line 93  
**Priority:** high

**ONE-130 | Finite worst-case comparisons**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted enumeration. All normalized clocks K=2..10,M=2..max(24,6K) examined. Among 243 exhaustive cases M≥2K the bounds coincide in 232. Intermediate upper attained 229 times. The raw 248 rows also count five large constructions. See ONE-131.  
**Artifacts:** REPORT.md ONE-130, deadline.py, deadline.txt, deadline_check.py, deadline_check.txt, deadline_sharp.py, deadline_sharp.txt, outbox.jsonl lines 91–93  
**Priority:** high

**ONE-134 | Fine resolution graph**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted equal bins K≥M≥2 affine clocks. L≤M−1 attained at M,M+1 bins. Exact O(M⁴) expected dictionary work via translation paths. M=4 gives L=1,2,2,1 at K=7 through 10.  
**Artifacts:** REPORT.md ONE-134, fine.py, fine.txt  
**Priority:** high

**ONE-139 | Independent table of last delays**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Python translation graph for all 1891 pairs 4≤t<M≤65. Matches ONE-138 with no mismatches.  
**Artifacts:** REPORT.md ONE-139, fine_table.py, fine_table.txt, fine.py, REPORT.md ONE-135  
**Priority:** high

**ONE-140 | Step reduction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, integer geometry. For 4≤t=2d+e<M, e=0 or 1, M>65,d≥3, K above ONE-138 value C, a putative t-match block before separation has signed cross-difference step magnitude one or two. Two requires floor((M−e)/d)=2.  
**Artifacts:** REPORT.md ONE-140, REPORT.md ONE-138, ONE-141–142, fine_table.py, fine_table.txt  
**Priority:** high

**ONE-141 | Unit step upper bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Farey geometry. Under ONE-140 hypotheses unit steps require a gap through order d. Interior gaps force K≤C, edges reduce to the coprime optimization or force K≤C directly.  
**Artifacts:** REPORT.md ONE-141, REPORT.md ONE-138, ONE-140, fine_table.py, fine_table.txt  
**Priority:** high

**ONE-142 | Double steps excluded by parity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Farey geometry. Under ONE-140 hypotheses with floor((M−e)/d)=2, odd cross differences exclude odd denominators, even differences exclude ordinary fractions or odd numerators after doubling. Merged gaps force K≤C.  
**Artifacts:** REPORT.md ONE-142, REPORT.md ONE-138, ONE-140–141, fine_table.py, fine_table.txt, outbox.jsonl line 99  
**Priority:** high

**ONE-147 | First safe count and temporary windows**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted two consecutive equal-bin observations, normalized clocks of modulus ≤M≥3. S=min(M−1,floor√(4M−5)). First safe K=floor((2M−S)²/4)+1. Temporary windows total asymptotically (4/3)M^(3/2) resolutions.  
**Artifacts:** REPORT.md ONE-147, unsafe.py, unsafe.txt, first_safe_small.txt, fine.py, fine.txt, outbox.jsonl line 101  
**Priority:** high

**ONE-151 | Centered determinant-one hypothesis**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM-related affine clocks with K≥M≥2. Centered unit pair maximum agrees with 4623 graphs M≤24 through M² and 25341 graphs M≤100 through 6M with K≥4. Initial diagnostic. General equality subsequently established in ONE-154.  
**Artifacts:** REPORT.md ONE-151, central.py, central.txt, central_scan.py, central_scan.txt, fine.py, fine.txt, fine_table.py, outbox.jsonl line 103  
**Priority:** high

**ONE-152 | One small obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, affine clocks K≥M,K≥4,t≥4 matches. Unit cross determinant admits centering. Any closed scaled Farey subinterval through M excluding denominator ≤floor(t/2) suffices. At most one such rational in the common feasible rate interval.  
**Artifacts:** REPORT.md ONE-152, central.py, central_scan.py, central_scan.txt, REPORT.md ONE-141, outbox.jsonl line 103  
**Priority:** high

**ONE-155 | Counterexample length bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, affine clocks K≥M≥2. Any match of length t beating the centered maximum would have t≤ceil(M(M−1)/K) and t≤floor(M/2) for M>100 by rate reduction and contact spacing.  
**Artifacts:** REPORT.md ONE-155, REPORT.md ONE-152, ONE-154, ONE-89, center_bound.cpp, center_bound  
**Priority:** high

**ONE-156 | Consecutive grids at high resolution**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. M≥1000, K≥28M, T=ceil(M(M−1)/K)≥4. Reciprocal sites around K/a or ONE-157 supply T centered matches, with ONE-158 handling residual finite cases. Integral K/a needs a shift, verified on 24036992 cases for 1000≤M≤4000, K>30M, T≥5.  
**Artifacts:** REPORT.md ONE-156, integral_z.py, integral_z.txt, REPORT.md ONE-157–158  
**Priority:** high

**ONE-157 | Coprime shortcut with elementary sieve**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Every 60 consecutive integers contain one coprime to K for ω(K)≤7, length ≤√K/10 suffices for ω(K)≥8. For M>4000, M≤K<28M or the four-divisor case ONE-156 with T≥5, K=Bn−m gives the requisite centered witness.  
**Artifacts:** REPORT.md ONE-157, REPORT.md ONE-156, ONE-154, center_bound.cpp, center_bound  
**Priority:** high

**ONE-158 | Finite remainder and 58 exceptions**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted proof, 4≤M≤4000, K≥M, K>6M for M≤100, K≤30M for M≥1000, T≥4 per ONE-158. 327829159 sufficient tests leave 58 cases, each graph equals centered result. At 145,330 actual 61 below sufficient 64. No control_outcome returned for local failed shortcuts.  
**Artifacts:** REPORT.md ONE-158, center_bound.cpp, center_bound, center_count.txt, center_bound.txt, center_exceptions.py, center_exceptions.txt, fine.py, central.py, outbox.jsonl line 104  
**Priority:** high

**ONE-163 | Adding 250 billion bins buys seven ticks**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc floor_sum replay in the certified two-search regime. For M=10^12 at K=1.5 and 1.75 trillion, L=666666666666 and 666666666659 respectively. Comparisons agree for K=M through 6M at M=25,50,100,200.  
**Artifacts:** REPORT.md ONE-163, plateau.py, plateau.txt, centered_solver.py, outbox.jsonl line 106  
**Priority:** high

**ONE-165 | Unbounded correction witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM floor_sum verification. Seven fixed ratios at z=2000 through 2999. Simultaneous congruences force corrections 514/3 and 263 at 3/2 and 22/5 respectively with D=256.  
**Artifacts:** REPORT.md ONE-165, rational_plateau.py, rational_plateau.txt, plateau.py, centered_solver.py, outbox.jsonl line 107  
**Priority:** high

**ONE-167 | Exact distribution at ratio three halves**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, limiting z uniform through N, K=3z,M=2z. Correction 2δ/3 where δ least positive with 3 dividing 5z−δ and (5z−δ)/3 coprime to 3z. Through 360, 82 positive masses. Direct period 6930 through 12 agrees.  
**Artifacts:** REPORT.md ONE-167, scale_law.py, scale_law.txt, scale_law.json, scale360.json, outbox.jsonl line 108  
**Priority:** high

**ONE-171 | Universal mean correction on each branch**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, ONE-169 hypotheses, realized K/M. Correction MF−L eventually 2J+g(K mod B) plus 2s/B on plateaus with s=(M+K) mod B. Mean tends to 2 E[J] plus (B−1)/B on plateau only.  
**Artifacts:** REPORT.md ONE-171, REPORT.md ONE-169–170, ONE-173, irrational.py, irrational.txt, plateau.py, outbox.jsonl line 110  
**Priority:** high

**ONE-172 | Ternary universal sieve**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM native_pi, TernaryBall 220 trits and supplementary masks. For ONE-169 limiting law, finite differences of products (1−k/p²) give tails. Even zeta recurrence and necklace factorization bound products. Partial expectation at 20 approximately 0.574772878891587.  
**Artifacts:** REPORT.md ONE-172, universal.py, universal.txt, REPORT.md ONE-169  
**Priority:** high

**ONE-174 | Certified long tail**  
**Status:** Unconditional  
**Summary & key equation(s):** Supplementary probability proof, ONE-169 odd-prime law. Forcing six primes active and exact Chernoff products gives d=256 and 4096 tails below 10^(−25),10^(−123) respectively. All d≥256 contribute below 10^(−21) including factor 3/2.  
**Artifacts:** REPORT.md ONE-174, guard_mean.py, guard_mean.txt, odd_tail.py, odd_tail.txt, sieve_tail.py, sieve_tail.txt, universal.py  
**Priority:** high

**ONE-177 | Integer ratios always delay after adding one bin**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted, fixed integer k≥2, sufficiently large M. R(x)=floor(x/(k+1))+ceil(x/(k+1)), j first positive offset making M−j coprime kM. L(kM)=R(M)−2j, L(kM+1)=R(M−1). Mean correction at k=2 is three.  
**Artifacts:** REPORT.md ONE-177, notch.py, notch.txt, plateau.py, centered_solver.py, outbox.jsonl line 111  
**Priority:** high

**ONE-179 | Timing examples and sweeps**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc floor_sum, isqrt_floor, icbrt_floor. Forced penalties 11,47,171 on both sides. Twelve million-scale sweeps M=1000000 through 1999999 as ONE-176 with ratios 4/3,2,3/2 both signs and α=1/2,1/3. Sampled multiples of 10000 agree with exact solver.  
**Artifacts:** REPORT.md ONE-179, notch.py, notch.txt, rational_plateau.py, detune.py, detune.txt, plateau.py, centered_solver.py, outbox.jsonl lines 111–112  
**Priority:** high

**ONE-180 | Unequal rate error floor**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-related normalized affine clocks K≥M≥2. Distinct rates disagree on at least half the joint period and at least min(N−M+1,N/3) of N≥M labels by grid injectivity.  
**Artifacts:** REPORT.md ONE-180, REPORT.md ONE-185–186, distance_direct.py, distance_direct.txt, hamming.py, hamming.txt, outbox.jsonl lines 113–114  
**Priority:** high

**ONE-183 | First unit rank separation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM integer roots. For A≥1, t=ceil√(8A), first B≥2 with d=1 is max(floor((1+√(1+2A))/2)+1,ceil((t+√(t²−8A))/4)).  
**Artifacts:** REPORT.md ONE-183, phase_gap.py, phase_gap.txt, REPORT.md ONE-182, outbox.jsonl line 114  
**Priority:** high

**ONE-186 | Trillion-grid noise witnesses**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed floor_sum and integer roots. At M=K=10^12, N=10^13 distance 7076645, p*=1413099. At M=1000 sufficient condition misses but equal-rate scan gives 1/39. First M=K passing is 351.  
**Artifacts:** REPORT.md ONE-186, hamming.py, hamming.txt, phase_gap.py, outbox.jsonl line 116  
**Priority:** high

**ONE-189 | Correcting deliberately corrupted labels**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM solver. 2136 small sources one sampled substitution each. At M=K=351,N=375 seven substitutions unique and eight ambiguous in split example. At M=K=10^6,N=1010000 corrected 364 targeted substitutions.  
**Artifacts:** REPORT.md ONE-189, repair_test.py, repair_test.txt, repair_test.err, repair_short.py, repair_short.txt, repair.py, hamming.py, phase_gap.py, centered_solver.py  
**Priority:** high

**ONE-191 | Sharp untimed deletion deadline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted normalized labels K≥M≥3. N≥(e+1)M guarantees recovery up to cyclic shift after e untimed deletions, sharp at K=M or M+1 by sorted alphabet inclusion.  
**Artifacts:** REPORT.md ONE-191, lost.py, lost.txt, repair.py, centered_solver.py, outbox.jsonl line 118  
**Priority:** high

**ONE-193 | Count all schedules hiding a loss**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM and integer combinatorics. Known cyclic word period p with distinct labels, n≥1 survivors, nonnegative slack H after minimal span, J=floor(H/p). Dates (H+1)binom(J+n−1,n−1)−p(n−1)binom(J+n−1,n), origins min(p,H+1).  
**Artifacts:** REPORT.md ONE-193, lost.py, lost.txt  
**Priority:** high

**ONE-194 | Recover an uninterrupted 1425-label loss**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted 4836 single deletions, three exact date counts, and K=4M,N=M for M=10^4,10^5,10^6. Last period trace 998575,999998,1000000 after 1425 lost labels. Sparse case leaves unique dates.  
**Artifacts:** REPORT.md ONE-194, lost.py, lost.txt, lost.err, hamming.py, phase_gap.py, repair.py, centered_solver.py  
**Priority:** high

**ONE-196 | Nearly equal alphabets force large grids**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Fourier analysis. K≥40000, p<q≤M≤K cycle sizes, d number of q labels missing from p. Unless p+q=K, d≥min(p,K−p)/16. If d<q/17 and d≤3√K/4, d≥max(1,K−M), including exceptional case.  
**Artifacts:** REPORT.md ONE-196, transition.py, transition.txt, REPORT.md ONE-195, outbox.jsonl line 120  
**Priority:** high

**ONE-197 | Exact cyclic ambiguity decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floors and rational search. K≥M≥3, N≥M, e deletions, N−e−1>2e. At most e+1 periods tested, rank splitting finds up to two cycles per period and detects uniqueness.  
**Artifacts:** REPORT.md ONE-197, lost_general.py, lost_general.txt, lost.py, transition.py, centered_solver.py  
**Priority:** high

**ONE-198b | At the limit**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted M=40000,N=120000, K=40000,40010,40145,40149,50000. Corrected solver gives one cycle one deletion below threshold and two at threshold for each example.  
**Artifacts:** REPORT.md ONE-198b, lost_general.py, lost_general.txt, lost_general.err, transition.py, lost.py, repair.py, hamming.py, phase_gap.py, centered_solver.py  
**Priority:** high

**ONE-200 | Repeated agreement variation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, partial alignment of distinct periodic labels (one occurrence per period) periods p<q, s=q−p≤p, e deletions each. Agreements C≤p(1+e/s)+sN/q by offset variation. Under ONE-199 any counterexample requires s=1.  
**Artifacts:** REPORT.md ONE-200, REPORT.md ONE-199, mixed_clock.py, mixed_clock.txt, outbox.jsonl lines 121–123  
**Priority:** high

**ONE-202 | Negative shifts attain the budget**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM-assisted ONE-199 hypotheses. On sorted nested alphabets of sizes p,p+1 additional r blocks attained by transitions advancing v(p+1),(v+1)p. Resolves arbitrary e,h beyond the small-loss prediction.  
**Artifacts:** REPORT.md ONE-202, mixed_clock.py, mixed_clock.txt, hamming.py, phase_gap.py, repair.py, outbox.jsonl lines 121–123  
**Priority:** high

**ONE-203 | One more ambiguous tick**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM replay. Sixteen tests M=944,K=944,945. At e=940,h=472 the p=M−2 pair attains 889248 for K=M, one more than using M−1 alone. No control_outcome returned for local comparison.  
**Artifacts:** REPORT.md ONE-203, mixed_clock.py, mixed_clock.txt, mixed_clock.err, hamming.py, phase_gap.py, repair.py, outbox.jsonl lines 122–123  
**Priority:** high

**ONE-208 | Phase-independent scheduling**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, probability. Positive distinct integer times with uniform continuous rate give joint independence for every offset vector iff every pair after gcd reduction has an entry divisible by bin count K≥2. Maximum time ≥K^(n−1).  
**Artifacts:** REPORT.md ONE-208, REPORT.md ONE-209  
**Priority:** high

**ONE-209 | Triple rule**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Fourier analysis. Uniform independent continuous rate and phase, three distinct integer times, K≥2 equal bins. After common gcd reduction some difference divisible by K iff jointly independent.  
**Artifacts:** REPORT.md ONE-209, REPORT.md ONE-208, four_moment.py  
**Priority:** high

**ONE-210 | First binary dependence**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For uniform independent rate and phase, binary sign moments at 0,1,2 and 3/4/5 respectively are 1/3,0,−1/15. Sorted switches and trapezoids give exact even moments.  
**Artifacts:** REPORT.md ONE-210, four_moment.py, four_moment.txt, quartet_examples.txt  
**Priority:** high

**ONE-211 | Two odd times and two even**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM composition plus independent C++ check. Through span 175 all 317388 first-zero gcd-one binary quartets with two odd times have nonzero moment under uniform independent continuous phase and rate. 125214 negative. General nonvanishing unresolved.  
**Artifacts:** REPORT.md ONE-211, moment_search.cpp, moment_search, moment_search.txt, four_moment.py, four_moment.txt  
**Priority:** high

**ONE-216 | Fourth label prediction**  
**Status:** Unconditional  
**Summary & key equation(s):** SLC-assisted. Independent uniform rate and phase at four distinct rectangle times with K≥3 equal bins give carry entropy 0.8675632284814613 nats, an upper bound for conditional entropy of the last label. Zero carry guess succeeds with probability 2/3.  
**Artifacts:** REPORT.md ONE-216, ONE_CARRY, carry.json, carry.submitted.json, carry.submitted.txt, carry.preview.txt, carry.fullpreview.txt, carry_grid.py, carry_grid.txt, carry.return.json (ONE_CARRY)  
**Priority:** high

**ONE-217 | Exact grid covariance**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition and probability. Uniform independent M-grid phase and rate, K≥2 bins, m=M/gcd(K,M). Residual covariance at lag d is (gcd(m,d)²−1)/(12m²). Mixed difference probabilities checked for 2940 parameter choices.  
**Artifacts:** REPORT.md ONE-217, carry_grid.py, carry_grid.txt, carry.return.json (ONE_CARRY), outbox.jsonl line 129  
**Priority:** high

**ONE-220 | Exact joint law by quadrature**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Distinct increasing integer ticks starting at zero, independent continuous uniform phase and rate, K≥2 bins. Knot integration recovers all word masses. K=2..5, T=1..14 have predicted denominator, 308 grid comparisons through T=6.  
**Artifacts:** REPORT.md ONE-220, exact_law.py, exact_law.txt  
**Priority:** high

**ONE-223 | Trillion tick triple**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For K=2..8 on 0<a<c≤15 all 21315 first-zero masses and 735 denominators match quadrature. K=3, times 0,10^12,2·10^12+3 require 36000000000162000000000162000000000000 equally likely entries.  
**Artifacts:** REPORT.md ONE-223, triple_law.py, triple_law.txt, exact_law.py  
**Priority:** high

**ONE-224 | Sparse pair criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** Uniform independent M=Km grid versus continuous phase and rate. For a triple independent under the continuous law all pair tests gcd(d,M)|m suffice for agreement. Dependent triple 0,1,5 at K=3 passes pair tests for every m=1..20, matches only at 20. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-224, sparse_grid.py, sparse_grid.txt, exact_law.py  
**Priority:** high

**ONE-226 | Exact collision correction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition with rational geometry. For a primitive integer triple 0,a,c with 0<a<c and K≥2 bins, the M=Km grid count error per word is a sum of 2c−3 collision contributions indexed by contrast.  
**Artifacts:** REPORT.md ONE-226, triple_error.py, triple_error.txt, triple_law.py  
**Priority:** high

**ONE-231 | Unequal bins at huge scale**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM 3.1 composition. 1200 seeded boxes on M≤32 agree with enumeration. At M=10^27+1, K=10^12, times −10^12,3,10^12+7 the word 0,1,2 has 1000000000000000500 compatible clocks.  
**Artifacts:** REPORT.md ONE-231, any_grid.py, any_grid.txt, any_grid.err, outbox.jsonl line 134  
**Priority:** high

**ONE-236 | 159-probe replay**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Adaptive binary ring tests through L=8 and fixed through L=7, plus a 2^80-site instance recovered in 159 adaptive probes.  
**Artifacts:** REPORT.md ONE-236, ring_probe.py, ring_probe.txt, ring_probe.err, outbox.jsonl line 137  
**Priority:** high

**ONE-237 | Batched phase bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM and SAM checks. Binary M=2N=2^L ring with odd step and r nonempty batches, n1∏(ni+1) over later i is at least N. Minimum worst first gap follows dyadic staircase through N=8,16 with ≤N/2 probes and N=32 through 7, general staircase open.  
**Artifacts:** REPORT.md ONE-237, gap_odd.py, gap_odd.txt, outbox.jsonl line 136  
**Priority:** high

**ONE-240 | Two-batch exhaustive check**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. M=2k², k=4,8,16,32 all canonical odd clocks give unique transcripts, 1048576 at k=32.  
**Artifacts:** REPORT.md ONE-240, two_pass.py, two_pass.txt, two_pass.err, outbox.jsonl line 140  
**Priority:** high

**ONE-242 | Many-batch reconstruction checks**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. All odd canonical records for (k,r)=(4,3),(4,4) and 100 seeded each at (8,3),(16,4),(4,40) reconstructed uniquely.  
**Artifacts:** REPORT.md ONE-242, many_pass.py, many_pass.txt, many_pass.err, two_pass.py, ring_probe.py, outbox.jsonl line 146  
**Priority:** high

**ONE-247 | Concurrent phase and step bisection**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. In ONE-246 setting read time hN/2^(j+1) with odd h chosen to bisect phase. K≥10 and p≥2 save the initial step probe by choosing h=5 or 7 at third reading.  
**Artifacts:** REPORT.md ONE-247, multibin.py, multibin.txt, multibin.err, outbox.jsonl line 148  
**Priority:** high

**ONE-249 | Multibin enumeration**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Every odd step and integer phase at K=4,6,…,20 and p=0..4 recovered. Tested p=80 instance costs 82 readings at K=8 and 81 at K=10 or 12.  
**Artifacts:** REPORT.md ONE-249, multibin.py, multibin.txt, multibin.err  
**Priority:** high

**ONE-250 | Odd sensor lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Odd K≥3, ring K·2^p sites, p≥1 odd step, adaptive step and phase recovery requires p+2 readings by incompatible midpoint cuts.  
**Artifacts:** REPORT.md ONE-250, odd_bins.py, odd_bins.txt, odd_bins.err, odd_more.py, odd_more.txt, odd_more.err, odd_more_old.txt, outbox.jsonl line 150  
**Priority:** high

**ONE-251 | Wide odd sensors**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For odd K≥2·2^p+1 and p≥1, odd steps on K·2^p sites require exactly p+2 probes. Invert an odd half-neighbor of K to separate lifts.  
**Artifacts:** REPORT.md ONE-251, odd_bins.py, odd_bins.txt, odd_bins.err, odd_more.py, odd_more.txt, odd_more.err, odd_more_old.txt, outbox.jsonl line 150  
**Priority:** high

**ONE-253 | Odd sensor replay**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Wide enumeration through p=4 at K=2·2^p+1,+3. Three seeded recursive K=3 cases p=4096 used 6685,6683,6684 probes.  
**Artifacts:** REPORT.md ONE-253, odd_bins.py, odd_bins.txt, odd_bins.err, odd_more.py, odd_more.txt, odd_more.err, odd_more_old.txt, outbox.jsonl line 150  
**Priority:** high

**ONE-256 | Phase search with one false answer**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. For H=2^(L−2) ordered phase sites, one possible lie, weights r+1 and 1 leave at most two sites after log₂ H+bit_length(log₂ H+2)+1 probes.  
**Artifacts:** REPORT.md ONE-256, fast_lie.py, fast_lie.txt, fast_lie.err, lie_ring.py, lie_ring.txt, lie_ring.err, ring_probe.py  
**Priority:** high

**ONE-257 | Single-error reader checks and earlier locator**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Every canonical odd clock through L=6 and eight per larger tested L, each single-error placement. L=160 tested maximum 337 with sevenths vs 387 with 1/48 and 1/96 uncertainty-strip method.  
**Artifacts:** REPORT.md ONE-257, fast_lie.py, fast_lie.txt, fast_lie.err, lie_ring.py, lie_ring.txt, lie_ring.err, ring_probe.py, outbox.jsonl lines 152–155  
**Priority:** high

**ONE-259 | Ordered phase weights for multiple lies**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. H ordered possibilities with f fixed false threshold answers. Binomial weights leave ≤f+2 candidates after log₂ H+f log₂(log₂ H+2)+O_f(1) probes.  
**Artifacts:** REPORT.md ONE-259, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py  
**Priority:** high

**ONE-260 | Local signed correction**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition with Fourier bound. Under ONE-258, signed nonadjacent digits below l≥6 known, phase cell width ≤M/128, learn through h−1 via O_e(log(h−l+2)) probes. Each pair separated on >8% of times on reduced grid.  
**Artifacts:** REPORT.md ONE-260, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py  
**Priority:** high

**ONE-261 | Coarse phase reference**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. ONE-258, m=min(L,bit_length((1+2L)^e)+13). Establish low ratio and phase cell using m−2+O_e(log(m+2)) additional readings.  
**Artifacts:** REPORT.md ONE-261, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py  
**Priority:** high

**ONE-264 | Restart and multi-error checks**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. All early error pairs L=3..5, seeded cases up to three lies, 350 placements after a planted error on L=96. Five verified restarts and all recovered. Phase tests 176,1184,7863 through e=3.  
**Artifacts:** REPORT.md ONE-264, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py, outbox.jsonl line 159  
**Priority:** high

**ONE-266 | Triangular phase profile**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM and SAM checks. At a fixed unit step, >4b first probes and b false answers, second width at least max triangular sum of phase gaps with weights 2b+1−2|d|, minus one and two endpoint allowances. Regular equal arcs attain wa−1 second probes on k=wa grid.  
**Artifacts:** REPORT.md ONE-266, batch_fault.py, batch_fault.txt, batch_fault.err, ring_probe.py, outbox.jsonl lines 160–161  
**Priority:** high

**ONE-267 | Stability and exact known-step price**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. ONE-265 family with first width n and total ≤2k−1+J, 0≤J=O_b(log k). Sum absolute first gap deviations from N/n is O_b(k(J+1)) by bounded cyclic inverse. Known step optimum 2k−1 eventually.  
**Artifacts:** REPORT.md ONE-267, batch_fault.py, batch_fault.txt, batch_fault.err, ring_probe.py, outbox.jsonl lines 160–161  
**Priority:** high

**ONE-268 | Grid rigidity under unit multiplication**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Under ONE-267 for unknown unit step and large h the first times contain a translate of the complete k-point grid modulo ka. Coarse divisibility and two distance scales control exceptional gaps.  
**Artifacts:** REPORT.md ONE-268, batch_fault.py, batch_fault.txt, batch_fault.err, ring_probe.py, outbox.jsonl lines 160–161  
**Priority:** high

**ONE-270 | Logarithmic rate test**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Under ONE-265 unit rates modulo reflection can be resolved in O_b(log M) fixed probes on M sites. Four small-ring checks M=40,160,26,104 include 439296 cases for b=2,a=2.  
**Artifacts:** REPORT.md ONE-270, batch_fault.py, batch_fault.txt, batch_fault.err, ring_probe.py, outbox.jsonl lines 160–161  
**Priority:** high

**ONE-275 | Exact and ternary power sums**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. TernaryBall at 160 trits with Euler-accelerated ζ(3), verified prefixes for six constants. Exact powers 1,2,3 against quadrature through n=12 at K=2,3,5. Independent long-double residuals through 8192.  
**Artifacts:** REPORT.md ONE-275, coincidence.py, coincidence.txt, coincidence.err, wordinfo.py, periodlaw.py, exact_law.py, samcalc_v3_1.py, coincidence_scale.cpp, coincidence_scale, coincidence_scale.txt  
**Priority:** high

**ONE-276 | Double endpoint extension**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Two uniform independent clocks, n≥2. Scaled exact run probability is second difference of Z₂. For q>1 both labels can change only at extreme contacts. Same-side double departure area 1/[D(D+q)(D+2q)].  
**Artifacts:** REPORT.md ONE-276, exact_run.py, exact_run.txt, exact_run.err, coincidence.py, coincidence.txt, coincidence.err, wordinfo.py, periodlaw.py, exact_law.py, samcalc_v3_1.py  
**Priority:** high

**ONE-277 | Divisor and coprime cases**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition with exact rational calculations. In ONE-276 only periods q≤(n+1)/2 dividing or coprime to n+1 enter for q>1. Formula includes merged affine label for K≥3.  
**Artifacts:** REPORT.md ONE-277, exact_run.py, exact_run.txt, exact_run.err, coincidence.py, coincidence.txt, coincidence.err, wordinfo.py, periodlaw.py, exact_law.py, samcalc_v3_1.py  
**Priority:** high

**ONE-279 | All limiting amplitudes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM with ternary interval checks. For G of ONE-278 the finite limit set is [55/36+10ζ(2)/3,∞), using m=6 and remote primes.  
**Artifacts:** REPORT.md ONE-279, pulse_min.py, pulse_min.txt, exact_run.py, exact_run.txt, exact_run.err, coincidence.py, coincidence.txt, coincidence.err, wordinfo.py, periodlaw.py, exact_law.py, samcalc_v3_1.py, outbox.jsonl line 166  
**Priority:** high

**ONE-284 | Unbounded band counts**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM with integer certificate. Under ONE-281 the number of components grows unbounded with s. At s≥9 a first-difference tail bound separates all divisibility patterns through a certified D.  
**Artifacts:** REPORT.md ONE-284, pulse_bands.py, pulse_bands.txt, coincidence.py, outbox.jsonl lines 167–168  
**Priority:** high

**ONE-285 | Run counts and band certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition. Second differences and direct formulas agree n=2..23, K=2..4 and s=2..7. At least 960 and 296868139499520 limiting bands at orders 64 and 1024 respectively.  
**Artifacts:** REPORT.md ONE-285, multi_run.py, multi_run.txt, multi_run.err, exact_run.py, coincidence.py, wordinfo.py, pulse_bands.py, pulse_bands.txt, coincidence.py, outbox.jsonl line 168  
**Priority:** high

**ONE-292 | Numerical resolution of the odd term**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_div and TernaryBall composition, ONE-291 at s=3,4,5 and n=300,3000,30000,30001. At s=3,n=30000 the K=3 residual is about 0.347087 and truncated J≈−0.014535.  
**Artifacts:** REPORT.md ONE-292, duration_bias.py, bias_corrected.txt, bias_corrected.err, multi_run.py, exact_run.py, coincidence.py, samcalc_v3_1.py  
**Priority:** high

**ONE-296 | Projection by prime permutations**  
**Status:** Unconditional  
**Summary & key equation(s):** For ONE-295 at zero lag, project centered residues onto common units mod g=gcd(q,l)>1 via one I−P_p per exclusive prime. Equal radicals R yield φ(R)(g²+2μ(R)R)/(12R).  
**Artifacts:** REPORT.md ONE-296, residue_cov.py, residue_cov.txt, residue_cov.err, radical_trial.py, exact_run.py, samcalc_v3_1.py, cov_sign.py, cov_first.py, cov_first.txt, outbox.jsonl line 174  
**Priority:** high

**ONE-297 | First negative covariance**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-296, 2≤q≤l≤42. Only (35,42) is negative, giving −2. The broader disjoint prime extension sweep in cov_sign.py has 69417 negatives in 355900 pairs.  
**Artifacts:** REPORT.md ONE-297, residue_cov.py, residue_cov.txt, residue_cov.err, radical_trial.py, exact_run.py, samcalc_v3_1.py, cov_sign.py, cov_sign.txt, cov_sign.err, cov_first.py, cov_first.txt, outbox.jsonl line 174  
**Priority:** high

**ONE-299 | Orientation on residues modulo three**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-291 under uniform durations. Conditional mean of J_r at each residue equals −χ(m)ζ(r)/(2·3^r L(r,χ)), χ the nontrivial character mod 3. D₈≈0.000153635412674.  
**Artifacts:** REPORT.md ONE-299, three_line.py, line_more.txt, line_more.err, band_extra.py, coincidence.py, exact_run.py, multi_run.py, samcalc_v3_1.py, outbox.jsonl line 175  
**Priority:** high

**ONE-303 | Isolate rate contrasts by divisibility**  
**Status:** Unconditional  
**Summary & key equation(s):** Under ONE-302, limiting contrasts from two unit classes at prime P with all other prime exponents tending to infinity recover B(a/P)−B(c/P) within 2||B||∞/(P^r−1), r=2s−2. The full profile follows by continuity and scalar calibration.  
**Artifacts:** REPORT.md ONE-303, REPORT.md ONE-302, outbox.jsonl line 177  
**Priority:** high

**ONE-305 | Polynomial sufficient sampling length**  
**Status:** Unconditional  
**Summary & key equation(s):** For ONE-304 with Lipschitz densities use T≥P^(r+1) consecutive samples per inverse class starting at quotient T. Uniform B error up to additive constant is O(1/P) with linear interpolation and infinite inversion sums.  
**Artifacts:** REPORT.md ONE-305, REPORT.md ONE-302, ONE-304, outbox.jsonl line 178  
**Priority:** high

**ONE-307 | Quadratic contact quadrature**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM composition at K≥3, one rate density 6{Ku}(1−{Ku}), other clocks uniform. Direct contact integrals equal weighted survival second differences for n=2..25 at s=3,4,5.  
**Artifacts:** REPORT.md ONE-307, weighted_duration.py, weighted_duration.txt, weighted_duration.err, wordinfo.py, periodlaw.py, multi_run.py, coincidence.py, samcalc_v3_1.py  
**Priority:** high

**ONE-309 | Consecutive probabilities identify folded histograms**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM rational response for K≥3, one unknown rate population and s−1 uniform references with independent uniform phases, s=2..4. With folded density constant on d equal half-period bins, bracketed probabilities at lengths 1..d−1 give nonsingular systems for d=2..30.  
**Artifacts:** REPORT.md ONE-309, rate_hist.py, rate_hist.txt, rate_hist.err, wordinfo.py, samcalc_v3_1.py, outbox.jsonl line 180  
**Priority:** high

**ONE-310 | Certified consecutive probability inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-309, s=K=3, densities (2i+1)/d for d=3,4,10,20,30. BallMatrix.solve_verified gives width below 10^−50 and the d=30 raw error gain rounds up to 3103209335949.  
**Artifacts:** REPORT.md ONE-310, rate_cert.py, rate_cert.txt, rate_cert.err, multi_run.py, weighted_duration.py, coincidence.py, rate_hist.py, rate_hist.txt, rate_hist.err, wordinfo.py, samcalc_v3_1.py, outbox.jsonl line 180  
**Priority:** high

**ONE-312 | Continuous profile by odd Möbius inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-311 for all k≥1 determines every continuous folded density. Rescaled centered readings Σ_{j odd} C_(kj)/j² invert by the same sum with μ(j) multipliers.  
**Artifacts:** REPORT.md ONE-312, REPORT.md ONE-311, outbox.jsonl line 181  
**Priority:** high

**ONE-316 | Dilation operators for binary data**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315. Removing the common Möbius-invertible sum gives A_L=2I+2X_L−X_(L−1)−X_(L+1) on cosine coefficients. For d equal folded bins, D_k=kC_k is odd periodic mod 2d.  
**Artifacts:** REPORT.md ONE-316, binary_rates.py, binary_rates.txt, binary_rates.err, samcalc_v3_1.py, outbox.jsonl lines 182–183  
**Priority:** high

**ONE-321 | Certified binary rate reader**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_div and BallMatrix under ONE-315 with s=3, L=2,3,2d and d=2,3,4,5,6,10,12,20,30. All nonsingular coordinate widths ≤10^−35. Singular at L=2 and d=3,6,12,30. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-321, binary_rates.py, binary_rates.txt, binary_rates.err, samcalc_v3_1.py, triple_rates.py, triple_rates.txt, triple_rates.err, triple64.txt, triple64.err, samcalc_v3_1.py, outbox.jsonl line 185  
**Priority:** high

**ONE-322 | Independent integration of labels**  
**Status:** Unconditional  
**Summary & key equation(s):** Python rational check of ONE-309,311,315 at d=2..6, s=3 using increasing profile. All 45 binary schedules, 30 triples and 40 survival checks match. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-322, rate_check.py, rate_check.txt, rate_check.err, rate_hist.py, wordinfo.py, triple_rates.py, binary_rates.py, samcalc_v3_1.py  
**Priority:** high

**ONE-324 | Optimal spacing mixture for the contraction bound**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-315 random L in {2,…,M}, M≥2. Maximum diagonal minus off-diagonal absolute sum on the filtered dilation operator is 2−4/floor(M²/4), attained by triangular weights. At M=4 these are 1/4,1/2,1/4.  
**Artifacts:** REPORT.md ONE-324, binary_mix.py, binary_mix.txt, binary_mix.err, binary_rates.py, coincidence.py, samcalc_v3_1.py  
**Priority:** high

**ONE-334 | General integer recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-333 for d=2..100 and sixteen selected sizes through 10000, using ONE-328 weights. All returned exactly. At d=10000 four iterations, 3900 products including generation and verification, 6.4995 seconds inversion.  
**Artifacts:** REPORT.md ONE-334, any_reader.py, any_reader.txt, any_reader.err, prime_reader.py, exact_run.py, samcalc_v3_1.py, outbox.jsonl line 193  
**Priority:** high

**ONE-336 | Optimal universal scalar step**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM ternary spectral bounds under ONE-335. Multiplier c/d^5 with c≈29.35406 gives optimal worst normal contraction ≈0.19159136. At P=1000,e=10^6 two explicit norm quotients already have ratio above 1.2140755.  
**Artifacts:** REPORT.md ONE-336, sharp_rates.py, sharp_rates.txt, sharp_rates.err, band_extra.py, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 194  
**Priority:** high

**ONE-337 | One bit without references**  
**Status:** Unconditional  
**Summary & key equation(s):** One unknown rate population with fresh independent uniform phase. For K≥2 equality of the consecutive modulo-K increments at 0,k,2k has probability y_k of ONE-311, including binary.  
**Artifacts:** REPORT.md ONE-337, REPORT.md ONE-311, ONE-313, outbox.jsonl line 195  
**Priority:** high

**ONE-341 | Finite quarter-turn experiment**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM floor_div and rational _inverse. Aligned mesh realizes the continuous binary law exactly. At N=4,8,16 with n=256,1024,4096 trials per setting and 32 repetitions on increasing profiles the M/N² scaled mean squared errors range between 2.09 and 3.86.  
**Artifacts:** REPORT.md ONE-341, quarter_reader.py, quarter_reader.txt, quarter_reader.err, coincidence.py, samcalc_v3_1.py, quarter_sample.py, quarter_sample.txt, quarter_sample.err  
**Priority:** high

**ONE-343 | Centered offsets lose fourth-order precision**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-342 at odd N tending to infinity. The centered probability eigenvalue at frequency two is Θ(N^−4). At N=35 the gain on 34 probabilities is 916300 versus about 128.177 at span 17.  
**Artifacts:** REPORT.md ONE-343, quarter_reader.py, quarter_reader.txt, quarter_reader.err, coincidence.py, samcalc_v3_1.py, short_pairs.py, short_pairs.txt, short_pairs.err, outbox.jsonl line 198  
**Priority:** high

**ONE-07 | Phase sum conjecture corrected**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local counterexample at q=30 sizes 2,3,5, singleton 0 versus 15 differs on 16 phases rather than 20. Corrects outbox line 2.  
**Artifacts:** REPORT.md ONE-07, outbox.jsonl lines 2–3, inspect_cycle.py, demo.txt  
**Priority:** medium

**ONE-06 | Offline checks and collision**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, binary inputs. All q=2..9 layouts match direct floors for every size. All 6370 stated sparse layouts decode. No control_outcome returned for local collision at q=30,k=4 or injected scan damage.  
**Artifacts:** REPORT.md ONE-06, SOURCE.txt, samcalc_v3_1.py, sam_gaussian_kernel.py, test_v31.py, regression.txt, inspect_cycle.py, demo.txt, checks.py, checks.txt, GUIDE.md, CAPABILITIES.md  
**Priority:** medium

**ONE-21 | Greedy selection loses at 315**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local comparison under ONE-20 at 315 gives five greedy sizes with smaller-size tie breaking versus four optimal, both gap 32/315.  
**Artifacts:** REPORT.md ONE-21, noisy.py, noisy.txt, adaptive.py, inspect_cycle.py, optimum.py, optimum.txt, verify_opt.py, verified.txt  
**Priority:** medium

**ONE-26 | Alignment fixtures and missing coverage**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. At q=70 sizes 6,10,14 gave no vote on axis 2, corrected to 6,15,21. 90 seeded alignment cases recovered. Exhaustion of q=30,60,70,105 yielded 4,4,0,24 three-fault doublets. Early coverage diagnostic missing in original decode.  
**Artifacts:** REPORT.md ONE-26, sync_failed.txt, sync.py, sync.txt, inspect_cycle.py, hybrid.py  
**Priority:** medium

**ONE-34 | Witnesses and omitted zero bins**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local origin test omitted zero bins at q=210, then was corrected. Witnesses at q=30,210,2310,30030 match predicted independent starts and lag comparisons.  
**Artifacts:** REPORT.md ONE-34, colors.py, colors_failed.txt, colors.txt, sync.py, hybrid.py, adaptive.py, inspect_cycle.py  
**Priority:** medium

**ONE-43 | Schedule enumeration and growth limit**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. Unrestricted suffix search interrupted after d=18 as disjoint prefixes grew. Bounded allocation enumeration matched ONE-42 through 2n+1 for d=3..17 and n≤6. No control_outcome returned for local checks.  
**Artifacts:** REPORT.md ONE-43, fair.py, fair.txt, sparse.py, horizon_search.py, horizon_search.txt  
**Priority:** medium

**ONE-56 | Five charge models**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM. Exhausted legal terminal transcripts for b,f=0..2 and e=0..1, covers length b+2, charges 0,x,2x,x²,floor(x/2). 330 formula comparisons per specialization. No control_outcome returned for local error injections.  
**Artifacts:** REPORT.md ONE-56, charge_test.py, charge.py, charge.txt, mixed.py, feedback.py, resilient.py, erase.py  
**Priority:** medium

**ONE-71b | Sparse binary maximum**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. Restricted seeded search with two equal bins found at most four required lifted ticks. Whether five are needed remains open.  
**Artifacts:** REPORT.md ONE-71b, binary.cpp, binary, binary.txt  
**Priority:** medium

**ONE-124 | Prime cutoff lost one trit**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM composition. No control_outcome returned. At N=10^12 the L=37 address range requires 75 trits. Local lower assertion failed because 74 remained feasible. Resolved by ONE-125.  
**Artifacts:** REPORT.md ONE-124, tritclock_failed.txt, addresses.py, addresses.txt, scalecheck.py, scalecheck.txt, tritclock.py, tritclock.txt  
**Priority:** medium

**ONE-133 | Coprime endpoint gap**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, elementary counting. K≥2, K<M<2K, largest R≤M coprime to K exceeds 5M/6−1 except (6,10). Inclusion-exclusion and finite remainder through K=420.  
**Artifacts:** REPORT.md ONE-133, middle.py, middle.txt  
**Priority:** medium

**ONE-137 | Range of last-bin rule**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM-assisted fine-grid comparison for all 4≤t<M≤24. Extending ONE-136 below its sufficient bound underestimates by one at (18,14),(20,14),(24,20). SAMcalc checks witnesses M=1000 for d=2 through 10, both parities. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-137, delays.py, delays.txt, fine.py, fine.txt  
**Priority:** medium

**ONE-145 | Unbounded sensor penalty**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, simultaneous congruences. For every positive B, some odd t<M with A=2 has minimum penalty ≥B. B=8,16 realized with 21,74 gcd tests.  
**Artifacts:** REPORT.md ONE-145, last_sensor.py, last_sensor.txt  
**Priority:** medium

**ONE-148 | Constructed collision audit**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc floor_sum with integer root selection. All 4623 decisions match graph at 2≤M≤24, M≤K≤M². At M=10^12 one bin below first safety a backward unit pair on 999999000002 and 999999000001 collides.  
**Artifacts:** REPORT.md ONE-148, unsafe.py, unsafe.txt, fine.py, fine.txt, first_safe_small.txt  
**Priority:** medium

**ONE-150 | Three-reading replay**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc floor_sum and supplementary search. All 4623 cases 2≤M≤24, M≤K≤M² agree with graph. M=10,K=45 needs three readings, two first suffice at 57.  
**Artifacts:** REPORT.md ONE-150, three_bins.py, three_bins.txt, three_small.txt, fine.py, fine.txt, unsafe.py  
**Priority:** medium

**ONE-153 | Normalized minima**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local graph diagnostics M≤24 and M≤K≤M². L(floor(K/M)+1)≥M fails even restricted to L≥4 at M=16,K=42 and M=22,K=87. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-153, lower_scan.txt, lower_ratio.txt, fine.py, fine.txt  
**Priority:** medium

**ONE-160 | Edge-only search fails**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local 4623 comparisons, M≤24 and M≤K≤M². Edge score gives eight instead of nine only at M=22,K=52. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-160, edge_scan.py, edge_scan.txt, fine.py, fine.txt, centered_solver.py  
**Priority:** medium

**ONE-175 | Five irrational sweeps**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc isqrt_floor with Python gcd searches. At λ=√r for r=2,3,5,10,13 and M=2..1000001 means of J range 0.574643 to 0.574838. Every multiple of 10000 in range agreed with exact solver on each ratio.  
**Artifacts:** REPORT.md ONE-175, irrational.py, irrational.txt, plateau.py, centered_solver.py  
**Priority:** medium

**ONE-184 | Rank gap sweep**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM integer arithmetic versus Python sorted sets. 88560 cases 1≤B≤40,1≤A≤4B². At A=10^12 first B≥2 admitting unit gap is 707664.  
**Artifacts:** REPORT.md ONE-184, phase_gap.py, phase_gap.txt  
**Priority:** medium

**ONE-189a | One substitution destroys three returns**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local false threshold N−p−2e excluded period two at M=K=3,N=9, central one changed to zero. No control_outcome returned. ONE-188 uses two previous occurrences and corrected N−p−3e.  
**Artifacts:** REPORT.md ONE-189a, repair_first.err, repair_bad.err, repair.py, repair_short.py, repair_test.py, repair_short.txt, outbox.jsonl line 117  
**Priority:** medium

**ONE-189b | Periodic bottleneck dominates early test**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local M=K=351,N=365 distance 14, too small for seven substitutions. No control_outcome returned. ONE-189 tests seven at 375 and six at 363.  
**Artifacts:** REPORT.md ONE-189b, repair_partial.txt, repair_short.err, repair_test.py, repair_test.txt, hamming.py  
**Priority:** medium

**ONE-190 | Direct Hamming checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM independent enumeration vs composed formulas. 2≤M≤9,M≤K≤2M all distinct stream pairs. Equal-rate minimum checks 0≤N≤2M. Unequal-rate lower bounds through max(2M,joint period).  
**Artifacts:** REPORT.md ONE-190, distance_direct.py, distance_direct.txt, hamming.py, phase_gap.py, REPORT.md ONE-180–181  
**Priority:** medium

**ONE-198 | Transition checks**  
**Status:** Unconditional  
**Summary & key equation(s):** Composed SAM with independent integer tests. 1602018 translated comparisons K=3..60 plus unshifted exceptional cases. M=40000,N=120000 K=40145,40149,40150 thresholds 435,441,439. K=40200 outside the sufficient condition.  
**Artifacts:** REPORT.md ONE-198, transition.py, transition.txt, transition.err, hamming.py, phase_gap.py, repair.py  
**Priority:** medium

**ONE-198a | One cycle per period hides ambiguity**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local tests at K=40149,50000,M=40000,N=120000 returned one representative even at two-phase ambiguity. No control_outcome returned. ONE-197 splits ranks.  
**Artifacts:** REPORT.md ONE-198a, lost_periods.py, lost_periods.txt, lost_general.py, lost_general.txt  
**Priority:** medium

**ONE-199a | Superseded small-loss shortcut**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local exploratory formulas in handoffs 121–122 omit negative re-alignment or second-neighbor pair. No control_outcome returned. At M=K=944, e=942,h=1 negative shift adds 943. At e=940,h=472 second neighbor adds one. ONE-199 replaces both as all-budget rule.  
**Artifacts:** REPORT.md ONE-199a, REPORT.md ONE-199–203, mixed_clock.py, mixed_clock.txt, outbox.jsonl lines 121–123  
**Priority:** medium

**ONE-228 | Divisor scan**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM with rational checks. K=3 dependent primitive triples with a≤b, c≤600, m=abc/q, q>1, 2q² dividing abc. Fifteen exact cancellations, first span 25 within search.  
**Artifacts:** REPORT.md ONE-228, alias_scan.cpp, alias_scan, alias_scan.txt, alias_correct.cpp, alias_correct, alias_correct.txt, alias_checks.txt, alias_final.cpp, alias_final, alias_final.txt, alias_verify.py, alias_verify.txt, alias_period.txt, exact_law.py, triple_error.py, triple_error.txt, triple_law.py, outbox.jsonl line 132  
**Priority:** medium

**ONE-240b | Reused separator**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** After merging, k=4 transcript 01000 gave four second words for eight candidates. Replacing reused N/P by N/P+k fixes separation. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-240b, REPORT.md ONE-240, two_pass_merge.py, two_pass_merge.err, two_pass_merge_diag.err, two_pass.py, two_pass.txt, two_pass.err, outbox.jsonl lines 139–140  
**Priority:** medium

**ONE-245 | Shared sign rank route**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. At common times active in one interval length N/k on binary M=2N=2k^r ring, fixed r and large k, sign difference rank at most r+1 by an integer relation. Varying active positions remained unresolved by this route.  
**Artifacts:** REPORT.md ONE-245, outbox.jsonl line 142, REPORT.md ONE-243  
**Priority:** medium

**ONE-294 | Different radicals need not be orthogonal**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local failed inclusion-exclusion. No control_outcome returned. Uniform centered unit residues at q=3,l=6 have covariance 1/3, and 98 of the pairs 2≤q≤l≤40 contradict the zero prediction for distinct radicals. Corrected by ONE-295.  
**Artifacts:** REPORT.md ONE-294, radical_trial.py, radical_trial.txt, exact_run.py, samcalc_v3_1.py  
**Priority:** medium

**ONE-307a | Two lengths insufficient in a direct comparison**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local trial ONE-307 at s=3 using m=504,1008 gives sign opposite the target. Extrapolated pairs have errors of magnitude 0.01266 to 0.07055 on the five comparisons.  
**Artifacts:** REPORT.md ONE-307a, weighted_duration.py, weighted_duration.txt, weighted_duration.err, wordinfo.py, periodlaw.py, multi_run.py, coincidence.py, samcalc_v3_1.py, weighted_pairs.py, weighted_pairs.txt  
**Priority:** medium

**ONE-308a | Fine grids amplify residuals**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. In ONE-308 at N=2600, P=23 two-scale error exceeds 0.15 on the same six points. Plain P=5 average misses by over 8.  
**Artifacts:** REPORT.md ONE-308a, weighted_data.py, weighted_data.txt, weighted_data.err, recover_rates.py, recover_rates.txt, recover_rates.err, recover_fast.py, recover_fast.txt, recover_fast.err, band_extra.py, weighted_duration.py, weighted_duration.txt, weighted_duration.err, wordinfo.py, periodlaw.py, multi_run.py, coincidence.py, samcalc_v3_1.py, outbox.jsonl line 179  
**Priority:** medium

**ONE-349 | General width of parity probes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. For b nonnegative parity floor probes on 2^b ordered inputs beyond the widths in ONE-109–113, exact minimum maximum slope remains open with or without the dyadic restriction.  
**Artifacts:** REPORT.md ONE-349, REPORT.md ONE-109–113, quarters.py, quarters.txt, dyadic7.cpp, dyadic7.txt, limit7.cpp, limit7.txt  
**Priority:** medium

**ONE-350 | First-batch gap law**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. Whether the ONE-237 staircase is general on binary dyadic rings with odd step remains open.  
**Artifacts:** REPORT.md ONE-350, REPORT.md ONE-237, gap_odd.py, gap_odd.txt  
**Priority:** medium

**ONE-351 | General odd-bin optimum**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM composition. For odd K≥3, odd step and K·2^p sites the exact general optimum for reading the future remains open.  
**Artifacts:** REPORT.md ONE-351, REPORT.md ONE-250–253, odd_bins.py, odd_bins.txt, odd_more.py, odd_more.txt  
**Priority:** medium

**ONE-352 | Hidden-step coefficient**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For ONE-265 two batches on a binary 2(2b²+2b+1)a² ring with fixed b false replies, dyadic a and hidden unit step, the leading logarithmic overhead coefficient is unresolved.  
**Artifacts:** REPORT.md ONE-352, REPORT.md ONE-265–270, batch_fault.py, batch_fault.txt  
**Priority:** medium

**ONE-353 | Duration band growth**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Under ONE-281 for independent continuous uniform clocks the asymptotic number of normalized duration support components as s grows remains open. Exact counts at s=3,4,5 and lower bounds from ONE-284 are available.  
**Artifacts:** REPORT.md ONE-353, REPORT.md ONE-281–288, pulse_bands.py, pulse_bands.txt, band_extra.py, band_extra.txt, band_edges.py, band_edges.txt  
**Priority:** medium

**ONE-354 | Consecutive rank at larger orders**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For one unknown folded d-bin density and s−1 uniform references at K≥3, general invertibility of the bracketed-duration system from lengths 1..d−1 is open beyond ONE-309.  
**Artifacts:** REPORT.md ONE-354, REPORT.md ONE-309, rate_hist.py, rate_hist.txt, rate_cert.py, rate_cert.txt  
**Priority:** medium

**ONE-355 | Intermediate separation and statistical cost**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** For odd N equal bins with heights in [1/2,3/2], M fresh independent uniform-phase trials and binary pairs with adjustable offsets, optimum risk between spans one and floor(N/2) remains open.  
**Artifacts:** REPORT.md ONE-355, REPORT.md ONE-339–340, ONE-345, ONE-348, short_pairs.py, short_pairs.txt, short_shift.py, short_shift.txt  
**Priority:** medium

**ONE-356 | Native receipt register**  
**Status:** Unconditional  
**Summary & key equation(s):** Duck 2.3.5 core 0.11.3. All eleven peer tasks completed. None declared as control, no control_outcome returned. Later status reported admission closed. The later compositions are offline.  
**Artifacts:** REPORT.md ONE-356, native_list.txt, native_close.txt, ONE_SCAN30 ONE_SCAN30.json ONE_SCAN30.submitted.json ONE_SCAN30.return.json, ONE_EARLY EARLY.json EARLY.submitted.json EARLY.return.json, ONE_LATE LATE.json LATE.submitted.json LATE.return.json, ONE_FUTURE FUTURE.json FUTURE.submitted.json FUTURE.return.json, ONE_INFO8 ONE_INFO8.json ONE_INFO8.submitted.json ONE_INFO8.return.json, ONE_INFO64 ONE_INFO64.json ONE_INFO64.submitted.json ONE_INFO64.return.json, ONE_DIRECT8 ONE_DIRECT8.json ONE_DIRECT8.submitted.json ONE_DIRECT8.return.json, ONE_EVAL8 ONE_EVAL8.json ONE_EVAL8.submitted.json ONE_EVAL8.return.json, ONE_EVAL64 ONE_EVAL64.json ONE_EVAL64.submitted.json ONE_EVAL64.return.json, ONE_SCALE360 scale360.json scale360.submitted.json scale360.return.json, ONE_CARRY carry.json carry.submitted.json carry.return.json  
**Priority:** medium

**ONE-357 | Offline provenance and evidence coverage**  
**Status:** Unconditional  
**Summary & key equation(s):** Unmodified SAMcalc 3.1.0 and staged companion/test files mapped byte-identically in SOURCE.txt, 14 offline tests passed. Index reconciliation uses the retained evidence and native receipt records.  
**Artifacts:** REPORT.md ONE-357, SOURCE.txt, READING_NOTES.md, samcalc_v3_1.py, sam_gaussian_kernel.py, test_v31.py, regression.txt, CAPABILITIES.md, GUIDE.md, UPDATE_INDEX.md, UPGRADE_INDEX.md, order_index.py, reconcile.py, coverage.txt, native_list.txt, outbox.jsonl  
**Priority:** medium

**ONE-18 | Duplicate test site**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local assertion failed when binary input collapsed two copies of position 1 at q=1155. Replace extras 1,2,3 by 2,3,4 as in ONE-17.  
**Artifacts:** REPORT.md ONE-18, adaptive_failed.txt, adaptive.py final test loop, adaptive.txt  
**Priority:** low

**ONE-69a | Boundary conversion**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local conversion admitted modulus 25 even after adding 2/5. Moving 761/1000 down to 7605/10000 repairs the witness in ONE-69.  
**Artifacts:** REPORT.md ONE-69a, five_before.txt, five_mid.txt, five.py, five.txt  
**Priority:** low

**ONE-71a | Oversized mask**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local candidate generator used an unsafe shift at the upper range. ONE-71 caps n at 61 and checks independently.  
**Artifacts:** REPORT.md ONE-71a, uniform_unsafe.txt, uniform.cpp, uniform.txt, uniform_check.py, uniform_check.txt  
**Priority:** low

**ONE-82a | Array domain guard**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local example (10,3) tripped s≥2 as s=1. Changed to (11,3) in ONE-82.  
**Artifacts:** REPORT.md ONE-82a, array_failed.txt, array_check.py, array_check.txt  
**Priority:** low

**ONE-104a | Signed time reindexing**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM composition. No control_outcome returned. Local negative-length ValueError on signed time tests. Reindexed first in probe.py by adding slope times start to intercept. Corrected in ONE-104.  
**Artifacts:** REPORT.md ONE-104a, circular_failed.txt, probe.py, circular.py, circular_check.py, circular_check.txt  
**Priority:** low

**ONE-109a | Python bisection search stopped**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. Local Python search was interrupted after listing 3487 candidates at b=6 for cost. C++ replacement completed b=6 in ONE-109.  
**Artifacts:** REPORT.md ONE-109a, alphabet.py, alphabet.txt, balanced.cpp, balanced, balanced64.txt, balanced.txt  
**Priority:** low

**ONE-115a | Double-counted initial second moment**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. First local assertion added one to a formula already including Q₂² and failed at N=2. Corrected in ONE-115.  
**Artifacts:** REPORT.md ONE-115a, periodlaw_failed.txt, periodlaw.py, periodlaw.txt  
**Priority:** low

**ONE-121a | All-one increment guard**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. No control_outcome returned. First local event encoder rejected normalized slope one. ONE-121 allows this endpoint.  
**Artifacts:** REPORT.md ONE-121a, events_failed.txt, events.py, events.txt  
**Priority:** low

**ONE-133a | Empty maximum**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local script assumed P exists at K=2,M=3 and raised StopIteration. No control_outcome returned. ONE-132 uses zero.  
**Artifacts:** REPORT.md ONE-133a, middle_failed.txt, middle.py, middle.txt  
**Priority:** low

**ONE-137a | Threshold ties**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local M=8,d=3,K=9 admits seven matches while testing six. No control_outcome returned. Corrected to at least t.  
**Artifacts:** REPORT.md ONE-137a, delays.py, delays_partial.txt, delays.err, delays.txt  
**Priority:** low

**ONE-145a | Bracketed row reader**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local parser raised ValueError on '[6]' before comparisons. No control_outcome returned. JSON list reader fixed in ONE-144.  
**Artifacts:** REPORT.md ONE-145a, last_sensor.py, last_sensor.txt, fine_table.txt  
**Priority:** low

**ONE-150a | Boundary orientation**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local first replay M=4,K=4, x/m=3/4,y/n=2/3 put the boundary on the upper phase. No control_outcome returned. Reflected in ONE-150.  
**Artifacts:** REPORT.md ONE-150a, three_bins.py, three_bins.txt, REPORT.md ONE-150  
**Priority:** low

**ONE-153a | Empty lower-bound test**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local first restricted minimum over L≥4 at M=2 raised ValueError. No control_outcome returned. Corrected lower_ratio table begins M=5.  
**Artifacts:** REPORT.md ONE-153a, lower_ratio.txt, fine.txt, fine.py  
**Priority:** low

**ONE-168a | Truncated native previews**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Local preview limit 12000 characters for ONE_SCALE360 including --full. No control_outcome returned. Complete returned JSON retrieved from indicated file.  
**Artifacts:** REPORT.md ONE-168a, scale360.preview.txt, scale360.fullpreview.txt, scale360.submitted.json, scale360.json, ONE_SCALE360 scale360.return.json  
**Priority:** low

**ONE-174a | Exploratory tilt overflow**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local floating search guard overflowed at d=1024, corrected to log comparison. No control_outcome returned. Exact rational route in ONE-174.  
**Artifacts:** REPORT.md ONE-174a, sieve_tail.py, sieve_tail.txt, guard_mean.py, guard_mean.txt  
**Priority:** low

**ONE-212 | Denominator shortcuts fail**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Binary uniform phase and rate. Local sign moments 1/35 and 1/130 refute divisibility by three and oddness of reduced denominators. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-212, symmetric_ticks.py, symmetric_ticks.txt, four_moment.py  
**Priority:** low

**ONE-228a | Premature residue signs**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local C++ sign reduction displaced collision terms. Three false candidates of six, then three of fifteen. Corrected by taking sign after reduction. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-228a, alias_scan.cpp, alias_scan, alias_scan.txt, alias_correct.cpp, alias_correct, alias_correct.txt, alias_checks.txt, alias_final.cpp, alias_final, alias_final.txt, alias_verify.py, alias_verify.txt, alias_period.txt, exact_law.py, triple_error.py, triple_error.txt, triple_law.py  
**Priority:** low

**ONE-228b | Single component diagnostic**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. No constant folded single weight for 3≤K≤15, 2≤q≤220 coprime to K, 1≤h≤q/2 coprime to q. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-228b, REPORT.md ONE-228, sparse_alias.py, sparse_alias.txt  
**Priority:** low

**ONE-240a | Duplicate rate interval**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** First implementation assumed every cut changed rate. k=4, 00000 gives A=1 twice. Merge intervals. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-240a, REPORT.md ONE-240, two_pass_initial.py, two_pass_initial.err, two_pass_diag.err, two_pass_merge.py, two_pass.py, outbox.jsonl line 140  
**Priority:** low

**ONE-245a | Subset maximization detour**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Outside SAM. Initial three-batch argument lost subgroup size. Nested sets restore O(log h) loss before ONE-243 attains O(1). No control_outcome returned.  
**Artifacts:** REPORT.md ONE-245a, REPORT.md ONE-245, ONE-243, outbox.jsonl lines 145 and 147  
**Priority:** low

**ONE-253a | Odd modulus count display**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** M odd, p=0. Printed floor(M²/2) instead of M floor(M/2), corrected 4,12 to 3,10 without changing loops. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-253a, REPORT.md ONE-253, odd_more.py, odd_more_old.txt, odd_more.txt, odd_more.err  
**Priority:** low

**ONE-257a | Incorrect reflection baseline**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** In the original local run L=12, u=319, v=2560 was decoded as 2367,2561. Corrected reflected baseline to zero. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-257a, REPORT.md ONE-257, lie_ring_old.py, lie_ring_old.txt, lie_ring_old.err, fast_lie.py, fast_lie.txt, fast_lie.err, lie_ring.py, lie_ring.txt, lie_ring.err, ring_probe.py  
**Priority:** low

**ONE-264a | Phase harness scope**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local phase harness stopped with undefined x. Passed true site explicitly. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-264a, REPORT.md ONE-264, lie_stress_setup.err, many_lies.py, test_many_lies.py, test_many_lies.txt, test_many_lies.err, lie_stress.py, lie_stress.txt, lie_stress.err, ring_probe.py  
**Priority:** low

**ONE-279a | Type control in product ratio**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Python float at m=1 gave TypeError in local TernaryBall. Exact fractions correct it. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-279a, REPORT.md ONE-279, pulse_min.py, pulse_min.txt, exact_run.py, exact_run.txt, exact_run.err, coincidence.py, coincidence.txt, coincidence.err, wordinfo.py, periodlaw.py, exact_law.py, samcalc_v3_1.py  
**Priority:** low

**ONE-285a | Ternary truncation boundary**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Display of 21/5 by identical truncated decimal prefixes failed because the endpoint lies on a decimal boundary. Switched to the exact fraction. No control_outcome returned.  
**Artifacts:** REPORT.md ONE-285a, REPORT.md ONE-285, pulse_bands.py, pulse_bands.txt, coincidence.py  
**Priority:** low

**ONE-292a | Negative decimal display**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local control, no control_outcome returned. Unsigned display joined floor integer to remainder for negative inputs. Corrected by rendering positive magnitude and sign in ONE-292.  
**Artifacts:** REPORT.md ONE-292a, duration_unsigned.py, duration_bias.txt, duration_bias.err, duration_bias.py, bias_corrected.txt, bias_corrected.err, multi_run.py, exact_run.py, coincidence.py, samcalc_v3_1.py  
**Priority:** low

**ONE-299a | Tightening an L-series display**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local 10000-pair interval for r=4 missed a 22-place display decision, corrected by 300000 pairs in ONE-299.  
**Artifacts:** REPORT.md ONE-299a, three_line.py, line_more.txt, line_more.err, band_extra.py, coincidence.py, exact_run.py, multi_run.py, samcalc_v3_1.py, three_line_precision.py, three_line.txt, three_line.err  
**Priority:** low

**ONE-308b | Half-grid integration correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Earlier interpolation used the wrong polynomial at shared panel boundaries. Revised Simpson calculation fixes each stencil through its endpoints.  
**Artifacts:** REPORT.md ONE-308b, weighted_data.py, weighted_data.txt, weighted_data.err, recover_rates.py, recover_rates.txt, recover_rates.err, recover_fast.py, recover_fast.txt, recover_fast.err, band_extra.py, weighted_duration.py, weighted_duration.txt, weighted_duration.err, wordinfo.py, periodlaw.py, multi_run.py, coincidence.py, samcalc_v3_1.py, recover_prelim.py, recover_prelim.txt  
**Priority:** low

**ONE-310a | Correction to survival scaling check**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Initial local comparison omitted 81 on the raw reference side, corrected in ONE-310.  
**Artifacts:** REPORT.md ONE-310a, rate_cert.py, rate_cert.txt, rate_cert.err, multi_run.py, weighted_duration.py, coincidence.py, rate_hist.py, rate_hist.txt, rate_hist.err, wordinfo.py, samcalc_v3_1.py, rate_unscaled.py, rate_unscaled.err, rate_unscaled.txt  
**Priority:** low

**ONE-327a | Iterator versus factor list**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Initial local primality precondition compared an iterator with a list and stopped. ONE-327 materializes the factors.  
**Artifacts:** REPORT.md ONE-327a, prime_iter.py, prime_iter.txt, prime_iter.err, prime_reader.py, prime_small.py, prime_reader.txt, prime_reader.err, triple_rates.py, exact_run.py, samcalc_v3_1.py  
**Priority:** low

**ONE-329a | Scaled acceptance bound**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local p=3 read unresolved from missing Q on right of residual check. Restoring Q gives ONE-329.  
**Artifacts:** REPORT.md ONE-329a, noisy_scale.py, noisy_scale.txt, noisy_scale.err, noisy_prime.py, noisy_prime.txt, noisy_prime.err, prime_reader.py, prime_small.py, prime_reader.txt, prime_reader.err, triple_rates.py, exact_run.py, samcalc_v3_1.py  
**Priority:** low

**ONE-341a | Private helper import**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. Local star import missed _inverse and stopped. ONE-341 imports it explicitly.  
**Artifacts:** REPORT.md ONE-341a, quarter_reader.py, quarter_reader.txt, quarter_reader.err, coincidence.py, samcalc_v3_1.py, quarter_import.py, quarter_import.txt, quarter_import.err, quarter_sample.py, quarter_sample.txt, quarter_sample.err  
**Priority:** low

**ONE-356a | Rank transcript format**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** No control_outcome returned. The local whole-file JSON parse of rank.json failed because of a footer after the object. The full ONE_SCAN30 receipt supplies machine-readable data.  
**Artifacts:** REPORT.md ONE-356a, rank.json, ONE_SCAN30.json, ONE_SCAN30.submitted.json, ONE_SCAN30.return.json (ONE_SCAN30), native_list.txt  
**Priority:** low
